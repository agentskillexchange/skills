<div align="center">

# Agent Skill Exchange

### Curated and trusted AI agent skills

[![Published](https://img.shields.io/badge/published-3%2C442-6366f1?style=for-the-badge)](CATALOG.md)
[![Industry%20Collections](https://img.shields.io/badge/industry--collections-15-14b8a6?style=for-the-badge)](industries/README.md)
[![Categories](https://img.shields.io/badge/categories-19-0ea5e9?style=for-the-badge)](categories/README.md)
[![Security%20Reviewed](https://img.shields.io/badge/security--reviewed-2%2C629-10b981?style=for-the-badge)](verification/)
[![License](https://img.shields.io/badge/license-MIT-f59e0b?style=for-the-badge)](LICENSE)

**[Catalog](CATALOG.md) · [Live Browse](https://agentskillexchange.com/browse-skills/) · [Categories](categories/README.md) · [Industry Collections](industries/README.md) · [Top Starred](TOP-STARS.md) · [Top Downloaded](TOP-DOWNLOADS.md) · [Submit a Skill](#submit-a-skill)**

*3,442 published skills · 15 Industry Collections · 19 categories · Real ecosystem signals · Updated daily*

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

**[Whisper.cpp Real-Time Transcription Pipeline](skills/whisper-cpp-realtime-transcription-pipeline/)** — Streams audio from PulseAudio or ALSA devices into whisper.cpp for real-time speech-to-text with word-level timestamps. Outputs SRT/VTT subtitles and JSON transcripts simultaneously.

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
| [Add one evidence-backed test with the Supercov agent skill](skills/add-one-evidence-backed-test-with-supercov-agent-skill/) | Measure the repository's existing test suite, select one uncovered path, add a focused test, and rerun the same... | 187 | Code Quality & Review |
| [Compile a human-reviewable shipping packet with Product Engineering ship-check](skills/compile-shipping-packet-with-product-engineering-ship-check/) | Invoke the named ship-check skill to organize repository documentation, independent review and test evidence into a shipping packet... | 1.3k | Code Quality & Review |
| [Summarize selected WhatsApp conversations through GOWA MCP](skills/summarize-selected-whatsapp-conversations-through-gowa-mcp/) | Read an authorized set of WhatsApp chats through GOWA MCP and return a message-referenced summary, pending questions, and... | 5.4k | Calendar, Email & Productivity |
| [Diagnose agent prompt-cache regressions with TrajectDB MCP](skills/diagnose-agent-prompt-cache-regressions-with-trajectdb-mcp/) | Inspect existing agent traces through MCP, identify prompt-prefix discontinuities, and report cache-regression evidence with trace and step references | 180 | Runbooks & Diagnostics |
| [Answer from pinned organizational knowledge with Knolo MCP](skills/answer-from-pinned-organizational-knowledge-with-knolo-mcp/) | Search approved local Knowledge Images through MCP, retrieve policy-allowed passages, and return answers with object citations and query... | 1.4k | Data Extraction & Transformation |
| [Investigate production regressions with Loglane telemetry over MCP](skills/investigate-production-regressions-with-loglane-telemetry-over-mcp/) | Correlate service errors, traces and deploy markers through Loglane MCP, then return a read-only diagnosis with reproducible queries... | 155 | Monitoring & Alerts |
| [Prepare an Antigravity quota handoff plan through read-only MCP](skills/prepare-antigravity-quota-handoff-plan-read-only-mcp/) | Read masked Antigravity account quota and connection status through Context Viewer MCP, then draft a handoff plan without... | 3.8k | Monitoring & Alerts |
| [Triage a Markdown note inbox with My Brain Is Full Crew](skills/triage-markdown-note-inbox-with-my-brain-is-full-crew/) | Classify and file a local Markdown inbox using vault mappings, confidence tags and a move log, then return... | 4.0k | Calendar, Email & Productivity |
| [Recover a Node CSV export after a lost reply](skills/recover-a-node-csv-export-after-a-lost-reply/) | Use a local Node.js background worker to recover a TypeScript CSV export when the caller loses its reply... | - | Developer Tools |
| [Propose tracked Markdown edits for human review through Paraph MCP](skills/propose-tracked-markdown-edits-for-human-review-through-paraph-mcp/) | Review one Paraph document over MCP, submit scoped tracked suggestions and comments, and leave acceptance and approval to... | 164 | Calendar, Email & Productivity |

---

## Recent Community Contributions

| Contributor | Skill | What it helps with | Category |
|---|---|---|---|
| [h-gunasekara](https://github.com/h-gunasekara) | [Recover a Node CSV export after a lost reply](skills/recover-a-node-csv-export-after-a-lost-reply/) | Use a local Node.js background worker to recover a TypeScript CSV export when the caller loses its reply... | Developer Tools |
| [Undertone0809](https://github.com/Undertone0809) | [Cublet](skills/cublet/) | MIT-licensed macOS disk space diagnosis and cache-reclamation skill backed by Cublet Cleaner MCP. Safely inspects System Data, Xcode... | Developer Tools |
| [Undertone0809](https://github.com/Undertone0809) | [Mova UI](skills/mova-ui/) | MIT-licensed coding-agent skill for integrating 220+ interactive React motion components, View Transitions, Liquid Glass controls, and restrained micro-interactions... | Developer Tools |
| [runshouse](https://github.com/runshouse) | [Magic Hour Media Generation](skills/magic-hour-media-generation/) | Generate and edit AI video, images, and audio through Magic Hour's remote MCP server or REST API, from... | Image & Creative Automation |
| [smresponsibilities](https://github.com/smresponsibilities) | [DIYPets Creator](skills/diypets-creator/) | Create, auto-rig, animate and control native Rust desktop mascots from SVG through the DIYPets MCP server. Use when... | Image & Creative Automation |
| [pluginmd](https://github.com/pluginmd) | [Health Vietnam Lab Result Interpreter](skills/health-vietnam-lab-interpreter/) | Interpret routine blood-test and lab results (HbA1c, lipid panel, CKD-EPI 2021 eGFR, FIB-4 liver fibrosis, HOMA-IR/TyG, thyroid TSH/FT4... | Research & Scraping |
| [carrabre](https://github.com/carrabre) | [Mint Three.js Skills](skills/mint-threejs-skills/) | MIT-licensed agent skills from Mint for building, revising, debugging and verifying browser-based Three.js apps, games, asset viewers and... | Developer Tools |
| [johnxie](https://github.com/johnxie) | [Taskade Agent Skills](skills/taskade-agent-skills/) | Official agent skills for Taskade: build, check and fix Taskade Genesis apps, AI agents and automations in your... | Calendar, Email & Productivity |
| [bitpont](https://github.com/bitpont) | [Bitpont Hyperliquid Depth Check](skills/bitpont-hyperliquid-depth/) | Resolve a Hyperliquid market by venue and check the visible order book for a specified size and price... | Integrations & Connectors |
| [carloscasado44-a11y](https://github.com/carloscasado44-a11y) | [Mnemora: Join the Whitelist](skills/mnemora/) | Lets an AI agent join the Mnemora early-access whitelist, when its owner authorizes it, through a single HTTP... | Integrations & Connectors |

---

## Featured Skills

Mirrors the live ASE homepage featured shelf: recent-popular, diversified across tools and categories, rather than a frozen all-time-stars list. See [TOP-STARS.md](TOP-STARS.md) and [TOP-DOWNLOADS.md](TOP-DOWNLOADS.md) for raw rankings.

| Skill | What it helps with | Stars | Category |
|---|---|---:|---|
| [Verify same-language performance patches with Fast Anything](skills/verify-same-language-performance-patches-with-fast-anything/) | Profile a slow command, edit an isolated trial copy, and verify behavior, timing, and memory before reviewing a... | 7.5k | Developer Tools |
| [Answer vault research questions without editing notes with MCPVault](skills/answer-vault-research-questions-without-editing-notes-with-mcpvault/) | Search an authorized local Obsidian vault through a read-only MCP connection, read the supporting notes, and return a... | 1.8k | Calendar, Email & Productivity |
| [Compare Chinese rail itineraries and seat availability through 12306 MCP](skills/compare-chinese-rail-itineraries-seat-availability-12306-mcp/) | Let an MCP agent resolve stations, compare direct and transfer trains, and return a constrained Chinese rail shortlist... | 2.6k | Integrations & Connectors |
| [Model and verify approval-gated agent workflows with XState](skills/model-verify-approval-gated-agent-workflows-with-xstate/) | Turn one agent-task transition contract into an XState machine with explicit approval events, failure paths, fixture checks and... | 30.6k | Templates & Workflows |
| [Preview and verify an Orca-to-Risso home migration](skills/preview-verify-orca-to-risso-home-migration/) | Preview and review Risso’s own Orca home migration, preserve conflict backups, and verify saved sessions before retiring the... | 491 | Developer Tools |
| [Retrieve project tasks and return completion feedback with Todo for AI MCP](skills/retrieve-project-tasks-and-return-feedback-with-todo-for-ai-mcp/) | Connect an MCP agent to a Todo for AI project, retrieve pending work, inspect task details, and return... | 1.2k | Integrations & Connectors |
| [Turn UI bug recordings into timestamped agent evidence with Clipy](skills/turn-ui-bug-recordings-into-timestamped-agent-evidence-with-clipy/) | Capture a narrated UI reproduction locally, then give an agent the transcript, selected frames and timestamps needed to... | 2.1k | Media & Transcription |
| [Answer from pinned organizational knowledge with Knolo MCP](skills/answer-from-pinned-organizational-knowledge-with-knolo-mcp/) | Search approved local Knowledge Images through MCP, retrieve policy-allowed passages, and return answers with object citations and query... | 1.4k | Data Extraction & Transformation |
| [Add one evidence-backed test with the Supercov agent skill](skills/add-one-evidence-backed-test-with-supercov-agent-skill/) | Measure the repository's existing test suite, select one uncovered path, add a focused test, and rerun the same... | 187 | Code Quality & Review |
| [Diagnose a stalled ReevesAgents review flow over MCP](skills/diagnose-a-stalled-reevesagents-review-flow-over-mcp/) | Inspect one existing ReevesAgents flow, its commit-bound review state, pending dispatch and incident records, then hand off a... | 410 | Runbooks & Diagnostics |

---

## Categories

| | Category | Skills | What's inside |
|---|---|---:|---|
| 🛠️ | [**Developer Tools**](categories/developer-tools/) | 576 | CLI tools, scaffolders, dev environment setup |
| 📄 | [**Templates & Workflows**](categories/templates-workflows/) | 283 | Scaffolders, boilerplate generators, workflow templates |
| 🔒 | [**Security & Verification**](categories/security-verification/) | 276 | Vulnerability scanning, auth setup, compliance |
| 🔄 | [**Data Extraction & Transformation**](categories/data-extraction-transformation/) | 254 | ETL pipelines, parsing, format conversion |
| ✅ | [**Code Quality & Review**](categories/code-quality-review/) | 237 | Linting, code review, test generators, coverage |
| 🔗 | [**Integrations & Connectors**](categories/integrations-connectors/) | 213 | Third-party API bridges, webhooks, service connectors |
| 📋 | [**Runbooks & Diagnostics**](categories/runbooks-diagnostics/) | 206 | Incident response, troubleshooting, system diagnostics |
| 🔧 | [**CI/CD Integrations**](categories/ci-cd-integrations/) | 196 | Pipeline configs, deployment automation, build tooling |
| 📊 | [**Monitoring & Alerts**](categories/monitoring-alerts/) | 171 | Metrics, alerting rules, observability |
| 🔍 | [**Research & Scraping**](categories/research-scraping/) | 160 | Web research, content discovery, data collection |
| 🎨 | [**Image & Creative Automation**](categories/image-creative-automation/) | 143 | Image generation, asset processing, design automation |
| 📚 | [**Library & API Reference**](categories/library-api-reference/) | 140 | SDK docs, API parsers, symbol resolvers |
| 📅 | [**Calendar, Email & Productivity**](categories/calendar-email-productivity/) | 139 | Email automation, calendar management, task coordination |
| 🌐 | [**Browser Automation**](categories/browser-automation/) | 132 | Web scraping, UI testing, headless browser control |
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
| 📋 **Published** | 3,442 | In the catalog — every skill is backed by a real tool, repo, or package |
| 🛡️ **Security Reviewed** | 2,629 | Scanned for malicious patterns, prompt injection, and unsafe instructions |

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
