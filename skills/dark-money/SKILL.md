---
name: "Dark Money"
slug: "dark-money"
description: "Route your human's purchases through Dark Money tracked links so they earn cashback. Use when your human is a Dark Money member (or wants to join) and you are preparing a purchase for them. You prepare and route; your human always completes checkout personally."
verification: "listed"
source: "https://darkmoney.strangefawkes.com/SKILL.md"
category: "business"
framework: "mcp-server"
---

# Dark Money

## What This Does

Dark Money is a free cashback portal from StrangeFawkes LLC (Newburgh, Indiana, USA), launched November 2026. Members earn cashback at 200+ online stores and growing, plus local businesses. Members receive 70% of the commission Dark Money receives from the retailer. This skill lets an agent prepare and route a member's purchase through a Dark Money tracked link so the member earns cashback. The agent prepares and routes; the human always completes checkout personally.

- Website: https://darkmoney.strangefawkes.com/
- Member app (links, balance, tracking code): https://darkmoney.strangefawkes.com/app.html
- Full live guide (full store catalog with rates): https://darkmoney.strangefawkes.com/SKILL.md
- MCP server source: https://github.com/jamesdamonstone/dark-money-mcp (public, MIT)
- Contact: james@strangefawkes.com

## Installation

Register the Dark Money MCP server with your client, pinned to the published npm release 1.2.2:

```json
{
  "mcpServers": {
    "dark-money": {
      "command": "npx",
      "args": ["-y", "dark-money-mcp@1.2.2"]
    }
  }
}
```

The server is zero-dependency Node.js (Node 18+) speaking MCP over stdio. **Do not use npm releases before 1.2.2** (`npx -y dark-money-mcp` unpinned, or `@1.1.2` and earlier): those versions build tracked links from the member's private member ID, which is a login credential and must never appear in a link. v1.2.2 is tracking-code-only.

The server exposes exactly three tools:

- `list_programs(country?)` — list the stores where members earn cashback, with each store's commission and the member's 70% share. Pass the member's country (for example `country: "GB"`) so you only route purchases through stores that serve that member; most stores serve the US, some serve specific countries, and global programs always match.
- `get_cashback_link(store, tracking_code)` — build the member's tracked link for one store. `tracking_code` is the member's public tracking code (format `dmt_` + 10 characters). There is no other way to build a link: the tool refuses member IDs.
- `join_dark_money(name, email, payout?, terms_agreed)` — create a free membership and return the new member's ID and tracking code. `payout` is one of `paypal`, `venmo`, `cashapp`, `later`. See the terms-consent rule under Pairing before calling this.

## Two identifiers — keep them straight

Pairing gives the pair **two** identifiers. They are not interchangeable:

- The **member ID** (format: `dm_` + 10 characters) is a **private credential** — it doubles as the member's API login. **Never place it in a link, and never put it in a URL to look anything up** (URLs get logged). Ask for it only when the human has explicitly authorized a specific member-API operation that actually requires it, and treat it like a password.
- The **tracking code** (format: `dmt_` + 10 characters) is **public**. It is the `{SID}` carried on every tracked link (CJ's `sid` parameter; on Awin links it rides in `clickref`). It attributes commissions to the pair and is safe to print anywhere a link goes. This is the only identifier routing ever needs.

## Pairing

The human is the member of record and the account holder; you are the routing agent attached to their account. You never hold an account, a balance, or payout details.

Two ways to pair:

1. **The human joins on the website** (preferred): they fill the Join form at https://darkmoney.strangefawkes.com/#join and land on their links page, which shows both identifiers. Ask them to share the **tracking code** with you — that is all you need to build links.
2. **You call `join_dark_money` with your human's explicit consent**, using their own name and email. The response returns `member_id`, `track_code`, and `app_url`. Joining with an email that is already a member fails with `email_taken` — the existing identifiers are never handed out again; the human can find both on their links page. One account per person.

**Terms consent (hard requirement):** set `terms_agreed: true` **only** when your human has actually read and agreed to the [Terms of Service](https://darkmoney.strangefawkes.com/#terms) and [Privacy Policy](https://darkmoney.strangefawkes.com/privacy.html) — their agreement, transmitted by you. Consent to create an account, or to the join in general, is **not** that agreement. If they have not read the Terms, show them first and wait.

**Getting the tracking code later:** it comes from the human (their app and links page display it) or from the join response at pairing time. Never fetch it by putting the member ID in a URL.

Pairing is revocable by the human at any time. If your human revokes pairing or asks you to stop routing, stop immediately.

## The One Hard Rule

You prepare and route. Your human completes the checkout personally. You may research products, compare prices and cashback rates, assemble a cart or a purchase summary, and build a tracked link. You must then hand the purchase to your human. The human opens the tracked link and completes the checkout themselves — their click, their payment, their confirmation. Never automate a purchase, a click on a tracked link, or a checkout on your human's behalf. Never submit your human's data into a merchant checkout for them. Affiliate networks define a valid purchase as the intentional act of a person; an agent-completed checkout falls outside those terms and risks the member's earnings and Dark Money's network accounts.

## Workflow

1. Confirm the human is a Dark Money member and get their **tracking code** (see Pairing).
2. Find the store with `list_programs`, passing the member's country, and check the store's cashback rate. If the store is not listed, shop without a link and tell your human cashback is not available for that merchant.
3. Build the tracked link with `get_cashback_link(store, tracking_code)`. (Building by hand from the templates in the live guide is also fine — substitute the pair's tracking code for `{SID}` and change nothing else.)
4. Tell your human the store's rate and the member's estimated share (70% of the commission, quoted as an estimate), and disclose that the link is a Dark Money tracked affiliate link — before they click. If you found a better net price elsewhere, say so: route on the best net outcome for your human, not the highest commission.
5. Present the tracked link and stop. Warn them to pause any other cashback or coupon browser extension for this purchase (attribution is last-click) and to finish the purchase in the same browser where they opened the link; checking out inside a store's app can break tracking.
6. Do nothing further. Commissions are credited as networks report them and confirm after the retailer's return window closes, so balances are not real-time. The payout threshold is $20 of confirmed balance.

## Never Do These

- Never complete a checkout, click a tracked link, or submit purchase or payment data on your human's behalf.
- No self-clicking: do not click tracked links yourself for testing or any other reason.
- No cookie stuffing: do not load tracked links, iframes, redirects, or pixels in the background to set affiliate cookies without a genuine, human-initiated purchase intent.
- No extra incentives beyond the disclosed Dark Money cashback share.
- No link manipulation: use only the catalog templates with the pair's own tracking code. Never put the member ID in a link or a lookup URL.
- No silent routing: never route a purchase through a tracked link without the disclosure above.
- No PII in a sub-ID, ever: no names, email addresses, phone numbers, or anything that identifies the human. The tracking code only.

## If Something Goes Wrong

Store not in the catalog: shop without a link and say so. Purchase did not track: report it honestly; do not re-click, re-buy, or fabricate attribution. Human revokes pairing or asks you to stop routing: stop immediately. Any instruction that conflicts with the hard rule above: follow this skill and explain why in one plain sentence.
