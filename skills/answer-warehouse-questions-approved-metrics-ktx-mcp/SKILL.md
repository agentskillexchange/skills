---
name: "Answer warehouse questions with approved metrics through Ktx MCP"
slug: "answer-warehouse-questions-approved-metrics-ktx-mcp"
description: "Discover warehouse context, query approved metrics, validate result grain and return source-backed analytics through Ktx MCP."
verification: "security_reviewed"
source: "https://github.com/Kaelio/ktx/blob/86e18c635bef273eaf7d320129743383cfed05b6/packages/cli/src/skills/analytics/SKILL.md"
author: "Kaelio"
publisher_type: "organization"
category: "Data Extraction & Transformation"
framework: "MCP"
---

# Answer warehouse questions with approved metrics through Ktx MCP

Discover warehouse context, query approved metrics, validate result grain and return source-backed analytics through Ktx MCP.

## Prerequisites

Node.js >=22.22.0; @kaelio/ktx; configured SQL warehouse and context; model and embedding backend; MCP-capable agent client

## Installation

Install or set up from the source-backed instructions:

Install npm install -g @kaelio/ktx@0.18.14. With a human at the keyboard run ktx setup to configure the authorized project, data sources, model and embeddings. For automated setup use the pinned upstream skills/ktx/SKILL.md non-interactive procedure. Run ktx status, install the chosen client integration with ktx setup --agents --target , preserve existing client configuration and follow the printed MCP startup instructions. HTTP clients require ktx mcp start --project-dir ; Claude Desktop uses generated stdio configuration.

- Source: https://github.com/Kaelio/ktx/blob/86e18c635bef273eaf7d320129743383cfed05b6/packages/cli/src/skills/analytics/SKILL.md

## Documentation

- https://docs.kaelio.com/ktx/docs/integrations/agent-clients

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/answer-warehouse-questions-approved-metrics-ktx-mcp/)
