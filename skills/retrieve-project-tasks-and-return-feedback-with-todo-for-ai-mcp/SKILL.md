---
name: "Retrieve project tasks and return completion feedback with Todo for AI MCP"
slug: "retrieve-project-tasks-and-return-feedback-with-todo-for-ai-mcp"
description: "Connect an MCP agent to a Todo for AI project, retrieve pending work, inspect task details, and return status updates with completion feedback."
github_stars: 1199
verification: "security_reviewed"
source: "https://github.com/todo-for-ai/todo-for-ai"
author: "Todo for AI Team"
publisher_type: "organization"
category: "Integrations & Connectors"
framework: "MCP"
tool_ecosystem:
  github_repo: "todo-for-ai/todo-for-ai"
  github_stars: 1199
  npm_package: "@todo-for-ai/mcp"
  npm_weekly_downloads: 152
---

# Retrieve project tasks and return completion feedback with Todo for AI MCP

Connect an MCP agent to a Todo for AI project, retrieve pending work, inspect task details, and return status updates with completion feedback.

## Prerequisites

Node.js 18+, npm/npx, MCP client, accessible Todo for AI API instance and API token

## Installation

Install or set up from the source-backed instructions:

Configure an MCP stdio subprocess with command npx and args ["-y","@todo-for-ai/mcp"]. Set TODO_API_TOKEN, TODO_API_BASE_URL (including /todo-for-ai/api/v1), and TODO_TRANSPORT=stdio in the client environment. Use an existing hosted or self-hosted API instance. Reconnect the client and inspect available tools before task calls.

- Source: https://github.com/todo-for-ai/todo-for-ai

## Documentation

- https://github.com/todo-for-ai/todo-for-ai-mcp/blob/main/README.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/retrieve-project-tasks-and-return-feedback-with-todo-for-ai-mcp/)
