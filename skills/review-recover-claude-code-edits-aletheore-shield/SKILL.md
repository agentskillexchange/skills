---
name: "Review and recover Claude Code edits with Aletheore Shield"
slug: "review-recover-claude-code-edits-aletheore-shield"
description: "Set up reviewed Claude Code hooks to checkpoint edits, inspect advisory change-risk findings and session receipts, and restore a selected local checkpoint when requested."
github_stars: 761
verification: "security_reviewed"
source: "https://github.com/Aletheore/Aletheore"
author: "Arihant Kaul / Aletheore"
publisher_type: "community"
category: "Security & Verification"
framework: "Claude Code"
tool_ecosystem:
  github_repo: "Aletheore/Aletheore"
  github_stars: 761
---

# Review and recover Claude Code edits with Aletheore Shield

Set up reviewed Claude Code hooks to checkpoint edits, inspect advisory change-risk findings and session receipts, and restore a selected local checkpoint when requested.

## Prerequisites

Python 3.11–3.14, pipx, Git, Claude Code, local Git repository, Aletheore 0.17.0

## Installation

Install or set up from the source-backed instructions:

Install with pipx install aletheore==0.17.0. In the chosen Git repository run aletheore shield setup interactively, inspect the complete plan and network note, and type yes only after approval. Verify with aletheore shield status. Do not enable hooks, restore checkpoints or purge data without the corresponding operator request.

- Source: https://github.com/Aletheore/Aletheore

## Documentation

- https://github.com/Aletheore/Aletheore/blob/v0.17.0/src/README.md#aletheore-shield

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/review-recover-claude-code-edits-aletheore-shield/)
