---
name: "Adspy Ad Research MCP"
slug: "adspy-ad-research-mcp"
description: "Research brands' public Meta and Google ads and their organic TikTok, YouTube and Instagram posts from Claude Code, Codex or any remote MCP client through the Adspy (adspy.sh) hosted Streamable HTTP MCP server with OAuth sign-in: search ads by brand, phrase or meaning, read an ad's stored AI analysis, find similar ads, and list posts a brand later ran as ads."
verification: "listed"
source: "https://www.adspy.sh/llms.txt"
category: "Research & Scraping"
framework: "Claude Code"
---

# Adspy Ad Research MCP

Adspy (adspy.sh) is a hosted MCP server for ad research. It searches a library of public ads from Meta (Facebook and Instagram), Google (Ads Transparency Center, including available YouTube creatives), TikTok (ads shown in Europe, the UK, Switzerland, Turkey and Brazil) and Pinterest (ads shown in the EU, Norway, Turkey and Brazil), and it reads the organic posts of brands' TikTok, YouTube and Instagram accounts. The server is reached at `https://www.adspy.sh/mcp` over Streamable HTTP with OAuth sign-in in the browser. It needs a paid Adspy plan: there is no free plan, and the first subscription starts with a 3-day trial that requires a card. This skill does not create an account or approve a sign-in for the user. Adspy is not AdSpy (adspy.com), which is a different product.

Use this skill when a user asks what ads a competitor runs, how an ad opens, which hooks, formats and calls to action recur across a brand's ads, or which organic posts a brand later reused as ads. Adspy shows observed public ads and posts with counts and dates. It does not show competitor spend, conversions, ROAS or reach, and a long running time does not show that an ad is profitable: state that limit whenever the answer could be read as performance.

Typical tools, as listed on https://www.adspy.sh/features/mcp.md:

1. `search_brands` finds a brand in the library by name.
2. `search_creatives` searches ads with filters, AI tags and a sort order; `search_creatives_by_meaning` finds ads whose transcript expresses an idea described in other words.
3. `get_creative_analysis` returns an ad's stored AI reading (hook, angle, format, call to action, transcript where available).
4. `find_similar_creatives` finds other brands' ads that share specific AI tags.
5. `list_social_posts` lists a brand's organic posts by date, engagement or breakouts, with likely paid reach kept apart; `find_posts_run_as_ads` pairs organic posts with the ads that reused them.
6. `quote_operation` states before a call runs whether it would add a new brand or a new report to the plan.

Workflow: call the free `get_context` tool first and confirm the connection only after it returns successfully. Before anything that could add a brand or a report, call `quote_operation`, explain any allowance it would consume, and obtain the user's approval before proceeding. Then cite the brand, the date range and the number of ads or posts behind each statement. Say when the library holds no data for a brand rather than guessing.

## Installation

### Claude Code

```bash
claude mcp add --transport http --scope user adspy 'https://www.adspy.sh/mcp'
claude mcp login adspy
```

### Codex

```bash
codex mcp add adspy --url 'https://www.adspy.sh/mcp'
codex mcp login adspy
```

### Claude on the web or desktop

Open Customize, then Connectors, then Add custom connector, and enter `https://www.adspy.sh/mcp`.

### Direct repo/manual install

```bash
git clone https://github.com/agentskillexchange/skills.git
mkdir -p ~/.claude/skills
cp -R skills/skills/adspy-ad-research-mcp ~/.claude/skills/adspy-ad-research-mcp
```

## Documentation

- https://www.adspy.sh/connect.md
- https://www.adspy.sh/features/mcp.md
- https://www.adspy.sh/llms.txt
