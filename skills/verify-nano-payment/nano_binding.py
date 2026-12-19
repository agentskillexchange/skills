"""Bind a Nano (XNO) payment to one order and credit each block once.

Standard library only. No wallet, no key, no seed: everything here reads a
block that a public node already returned and decides whether it pays one
specific order.

Two optional pieces, used by ``verify_payment.py`` only when asked for:

* Order binding (xno-binding v1, option C). A Nano block has no memo, so the
  payer puts a commitment to the order in the send block's representative
  field: ``sha256("xno-binding/v1/rep|" + order_id + "|" + pay_to + "|" +
  price_raw)`` encoded as a ``nano_`` account. The payer signs it, so the
  block pays that order, that address and that exact price, and no other.
* A claims file. One JSON line per credited block, appended and fsynced
  before the caller delivers. It is read back on start, so a restart does
  not forget which blocks were already used.

Amounts are integer raw (1 XNO = 10**30 raw); floats are refused.
"""

import base64
import hashlib
import json
import os
import re
import secrets

try:  # POSIX advisory lock
    import fcntl
except ImportError:  # pragma: no cover
    fcntl = None
try:  # Windows byte-range lock, used when fcntl is missing
    import msvcrt
except ImportError:
    msvcrt = None

RAW_PER_XNO = 10 ** 30
MAX_RAW = 2 ** 128 - 1  # a Nano balance is 16 bytes

_ALPHABET = "13456789abcdefghijkmnopqrstuwxyz"
_ACCOUNT_RE = re.compile(r"\A(?:nano|xrb)_[13][13456789abcdefghijkmnopqrstuwxyz]{59}\Z")
_HASH_RE = re.compile(r"\A[0-9A-Fa-f]{64}\Z")
_RAW_RE = re.compile(r"\A[0-9]{1,40}\Z")

# Verdicts, named as in the xno-binding v1 seller ledger rules.
MATCHED = "matched"
ALREADY_CLAIMED = "already_claimed"
DUPLICATE = "duplicate_refund_due"
WRONG_AMOUNT = "refusable_wrong_amount"
NOT_BOUND = "not_bound_to_order"
WRONG_ACCOUNT = "wrong_pay_to"
NOT_CONFIRMED = "not_confirmed"
NOT_A_SEND = "not_a_send"


def _b32_encode(value, length):
    out = []
    for _ in range(length):
        out.append(_ALPHABET[value & 31])
        value >>= 5
    return "".join(reversed(out))


def _b32_decode(text):
    value = 0
    for ch in text:
        value = value * 32 + _ALPHABET.index(ch)
    return value


def account_public_key(account):
    """Return the 32-byte public key of a checksum-valid account, else raise ValueError."""
    if not isinstance(account, str) or not _ACCOUNT_RE.match(account):
        raise ValueError("not a Nano account: %r" % (account,))
    body = account.split("_", 1)[1]
    key_value = _b32_decode(body[:52])
    if key_value >> 256:
        raise ValueError("not a Nano account: %r" % (account,))
    key = key_value.to_bytes(32, "big")
    check = hashlib.blake2b(key, digest_size=5).digest()[::-1]
    if _b32_decode(body[52:]).to_bytes(5, "big") != check:
        raise ValueError("Nano account checksum mismatch: %r" % (account,))
    return key


def is_valid_account(account):
    try:
        account_public_key(account)
    except ValueError:
        return False
    return True


def public_key_to_account(key):
    if not isinstance(key, (bytes, bytearray)) or len(key) != 32:
        raise ValueError("a public key is 32 bytes")
    check = hashlib.blake2b(bytes(key), digest_size=5).digest()[::-1]
    return "nano_" + _b32_encode(int.from_bytes(key, "big"), 52) + _b32_encode(int.from_bytes(check, "big"), 8)


def _require_raw(price_raw):
    if isinstance(price_raw, bool) or not isinstance(price_raw, int) or price_raw <= 0:
        raise TypeError("price_raw must be a positive int of raw (1 XNO = 10**30 raw)")


def order_commitment(order_id, pay_to, price_raw):
    """xno-binding v1 option C commitment (32 bytes).

    pay_to is hashed in its nano_ form, so an xrb_ spelling of the same
    account gives the same commitment, as the payer computes it."""
    _require_raw(price_raw)
    if not isinstance(order_id, str) or not order_id:
        raise ValueError("order_id must be a non-empty string")
    pay_to = public_key_to_account(account_public_key(pay_to))
    msg = b"xno-binding/v1/rep|" + order_id.encode() + b"|" + pay_to.encode() + b"|" + str(price_raw).encode()
    return hashlib.sha256(msg).digest()


def commitment_rep_account(order_id, pay_to, price_raw):
    """The representative a payer sets on the send block for this order."""
    return public_key_to_account(order_commitment(order_id, pay_to, price_raw))


_XNO_RE = re.compile(r"\A([0-9]{1,10})(?:\.([0-9]{1,30}))?\Z")
_ORDER_ID_RE = re.compile(r"\A[A-Za-z0-9_-]{22,128}\Z")

NETWORK = "nano:mainnet"
BINDING_V1 = "xno-binding/v1/rep"


def xno_to_raw(amount):
    """Turn a decimal XNO string such as ``"0.05"`` into integer raw, exactly.

    Only a string is accepted (a float cannot hold 30 decimals); more than 30
    decimals, a sign, an exponent, a zero amount or more than ``MAX_RAW`` raw
    is refused.
    """
    match = _XNO_RE.match(amount) if isinstance(amount, str) else None
    if not match:
        raise ValueError("amount must be a decimal XNO string with at most 30 decimals, e.g. '0.05'")
    whole, frac = match.group(1), match.group(2) or ""
    raw = int(whole) * RAW_PER_XNO + int(frac.ljust(30, "0"))
    if raw <= 0:
        raise ValueError("amount must be more than zero")
    _require_balance(raw)
    return raw


def _require_balance(price_raw):
    if price_raw > MAX_RAW:
        raise ValueError("amount must be at most 2**128 - 1 raw, the largest Nano balance")


def new_order_id():
    """A fresh opaque order id: 128 random bits as 32 hex characters."""
    return secrets.token_hex(16)


def payment_requirement(pay_to, price_raw, order_id=None, max_timeout_seconds=300):
    """The x402 v2 ``accepts`` entry for one order, paid in Nano with scheme exact.

    It asks for exactly ``price_raw`` raw to ``pay_to`` and names the order the
    payer must commit to (``extra.binding`` and ``extra.orderId``, the shape the
    xmcp x402 plugin offers). ``extra.representative`` is that order's
    commitment account, so a payer can set it on its send block without
    recomputing it; ``check_bound_send`` (or ``verify_payment.py --order-id``)
    then accepts only a block that carries it. Keep the order id with the
    order: it is what the buyer presents again after a lost response.
    """
    _require_raw(price_raw)
    _require_balance(price_raw)
    account_public_key(pay_to)
    if order_id is None:
        order_id = new_order_id()
    if not isinstance(order_id, str) or not _ORDER_ID_RE.match(order_id):
        raise ValueError("order_id must be 22 to 128 characters of A-Z, a-z, 0-9, '_' or '-'")
    if isinstance(max_timeout_seconds, bool) or not isinstance(max_timeout_seconds, int) or max_timeout_seconds <= 0:
        raise ValueError("max_timeout_seconds must be a positive int")
    return {
        "scheme": "exact",
        "network": NETWORK,
        "amount": str(price_raw),
        "asset": "XNO",
        "payTo": pay_to,
        "maxTimeoutSeconds": max_timeout_seconds,
        "extra": {
            "name": "XNO",
            "decimals": 30,
            "binding": BINDING_V1,
            "orderId": order_id,
            "representative": commitment_rep_account(order_id, pay_to, price_raw),
        },
    }


def payment_required(resource_url, accepts, description=None, mime_type=None):
    """The full x402 v2 ``PaymentRequired`` object for a protected resource.

    ``accepts`` is a list of entries such as ``payment_requirement`` returns;
    ``resource_url`` is the URL the buyer asked for. ``description`` and
    ``mimeType`` are optional in the protocol and left out when not given.
    """
    if not isinstance(resource_url, str) or not resource_url:
        raise ValueError("resource_url must be a non-empty string")
    if not isinstance(accepts, list) or not accepts:
        raise ValueError("accepts must be a non-empty list")
    resource = {"url": resource_url}
    for key, value in (("description", description), ("mimeType", mime_type)):
        if value is not None:
            if not isinstance(value, str):
                raise ValueError("%s must be a string" % key)
            resource[key] = value
    return {"x402Version": 2, "resource": resource, "accepts": accepts}


def payment_required_header(payment_required_object):
    """The ``PAYMENT-REQUIRED`` HTTP header value: base64 of the JSON object."""
    data = json.dumps(payment_required_object, separators=(",", ":")).encode("utf-8")
    return base64.b64encode(data).decode("ascii")

def _same_account(a, b):
    try:
        return account_public_key(a) == account_public_key(b)
    except ValueError:
        return False


def check_bound_send(info, pay_to, price_raw, order_id):
    """Decide whether a ``block_info`` (json_block=true) result pays this order.

    Only a confirmed send block can carry the commitment: it must send exactly
    ``price_raw`` to ``pay_to`` with the order's commitment as representative.
    Returns one of the verdict constants; MATCHED means bound and paid.
    """
    _require_raw(price_raw)
    account_public_key(pay_to)
    contents = info.get("contents") or {}
    if info.get("subtype") != "send":
        return NOT_A_SEND
    if info.get("confirmed") != "true":
        return NOT_CONFIRMED
    if not _same_account(contents.get("link_as_account"), pay_to):
        return WRONG_ACCOUNT
    amount = info.get("amount")
    if not isinstance(amount, str) or not _RAW_RE.match(amount) or int(amount) != price_raw:
        return WRONG_AMOUNT
    if not _same_account(contents.get("representative"), commitment_rep_account(order_id, pay_to, price_raw)):
        return NOT_BOUND
    return MATCHED


def normalize_block_hash(block_hash):
    if not isinstance(block_hash, str) or not _HASH_RE.match(block_hash):
        raise ValueError("a block hash is 64 hex characters")
    return block_hash.upper()


class ClaimsLockError(RuntimeError):
    """The claims file cannot be locked, so no claim is made."""


class ClaimsMigrationError(RuntimeError):
    """A claim written before claims were keyed by send hash could not be
    resolved to its send, so no claim is made and the file is left as is."""


def _lock(fh):
    if fcntl is not None:
        fcntl.flock(fh.fileno(), fcntl.LOCK_EX)
        return
    # msvcrt.locking locks bytes from the current position; LK_LOCK retries
    # for about 10 seconds and then raises, so the wait is bounded.
    fh.seek(0)
    try:
        msvcrt.locking(fh.fileno(), msvcrt.LK_LOCK, 1)
    except OSError as e:
        raise ClaimsLockError("could not lock claims file: %s" % (e,))


def _unlock(fh):
    if fcntl is not None:
        fcntl.flock(fh.fileno(), fcntl.LOCK_UN)
        return
    fh.seek(0)
    msvcrt.locking(fh.fileno(), msvcrt.LK_UNLCK, 1)


class ClaimsFile:
    """Append-only record of credited blocks that survives a restart.

    Each line is ``{"block": <HASH>, "order": <order id or null>}``. A block
    is credited at most once; an order is credited by at most one block.
    ``claim`` returns MATCHED only for the first claim of a block. The same
    block presented again for the same order returns ALREADY_CLAIMED: it was
    credited before, so nothing may be delivered for it again. Any other
    reuse returns DUPLICATE. The read, check and append run under an
    exclusive lock (fcntl.flock, or msvcrt.locking on Windows); with neither,
    ``claim`` raises ClaimsLockError rather than run unlocked.

    Keyed by payment. One payment has two hashes, the payer's send and the
    receive that pockets it. ``claim(..., send_hash=S)`` keys the claim by S
    and writes ``{"block": <presented>, "order": ..., "send": S}``. A line
    without ``"send"`` was written before that (by ``claim`` without
    ``send_hash``, or by an older version) and may hold either hash, so
    before a keyed claim each such line is resolved to its send with
    ``source_of(hash)`` and the answer is appended as a new line (the old
    line is kept). A line with an order was checked as a send, so it is its
    own send. If ``source_of`` is missing or fails for any line, ``claim``
    raises ClaimsMigrationError and writes nothing: an unresolved old claim
    is never treated as absent. All of this runs under the same lock.
    """

    def __init__(self, path, source_of=None):
        self.path = path
        self.source_of = source_of

    def _read(self, fh):
        """Parse every complete line. A tail with no newline is a write cut
        short by a crash before it was acknowledged; it is not a claim.

        The file is read as bytes, so the offset returned for the end of the
        last complete line is the real on-disk offset even when lines end in
        CRLF; truncating there never cuts into an acknowledged claim."""
        fh.seek(0)
        content = fh.read()
        complete = content[: content.rfind(b"\n") + 1]
        by_block, by_order, by_send, resolved, unkeyed = {}, {}, {}, set(), []
        for i, raw in enumerate(complete.split(b"\n")):
            try:
                line = raw.decode("utf-8").rstrip("\r")
                if not line.strip():
                    continue
                row = json.loads(line)
                block = normalize_block_hash(row["block"])
                order = row.get("order")
                if order is not None and not isinstance(order, str):
                    raise TypeError(order)
                send = row.get("send")
                if send is not None:
                    send = normalize_block_hash(send)
            except (ValueError, KeyError, TypeError, AttributeError):
                raise ValueError("claims file %s is damaged at line %d" % (self.path, i + 1))
            by_block[block] = order
            if order is not None:
                by_order[order] = block
            if send is not None:
                by_send[send] = order
                resolved.add(block)
            else:
                unkeyed.append((block, order))
        legacy = [(b, o) for b, o in unkeyed if b not in resolved]
        return by_block, by_order, by_send, legacy, len(complete), len(content) != len(complete)

    def claim(self, block_hash, order_id=None, send_hash=None):
        block = normalize_block_hash(block_hash)
        send = None if send_hash is None else normalize_block_hash(send_hash)
        if order_id is not None and (not isinstance(order_id, str) or not order_id):
            raise ValueError("order_id must be a non-empty string")
        if fcntl is None and msvcrt is None:
            raise ClaimsLockError("no file lock on this system (need fcntl or msvcrt); refusing to claim unlocked")
        fd = os.open(self.path, os.O_RDWR | os.O_CREAT | os.O_APPEND, 0o600)
        with os.fdopen(fd, "r+b") as fh:
            _lock(fh)
            try:
                return self._claim_locked(fh, block, order_id, send)
            finally:
                _unlock(fh)

    def _resolve_legacy(self, legacy):
        """Map each old line to its send hash, or raise ClaimsMigrationError."""
        rows = []
        for block, order in legacy:
            if order is not None:
                send = block  # only a send can carry an order's commitment
            elif self.source_of is None:
                raise ClaimsMigrationError(
                    "claims file %s has a claim of %s from before claims were keyed by send hash; "
                    "it needs a node lookup to migrate" % (self.path, block))
            else:
                try:
                    send = normalize_block_hash(self.source_of(block))
                except Exception as e:
                    raise ClaimsMigrationError(
                        "could not resolve the send of earlier claim %s in %s (%s); "
                        "the file is unchanged and nothing is credited" % (block, self.path, e))
            rows.append({"block": block, "order": order, "send": send})
        return rows

    def _claim_locked(self, fh, block, order_id, send):
        by_block, by_order, by_send, legacy, complete_bytes, torn_tail = self._read(fh)
        lines = []
        if send is not None:
            migrated = self._resolve_legacy(legacy)
            for row in migrated:
                by_send[row["send"]] = row["order"]
            lines.extend(migrated)
            seen, prior = (send in by_send or block in by_block), by_send.get(send, by_block.get(block))
        else:
            # a hash some keyed line names as its send is that payment's send, already credited
            seen, prior = (block in by_block or block in by_send), by_block.get(block, by_send.get(block))
        verdict = MATCHED
        if seen:
            verdict = ALREADY_CLAIMED if order_id is not None and prior == order_id else DUPLICATE
        elif order_id is not None and order_id in by_order:
            verdict = DUPLICATE
        if verdict == MATCHED:
            row = {"block": block, "order": order_id}
            if send is not None:
                row["send"] = send
            lines.append(row)
        if lines:
            if torn_tail:
                fh.truncate(complete_bytes)
            fh.write("".join(json.dumps(r, sort_keys=True) + "\n" for r in lines).encode("utf-8"))
            fh.flush()
            os.fsync(fh.fileno())
        return verdict

    def claimed(self, block_hash):
        block = normalize_block_hash(block_hash)
        if not os.path.exists(self.path):
            return False
        with open(self.path, "rb") as fh:
            by_block, _, by_send = self._read(fh)[:3]
            return block in by_block or block in by_send
