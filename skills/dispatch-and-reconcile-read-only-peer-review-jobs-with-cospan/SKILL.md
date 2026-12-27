---
name: "Dispatch and reconcile read-only peer review jobs with Cospan"
slug: "dispatch-and-reconcile-read-only-peer-review-jobs-with-cospan"
description: "Dispatch a scoped native-harness review, track its job ID, collect findings, and resume the same peer session for clarification."
verification: "security_reviewed"
source: "https://github.com/keli-wen/cospan/blob/1e3f592b28aeaa93a16285bde8c7202bef931be8/skills/codex/SKILL.md"
author: "keli-wen"
publisher_type: "community"
category: "Developer Tools"
framework: "Multi-Framework"
---

# Dispatch and reconcile read-only peer review jobs with Cospan

Dispatch a scoped native-harness review, track its job ID, collect findings, and resume the same peer session for clarification.

## Prerequisites

Node.js >=20.6; cospan; target Codex CLI; upstream host integration for MCP

## Installation

Install or set up from the source-backed instructions:

Install Node.js >=20.6 and the authorized target Codex CLI, then npm install -g cospan@0.2.6. Run cospan doctor --check. For host plugin/MCP integration follow the upstream per-host installation guide and restart the host as required. Explicitly request readonly:true and restricted:true for review dispatches.

- Source: https://github.com/keli-wen/cospan/blob/1e3f592b28aeaa93a16285bde8c7202bef931be8/skills/codex/SKILL.md

## Documentation

- https://github.com/keli-wen/cospan/blob/1e3f592b28aeaa93a16285bde8c7202bef931be8/README.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/dispatch-and-reconcile-read-only-peer-review-jobs-with-cospan/)
