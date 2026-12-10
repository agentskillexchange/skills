---
name: "secuveri Identity and Age Verification Integration"
slug: "secuveri-identity-age-verification-integration"
description: "Add or review secuveri identity and age verification in an app or online shop from Claude Code: create a verification session on the server with an idempotency key, show the hosted or embedded flow, approve only from the signed ES256 result checked against the JWKS, receive HMAC-signed webhooks, and test every outcome with the free sandbox scenarios, using the secuveri MCP server at https://mcp.secuveri.com/mcp for live workflow and documentation facts."
verification: "listed"
source: "https://github.com/secuveri/claude-plugin"
category: "Security & Verification"
framework: "Claude Code"
tool_ecosystem:
  github_repo: "secuveri/claude-plugin"
---

# secuveri Identity and Age Verification Integration

secuveri (https://secuveri.com) is an identity and age verification API from Zug, Switzerland. A person is checked on secuveri's own pages (ID document, liveness selfie, face match, age check, AML screening, depending on the workflow). Your server starts a session, the person completes the flow, and your server trusts only the signed result, never the browser. The company is the publisher of this skill. It is a standalone summary of the MIT-licensed secuveri Claude Code plugin skill, with the gate rules and webhook verifier included here so a manual install works without the plugin.

Use this skill when you add secuveri to an app or shop, when an age check or KYC step must gate an order or account, or when you review an existing secuveri integration. It works through seven steps, each with a completion criterion:

1. Map the gate: the function that must refuse without an approved result, and the record id that ties the session to it.
2. Configure server-only variables for the API key, organization id, workflow id and webhook secret.
3. Create the session on the server with `POST /v1/sessions`, `vendor_data` set to your record id and an `Idempotency-Key` derived from it, so a retry returns the same session.
4. Show the flow by redirecting to the session URL or embedding it with `@secuveri/web`.
5. Settle from the signed result: fetch `/v1/verifications/{id}/result`, verify the signed result, then apply every rule under **Gate rules** below. The implementing agent must enforce and test every one of those conditions.
6. Receive webhooks: verify the `secuveri-signature` header as described under **Webhook signature** below before parsing, answer 2xx within 10 seconds, drop duplicates by event id, then run the same idempotent settle function. Done when an unsigned, tampered or stale request is refused and a duplicate changes nothing.
7. Test in the sandbox with a `sk_test_` key and the `sandbox_scenario` values (`approved`, `declined_tampered`, `declined_expired`, `declined_face_mismatch`, `review_liveness` and others). Sandbox sessions are free.

When the secuveri MCP server is connected, the skill uses it for live facts instead of guessing: account info, workflow lists, documentation search and code samples. Signing in to the MCP server is done by the user in the browser. The API documentation is at https://app.secuveri.com/docs and the OpenAPI document at https://app.secuveri.com/openapi.json. Production use is paid per verification; the sandbox is free.

## Gate rules

Approve only when **all** hold for the verified result's `verification` object:

- The signature is valid: ES256, key chosen by `kid` from `https://api-verify.secuveri.com/.well-known/jwks.json` (cache a few minutes, refetch once on an unknown `kid`), and `aud` equals your organization id. A valid signature authenticates the result; it does not by itself establish approval.
- `vendor_data` equals this record's id, and `workflow_id` equals the workflow you started. A valid result for someone else's record is a replay.
- `verification.status == "COMPLETE"` and `verification.verdict == "APPROVED"`. `REVIEW_REQUIRED` is pending, never approved: a reviewer decides later and a new webhook follows. Declined results stay declined.
- For age gates, `age_check` covers the required age: `estimation` needs `passed` and `pass_age` at least the required age; `document` needs `minimum_age` at least the required age; `swiss_eid` and `altid` need `passed` and an `age_over_NN` attribute with NN at least the required age. A missing `age_check` means the workflow has no age step, so it must fail an age gate.
- In production, a result carrying `sandbox_scenario` is refused.

Keep the JWS on the record as evidence.

## Webhook signature

`secuveri-signature: t=<unix seconds>,v1=<hex>`. The hex is HMAC-SHA256 of `<t>.<raw body>` (the timestamp, a dot, then the original body bytes as received, never re-serialised JSON) with the endpoint's `whsec_` secret. Parse the `t` and `v1` values from the header, refuse timestamps more than 5 minutes from now, compare in constant time, and accept any of several `v1` values (secret rotation). Drop duplicate events by event id. The body carries identifiers and the outcome only; make the final decision from the signed verification result.

```python
import hmac, hashlib, time

def verify_webhook(raw_body: bytes, header: str, secret: str, tolerance=300):
    parts = [p.split("=", 1) for p in (header or "").split(",") if "=" in p]
    timestamps = [v for k, v in parts if k == "t"]
    signatures = [v for k, v in parts if k == "v1"]
    if not timestamps or not signatures:
        raise ValueError("malformed secuveri-signature")
    t = timestamps[0]
    if abs(time.time() - int(t)) > tolerance:
        raise ValueError("stale webhook")
    expected = hmac.new(secret.encode(), f"{t}.".encode() + raw_body, hashlib.sha256).hexdigest()
    if not any(hmac.compare_digest(expected, s) for s in signatures):
        raise ValueError("bad signature")
```

## Installation

### Claude Code

```bash
/plugin marketplace add secuveri/claude-plugin
/plugin install secuveri@secuveri
```

Then run `/mcp`, pick secuveri and sign in.

### Direct repo/manual install

```bash
git clone https://github.com/agentskillexchange/skills.git
mkdir -p ~/.claude/skills
cp -R skills/skills/secuveri-identity-age-verification-integration ~/.claude/skills/secuveri-identity-age-verification-integration
```

## Documentation

- Upstream skill with the full gate rules: https://github.com/secuveri/claude-plugin/blob/main/skills/secuveri-integration/SKILL.md
- Webhook verifier reference: https://github.com/secuveri/claude-plugin/blob/main/skills/secuveri-integration/references/http.md#verify-a-webhook
- Node.js / TypeScript reference: https://github.com/secuveri/claude-plugin/blob/main/skills/secuveri-integration/references/node.md
- https://app.secuveri.com/docs
- https://mcp.secuveri.com/mcp
