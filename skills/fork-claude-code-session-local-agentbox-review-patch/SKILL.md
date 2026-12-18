---
name: "Fork a Claude Code session into a local AgentBox and review its patch"
slug: "fork-claude-code-session-local-agentbox-review-patch"
description: "Carry the current Claude Code task into a local Docker box, keep its work on a separate branch, and review the resulting patch and test evidence."
verification: "security_reviewed"
source: "https://github.com/madarco/agentbox/blob/0dcad10a5aa6dfefd09e538d2713f051c0bedae6/apps/cli/share/host-skills/agentbox/SKILL.md"
author: "Marco D'Alia"
publisher_type: "individual"
category: "Developer Tools"
framework: "Claude Code"
---

# Fork a Claude Code session into a local AgentBox and review its patch

Carry the current Claude Code task into a local Docker box, keep its work on a separate branch, and review the resulting patch and test evidence.

## Prerequisites

macOS or Linux; Node.js >=22.15; Docker Desktop or OrbStack; Claude Code; @madarco/agentbox 0.38.0; installed upstream host skill

## Installation

Install or set up from the source-backed instructions:

Install npm -g install @madarco/agentbox@0.38.0 on macOS or Linux with Node >=22.15 and Docker running. Verify agentbox --version; prepare local Docker with agentbox prepare --provider docker -y; run agentbox install --skills-only; reload Claude Code and invoke /agentbox docker from the host session.

- Source: https://github.com/madarco/agentbox/blob/0dcad10a5aa6dfefd09e538d2713f051c0bedae6/apps/cli/share/host-skills/agentbox/SKILL.md

## Documentation

- https://github.com/madarco/agentbox/blob/0dcad10a5aa6dfefd09e538d2713f051c0bedae6/apps/cli/share/host-skills/agentbox-info/docs/sync-and-git.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/fork-claude-code-session-local-agentbox-review-patch/)
