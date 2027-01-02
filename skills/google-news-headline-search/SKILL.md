---
name: "Google News Headline Search"
slug: "google-news-headline-search"
description: "Search Google News by query through the Apify Google News API Actor (johnvc/GoogleNewsAPI) and get news articles as JSON with position, title, link, source, snippet and date, about 10 per results page, with country, language and duplicate filters. Use when an agent needs fresh headlines for a topic, brand, company or market as structured data, or Google News results as JSON or CSV."
github_stars: 0
verification: "listed"
source: "https://github.com/johnisanerd/claude-skill-google-news-api"
author: "John Cole"
category: "Research & Scraping"
framework: "Claude Code"
tool_ecosystem:
  github_repo: "johnisanerd/claude-skill-google-news-api"
  github_stars: 0
---

# Google News Headline Search

Google has no public News search API, so this skill gets headlines through a hosted Apify Actor that searches Google News and returns structured results. Give it a query and it returns one dataset item per results page. Each item has a `news_results` array of about 10 articles, each with `position`, `title`, `link`, `source`, `snippet` and `date` (a relative string such as "2 hours ago"), plus `search_metadata` (`total_results`, `news_count`, `pages_processed`, `pagination_limit_reached`) and the input echoed back in `search_parameters`.

Only a query is required. `location`, `gl` (country), `hl` (language) and `google_domain` localize results for non-US markets. `filter: "1"` drops duplicate coverage, `nfpr: "1"` blocks auto-corrected queries and `safe: "active"` filters explicit content. `max_pages` controls how many result pages are fetched (default 1), and it is the main cost driver. Do not pass `max_pages: 0` unless you mean it: 0 fetches every available page.

It is not for full article text. It returns the title, snippet, link, source and date, not the article body. One run can take a single query (`q`) or a list (`queries`).

Requirements: an Apify account, authenticated with `apify login` or an `APIFY_TOKEN` environment variable. Runs are billed to that account: a small per-run fee plus a per-page fee.

## Example

```bash
apify actors call "johnvc/GoogleNewsAPI" \
  -i '{"q":"semiconductor exports","gl":"uk","hl":"en","google_domain":"google.co.uk","filter":"1","max_pages":1}' \
  --output-dataset --silent
```

`--output-dataset` prints the run's dataset items rather than the run details, and `max_pages: 1` keeps the run to one results page. Each item is one results page, so for one row per article (or a flat CSV), flatten each item's `news_results` array and dedupe on `link`, for example by piping the output to `jq '[.[].news_results[]] | unique_by(.link)'`.

Agents can also call it over MCP with the hosted server `https://mcp.apify.com/?tools=actors,docs,johnvc/GoogleNewsAPI`.

## Installation

Install or set up from the source-backed instructions:

```bash
npm exec --package=skills@1.5.7 -- skills add johnisanerd/claude-skill-google-news-api
```

The `skills` npm package is a third-party installer maintained by Vercel Labs.

- Source: https://github.com/johnisanerd/claude-skill-google-news-api

## Source

- Skill repo: https://github.com/johnisanerd/claude-skill-google-news-api
- Actor: https://apify.com/johnvc/GoogleNewsAPI
