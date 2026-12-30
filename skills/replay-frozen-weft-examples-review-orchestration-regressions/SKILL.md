---
name: "Replay frozen Weft examples to review orchestration regressions"
slug: "replay-frozen-weft-examples-review-orchestration-regressions"
description: "Save an accepted Weft test run, replay its inputs after a code change, and review changed node outputs without silently replacing the baseline."
verification: "security_reviewed"
source: "https://github.com/WeaveMindAI/weft/blob/dd6b7a547ed7ab1fce3c3bae9c01c3808b50dd4d/docs/src/running/versions.md"
author: "WeaveMindAI contributors"
publisher_type: "community"
category: "Code Quality & Review"
framework: "Multi-Framework"
---

# Replay frozen Weft examples to review orchestration regressions

Save an accepted Weft test run, replay its inputs after a code change, and review changed node outputs without silently replacing the baseline.

## Prerequisites

Agent with shell and project access; installed Weft CLI/runtime; Docker; Rust when compilation is needed; test-service credentials only as required by the project

## Installation

Install or set up from the source-backed instructions:

Follow the upstream install guide at https://github.com/WeaveMindAI/weft/blob/dd6b7a547ed7ab1fce3c3bae9c01c3808b50dd4d/docs/src/start/install.md. Provide Docker and Rust when compilation is required. The upstream installer is https://weft.weavemind.ai/install.sh; inspect it before running it locally. It installs a user runtime service, CLI and editor integration under ~/weft by default. Verify with weft daemon status. Use an existing test project for this workflow. For a new test project, weft new regression-demo --assistant codex selects Codex explicitly; substitute the documented assistant value for another supported runtime. The graph editor is optional for the CLI comparison. Read the O'Saasy license before adoption.

- Source: https://github.com/WeaveMindAI/weft/blob/dd6b7a547ed7ab1fce3c3bae9c01c3808b50dd4d/docs/src/running/versions.md

## Documentation

- https://github.com/WeaveMindAI/weft/blob/dd6b7a547ed7ab1fce3c3bae9c01c3808b50dd4d/docs/src/running/versions.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/replay-frozen-weft-examples-review-orchestration-regressions/)
