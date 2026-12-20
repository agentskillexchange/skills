---
name: "Preview, submit and track one GPU batch task with dstack"
slug: "preview-submit-track-gpu-batch-task-with-dstack"
description: "Prepare an explicit-fleet task configuration, preview the compute plan, submit only the approved workload detached, and report its observed run state."
github_stars: 2346
verification: "security_reviewed"
source: "https://github.com/dstackai/dstack"
author: "dstackai"
publisher_type: "organization"
category: "Developer Tools"
framework: "Multi-Framework"
tool_ecosystem:
  github_repo: "dstackai/dstack"
  github_stars: 2346
---

# Preview, submit and track one GPU batch task with dstack

Prepare an explicit-fleet task configuration, preview the compute plan, submit only the approved workload detached, and report its observed run state.

## Prerequisites

dstack CLI, configured dstack server/project, Git, OpenSSH, access to an approved compute fleet

## Installation

Install or set up from the source-backed instructions:

Install the CLI with uv tool install dstack -U. Connect it to an existing server and project using dstack project add with your deployment URL and token. Upstream optionally installs agent instructions with npx skills add dstackai/dstack. Backend setup and compute provisioning require their own authorized deployment scope.

- Source: https://github.com/dstackai/dstack

## Documentation

- https://github.com/dstackai/dstack/blob/master/skills/dstack/SKILL.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/preview-submit-track-gpu-batch-task-with-dstack/)
