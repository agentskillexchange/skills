---
name: "Investigate stored traces, logs, and metrics with the OTel Desktop Viewer skill"
slug: "investigate-stored-telemetry-with-otel-desktop-viewer-skill"
description: "Use the upstream agent skill to narrow a telemetry investigation by service and time, follow trace-linked records, and query local DuckDB data for evidence."
verification: "security_reviewed"
source: "https://github.com/CtrlSpice/otel-desktop-viewer/blob/58e153fcdc4463af9a0b3025a0099a7fff12a08d/skills/otel-desktop-viewer/SKILL.md"
author: "CtrlSpice"
publisher_type: "individual"
category: "Monitoring & Alerts"
framework: "Multi-Framework"
---

# Investigate stored traces, logs, and metrics with the OTel Desktop Viewer skill

Use the upstream agent skill to narrow a telemetry investigation by service and time, follow trace-linked records, and query local DuckDB data for evidence.

## Prerequisites

OTel Desktop Viewer CLI v0.9.0 or compatible newer version; a running authorized viewer containing OpenTelemetry data; an agent runtime with shell access

## Installation

Install or set up from the source-backed instructions:

Download the appropriate prebuilt CLI archive from https://github.com/CtrlSpice/otel-desktop-viewer/releases/tag/v0.9.0 and extract it. Linux binaries require glibc 2.39 or newer. Use the extracted executable directly or place it on PATH. Run otel-desktop-viewer --help and otel-desktop-viewer skills to read the bundled agent guide. Connect client commands to the existing viewer with --endpoint ; start a local viewer only when the operator requests it. The upstream optional skill installation route is npx skills add CtrlSpice/otel-desktop-viewer --skill otel-desktop-viewer.

- Source: https://github.com/CtrlSpice/otel-desktop-viewer/blob/58e153fcdc4463af9a0b3025a0099a7fff12a08d/skills/otel-desktop-viewer/SKILL.md

## Documentation

- https://github.com/CtrlSpice/otel-desktop-viewer/blob/58e153fcdc4463af9a0b3025a0099a7fff12a08d/skills/otel-desktop-viewer/SKILL.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/investigate-stored-telemetry-with-otel-desktop-viewer-skill/)
