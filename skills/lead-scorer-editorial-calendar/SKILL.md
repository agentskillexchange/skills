---
name: "Schedule approved LinkedIn posts with Lead Scorer"
slug: "lead-scorer-editorial-calendar"
description: "Plan a LinkedIn publishing calendar in Claude Code or Codex and schedule posts in Lead Scorer after the user approves each post, visual, and time."
category: "Calendar, Email & Productivity"
framework: "Claude Code"
verification: listed
source: "https://github.com/nymphar-ai/lead-scorer-plugin"
---

# Schedule approved LinkedIn posts with Lead Scorer

Use the editorial calendar skill when a team has drafts in its Lead Scorer workspace and wants to turn them into a LinkedIn publishing schedule from its AI agent. The skill reads the current calendar and eligible posts via the hosted MCP server. It takes account of existing slots, topics and visual formats when proposing dates. A team can review the copy, attachment and exact publication time together, before approving the schedule. Approved posts can then be published automatically at the selected times. The final calendar also shows drafts that still need a slot. The workflow requires a connected LinkedIn sender for scheduling. Users authenticate their own workspace through Lead Scorer OAuth.

## Installation

In Claude Code, install the upstream plugin from the publisher’s marketplace using the commands below. Reload the plugins or start a new session, complete the Lead Scorer connection and ask the editorial calendar skill to prepare a week of LinkedIn posts for review.

```sh
claude plugin marketplace add nymphar-ai/lead-scorer-plugin
claude plugin install lead-scorer-outreach@lead-scorer
```

For Codex, follow the installation commands in the [publisher’s repository](https://github.com/nymphar-ai/lead-scorer-plugin#readme).

## Source

[Official editorial calendar skill](https://github.com/nymphar-ai/lead-scorer-plugin/tree/main/plugins/lead-scorer-outreach/skills/editorial-calendar) · [MCP connection guide](https://lead-scorer.com/docs/mcp)
