---
name: "Check Rook Ceph cluster health before an upgrade"
slug: "check-rook-ceph-cluster-health-before-an-upgrade"
description: "Collect Rook/Ceph health evidence through an existing toolbox, check daemon and placement-group readiness, and return a bounded pre-upgrade handoff."
verification: "listed"
source: "https://github.com/rook/rook/blob/bc13753df71b0667c2a2afa511e2d07c0ead3b69/Documentation/Upgrade/health-verification.md"
author: "Rook contributors"
publisher_type: "Open Source Project"
category: "Runbooks & Diagnostics"
framework: "Multi-Framework"
---

# Check Rook Ceph cluster health before an upgrade

Collect Rook/Ceph health evidence through an existing toolbox, check daemon and placement-group readiness, and return a bounded pre-upgrade handoff.

## Prerequisites

kubectl; authorized Kubernetes context; existing Rook/Ceph cluster; existing rook-ceph-tools deployment

## Installation

Install or set up from the source-backed instructions:

Configure kubectl for the approved Rook cluster and namespace. Set ROOK_CLUSTER_NAMESPACE to that namespace. Select an existing running toolbox pod using kubectl -n "$ROOK_CLUSTER_NAMESPACE" get pods -l app=rook-ceph-tools. Set TOOLS_POD to its name. With operator permission, run kubectl -n "$ROOK_CLUSTER_NAMESPACE" exec "$TOOLS_POD" -- ceph status. Check HEALTH_OK, monitor quorum, active manager, OSDs up and in, and placement groups active+clean. Stop on deviations; do not provision resources or perform an upgrade.

- Source: https://github.com/rook/rook/blob/bc13753df71b0667c2a2afa511e2d07c0ead3b69/Documentation/Upgrade/health-verification.md

## Documentation

- https://github.com/rook/rook/blob/bc13753df71b0667c2a2afa511e2d07c0ead3b69/Documentation/Upgrade/health-verification.md

## Source

- [Agent Skill Exchange](https://agentskillexchange.com/skills/check-rook-ceph-cluster-health-before-an-upgrade/)
