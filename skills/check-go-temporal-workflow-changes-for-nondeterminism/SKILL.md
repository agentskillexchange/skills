---
name: "Check Go Temporal workflow changes for nondeterminism before review"
slug: "check-go-temporal-workflow-changes-for-nondeterminism"
description: "Scan registered Go Temporal workflows and their call chains for nondeterministic code, then return actionable diagnostics and an explicit coverage limit."
verification: "security_reviewed"
source: "https://github.com/temporalio/sdk-go/blob/7bb19e9372f5202f0df30ca8d620f76598de679c/contrib/tools/workflowcheck/README.md"
author: "Temporal Go SDK contributors"
publisher_type: "community"
category: "Code Quality & Review"
framework: "Multi-Framework"
---

# Check Go Temporal workflow changes for nondeterminism before review

Scan registered Go Temporal workflows and their call chains for nondeterministic code, then return actionable diagnostics and an explicit coverage limit.

## Prerequisites

Agent with shell and source access; Go 1.24+; compilable Temporal Go module; separately versioned workflowcheck tool

## Installation

Install or set up from the source-backed instructions:

Use Go 1.24 or later. In the target application module, add the separately released checker with go get -tool go.temporal.io/sdk/contrib/tools/workflowcheck@latest, as documented upstream; record and retain the resolved tool version in go.mod/go.sum. Then run go tool workflowcheck ./... from that module. Installing only go.temporal.io/sdk does not install this separate tool. No Temporal server is required for this static check. The cited revision pins documentation, not a checker release version.

- Source: https://github.com/temporalio/sdk-go/blob/7bb19e9372f5202f0df30ca8d620f76598de679c/contrib/tools/workflowcheck/README.md

## Documentation

- https://github.com/temporalio/sdk-go/blob/7bb19e9372f5202f0df30ca8d620f76598de679c/contrib/tools/workflowcheck/README.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/check-go-temporal-workflow-changes-for-nondeterminism/)
