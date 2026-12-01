---
name: "Diagnose a stalled Cadence agent workflow from execution history"
slug: "diagnose-stalled-cadence-agent-workflow-history"
description: "Inspect one Cadence execution and its task-list workers to produce an evidence-backed incident handoff without changing workflow state."
verification: "security_reviewed"
source: "https://github.com/cadence-workflow/cadence/blob/6bc8cd30238ef9299e6e93adaba3e1ed29209400/README.md"
author: "Cadence Workflow"
publisher_type: "organization"
category: "Runbooks & Diagnostics"
framework: "Multi-Framework"
---

# Diagnose a stalled Cadence agent workflow from execution history

Inspect one Cadence execution and its task-list workers to produce an evidence-backed incident handoff without changing workflow state.

## Prerequisites

Cadence CLI; authorized Cadence frontend access; domain, workflow ID and run ID

## Installation

Install or set up from the source-backed instructions:

Install a server-compatible Cadence CLI using the upstream release instructions. On macOS, brew install cadence-workflow installs the current CLI; use a compatible release if the server is older. Confirm cadence --help and configure authorized frontend address, transport and domain before inspecting an existing execution. A running Cadence server is required.

- Source: https://github.com/cadence-workflow/cadence/blob/6bc8cd30238ef9299e6e93adaba3e1ed29209400/README.md

## Documentation

- https://cadenceworkflow.io/docs/cli/

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/diagnose-stalled-cadence-agent-workflow-history/)
