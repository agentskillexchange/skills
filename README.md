<div align="center">

# Agent Skill Exchange

### Curated and trusted AI agent skills

[![Published](https://img.shields.io/badge/published-3%2C347-6366f1?style=for-the-badge)](CATALOG.md)
[![Industry%20Collections](https://img.shields.io/badge/industry--collections-15-14b8a6?style=for-the-badge)](industries/README.md)
[![Categories](https://img.shields.io/badge/categories-18-0ea5e9?style=for-the-badge)](categories/README.md)
[![Security%20Reviewed](https://img.shields.io/badge/security--reviewed-2%2C669-10b981?style=for-the-badge)](verification/)
[![License](https://img.shields.io/badge/license-MIT-f59e0b?style=for-the-badge)](LICENSE)

**[Catalog](CATALOG.md) · [Live Browse](https://agentskillexchange.com/browse-skills/) · [Categories](categories/README.md) · [Industry Collections](industries/README.md) · [Top Starred](TOP-STARS.md) · [Top Downloaded](TOP-DOWNLOADS.md) · [Submit a Skill](#submit-a-skill)**

*3,347 published skills · 15 Industry Collections · 18 categories · Real ecosystem signals · Updated daily*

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

The `skills` npm package is maintained by Vercel Labs / third parties, not AgentSkillExchange. If you choose to use it, pin the package version:

```bash
npm exec --package=skills@1.5.7 -- skills add agentskillexchange/skills --skill <slug>
```

---

## Skill of the Day

**[Tiptap Headless Rich Text Editor Framework for Web Applications](skills/tiptap-headless-rich-text-editor-framework/)** — Tiptap is a headless, framework-agnostic rich text editor built on ProseMirror. It provides a fully customizable editing experience through 100+ extensions, supporting React, Vue, and plain JavaScript with…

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
| [Audit multilingual SEO and AI-search readiness by market with EveryInfra SEO Suite](skills/audit-multilingual-seo-and-ai-search-readiness-by-market-with-everyinfra-seo-suite/) | Route a multilingual site audit by target market, gather technical evidence, and produce separate locale findings and a... | 1.2k | Content Writing & SEO |
| [Turn UI bug recordings into timestamped agent evidence with Clipy](skills/turn-ui-bug-recordings-into-timestamped-agent-evidence-with-clipy/) | Capture a narrated UI reproduction locally, then give an agent the transcript, selected frames and timestamps needed to... | 2.1k | Media & Transcription |
| [SightRadar Face Search](skills/sightradar-face-search/) | Find every photo a person appears in from one selfie with the SightRadar face recognition REST API. Use... | - | Integrations & Connectors |
| [MCP Config Guard](skills/mcp-config-guard/) | Audit MCP configuration files (.mcp.json, .cursor/mcp.json, .vscode/mcp.json, claude_desktop_config.json, mcp.yaml) and AI agent rules (AGENTS.md, .cursorrules) for hardcoded secrets... | - | Security & Compliance |
| [Inspect Kunavo Models and API Key Usage](skills/inspect-kunavo-models-and-key-usage/) | Use the Kunavo MCP tools to inspect available models, listed prices, spendable balance, and usage for the configured... | - | Monitoring & Alerts |
| [Find Rust test coverage gaps with cargo-llvm-cov](skills/find-rust-test-coverage-gaps-with-cargo-llvm-cov/) | Measure a selected Rust crate or workspace, inspect uncovered source paths, and return targeted test scenarios with reproducible... | 1.5k | Code Quality & Review |
| [CraftCamp Web Intelligence MCP](skills/craftcamp-web-intel/) | Connect Claude Code, Cursor, Codex, and MCP clients to 10 hosted Streamable HTTP web-intelligence MCP servers on Apify... | - | Integrations & Connectors |
| [Supervise Claude Code-led native-agent delegation with Coffee CLI](skills/supervise-claude-code-led-native-agent-delegation-with-coffee-cli/) | Delegate one repository task from a Claude Code lead to visible native coding-agent sessions, supervise permissions and return... | 229 | Developer Tools |
| [Buyer Gate Agent Handoff](skills/buyer-gate-agent-handoff/) | Check an authorized AI coding-agent handoff offline with Python 3 and a buyer-pinned SHA-256 policy. Use the bundled... | 1 | Code Quality & Review |
| [Model and verify approval-gated agent workflows with XState](skills/model-verify-approval-gated-agent-workflows-with-xstate/) | Turn one agent-task transition contract into an XState machine with explicit approval events, failure paths, fixture checks and... | 30.6k | Templates & Workflows |

---

## Recent Community Contributions

| Contributor | Skill | What it helps with | Category |
|---|---|---|---|
| [EveryInfra](https://github.com/EveryInfra) | [Audit multilingual SEO and AI-search readiness by market with EveryInfra SEO Suite](skills/audit-multilingual-seo-and-ai-search-readiness-by-market-with-everyinfra-seo-suite/) | Route a multilingual site audit by target market, gather technical evidence, and produce separate locale findings and a... | Content Writing & SEO |
| [Clipy](https://github.com/Clipy) | [Turn UI bug recordings into timestamped agent evidence with Clipy](skills/turn-ui-bug-recordings-into-timestamped-agent-evidence-with-clipy/) | Capture a narrated UI reproduction locally, then give an agent the transcript, selected frames and timestamps needed to... | Media & Transcription |
| [taiki-e](https://github.com/taiki-e) | [Find Rust test coverage gaps with cargo-llvm-cov](skills/find-rust-test-coverage-gaps-with-cargo-llvm-cov/) | Measure a selected Rust crate or workspace, inspect uncovered source paths, and return targeted test scenarios with reproducible... | Code Quality & Review |
| edison7009 / Coffee CLI contributors | [Supervise Claude Code-led native-agent delegation with Coffee CLI](skills/supervise-claude-code-led-native-agent-delegation-with-coffee-cli/) | Delegate one repository task from a Claude Code lead to visible native coding-agent sessions, supervise permissions and return... | Developer Tools |
| [aymanaseriai-cell](https://github.com/aymanaseriai-cell) | [Buyer Gate Agent Handoff](skills/buyer-gate-agent-handoff/) | Check an authorized AI coding-agent handoff offline with Python 3 and a buyer-pinned SHA-256 policy. Use the bundled... | Code Quality & Review |
| Stately / statelyai | [Model and verify approval-gated agent workflows with XState](skills/model-verify-approval-gated-agent-workflows-with-xstate/) | Turn one agent-task transition contract into an XState machine with explicit approval events, failure paths, fixture checks and... | Templates & Workflows |
| SnapSnap LLC | [Launchry Product Demo Film](skills/launchry-cold-start/) | Turn one product feature into an editable OpenFilm demo with a visible starting state, user action, and result | Image & Creative Automation |
| sergebulaev / Creative Content Crafts | [Script spoken, text and visual TikTok hooks with TikTok Skills](skills/script-spoken-text-and-visual-tiktok-hooks-with-tiktok-skills/) | Turn one supplied video idea into a ready-to-film opening with distinct spoken and on-screen lines, a first-frame visual... | Content Writing & SEO |
| [wuxiran](https://github.com/wuxiran) | [Run persistent coding-agent stages with CC-Panes MCP](skills/run-persistent-coding-agent-stages-with-cc-panes-mcp/) | Coordinate a bounded coding task through persistent MCP stages, parallel workers, operator approval checkpoints and schema-checked result handoffs | Developer Tools |
| [gptenv](https://github.com/gptenv) | [gptenv x402 Checks](skills/gptenv-x402-checks/) | Find and preview gptenv x402 checks for structured data, invoice reconciliation, CI timing, and publishing QA. Use when... | Data Extraction & Transformation |

---

## Featured Skills

Mirrors the live ASE homepage featured shelf: recent-popular, diversified across tools and categories, rather than a frozen all-time-stars list. See [TOP-STARS.md](TOP-STARS.md) and [TOP-DOWNLOADS.md](TOP-DOWNLOADS.md) for raw rankings.

| Skill | What it helps with | Stars | Category |
|---|---|---:|---|
| [Model and verify approval-gated agent workflows with XState](skills/model-verify-approval-gated-agent-workflows-with-xstate/) | Turn one agent-task transition contract into an XState machine with explicit approval events, failure paths, fixture checks and... | 30.6k | Templates & Workflows |
| [Inspect a scoped workspace hierarchy through PipesHub MCP](skills/inventory-a-scoped-workspace-hierarchy-through-pipeshub-mcp/) | Paginate a named folder, space, or epic into a source-linked record inventory, preserving scope and reporting indexing, access... | 4.1k | Integrations & Connectors |
| [Revise and verify multipage Draw.io diagrams through MCP](skills/revise-verify-multipage-drawio-diagrams-through-mcp/) | Inspect and revise a selected Draw.io document and page through MCP, verify its cells and connections, then save... | 1.5k | Image & Creative Automation |
| [Coordinate a scoped code change through Oh My Claudecode team stages](skills/coordinate-a-scoped-code-change-through-oh-my-claudecode-team-stages/) | Run a bounded Claude Code team task through planning, delegated implementation, verification and repair, then return the change... | 40.9k | Templates & Workflows |
| [Turn UI bug recordings into timestamped agent evidence with Clipy](skills/turn-ui-bug-recordings-into-timestamped-agent-evidence-with-clipy/) | Capture a narrated UI reproduction locally, then give an agent the transcript, selected frames and timestamps needed to... | 2.1k | Media & Transcription |
| [Audit local agent runs and select hook policies with Failproof AI](skills/audit-local-agent-runs-and-select-hook-policies-with-failproof-ai/) | Review local harness history, identify risky tool patterns, and prepare a source-backed policy-pack rollout across supported agent runtimes | 8.9k | Security & Verification |
| [Review Master CSS output regressions through MCP snapshots](skills/review-master-css-output-regressions-through-mcp-snapshots/) | Capture project CSS snapshots, trace missing classes, compare generated output, and propose scoped fixes with evidence from the... | 2.0k | Code Quality & Review |
| [Record an agent-completed browser task as a parameterized Oya playbook](skills/record-agent-browser-task-as-parameterized-oya-playbook/) | Complete a test browser task once, save its learned steps as an Oya playbook, and verify a replay... | 349 | Browser Automation |
| [Save agent-driven mobile flows as replayable tests with PhoneDriver](skills/save-agent-mobile-flows-as-replayable-tests-phonedriver/) | Drive one mobile app flow through MCP, save its successful steps, then replay without a model and inspect... | 455 | Code Quality & Review |
| [Audit Mu judge decisions in shadow mode for a bounded coding task](skills/audit-mu-judge-decisions-shadow-mode/) | Run a scoped Mu task with shadow judge decisions and Ask first permissions, then inspect the ledger before... | 626 | Runbooks & Diagnostics |

---

## Categories

| | Category | Skills | What's inside |
|---|---|---:|---|
| 🛠️ | [**Developer Tools**](categories/developer-tools/) | 556 | CLI tools, scaffolders, dev environment setup |
| 📄 | [**Templates & Workflows**](categories/templates-workflows/) | 277 | Scaffolders, boilerplate generators, workflow templates |
| 🔒 | [**Security & Verification**](categories/security-verification/) | 270 | Vulnerability scanning, auth setup, compliance |
| 🔄 | [**Data Extraction & Transformation**](categories/data-extraction-transformation/) | 251 | ETL pipelines, parsing, format conversion |
| ✅ | [**Code Quality & Review**](categories/code-quality-review/) | 227 | Linting, code review, test generators, coverage |
| 🔗 | [**Integrations & Connectors**](categories/integrations-connectors/) | 204 | Third-party API bridges, webhooks, service connectors |
| 📋 | [**Runbooks & Diagnostics**](categories/runbooks-diagnostics/) | 198 | Incident response, troubleshooting, system diagnostics |
| 🔧 | [**CI/CD Integrations**](categories/ci-cd-integrations/) | 195 | Pipeline configs, deployment automation, build tooling |
| 📊 | [**Monitoring & Alerts**](categories/monitoring-alerts/) | 168 | Metrics, alerting rules, observability |
| 🔍 | [**Research & Scraping**](categories/research-scraping/) | 151 | Web research, content discovery, data collection |
| 📚 | [**Library & API Reference**](categories/library-api-reference/) | 139 | SDK docs, API parsers, symbol resolvers |
| 🎨 | [**Image & Creative Automation**](categories/image-creative-automation/) | 137 | Image generation, asset processing, design automation |
| 📅 | [**Calendar, Email & Productivity**](categories/calendar-email-productivity/) | 133 | Email automation, calendar management, task coordination |
| 🌐 | [**Browser Automation**](categories/browser-automation/) | 130 | Web scraping, UI testing, headless browser control |
| 🎙️ | [**Media & Transcription**](categories/media-transcription/) | 115 | Audio/video processing, speech-to-text |
| ✍️ | [**Content Writing & SEO**](categories/content-writing-seo/) | 100 | SEO content, blog automation, editorial workflows |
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

The `skills` npm package is maintained by Vercel Labs / third parties, not AgentSkillExchange. If you choose to use it, pin the package version:

```bash
# List all skills
npm exec --package=skills@1.5.7 -- skills add agentskillexchange/skills --list

# Search
npm exec --package=skills@1.5.7 -- skills add agentskillexchange/skills --search kubernetes

# Install
npm exec --package=skills@1.5.7 -- skills add agentskillexchange/skills --skill <slug> -a <agent>
```

---

## Trust & Safety

Every skill is backed by a real tool, repo, or package. New skills require real provenance before publishing.

| Tier | Count | Meaning |
|------|------:|---|
| 📋 **Published** | 3,347 | In the catalog — every skill is backed by a real tool, repo, or package |
| 🛡️ **Security Reviewed** | 2,669 | Scanned for malicious patterns, prompt injection, and unsafe instructions |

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
