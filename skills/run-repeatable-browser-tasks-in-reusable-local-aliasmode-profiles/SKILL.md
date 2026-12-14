---
name: "Run repeatable browser tasks in reusable local AliasMode profiles"
slug: "run-repeatable-browser-tasks-in-reusable-local-aliasmode-profiles"
description: "Select a reusable local browser profile, run an authorized Playwright task through MCP, collect evidence, and close the browser safely."
github_stars: 484
verification: "security_reviewed"
source: "https://github.com/aliasmode/aliasmode"
author: "Xreacher / AliasMode"
publisher_type: "organization"
category: "Browser Automation"
framework: "MCP"
tool_ecosystem:
  github_repo: "aliasmode/aliasmode"
  github_stars: 484
---

# Run repeatable browser tasks in reusable local AliasMode profiles

Select a reusable local browser profile, run an authorized Playwright task through MCP, collect evidence, and close the browser safely.

## Prerequisites

AliasMode desktop beta and packaged MCP helper; local stdio MCP client; installed browser engine

## Installation

Install or set up from the source-backed instructions:

Install the official AliasMode desktop beta from https://github.com/aliasmode/aliasmode/releases/tag/v0.1.0-beta.79 using the asset for your OS. Select Local mode. Configure your MCP client with the packaged helper and args ["serve"]. Windows helper: %LOCALAPPDATA%AliasModealiasmode-mcp.exe; macOS: /Applications/AliasMode.app/Contents/MacOS/aliasmode-mcp; Linux: ~/.local/share/aliasmode/bin/aliasmode-mcp. Expand environment variables or ~ to an absolute path if your client requires it. Restart the client and list tools. Manual configuration avoids the optional setup command changing other client registrations. See the upstream README and the release-matched MCP catalog.

- Source: https://github.com/aliasmode/aliasmode

## Documentation

- https://github.com/aliasmode/aliasmode#readme

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/run-repeatable-browser-tasks-in-reusable-local-aliasmode-profiles/)
