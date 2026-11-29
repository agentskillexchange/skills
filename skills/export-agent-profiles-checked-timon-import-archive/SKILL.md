---
name: "Export selected agent profiles into a checked Timon import archive"
slug: "export-agent-profiles-checked-timon-import-archive"
description: "Use Timon’s bundled export skill to turn selected agent identities, memories and text skills into a secret-free archive for a reviewed migration."
verification: "security_reviewed"
source: "https://github.com/ai-timon/timon/blob/bcab12c65f8f2a6c016a4c97f58c49cbf557140c/plugins/agent-import/skills/timon-export/SKILL.md"
author: "ai-timon"
publisher_type: "organization"
category: "Data Extraction & Transformation"
framework: "Multi-Framework"
---

# Export selected agent profiles into a checked Timon import archive

Use Timon’s bundled export skill to turn selected agent identities, memories and text skills into a secret-free archive for a reviewed migration.

## Prerequisites

Source agent with authorized configuration access; upstream timon-export SKILL.md; JSON and ZIP tooling such as Python 3; Timon with the built-in agent-import plugin for preview

## Installation

Install or set up from the source-backed instructions:

Obtain plugins/agent-import/skills/timon-export/SKILL.md from ai-timon/timon at commit bcab12c65f8f2a6c016a4c97f58c49cbf557140c and load it in the source agent using its supported skill or instruction mechanism. No exporter package is required. Install Timon from its official release for the import handoff and complete first-run setup. Ask the source agent to export only selected profiles, then use Timon Import agents to review the generated ZIP before applying it.

- Source: https://github.com/ai-timon/timon/blob/bcab12c65f8f2a6c016a4c97f58c49cbf557140c/plugins/agent-import/skills/timon-export/SKILL.md

## Documentation

- https://github.com/ai-timon/timon/blob/bcab12c65f8f2a6c016a4c97f58c49cbf557140c/plugins/agent-import/skills/timon-export/SKILL.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/export-agent-profiles-checked-timon-import-archive/)
