---
name: "Inspect an interrupted NOCA task with the noca-cli skill"
slug: "inspect-interrupted-noca-task-with-noca-cli-skill"
description: "Inspect one interrupted computer-use task, reconcile persisted tool evidence and pending requests, and return a recovery handoff without replaying actions."
verification: "security_reviewed"
source: "https://github.com/NVIDIA/NOCA/blob/9f8e5467dd15b950cb00017c225e88d0e4275787/agent_skills/noca-cli/SKILL.md"
author: "NVIDIA"
publisher_type: "Organization"
category: "Runbooks & Diagnostics"
framework: "Multi-Framework"
---

# Inspect an interrupted NOCA task with the noca-cli skill

Inspect one interrupted computer-use task, reconcile persisted tool evidence and pending requests, and return a recovery handoff without replaying actions.

## Prerequisites

NOCA CLI v0.0.1; local agent loading noca-cli; authorized existing OpenShell gateway, linked target and persisted autonomous-task store

## Installation

Install or set up from the source-backed instructions:

Follow https://docs.nvidia.com/noca/docs/quickstart for the official v0.0.1 CLI on a supported platform and verify noca version. Preview noca agent-skill install --agent codex --dry-run (or --agent claude / --agent agents), then run the matching install command after reviewing its replacement scope. The upstream release includes noca-cli.tar.gz, checksums.txt and install-agent-skill.sh. Existing task inspection needs access to the configured gateway and sandbox; this intake did not install or run NOCA.

- Source: https://github.com/NVIDIA/NOCA/blob/9f8e5467dd15b950cb00017c225e88d0e4275787/agent_skills/noca-cli/SKILL.md

## Documentation

- https://github.com/NVIDIA/NOCA/blob/9f8e5467dd15b950cb00017c225e88d0e4275787/hosted_docs/docs/cua-task-management/index.mdx

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/inspect-interrupted-noca-task-with-noca-cli-skill/)
