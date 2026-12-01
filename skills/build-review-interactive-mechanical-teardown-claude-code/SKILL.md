---
name: "Build and review an interactive mechanical teardown with Claude Code"
slug: "build-review-interactive-mechanical-teardown-claude-code"
description: "Turn a referenced mechanism into an offline interactive explainer, then inspect rendered frames before handing off the simulator."
verification: "security_reviewed"
source: "https://github.com/elvarofficial/teardown/blob/a91262ac1109051e014662d42ecb0b7bc1f113b1/SKILL.md"
author: "elvarofficial"
publisher_type: "individual"
category: "Image & Creative Automation"
framework: "Claude Code"
---

# Build and review an interactive mechanical teardown with Claude Code

Turn a referenced mechanism into an offline interactive explainer, then inspect rendered frames before handing off the simulator.

## Prerequisites

Claude Code; Node.js 20+; npm; Playwright Chromium; reference material; optional ffmpeg and Python 3 for recorded video and audio

## Installation

Install or set up from the source-backed instructions:

Run npx skills add elvarofficial/teardown -g -a claude-code. In the installed skill folder run npm install && npx playwright install chromium. Node.js 20+ is required. Set SKILL_DIR to that installed folder when using the documented commands. Optional recording requires ffmpeg on PATH; procedural audio requires Python 3. Source reviewed at a91262ac1109051e014662d42ecb0b7bc1f113b1; the upstream skills installer tracks the repository.

- Source: https://github.com/elvarofficial/teardown/blob/a91262ac1109051e014662d42ecb0b7bc1f113b1/SKILL.md

## Documentation

- https://github.com/elvarofficial/teardown/blob/a91262ac1109051e014662d42ecb0b7bc1f113b1/SKILL.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/build-review-interactive-mechanical-teardown-claude-code/)
