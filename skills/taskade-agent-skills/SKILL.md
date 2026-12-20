---
name: "Taskade Agent Skills"
slug: "taskade-agent-skills"
description: "Official agent skills for Taskade: build, check and fix Taskade Genesis apps, AI agents and automations in your Taskade workspace through the hosted Taskade MCP server at https://www.taskade.com/mcp. Use them to launch an app from one sentence, copy an app kit, build an AI agent, fix automations and publish an app."
verification: "listed"
source: "https://github.com/taskade/skills"
category: "Calendar, Email & Productivity"
framework: "Claude Code"
tool_ecosystem:
  github_repo: "taskade/skills"
---

# Taskade Agent Skills

Taskade is a workspace for projects, AI agents and automations. Taskade Genesis builds a running app from one prompt. Taskade EVE is the AI builder inside Taskade. The official Taskade agent skills let a coding agent do this work in your own Taskade workspace.

Use the skills to:

- Launch a Taskade Genesis app from a goal in one sentence and get its live link.
- Build, check and fix a Taskade Genesis app.
- Build and test a custom AI agent.
- Find and fix automations, with a preview before each change.
- Copy an app kit into your workspace and make it yours.
- Publish an app with a backup first and a way back.

The skills call the hosted Taskade MCP server at https://www.taskade.com/mcp. You sign in with your Taskade account through OAuth, and you do not need an API key. The server works on every Taskade plan, Free included. For a client that only runs stdio servers, use `npx -y @taskade/mcp-server` with a personal access token in `TASKADE_API_KEY`.

## Installation

### Any agent

```bash
npx skills@1.11.0 add taskade/skills
```

The `skills` installer is a third-party npm package, and this command pins its version. Then add the server https://www.taskade.com/mcp to your agent and sign in.

### Claude Code

```bash
claude plugin marketplace add taskade/skills
claude plugin install taskade@taskade-skills
```

Then run `/mcp`, select taskade and sign in.

### Codex

```bash
codex plugin marketplace add taskade/skills
```

Then install Taskade from the plugin list in Codex.

## Setup and usage boundaries

You need a Taskade account. The skills are text and run no code of their own. Taskade tool calls go only to https://www.taskade.com/mcp, and the server reads and writes only the workspaces that your account can access. The skills ask for your yes before they copy an app kit, start a build or change an automation. A build that Taskade EVE runs spends AI credits of the workspace. The skill `taskade-publish-app` writes files to a local folder on your computer, and `taskade-spreadsheet-to-app` can write a local log file.

## Documentation

- [Taskade agent skills repository](https://github.com/taskade/skills) (MIT license)
- [Skills docs](https://www.taskade.com/docs/mcp/skills)
- [Hosted MCP server docs](https://www.taskade.com/docs/mcp)
