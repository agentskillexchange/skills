---
name: "Triage a bounded feedback backlog through Quackback MCP"
slug: "triage-feedback-backlog-quackback-mcp"
description: "Inspect one Quackback board, propose status, owner and tag changes, then apply approved triage updates with readback and an activity-log handoff."
github_stars: 375
verification: "security_reviewed"
source: "https://github.com/QuackbackIO/quackback"
author: "QuackbackIO"
publisher_type: "organization"
category: "Integrations & Connectors"
framework: "MCP"
tool_ecosystem:
  github_repo: "QuackbackIO/quackback"
  github_stars: 375
---

# Triage a bounded feedback backlog through Quackback MCP

Inspect one Quackback board, propose status, owner and tag changes, then apply approved triage updates with readback and an activity-log handoff.

## Prerequisites

Existing Quackback workspace with MCP enabled; HTTP MCP client; scoped API key; teammate permissions for feedback search and approved triage

## Installation

Install or set up from the source-backed instructions:

Enable MCP in Admin > Settings > Developers > MCP on the existing workspace. Create a named API key with Feedback Read access and configure the HTTP MCP client URL as https://YOUR-WORKSPACE/api/mcp with an Authorization Bearer header supplied from a secret store or environment variable. Use the upstream client-specific configuration. For approved changes, obtain Feedback Read and write access within the teammate role. Do not embed the key in source control. Inspect available tools against the documented source before operating.

- Source: https://github.com/QuackbackIO/quackback

## Documentation

- https://feedback.quackback.io/hc/en/articles/74-mcp-server

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/triage-feedback-backlog-quackback-mcp/)
