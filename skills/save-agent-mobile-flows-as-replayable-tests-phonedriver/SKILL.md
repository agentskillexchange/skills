---
name: "Save agent-driven mobile flows as replayable tests with PhoneDriver"
slug: "save-agent-mobile-flows-as-replayable-tests-phonedriver"
description: "Drive one mobile app flow through MCP, save its successful steps, then replay without a model and inspect the first failure."
verification: "security_reviewed"
source: "https://github.com/hridaya423/phonedriver/blob/v0.1.8/SKILL.md"
author: "hridaya423"
publisher_type: "community"
category: "Code Quality & Review"
framework: "MCP"
---

# Save agent-driven mobile flows as replayable tests with PhoneDriver

Drive one mobile app flow through MCP, save its successful steps, then replay without a model and inspect the first failure.

## Prerequisites

MCP client; Node.js 18+ and phonedriver 0.1.8; supported Android adb or iOS device/simulator setup; test app

## Installation

Install or set up from the source-backed instructions:

Use npx -y phonedriver@0.1.8 start for documented setup with a selected test device. Review setup prompts. Register a single stdio MCP entry with command npx and args ["-y","phonedriver@0.1.8","mcp"], then restart the client. Use PHONEDRIVER_DEVICE when selecting among devices. Avoid installing both a plugin and a separate MCP entry for the same server. For CLI save/replay, invoke the same pinned package via npx -y phonedriver@0.1.8.

- Source: https://github.com/hridaya423/phonedriver/blob/v0.1.8/SKILL.md

## Documentation

- https://github.com/hridaya423/phonedriver/blob/v0.1.8/docs/reference.md#saving-and-replaying-a-run

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/save-agent-mobile-flows-as-replayable-tests-phonedriver/)
