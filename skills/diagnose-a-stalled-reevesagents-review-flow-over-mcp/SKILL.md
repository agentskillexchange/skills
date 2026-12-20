---
name: "Diagnose a stalled ReevesAgents review flow over MCP"
slug: "diagnose-a-stalled-reevesagents-review-flow-over-mcp"
description: "Inspect one existing ReevesAgents flow, its commit-bound review state, pending dispatch and incident records, then hand off a diagnosis without advancing the flow."
github_stars: 410
verification: "security_reviewed"
source: "https://github.com/EschatiaLabs/reevesagents"
author: "Mert Kaya / Eschatia Labs"
publisher_type: "community"
category: "Runbooks & Diagnostics"
framework: "MCP"
tool_ecosystem:
  github_repo: "EschatiaLabs/reevesagents"
  github_stars: 410
  npm_package: "reevesagents"
  npm_weekly_downloads: 712
---

# Diagnose a stalled ReevesAgents review flow over MCP

Inspect one existing ReevesAgents flow, its commit-bound review state, pending dispatch and incident records, then hand off a diagnosis without advancing the flow.

## Prerequisites

Full ReevesAgents Agent Control MCP server; MCP-capable host; Node.js >=22.12; supported terminal multiplexer; existing configured coding CLIs and flow

## Installation

Install or set up from the source-backed instructions:

Install npm install -g reevesagents; run reevesagents doctor. On a Claude Code host run reevesagents attach cc --tools full and restart the host. Follow docs/mcp.md for other supported hosts. Use an existing run ID and the read-only flow/status/incident tools; core-only registration lacks these tools. Do not launch a new team for this diagnostic.

- Source: https://github.com/EschatiaLabs/reevesagents

## Documentation

- https://github.com/EschatiaLabs/reevesagents/blob/7d1c4cec366df1699d522792ef84e7268183c9f0/docs/mcp.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/diagnose-a-stalled-reevesagents-review-flow-over-mcp/)
