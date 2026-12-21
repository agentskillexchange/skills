---
name: "Mint Three.js Skills"
slug: "mint-threejs-skills"
description: "MIT-licensed agent skills from Mint for building, revising, debugging and verifying browser-based Three.js apps, games, asset viewers and product configurators. Use them when a coding agent needs a structured workflow for scene setup, controls, game loops, game UI, rendering performance and release checks, with GLB assets from the hosted Mint MCP server or Mint's CC0 model catalog."
verification: "listed"
source: "https://github.com/mintdotgg/mint-threejs-skills"
category: "Developer Tools"
framework: "Claude Code"
tool_ecosystem:
  github_repo: "mintdotgg/mint-threejs-skills"
---

# Mint Three.js Skills

Mint Three.js Skills is an MIT-licensed skill pack that gives a coding agent a structured workflow for browser-based 3D work with Three.js. A top-level director skill, `mint-threejs-skills`, routes each task to eight focused skills:

- `threejs-app-director`, `threejs-interaction-systems` and `threejs-visual-systems` for asset viewers, product configurators and interactive scenes, including controls, camera presets, materials and lighting.
- `threejs-game-director`, `threejs-gameplay-systems` and `threejs-game-ui-designer` for playable game loops, movement, input, menus and touch controls.
- `threejs-debug-profiler` and `threejs-qa-release` for rendering and performance diagnosis and for checking the player or viewer journey before release.

The skills work on new and existing projects. In an existing codebase the agent keeps the current architecture and stack; for new work it defaults to TypeScript, Vite and Three.js modules, and it also supports React Three Fiber when the project uses it. For generated assets the pack pairs with the hosted Mint MCP server at https://mcp.mint.gg/mcp, which creates and revises textured GLB models, worlds and PBR materials. For placeholder or prototype assets, Mint's CC0 model library lists GLB files with direct download URLs in https://raw.githubusercontent.com/mintdotgg/free-3d-models/main/catalog.json, and no account is needed to download them. Loading code uses a Draco-capable shared GLTF loader, MCP calls stay out of browser runtime code, and a project-root `mint-assets.json` records which Mint assets a project imports.

The pack combines and adapts three open-source skill sets: threejs-game-skills, GameBlocks and Threejs-Awesome-Graphics-Agent-Skills.

## Installation

### Any agent

```bash
npx skills@1.11.0 add mintdotgg/mint-threejs-skills
```

The `skills` package is a third-party npm installer, and this command pins its version. It copies the Mint Three.js Skills folders into the skills directory of your coding agent.

### Mint MCP for generated assets

Add the remote Mint MCP server https://mcp.mint.gg/mcp to your coding agent over Streamable HTTP and sign in to Mint with OAuth. Follow the Mint MCP setup docs at https://docs.mint.gg/integrations/mcp for Claude Code, Codex, Cursor and other clients.

## Setup and usage boundaries

Installing the skills does not connect Mint MCP. When no Mint tools are configured, the skills tell the agent to say so and to offer Mint's project installer only with your approval; until Mint tools are available, the agent reports the blocker instead of switching to another generation pipeline. The pack includes helper scripts and starter templates: `scripts/sync-mint-assets.mjs` maintains `mint-assets.json`, a Python script scaffolds an asset viewer, and Vite templates cover a viewer and a game. Verification follows the pack's policy: an automatic minimum check, a question before extended desktop browser QA, and a separate approval before mobile QA. Mint MCP tool calls act on the signed-in Mint account. Account checks such as `who_am_i` and `get_credits_balance` use zero Credits, while generating models, worlds or materials spends paid Mint Credits.

## Documentation

- [Mint Three.js Skills repository](https://github.com/mintdotgg/mint-threejs-skills) (MIT license)
- [Mint MCP setup docs](https://docs.mint.gg/integrations/mcp)
- [Mint CC0 model library](https://mint.gg/free-3d-models)
