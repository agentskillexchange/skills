---
name: "Validate ontology-grounded SQL answers with NVIDIA Auto Ontology"
slug: "validate-ontology-grounded-sql-answers-nvidia-auto-ontology"
description: "Check readiness, resolve business terms, ask a question, and validate generated SQL, returned rows and answer claims through the upstream ontology query skill."
github_stars: 20730
verification: "security_reviewed"
source: "https://github.com/NVIDIA/auto-ontology"
author: "NVIDIA"
publisher_type: "organization"
category: "Data Extraction & Transformation"
framework: "MCP"
tool_ecosystem:
  github_repo: "NVIDIA/auto-ontology"
  github_stars: 20730
---

# Validate ontology-grounded SQL answers with NVIDIA Auto Ontology

Check readiness, resolve business terms, ask a question, and validate generated SQL, returned rows and answer claims through the upstream ontology query skill.

## Prerequisites

uv/uvx; MCP-capable agent client; running Auto Ontology deployment with compiled semantic layer, authorized database connection and configured reasoning model

## Installation

Install or set up from the source-backed instructions:

Use an existing Auto Ontology deployment; setup is a prerequisite, outside this query workflow. Read skills/nvidia-ontology-query/SKILL.md and references/query-validation.md in the upstream repository. Start the bridge: AUTO_ONTOLOGY_API_URL=https://YOUR-DEPLOYMENT uvx --from "git+https://github.com/NVIDIA/auto-ontology.git#subdirectory=mcp" auto-ontology-mcp . Configure your MCP client with the bridge URL ending in /mcp, restart the client and complete upstream user authorization. See docs/mcp.md for public URL configuration and deployment-specific authentication. No installation or authorization was performed during intake.

- Source: https://github.com/NVIDIA/auto-ontology

## Documentation

- https://github.com/NVIDIA/auto-ontology/blob/main/skills/nvidia-ontology-query/SKILL.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/validate-ontology-grounded-sql-answers-nvidia-auto-ontology/)
