---
name: "Review repository security with budgeted, resumable 0Security scans"
slug: "review-repository-security-budgeted-resumable-0security-scans"
description: "Run a budget-limited repository security scan, resume unfinished review batches, and return findings with explicit coverage gaps for operator review."
github_stars: 1788
verification: "security_reviewed"
source: "https://github.com/0sec-labs/0security"
author: "0sec-labs"
publisher_type: "Open Source Project"
category: "Security & Verification"
framework: "Multi-Framework"
tool_ecosystem:
  github_repo: "0sec-labs/0security"
  github_stars: 1788
---

# Review repository security with budgeted, resumable 0Security scans

Run a budget-limited repository security scan, resume unfinished review batches, and return findings with explicit coverage gaps for operator review.

## Prerequisites

0Security CLI, Git checkout of an authorized repository, supported tool-calling model and provider credentials; FoxGuard for the default scanner pre-pass

## Installation

Install or set up from the source-backed instructions:

Follow the upstream README installer for your supported operating system. Download https://raw.githubusercontent.com/0sec-labs/0security/c7305c87d48718cc5f2f0bc69aee5b138e856e28/install.sh, inspect it, then run it with bash. Follow the printed PATH instructions and configure a supported model provider through environment credentials. The default installer also installs FoxGuard. Confirm 0security --version and 0security scan --help before using the scan workflow. Linux requires glibc 2.34 or newer on x86_64 or arm64; use the upstream documented alternative for other systems.

- Source: https://github.com/0sec-labs/0security

## Documentation

- https://github.com/0sec-labs/0security/blob/c7305c87d48718cc5f2f0bc69aee5b138e856e28/docs/src/content/docs/commands.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/review-repository-security-budgeted-resumable-0security-scans/)
