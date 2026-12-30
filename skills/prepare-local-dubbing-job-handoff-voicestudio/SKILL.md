---
name: "Prepare a local dubbing job and hand it to VoiceStudio"
slug: "prepare-local-dubbing-job-handoff-voicestudio"
description: "Check local media readiness, start one VoiceStudio dubbing preparation job, retain its identifiers and hand the prepared job to the app."
verification: "security_reviewed"
source: "https://github.com/debpalash/VoiceStudio/blob/421507c3f7ecb56f32946d4e4b70222e2682b3fa/docs/mcp.md"
author: "debpalash"
publisher_type: "community"
category: "Media & Transcription"
framework: "MCP"
---

# Prepare a local dubbing job and hand it to VoiceStudio

Check local media readiness, start one VoiceStudio dubbing preparation job, retain its identifiers and hand the prepared job to the app.

## Prerequisites

VoiceStudio desktop or backend; MCP client with Streamable HTTP; configured local speech engines; approved local media; shared directory

## Installation

Install or set up from the source-backed instructions:

Install the appropriate desktop release from https://github.com/debpalash/VoiceStudio/releases and complete local model setup. Set OMNIVOICE_MCP_BASE_PATH on the backend to a directory visible to the caller, then restart the backend as required. Add the local endpoint http://localhost:3900/mcp/ to the host MCP configuration, preserving existing entries. Use the actual configured port if different. Confirm check_health and list_engines before submitting media.

- Source: https://github.com/debpalash/VoiceStudio/blob/421507c3f7ecb56f32946d4e4b70222e2682b3fa/docs/mcp.md

## Documentation

- https://github.com/debpalash/VoiceStudio/blob/421507c3f7ecb56f32946d4e4b70222e2682b3fa/docs/mcp.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/prepare-local-dubbing-job-handoff-voicestudio/)
