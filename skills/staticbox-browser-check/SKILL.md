---
name: "Verify a staging page with StaticBox"
slug: "staticbox-browser-check"
description: "Use StaticBox's remote MCP connector to verify an authorized staging page, capture a screenshot, and preserve the Chrome session for a follow-up run or live handoff."
github_stars: 0
verification: "listed"
source: "https://github.com/staticbox-co/staticbox"
author: "StaticBox"
category: "Browser Automation"
framework: "Claude Code"
tool_ecosystem:
  github_repo: "staticbox-co/staticbox"
  github_stars: 0
---

# Verify a staging page with StaticBox

Use this skill when a developer gives you a staging URL and an expected title or visible release marker. StaticBox provides a dedicated Chrome profile that can retain tabs and signed-in state between runs. For a first run, navigate to `https://example.com/`, confirm that the title is **Example Domain**, and capture a screenshot.

## Installation

Install or set up from the source-backed instructions:

npx skills add staticbox-co/staticbox --skill staticbox

- Source: https://github.com/staticbox-co/staticbox

## Check the page

1. Use `browser_navigate` with the supplied URL. Compare the final hostname and page title with the expected values before checking content. If the final hostname differs from the authorized staging hostname, or a supplied expected title does not match, stop and report a failed check.
2. Use `browser_read` to verify a visible release marker. If a required marker is absent, report a failed check; do not mark the page as passed. Use `browser_check_page` if a page QA report is useful.
3. Capture a screenshot with `browser_screenshot`. Report the final URL, actual title, and whether the marker was present. Attach the screenshot when the conversation supports images.
4. If a developer needs to operate the same tab, use `browser_handoff` and share the private live view link with that developer. Resume after `browser_handoff_status` reports completion.

For a check that belongs in CI, use the [StaticBox Staging Check action](https://github.com/marketplace/actions/staticbox-staging-check) with your staging hostname and expected marker.
