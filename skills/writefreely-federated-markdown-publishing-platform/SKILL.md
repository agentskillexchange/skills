---
name: "WriteFreely Federated Markdown Publishing Platform with ActivityPub"
slug: "writefreely-federated-markdown-publishing-platform"
description: "WriteFreely is a clean, minimalist self-hosted publishing platform built in Go for writers. It features a distraction-free Markdown editor, ActivityPub federation for cross-platform community building, multi-blog support from a single account, and OAuth 2.0 integration for onboarding users from existing platforms."
github_stars: 5117
verification: "security_reviewed"
source: "https://github.com/writefreely/writefreely"
author: "WriteFreely"
category: "Content Writing & SEO"
framework: "Custom Agents"
tool_ecosystem:
  github_repo: "writefreely/writefreely"
  github_stars: 5117
---

# WriteFreely Federated Markdown Publishing Platform with ActivityPub

WriteFreely is a clean, minimalist self-hosted publishing platform built in Go for writers. It features a distraction-free Markdown editor, ActivityPub federation for cross-platform community building, multi-blog support from a single account, and OAuth 2.0 integration for onboarding users from existing platforms.

## Installation

Download the matching official release linked in the [setup guide](https://writefreely.org/start), review its provenance, and extract the complete archive into a new evaluation directory. Use an unprivileged account on a private test host, not an existing blog or database.

Configure the instance from that directory:

```bash
./writefreely config start
./writefreely keys generate
./writefreely
```

In the configuration wizard, select a local development setup with a separate SQLite database and create private administrator credentials. Before starting the server, review `config.ini` and bind it to loopback on an unused port. Keep configuration, encryption keys and database files out of shared artifacts.

Verify administrator login at the configured local URL, save a fictional draft, and confirm it persists after a restart. This is not approval to publish or federate real content. Stop the test process after verification and retain its data unless deletion is authorized.

Public hosting requires a separate TLS, registration, federation and backup review. Record the release used and protect the generated keys before any production rollout.

- Source: https://github.com/writefreely/writefreely

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/writefreely-federated-markdown-publishing-platform/)
