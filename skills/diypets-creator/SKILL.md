---
name: "DIYPets Creator"
slug: "diypets-creator"
description: "Create, auto-rig, animate and control native Rust desktop mascots from SVG through the DIYPets MCP server. Use when a user wants a custom desktop pet, a pet that reacts to coding events, or herd management from an agent."
verification: "listed"
source: "https://github.com/smresponsibilities/diypets"
category: "Image & Creative Automation"
framework: "Claude Code"
tool_ecosystem:
  github_repo: "smresponsibilities/diypets"
---

# DIYPets Creator

DIYPets is a lightweight native Rust desktop mascot engine for Windows, macOS and Linux. This skill lets an agent create a custom pet from an inline SVG or a local SVG path, auto-rig its named parts (body, legs, face, tail and similar groups), spawn it on the desktop, and control it through the DIYPets MCP server. The server exposes eight tools: create_pet_from_svg, react_pet, say, drop_ball, spawn_pet, set_follow_cursor, list_herd and launch_app. The headless stdio bridge can initialise and list tools without a display; visible reactions require the desktop app to be running. DIYPets is MIT licensed and its source, releases and documentation are in the linked repository.

## Installation

Install the native binary first, using one method:

- Windows: `winget install --id smresponsibilities.diypets --exact --source winget`
- Windows with Scoop: `scoop bucket add diypets https://github.com/smresponsibilities/diypets-bucket` then `scoop install diypets`
- macOS or Linux with Homebrew: `brew install smresponsibilities/diypets/diypets`
- From source with Cargo: `cargo install diypets --locked`

Then configure the MCP server:

```json
{
  "mcpServers": {
    "diypets": {
      "command": "diypets",
      "args": ["mcp"]
    }
  }
}
```

The skill itself lives upstream at https://github.com/smresponsibilities/diypets/tree/main/skills/diypets-creator
