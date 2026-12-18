---
name: "Inspect QGIS layers and render a verified map preview through MCP"
slug: "inspect-qgis-layers-render-map-preview-mcp"
description: "Inspect one open QGIS project, check layer CRS and bounded feature samples, and return a rendered map with an evidence-based review brief."
github_stars: 503
verification: "security_reviewed"
source: "https://github.com/nkarasiak/qgis-mcp"
author: "nkarasiak"
publisher_type: "individual"
category: "Integrations & Connectors"
framework: "MCP"
tool_ecosystem:
  github_repo: "nkarasiak/qgis-mcp"
  github_stars: 503
---

# Inspect QGIS layers and render a verified map preview through MCP

Inspect one open QGIS project, check layer CRS and bounded feature samples, and return a rendered map with an evidence-based review brief.

## Prerequisites

QGIS 3.28 or newer, QGIS MCP plugin, uv with Python 3.12 or newer for the server, MCP-compatible agent client

## Installation

Install or set up from the source-backed instructions:

In QGIS Plugin Manager, install QGIS MCP, restart QGIS and start the plugin server. Use its Setup & Configurator to generate a client configuration with the server archive matching the installed plugin release. The MCP stdio command is uvx, with --from qgis-mcp-server. The documented latest-development fallback is uvx --from https://github.com/nkarasiak/qgis-mcp/archive/refs/heads/main.zip qgis-mcp-server; it can drift from the installed plugin. After connecting, call ping and diagnose to verify readiness and version agreement.

- Source: https://github.com/nkarasiak/qgis-mcp

## Documentation

- https://github.com/nkarasiak/qgis-mcp/blob/main/docs/agent-integration.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/inspect-qgis-layers-render-map-preview-mcp/)
