---
name: "Audit Mu judge decisions in shadow mode for a bounded coding task"
slug: "audit-mu-judge-decisions-shadow-mode"
description: "Run a scoped Mu task with shadow judge decisions and Ask first permissions, then inspect the ledger before proposing any active-mode change."
verification: "security_reviewed"
source: "https://github.com/qybaihe/mu/blob/9727aa934cd359defafd315b849af6aa67f061b0/docs/getting-started.md"
author: "qybaihe"
publisher_type: "individual"
category: "Runbooks & Diagnostics"
framework: "Custom Agents"
---

# Audit Mu judge decisions in shadow mode for a bounded coding task

Run a scoped Mu task with shadow judge decisions and Ask first permissions, then inspect the ledger before proposing any active-mode change.

## Prerequisites

Node.js >=22.19.0, npm, mu-agent CLI, configured coding model and approved judge provider, authorized repository

## Installation

Install or set up from the source-backed instructions:

Install npm install -g mu-agent@0.3.13, then run mu setup. From the authorized project launch MU_JUDGE_MODE=shadow MU_PERMISSIONS=ask mu; confirm effective modes with /status and permissions with /permissions. After the bounded task inspect mu ledger --timeline and mu ledger --tally.

- Source: https://github.com/qybaihe/mu/blob/9727aa934cd359defafd315b849af6aa67f061b0/docs/getting-started.md

## Documentation

- https://github.com/qybaihe/mu/blob/9727aa934cd359defafd315b849af6aa67f061b0/docs/getting-started.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/audit-mu-judge-decisions-shadow-mode/)
