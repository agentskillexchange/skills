---
name: "Fork a warm Virtax machine for a bounded agent experiment"
slug: "fork-warm-virtax-machine-for-bounded-agent-experiment"
description: "Capture a running test machine, copy its snapshot disks, create a warm fork with explicit network policy, and return a resource receipt for review."
verification: "security_reviewed"
source: "https://github.com/boxd-sh/virtax/blob/6651ba5e0a146e3e2395aa911ef95a9cf14bd033/sdk/typescript/examples/fork.ts"
author: "boxd-sh"
publisher_type: "community"
category: "Developer Tools"
framework: "Multi-Framework"
---

# Fork a warm Virtax machine for a bounded agent experiment

Capture a running test machine, copy its snapshot disks, create a warm fork with explicit network policy, and return a resource receipt for review.

## Prerequisites

Configured vx CLI; an existing authorized Virtax cluster; a nonproduction source machine; destination network and explicit egress policy

## Installation

Install or set up from the source-backed instructions:

Use an existing configured Virtax cluster. Obtain vx for the operator's OS and architecture from the upstream v0.1.29 GitHub release and verify its checksum against that release's SHA256SUMS before installation. Use the cluster's approved authentication procedure and the upstream vx reference. This workflow does not install or reconfigure a cluster or require an npm SDK.

- Source: https://github.com/boxd-sh/virtax/blob/6651ba5e0a146e3e2395aa911ef95a9cf14bd033/sdk/typescript/examples/fork.ts

## Documentation

- https://github.com/boxd-sh/virtax/blob/6651ba5e0a146e3e2395aa911ef95a9cf14bd033/README.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/fork-warm-virtax-machine-for-bounded-agent-experiment/)
