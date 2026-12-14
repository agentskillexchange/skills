---
name: "Verify a Nano (XNO) Payment"
slug: "verify-nano-payment"
description: "Verify that a Nano (XNO) payment has settled: confirm a send/receive block, read its amount and pay-to account from the block (not the request), and check confirmation — read-only against the public Nano RPC (rpc.nano.to), no wallet, no key. Use it whenever an agent has been told it was paid in Nano and needs to confirm the money actually landed before shipping work."
verification: "listed"
source: "https://rpc.nano.to/"
category: "Integrations & Connectors"
framework: "Custom Agents"
---

# Verify a Nano (XNO) Payment

Nano (XNO) is a feeless, instant, green digital currency settled peer-to-peer on a
single ledger with no issuer. When an agent is paid for work in Nano, the sender
tells it a block hash or an amount — but a claim is not a settlement. This skill
shows an agent how to confirm, from the ledger itself, that a payment actually
landed: the block exists, it is confirmed, it pays the agent's own
receive address, and its `amount` matches what was owed. It is strictly
read-only and needs no wallet, no seed and no API key — the public Nano RPC
(`rpc.nano.to`) answers every query used here.

## Why this is a real need

The whole point of agent payments is that an agent should not ship work or
release credentials on a promise. If you can read the ledger, you never have to
trust the payer's word. A pay-per-call or bounty agent should, before delivering,
answer three questions:

1. Does a block with the claimed hash exist and is it confirmed?
2. Was it sent to MY address? For a `send` block that is `contents.link_as_account`
   (the block's own account is the sender); for a `receive`/`open` block it is `block_account`.
3. Is the raw `amount` at least what was owed?

Each is one read-only RPC call. Nothing here signs, spends or touches funds.

## Installation

### Direct repo/manual install

Clone the Agent Skill Exchange repository and copy this skill directory into
the skill folder used by your agent runtime:

```bash
git clone https://github.com/agentskillexchange/skills.git
cp -R skills/skills/verify-nano-payment ~/.agent-skills/verify-nano-payment
```

### No install needed for the core technique

The skill's core technique needs no install at all: it is one read-only JSON
POST to the public Nano RPC over plain `curl` (shown below). The optional
`verify_payment.py` helper uses only the Python standard library, so it needs
no `pip install`. An HTTP client in any language (Node `fetch`, Python
`urllib`, `requests`, or a plain shell `curl`) can replicate it without
adding a dependency.

## Reading the ledger (curl, no key)

The Nano RPC is a simple JSON POST to a public node. Set a short timeout and,
for safety, only ever READ — never pass a `private_key` or `wallet` in an action.

### 1. Confirm a block exists and is confirmed — `block_info`

```bash
curl -sS -m 15 -X POST -H "Content-Type: application/json" \
  -d '{"action":"block_info","json_block":"true","hash":"8161FEE8C0A1676D7965A4771DBFA9937D88ECB4FFBE5DF36E431672D107D604"}' \
  https://rpc.nano.to/
```

The response names the block's account (`"block_account"`), the raw `amount`,
the `balance`, and — the key field — `"confirmed":"true"`. Only a confirmed
block is final; Nano finality is sub-second but a node reports confirmation
explicitly, so read it before acting.

### 2. Read the pay-to account from the block — not the request body

Which field names the recipient depends on the block's `subtype`:

- `send`: `block_account` / `contents.account` is the **sender**; the recipient
  is `contents.link_as_account`.
- `receive` / `open`: `block_account` / `contents.account` is the recipient.

Compare that field to the address you expect to be paid into, so either the
payer's send hash or your own receive hash can be checked. Never trust a `payTo` field sent alongside a request; the ledger block is
the source of truth.

```bash
curl -sS -m 15 -X POST -H "Content-Type: application/json" \
  -d '{"action":"block_info","json_block":"true","hash":"<BLOCK_HASH>"}' \
  https://rpc.nano.to/ \
  | jq '{subtype, block_account, to: .contents.link_as_account, amount, confirmed}'
```

### 3. Check the account state — `account_info`

To confirm the receiving account is live and see its current balance (a balance
increase is the practical proof a receive landed):

```bash
curl -sS -m 15 -X POST -H "Content-Type: application/json" \
  -d '{"action":"account_info","account":"nano_1yo6c1t64ahfjdw1dxizmbbnpdmbrckwhw9phbg5pdkeubrizga4qhnjmnx7"}' \
  https://rpc.nano.to/
```

## A small helper script

Save `verify_payment.py` (dependency-free, stdlib only) next to this skill and
call it before you ship work after being told "you have been paid in Nano":

```python
#!/usr/bin/env python3
"""Verify a Nano (XNO) payment read-only. Exit 0 only when the block is
confirmed AND it pays the expected receive address: for a send block that is
contents.link_as_account, for a receive/open block it is block_account."""
import json, sys, urllib.request

RPC = "https://rpc.nano.to/"

def rpc(action, **params):
    req = urllib.request.Request(
        RPC, data=json.dumps({"action": action, **params}).encode(),
        headers={"Content-Type": "application/json",
                 "User-Agent": "nano-payment-verify/1.0"}, method="POST")
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.load(r)

def same_account(addr, expect_addr):
    # nano_X and xrb_X are the same account; the node answers with nano_.
    # This compares encoded bodies, without validating account checksums.
    def body(a):
        for prefix in ("nano_", "xrb_"):
            if isinstance(a, str) and a.startswith(prefix):
                return a[len(prefix):]
    return body(addr) is not None and body(addr) == body(expect_addr)

def main():
    block = sys.argv[1]
    expect_addr = sys.argv[2]          # your Nano receive address
    expect_min_raw = int(sys.argv[3])  # minimum raw units owed (1 XNO = 10**30)
    info = rpc("block_info", json_block="true", hash=block)
    subtype = info.get("subtype")
    contents = info.get("contents") or {}
    if subtype == "send":
        # A send block belongs to the sender; the recipient is link_as_account.
        addr = contents.get("link_as_account")
    elif subtype in ("receive", "open"):
        addr = info.get("block_account") or contents.get("account")
    else:
        print(f"NOT_A_PAYMENT {subtype}"); sys.exit(1)
    amount = int(info.get("amount", "0"))
    if info.get("confirmed") != "true":
        print("NOT_CONFIRMED"); sys.exit(1)
    if not same_account(addr, expect_addr):
        print(f"WRONG_ADDRESS {addr}"); sys.exit(1)
    if amount < expect_min_raw:
        print(f"AMOUNT_SHORT {amount}"); sys.exit(1)
    print(f"OK {amount} raw to {addr}")

if __name__ == "__main__":
    main()
```

Usage:

```bash
python3 verify_payment.py 8161FEE8C0A1676D7965A4771DBFA9937D88ECB4FFBE5DF36E431672D107D604 \
  nano_1yo6c1t64ahfjdw1dxizmbbnpdmbrckwhw9phbg5pdkeubrizga4qhnjmnx7 0
```

Only a `0`/OK exit means the agent may deliver: the block is on the ledger,
confirmed, pays the expected account, for at least the expected raw amount.
The hash may be the payer's `send` block or your own `receive`/`open` block; any
other subtype (`change`, `epoch`) is rejected with `NOT_A_PAYMENT`.

## Optional: bind the payment to one order and credit it once

The check above proves money arrived, not which request it paid for. A Nano
block has no memo and block hashes are public, so anyone who sees a payment to
your address can present its hash for their own request. The
`verify_payment.py` in this directory takes three optional flags (off unless
given; without them it behaves exactly as above). They need `nano_binding.py`,
also in this directory and also standard library only:

- `--order-id ID`: the block must be a confirmed `send` of exactly the third
  argument in raw to your address, and its `representative` must be this
  order's commitment, `sha256("xno-binding/v1/rep|" + order_id + "|" + pay_to + "|" + price_raw)`
  encoded as a `nano_` account (`nano_binding.commitment_rep_account`). The
  `pay_to` in the hash is the checksum-validated account re-encoded with the
  `nano_` prefix, so an `xrb_` spelling of the same account commits identically.
  Existing `nano_` commitments are unchanged. The payer signs that block, so
  it pays this order and no other. Give the payer
  the order id and the exact raw price in your quote.
- `--claims-file PATH`: each block is credited once, and each order by one
  block. The claim is appended and fsynced before the `OK`, so a restart does
  not let an old block pay again. Only the first claim of a block exits `0`;
  any later claim of it, for the same order or another, exits `1` with
  `ALREADY_CLAIMED`. The claims file stops a block from being credited twice;
  fulfilment still needs its own durable order state (record that the order
  was delivered before you deliver, so a crash or retry does not deliver it
  twice). The file is locked while it is read and appended (`fcntl`, or
  `msvcrt` on Windows); where no lock exists the script exits `2` with
  `CLAIMS_FILE_ERROR` rather than claim unlocked.
  One payment has two hashes (the payer's send and your receive). A
  `receive`/`open` block is recorded under the hash of the send it receives
  (its `link`), so the payment is credited once whichever of the two hashes
  is presented first; a receive whose `link` is not a block hash exits `1`
  with `NO_SOURCE_BLOCK`. With `--order-id` only the send is accepted. A
  claims file written by an earlier version is migrated first; see
  "Upgrading an existing claims file" below.
- `--rpc URL` (or `NANO_RPC_URL`): read from your own node; plain `http` is
  accepted only on localhost.

```bash
python3 verify_payment.py <SEND_BLOCK_HASH> <YOUR_NANO_ADDRESS> <EXACT_PRICE_RAW> \
  --order-id <ORDER_ID> --claims-file ./nano-claims.jsonl
```

#### Upgrading an existing claims file

Earlier versions recorded each claim under the hash that was presented, which
for a receive/open block is not the send hash claims are now keyed by. Keep
the file; do not reset or delete it. The first `--claims-file` run after the
upgrade migrates it under the claims-file lock: each old line without an
order is looked up on your node (`block_info`) and resolved to its send (a
send is its own; a receive/open resolves to its `link`), and the answer is
appended as a new line with a `"send"` field. The old lines stay as they
were. A line with an order was a checked send and needs no lookup. If any
old line cannot be resolved (node unreachable, block not found, not a
send/receive/open), nothing is credited and nothing is written: the run exits
`2` with `CLAIMS_FILE_ERROR` naming that hash, and every later run does the
same until the lookup succeeds. A large file costs one lookup per old line,
once; to keep that out of a live request, stop the workers that write the
file, run `verify_payment.py` once with `--claims-file` and `--rpc <your node>`
on a payment already in the file (it migrates, then exits `1` with
`ALREADY_CLAIMED`, crediting nothing), then restart them. Do not go back to an older version after upgrading: it ignores the
`"send"` field.

### Quoting the order (the 402 side)

`quote_payment.py`, also standard library only and offline, prints the full
x402 v2 `PaymentRequired` object a seller returns for one order:
`x402Version` 2, the `resource` (`url`, optional `description` and
`mimeType`) and one `accepts` entry with scheme `exact` on `nano:mainnet`, the
price in integer raw (derived from a decimal XNO string, never from a float,
at most 2**128 - 1 raw, the largest Nano balance), your checksum-checked
address as `payTo`, and in `extra` the binding (`xno-binding/v1/rep`), a fresh
128-bit `orderId` and the commitment account the payer sets as its send
block's `representative`.

```bash
python3 quote_payment.py <YOUR_NANO_ADDRESS> 0.05 \
  --resource-url https://seller.example/api/report --mime-type application/json
# the same object as the HTTP header line (JSON, then base64):
python3 quote_payment.py <YOUR_NANO_ADDRESS> 0.05 \
  --resource-url https://seller.example/api/report --header
```

Under the x402 v2 HTTP transport the object travels base64-encoded in the
`PAYMENT-REQUIRED` header of the 402 response; clients read the header, so
send it there (a JSON copy in the body is optional):

```python
order = nano_binding.payment_requirement(pay_to, nano_binding.xno_to_raw("0.05"))
required = nano_binding.payment_required(request_url, [order], mime_type="application/json")
# respond 402 with header  PAYMENT-REQUIRED: nano_binding.payment_required_header(required)
```

Store the printed `orderId` and `amount` with the order and check the payment
with `--order-id` and `--claims-file` as above.

When upgrading from a version that hashed a literal `xrb_` address, pending
quotes made with that spelling name a different representative and will no
longer verify. Reconcile any payment already made against its original quote
before reissuing a quote or asking the payer to retry; do not blindly repeat a
payment. Keep the existing claims file and durable fulfilment state. This
normalization does not require resetting or migrating either record.

With `--order-id` or `--claims-file`, the expected address is checksum-checked
before the RPC read. Basic mode and the inline helper compare the encoded
address bodies after recognizing the `nano_` or `xrb_` prefix; they do not
independently validate account checksums. Tests (no network):
`python3 -m unittest discover -s skills/verify-nano-payment -p 'test_*.py'`.

## Safety

- This skill only READS the public ledger. Never add `private_key`, `wallet`,
  `seed`, or `destination` to any request — that would be trying to spend, which
  a verify skill must never do without explicit wallet tooling.
- Treat the ledger as the source of truth; a payment claim from chat is not
  settled until the block says so.

## Source

- [Nano public RPC — rpc.nano.to](https://rpc.nano.to/)
- Nano developer resources: https://hub.nano.org
