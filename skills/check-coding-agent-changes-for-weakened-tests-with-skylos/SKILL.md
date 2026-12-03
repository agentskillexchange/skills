---
name: "Check coding-agent changes for weakened tests with Skylos"
slug: "check-coding-agent-changes-for-weakened-tests-with-skylos"
description: "Compare an agent branch with its trusted base for deleted or weakened tests, run configured checks, and return a completion receipt with explicit limitations."
verification: "security_reviewed"
source: "https://github.com/duriantaco/skylos/blob/8ce660edc3db220f198f7f59d1c71b374d2fd1bf/docs/done-gate.md"
author: "Aaron Oh (duriantaco)"
publisher_type: "community"
category: "Security & Verification"
framework: "Multi-Framework"
---

# Check coding-agent changes for weakened tests with Skylos

Compare an agent branch with its trusted base for deleted or weakened tests, run configured checks, and return a completion receipt with explicit limitations.

## Prerequisites

Python 3.11+; Skylos 5.9.0 CLI; Git checkout with fetched comparison base; repository test runner and dependencies; CLI-capable agent or operator

## Installation

Install or set up from the source-backed instructions:

In an isolated Python 3.11+ environment run python -m pip install skylos==5.9.0. Verify skylos --help, the fetched Git base, and the trusted base test configuration before running skylos done --base origin/main. For non-default test runners configure test_command under [tool.skylos.done] on the trusted base through the normal review process. The workflow executes repository tests; use an authorized isolated checkout. MCP, cloud login and agent-hook installation are unnecessary for this CLI workflow.

- Source: https://github.com/duriantaco/skylos/blob/8ce660edc3db220f198f7f59d1c71b374d2fd1bf/docs/done-gate.md

## Documentation

- https://github.com/duriantaco/skylos/blob/8ce660edc3db220f198f7f59d1c71b374d2fd1bf/docs/done-gate.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/check-coding-agent-changes-for-weakened-tests-with-skylos/)
