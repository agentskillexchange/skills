---
name: "gptenv x402 Checks"
slug: "gptenv-x402-checks"
description: "Find and preview gptenv x402 checks for structured data, invoice reconciliation, CI timing, and publishing QA. Use when a user wants to see what a check returns or buy a custom result with USDC on Base."
github_stars: 0
verification: "listed"
source: "https://github.com/gptenv/x402-services"
author: "gptenv"
category: "Data Extraction & Transformation"
framework: "MCP"
tool_ecosystem:
  github_repo: "gptenv/x402-services"
  github_stars: 0
---

# gptenv x402 Checks

Use this skill to find deterministic checks for a structured-data task, inspect a free worked example, and verify checkout terms before a paid request.

## Installation

Add this Streamable HTTP endpoint to your MCP client:

```json
{
  "mcpServers": {
    "gptenv-x402-service-catalog": {
      "url": "https://gptenv-x402-catalog.defcronyke.workers.dev/mcp"
    }
  }
}
```

For host-specific setup, use the [MCP setup instructions](https://github.com/gptenv/x402-services#find-services-over-mcp). The endpoint supplies discovery and worked results without asking for a wallet.


## Find a route for the task

Connect an MCP client over Streamable HTTP to `https://gptenv-x402-catalog.defcronyke.workers.dev/mcp`. Call `find_services` with a short task query such as `{"query":"match invoice to purchase order receipt","limit":5}`. Confirm the best candidate with `get_service` and its `slug`. Both tools are free. The second returns the request schema, a synthetic request and result, and URLs for the paid endpoint and browser checkout.

Without MCP, use the [storefront](https://gptenv-x402-catalog.defcronyke.workers.dev/) or read the [x402 manifest](https://gptenv-x402-catalog.defcronyke.workers.dev/.well-known/x402). Confirm that the selected service performs the needed check. Use its worked result to explain expected output. Send only the minimum fields needed for a real request.

## Preview price with an unsigned request

Use the exact POST URL and JSON schema for the chosen check. This invoice example requires curl and jq.

```sh
catalog=https://gptenv-x402-catalog.defcronyke.workers.dev
service=invoice-three-way-match
request=$(curl -fsS "$catalog/$service/example" | jq -ce '.request')
curl -sS --fail-with-body -X POST "$catalog/$service/v1/check" \
  -H 'Content-Type: application/json' --data-binary "$request"
```

HTTP 402 is the expected response for a valid unpaid quote. The command preserves the JSON quote and exits with curl status 22. Inspect `accepts[]` for scheme `exact`, network `eip155:8453`, amount `40000` and the Base USDC contract `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`. The price is 0.04 USDC per custom request. Verify `payTo` against the same route in the live manifest and confirm the quote's `resource.url` matches the selected endpoint.

## Buy one result when authorized

Use the returned browser checkout or the published [AgentCash workflow](https://github.com/gptenv/x402-services#agentcash-cli) with an existing funded wallet. Require the buyer's authorization before signing or sending payment. Use one request with exact Base USDC terms and a 0.04 USDC cap. Preserve the quote's `resource` and Bazaar discovery extension when using a custom x402 V2 client.

Save the `Payment-Response` receipt and return the service result. If the response is lost or payment is uncertain, reconcile the wallet or receipt before attempting another payment.

## Find the offline commerce QA download

Call the free MCP tool `get_commerce_kit` when the user needs reusable local CSV and inventory checks. It returns the ZIP’s checksum, checkout URL, and exact x402 GET endpoint. The kit costs **49 USDC on Base**. Show the price and purchase options first, and obtain authorization for the whole amount before buying. Save the ZIP and receipt, then verify the file checksum. The [WURK listing](https://wurk.fun/store/05126bad-2c6b-4b87-a717-69d2cf492bf2) also offers delivery through order chat.

For unattended retrieval after explicit approval, use the catalog's [ZIP buyer command](https://github.com/gptenv/x402-services#download-the-offline-commerce-qa-kit). Run its free quote first. The purchase command checks the exact 49 USDC offer, saves a checksum-verified ZIP to a new file, and prints the Base receipt.
