---
name: "CraftCamp Web Intelligence MCP"
slug: "craftcamp-web-intel"
description: "Connect Claude Code, Cursor, Codex, and MCP clients to 10 hosted Streamable HTTP web-intelligence MCP servers on Apify ($0 Actor start fee, $5/mo free Apify credit, OAuth 2.1 or Bearer token): Career Site ATS Jobs, Domain Enricher & DNS Hygiene, Shopify Store Leads & Apps, llms.txt & AI Crawler SEO/GEO/AEO Audit, App Store & Google Play Reviews, Google News & RSS Markdown, Polymarket & Kalshi Odds, SEC EDGAR Filings, Substack & Apple Podcasts, and Chrome/Firefox/VS Code/WP Extensions."
github_stars: 0
verification: "listed"
source: "https://github.com/CraftCamp1/apify-mcp-servers"
author: "CraftCamp"
category: "Integrations & Connectors"
framework: "Claude Code"
tool_ecosystem:
  github_repo: "craftcamp1/apify-mcp-servers"
  github_stars: 0
---

# CraftCamp Web Intelligence MCP

This skill connects AI coding agents to ten hosted Streamable HTTP web-intelligence MCP servers published by `CraftCamp1` under Apify publisher account `salmon_chaparral` at `https://mcp.apify.com/?tools=...` (Apify OAuth 2.1 sign-in or `Authorization: Bearer <APIFY_TOKEN>`, `$0` Actor start fee, pay per result only, `$5/mo` free Apify credit).

All ten servers are registered on the Official MCP Registry under `io.github.CraftCamp1/*`:

1. **Career Site ATS Jobs Scraper: Greenhouse, Lever, Ashby (MCP)** (`salmon_chaparral/ats-career-jobs-mcp`) — live open jobs across 7 ATS providers (`$1.50/1K` jobs)
2. **Domain Enricher & Contact Scraper: Emails, DNS & Tech (MCP)** (`salmon_chaparral/domain-contact-tech-enricher`) — B2B emails, phones, DNS MX/SPF/DMARC hygiene & 70+ tech stacks (`$2.50/1K` domains)
3. **Shopify Store Scraper: Leads, Apps, Products & Emails (MCP)** (`salmon_chaparral/shopify-store-intel`) — storefront leads, emails, product catalogs, prices & 130+ installed apps (`$0.50/1K` products)
4. **llms.txt & AI Crawler Checker: SEO, GEO & AEO Audit (MCP)** (`salmon_chaparral/seo-llms-auditor`) — GPTBot/ClaudeBot `robots.txt`, `llms.txt`, sitemaps & JSON-LD checks (`$4/1K` pages)
5. **App Store & Google Play Scraper: Reviews, Charts & ASO (MCP)** (`salmon_chaparral/mobile-app-store-intel`) — iOS/Android rankings, top charts, metadata & reviews (`$0.20/1K` reviews)
6. **Google News & RSS Feed Scraper: Articles to Markdown (MCP)** (`salmon_chaparral/news-rss-article-mcp`) — Google News, RSS/Atom/JSON feeds, Hacker News & full-text Markdown (`$0.50/1K` items)
7. **Polymarket & Kalshi Prediction Market Scraper: Odds (MCP)** (`salmon_chaparral/prediction-markets-mcp`) — live YES/NO odds, L2 orderbooks & cross-venue arbitrage spreads (`$1/1K` markets)
8. **SEC EDGAR Filings Scraper: 10-K, XBRL, Form 4 & D (MCP)** (`salmon_chaparral/sec-edgar-filings-mcp`) — 10-K/10-Q/8-K filings, XBRL financials, Form 4 & Form D leads (`$2/1K` filings)
9. **Substack Scraper & Apple Podcasts: Posts, RSS & Emails (MCP)** (`salmon_chaparral/substack-podcast-intel`) — newsletters, full Markdown posts, podcast charts & host emails (`$0.80/1K` posts)
10. **Chrome Extension Scraper — Firefox, VS Code & WP (MCP)** (`salmon_chaparral/extension-plugin-intel`) — extension store installs, ratings, versions & reviews (`$0.30/1K` reviews)

Use this skill when an agent needs live structured web data without managing headless browsers or rotating proxies. If the CraftCamp MCP tools are not yet connected, guide the user through the one-command Streamable HTTP setup below and stop until connected.

## Installation

### Connect the hosted MCP server in Claude Code

```bash
claude mcp add --transport http craftcamp-web-intel "https://mcp.apify.com/?tools=salmon_chaparral/ats-career-jobs-mcp,salmon_chaparral/domain-contact-tech-enricher,salmon_chaparral/shopify-store-intel,salmon_chaparral/seo-llms-auditor,salmon_chaparral/mobile-app-store-intel,salmon_chaparral/news-rss-article-mcp,salmon_chaparral/prediction-markets-mcp,salmon_chaparral/sec-edgar-filings-mcp,salmon_chaparral/substack-podcast-intel,salmon_chaparral/extension-plugin-intel"
```

Run `/mcp` in Claude Code to complete Apify OAuth 2.1 sign-in (no API key required).

### Direct repo/manual install

For Claude Code, clone the Agent Skill Exchange repository and copy this skill into `~/.claude/skills`:

```bash
git clone https://github.com/agentskillexchange/skills.git
mkdir -p ~/.claude/skills
cp -R skills/skills/craftcamp-web-intel ~/.claude/skills/craftcamp-web-intel
```

## Documentation

- https://github.com/CraftCamp1/apify-mcp-servers
- https://craftcamp1.github.io/apify-mcp-servers/
- https://apify.com/salmon_chaparral
