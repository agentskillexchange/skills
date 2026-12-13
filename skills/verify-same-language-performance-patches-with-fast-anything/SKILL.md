---
name: "Verify same-language performance patches with Fast Anything"
slug: "verify-same-language-performance-patches-with-fast-anything"
description: "Profile a slow command, edit an isolated trial copy, and verify behavior, timing, and memory before reviewing a same-language performance patch."
verification: "security_reviewed"
source: "https://github.com/EL4CTEO/fast-anything/blob/77167b987b3c7a76488c108a3254a2ec99c476f5/skills/fast-optimize/SKILL.md"
author: "EL4CTEO"
publisher_type: "community"
category: "Developer Tools"
framework: "Multi-Framework"
---

# Verify same-language performance patches with Fast Anything

Profile a slow command, edit an isolated trial copy, and verify behavior, timing, and memory before reviewing a same-language performance patch.

## Prerequisites

Fast Anything 3.0.0 CLI and stdio MCP server; Node.js >=24.14; npm; Git; workload-specific runtimes and tests; local file-editing tools

## Installation

Install or set up from the source-backed instructions:

Install Node.js 24.14 or newer and Git, then run npm install -g @el4cteo/fast-anything@3.0.0 and fast-anything doctor. Inspect the upstream fast-optimize skill at the source URL and make it available to your agent with its supported skill-folder mechanism. For an MCP client, run fast-anything mcp --config json --cwd /absolute/path/to/trusted-project and add the printed configuration using the client’s documented settings. Start with a trusted, deterministic workload and disposable data; project commands run with your permissions.

- Source: https://github.com/EL4CTEO/fast-anything/blob/77167b987b3c7a76488c108a3254a2ec99c476f5/skills/fast-optimize/SKILL.md

## Documentation

- https://github.com/EL4CTEO/fast-anything/blob/77167b987b3c7a76488c108a3254a2ec99c476f5/docs/agents.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/verify-same-language-performance-patches-with-fast-anything/)
