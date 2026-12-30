---
name: "Plex AI"
slug: "plex-ai"
description: "Guide project setup and a read-only delegation check for the Plex multi-agent harness in Codex using the portable release and PNet roles."
github_stars: 187
verification: "listed"
source: "https://github.com/pnetcloud/plex-ai"
author: "pNet Dev"
category: "Developer Tools"
framework: "Codex"
tool_ecosystem:
  github_repo: "pnetcloud/plex-ai"
  github_stars: 187
---

# Plex AI

Use this guide when a user wants to configure [Plex](https://github.com/pnetcloud/plex-ai) by [pNet](https://pnet.cloud/projects/plex-ai) for a trusted Codex project or verify an existing installation. This entry is a setup guide. The upstream portable skill supplies the coordinator, Python resolver and team definitions.

Confirm the project root, Python 3.11 or later and access to Codex with native subagent support. Check for an existing Plex plugin, a local Plex skill and a project preset. If Plex is already present, preserve the current installation method and skip extraction. For inspection requests, report what is installed without writing files.

## Installation

### Codex

Download the portable ZIP and SHA256SUMS from the [same release](https://github.com/pnetcloud/plex-ai/releases/tag/v0.26.0). Compare the digest before extraction. Stop on mismatch. In the approved project, with the verified archive in the current directory and no existing Plex installation, run the extraction command.

```bash
sha256sum --check --ignore-missing SHA256SUMS && test ! -e .agents/skills/plex && unzip -n plex-skill-v0.26.0.zip -d .agents/skills/
```

Reopen Codex and ask Plex to preview project setup with the PNet team. Review the proposed role files and managed instructions. Apply only with permission. Use BMad only when its required skills and runtime are available.

## Verify delegation

In a fresh chat, try this read-only request.

```text
$plex pro x2 auto Map the application entry points and test commands. Cite file paths. Do not edit files.
```

Check the cited paths against the project. Report which specialists actually ran, which checks passed and any missing capabilities. A configured role alone does not demonstrate a successful assignment.
