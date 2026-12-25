---
name: "Investigate production regressions with Loglane telemetry over MCP"
slug: "investigate-production-regressions-with-loglane-telemetry-over-mcp"
description: "Correlate service errors, traces and deploy markers through Loglane MCP, then return a read-only diagnosis with reproducible queries and code context."
verification: "security_reviewed"
source: "https://github.com/coreplanelabs/loglane/blob/4f4c107a66a9152ba8463eb99230e5c4aba5be33/skills/loglane/SKILL.md"
author: "Coreplane Labs / Polylane"
publisher_type: "organization"
category: "Monitoring & Alerts"
framework: "MCP"
---

# Investigate production regressions with Loglane telemetry over MCP

Correlate service errors, traces and deploy markers through Loglane MCP, then return a read-only diagnosis with reproducible queries and code context.

## Prerequisites

MCP-capable agent, installed Loglane investigation skill, existing instrumented Loglane deployment, workspace API key with Read and Query scopes, optional repository context

## Installation

Install or set up from the source-backed instructions:

Install with npx skills add coreplanelabs/loglane and select the loglane investigation skill, or copy skills/loglane from the upstream repository into the agent skills directory. Connect the deployment MCP endpoint https:///mcp using Streamable HTTP and an Authorization: Bearer llk_... header. Create an explicitly read-only API key with Read and Query scopes in Settings → API keys; an ingest token cannot query. This workflow assumes telemetry is already arriving and does not deploy or configure Loglane infrastructure.

- Source: https://github.com/coreplanelabs/loglane/blob/4f4c107a66a9152ba8463eb99230e5c4aba5be33/skills/loglane/SKILL.md

## Documentation

- https://loglane.dev/docs/agents/mcp

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/investigate-production-regressions-with-loglane-telemetry-over-mcp/)
