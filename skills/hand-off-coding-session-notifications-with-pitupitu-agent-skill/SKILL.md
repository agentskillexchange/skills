---
name: "Hand off coding-session notifications with the Pitupitu agent skill"
slug: "hand-off-coding-session-notifications-with-pitupitu-agent-skill"
description: "Use Pitupitu’s native agent skill to identify a Herdr coding session, follow completion or intervention notifications, and return the session to view when the operator resumes."
verification: "security_reviewed"
source: "https://github.com/klarluft/pitupitu/blob/main/skill/SKILL.md"
author: "klarluft"
publisher_type: "community"
category: "Developer Tools"
framework: "Multi-Framework"
---

# Hand off coding-session notifications with the Pitupitu agent skill

Use Pitupitu’s native agent skill to identify a Herdr coding session, follow completion or intervention notifications, and return the session to view when the operator resumes.

## Prerequisites

Pitupitu CLI; linked Pitupitu account; running Herdr TUI; supported authenticated coding-agent CLI; macOS or Linux

## Installation

Install or set up from the source-backed instructions:

On macOS or Linux with Homebrew, install with brew install klarluft/tap/pitupitu, then run pitupitu setup. The operator must approve the linking code themselves and open Herdr TUI in their terminal. With setup complete, run pitupitu skill install and check pitupitu skill status. Inspect pitupitu status before invoking the handoff. Setup creates a user service and upstream enables session-history sharing by default; review those choices before linking.

- Source: https://github.com/klarluft/pitupitu/blob/main/skill/SKILL.md

## Documentation

- https://github.com/klarluft/pitupitu/blob/main/skill/SKILL.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/hand-off-coding-session-notifications-with-pitupitu-agent-skill/)
