---
name: "Load workspace-scoped playbooks on demand through AgentRQ MCP"
slug: "load-workspace-scoped-playbooks-on-demand-agentrq-mcp"
description: "Find the playbook enabled for an AgentRQ workspace, load its SKILL.md and needed references, and return a source-specific task handoff."
github_stars: 1205
verification: "security_reviewed"
source: "https://github.com/agentrq/agentrq"
author: "AgentRQ / Contextual, Inc."
publisher_type: "organization"
category: "Templates & Workflows"
framework: "MCP"
tool_ecosystem:
  github_repo: "agentrq/agentrq"
  github_stars: 1205
---

# Load workspace-scoped playbooks on demand through AgentRQ MCP

Find the playbook enabled for an AgentRQ workspace, load its SKILL.md and needed references, and return a source-specific task handoff.

## Prerequisites

AgentRQ workspace with reviewed skills already enabled; compatible MCP client; workspace-scoped connection and credentials

## Installation

Install or set up from the source-backed instructions:

Connect an MCP client to the workspace address and token supplied by the operator in AgentRQ. Use an existing server; separate self-host setup requires Docker/Compose and the OAuth configuration documented in docs/SETUP_QUICK_START.md. Before invocation, the operator enables a reviewed skill for both the account and this workspace. Discover the installed server's tools and use help for current payload schemas.

- Source: https://github.com/agentrq/agentrq

## Documentation

- https://github.com/agentrq/agentrq/blob/b835d8daf0f5e7d2693a9077703c91f3c2d10c38/docs/SKILLS.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/load-workspace-scoped-playbooks-on-demand-agentrq-mcp/)
