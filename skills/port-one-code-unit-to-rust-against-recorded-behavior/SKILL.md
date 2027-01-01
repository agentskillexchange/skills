---
name: "Port one code unit to Rust against recorded behavior"
slug: "port-one-code-unit-to-rust-against-recorded-behavior"
description: "Record an existing unit, implement its Rust replacement, replay identical inputs, and return gate results and measured performance before changing callers."
verification: "security_reviewed"
source: "https://github.com/erkamyaman/rust-anything/blob/7b1be093ec9205b659b37b1fbd1ab4eaf44d9283/skills/rust-anything/SKILL.md"
author: "erkamyaman"
publisher_type: "community"
category: "Code Quality & Review"
framework: "Multi-Framework"
---

# Port one code unit to Rust against recorded behavior

Record an existing unit, implement its Rust replacement, replay identical inputs, and return gate results and measured performance before changing callers.

## Prerequisites

Rust Anything CLI; Rust/Cargo, rustfmt and Clippy; source-language runtime; an agent that loads the upstream skill; optional MCP connection

## Installation

Install or set up from the source-backed instructions:

Install the verified release with npm install -g rust-anything@6.5.0, or use Cargo as documented upstream. Run rust-anything doctor. Load the complete skills/rust-anything/ directory, including its language references, from the reviewed source revision into the agent's skills directory. Preview configuration with rust-anything setup --dry-run; apply setup only after reviewing its changes. Install the runtime required for the selected source language; TypeScript/JavaScript recording requires Node.js 22.6+.

- Source: https://github.com/erkamyaman/rust-anything/blob/7b1be093ec9205b659b37b1fbd1ab4eaf44d9283/skills/rust-anything/SKILL.md

## Documentation

- https://github.com/erkamyaman/rust-anything/blob/7b1be093ec9205b659b37b1fbd1ab4eaf44d9283/docs/install.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/port-one-code-unit-to-rust-against-recorded-behavior/)
