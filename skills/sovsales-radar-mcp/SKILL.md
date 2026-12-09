---
name: "SovSales Radar MCP"
slug: "sovsales-radar-mcp"
description: "SovSales Radar — German public procurement MCP server: 3 open tender matches without sign-in (/mcp/public) and full OAuth connector (/mcp)."
verification: "listed"
source: "https://sovereignsalesswarm.de/llms.txt"
category: "Research & Scraping"
framework: "Claude Code"
---

# SovSales Radar MCP

SovSales Radar (`de.sovereignsalesswarm/sovsales-radar`, Official MCP Registry `v1.1.0`) is a remote Streamable HTTP MCP server for German public procurement tenders (*öffentliche Ausschreibungen*).

- **Zero-auth public check (`https://api.sovereignsalesswarm.de/mcp/public`):** Exposes 1 read-only tool (`search_public_tenders`) returning up to 3 currently open German public procurement tenders with verified future submission deadline (>= 48h), original `https://` source link, and SovSales Radar link — no API key or sign-in required.
- **Full authenticated connector (`https://api.sovereignsalesswarm.de/mcp`):** OAuth 2.1 + PKCE + Dynamic Client Registration connector for company-profile matching, tender analysis, and Radar monitoring (requires sign-in; returns `401` + RFC 9728 `WWW-Authenticate` metadata without token).
- **Access & Pricing:** Up to 3 public tender matches free without sign-in; free trial available for full Radar — current pricing and terms at https://sovereignsalesswarm.de.

Use this skill when a user searches for open German public tenders by trade, region, or keyword, or inspects verified procurement deadlines and original tender source links. This skill is strictly read-only: it does not create accounts, approve OAuth sign-ins automatically, or modify external procurement portals.

## Workflow

1. Start with the zero-auth public endpoint (`https://api.sovereignsalesswarm.de/mcp/public`) and call `search_public_tenders` for an immediate read-only check of up to 3 open German public tenders.
2. Report the submission deadline and original `https://` source URL returned by the server. Public results come from a ranked sample; when no match is returned, say that no matching tender was found in that sample, rather than claiming that none exist. Treat the original notice and procurement documents as authoritative for deadlines and submission requirements.
3. For ongoing company-profile matching, deeper tender analysis, and Radar monitoring, connect to `https://api.sovereignsalesswarm.de/mcp` and let the user complete the browser OAuth 2.1 sign-in explicitly.

## Installation

### Claude Code (zero-auth public check)

```bash
claude mcp add --transport http --scope user sovsales-radar-public 'https://api.sovereignsalesswarm.de/mcp/public'
```

### Claude Code (full OAuth connector)

```bash
claude mcp add --transport http --scope user sovsales-radar 'https://api.sovereignsalesswarm.de/mcp'
claude mcp login sovsales-radar
```

### Codex

```bash
codex mcp add sovsales-radar --url 'https://api.sovereignsalesswarm.de/mcp'
codex mcp login sovsales-radar
```

### Claude on the web or desktop

Open Customize, then Connectors, then Add custom connector, and enter `https://api.sovereignsalesswarm.de/mcp/public` (zero-auth check) or `https://api.sovereignsalesswarm.de/mcp` (full OAuth connector).

### Direct repo/manual install

```bash
git clone https://github.com/agentskillexchange/skills.git
mkdir -p ~/.claude/skills
cp -R skills/skills/sovsales-radar-mcp ~/.claude/skills/sovsales-radar-mcp
```

## Documentation

- https://api.sovereignsalesswarm.de/.well-known/mcp/server-card.json
- https://api.sovereignsalesswarm.de/api/v1/public/openapi.json
- https://sovereignsalesswarm.de/connector-hilfe
- https://sovereignsalesswarm.de/llms.txt
