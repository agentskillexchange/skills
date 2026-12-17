---
name: "ASOScan ASO Skills"
slug: "asoscan-aso-skills"
description: "ASOScan is a complete App Store Optimization platform for the App Store and Google Play, with a web dashboard, ChatGPT app, MCP server, and MIT-licensed skills pack. Use the pack to research and track keywords, find opportunities, see which keywords competitors rank for, analyze reviews, and audit store metadata with ASOScan data."
category: "Content Writing & SEO"
framework: "Claude Code"
verification: listed
source: "https://asoscan.com/features/aso-skill"
tool_ecosystem:
  github_repo: "ASOScan/aso-skills"
---

# ASOScan ASO Skills

ASOScan is a complete App Store Optimization platform for the App Store and Google Play. Use the web dashboard to research keywords, track rankings over time, find keyword opportunities, and see which keywords other apps rank for with Keyword Spy. Compare competitors, prioritize ASO recommendations, analyze review themes, and draft replies. Audit your store metadata, compare draft changes in the Metadata Simulator, and prepare listing copy for other markets. Use Screenshot Studio to design store screenshots, AI Visibility to track how AI assistants surface your apps, ASO reports to share findings, and the public API to bring ASO data into your own tools.

Use ASOScan from your AI assistant through the ChatGPT app, the MCP server, or this MIT-licensed pack of nine agent skills. The router selects a skill from a plain-language request, the fundamentals skill explains store listing practices, and the setup skill helps connect an account. The data skills use connected ASOScan tools or a public API key. Keyword Intelligence returns search volume, difficulty, and daily rank history. Keyword Opportunities surfaces terms to consider tracking, and Keyword Spy surfaces the terms another app ranks for. Competitor Analysis compares tracked competitors. Review Insights summarizes sentiment and recurring topics and drafts replies. Metadata Audit checks the store listing and ASO score and helps draft improvements and localized copy.

## Installation

### Claude Code, Codex, and Cursor

```bash
npx skills add ASOScan/aso-skills
```

For manual installation, clone the upstream repository and copy the individual folders under `skills/` into your agent's skills directory.

## Documentation

- [ASOScan website and web dashboard](https://asoscan.com)
- [ASOScan ASO Skills setup guide](https://asoscan.com/features/aso-skill)
- [ASOScan ASO Skills repository](https://github.com/ASOScan/aso-skills)
