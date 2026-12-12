---
name: "Claim, verify and hand off cross-session coding cards with EOS"
slug: "claim-verify-and-hand-off-cross-session-coding-cards-with-eos"
description: "Use the upstream eos-workflow skill to claim scoped coding cards across agent sessions, capture command-verification receipts, and checkpoint completed work."
verification: "security_reviewed"
source: "https://github.com/novaspivack/eos/blob/fec082ca90113515be28441a1504727668c1aae6/.agents/skills/eos-workflow/SKILL.md"
author: "Nova Spivack"
publisher_type: "individual"
category: "Developer Tools"
framework: "Multi-Framework"
---

# Claim, verify and hand off cross-session coding cards with EOS

Use the upstream eos-workflow skill to claim scoped coding cards across agent sessions, capture command-verification receipts, and checkpoint completed work.

## Prerequisites

Python 3.10+, Git, PyYAML >=6.0.4,

## Installation

Install or set up from the source-backed instructions:

Prerequisite: an EOS-managed repository with its runtime and agent rules configured. Use the v1.10.3 installation guide at https://github.com/novaspivack/eos/blob/fec082ca90113515be28441a1504727668c1aae6/QUICKSTART.md for setup; review repository changes before running its installer. From a separate trusted checkout of novaspivack/eos at fec082ca90113515be28441a1504727668c1aae6, create a Python virtual environment and install requirements.txt, then use scripts/install.py --destination to prepare an authorized target. Load .agents/skills/eos-workflow/SKILL.md into the coding agent on demand, or copy that skill directory into the runtime-supported skill location. Use a unique agent ID and an existing authorized card; read board status and generate a brief before claiming it. For external/multi-user targets, first configure scripts/install_global.py from the trusted checkout and use the documented trusted CLI verification boundary. Do not enable optional background services or Autopilot as part of this workflow.

- Source: https://github.com/novaspivack/eos/blob/fec082ca90113515be28441a1504727668c1aae6/.agents/skills/eos-workflow/SKILL.md

## Documentation

- https://github.com/novaspivack/eos/blob/fec082ca90113515be28441a1504727668c1aae6/.agents/skills/eos-workflow/SKILL.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/claim-verify-and-hand-off-cross-session-coding-cards-with-eos/)
