---
name: "Compile a human-reviewable shipping packet with Product Engineering ship-check"
slug: "compile-shipping-packet-with-product-engineering-ship-check"
description: "Invoke the named ship-check skill to organize repository documentation, independent review and test evidence into a shipping packet for human sign-off."
verification: "security_reviewed"
source: "https://github.com/phuryn/product-engineering/blob/6ad03bf3234d5a5df55365c52a9310298ed41ed4/ai-shipping/skills/ship-check/SKILL.md"
author: "Pawel Huryn"
publisher_type: "individual"
category: "Code Quality & Review"
framework: "Multi-Framework"
---

# Compile a human-reviewable shipping packet with Product Engineering ship-check

Invoke the named ship-check skill to organize repository documentation, independent review and test evidence into a shipping packet for human sign-off.

## Prerequisites

Agent runtime that reads SKILL.md; ai-shipping skill pack; Git; Python 3.9+ and a supported reviewer CLI for the independent review wrapper

## Installation

Install or set up from the source-backed instructions:

Follow the pinned repository README to install the ai-shipping pack. Claude Code: claude plugin marketplace add phuryn/product-engineering, then claude plugin install ai-shipping@product-engineering (choose project/local scope where desired). Codex and other SKILL.md runtimes have separate upstream installation paths; npx skills add phuryn/product-engineering offers interactive selection. Install the full ai-shipping pack so its specialist references resolve, and inspect reviewer prerequisites before invocation.

- Source: https://github.com/phuryn/product-engineering/blob/6ad03bf3234d5a5df55365c52a9310298ed41ed4/ai-shipping/skills/ship-check/SKILL.md

## Documentation

- https://github.com/phuryn/product-engineering/blob/6ad03bf3234d5a5df55365c52a9310298ed41ed4/ai-shipping/skills/ship-check/SKILL.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/compile-shipping-packet-with-product-engineering-ship-check/)
