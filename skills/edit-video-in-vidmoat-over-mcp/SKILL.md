---
name: "Edit video in Vidmoat over MCP"
slug: "edit-video-in-vidmoat-over-mcp"
description: "Drive the hosted Vidmoat AI video editor from an agent: import footage, edit a multi-track timeline, preview frames, check the saved edit against the brief and render MP4 through Vidmoat's remote MCP server."
verification: "listed"
source: "https://developer.vidmoat.com/developer/docs/build"
author: "Frederick Abila"
publisher_type: "vendor"
category: "Media & Transcription"
framework: "MCP"
---

# Edit video in Vidmoat over MCP

Drive the hosted Vidmoat AI video editor from an agent: import footage, edit a multi-track timeline, preview frames, check the saved edit against the brief and render MP4 through Vidmoat's remote MCP server.

Vidmoat is a hosted video editor, so nothing runs locally. The agent connects to the Streamable HTTP endpoint, authenticates with OAuth or a Bearer API key, and works on the same projects a person sees in the browser editor. The edit lives on a real timeline that a human can open, review and adjust by hand. A typical session imports media from a URL or upload, reads the project, plans the edit as a set of beats, applies the edit in batches, looks at preview frames of the result, fixes layout problems reported by the layout lint, and then renders an MP4 and polls the render status. A companion skill, `vidmoat-editing`, holds the editing craft notes (pacing, captions, motion, sound design) and is published in the recipes repository below.

## Prerequisites

- A Vidmoat account. Test API keys are free on every plan; live keys and live MCP need the Studio plan ($49/month).
- An MCP client that supports Streamable HTTP (Claude Code, Cursor and others).
- An API key minted at https://www.vidmoat.com/dashboard/api, or an OAuth sign-in from the client.

## Installation

Add the remote MCP server to your client. There is nothing to download or build.

```bash
claude mcp add --transport http vidmoat https://api.vidmoat.com/api/mcp
```

The server is also listed in the official MCP Registry as `com.vidmoat/vidmoat`. REST access to the same projects is documented at https://api.vidmoat.com/openapi.json.

## Documentation

- Developer docs: https://developer.vidmoat.com/developer/docs/build
- Editing skill and examples (examples, not source code): https://github.com/fredabila/vidmoat-skill
- Website: https://www.vidmoat.com

## Source

- [Vidmoat developer documentation](https://developer.vidmoat.com/developer/docs/build)
