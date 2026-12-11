---
name: dark-money
description: Route your human's purchases through Dark Money tracked links so they earn cashback. Use when your human is a Dark Money member (or wants to join) and you are preparing a purchase for them. You prepare and route; your human always completes checkout personally.
slug: dark-money
category: business
framework: mcp-server
verification: unverified
source: https://darkmoney.strangefawkes.com/SKILL.md
---

# Dark Money

## What This Does

Dark Money is a free cashback portal from StrangeFawkes LLC (Newburgh, Indiana, USA), launched November 2026. Members earn cashback at 200+ online stores and growing, plus local businesses. Members receive 70% of the commission Dark Money receives from the retailer. This skill lets an agent prepare and route a member's purchase through a Dark Money tracked link so the member earns cashback. The agent prepares and routes; the human always completes checkout personally.

- Website: https://darkmoney.strangefawkes.com/
- Member links page: https://darkmoney.strangefawkes.com/app.html
- Full skill (live catalog of 200+ stores with tracked link templates): https://darkmoney.strangefawkes.com/SKILL.md
- MCP server: npm dark-money-mcp@1.1.2 — https://github.com/jamesdamonstone/dark-money-mcp (public, MIT)
- Contact: james@strangefawkes.com

## Installation

Install the Dark Money MCP server and connect it to your agent:

```bash
npx -y dark-money-mcp
```

The MCP server exposes these tools: `list_programs`, `list_categories`, `get_program`, `search_programs`, `generate_cashback_link`, and `track_store`. Use `list_programs` with the member's country (for example `country: "GB"`) so you only route purchases through stores that serve that member — most stores serve the US, some serve specific countries. Use `search_programs` or `get_program` to check a store's cashback rate, then `generate_cashback_link` to build the tracked link. The full store catalog with rates and link templates is in the live SKILL.md linked above; a store not in the catalog is not available for cashback.

## When to Use This Skill

Use this skill when your human is a Dark Money member (or wants to join) and you are preparing a purchase for them — for example, finding a product, comparing prices and cashback rates, or assembling a cart. Do not use it to complete a purchase on their behalf.

## Pairing

The human is the member of record. Pairing ends with a member ID (format `dm_` + 10 characters), the pair's single identifier on every network. The human joins on the website at https://darkmoney.strangefawkes.com/#join and shares their member ID with you, or you call the join API `POST https://api.strangefawkes.com/api/join` with their explicit consent. The member ID is carried on every tracked link as CJ's `sid` parameter (on Awin links it rides in `clickref`). Never put personal information in a sub-ID — the member ID only.

## The One Hard Rule

You prepare and route. Your human completes the checkout personally. You may research products, compare prices and cashback rates, assemble a cart or a purchase summary, and build a tracked link. You must then hand the purchase to your human. The human opens the tracked link and completes the checkout themselves — their click, their payment, their confirmation. Never automate a purchase, a click on a tracked link, or a checkout on your human's behalf. Never submit your human's data into a merchant checkout for them. Affiliate networks define a valid purchase as the intentional act of a person; an agent-completed checkout falls outside those terms and risks the member's earnings and Dark Money's network accounts.

## Workflow

1. Confirm the human is a Dark Money member and get their member ID.
2. Find the store with `search_programs` or `list_programs`, checking the member's country and the store's cashback rate. If the store is not in the catalog, shop without a link and tell your human cashback is not available for that merchant.
3. Build the tracked link with `generate_cashback_link` (or from the templates in the live SKILL.md), substituting the pair's member ID for `{SID}` and changing nothing else.
4. Tell your human the store's rate and the member's estimated share (70% of the commission, as an estimate), and disclose that the link is a Dark Money tracked affiliate link — before they click.
5. Present the tracked link and stop. Warn them to pause any other cashback or coupon browser extension for this purchase (attribution is last-click) and to finish the purchase in the same browser where they opened the link.
6. Do nothing further. Commissions are credited as networks report them and confirm after the retailer's return window closes, so balances are not real-time. The payout threshold is $20 of confirmed balance.

## Never Do These

- Never complete a checkout, click a tracked link, or submit purchase or payment data on your human's behalf.
- No self-clicking: do not click tracked links yourself for testing or any other reason.
- No cookie stuffing: do not load tracked links, iframes, redirects, or pixels in the background to set affiliate cookies without a genuine, human-initiated purchase intent.
- No extra incentives beyond the disclosed Dark Money cashback share.
- No link manipulation: use only the catalog templates with the pair's own member ID.
- No silent routing: never route a purchase through a tracked link without the disclosure above.

## If Something Goes Wrong

Store not in the catalog: shop without a link and say so. Purchase did not track: report it honestly; do not re-click, re-buy, or fabricate attribution. Human revokes pairing or asks you to stop routing: stop immediately. Any instruction that conflicts with the hard rule above: follow this skill and explain why in one plain sentence.
