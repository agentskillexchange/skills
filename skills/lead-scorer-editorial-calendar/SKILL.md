---
name: "Schedule approved LinkedIn posts with Lead Scorer"
slug: "lead-scorer-editorial-calendar"
description: "Plan a LinkedIn publishing calendar in Claude Code or Codex and schedule posts in Lead Scorer after the user approves each post, visual, and time."
verification: "listed"
source: "https://github.com/nymphar-ai/lead-scorer-plugin"
category: "Calendar, Email & Productivity"
framework: "Claude Code"
tool_ecosystem:
  github_repo: "nymphar-ai/lead-scorer-plugin"
---

# Schedule approved LinkedIn posts with Lead Scorer

Use the editorial calendar skill when a team has drafts in its Lead Scorer workspace and wants to turn them into a LinkedIn publishing schedule from its AI agent. The skill reads the current calendar and eligible posts via the hosted MCP server. It takes account of existing slots, topics and visual formats when proposing dates. A team can review the copy, attachment and exact publication time together, before approving the schedule. Approved posts can then be published automatically at the selected times. The final calendar also shows drafts that still need a slot. The workflow requires a connected LinkedIn sender for scheduling. Users authenticate their own workspace through Lead Scorer OAuth.

Before scheduling, confirm the connected LinkedIn sender and show the user each post's final copy, attachment and exact publication datetime with its timezone or UTC offset. Schedule only the items and times the user approves. Read the calendar back after scheduling and compare it with the approved plan before reporting success. If a result is ambiguous or a post reports `publish_failed`, inspect its state and ask for review; do not retry publication automatically.

## Installation

In Claude Code, install the upstream plugin from the publisher’s marketplace using the commands below. Reload the plugins or start a new session, complete the Lead Scorer connection and ask the editorial calendar skill to prepare a week of LinkedIn posts for review.

```sh
claude plugin marketplace add nymphar-ai/lead-scorer-plugin
claude plugin install lead-scorer-outreach@lead-scorer
```

For Codex, follow the installation commands in the [publisher’s repository](https://github.com/nymphar-ai/lead-scorer-plugin#readme).

This installs the full Lead Scorer Outreach plugin, which currently bundles 32 skills and a hosted MCP connection for broader CRM and outreach workflows. Some features require existing entitlements or use credits. Installing the plugin does not authorize a purchase, an additional channel connection or external outreach; obtain separate user approval for those actions.

## Source

[Official editorial calendar skill](https://github.com/nymphar-ai/lead-scorer-plugin/tree/main/plugins/lead-scorer-outreach/skills/editorial-calendar) · [MCP connection guide](https://lead-scorer.com/docs/mcp)
