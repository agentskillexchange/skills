---
name: "Check public X search coverage with XFeedAPI"
slug: "xfeedapi-search-coverage"
description: "Check a public X search after a provider migration. Use XFeedAPI MCP to compare recent posts with a known public timeline and report where pagination stopped."
verification: "listed"
source: "https://xfeedapi.com/docs/hosted-mcp"
category: "Research & Scraping"
framework: "MCP"
---

# Check public X search coverage with XFeedAPI

Use this when a saved public X search starts returning fewer posts after a migration. A timeline gives you a sample to check against the search. Start with a public account and a distinctive word from a recent post. Ask for the account if the user only supplied a topic.

## Check one known post

1. Call `get_account` to check the connection. For a retired TwitterAPI.io endpoint returning `410 service_discontinued`, use the [migration guide](https://xfeedapi.com/docs/twitterapi-io-migration) to change the server and configure a new key.
2. Call `get_user_tweets` with the public handle in `userName`, omitting the leading @. Pick an original post. Record its ID as a string, its URL, publication time and one word from its text.
3. Run `search_tweets` with the same handle and word. For example, if the account is OpenAI and the word is Codex, use these arguments.

```json
{"query":"from:OpenAI Codex","queryType":"Latest"}
```

4. Compare IDs. A match confirms that one post appeared. For a miss, report the pages actually read and the oldest timestamp observed. The post may fall outside that window. Distinguish an empty response from an authentication error.

Start with one page. If the user requests more and the plan supports it, agree on a page limit. Send `next_cursor` as `cursor` only while `has_more` is true and `pagination_status` is `more`. Stop on a missing or repeated cursor, `exhausted`, `stalled` or the page limit. Deduplicate by ID. Report the query, pages checked, unique post count, stop reason and link to the reference post. Keep the conclusion specific to this sample.

## Installation

Copy the skill from the Exchange checkout to your client's skill directory. For a project using Claude Code, run this from the checkout root.

```bash
mkdir -p .claude/skills
cp -R skills/xfeedapi-search-coverage .claude/skills/
```

Connect the [hosted MCP server](https://mcp.xfeedapi.com/mcp) in your client. Set the `X-API-Key` header through the client's secret settings. Keep the key out of prompts and reports. The service receives the public handle and search terms. An XFeedAPI account is required. Reads are metered. The trial covers the first page and allows five searches per day. [Pricing and limits](https://xfeedapi.com/pricing)
