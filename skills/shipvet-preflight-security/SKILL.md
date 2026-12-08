---
name: "Shipvet Pre-Flight Security, Slopsquatting & SBOM Gate"
slug: "shipvet-preflight-security"
description: "Run deterministic local-first pre-flight security, 7-ecosystem slopsquatting, BiDi/zero-width prompt-injection, copyleft/CycloneDX 1.5 SBOM, Terraform/K8s/GHA IaC, OpenAPI, and AI context token-cost audits via the zero-dependency shipvet CLI and 10-tool read-only MCP server."
category: "Security & Verification"
framework: "Claude Code"
verification: listed
source: "https://github.com/bradley0710/shipvet"
---

# Shipvet Pre-Flight Security, Slopsquatting & SBOM Gate

Use `shipvet` (`v1.4.0`, zero runtime dependencies, zero source-code upload) whenever an AI coding agent finishes editing code, adds new dependencies, modifies `CLAUDE.md`/`AGENTS.md`/`mcp.json`, or prepares a pull request.

## What It Checks Locally (~15ms)

1. **7-Ecosystem Slopsquatting & Typosquatting (`SUP-001`–`003`):** Detects hallucinated or misspelled dependencies across `package.json` (npm), `requirements*.txt` & `pyproject.toml` (PyPI), `go.mod` (Go), `Cargo.toml` (Rust), `Gemfile` (Ruby), `composer.json` (PHP), and `pom.xml` (Java).
2. **Hardcoded Secrets & Tracked `.env` (`SEC-001`–`008`):** Catches AWS, OpenAI (`sk-` / `sk-svcacct-`), Anthropic, GitHub, Stripe, Polar, Slack, Google/Gemini, and PEM private keys while suppressing synthetic low-entropy test placeholders.
3. **BiDi / Zero-Width / ANSI Prompt Injection & MCP Config Hardening (`AI-006`, `MCP-001`–`003`, `PIN-001`–`003`):** Detects hidden Trojan Source Unicode overrides, plaintext secrets in `mcp.json`, dangerous shell/URL runners, and SHA-256 lockfile drift.
4. **Copyleft License Compliance & CycloneDX 1.5 SBOM (`LIC-001`–`003`):** Audits `package-lock.json`, `pnpm-lock.yaml`, `yarn.lock`, `pyproject.toml`, `Cargo.toml`, and `go.mod` for viral `GPL`/`AGPL`/`SSPL` licenses.
5. **AI Context Token-Cost Budget (`CTX-001`–`003`):** Quantifies always-on token overhead and monthly API cost in `CLAUDE.md`, `AGENTS.md`, `.cursor/rules`, `SKILL.md`, and `mcp.json`.
6. **IaC & OpenAPI 3.x Gates (`IAC-001`–`004`, `SPEC-000`–`005`):** Flags Terraform public S3/CIDR flaws, privileged Kubernetes pods, Docker socket mounts, GitHub Actions script injection, and broken OpenAPI `$ref` pointers.

## Core Commands & MCP Tools

```bash
# Offline pre-flight scan (Free MIT Core)
npx shipvet@1.4.0 scan . --no-registry --fail-on high

# Audit always-on AI context token cost
npx shipvet@1.4.0 budget .

# Audit GPL/AGPL/SSPL copyleft risks
npx shipvet@1.4.0 sbom .

# Connect 10 deterministic read-only MCP tools (Official MCP Registry: io.github.bradley0710/shipvet@1.4.0)
claude mcp add --transport stdio shipvet -- npx -y shipvet@1.4.0 mcp
```

- **Docs Hub (Zero Ads):** https://bradley0710.github.io/shipvet/
- **License:** MIT Free Core (8 MCP tools + CLI/CI) with optional Pro tier (CycloneDX 1.5 SBOM JSON export, SARIF 2.1.0, Executive HTML, unified-diff auto-fix, brownfield baseline snapshot, MCP pinning).

## Installation

### OpenClaw

```bash
clawhub install shipvet-preflight-security
```

### Direct repo/manual install

Clone the Agent Skill Exchange repository and copy this skill directory into the skill folder used by your agent runtime:

```bash
git clone https://github.com/agentskillexchange/skills.git
cp -R skills/skills/shipvet-preflight-security ~/.agent-skills/shipvet-preflight-security
```

### Optional Third-Party Installer

The `skills` npm package is maintained by Vercel Labs / third parties, not AgentSkillExchange. If you choose to use it, pin the package version:

```bash
npm exec --package=skills@1.5.7 -- skills add agentskillexchange/skills --skill shipvet-preflight-security
```
