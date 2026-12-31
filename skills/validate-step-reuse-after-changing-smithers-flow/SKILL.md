---
name: "Validate step reuse after changing a Smithers flow"
slug: "validate-step-reuse-after-changing-smithers-flow"
description: "Inspect a local flow plan, change one step, and report which completed steps were reused or rerun against declared inputs, files, and implementation versions."
verification: "security_reviewed"
source: "https://github.com/smithersai/smithers/blob/47dc011b5d9ee95a2281d5260e55c1c9617f236c/packages/smithers/flows/docs/guides/change-a-flow-and-keep-the-work.md"
author: "William Cory"
publisher_type: "community"
category: "Templates & Workflows"
framework: "Multi-Framework"
---

# Validate step reuse after changing a Smithers flow

Inspect a local flow plan, change one step, and report which completed steps were reused or rerun against declared inputs, files, and implementation versions.

## Prerequisites

Node.js 22.19.0 or later; npm; @smthrs/flows and @smthrs/platform-node 1.0.0-rc.31; Effect 4.1.1; trusted TypeScript flow and test fixture; persistent local store; coding agent with workspace and shell access

## Installation

Install or set up from the source-backed instructions:

In a fresh, separately selected local project directory, run npm init -y and npm pkg set type=module, then npm install @smthrs/platform-node@1.0.0-rc.31 @smthrs/flows@1.0.0-rc.31 effect@4.1.1. Copy and review fix.ts plus workspace/math.test.mjs from the linked upstream guide. Run node fix.ts --plan before node fix.ts. Preserve the local store when comparing runs. For an existing project, review its manifest and dependency changes before installing. This workflow uses the published library example and requires no global Smithers CLI installation.

- Source: https://github.com/smithersai/smithers/blob/47dc011b5d9ee95a2281d5260e55c1c9617f236c/packages/smithers/flows/docs/guides/change-a-flow-and-keep-the-work.md

## Documentation

- https://github.com/smithersai/smithers/blob/47dc011b5d9ee95a2281d5260e55c1c9617f236c/packages/smithers/flows/docs/guides/change-a-flow-and-keep-the-work.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/validate-step-reuse-after-changing-smithers-flow/)
