---
name: "Dispatch and inspect one Dodaios mission from an external agent"
slug: "dispatch-inspect-one-dodaios-mission-cli"
description: "Preview and dispatch one authorized Dodaios mission, retain its identifier, inspect progress and return its outcome with deliverable paths."
verification: "security_reviewed"
source: "https://github.com/Dodaios/Dodaios/blob/5e542d6b69a063512fc33e4165a31d181580b956/.agents/skills/drive-dodaios-cli/SKILL.md"
author: "Dodaios"
publisher_type: "organization"
category: "Templates & Workflows"
framework: "Multi-Framework"
---

# Dispatch and inspect one Dodaios mission from an external agent

Preview and dispatch one authorized Dodaios mission, retain its identifier, inspect progress and return its outcome with deliverable paths.

## Prerequisites

Dodaios application or headless server; dodaios control CLI; configured model provider; authorized local instance or private remote connection

## Installation

Install or set up from the source-backed instructions:

Install the official Dodaios v7.4.1 native release for the host platform from https://github.com/Dodaios/Dodaios/releases/tag/v7.4.1 and follow the platform installation guide. Native releases include the CLI. Launch Dodaios or dodaios serve and configure the provider in the app. Confirm dodaios --json system status returns reachable true. For source or pipx installation, follow the upstream guide requiring Python 3.11–3.14 and Git. Remote targets need a private connection and control-key login; never put the key in command arguments.

- Source: https://github.com/Dodaios/Dodaios/blob/5e542d6b69a063512fc33e4165a31d181580b956/.agents/skills/drive-dodaios-cli/SKILL.md

## Documentation

- https://github.com/Dodaios/Dodaios/blob/5e542d6b69a063512fc33e4165a31d181580b956/docs/product/reference/cli-reference.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/dispatch-inspect-one-dodaios-mission-cli/)
