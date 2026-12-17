<div align="center">

# Agent Skill Exchange

### Curated and trusted AI agent skills

[![Published](https://img.shields.io/badge/published-3%2C398-6366f1?style=for-the-badge)](CATALOG.md)
[![Industry%20Collections](https://img.shields.io/badge/industry--collections-15-14b8a6?style=for-the-badge)](industries/README.md)
[![Categories](https://img.shields.io/badge/categories-19-0ea5e9?style=for-the-badge)](categories/README.md)
[![Security%20Reviewed](https://img.shields.io/badge/security--reviewed-2%2C642-10b981?style=for-the-badge)](verification/)
[![License](https://img.shields.io/badge/license-MIT-f59e0b?style=for-the-badge)](LICENSE)

**[Catalog](CATALOG.md) · [Live Browse](https://agentskillexchange.com/browse-skills/) · [Categories](categories/README.md) · [Industry Collections](industries/README.md) · [Top Starred](TOP-STARS.md) · [Top Downloaded](TOP-DOWNLOADS.md) · [Submit a Skill](#submit-a-skill)**

*3,398 published skills · 15 Industry Collections · 19 categories · Real ecosystem signals · Updated daily*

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

**[Use RAGFlow as a retrieval and context layer for agent workflows](skills/use-ragflow-as-a-retrieval-and-context-layer-for-agent-workflows/)** — Build a supervised RAG context layer with RAGFlow so agents can index documents, retrieve grounded context, and answer with traceable source support.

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
| [Plan and preview a Cloudflare AI product with A7s Builder](skills/plan-and-preview-a-cloudflare-ai-product-with-a7s-builder/) | Translate an AI-product brief into a module plan, inspect proposed writes, and build a local sample preview with... | 170 | Templates & Workflows |
| [Inspect QGIS layers and render a verified map preview through MCP](skills/inspect-qgis-layers-render-map-preview-mcp/) | Inspect one open QGIS project, check layer CRS and bounded feature samples, and return a rendered map with... | 503 | Integrations & Connectors |
| [Resume a coding task across agent harnesses with ai-memory](skills/resume-coding-task-across-agent-harnesses-ai-memory/) | Carry one repository task from Claude Code to Codex or another supported harness, inspect its handoff, and verify... | 17.1k | Developer Tools |
| [Graviola B2B Prospect Research](skills/graviola-b2b-prospect-research/) | Guide a bounded, evidence-based B2B people search through Graviola MCP, from ICP criteria to a reviewed shortlist and... | - | Research & Scraping |
| [Inspect WeChat Mini Program pages and diagnose runtime errors with WeChat DevTools MCP](skills/inspect-wechat-mini-program-pages-and-diagnose-runtime-errors/) | Run a bounded Mini Program page inspection through WeChat DevTools MCP, verify page state, and return runtime errors... | 181 | Developer Tools |
| [Draw and visually check consistent SVG icon sets with Kubai Icons](skills/draw-and-visually-check-consistent-svg-icon-sets-with-kubai-icons/) | Create product-specific icons with Kubai Icons, compare them against the existing set, and deliver checked animated assets or... | 2.1k | Image & Creative Automation |
| [Hermes Labs Evidence Review](skills/hermes-evidence-review/) | Check whether missing evaluation cases could change a release decision. Use the planned case roster and scored totals... | - | Code Quality & Review |
| [Review and recover Claude Code edits with Aletheore Shield](skills/review-recover-claude-code-edits-aletheore-shield/) | Set up reviewed Claude Code hooks to checkpoint edits, inspect advisory change-risk findings and session receipts, and restore... | 761 | Security & Verification |
| [Marchés du Maroc Moroccan Public Tenders Over MCP](skills/marches-du-maroc-moroccan-public-tenders-over-mcp/) | Gives an agent one MCP connection to Moroccan public procurement: search open and past tenders (appels d'offres) and... | 4 | Research & Scraping |
| [Deploy apps and run pipelines with Buddy](skills/buddy-deploy-and-pipelines/) | Use the official Buddy.Works skill to deploy apps, expose local ports through tunnels, attach domains, and create, run... | 20 | CI/CD Integrations |

---

## Recent Community Contributions

| Contributor | Skill | What it helps with | Category |
|---|---|---|---|
| [roli-lpci](https://github.com/roli-lpci) | [Little Canary Inbound Prompt Screening](skills/little-canary-inbound-screening/) | Use Little Canary when a host can screen untrusted text before passing it to a primary model and... | Security & Verification |
| [tonipcv](https://github.com/tonipcv) | [Graviola B2B Prospect Research](skills/graviola-b2b-prospect-research/) | Guide a bounded, evidence-based B2B people search through Graviola MCP, from ICP criteria to a reviewed shortlist and... | Research & Scraping |
| [roli-lpci](https://github.com/roli-lpci) | [Hermes Labs Evidence Review](skills/hermes-evidence-review/) | Check whether missing evaluation cases could change a release decision. Use the planned case roster and scored totals... | Code Quality & Review |
| [al-global-tech](https://github.com/al-global-tech) | [Generate Images and Video with UberLLM](skills/generate-images-and-video-with-uberllm/) | Discovers current UberLLM image and video models, reads each model's live request schema, checks the price with a... | Image & Creative Automation |
| [czuli](https://github.com/czuli) | [Deploy apps and run pipelines with Buddy](skills/buddy-deploy-and-pipelines/) | Use the official Buddy.Works skill to deploy apps, expose local ports through tunnels, attach domains, and create, run... | CI/CD Integrations |
| [liuxiaopai-ai](https://github.com/liuxiaopai-ai) | [A7s Analytics (A7s.ai)](skills/a7s-analytics/) | Inventory existing web analytics SDKs and custom events offline across 11 providers with inventory-analytics.mjs, classify interactive versus passive-skip... | Developer Tools |
| [dhyabi2](https://github.com/dhyabi2) | [Verify a Nano (XNO) Payment](skills/verify-nano-payment/) | Verify that a Nano (XNO) payment has settled: confirm a send/receive block, read its amount and pay-to account... | Integrations & Connectors |
| [walidboulanouar](https://github.com/walidboulanouar) | [Marchés du Maroc Moroccan Public Tenders Over MCP](skills/marches-du-maroc-moroccan-public-tenders-over-mcp/) | Gives an agent one MCP connection to Moroccan public procurement: search open and past tenders (appels d'offres) and... | Research & Scraping |
| [theguysaccount](https://github.com/theguysaccount) | [Creditable Founder Applications](skills/creditable/) | Find dated pre-seed and seed pitch routes, compare startup credit options and prepare a founder-approved Creditable application | Integrations & Connectors |
| [marcello-pichini](https://github.com/marcello-pichini) | [AI Science Evidence](skills/ai-science-evidence/) | Trace AI-enabled scientific findings to original papers and distinguish the AI role, what the study tested, and what... | Research & Scraping |

---

## Featured Skills

Mirrors the live ASE homepage featured shelf: recent-popular, diversified across tools and categories, rather than a frozen all-time-stars list. See [TOP-STARS.md](TOP-STARS.md) and [TOP-DOWNLOADS.md](TOP-DOWNLOADS.md) for raw rankings.

| Skill | What it helps with | Stars | Category |
|---|---|---:|---|
| [Compare Chinese rail itineraries and seat availability through 12306 MCP](skills/compare-chinese-rail-itineraries-seat-availability-12306-mcp/) | Let an MCP agent resolve stations, compare direct and transfer trains, and return a constrained Chinese rail shortlist... | 2.6k | Integrations & Connectors |
| [Model and verify approval-gated agent workflows with XState](skills/model-verify-approval-gated-agent-workflows-with-xstate/) | Turn one agent-task transition contract into an XState machine with explicit approval events, failure paths, fixture checks and... | 30.6k | Templates & Workflows |
| [Answer vault research questions without editing notes with MCPVault](skills/answer-vault-research-questions-without-editing-notes-with-mcpvault/) | Search an authorized local Obsidian vault through a read-only MCP connection, read the supporting notes, and return a... | 1.8k | Calendar, Email & Productivity |
| [Turn UI bug recordings into timestamped agent evidence with Clipy](skills/turn-ui-bug-recordings-into-timestamped-agent-evidence-with-clipy/) | Capture a narrated UI reproduction locally, then give an agent the transcript, selected frames and timestamps needed to... | 2.1k | Media & Transcription |
| [Verify same-language performance patches with Fast Anything](skills/verify-same-language-performance-patches-with-fast-anything/) | Profile a slow command, edit an isolated trial copy, and verify behavior, timing, and memory before reviewing a... | 7.5k | Developer Tools |
| [Revise and verify multipage Draw.io diagrams through MCP](skills/revise-verify-multipage-drawio-diagrams-through-mcp/) | Inspect and revise a selected Draw.io document and page through MCP, verify its cells and connections, then save... | 1.5k | Image & Creative Automation |
| [Inspect a scoped workspace hierarchy through PipesHub MCP](skills/inventory-a-scoped-workspace-hierarchy-through-pipeshub-mcp/) | Paginate a named folder, space, or epic into a source-linked record inventory, preserving scope and reporting indexing, access... | 4.1k | Integrations & Connectors |
| [Coordinate a scoped code change through Oh My Claudecode team stages](skills/coordinate-a-scoped-code-change-through-oh-my-claudecode-team-stages/) | Run a bounded Claude Code team task through planning, delegated implementation, verification and repair, then return the change... | 40.9k | Templates & Workflows |
| [Resume a coding task across agent harnesses with ai-memory](skills/resume-coding-task-across-agent-harnesses-ai-memory/) | Carry one repository task from Claude Code to Codex or another supported harness, inspect its handoff, and verify... | 17.1k | Developer Tools |
| [Carve and inspect rotatable pixel-art sprite stacks from four views](skills/carve-and-inspect-rotatable-pixel-art-sprite-stacks-from-four-views/) | Use the upstream Sprite Stacking skill to turn matching orthographic views into a slice strip, inspect rotation artifacts... | 2.3k | Image & Creative Automation |

---

## Categories

| | Category | Skills | What's inside |
|---|---|---:|---|
| 🛠️ | [**Developer Tools**](categories/developer-tools/) | 566 | CLI tools, scaffolders, dev environment setup |
| 📄 | [**Templates & Workflows**](categories/templates-workflows/) | 281 | Scaffolders, boilerplate generators, workflow templates |
| 🔒 | [**Security & Verification**](categories/security-verification/) | 275 | Vulnerability scanning, auth setup, compliance |
| 🔄 | [**Data Extraction & Transformation**](categories/data-extraction-transformation/) | 252 | ETL pipelines, parsing, format conversion |
| ✅ | [**Code Quality & Review**](categories/code-quality-review/) | 234 | Linting, code review, test generators, coverage |
| 🔗 | [**Integrations & Connectors**](categories/integrations-connectors/) | 209 | Third-party API bridges, webhooks, service connectors |
| 📋 | [**Runbooks & Diagnostics**](categories/runbooks-diagnostics/) | 199 | Incident response, troubleshooting, system diagnostics |
| 🔧 | [**CI/CD Integrations**](categories/ci-cd-integrations/) | 196 | Pipeline configs, deployment automation, build tooling |
| 📊 | [**Monitoring & Alerts**](categories/monitoring-alerts/) | 168 | Metrics, alerting rules, observability |
| 🔍 | [**Research & Scraping**](categories/research-scraping/) | 157 | Web research, content discovery, data collection |
| 🎨 | [**Image & Creative Automation**](categories/image-creative-automation/) | 141 | Image generation, asset processing, design automation |
| 📚 | [**Library & API Reference**](categories/library-api-reference/) | 139 | SDK docs, API parsers, symbol resolvers |
| 📅 | [**Calendar, Email & Productivity**](categories/calendar-email-productivity/) | 135 | Email automation, calendar management, task coordination |
| 🌐 | [**Browser Automation**](categories/browser-automation/) | 132 | Web scraping, UI testing, headless browser control |
| 🎙️ | [**Media & Transcription**](categories/media-transcription/) | 115 | Audio/video processing, speech-to-text |
| ✍️ | [**Content Writing & SEO**](categories/content-writing-seo/) | 102 | SEO content, blog automation, editorial workflows |
| 📰 | [**WordPress & CMS**](categories/wordpress-cms/) | 96 | Theme/plugin dev, WP-CLI automation, CMS management |
| 📦 | [**Security & Compliance**](categories/security-compliance/) | 1 | Skills in this category |
| 📦 | [**business**](categories/business/) | 1 | Skills in this category |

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
| 📋 **Published** | 3,398 | In the catalog — every skill is backed by a real tool, repo, or package |
| 🛡️ **Security Reviewed** | 2,642 | Scanned for malicious patterns, prompt injection, and unsafe instructions |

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
