---
name: "AU Compliance MCP"
slug: "au-compliance-mcp"
description: "Run deterministic Australian ATO Mod-89 ABN and GST tax-invoice checks, Privacy Act APP 1.7-1.9 automated decision disclosure audits, Australian AI law mapping, and open-data queries across 17 public Australian datasets (including WGEA 2024-25 and ASIC AFS licensees) via hosted Streamable HTTP (15 tools, 12 resources) or local npm stdio (17 tools: 8 offline + 9 live API proxies, 14 resources)."
category: "Security & Verification"
framework: "MCP"
verification: listed
source: "https://theaiconsultancy.com.au/mcp-server/"
tool_ecosystem:
  github_repo: "jeremy665/au-compliance-mcp"
---

# AU Compliance MCP

AU Compliance MCP is an MIT-licensed, zero-dependency Model Context Protocol server and agent skill pack for Australian business, finance, and privacy governance workflows. Use it whenever an AI agent needs deterministic verification against Australian statutory rules or primary-source public datasets instead of relying on unverified model memory.

The hosted Streamable HTTP endpoint (`https://theaiconsultancy.com.au/api/mcp`) exposes 15 tools and 12 resources, while the local npm stdio server (`npx -y au-compliance-mcp`) exposes 17 tools (8 offline + 9 read-only live HTTPS proxy tools) and 14 resources backed by 17 CC-BY and MIT Australian open datasets hosted at `https://theaiconsultancy.com.au/datasets/`. Core capabilities include:

- **ATO Mod-89 ABN and GST invoice validation:** Check 11-digit Australian Business Numbers using the official ATO Mod-89 checksum and verify GST math and tax-invoice field requirements.
- **Privacy Act APP 1.7-1.9 ADM policy screening:** Screen privacy policies for Australian automated decision-making disclosure requirements effective 10 December 2026 and query the 167-organisation Australian Automated Decision Review Register.
- **Australian AI laws & state call-recording consent rules:** Map applicable federal and state obligations via `check_au_ai_laws` (both transports), or run dedicated state/territory call-recording consent lookups (`lookup_au_call_recording_law`) over the hosted Streamable HTTP endpoint.
- **Australian regulatory and public-interest datasets:** Query structured open datasets covering WGEA 2024-25 employer workforce and questionnaire records, ASIC AFS licensees (December 2026), ATO Public Country-by-Country tax transparency, ATO R&D Tax Incentive entities, Federal AusTender AI contracts, Commonwealth agency AI transparency statements, and Queensland Government digital project and SME payment benchmarks.

Connect over zero-auth Streamable HTTP at `https://theaiconsultancy.com.au/api/mcp` or run locally over stdio with `npx -y au-compliance-mcp`. Technical reference tooling only, not legal or tax advice.

## Installation

### OpenClaw

```bash
clawhub install au-compliance-mcp
```

### Direct repo/manual install

Clone the Agent Skill Exchange repository and copy this skill directory into the skill folder used by your agent runtime:

```bash
git clone https://github.com/agentskillexchange/skills.git
cp -R skills/skills/au-compliance-mcp ~/.agent-skills/au-compliance-mcp
```

### Local stdio MCP server

```bash
npx -y au-compliance-mcp
```

### Optional Third-Party Installer

The `skills` npm package is maintained by Vercel Labs / third parties, not AgentSkillExchange. If you choose to use it, pin the package version:

```bash
npm exec --package=skills@1.5.7 -- skills add agentskillexchange/skills --skill 'AU Compliance MCP'
```
