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

Install the Loglane investigation skill by copying skills/loglane from the linked upstream repository into the agent's skills directory. For Streamable HTTP, append /mcp to the verified HTTPS origin of your existing Loglane deployment. Store a read/query-only API key in the client's secret store for bearer authentication. An ingest token cannot query. Confirm searchTools finds telemetryQuery before querying a short staging interval.

- Source: https://github.com/coreplanelabs/loglane/blob/4f4c107a66a9152ba8463eb99230e5c4aba5be33/skills/loglane/SKILL.md

## Documentation

- https://loglane.dev/docs/agents/mcp

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/investigate-production-regressions-with-loglane-telemetry-over-mcp/)
