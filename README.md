<div align="center">

# Agent Skill Exchange

### Curated and trusted AI agent skills

[![Published](https://img.shields.io/badge/published-3%2C461-6366f1?style=for-the-badge)](CATALOG.md)
[![Industry%20Collections](https://img.shields.io/badge/industry--collections-15-14b8a6?style=for-the-badge)](industries/README.md)
[![Categories](https://img.shields.io/badge/categories-19-0ea5e9?style=for-the-badge)](categories/README.md)
[![Security%20Reviewed](https://img.shields.io/badge/security--reviewed-2%2C617-10b981?style=for-the-badge)](verification/)
[![License](https://img.shields.io/badge/license-MIT-f59e0b?style=for-the-badge)](LICENSE)

**[Catalog](CATALOG.md) · [Live Browse](https://agentskillexchange.com/browse-skills/) · [Categories](categories/README.md) · [Industry Collections](industries/README.md) · [Top Starred](TOP-STARS.md) · [Top Downloaded](TOP-DOWNLOADS.md) · [Submit a Skill](#submit-a-skill)**

*3,461 published skills · 15 Industry Collections · 19 categories · Real ecosystem signals · Updated daily*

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

**[Metabase Open Source Business Intelligence and Embedded Analytics](skills/metabase-open-source-business-intelligence-and-embedded-analytics/)** — Metabase is an open source business intelligence platform for querying data, building dashboards, and embedding analytics. It gives agents a real analytics surface for answering operational questions, creating…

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
| [Verify test-page interactions in Chromium-free workers with Assemblium MCP](skills/verify-test-page-interactions-chromium-free-workers-assemblium-mcp/) | Verify one authorized test-page interaction through Assemblium MCP, then return element references, expected-result evidence and a marked screenshot... | 368 | Browser Automation |
| [Queue a Node.js report for two shops](skills/queue-a-node-report-for-two-shops/) | Move a TypeScript calculation out of a Node.js request. Return HTTP 202, save one job per shop and... | - | Developer Tools |
| [Review Repeat Contacts After AI Support](skills/review-support-recontacts/) | Compare two de-identified CSV exports with Recontact Ledger to find support tickets opened after an AI closure. Check... | - | Data Extraction & Transformation |
| [WeChat Channels Transcript Cut Sheet](skills/channels-cut-sheet/) | Turn timestamped WeChat Channels transcript segments into an edit decision table. Merge overlapping ranges, preserve quotes and check... | - | Data Extraction & Transformation |
| [JPA N+1 Detector for Kotlin Spring Boot](skills/jpa-n1-detector/) | Detect and fix JPA N+1 queries in Kotlin Spring Boot codebases by inspecting entities, repositories, and service loops... | - | Code Quality & Review |
| [ClarFlow Cloud](skills/clarflow-cloud/) | Builds and publishes static websites, browser mini-games, and lightweight cloud services through ClarFlow Cloud's public REST API and... | - | Templates & Workflows |
| [Audit Salesforce Profile deployment references with sfdx-hardis](skills/audit-salesforce-profile-deployment-references-with-sfdx-hardis/) | Run the noninteractive Profile-reference audit against an approved target org and classify missing, local-only and unverified components before... | 450 | CI/CD Integrations |
| [Check Rook Ceph cluster health before an upgrade](skills/check-rook-ceph-cluster-health-before-an-upgrade/) | Collect Rook/Ceph health evidence through an existing toolbox, check daemon and placement-group readiness, and return a bounded pre-upgrade... | 13.8k | Runbooks & Diagnostics |
| [Run bounded background test jobs to completion with Pi Agent Rust](skills/run-bounded-background-test-jobs-to-completion-with-pi-agent-rust/) | Run one scoped repository test job through Pi Rust print mode, wait for background completion notices, and reconcile... | 2.1k | Developer Tools |
| [SafeCLI Link Format Check](skills/safecli-link-format/) | Compare a bare hostname and an explicit HTTPS link with SafeCLI review_domain when a customer message shows a... | - | Runbooks & Diagnostics |

---

## Recent Community Contributions

| Contributor | Skill | What it helps with | Category |
|---|---|---|---|
| [h-gunasekara](https://github.com/h-gunasekara) | [Queue a Node.js report for two shops](skills/queue-a-node-report-for-two-shops/) | Move a TypeScript calculation out of a Node.js request. Return HTTP 202, save one job per shop and... | Developer Tools |
| [onefeedapi](https://github.com/onefeedapi) | [WeChat Channels Transcript Cut Sheet](skills/channels-cut-sheet/) | Turn timestamped WeChat Channels transcript segments into an edit decision table. Merge overlapping ranges, preserve quotes and check... | Data Extraction & Transformation |
| [milddrunker](https://github.com/milddrunker) | [Review Repeat Contacts After AI Support](skills/review-support-recontacts/) | Compare two de-identified CSV exports with Recontact Ledger to find support tickets opened after an AI closure. Check... | Data Extraction & Transformation |
| [LouisonH](https://github.com/LouisonH) | [ClarFlow Cloud](skills/clarflow-cloud/) | Builds and publishes static websites, browser mini-games, and lightweight cloud services through ClarFlow Cloud's public REST API and... | Templates & Workflows |
| [AddyKim0419](https://github.com/AddyKim0419) | [JPA N+1 Detector for Kotlin Spring Boot](skills/jpa-n1-detector/) | Detect and fix JPA N+1 queries in Kotlin Spring Boot codebases by inspecting entities, repositories, and service loops... | Code Quality & Review |
| [pnetcloud](https://github.com/pnetcloud) | [Plex AI](skills/plex-ai/) | Guide project setup and a read-only delegation check for the Plex multi-agent harness in Codex using the portable... | Developer Tools |
| [hilling-cybersec](https://github.com/hilling-cybersec) | [SafeCLI Link Format Check](skills/safecli-link-format/) | Compare a bare hostname and an explicit HTTPS link with SafeCLI review_domain when a customer message shows a... | Runbooks & Diagnostics |
| [AminDhouib](https://github.com/AminDhouib) | [Add Custom Domains to a SaaS with DoDomain](skills/add-custom-domains-to-a-saas-with-dodomain/) | Add a customer-facing custom domain flow to a SaaS product with the DoDomain REST API (POST /api/v1/sessions), the... | Integrations & Connectors |
| [Nephtys000](https://github.com/Nephtys000) | [RouteProof](skills/routeproof/) | Review website contact routes for sales, support, booking or general inquiries. Use for business contact research, checking a... | Research & Scraping |
| [abdumutalipabay0](https://github.com/abdumutalipabay0) | [itwalks Walking Robots](skills/itwalks/) | Find a walking gait for a small legged robot with hobby servos in a MuJoCo simulation, test it... | Developer Tools |

---

## Featured Skills

Mirrors the live ASE homepage featured shelf: recent-popular, diversified across tools and categories, rather than a frozen all-time-stars list. See [TOP-STARS.md](TOP-STARS.md) and [TOP-DOWNLOADS.md](TOP-DOWNLOADS.md) for raw rankings.

| Skill | What it helps with | Stars | Category |
|---|---|---:|---|
| [Add one evidence-backed test with the Supercov agent skill](skills/add-one-evidence-backed-test-with-supercov-agent-skill/) | Measure the repository's existing test suite, select one uncovered path, add a focused test, and rerun the same... | 187 | Code Quality & Review |
| [Verify same-language performance patches with Fast Anything](skills/verify-same-language-performance-patches-with-fast-anything/) | Profile a slow command, edit an isolated trial copy, and verify behavior, timing, and memory before reviewing a... | 7.5k | Developer Tools |
| [Audit Salesforce Profile deployment references with sfdx-hardis](skills/audit-salesforce-profile-deployment-references-with-sfdx-hardis/) | Run the noninteractive Profile-reference audit against an approved target org and classify missing, local-only and unverified components before... | 450 | CI/CD Integrations |
| [Retrieve project tasks and return completion feedback with Todo for AI MCP](skills/retrieve-project-tasks-and-return-feedback-with-todo-for-ai-mcp/) | Connect an MCP agent to a Todo for AI project, retrieve pending work, inspect task details, and return... | 1.2k | Integrations & Connectors |
| [Answer vault research questions without editing notes with MCPVault](skills/answer-vault-research-questions-without-editing-notes-with-mcpvault/) | Search an authorized local Obsidian vault through a read-only MCP connection, read the supporting notes, and return a... | 1.8k | Calendar, Email & Productivity |
| [Compare Chinese rail itineraries and seat availability through 12306 MCP](skills/compare-chinese-rail-itineraries-seat-availability-12306-mcp/) | Let an MCP agent resolve stations, compare direct and transfer trains, and return a constrained Chinese rail shortlist... | 2.6k | Integrations & Connectors |
| [Model and verify approval-gated agent workflows with XState](skills/model-verify-approval-gated-agent-workflows-with-xstate/) | Turn one agent-task transition contract into an XState machine with explicit approval events, failure paths, fixture checks and... | 30.6k | Templates & Workflows |
| [Preview and verify an Orca-to-Risso home migration](skills/preview-verify-orca-to-risso-home-migration/) | Preview and review Risso’s own Orca home migration, preserve conflict backups, and verify saved sessions before retiring the... | 491 | Developer Tools |
| [Run schema-validated read-only repository reviews with Gemini App2API](skills/run-schema-validated-read-only-repository-reviews-with-gemini-app2api/) | Ask Gemini for a bounded repository review through read-only workspace tools, validate the JSON result, and return checked... | 602 | Code Quality & Review |
| [Answer from pinned organizational knowledge with Knolo MCP](skills/answer-from-pinned-organizational-knowledge-with-knolo-mcp/) | Search approved local Knowledge Images through MCP, retrieve policy-allowed passages, and return answers with object citations and query... | 1.4k | Data Extraction & Transformation |

---

## Categories

| | Category | Skills | What's inside |
|---|---|---:|---|
| 🛠️ | [**Developer Tools**](categories/developer-tools/) | 581 | CLI tools, scaffolders, dev environment setup |
| 📄 | [**Templates & Workflows**](categories/templates-workflows/) | 284 | Scaffolders, boilerplate generators, workflow templates |
| 🔒 | [**Security & Verification**](categories/security-verification/) | 276 | Vulnerability scanning, auth setup, compliance |
| 🔄 | [**Data Extraction & Transformation**](categories/data-extraction-transformation/) | 258 | ETL pipelines, parsing, format conversion |
| ✅ | [**Code Quality & Review**](categories/code-quality-review/) | 239 | Linting, code review, test generators, coverage |
| 🔗 | [**Integrations & Connectors**](categories/integrations-connectors/) | 214 | Third-party API bridges, webhooks, service connectors |
| 📋 | [**Runbooks & Diagnostics**](categories/runbooks-diagnostics/) | 208 | Incident response, troubleshooting, system diagnostics |
| 🔧 | [**CI/CD Integrations**](categories/ci-cd-integrations/) | 197 | Pipeline configs, deployment automation, build tooling |
| 📊 | [**Monitoring & Alerts**](categories/monitoring-alerts/) | 171 | Metrics, alerting rules, observability |
| 🔍 | [**Research & Scraping**](categories/research-scraping/) | 162 | Web research, content discovery, data collection |
| 🎨 | [**Image & Creative Automation**](categories/image-creative-automation/) | 143 | Image generation, asset processing, design automation |
| 📚 | [**Library & API Reference**](categories/library-api-reference/) | 140 | SDK docs, API parsers, symbol resolvers |
| 📅 | [**Calendar, Email & Productivity**](categories/calendar-email-productivity/) | 139 | Email automation, calendar management, task coordination |
| 🌐 | [**Browser Automation**](categories/browser-automation/) | 133 | Web scraping, UI testing, headless browser control |
| 🎙️ | [**Media & Transcription**](categories/media-transcription/) | 116 | Audio/video processing, speech-to-text |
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
| 📋 **Published** | 3,461 | In the catalog — every skill is backed by a real tool, repo, or package |
| 🛡️ **Security Reviewed** | 2,617 | Scanned for malicious patterns, prompt injection, and unsafe instructions |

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
