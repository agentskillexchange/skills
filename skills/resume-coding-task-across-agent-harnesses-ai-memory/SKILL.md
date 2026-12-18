---
name: "Resume a coding task across agent harnesses with ai-memory"
slug: "resume-coding-task-across-agent-harnesses-ai-memory"
description: "Carry one repository task from Claude Code to Codex or another supported harness, inspect its handoff, and verify the next action against the checkout."
github_stars: 17067
verification: "security_reviewed"
source: "https://github.com/akitaonrails/ai-memory"
author: "akitaonrails"
publisher_type: "individual"
category: "Developer Tools"
framework: "Multi-Framework"
tool_ecosystem:
  github_repo: "akitaonrails/ai-memory"
  github_stars: 17067
---

# Resume a coding task across agent harnesses with ai-memory

Carry one repository task from Claude Code to Codex or another supported harness, inspect its handoff, and verify the next action against the checkout.

## Prerequisites

ai-memory native CLI and configured server, Git checkout, two supported coding-agent harnesses

## Installation

Install or set up from the source-backed instructions:

Install the native release using the upstream platform guide; Homebrew users can run brew install akitaonrails/tap/ai-memory. Run ai-memory setup to create the data directory, service and detected agent integrations. Check ai-memory status and ai-memory doctor. From the target checkout, use ai-memory run claude, exit that session, then ai-memory run codex. Setup changes local agent configuration; review the upstream installation guide before applying it.

- Source: https://github.com/akitaonrails/ai-memory

## Documentation

- https://github.com/akitaonrails/ai-memory/blob/main/docs/managed-workstreams.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/resume-coding-task-across-agent-harnesses-ai-memory/)
