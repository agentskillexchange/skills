---
name: "Add Custom Domains to a SaaS with DoDomain"
slug: "add-custom-domains-to-a-saas-with-dodomain"
description: "Add a customer-facing custom domain flow to a SaaS product with the DoDomain REST API (POST /api/v1/sessions), the @dodomain/node, @dodomain/connect and dodomain-sdk packages, and signed connection.verified webhooks: guided DNS records, live verification, and DNS drift alerts."
category: "Integrations & Connectors"
framework: "Multi-Framework"
verification: listed
source: "https://dodomain.io/docs?ref=github"
---

# Add Custom Domains to a SaaS with DoDomain

Use this skill when a SaaS product needs to let its customers serve the product from their own domain (for example `app.customer.com` or `links.customer.com`) and the developer wants the DNS step handled by DoDomain instead of a hand-written help page. DoDomain is a REST API plus an embeddable widget. Your server creates a connect session for a domain and the DNS records your product needs. The customer opens the hosted connect page, which detects their DNS provider, applies the records in one click where the provider supports it, shows guided steps where it does not, and verifies the records against authoritative DNS. Your server then gets a signed webhook. DoDomain never proxies traffic and does not issue certificates: TLS still terminates at your own host.

## Before you write code

- Credentials: an app's secret key (`dd_sk_...`) from the DoDomain dashboard, kept server-side in an environment variable such as `DODOMAIN_SECRET_KEY`. Never put it in browser code, a repository, a log or a prompt. The public key (`dd_pk_...`) grants nothing.
- Base URL: `https://app.dodomain.io`. Requests send `Authorization: Bearer dd_sk_...` and a JSON body.
- No account yet: `POST /api/v1/keyless/sessions` starts a keyless test app (10 test connections). Its `dd_ks_` key and claim link are secrets too: keep them out of commits and chat.
- No domain to test with: create sessions for the sandbox names `verified.test`, `pending.test`, `slow.test`, `wrong-record.test` or `unsupported.test`. They simulate the whole flow, are never counted, and their webhooks carry `sandbox: true`.

## The objects

- **Session**: one attempt to connect one domain. It has an `id` (what webhooks carry), a `token` (`dd_sess_...`, safe for the browser), a `connectUrl`, and lives 24 hours. Status moves `pending`, `detected`, `verifying`, `verified`, with `authorizing`/`writing` during one-click, and `failed` or `expired`.
- **Connection**: what a verified session produces. It is monitored for DNS drift for free and has a `connectionId`.
- **Webhook endpoint**: an HTTPS URL on your server with a `whsec_...` signing secret, shown once.

## Call order

1. **Once per app, register a webhook endpoint.** `POST /api/v1/webhook-endpoints` with `{"url": "https://your-app.com/webhooks/dodomain"}`. The URL must be https and public (no localhost or private addresses). Store the returned `whsec_...` secret immediately: it is returned once. An app can have up to 10 endpoints.
2. **Optional pre-flight when the customer types a domain.** `POST /api/v1/domains/check` with `{"domain": "app.customer.com"}` returns the DNS provider, the `zone` that owns the records, `oneClickAvailable`, `oneClickVia` and nameservers. It creates nothing. If `domain` equals `zone` the customer typed a zone apex: ask for a subdomain (see "Do not").
3. **Create a session on your server.** `POST /api/v1/sessions` with `domain`, `records` (each `{type, host, value}`; MX also needs `priority`), optional `returnUrl` and optional `customerRef` (your own opaque customer id, 1 to 64 characters, no personal data). Supported types: `A`, `AAAA`, `CNAME`, `TXT`, `MX`, `SRV`, `CAA`, and `NS` below the root. The response has `id`, `token`, `expiresAt`, `connectUrl`, each record's composed `fqdn`, and possibly `warnings`. Read `records[].fqdn`: it is the exact name that will be verified.
4. **Show the customer the DNS step.** Either redirect or link to `connectUrl` (no front-end code), or open the widget in your page. Only the `token` goes to the browser. If the person who clicked is not the DNS admin, `POST /api/v1/sessions/:token/shared-setup-link` returns a `setupUrl` to forward; it shows the exact records and a Verify button and never exposes the session token.
5. **Learn the result.** The signed webhook is the source of truth: `connection.verified` (activate the domain in your product), `session.completed`, `connection.failed` (drift or a failed attempt), `connection.disconnected`, and `session.abandoned` (24 hours passed). If you need an answer now: `GET /api/v1/sessions/:id` with your secret key returns `status`, `connectionId` and `expired`, and still works after expiry; `POST /api/v1/sessions/:token/verify` runs a live check, needs no key, and is safe to repeat.
6. **Afterwards.** `GET /api/v1/connections` and `GET /api/v1/connections/:connectionId` return live DNS health. `POST /api/v1/connections/:connectionId/reverify` queues a recheck (202). A webhook is sent only if the connection status changes; if it is unchanged, read the connection again and check `lastCheckedAt` to confirm the recheck ran. `DELETE /api/v1/connections/:connectionId` disconnects it and stops monitoring; the customer's DNS records stay in place.

## Verify webhooks correctly

Each delivery has an `x-dodomain-signature` header, `t=<unix ms>,v1=<hex>`, where `v1` is the HMAC-SHA256 of `t + "." + rawBody` keyed with the `whsec_` secret. Verify against the raw request body before parsing it, then answer 2xx quickly and do slow work afterwards. Delivery is at least once: dedupe on the event `id` (also sent as `x-dodomain-delivery-id`). Read `type`, not the deprecated `event` alias. Ignore event types and fields you do not know. Payloads carry `domain` and `sessionId`. Events about an existing connection also carry `connectionId`; a `connection.failed` event with `reason: "session_failed"` and `scope: "session"` has no connection yet, so use its `sessionId` instead.

## SDKs

- Node (20+): `npm install @dodomain/node`. `new DoDomain({ secretKey: process.env.DODOMAIN_SECRET_KEY })`, then `sessions.create`, `sessions.get(sessionId)`, `connections.list/get/delete/reverify`, `domains.check`, `webhookEndpoints.create`, and `verifyWebhook(secret, rawBody, header)`. Failures throw `DoDomainError`.
- Browser widget: `npm install @dodomain/connect`, then `showDoDomain({ token, theme, onVerified, onClose, onError })`. `onClose` gives `state` of `verified`, `pending`, `failed` or `unknown`. If `onError` reports `code === "MOUNT_BLOCKED"`, send the user to the session's hosted URL instead.
- React: `npm install @dodomain/react` for `useDoDomainConnect` and `<DoDomainConnectButton token={...} />`.
- Python: `pip install dodomain-sdk`, then `DoDomain(secret_key=...)`, `client.sessions.create(domain=..., records=[DnsRecord(...)])` and `verify_webhook(secret, body, header)`.
- Plain HTTPS against the REST API is fully supported if there is no SDK for your stack.
- MCP: an assistant can also manage apps, sessions and connections through `https://app.dodomain.io/api/mcp` (OAuth sign-in), for example `claude mcp add --transport http DoDomain https://app.dodomain.io/api/mcp`.

## Common errors

- `401 unauthorized`: missing, malformed or unknown secret key.
- `402 quota_exceeded`: the team reached its verified-connection allowance; only new sessions are refused, existing connections keep working.
- `429 rate_limited`: honor the `Retry-After` header. Secret-key calls are limited per minute by plan; the public session endpoints have their own caps (30 a minute per client address per session).
- `410 expired`: the session is older than 24 hours. Create a new one. Use `GET /api/v1/sessions/:id` to read how the old one ended.
- `verify` answers `verified: false` with a per-record `outcome`: `absent` (looked, not there), `indeterminate` (the lookup failed, try again) or `domain_not_found`.
- Warning `duplicate_host_label` on creation: the host repeats the domain's first label and will be checked at a name you probably did not mean. Branch on `warning.code`, not the message text.
- `400 KEYLESS_PLACEHOLDER_DOMAIN`: keyless calls refuse `example.com`, `customer.com` and similar. Use a real domain or `verified.test`.

## Do not

- Do not expose `dd_sk_`, `whsec_` or a keyless claim link to a browser, a repository, a log or an end customer.
- Do not activate a customer's domain from the widget's `onVerified` callback alone. It only updates the UI; activate on the signed `connection.verified` webhook.
- Do not parse or re-serialize the webhook body before checking the signature. The signature covers the exact bytes.
- Do not send a `CNAME` at a zone apex. The API accepts it, but it can never verify. Ask for a subdomain, or use `A`/`AAAA` at `host: "@"`.
- Do not forget that `host` is relative to `domain`: with `domain: "links.acme.com"`, `host: "links"` is checked at `links.links.acme.com`. Use `"@"` for the domain itself.
- Do not call `verify` in a tight loop from your backend. Webhooks fire without polling.
- Do not promise a customer one-click setup. Read `oneClickAvailable` for the real answer; otherwise the customer gets guided steps.
- Do not put personal data in `customerRef`.
- Do not assume DoDomain serves traffic or certificates. Your host still has to answer on the customer's domain and issue its own certificate.
- Do not treat sandbox events as real: skip activation when `data.sandbox` is true.

## Installation

### Claude Code

```bash
git clone --depth 1 https://github.com/agentskillexchange/skills.git
mkdir -p ~/.claude/skills
cp -R skills/skills/add-custom-domains-to-a-saas-with-dodomain ~/.claude/skills/add-custom-domains-to-a-saas-with-dodomain
```

### Optional Third-Party Installer

The `skills` npm package is maintained by Vercel Labs / third parties, not AgentSkillExchange. Pin the package version and pass the exact `name` from `SKILL.md` as one shell-quoted argument.

```bash
npm exec --package=skills@1.5.7 -- skills add agentskillexchange/skills --skill 'Add Custom Domains to a SaaS with DoDomain'
```

## References

- Docs home and REST API: https://dodomain.io/docs/api
- Getting started, keyless start and sandbox domains: https://dodomain.io/docs/getting-started
- Webhooks: https://dodomain.io/docs/webhooks
- Widget: https://dodomain.io/docs/widget
- Node SDK: https://dodomain.io/docs/node-sdk
- OpenAPI 3.1: https://dodomain.io/docs/openapi.json
- Apex domains: https://dodomain.io/docs/apex-domains
