---
name: "Revise and verify multipage Draw.io diagrams through MCP"
slug: "revise-verify-multipage-drawio-diagrams-through-mcp"
description: "Inspect and revise a selected Draw.io document and page through MCP, verify its cells and connections, then save and export an editable diagram preview."
github_stars: 1503
verification: "security_reviewed"
source: "https://github.com/lgazo/drawio-mcp-server"
author: "Ladislav Gazo"
publisher_type: "individual"
category: "Image & Creative Automation"
framework: "MCP"
tool_ecosystem:
  github_repo: "lgazo/drawio-mcp-server"
  github_stars: 1503
  npm_package: "drawio-mcp-server"
  npm_weekly_downloads: 1251
---

# Revise and verify multipage Draw.io diagrams through MCP

Inspect and revise a selected Draw.io document and page through MCP, verify its cells and connections, then save and export an editable diagram preview.

## Prerequisites

Node.js 22+, MCP-compatible host, drawio-mcp-server 2.5.0, browser connected to the built-in Draw.io editor

## Installation

Install or set up from the source-backed instructions:

Configure an MCP host command as npx with args ["-y", "drawio-mcp-server@2.5.0", "--editor"]. Restart the host, open http://localhost:3000/, and open the intended Draw.io diagram. Use list-documents and list-pages to obtain document and page selectors before editing. Node.js 22+ follows the upstream README recommendation.

- Source: https://github.com/lgazo/drawio-mcp-server

## Documentation

- https://github.com/lgazo/drawio-mcp-server/blob/7d7f95d9ad84d84070f3bc22f77d645c719777e7/TOOLS.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/revise-verify-multipage-drawio-diagrams-through-mcp/)
