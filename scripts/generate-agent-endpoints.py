#!/usr/bin/env python3
"""Generate public agent-readable endpoint files from canonical skills.json."""

from __future__ import annotations

import datetime as dt
import json
import os
import sys
from pathlib import Path
from typing import Any

REPO_DIR = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
SITE_BASE = os.environ.get("ASE_SITE_BASE", os.environ.get("ASE_API_BASE", "https://agentskillexchange.com")).rstrip("/")
REPO_URL = os.environ.get("ASE_REPO_URL", "https://github.com/agentskillexchange/skills")
SCHEMA_VERSION = os.environ.get("ASE_SCHEMA_VERSION", "2.0")
GENERATOR_VERSION = "2026-05-17.name-slug-frontmatter-v1"
CLONE = "git clone https://github.com/agentskillexchange/skills.git"
MANUAL_STEPS = Path(__file__).with_name("manual-install.txt").read_text(encoding="utf-8").splitlines()
THIRD_PARTY_INSTALL = "npm exec --package=skills@1.5.7 -- skills add agentskillexchange/skills --skill '<name>'"
THIRD_PARTY_NOTICE = (
    "The skills npm package is maintained by Vercel Labs / third parties, not AgentSkillExchange. "
    "Pass the exact name from SKILL.md as one shell-quoted argument. "
    "If the name is ambiguous, use the manual install with the catalog slug."
)


def now_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


skills_index = load_json(REPO_DIR / "skills.json")
skills = skills_index.get("skills", [])
for item in skills:
    display = str(item.get("name") or item.get("title") or "").strip()
    item["name"] = display
    # Transition alias for consumers still reading title. Remove after one cycle.
    item["title"] = display
generated_at = now_iso()
security_reviewed = sum(1 for item in skills if item.get("verification") == "security_reviewed")
categories = sorted({cat for item in skills for cat in item.get("category", [])})

common_endpoints = {
    "skills_json": f"{SITE_BASE}/skills.json",
    "openclaw_manifest": f"{SITE_BASE}/openclaw.json",
    "codex_manifest": f"{SITE_BASE}/codex.json",
    "llms_txt": f"{SITE_BASE}/llms.txt",
    "browse_api": f"{SITE_BASE}/wp-json/ase-marketplace/v1/browse",
    "homepage_picks": f"{SITE_BASE}/wp-json/ase-marketplace/v1/homepage-picks",
}

openclaw = {
    "name": "Agent Skill Exchange",
    "description": "Canonical public catalog of reusable AI agent skills backed by real tools, repos, packages, or documented APIs.",
    "schema_version": SCHEMA_VERSION,
    "generated_at": generated_at,
    "generator_version": GENERATOR_VERSION,
    "site": SITE_BASE,
    "repository": REPO_URL,
    "catalog": {
        "total": len(skills),
        "security_reviewed": security_reviewed,
        "categories": len(categories),
        "skills_url": common_endpoints["skills_json"],
    },
    "trust_tiers": {
        "listed": "Published",
        "security_reviewed": "Security Reviewed",
    },
    "install": {
        "openclaw": "clawhub install <slug>",
        "manual": CLONE + " && " + " ".join(MANUAL_STEPS),
        "optional_third_party_installer": THIRD_PARTY_INSTALL,
        "installer_notice": THIRD_PARTY_NOTICE,
    },
    "endpoints": common_endpoints,
}

codex = {
    "name": "Agent Skill Exchange Codex Manifest",
    "description": "Machine-readable index for coding agents that need reusable skill instructions from agentskillexchange/skills.",
    "schema_version": SCHEMA_VERSION,
    "generated_at": generated_at,
    "generator_version": GENERATOR_VERSION,
    "repository": REPO_URL,
    "skill_directory": "skills/<slug>/SKILL.md",
    "canonical_frontmatter": {
        "required": ["name", "slug", "description", "category", "framework", "verification"],
        "verification_values": ["listed", "security_reviewed"],
        "optional": ["source", "tool_ecosystem"],
        "deprecated_aliases": {"title": "name"},
    },
    "catalog": {
        "total": len(skills),
        "security_reviewed": security_reviewed,
        "categories": categories,
        "skills_url": common_endpoints["skills_json"],
    },
    "usage": {
        "search": "Read skills.json, choose a slug, then inspect skills/<slug>/SKILL.md in the GitHub repo.",
        "install": "Clone https://github.com/agentskillexchange/skills and copy skills/<slug>/ into your configured Codex skills directory.",
        "optional_third_party_installer": f"{THIRD_PARTY_INSTALL} -a codex",
        "installer_notice": THIRD_PARTY_NOTICE,
    },
    "endpoints": common_endpoints,
}

llms_lines = [
    "# Agent Skill Exchange",
    "",
    "Agent Skill Exchange is a public catalog of reusable AI agent skills. Each skill wraps a real upstream tool, repository, package, API, or workflow into instructions agents can install and use.",
    "",
    "## Canonical machine-readable files",
    "",
    f"- Full catalog JSON: {SITE_BASE}/skills.json",
    f"- OpenClaw manifest: {SITE_BASE}/openclaw.json",
    f"- Codex manifest: {SITE_BASE}/codex.json",
    f"- GitHub repository: {REPO_URL}",
    f"- Live browse API: {SITE_BASE}/wp-json/ase-marketplace/v1/browse",
    "",
    "## Catalog summary",
    "",
    f"- Published skills: {len(skills):,}",
    f"- Security Reviewed skills: {security_reviewed:,}",
    f"- Categories: {len(categories):,}",
    "- Public trust tiers: Published, Security Reviewed",
    "- Canonical verification values: listed, security_reviewed",
    "",
    "## Installation",
    "",
    "Choose one method and replace `<slug>` with the catalog slug.",
    "",
    "```bash",
    "# OpenClaw",
    "clawhub install '<slug>'",
    "```",
    "",
    "For a manual install, clone once and stay in the directory containing the checkout.",
    "",
    "```bash",
    CLONE,
    "```",
    "",
    "Review the selected skill and its files. Set `skill_root` to the folder your agent reads. The copy stops if the destination already exists.",
    "",
    "```bash",
    *MANUAL_STEPS,
    "```",
    "",
    f"Optional third-party installer: {THIRD_PARTY_NOTICE} Use the pinned command `{THIRD_PARTY_INSTALL}`.",
    "",
    "## Human entry points",
    "",
    f"- Browse skills: {SITE_BASE}/browse-skills/",
    f"- Categories: {REPO_URL}/tree/main/categories",
    f"- Industry collections: {REPO_URL}/tree/main/industries",
    f"- Verification model: {SITE_BASE}/how-we-verify-skills/",
    "",
    "## Notes for agents",
    "",
    "Use skills.json as the canonical catalog index. Use the GitHub repo path skills/<slug>/SKILL.md for the actual skill instructions. Do not treat internal WordPress fields such as verification_status or verified_metadata as public schema.",
    "",
    f"Generated: {generated_at}",
]

for filename, data in [("openclaw.json", openclaw), ("codex.json", codex)]:
    (REPO_DIR / filename).write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
(REPO_DIR / "llms.txt").write_text("\n".join(llms_lines) + "\n", encoding="utf-8")
print(f"Generated agent endpoints — skills={len(skills)}, security_reviewed={security_reviewed}.")
