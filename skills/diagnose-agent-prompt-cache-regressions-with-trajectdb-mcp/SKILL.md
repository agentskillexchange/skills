---
name: "Diagnose agent prompt-cache regressions with TrajectDB MCP"
slug: "diagnose-agent-prompt-cache-regressions-with-trajectdb-mcp"
description: "Inspect existing agent traces through MCP, identify prompt-prefix discontinuities, and report cache-regression evidence with trace and step references."
verification: "security_reviewed"
source: "https://github.com/future-agi/trajectdb/blob/6316bdf3d73cd36cf9a3c79daccea539f335533d/docs/reference/mcp.md"
author: "Future AGI"
publisher_type: "organization"
category: "Runbooks & Diagnostics"
framework: "MCP"
---

# Diagnose agent prompt-cache regressions with TrajectDB MCP

Inspect existing agent traces through MCP, identify prompt-prefix discontinuities, and report cache-regression evidence with trace and step references.

## Prerequisites

Existing TrajectDB server with recorded spans and prompt history; ordinary-JSON HTTP MCP host or compatible adapter; trajectdb_query_sql; read-only role with project/tenant grants

## Installation

Install or set up from the source-backed instructions:

Have the operator provision TrajectDB using the upstream installation guide and configure authentication and existing trace ingestion first. This skill does not deploy a server or install the optional npm SDK. Configure the MCP host for POST to the approved server /mcp endpoint with Content-Type application/json and a bearer key held in its secret store. Use a distinct read-only role with explicit tenant/table scope, HTTPS for remote access, and an adapter if the host requires SSE or stdio. Initialize, send notifications/initialized, inspect tools/list, and confirm trajectdb_query_sql is available before starting.

- Source: https://github.com/future-agi/trajectdb/blob/6316bdf3d73cd36cf9a3c79daccea539f335533d/docs/reference/mcp.md

## Documentation

- https://github.com/future-agi/trajectdb/blob/6316bdf3d73cd36cf9a3c79daccea539f335533d/docs/sql/atql-and-ai-queries.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/diagnose-agent-prompt-cache-regressions-with-trajectdb-mcp/)
