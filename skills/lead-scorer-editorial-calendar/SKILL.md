---
name: "Schedule approved LinkedIn posts with Lead Scorer"
slug: "lead-scorer-editorial-calendar"
description: "Plan a LinkedIn publishing calendar in Claude Code or Codex and schedule posts in Lead Scorer after the user approves each post, visual, and time."
github_stars: 0
verification: "listed"
source: "https://github.com/nymphar-ai/lead-scorer-plugin"
author: "nymphar.ai"
category: "Calendar, Email & Productivity"
framework: "Claude Code"
tool_ecosystem:
  github_repo: "nymphar-ai/lead-scorer-plugin"
  github_stars: 0
---

# Schedule approved LinkedIn posts with Lead Scorer

Use the editorial calendar skill when a team has drafts in its Lead Scorer workspace and wants to turn them into a LinkedIn publishing schedule from its AI agent. The skill reads the current calendar and eligible posts via the hosted MCP server. It takes account of existing slots, topics and visual formats when proposing dates. A team can review the copy, attachment and exact publication time together, before approving the schedule. Approved posts can then be published automatically at the selected times. The final calendar also shows drafts that still need a slot. The workflow requires a connected LinkedIn sender for scheduling. Users authenticate their own workspace through Lead Scorer OAuth.

Before scheduling, confirm the connected LinkedIn sender and show the user each post's final copy, attachment and exact publication datetime with its timezone or UTC offset. Schedule only the items and times the user approves. Read the calendar back after scheduling and compare it with the approved plan before reporting success. If a result is ambiguous or a post reports `publish_failed`, inspect its state and ask for review; do not retry publication automatically.

## Installation

Install or set up from the source-backed instructions:

claude plugin marketplace add nymphar-ai/lead-scorer-plugin
claude plugin install lead-scorer-outreach@lead-scorer

- Source: https://github.com/nymphar-ai/lead-scorer-plugin

## Source

[Official editorial calendar skill](https://github.com/nymphar-ai/lead-scorer-plugin/tree/main/plugins/lead-scorer-outreach/skills/editorial-calendar) · [MCP connection guide](https://lead-scorer.com/docs/mcp)
