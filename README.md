<div align="center">

# Agent Skill Exchange

### Curated and trusted AI agent skills

[![Published](https://img.shields.io/badge/published-3%2C371-6366f1?style=for-the-badge)](CATALOG.md)
[![Industry%20Collections](https://img.shields.io/badge/industry--collections-15-14b8a6?style=for-the-badge)](industries/README.md)
[![Categories](https://img.shields.io/badge/categories-18-0ea5e9?style=for-the-badge)](categories/README.md)
[![Security%20Reviewed](https://img.shields.io/badge/security--reviewed-2%2C662-10b981?style=for-the-badge)](verification/)
[![License](https://img.shields.io/badge/license-MIT-f59e0b?style=for-the-badge)](LICENSE)

**[Catalog](CATALOG.md) · [Live Browse](https://agentskillexchange.com/browse-skills/) · [Categories](categories/README.md) · [Industry Collections](industries/README.md) · [Top Starred](TOP-STARS.md) · [Top Downloaded](TOP-DOWNLOADS.md) · [Submit a Skill](#submit-a-skill)**

*3,371 published skills · 15 Industry Collections · 18 categories · Real ecosystem signals · Updated daily*

*Star this repo to keep the agent skill catalog handy and follow new additions.*

</div>

---

## What is this?

An open, curated catalog of trusted reusable skills for AI agents, not a generic dump. Each skill wraps a real tool, API, or workflow into a format that agents and runtimes like OpenClaw, Claude Code, Codex, GitHub Copilot, Gemini, Cursor, MCP clients, LangChain, OpenAI Agents, Hermes, and custom agent workflows can install and use.

Every skill is backed by a real upstream project — a GitHub repo, npm package, or documented API. No synthetic entries.

---

## Quick Start

```bash
# OpenClaw native install
clawhub install <slug>

# Manual install for other agents
git clone https://github.com/agentskillexchange/skills.git
cp -R skills/skills/<slug> ~/.agent-skills/<slug>
```

### Optional Third-Party Installer

The `skills` npm package is maintained by Vercel Labs / third parties, not AgentSkillExchange. Pin the package version and pass the exact `name` from `SKILL.md` as one shell-quoted argument. If the name is ambiguous, use the manual install with the catalog slug.

```bash
npm exec --package=skills@1.5.7 -- skills add agentskillexchange/skills --skill '<name>'
```

---

## Skill of the Day

**[Score cross-platform paid-media audits with Claude Marketing](skills/score-cross-platform-paid-media-audits-with-claude-marketing/)** — Combine Google, Meta, and Microsoft Ads checklist audits into a budget-weighted health report with tracking gaps, attribution checks, and a prioritized action plan.

_Rotates daily across downloaded, starred, recent, verified, and industry-curated skills._

---

## Industry Collections

Curated skill sets organized by industry vertical:

| | Collection | Description |
|---|---|---|
| 🎙️ | [**Media & Publishing Systems**](industries/media-publishing-systems.md) | Transcription, subtitles, podcast workflows, chaptering, localization, loudness cleanup, and final-mile publishing prep. |
| 💼 | [**Finance & Filings**](industries/finance-filings.md) | Filings research, invoice intake, billing operations, reconciliation, and finance-adjacent reporting. |
| 🛒 | [**Ecommerce & Retail Operations**](industries/ecommerce-retail-operations.md) | Catalog management, storefront automation, orders, inventory sync, marketplace support, and review-driven merchandising. |
| ⚖️ | [**Legal Ops & Compliance**](industries/legal-ops-compliance.md) | Contract risk review, redline preparation, forms, document review, archive search, and evidence-oriented legal and compliance support. |
| 🩺 | [**Healthcare Documentation & Intake**](industries/healthcare-documentation-intake.md) | Documentation intake, OCR, transcription, structured extraction, and biomedical literature support for paperwork-heavy workflows. |
| 📈 | [**Product Analytics & Growth Ops**](industries/product-analytics-growth-ops.md) | Product analytics, feature flags, rollout checks, session replay, privacy-friendly web analytics, and experiment/evaluation workflows. |
| 📚 | [**DevRel & API Documentation Workflows**](industries/devrel-api-documentation.md) | API docs, OpenAPI references, SDK generation, docs-site publishing, prose linting, and developer enablement workflows. |
| 🎧 | [**Customer Support & Success**](industries/customer-support-success.md) | Helpdesk queues, ticket triage, conversation lookup, knowledge-base workflows, customer context, CRM sync, and reply-drafting support. |
| 🏠 | [**Real Estate Workflows**](industries/real-estate-workflows.md) | Property research support, transaction paperwork, signature routing, document intake, CRM context, and listing follow-up workflows for real-estate operations. |
| 🎓 | [**Education & Research Workflows**](industries/education-research-workflows.md) | Literature review, citation context, research synthesis, paper drafting, replication checks, and evidence packets for academic and technical teams. |
| 📣 | [**GTM & RevOps Workflows**](industries/gtm-revops-workflows.md) | Demand generation, SEO and content operations, lifecycle email, CRM enrichment, lead routing, social listening, trend monitoring, feedback capture, and sales/revenue operations workflows. |
| 🧭 | [**AI Agency Operations & FDE Workflows**](industries/ai-agency-operations.md) | Client-facing AI delivery, forward deployed engineering workflows, browser automation, implementation systems, documentation, spreadsheets, proposals, and client handoff workflows. |
| 🛠️ | [**Infrastructure, SRE & Incident Operations**](industries/infrastructure-sre-incident-operations.md) | Production reliability workflows for Kubernetes, incidents, observability, backups, deploy safety, infrastructure drift, alerts, and runbook-driven debugging. |
| 🛡️ | [**Security Operations & GRC Workflows**](industries/security-operations-grc-workflows.md) | Security operations and governance workflows for dependency risk, secrets, CI hardening, agent guardrails, approvals, policy evidence, threat hunting, red-team checks, and audit-ready releases. |
| 🗄️ | [**Data Platform & Analytics Engineering**](industries/data-platform-analytics-engineering.md) | Data engineering and analytics operations workflows for SQL, dbt, Airflow, warehouses, Postgres, CSV cleanup, schema quality, retrieval indexes, data catalogs, dashboards, and query tuning. |

See the full overlay index in [industries/README.md](industries/README.md).

---

## Recently Published Skills

| Skill | What it helps with | Stars | Category |
|---|---|---:|---|
| [Claim, verify and hand off cross-session coding cards with EOS](skills/claim-verify-and-hand-off-cross-session-coding-cards-with-eos/) | Use the upstream eos-workflow skill to claim scoped coding cards across agent sessions, capture command-verification receipts, and checkpoint... | 173 | Developer Tools |
| [SuperSearch Public Search Receipts](skills/supersearch-public-search-receipts/) | Collect bounded public source discovery across web, GitHub, Hacker News and arXiv with hermes-supersearch 0.13.0. Validate a supersearch.search.v1... | - | Research & Scraping |
| [Hermes Rubric Coverage-Aware Assessment](skills/hermes-rubric-coverage-aware-assessment/) | Assess an artifact with Hermes Rubric and interpret cited evidence, dimension scores, and coverage limits; replay the upstream... | - | Code Quality & Review |
| [Hermes Blind Local Session Goal Recovery](skills/hermes-blind-session-goal-recovery/) | Recover an inspectable original-goal anchor from a named local Claude Code or Codex JSONL transcript with Hermes Blind... | - | Developer Tools |
| [App Ad Video Creator](skills/app-ad-video-creator/) | Turn an app's screenshots and logo into a portrait 9:16 animated story video ad with voiceover, music and... | - | Image & Creative Automation |
| [Edit academic drafts and grant proposals with Academic Humanizer](skills/edit-academic-drafts-and-grant-proposals-with-academic-humanizer/) | Audit and revise academic drafts or NSF/NIH proposal prose, matching claims to supplied evidence while preserving numbers, citations... | 7.4k | Content Writing & SEO |
| [Verify a staging page with StaticBox](skills/staticbox-browser-check/) | Use StaticBox's remote MCP connector to verify an authorized staging page, capture a screenshot, and preserve the Chrome... | - | Browser Automation |
| [secuveri Identity and Age Verification Integration](skills/secuveri-identity-age-verification-integration/) | Add or review secuveri identity and age verification in an app or online shop from Claude Code: create... | - | Security & Verification |
| [Score cross-platform paid-media audits with Claude Marketing](skills/score-cross-platform-paid-media-audits-with-claude-marketing/) | Combine Google, Meta, and Microsoft Ads checklist audits into a budget-weighted health report with tracking gaps, attribution checks... | 240 | Templates & Workflows |
| [Validate and enforce agent loop and spend caps with Traccia](skills/validate-enforce-agent-loop-spend-caps-traccia/) | Wrap a Python agent run with Traccia governance, exercise controlled limit breaches, and inspect policy decisions before enabling... | 415 | Security & Verification |

---

## Recent Community Contributions

| Contributor | Skill | What it helps with | Category |
|---|---|---|---|
| [binyangzhu000-sudo](https://github.com/binyangzhu000-sudo) | [Generate Images with Atlas Cloud](skills/generate-images-with-atlas-cloud/) | Discovers current Atlas Cloud image models, validates model-specific schemas, submits a single asynchronous image-generation request, polls predictions with... | Image & Creative Automation |
| [postdovo](https://github.com/postdovo) | [App Ad Video Creator](skills/app-ad-video-creator/) | Turn an app's screenshots and logo into a portrait 9:16 animated story video ad with voiceover, music and... | Image & Creative Automation |
| [roli-lpci](https://github.com/roli-lpci) | [Hermes Rubric Coverage-Aware Assessment](skills/hermes-rubric-coverage-aware-assessment/) | Assess an artifact with Hermes Rubric and interpret cited evidence, dimension scores, and coverage limits; replay the upstream... | Code Quality & Review |
| [roli-lpci](https://github.com/roli-lpci) | [Hermes Blind Local Session Goal Recovery](skills/hermes-blind-session-goal-recovery/) | Recover an inspectable original-goal anchor from a named local Claude Code or Codex JSONL transcript with Hermes Blind... | Developer Tools |
| [roli-lpci](https://github.com/roli-lpci) | [SuperSearch Public Search Receipts](skills/supersearch-public-search-receipts/) | Collect bounded public source discovery across web, GitHub, Hacker News and arXiv with hermes-supersearch 0.13.0. Validate a supersearch.search.v1... | Research & Scraping |
| [jkeller-secuveri](https://github.com/jkeller-secuveri) | [secuveri Identity and Age Verification Integration](skills/secuveri-identity-age-verification-integration/) | Add or review secuveri identity and age verification in an app or online shop from Claude Code: create... | Security & Verification |
| [NimoRotem](https://github.com/NimoRotem) | [Verify a staging page with StaticBox](skills/staticbox-browser-check/) | Use StaticBox's remote MCP connector to verify an authorized staging page, capture a screenshot, and preserve the Chrome... | Browser Automation |
| [dhyabi2](https://github.com/dhyabi2) | [Pay a Nano (XNO) 402 and Fetch](skills/nano-fetch/) | Fetch a URL and, when it answers HTTP 402 with an x402 nano:mainnet exact quote, pay it once... | Integrations & Connectors |
| [jkunisch](https://github.com/jkunisch) | [SovSales Radar MCP](skills/sovsales-radar-mcp/) | SovSales Radar — German public procurement MCP server: 3 open tender matches without sign-in (/mcp/public) and full OAuth... | Research & Scraping |
| [roli-lpci](https://github.com/roli-lpci) | [LintLang Agent Configuration Audit](skills/lintlang-agent-config-audit/) | Use LintLang's deterministic CLI to inspect a named AI-agent instruction file, tool definition, or supported Python prompt pipeline... | Code Quality & Review |

---

## Featured Skills

Mirrors the live ASE homepage featured shelf: recent-popular, diversified across tools and categories, rather than a frozen all-time-stars list. See [TOP-STARS.md](TOP-STARS.md) and [TOP-DOWNLOADS.md](TOP-DOWNLOADS.md) for raw rankings.

| Skill | What it helps with | Stars | Category |
|---|---|---:|---|
| [Model and verify approval-gated agent workflows with XState](skills/model-verify-approval-gated-agent-workflows-with-xstate/) | Turn one agent-task transition contract into an XState machine with explicit approval events, failure paths, fixture checks and... | 30.6k | Templates & Workflows |
| [Compare Chinese rail itineraries and seat availability through 12306 MCP](skills/compare-chinese-rail-itineraries-seat-availability-12306-mcp/) | Let an MCP agent resolve stations, compare direct and transfer trains, and return a constrained Chinese rail shortlist... | 2.6k | Integrations & Connectors |
| [Inspect a scoped workspace hierarchy through PipesHub MCP](skills/inventory-a-scoped-workspace-hierarchy-through-pipeshub-mcp/) | Paginate a named folder, space, or epic into a source-linked record inventory, preserving scope and reporting indexing, access... | 4.1k | Integrations & Connectors |
| [Revise and verify multipage Draw.io diagrams through MCP](skills/revise-verify-multipage-drawio-diagrams-through-mcp/) | Inspect and revise a selected Draw.io document and page through MCP, verify its cells and connections, then save... | 1.5k | Image & Creative Automation |
| [Turn UI bug recordings into timestamped agent evidence with Clipy](skills/turn-ui-bug-recordings-into-timestamped-agent-evidence-with-clipy/) | Capture a narrated UI reproduction locally, then give an agent the transcript, selected frames and timestamps needed to... | 2.1k | Media & Transcription |
| [Coordinate a scoped code change through Oh My Claudecode team stages](skills/coordinate-a-scoped-code-change-through-oh-my-claudecode-team-stages/) | Run a bounded Claude Code team task through planning, delegated implementation, verification and repair, then return the change... | 40.9k | Templates & Workflows |
| [Review Master CSS output regressions through MCP snapshots](skills/review-master-css-output-regressions-through-mcp-snapshots/) | Capture project CSS snapshots, trace missing classes, compare generated output, and propose scoped fixes with evidence from the... | 2.0k | Code Quality & Review |
| [Audit local agent runs and select hook policies with Failproof AI](skills/audit-local-agent-runs-and-select-hook-policies-with-failproof-ai/) | Review local harness history, identify risky tool patterns, and prepare a source-backed policy-pack rollout across supported agent runtimes | 8.9k | Security & Verification |
| [Edit academic drafts and grant proposals with Academic Humanizer](skills/edit-academic-drafts-and-grant-proposals-with-academic-humanizer/) | Audit and revise academic drafts or NSF/NIH proposal prose, matching claims to supplied evidence while preserving numbers, citations... | 7.4k | Content Writing & SEO |
| [Investigate stored traces, logs, and metrics with the OTel Desktop Viewer skill](skills/investigate-stored-telemetry-with-otel-desktop-viewer-skill/) | Use the upstream agent skill to narrow a telemetry investigation by service and time, follow trace-linked records, and... | 1.3k | Monitoring & Alerts |

---

## Categories

| | Category | Skills | What's inside |
|---|---|---:|---|
| 🛠️ | [**Developer Tools**](categories/developer-tools/) | 559 | CLI tools, scaffolders, dev environment setup |
| 📄 | [**Templates & Workflows**](categories/templates-workflows/) | 280 | Scaffolders, boilerplate generators, workflow templates |
| 🔒 | [**Security & Verification**](categories/security-verification/) | 274 | Vulnerability scanning, auth setup, compliance |
| 🔄 | [**Data Extraction & Transformation**](categories/data-extraction-transformation/) | 251 | ETL pipelines, parsing, format conversion |
| ✅ | [**Code Quality & Review**](categories/code-quality-review/) | 231 | Linting, code review, test generators, coverage |
| 🔗 | [**Integrations & Connectors**](categories/integrations-connectors/) | 206 | Third-party API bridges, webhooks, service connectors |
| 📋 | [**Runbooks & Diagnostics**](categories/runbooks-diagnostics/) | 199 | Incident response, troubleshooting, system diagnostics |
| 🔧 | [**CI/CD Integrations**](categories/ci-cd-integrations/) | 195 | Pipeline configs, deployment automation, build tooling |
| 📊 | [**Monitoring & Alerts**](categories/monitoring-alerts/) | 168 | Metrics, alerting rules, observability |
| 🔍 | [**Research & Scraping**](categories/research-scraping/) | 154 | Web research, content discovery, data collection |
| 📚 | [**Library & API Reference**](categories/library-api-reference/) | 139 | SDK docs, API parsers, symbol resolvers |
| 🎨 | [**Image & Creative Automation**](categories/image-creative-automation/) | 138 | Image generation, asset processing, design automation |
| 📅 | [**Calendar, Email & Productivity**](categories/calendar-email-productivity/) | 133 | Email automation, calendar management, task coordination |
| 🌐 | [**Browser Automation**](categories/browser-automation/) | 131 | Web scraping, UI testing, headless browser control |
| 🎙️ | [**Media & Transcription**](categories/media-transcription/) | 115 | Audio/video processing, speech-to-text |
| ✍️ | [**Content Writing & SEO**](categories/content-writing-seo/) | 102 | SEO content, blog automation, editorial workflows |
| 📰 | [**WordPress & CMS**](categories/wordpress-cms/) | 96 | Theme/plugin dev, WP-CLI automation, CMS management |
| 📦 | [**Security & Compliance**](categories/security-compliance/) | 1 | Skills in this category |

---

## Browse The Catalog

| | View | What you'll find |
|---|---|---|
| 🧭 | [**Live Browse**](https://agentskillexchange.com/browse-skills/) | Search, filters, skill detail panels, and install links on agentskillexchange.com |
| ⭐ | [**Top Starred**](TOP-STARS.md) | Skills backed by the most popular GitHub repos |
| 🔥 | [**Top Downloaded**](TOP-DOWNLOADS.md) | Skills backed by the most-used npm packages |
| 📖 | [**Full Catalog**](CATALOG.md) | Every skill, sorted by category and stars |
| 🔌 | [**JSON Index**](skills.json) | Machine-readable catalog for programmatic access |

---

## Programmatic Access

### JSON Index

[`skills.json`](skills.json) contains every skill with metadata and signals:

```json
{
  "name": "Playwright MCP Browser Automation",
  "slug": "playwright-mcp-browser-automation",
  "title": "Playwright MCP Browser Automation",
  "description": "Official Playwright-powered browser control for agent workflows.",
  "category": ["Browser Automation"],
  "framework": ["Claude Code", "Cursor", "MCP", "OpenClaw"],
  "verification": "security_reviewed",
  "signals": {
    "tool": "playwright",
    "github_stars": 84874,
    "npm_weekly_downloads": 39806814,
    "license": "Apache-2.0"
  }
}
```

### Optional Third-Party Installer

The `skills` npm package is maintained by Vercel Labs / third parties, not AgentSkillExchange. Pin the package version and use the exact `name` from `SKILL.md` when installing a skill.

```bash
# List all skills
npm exec --package=skills@1.5.7 -- skills add agentskillexchange/skills --list

# Search
npm exec --package=skills@1.5.7 -- skills add agentskillexchange/skills --search kubernetes

# Install
npm exec --package=skills@1.5.7 -- skills add agentskillexchange/skills --skill '<name>' -a '<agent>'
```

---

## Trust & Safety

Every skill is backed by a real tool, repo, or package. New skills require real provenance before publishing.

| Tier | Count | Meaning |
|------|------:|---|
| 📋 **Published** | 3,371 | In the catalog — every skill is backed by a real tool, repo, or package |
| 🛡️ **Security Reviewed** | 2,662 | Scanned for malicious patterns, prompt injection, and unsafe instructions |

More: [verification/](verification/)

---

## Submit a Skill

Two ways to add a skill:

### Option 1: Pull Request

1. Fork this repo
2. Copy `template/SKILL.md` to `skills/your-skill-slug/SKILL.md`
3. Fill in the frontmatter and content (see [spec/SKILL_SPEC.md](spec/SKILL_SPEC.md))
4. Open a PR

Requirements:
- Skill must wrap a real, existing tool (GitHub repo, npm package, documented API)
- Content must be 100+ words with real technical detail
- Must fit an existing category and framework

### Option 2: Create Skill Wizard

Use [agentskillexchange.com/create-skill](https://agentskillexchange.com/create-skill/) to generate a repo-ready `SKILL.md`, then open a pull request with the generated file.

---

## Skill Format

Each skill is a directory with a `SKILL.md`:

```
skills/
  playwright-mcp-browser-automation/
    SKILL.md
```

See the [full spec](spec/SKILL_SPEC.md) and [template](template/SKILL.md).

---

<div align="center">

*[agentskillexchange.com](https://agentskillexchange.com/)*

</div>
