---
name: "Relay transcript responses between existing coding-agent sessions with ccmux"
slug: "relay-transcript-responses-between-existing-agent-sessions-with-ccmux"
description: "Read selected completed agent responses or relay them daemon-side to an identified peer, with explicit session resolution and delivery outcomes."
verification: "security_reviewed"
source: "https://github.com/epilande/ccmux/blob/4a16e9ec7f05cefcb636204265dab5165dbf1db5/plugins/ccmux/skills/relay/SKILL.md"
author: "epilande"
publisher_type: "community"
category: "Developer Tools"
framework: "Multi-Framework"
---

# Relay transcript responses between existing coding-agent sessions with ccmux

Read selected completed agent responses or relay them daemon-side to an identified peer, with explicit session resolution and delivery outcomes.

## Prerequisites

ccmux; tmux; supported coding-agent CLIs; Git 2.31+; Bun 1.3.14+ for source installation

## Installation

Install or set up from the source-backed instructions:

Install tmux and Git 2.31+; source installation requires Bun 1.3.14+. Clone https://github.com/epilande/ccmux.git, enter the checkout, run git checkout 4a16e9ec7f05cefcb636204265dab5165dbf1db5, then bun install and bun link. Review the hook changes described in the pinned README before running ccmux setup. Start supported agent sessions in tmux and inspect ccmux show --json. This entry uses the pinned upstream relay skill and documented CLI directly; no marketplace installation is required.

- Source: https://github.com/epilande/ccmux/blob/4a16e9ec7f05cefcb636204265dab5165dbf1db5/plugins/ccmux/skills/relay/SKILL.md

## Documentation

- https://github.com/epilande/ccmux/blob/4a16e9ec7f05cefcb636204265dab5165dbf1db5/docs/handoff.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/relay-transcript-responses-between-existing-agent-sessions-with-ccmux/)
