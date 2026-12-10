---
name: "Inspect Kunavo Models and API Key Usage"
slug: "inspect-kunavo-models-and-key-usage"
description: "Use the Kunavo MCP tools to inspect available models, listed prices, spendable balance, and usage for the configured API key before choosing a model or reviewing costs."
github_stars: 0
verification: "listed"
source: "https://github.com/cooldk/kunavo-mcp"
author: "dk"
category: "Monitoring & Alerts"
framework: "MCP"
tool_ecosystem:
  github_repo: "cooldk/kunavo-mcp"
  github_stars: 0
  npm_package: "kunavo-mcp"
  npm_weekly_downloads: 108
---

# Inspect Kunavo Models and API Key Usage

Use this workflow when a user wants to know which Kunavo models their key can access, what those models currently list as their prices, what balance is available, or how much the configured key has spent. It uses the existing `list_models`, `get_balance`, and `get_usage` tools from the MIT-licensed Kunavo MCP server. The server runs locally over stdio and sends authorized API requests to Kunavo; it is not a hosted MCP endpoint.

## Inspect the current data

1. Confirm that the user's MCP client has the Kunavo server connected. Discover the client-prefixed tool names instead of assuming an identical prefix in every client. If the server or key is missing, explain the required setup; do not ask for a key in chat.
2. Call `list_models` to obtain the models available to this key. The server caches the model catalog for up to 60 seconds by default; describe the returned prices and availability with that freshness limit. Use the returned model IDs, endpoint types, prices, tiers, and capabilities. Do not substitute remembered prices or infer unsupported inputs from a model's name.
3. Call `get_balance` when the question concerns available spend. Keep the wallet balance, held amounts, available amount, and any returned limits distinct. Do not treat a historical usage total as the current balance. Monthly limit counters can lag by up to a minute, so they do not guarantee that the next request will be admitted.
4. For a usage question, identify the user's date range and call `get_usage` with `start_date` and `end_date` as UTC dates (`YYYY-MM-DD`), `bucket` as `day` or `hour`, and `by_model: true` when a per-model breakdown is needed. The tool has no individual-model filter argument; if you filter returned rows locally, state the filter and its scope. Report the UTC period and any local filtering alongside the returned totals. Usage covers the configured API key, not the account's other keys or every customer. An empty result is not proof that another key has no spend.
5. Distinguish a catalog's listed price from the amount actually charged in usage. If a request fails or a field is missing, retain that uncertainty instead of inventing a total. Report only the scope the API returned.

These three inspection tools are documented as free to call. Model generation uses a paid prepaid Kunavo balance; this workflow does not need to call `chat`, `generate_image`, `edit_image`, `generate_video`, or `generate_music`. Treat a later request to generate content as a separate task and disclose the applicable price before paid operations when required.

## Installation

Install or set up from the source-backed instructions:

claude mcp add kunavo -e KUNAVO_API_KEY=sk-kn-your-key -- npx -y kunavo-mcp

- Source: https://github.com/cooldk/kunavo-mcp

