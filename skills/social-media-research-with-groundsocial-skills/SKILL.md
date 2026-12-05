---
name: "Social media research with Groundsocial skills"
slug: "social-media-research-with-groundsocial-skills"
description: "Use Groundsocial Skills when an agent needs to scan brand mentions, vet a creator, audit a competitor's social accounts, research a subreddit, spot TikTok trends, mine comments or pull YouTube transcripts from public social data, through the Groundsocial REST API or its hosted MCP server."
verification: "listed"
source: "https://github.com/shivanshmehendiratta/groundsocial-skills"
category: "Research & Scraping"
framework: "Claude Code"
---

# Social media research with Groundsocial skills

Groundsocial Skills is a set of 20 Markdown skills for social media research. Each one tells the agent which public data to pull, in what order, and how to turn it into a short cited report. The data comes from the Groundsocial API, which returns public posts, comments, profiles and search results from 77 platforms (Reddit, X, TikTok, Instagram, YouTube, LinkedIn, Threads, Bluesky, Hacker News and more) in each platform's own JSON shape.

The main skills are:

- `brand-mention-scan`: find recent mentions of a brand across Reddit, X, Hacker News and other platforms, grouped by sentiment and theme.
- `competitor-social-audit`: compare a competitor's accounts, posting cadence and best-performing posts.
- `creator-vetting`: check a TikTok, Instagram or YouTube creator's engagement, cadence and comment quality before a sponsorship.
- `subreddit-research`: summarise what a subreddit talks about, its top posts and recurring questions.
- `tiktok-trend-scan`: find rising hashtags and sounds for a niche.
- `youtube-transcript-research`: pull transcripts of the top videos for a query and summarise them with timestamps.
- `comment-mining`: collect and cluster the comments under a post or video.
- `groundsocial-api`: a reference for endpoint discovery, auth, credits and errors.

Others cover Reddit pain-point mining, viral outlier posts, competitor ad teardowns, influencer shortlists, app review insights, trend radar, launch buzz, lead signals, hashtag research and cross-platform digests. Each skill includes a worked example run against the live API and its credit cost.

The skills are read-only. If MCP tools such as `reddit_search_posts` are connected (the hosted server is `https://api.groundsocial.dev/mcp`), the agent calls those; otherwise it uses REST with `GROUNDSOCIAL_API_KEY`. The agent warns the user before a run that costs more than about 200 credits. Calls are paid per credit; new accounts get 100 free credits, and failed calls are refunded.

## Prerequisites

An Agent Skills-compatible runtime and a Groundsocial API key in `GROUNDSOCIAL_API_KEY` (create one at https://groundsocial.dev/app/sign-in?new=1), or the Groundsocial MCP server connected.

## Installation

### Skills CLI

```bash
npx skills add shivanshmehendiratta/groundsocial-skills
npx skills add shivanshmehendiratta/groundsocial-skills --skill creator-vetting
```

### Claude Code plugin

```text
/plugin marketplace add shivanshmehendiratta/groundsocial-skills
/plugin install groundsocial-skills@groundsocial-skills
```

### Manual

Copy any folder under `skills/` in the source repo into `~/.claude/skills/` or your agent's skills directory.

## Documentation

- https://github.com/shivanshmehendiratta/groundsocial-skills#readme
- https://groundsocial.dev/docs

## Source

- https://github.com/shivanshmehendiratta/groundsocial-skills
