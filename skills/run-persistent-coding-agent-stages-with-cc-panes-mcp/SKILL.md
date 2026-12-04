---
name: "Run persistent coding-agent stages with CC-Panes MCP"
slug: "run-persistent-coding-agent-stages-with-cc-panes-mcp"
description: "Coordinate a bounded coding task through persistent MCP stages, parallel workers, operator approval checkpoints and schema-checked result handoffs."
github_stars: 568
verification: "security_reviewed"
source: "https://github.com/wuxiran/cc-pane"
author: "wuxiran"
publisher_type: "community"
category: "Developer Tools"
framework: "MCP"
tool_ecosystem:
  github_repo: "wuxiran/cc-pane"
  github_stars: 568
---

# Run persistent coding-agent stages with CC-Panes MCP

Coordinate a bounded coding task through persistent MCP stages, parallel workers, operator approval checkpoints and schema-checked result handoffs.

## Prerequisites

CC-Panes v0.13.8 desktop app; bundled ccpanes MCP; installed and authenticated supported coding-agent CLI such as Claude Code or Codex; registered local project

## Installation

Install or set up from the source-backed instructions:

Download the matching v0.13.8 desktop installer from https://github.com/wuxiran/cc-pane/releases/tag/v0.13.8 and install CC-Panes. Install and authenticate Claude Code or Codex separately. Create a workspace, register the project, and launch the leader session inside CC-Panes. Confirm the injected ccpanes MCP exposes create_workflow, get_workflow_status and approve_stage. Follow the pinned staged-workflow documentation; this workflow requires the desktop orchestration service.

- Source: https://github.com/wuxiran/cc-pane

## Documentation

- https://github.com/wuxiran/cc-pane/blob/v0.13.8/docs/114-staged-workflow.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/run-persistent-coding-agent-stages-with-cc-panes-mcp/)
