---
name: "linkding Self-Hosted Bookmark Manager with REST API"
slug: "linkding-self-hosted-bookmark-manager-rest-api"
description: "linkding is a minimal, fast, self-hosted bookmark manager with a full REST API, tag-based organization, automatic metadata extraction, web archiving, browser extensions, and SSO support. It runs in Docker and is built with Django and Python."
github_stars: 10379
verification: "security_reviewed"
source: "https://github.com/sissbruecker/linkding"
author: "Sascha Ißbrücker"
category: "Research & Scraping"
framework: "Custom Agents"
tool_ecosystem:
  github_repo: "sissbruecker/linkding"
  github_stars: 10379
---

# linkding Self-Hosted Bookmark Manager with REST API

linkding is a minimal, fast, self-hosted bookmark manager with a full REST API, tag-based organization, automatic metadata extraction, web archiving, browser extensions, and SSO support. It runs in Docker and is built with Django and Python.

## Installation

Prerequisites: Docker with Compose, an unused local port 9090, and a private persistent data directory. Use an isolated evaluation host, not an existing bookmark database.

1. Download `docker-compose.yml` and `.env.sample` from the links in the [official installation guide](https://linkding.link/installation/). Keep both files from the same reviewed upstream revision; rename `.env.sample` to `.env`.
2. Configure the data mount and image tag in those files. Bind the published port to `127.0.0.1:9090:9090`; do not expose an unauthenticated setup publicly. Review the configuration locally without sharing resolved secrets.
3. Start the configured stack:

```bash
docker compose up -d
```

4. In the running linkding container, create the initial administrator interactively with `python manage.py createsuperuser --username=admin`. Store its password privately.
5. Verify sign-in at `http://localhost:9090`, save one synthetic bookmark, and confirm it remains after a container restart. Create an API token only for an approved integration; do not put it in shared logs.

Stop only this evaluation stack after testing. Preserve its data volume unless deletion is explicitly approved. Public deployment requires TLS and an access review.

- Source: https://github.com/sissbruecker/linkding

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/linkding-self-hosted-bookmark-manager-rest-api/)
