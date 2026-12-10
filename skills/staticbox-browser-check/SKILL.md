---
name: "Verify a staging page with StaticBox"
slug: "staticbox-browser-check"
description: "Use StaticBox's remote MCP connector to verify an authorized staging page, capture a screenshot, and preserve the Chrome session for a follow-up run or live handoff."
verification: "listed"
source: "https://github.com/staticbox-co/staticbox"
category: "Browser Automation"
framework: "Claude Code"
tool_ecosystem:
  github_repo: "staticbox-co/staticbox"
---

# Verify a staging page with StaticBox

Use this skill when a developer gives you a staging URL and an expected title or visible release marker. StaticBox provides a dedicated Chrome profile that can retain tabs and signed-in state between runs. For a first run, navigate to `https://example.com/`, confirm that the title is **Example Domain**, and capture a screenshot.

## Installation

Install the [upstream StaticBox skill](https://github.com/staticbox-co/staticbox/tree/main/skills/staticbox) and register the Streamable HTTP connector in Claude Code.

```sh
npx skills@1.5.7 add staticbox-co/staticbox --skill staticbox -a claude-code
claude mcp add --transport http staticbox https://staticbox.co/mcp
```

If Claude Code prompts for OAuth, open its approval page and connect a StaticBox browser. Follow the [StaticBox setup guide](https://staticbox.co/claude-code?ref=agent_skill_exchange) to start a browser or connect an existing one. In other MCP clients, register the same HTTPS endpoint as a remote connector.

## Check the page

1. Use `browser_navigate` with the supplied URL. Compare the final hostname and page title with the expected values before checking content. If the final hostname differs from the authorized staging hostname, or a supplied expected title does not match, stop and report a failed check.
2. Use `browser_read` to verify a visible release marker. If a required marker is absent, report a failed check; do not mark the page as passed. Use `browser_check_page` if a page QA report is useful.
3. Capture a screenshot with `browser_screenshot`. Report the final URL, actual title, and whether the marker was present. Attach the screenshot when the conversation supports images.
4. If a developer needs to operate the same tab, use `browser_handoff` and share the private live view link with that developer. Resume after `browser_handoff_status` reports completion.

For a check that belongs in CI, use the [StaticBox Staging Check action](https://github.com/marketplace/actions/staticbox-staging-check) with your staging hostname and expected marker.
