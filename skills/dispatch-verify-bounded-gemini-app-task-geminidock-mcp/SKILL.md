---
name: "Dispatch and verify a bounded Gemini.app task through GeminiDock MCP"
slug: "dispatch-verify-bounded-gemini-app-task-geminidock-mcp"
description: "Delegate one scoped repository task to the local Gemini.app Task mode, reconcile its task ID, and review the result and changed files."
verification: "security_reviewed"
source: "https://github.com/hejingzhouai/geminidock/blob/16cdf7dbd34838d85ec57d78c4a1665fa093b490/skills/gemini-app/SKILL.md"
author: "hejingzhouai"
publisher_type: "individual"
category: "Developer Tools"
framework: "MCP"
---

# Dispatch and verify a bounded Gemini.app task through GeminiDock MCP

Delegate one scoped repository task to the local Gemini.app Task mode, reconcile its task ID, and review the result and changed files.

## Prerequisites

Apple Silicon Mac; macOS 15+; Python 3.9+; Xcode Command Line Tools; Gemini.app Task mode; MCP-capable host; Accessibility permissions

## Installation

Install or set up from the source-backed instructions:

On a supported Mac, git clone https://github.com/hejingzhouai/geminidock.git; cd geminidock; git checkout v1.4.3; bash install.sh --add-path. Register the intended host with scripts/setup-agent.sh, restart it, obtain operator-granted Accessibility and folder permissions, prepare the pool, and run scripts/doctor.sh.

- Source: https://github.com/hejingzhouai/geminidock/blob/16cdf7dbd34838d85ec57d78c4a1665fa093b490/skills/gemini-app/SKILL.md

## Documentation

- https://github.com/hejingzhouai/geminidock/blob/v1.4.3/docs/reference.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/dispatch-verify-bounded-gemini-app-task-geminidock-mcp/)
