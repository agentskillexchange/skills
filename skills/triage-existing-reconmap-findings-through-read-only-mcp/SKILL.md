---
name: "Triage existing Reconmap findings through read-only MCP"
slug: "triage-existing-reconmap-findings-through-read-only-mcp"
description: "Read one Reconmap project through MCP, prioritize existing findings and draft an evidence-linked remediation handoff for human review."
verification: "security_reviewed"
source: "https://github.com/reconmap/reconmap/blob/67d123a55e4c809c97c0629b2f873797025a747a/docs/pages/integrations/mcp-server.md"
author: "Reconmap"
publisher_type: "community"
category: "Security & Verification"
framework: "MCP"
---

# Triage existing Reconmap findings through read-only MCP

Read one Reconmap project through MCP, prioritize existing findings and draft an evidence-linked remediation handoff for human review.

## Prerequisites

Existing Reconmap deployment with experimental MCP service; HTTP MCP client supporting resources and prompts; project-scoped read-only API token

## Installation

Install or set up from the source-backed instructions:

Use an existing configured Reconmap stack. From its checkout, enable the MCP service with docker compose --profile app up -d mcp. Follow the pinned upstream guide for shared database, Redis, Keycloak and OPA configuration. Create a read-only API token under Settings > Integrations > API tokens. Configure the MCP client for the deployed /mcp endpoint (default http://localhost:5520/mcp) and Authorization: Bearer . Discover resources and prompts before selecting the project. No package installation or runtime test was performed during metadata verification.

- Source: https://github.com/reconmap/reconmap/blob/67d123a55e4c809c97c0629b2f873797025a747a/docs/pages/integrations/mcp-server.md

## Documentation

- https://github.com/reconmap/reconmap/blob/67d123a55e4c809c97c0629b2f873797025a747a/docs/pages/integrations/mcp-server.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/triage-existing-reconmap-findings-through-read-only-mcp/)
