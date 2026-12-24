---
name: "Prepare an Antigravity quota handoff plan through read-only MCP"
slug: "prepare-antigravity-quota-handoff-plan-read-only-mcp"
description: "Read masked Antigravity account quota and connection status through Context Viewer MCP, then draft a handoff plan without switching accounts or restarting clients."
github_stars: 3792
verification: "security_reviewed"
source: "https://github.com/elvisc06/antigravity-context-viewer"
author: "elvisc06"
publisher_type: "individual"
category: "Monitoring & Alerts"
framework: "MCP"
tool_ecosystem:
  github_repo: "elvisc06/antigravity-context-viewer"
  github_stars: 3792
---

# Prepare an Antigravity quota handoff plan through read-only MCP

Read masked Antigravity account quota and connection status through Context Viewer MCP, then draft a handoff plan without switching accounts or restarting clients.

## Prerequisites

Node.js >=22.4; local Antigravity Context Viewer with configured account state; MCP client

## Installation

Install or set up from the source-backed instructions:

Obtain and inspect the upstream repository or release. For desktop setup, upstream documents node cli.js install-plugin and node cli.js status; use an existing configured installation for this workflow. In the MCP client register node with the absolute path to sidecars/panel/mcp-entry.mjs, set AG_METER_REMOTE_MCP=1 and AG_METER_ALLOW_REMOTE_SWITCH=0, and set AG_METER_STATE_DIR only when needed to select the existing host state. Confirm get_accounts_quota and get_remote_switch_status are available and mutation tools are absent before use.

- Source: https://github.com/elvisc06/antigravity-context-viewer

## Documentation

- https://github.com/elvisc06/antigravity-context-viewer/blob/538d055febe18e5283a1eea1abf04798b71c8359/sidecars/panel/mcp-entry.mjs

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/prepare-antigravity-quota-handoff-plan-read-only-mcp/)
