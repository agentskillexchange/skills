---
name: "Diagnose a blocked or failed Kelos Task"
slug: "diagnose-blocked-or-failed-kelos-task"
description: "Inspect a named Kelos Task, its references, dependencies and logs, then return a scoped diagnosis and proposed recovery without exposing credentials."
verification: "security_reviewed"
source: "https://github.com/kelos-dev/kelos/blob/e53c31a6534efdec051e54de31274dd19ca22293/skills/kelos/SKILL.md"
author: "kelos-dev"
publisher_type: "organization"
category: "Runbooks & Diagnostics"
framework: "Multi-Framework"
---

# Diagnose a blocked or failed Kelos Task

Inspect a named Kelos Task, its references, dependencies and logs, then return a scoped diagnosis and proposed recovery without exposing credentials.

## Prerequisites

Existing Kelos deployment; kelos CLI; kubectl; scoped Kubernetes read access

## Installation

Install or set up from the source-backed instructions:

For an existing Kelos cluster, install the upstream skill with npx skills add kelos-dev/kelos in a supported coding-agent runtime. Install the Kelos CLI using the documented Homebrew route (brew tap kelos-dev/tap, then brew install kelos) or another official method. Configure kubectl for the authorized context, then invoke /kelos with the namespace and Task name. New cluster deployment is a separate setup task; upstream default prerequisites include Kubernetes 1.28+ and cert-manager.

- Source: https://github.com/kelos-dev/kelos/blob/e53c31a6534efdec051e54de31274dd19ca22293/skills/kelos/SKILL.md

## Documentation

- https://github.com/kelos-dev/kelos/blob/main/skills/kelos/references/troubleshooting.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/diagnose-blocked-or-failed-kelos-task/)
