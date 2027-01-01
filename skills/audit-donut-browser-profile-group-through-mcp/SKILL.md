---
name: "Audit a Donut Browser profile group through MCP"
slug: "audit-donut-browser-profile-group-through-mcp"
description: "Inventory an authorized Donut Browser group or tag through MCP, follow pagination, and return profile states and configuration gaps before scheduling browser work."
verification: "security_reviewed"
source: "https://github.com/donutbrowser/donutbrowser/blob/2becc0a5f8ae36dc517961e24e91261a038c8d61/src-tauri/src/mcp_server.rs"
author: "Donut Browser contributors"
publisher_type: "community"
category: "Browser Automation"
framework: "MCP"
---

# Audit a Donut Browser profile group through MCP

Inventory an authorized Donut Browser group or tag through MCP, follow pagination, and return profile states and configuration gaps before scheduling browser work.

## Prerequisites

Donut Browser desktop app with existing Wayfern profiles; connected MCP client; list_profiles and get_profile tools

## Installation

Install or set up from the source-backed instructions:

Download and install the appropriate supported desktop asset from https://github.com/donutbrowser/donutbrowser/releases/tag/v0.39.0 and verify it against the release SHA256SUMS.txt. Configure the MCP client with the app-provided connection flow and generated credentials; keep the desktop connected. Inspect installed list_profiles/get_profile schemas before invocation. No npm or pip package is required for this MCP inventory workflow.

- Source: https://github.com/donutbrowser/donutbrowser/blob/2becc0a5f8ae36dc517961e24e91261a038c8d61/src-tauri/src/mcp_server.rs

## Documentation

- https://github.com/donutbrowser/donutbrowser/blob/2becc0a5f8ae36dc517961e24e91261a038c8d61/README.md#automation-and-ai-agents

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/audit-donut-browser-profile-group-through-mcp/)
