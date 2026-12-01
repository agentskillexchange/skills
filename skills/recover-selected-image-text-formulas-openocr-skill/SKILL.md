---
name: "Recover text and formulas from selected images with the OpenOCR skill"
slug: "recover-selected-image-text-formulas-openocr-skill"
description: "Route a bounded image extraction task through OpenOCR or UniRec, preserve source locations and confidence where available, and return a checked transcription."
verification: "security_reviewed"
source: "https://github.com/Topdu/OpenOCR/blob/7536fe562993cd9c6f69cd24881b64e6f4ab9f30/docs/SKILL.md"
author: "Topdu"
publisher_type: "individual"
category: "Data Extraction & Transformation"
framework: "OpenClaw"
---

# Recover text and formulas from selected images with the OpenOCR skill

Route a bounded image extraction task through OpenOCR or UniRec, preserve source locations and confidence where available, and return a checked transcription.

## Prerequisites

OpenClaw with shell and file access; Python 3.8+; openocr-python 0.1.5; local input images; model-download access on first use

## Installation

Install or set up from the source-backed instructions:

In the Python environment used by the agent, run pip install openocr-python==0.1.5. Install the reviewed upstream docs/SKILL.md as SKILL.md in an OpenClaw skill folder, for example ~/.openclaw/workspace/skills/openocr/SKILL.md, retaining the pinned source URL for provenance. The reviewed file is https://raw.githubusercontent.com/Topdu/OpenOCR/7536fe562993cd9c6f69cd24881b64e6f4ab9f30/docs/SKILL.md. Confirm openocr --help. Use the default ONNX backend first; model weights may download during the initial invocation.

- Source: https://github.com/Topdu/OpenOCR/blob/7536fe562993cd9c6f69cd24881b64e6f4ab9f30/docs/SKILL.md

## Documentation

- https://github.com/Topdu/OpenOCR/blob/7536fe562993cd9c6f69cd24881b64e6f4ab9f30/docs/SKILL.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/recover-selected-image-text-formulas-openocr-skill/)
