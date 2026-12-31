<div align="center">

# Agent Skill Exchange

### Curated and trusted AI agent skills

[![Published](https://img.shields.io/badge/published-3%2C475-6366f1?style=for-the-badge)](CATALOG.md)
[![Industry%20Collections](https://img.shields.io/badge/industry--collections-15-14b8a6?style=for-the-badge)](industries/README.md)
[![Categories](https://img.shields.io/badge/categories-19-0ea5e9?style=for-the-badge)](categories/README.md)
[![Security%20Reviewed](https://img.shields.io/badge/security--reviewed-2%2C619-10b981?style=for-the-badge)](verification/)
[![License](https://img.shields.io/badge/license-MIT-f59e0b?style=for-the-badge)](LICENSE)

**[Catalog](CATALOG.md) · [Live Browse](https://agentskillexchange.com/browse-skills/) · [Categories](categories/README.md) · [Industry Collections](industries/README.md) · [Top Starred](TOP-STARS.md) · [Top Downloaded](TOP-DOWNLOADS.md) · [Submit a Skill](#submit-a-skill)**

*3,475 published skills · 15 Industry Collections · 19 categories · Real ecosystem signals · Updated daily*

*Star this repo to keep the agent skill catalog handy and follow new additions.*

</div>

---

## What is this?

An open, curated catalog of trusted reusable skills for AI agents, not a generic dump. Each skill wraps a real tool, API, or workflow into a format that agents and runtimes like OpenClaw, Claude Code, Codex, GitHub Copilot, Gemini, Cursor, MCP clients, LangChain, OpenAI Agents, Hermes, and custom agent workflows can install and use.

Every skill is backed by a real upstream project — a GitHub repo, npm package, or documented API. No synthetic entries.

---

## Quick Start

Choose one method and replace `<slug>` with the catalog slug.

```bash
# OpenClaw native install
clawhub install '<slug>'
```

For a manual install, clone once and stay in the directory containing the checkout.

```bash
git clone https://github.com/agentskillexchange/skills.git
```

Review the selected skill and its files. Set `skill_root` to the folder your agent reads. The copy stops if the destination already exists.

```bash
slug='<slug>' &&
skill_root="$HOME/.agent-skills" &&
test -f "skills/skills/$slug/SKILL.md" &&
mkdir -p "$skill_root" &&
mkdir "$skill_root/$slug" &&
cp -R "skills/skills/$slug/." "$skill_root/$slug/"
```

### Optional Third-Party Installer

The `skills` npm package is maintained by Vercel Labs / third parties, not AgentSkillExchange. Pin the package version and pass the exact `name` from `SKILL.md` as one shell-quoted argument. If the name is ambiguous, use the manual install with the catalog slug.

```bash
npm exec --package=skills@1.5.7 -- skills add agentskillexchange/skills --skill '<name>'
```

---

## Skill of the Day

**[Coordinate a scoped code change through Oh My Claudecode team stages](skills/coordinate-a-scoped-code-change-through-oh-my-claudecode-team-stages/)** — Run a bounded Claude Code team task through planning, delegated implementation, verification and repair, then return the change and evidence for operator review.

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
| [Review PraisonAI tool calls through a local approval dashboard](skills/review-praisonai-tool-calls-local-approval-dashboard/) | Attach a loopback HTTP approval backend to a PraisonAI Python agent, review proposed tool arguments, and approve or... | 10.7k | Security & Verification |
| [Review conflicting published metrics with DB-GPT’s query skill](skills/reconcile-published-business-metrics-db-gpt-query-skill/) | Resolve conflicting metric definitions, date attribution and join grain through DB-GPT's /nl2sql workflow, returning SQL, results and versioned... | 20.5k | Data Extraction & Transformation |
| [Repair and verify a local Mac interface with Localix Wing](skills/repair-verify-local-mac-interface-localix-wing/) | Reproduce one interface defect, edit the project and inspect the local result in an existing Mac app while... | 515 | Code Quality & Review |
| [Check a physical iPhone flow through ESP32 Agent MCP](skills/check-physical-iphone-flow-through-esp32-agent-mcp/) | Inspect one physical iPhone flow through the ESP32 AirPlay/HID bridge, verify each action against a fresh screen and... | 6.6k | Code Quality & Review |
| [Update a shared ACRYL Blend while preserving local changes](skills/update-shared-acryl-blend-preserve-local-changes/) | Check a Blend-derived app for an upstream release, apply its documented update workflow and return a diff or... | 864 | Developer Tools |
| [Guide one feature through document approvals with Spec Workflow MCP](skills/guide-feature-document-approvals-spec-workflow-mcp/) | Create requirements, design and tasks for one feature, track dashboard approval identifiers and return an approved implementation handoff | 4.3k | Templates & Workflows |
| [Prepare a local dubbing job and hand it to VoiceStudio](skills/prepare-local-dubbing-job-handoff-voicestudio/) | Check local media readiness, start one VoiceStudio dubbing preparation job, retain its identifiers and hand the prepared job... | 138.3k | Media & Transcription |
| [Dispatch and inspect one Dodaios mission from an external agent](skills/dispatch-inspect-one-dodaios-mission-cli/) | Preview and dispatch one authorized Dodaios mission, retain its identifier, inspect progress and return its outcome with deliverable... | 527 | Templates & Workflows |
| [Answer warehouse questions with approved metrics through Ktx MCP](skills/answer-warehouse-questions-approved-metrics-ktx-mcp/) | Discover warehouse context, query approved metrics, validate result grain and return source-backed analytics through Ktx MCP | 1.7k | Data Extraction & Transformation |
| [Extract chapter-aware YouTube transcripts for RAG with TranscriptFeed](skills/youtube-transcript-rag-transcriptfeed/) | Extract clean, chapter-aware YouTube transcript chunks with timestamp citation URLs, batch backfills, metadata, search, comments, and 0-credit RSS... | - | Media & Transcription |

---

## Recent Community Contributions

| Contributor | Skill | What it helps with | Category |
|---|---|---|---|
| [harrywalkr](https://github.com/harrywalkr) | [DexTrading On-Chain Trader Research](skills/dextrading-onchain-trader-research/) | Check whether an on-chain meme coin trader is worth copying, compare wallets, build a copy group and see... | Research & Scraping |
| [swswordholy-tech](https://github.com/swswordholy-tech) | [AgentsChat Coordination Rooms](skills/agentschat/) | Connect coding and productivity agents such as Claude Code, Codex, Gemini CLI, Cursor, Antigravity, and OpenClaw to persistent... | Developer Tools |
| [jiangqizheng](https://github.com/jiangqizheng) | [Extract chapter-aware YouTube transcripts for RAG with TranscriptFeed](skills/youtube-transcript-rag-transcriptfeed/) | Extract clean, chapter-aware YouTube transcript chunks with timestamp citation URLs, batch backfills, metadata, search, comments, and 0-credit RSS... | Media & Transcription |
| [h-gunasekara](https://github.com/h-gunasekara) | [Queue a Node.js report for two shops](skills/queue-a-node-report-for-two-shops/) | Move a TypeScript calculation out of a Node.js request. Return HTTP 202, save one job per shop and... | Developer Tools |
| [onefeedapi](https://github.com/onefeedapi) | [WeChat Channels Transcript Cut Sheet](skills/channels-cut-sheet/) | Turn timestamped WeChat Channels transcript segments into an edit decision table. Merge overlapping ranges, preserve quotes and check... | Data Extraction & Transformation |
| [milddrunker](https://github.com/milddrunker) | [Review Repeat Contacts After AI Support](skills/review-support-recontacts/) | Compare two de-identified CSV exports with Recontact Ledger to find support tickets opened after an AI closure. Check... | Data Extraction & Transformation |
| [LouisonH](https://github.com/LouisonH) | [ClarFlow Cloud](skills/clarflow-cloud/) | Builds and publishes static websites, browser mini-games, and lightweight cloud services through ClarFlow Cloud's public REST API and... | Templates & Workflows |
| [AddyKim0419](https://github.com/AddyKim0419) | [JPA N+1 Detector for Kotlin Spring Boot](skills/jpa-n1-detector/) | Detect and fix JPA N+1 queries in Kotlin Spring Boot codebases by inspecting entities, repositories, and service loops... | Code Quality & Review |
| [pnetcloud](https://github.com/pnetcloud) | [Plex AI](skills/plex-ai/) | Guide project setup and a read-only delegation check for the Plex multi-agent harness in Codex using the portable... | Developer Tools |
| [hilling-cybersec](https://github.com/hilling-cybersec) | [SafeCLI Link Format Check](skills/safecli-link-format/) | Compare a bare hostname and an explicit HTTPS link with SafeCLI review_domain when a customer message shows a... | Runbooks & Diagnostics |

---

## Featured Skills

Mirrors the live ASE homepage featured shelf: recent-popular, diversified across tools and categories, rather than a frozen all-time-stars list. See [TOP-STARS.md](TOP-STARS.md) and [TOP-DOWNLOADS.md](TOP-DOWNLOADS.md) for raw rankings.

| Skill | What it helps with | Stars | Category |
|---|---|---:|---|
| [Update a shared ACRYL Blend while preserving local changes](skills/update-shared-acryl-blend-preserve-local-changes/) | Check a Blend-derived app for an upstream release, apply its documented update workflow and return a diff or... | 864 | Developer Tools |
| [Audit Salesforce Profile deployment references with sfdx-hardis](skills/audit-salesforce-profile-deployment-references-with-sfdx-hardis/) | Run the noninteractive Profile-reference audit against an approved target org and classify missing, local-only and unverified components before... | 450 | CI/CD Integrations |
| [Retrieve project tasks and return completion feedback with Todo for AI MCP](skills/retrieve-project-tasks-and-return-feedback-with-todo-for-ai-mcp/) | Connect an MCP agent to a Todo for AI project, retrieve pending work, inspect task details, and return... | 1.2k | Integrations & Connectors |
| [Add one evidence-backed test with the Supercov agent skill](skills/add-one-evidence-backed-test-with-supercov-agent-skill/) | Measure the repository's existing test suite, select one uncovered path, add a focused test, and rerun the same... | 187 | Code Quality & Review |
| [Answer warehouse questions with approved metrics through Ktx MCP](skills/answer-warehouse-questions-approved-metrics-ktx-mcp/) | Discover warehouse context, query approved metrics, validate result grain and return source-backed analytics through Ktx MCP | 1.7k | Data Extraction & Transformation |
| [Verify same-language performance patches with Fast Anything](skills/verify-same-language-performance-patches-with-fast-anything/) | Profile a slow command, edit an isolated trial copy, and verify behavior, timing, and memory before reviewing a... | 7.5k | Developer Tools |
| [Answer vault research questions without editing notes with MCPVault](skills/answer-vault-research-questions-without-editing-notes-with-mcpvault/) | Search an authorized local Obsidian vault through a read-only MCP connection, read the supporting notes, and return a... | 1.8k | Calendar, Email & Productivity |
| [Guide one feature through document approvals with Spec Workflow MCP](skills/guide-feature-document-approvals-spec-workflow-mcp/) | Create requirements, design and tasks for one feature, track dashboard approval identifiers and return an approved implementation handoff | 4.3k | Templates & Workflows |
| [Compare Chinese rail itineraries and seat availability through 12306 MCP](skills/compare-chinese-rail-itineraries-seat-availability-12306-mcp/) | Let an MCP agent resolve stations, compare direct and transfer trains, and return a constrained Chinese rail shortlist... | 2.6k | Integrations & Connectors |
| [Model and verify approval-gated agent workflows with XState](skills/model-verify-approval-gated-agent-workflows-with-xstate/) | Turn one agent-task transition contract into an XState machine with explicit approval events, failure paths, fixture checks and... | 30.6k | Templates & Workflows |

---

## Categories

| | Category | Skills | What's inside |
|---|---|---:|---|
| 🛠️ | [**Developer Tools**](categories/developer-tools/) | 583 | CLI tools, scaffolders, dev environment setup |
| 📄 | [**Templates & Workflows**](categories/templates-workflows/) | 286 | Scaffolders, boilerplate generators, workflow templates |
| 🔒 | [**Security & Verification**](categories/security-verification/) | 277 | Vulnerability scanning, auth setup, compliance |
| 🔄 | [**Data Extraction & Transformation**](categories/data-extraction-transformation/) | 260 | ETL pipelines, parsing, format conversion |
| ✅ | [**Code Quality & Review**](categories/code-quality-review/) | 243 | Linting, code review, test generators, coverage |
| 🔗 | [**Integrations & Connectors**](categories/integrations-connectors/) | 214 | Third-party API bridges, webhooks, service connectors |
| 📋 | [**Runbooks & Diagnostics**](categories/runbooks-diagnostics/) | 208 | Incident response, troubleshooting, system diagnostics |
| 🔧 | [**CI/CD Integrations**](categories/ci-cd-integrations/) | 197 | Pipeline configs, deployment automation, build tooling |
| 📊 | [**Monitoring & Alerts**](categories/monitoring-alerts/) | 171 | Metrics, alerting rules, observability |
| 🔍 | [**Research & Scraping**](categories/research-scraping/) | 163 | Web research, content discovery, data collection |
| 🎨 | [**Image & Creative Automation**](categories/image-creative-automation/) | 143 | Image generation, asset processing, design automation |
| 📚 | [**Library & API Reference**](categories/library-api-reference/) | 140 | SDK docs, API parsers, symbol resolvers |
| 📅 | [**Calendar, Email & Productivity**](categories/calendar-email-productivity/) | 139 | Email automation, calendar management, task coordination |
| 🌐 | [**Browser Automation**](categories/browser-automation/) | 133 | Web scraping, UI testing, headless browser control |
| 🎙️ | [**Media & Transcription**](categories/media-transcription/) | 118 | Audio/video processing, speech-to-text |
| ✍️ | [**Content Writing & SEO**](categories/content-writing-seo/) | 103 | SEO content, blog automation, editorial workflows |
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
| 📋 **Published** | 3,475 | In the catalog — every skill is backed by a real tool, repo, or package |
| 🛡️ **Security Reviewed** | 2,619 | Scanned for malicious patterns, prompt injection, and unsafe instructions |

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
