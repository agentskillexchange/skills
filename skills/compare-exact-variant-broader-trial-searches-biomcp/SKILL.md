---
name: "Compare exact-variant and broader trial-registry searches with BioMCP"
slug: "compare-exact-variant-broader-trial-searches-biomcp"
description: "Screen trial-registry records in stages, compare exact-variant and broader gene/condition searches, and preserve source evidence and coverage gaps."
verification: "security_reviewed"
source: "https://github.com/genomoncology/biomcp/blob/main/skills/use-cases/09-trial-recruitment.md"
author: "GenomOncology"
publisher_type: "organization"
category: "Research & Scraping"
framework: "MCP"
---

# Compare exact-variant and broader trial-registry searches with BioMCP

Screen trial-registry records in stages, compare exact-variant and broader gene/condition searches, and preserve source evidence and coverage gaps.

## Prerequisites

MCP-capable client; BioMCP trial tool through search_tools and call_tool; network access to public registry sources

## Installation

Install or set up from the source-backed instructions:

Add https://biomcp.org/mcp as a remote MCP connector in a compatible client and complete the hosted service sign-in yourself; review its terms and source restrictions. Alternatively install the exact upstream PyPI package with uv tool install biomcp-cli, verify biomcp version, then run biomcp mcp-config and merge its generated stdio configuration into your client. The local server argument is serve. Load the current trial schema with search_tools before making calls. No installation or sign-in was performed during metadata review.

- Source: https://github.com/genomoncology/biomcp/blob/main/skills/use-cases/09-trial-recruitment.md

## Documentation

- https://biomcp.org/getting-started/use-the-mcp/

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/compare-exact-variant-broader-trial-searches-biomcp/)
