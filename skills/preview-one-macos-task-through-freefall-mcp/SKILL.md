---
name: "Preview one macOS task through Freefall MCP"
slug: "preview-one-macos-task-through-freefall-mcp"
description: "Preview a bounded desktop task from an MCP client, track its task ID, and return a dry-run receipt before the operator authorizes GUI actions."
verification: "security_reviewed"
source: "https://github.com/walidboulanouar/freefall/blob/fa158a33c32015ba89e0bc81e23e38678ca09824/README.md#use-it-from-other-agents-mcp"
author: "Freefall contributors"
publisher_type: "community"
category: "Browser Automation"
framework: "MCP"
---

# Preview one macOS task through Freefall MCP

Preview a bounded desktop task from an MCP client, track its task ID, and return a dry-run receipt before the operator authorizes GUI actions.

## Prerequisites

Freefall 0.6.0; supported Apple silicon Mac with macOS 14+; Python 3.11+ for source CLI; MCP client; configured provider; operator-approved screen permissions

## Installation

Install or set up from the source-backed instructions:

Use an existing authorized Freefall 0.6.0 installation. If setup is needed separately, follow the pinned README source-build instructions and official release checks; source CLI uses a Python virtual environment and pip install -e ".[dev]" from the verified checkout. Native app setup uses make app and requires Apple Command Line Tools. Locate the installed freefall executable and configure the MCP client with command=its absolute path and args=["mcp"]. Run freefall doctor before the preview. Do not grant permissions or enter provider credentials automatically.

- Source: https://github.com/walidboulanouar/freefall/blob/fa158a33c32015ba89e0bc81e23e38678ca09824/README.md#use-it-from-other-agents-mcp

## Documentation

- https://github.com/walidboulanouar/freefall/blob/fa158a33c32015ba89e0bc81e23e38678ca09824/README.md#use-it-from-other-agents-mcp

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/preview-one-macos-task-through-freefall-mcp/)
