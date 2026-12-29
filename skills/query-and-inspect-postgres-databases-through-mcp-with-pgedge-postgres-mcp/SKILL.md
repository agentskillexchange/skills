---
name: "Query and inspect Postgres databases through MCP with pgEdge Postgres MCP"
slug: "query-and-inspect-postgres-databases-through-mcp-with-pgedge-postgres-mcp"
description: "Connect an MCP client to PostgreSQL databases for schema discovery, safe querying, and database inspection through a documented pgEdge MCP server and agent client workflow."
github_stars: 165
verification: "security_reviewed"
source: "https://github.com/pgEdge/pgedge-postgres-mcp"
author: "pgEdge"
publisher_type: "organization"
category: "Data Extraction & Transformation"
framework: "MCP"
tool_ecosystem:
  github_repo: "pgEdge/pgedge-postgres-mcp"
  github_stars: 165
---

# Query and inspect Postgres databases through MCP with pgEdge Postgres MCP

Connect an MCP client to PostgreSQL databases for schema discovery, safe querying, and database inspection through a documented pgEdge MCP server and agent client workflow.

## Prerequisites

PostgreSQL database, Python or Docker deployment environment, MCP-compatible client

## Installation

Install or set up from the source-backed instructions:

Configure pgEdge MCP using the upstream Docker stdio quick start, a reviewed image and a test PostgreSQL database. Use a restricted read-only role and set allow_writes: false for that connection. Confirm the effective role and inspect pg://system_info for write access before running SELECT 1. Stop if permissions are unclear. Connectivity does not prove write denial.

- Source: https://github.com/pgEdge/pgedge-postgres-mcp

## Documentation

- https://docs.pgedge.com/pgedge-postgres-mcp-server

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/query-and-inspect-postgres-databases-through-mcp-with-pgedge-postgres-mcp/)
