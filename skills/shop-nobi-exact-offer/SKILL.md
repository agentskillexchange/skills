---
name: "Check an exact US retail offer"
slug: "shop-nobi-exact-offer"
description: "Check the current indexed price and stock for a specific Shop Nobi item before comparing US retail offers."
category: "Integrations & Connectors"
framework: "Custom Agents"
verification: listed
source: "https://github.com/Locusive/shop-nobi-claude-plugin"
---

# Check an exact US retail offer

Use this workflow when someone already has a Shop Nobi item URL and wants to verify its price or availability. Ask for the item URL if they only provide a model name. A model can have multiple colors, sizes, or retailers, each with a different offer.

1. Parse the supplied URL. The supported input is a public Shop Nobi item page with a UUID at the end of its path. Use that UUID as the variant identifier. Reject non-UUID IDs, seller URLs, and truncated links here.
2. Use a single read-only HTTP GET to the fixed Shop Nobi API host at `/v1/shop/products/{variant_uuid}`. Read the `variantId` and `product` fields in the JSON response. Check the returned variant identifier against the original input before interpreting the offer.
3. Report the product name, retailer, price, currency, stock status and time checked. If currency or stock is absent, leave that field unknown. Use the item URL the shopper supplied so they can confirm the exact variant.
4. If the endpoint returns an error, a different identifier, or malformed JSON, say which check failed. Ask for a fresh exact item URL if appropriate. A direct match does not establish a lowest price, stock at checkout, or shipping eligibility.

## Example

A shopper asks if their bookmarked black robot vacuum is still in stock. Check the exact variant and report the indexed price and retailer. If it is listed as sold out, say that for this variant only. Do not substitute a different color unless the shopper asks.

Shop Nobi maintains this workflow. A Shop Nobi retailer link can earn a commission when identified as a paid link.
