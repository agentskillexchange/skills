---
name: "Stalwart All-in-One Mail and Collaboration Server"
slug: "stalwart-mail-collaboration-server"
description: "Stalwart is an open-source mail and collaboration server written in Rust that provides JMAP, IMAP4, POP3, SMTP, CalDAV, CardDAV, and WebDAV support. It enables agents to deploy and manage self-hosted email infrastructure with built-in spam filtering, DKIM/DMARC/SPF authentication, and full calendar and contact synchronization."
github_stars: 12164
verification: "security_reviewed"
source: "https://github.com/stalwartlabs/stalwart"
author: "Stalwart Labs"
category: "Calendar, Email & Productivity"
framework: "Multi-Framework"
tool_ecosystem:
  github_repo: "stalwartlabs/stalwart"
  github_stars: 12164
---

# Stalwart All-in-One Mail and Collaboration Server

Stalwart is an open-source mail and collaboration server written in Rust that provides JMAP, IMAP4, POP3, SMTP, CalDAV, CardDAV, and WebDAV support. It enables agents to deploy and manage self-hosted email infrastructure with built-in spam filtering, DKIM/DMARC/SPF authentication, and full calendar and contact synchronization.

## Installation

Prerequisites: Docker, an operator-approved test host, and persistent storage. Do not replace an existing mail service or change DNS without approval.

Pull the official image for a local-only bootstrap evaluation:

```bash
docker pull stalwartlabs/stalwart:v1
```

Create a container named `ase-stalwart-eval` from that image using your Docker management interface. Enable the init process, map host `127.0.0.1:8080` to container port `8080`, and mount named volumes `ase-stalwart-etc` at `/etc/stalwart` and `ase-stalwart-data` at `/var/lib/stalwart`. Start the container and verify that its state is running.

Open `http://127.0.0.1:8080/admin` on that host. An operator can inspect the container logs privately for the temporary bootstrap credentials; never paste those credentials into agent output.

Use the setup wizard to configure the approved hostname, domain, storage, and accounts. Keep the configuration and data volumes. A reachable wizard proves bootstrap readiness only, not working mail delivery.

Before production, follow the [official Docker installation guide](https://stalw.art/docs/install/platform/docker/) for DNS, TLS, approved service ports, restart, and HTTPS sign-in checks. This evaluation exposes no mail ports and is not a production deployment. Require human approval before enabling mail delivery or changing live infrastructure.

For cleanup, stop and remove only `ase-stalwart-eval`; retain its volumes unless their deletion is separately approved.

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/stalwart-mail-collaboration-server/)
