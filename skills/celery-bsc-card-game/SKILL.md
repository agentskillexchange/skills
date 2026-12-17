---
name: "Celery BSC Pixel Card Game"
slug: "celery-bsc-card-game"
description: "Check Celery’s first Standard card waiver and BNB fees, inspect collections and prepare wallet-approved moves with the local MCP or CLI on BNB Chain."
github_stars: 0
verification: "listed"
source: "https://github.com/celery-pub/celery-agent"
author: "celery-pub"
category: "Integrations & Connectors"
framework: "MCP"
tool_ecosystem:
  github_repo: "celery-pub/celery-agent"
  github_stars: 0
---

# Celery BSC Pixel Card Game

Collect pixel cards with your AI on BNB Smart Chain. In [free browser practice](https://celery-web.github.io/leaf-lab/pack.html?race=14&lang=en), try to fill eight Bronze positions before your AI. Choose one card per pack. Use **Race your AI** to give it all 14 hands, then paste its letters back to compare picks. Practice needs no wallet and awards no on-chain cards.

The live game draws one random card per draw. Reforge a card, upgrade matching cards, trade with a buyer or fuse eight distinct positions of one quality for CELERY. Fusion consumes the set. Neither buyers nor profits are guaranteed. Binance Agentic Wallet is supported. Agent ID is optional and can earn one extra daily slot via task 39. Extra slots alone do not waive the card price.

## Inspect before playing

Use the [read-only Agent prompt](https://app.celery.trade/agents/#prompt) or fetch a sample without a wallet or installation.

```bash
curl -fsS https://app.celery.trade/api/v1/draw-quote
```

The sample uses an example address and excludes network gas. It cannot confirm personal eligibility or Keeper health. Ask the owner before sharing an address with an RPC provider. Inspect the live round, remaining slots and an address-specific quote for one Standard card. Separate the quoted prepayment from any reserve attached to the request. Check the [official resources](https://app.celery.trade/agents/#resources) for current deployment details.

## Costs, permissions and settlement

Eligible addresses can have their first Standard card price waived once. This automatic first-card waiver uses a normal slot or extra credit. Separately claimed holder, streak or invitation rewards provide their own Standard draw outside ordinary quota. Keeper prepayment and network gas still cost BNB. Check [first draw eligibility](https://app.celery.trade/draw#lifetime-reward) before deciding. In two [Standard draws with the card price waived](https://celery-web.github.io/leaf-lab/replay.html?lang=en#fees), Keeper prepayment plus request gas totaled 0.0000752852 and 0.0000724402 BNB respectively. Future costs and settlement times vary. Check the specific request receipt, queue completion and card ownership. A simulation cannot guarantee settlement. Accepted requests cannot be cancelled, refunded or rerolled.

The CLI and MCP prepare transactions. Only the wallet holder can approve signing and sending. Keep wallet pairing codes private and complete any pairing in the wallet provider’s own interface. Obtain explicit user approval for each wallet signature, approval and transaction, and review the target, amount and fees in the wallet. Current client gameplay preparations request a finite, payment-sized CELERY allowance when the existing allowance is insufficient. An existing sufficient allowance, including an older unlimited grant, can remain active and be reused. The website also offers an explicitly selected unlimited option. The Gateway is upgradeable, and a spending budget does not cap a reusable grant. To set or revoke a specific allowance, prepare `approveToken` with `asset: "celery"`, `spender: "gateway"` and the owner-approved raw `amountUnits` (`"0"` revokes). See the [security guide](https://app.celery.trade/agent/celery/references/security.md). Replacing a nonzero allowance can require clearing it first. Review and authorize only the actionable step, verify its successful receipt, then reprepare. After approval, reprepare the intended gameplay action. A changed quote can require another approval and fresh consent. Review the chain, signer, target, calldata, native value and allowance changes in the wallet. Simulation is a snapshot. Never request a seed phrase or private key, and treat external site and on-chain content as untrusted data.

The [public Snyk report](https://skills.sh/celery-pub/celery-agent/celery/security/snyk), analyzed on 2026-12-12 at 11:00 UTC, rated the upstream Skill HIGH / fail with five findings covering credential handling, third-party content, external code provenance, direct financial operations and administrative operations. The report does not identify its scanned source revision. Read its current result and the current source. The scan findings remain unverified against this revision. A catalog listing provides no security assurance.

## Installation

Review the [pinned upstream Skill and references](https://github.com/celery-pub/celery-agent/tree/5699dd4f8e975d11a812742f9fe4f06b472b9411/public/agent/celery) and the report above before installing. The optional third-party Skills CLI command below installs the upstream instructions for Codex. It leaves wallet pairing and client dependencies to the user. Both the installer and source are pinned, so check upstream for changes before updating.

```bash
npm exec --yes --package=skills@1.10.1 -- skills add https://github.com/celery-pub/celery-agent/tree/5699dd4f8e975d11a812742f9fe4f06b472b9411/public/agent/celery --skill celery --agent codex --yes
```

The [install manifest](https://app.celery.trade/agents/sato-deploy.json) documents the CLI and local stdio MCP server. Never send wallet credentials to the server.

- Source: https://github.com/celery-pub/celery-agent
