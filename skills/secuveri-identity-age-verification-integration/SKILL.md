---
name: "secuveri Identity and Age Verification Integration"
slug: "secuveri-identity-age-verification-integration"
description: "Add or review secuveri identity and age verification in an app or online shop from Claude Code: create a verification session on the server with an idempotency key, show the hosted or embedded flow, approve only from the signed ES256 result checked against the JWKS, receive HMAC-signed webhooks, and test every outcome with the free sandbox scenarios, using the secuveri MCP server at https://mcp.secuveri.com/mcp for live workflow and documentation facts."
verification: "listed"
source: "https://github.com/secuveri/claude-plugin"
category: "Security & Verification"
framework: "Claude Code"
---

# secuveri Identity and Age Verification Integration

secuveri (https://secuveri.com) is an identity and age verification API from Zug, Switzerland. A person is checked on secuveri's own pages (ID document, liveness selfie, face match, age check, AML screening, depending on the workflow). Your server starts a session, the person completes the flow, and your server trusts only the signed result, never the browser. The company is the publisher of this skill; it is the same skill that ships in the MIT-licensed secuveri Claude Code plugin.

Use this skill when you add secuveri to an app or shop, when an age check or KYC step must gate an order or account, or when you review an existing secuveri integration. It works through seven steps, each with a completion criterion:

1. Map the gate: the function that must refuse without an approved result, and the record id that ties the session to it.
2. Configure server-only variables for the API key, organization id, workflow id and webhook secret.
3. Create the session on the server with `POST /v1/sessions`, `vendor_data` set to your record id and an `Idempotency-Key` derived from it, so a retry returns the same session.
4. Show the flow by redirecting to the session URL or embedding it with `@secuveri/web`.
5. Settle from the signed result: fetch `/v1/verifications/{id}/result`, verify the ES256 signature with the key chosen by `kid` from the published JWKS, check `aud`, `vendor_data` and `workflow_id`, and treat `REVIEW_REQUIRED` as pending, never approved. For age gates, confirm the `age_check` covers the required age.
6. Receive webhooks: verify the `secuveri-signature` HMAC-SHA256 over the raw body before parsing, drop duplicates by event id, then run the same idempotent settle function.
7. Test in the sandbox with a `sk_test_` key and the `sandbox_scenario` values (`approved`, `declined_tampered`, `declined_expired`, `declined_face_mismatch`, `review_liveness` and others). Sandbox sessions are free.

When the secuveri MCP server is connected, the skill uses it for live facts instead of guessing: account info, workflow lists, documentation search and code samples. Signing in to the MCP server is done by the user in the browser. The API documentation is at https://app.secuveri.com/docs and the OpenAPI document at https://app.secuveri.com/openapi.json. Production use is paid per verification; the sandbox is free.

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

- https://github.com/secuveri/claude-plugin
- https://app.secuveri.com/docs
- https://mcp.secuveri.com/mcp
