---
name: "ChronoVM Parallel MicroVM Swarms"
slug: "chronovm-swarm"
description: "Run isolated parallel Linux 6.12 KVM microVMs for browser, research, eval, workflow, and coding agent swarms via ChronoVM's remote MCP server or REST API, with ms live forks, 50 ms 3-way Merkle merges, and $0/hr idle sleep."
category: "Developer Tools"
framework: "Claude Code"
verification: listed
source: "https://github.com/apenugon/chronovm"
---

# ChronoVM Parallel MicroVM Swarms

Use this skill when an agent task needs hardware-isolated Linux 6.12 KVM execution, parallel candidate branching (running multiple hypotheses, builds, browser sessions, or evals concurrently), or safe untrusted code execution without touching the host machine.

## Installation

Install the skill file into your agent's skill directory separately from MCP server configuration. The guarded commands below create missing parent directories and refuse to overwrite an existing checkout, file, directory, or symlink.

### Claude Code (direct repo/manual install)

```bash
repo_dir="./skills"
slug="chronovm-swarm"
skill_root="$HOME/.claude/skills"

if [ ! -e "$repo_dir" ]; then
  git clone https://github.com/agentskillexchange/skills.git "$repo_dir"
fi

test -f "$repo_dir/skills/$slug/SKILL.md" &&
mkdir -p "$skill_root" &&
test ! -e "$skill_root/$slug" && test ! -L "$skill_root/$slug" &&
mkdir "$skill_root/$slug" &&
cp -R "$repo_dir/skills/$slug/." "$skill_root/$slug/"
```

*(For other runtimes, set `skill_root="$HOME/.agent-skills"` or your agent's documented skills path.)*

### Optional Third-Party Installer

```bash
npm exec --package=skills@1.5.7 -- skills add agentskillexchange/skills --skill 'ChronoVM Parallel MicroVM Swarms'
```

## MCP Server Configuration

Configure the ChronoVM MCP server separately after installing this skill. Unauthenticated connections expose discovery and zero-signup tools (including `mint_agent_trial_key`); authenticated connections unlock full microVM lifecycle tools.

- **Remote Streamable HTTP (Claude Code — no local Node.js required):**
  ```bash
  # Anonymous discovery & trial-key minting:
  claude mcp add --transport http chronovm https://chronovm.com/mcp

  # Authenticated (after exporting CHRONOVM_API_KEY, re-register and reconnect):
  claude mcp remove chronovm || true
  claude mcp add --transport http chronovm https://chronovm.com/mcp \
    --header "Authorization: Bearer ${CHRONOVM_API_KEY}"
  ```
- **Remote Streamable HTTP (OpenAI Codex CLI):**
  ```bash
  codex mcp add chronovm --url https://chronovm.com/mcp --bearer-token-env-var CHRONOVM_API_KEY
  ```
- **Stdio Bridge (any MCP client — requires Node.js 18+):**
  The `chronovm-mcp` bridge reads `CHRONOVM_API_KEY` from the process environment at startup. Export `CHRONOVM_API_KEY` before starting or restarting the MCP client so the bridge picks up the key:
  ```bash
  export CHRONOVM_API_KEY="cvm_..."
  npx -y chronovm-mcp
  ```

## Provision an API Key & Check Account Quota

- **Autonomous agents (no browser):** Call the zero-auth MCP tool `mint_agent_trial_key` or `POST https://chronovm.com/edge/v1/agent/trial` to receive a 24-hour `cvm_trk_*` API key (`$0.25` credit, **`1` concurrent** 2-vCPU / 2-GiB VM).
- **Humans (free `$5` starter credit, no card):** Mint a key in 1 click at `https://chronovm.com/edge/auth/github/start` (**`16` concurrent** 4-vCPU / 8-GiB VMs; Builder `$29/mo` raises this to `32` VMs and Pro `$149/mo` to `64` VMs).

Always store the key in an environment variable (`CHRONOVM_API_KEY`) rather than hardcoding it in prompts or files.

## Quota-Aware Authenticated Lifecycle (REST API)

Preflight remaining credit (`GET /edge/v1/usage`) and active sandboxes (`GET /edge/v1/sandboxes`) before deciding whether to fan out in parallel or run serially:

```bash
set -euo pipefail
: "${CHRONOVM_API_KEY:?Export CHRONOVM_API_KEY first}"
API="https://chronovm.com/edge/v1"
AUTH="Authorization: Bearer ${CHRONOVM_API_KEY}"

# 1. Preflight remaining credit and currently running sandboxes
USAGE=$(curl -fsS "$API/usage" -H "$AUTH")
REMAIN_MICROS=$(printf '%s' "$USAGE" | jq -r '(.cap_micros // 0) - (.spent_micros // 0)')
test "$REMAIN_MICROS" -gt 0 || { echo "Insufficient ChronoVM credit"; exit 1; }

ACTIVE=$(curl -fsS "$API/sandboxes" -H "$AUTH" \
  | jq -r '[.sandboxes[]? | select(.status=="running")] | length')

# Agent trial (cvm_trk_*) permits 1 concurrent VM; Free Starter permits 16 (Builder 32, Pro 64)
PLAN_LIMIT=16
case "$CHRONOVM_API_KEY" in cvm_trk_*) PLAN_LIMIT=1 ;; esac
AVAIL_SLOTS=$(( PLAN_LIMIT - ACTIVE ))
test "$AVAIL_SLOTS" -ge 1 || { echo "No free concurrency slots ($ACTIVE/$PLAN_LIMIT active)"; exit 1; }

# Track created VM IDs so cleanup always runs even on fork or quota errors
CREATED_VMS=()
cleanup() {
  for id in "${CREATED_VMS[@]:-}"; do
    [ -n "$id" ] && curl -fsS -X DELETE "$API/sandboxes/$id" -H "$AUTH" >/dev/null 2>&1 || true
  done
}
trap cleanup EXIT

# 2. Create a base microVM and prepare /workspace
BASE_VM=$(curl -fsS -X POST "$API/sandboxes" -H "$AUTH" -H "Content-Type: application/json" \
  -d '{"template":"coding-agent","vcpus":2,"mem_mib":2048}' | jq -r '.vm_id')
CREATED_VMS+=("$BASE_VM")

curl -fsS -X POST "$API/sandboxes/$BASE_VM/exec" -H "$AUTH" -H "Content-Type: application/json" \
  -d '{"cmd":"echo base > /workspace/base.txt"}' >/dev/null

# 3. Checkpoint RAM + /workspace disk state
CKPT_ID="ck-base"
curl -fsS -X POST "$API/sandboxes/$BASE_VM/checkpoint" -H "$AUTH" -H "Content-Type: application/json" \
  -d "{\"ckpt_id\":\"$CKPT_ID\"}" >/dev/null

# 4. Branch: parallel fork + 3-way merge when quota allows, else serial trial path
if [ "$AVAIL_SLOTS" -ge 3 ]; then
  # Cap parallel fan-out to available slots minus the base VM
  MAX_WORKERS=$(( AVAIL_SLOTS - 1 ))
  [ "$MAX_WORKERS" -gt 2 ] && MAX_WORKERS=2

  FORK_VM=$(curl -fsS -X POST "$API/sandboxes" -H "$AUTH" -H "Content-Type: application/json" \
    -d "{\"template\":\"$CKPT_ID\"}" | jq -r '.vm_id')
  CREATED_VMS+=("$FORK_VM")

  curl -fsS -X POST "$API/sandboxes/$FORK_VM/exec" -H "$AUTH" -H "Content-Type: application/json" \
    -d '{"cmd":"cat /workspace/base.txt && echo forked > /workspace/fork.txt"}'

  # 3-way Merkle merge of non-overlapping parallel worker edits
  curl -fsS -X POST "$API/swarms/run" -H "$AUTH" -H "Content-Type: application/json" \
    -d "{\"mode\":\"merge\",\"base_vm\":\"$BASE_VM\",\"tasks\":[{\"name\":\"w1\",\"tier\":\"kvm\",\"cmd\":\"echo A > /workspace/a.txt\"},{\"name\":\"w2\",\"tier\":\"kvm\",\"cmd\":\"echo B > /workspace/b.txt\"}]}"
else
  # Serial trial fallback (1 concurrent VM): run candidates sequentially on BASE_VM
  curl -fsS -X POST "$API/sandboxes/$BASE_VM/exec" -H "$AUTH" -H "Content-Type: application/json" \
    -d '{"cmd":"echo candidate-1 > /workspace/out.txt && cat /workspace/out.txt"}'
fi

# 5. Freeze at $0/hr between turns and wake exact RAM state on the sandbox-specific route
curl -fsS -X POST "$API/sandboxes/$BASE_VM/sleep" -H "$AUTH" >/dev/null
curl -fsS -X POST "$API/sandboxes/$BASE_VM/wake" -H "$AUTH" >/dev/null

# 6. Cleanup runs automatically via EXIT trap (DELETE /edge/v1/sandboxes/{vm_id})
```

*(For Python or TypeScript applications, install the client libraries separately via `pip install chronovm` or `npm install chronovm`, then instantiate `ChronoVMClient(token=os.environ["CHRONOVM_API_KEY"])` and call `fork_vm`, `exec`, `sleep`, `wake`, and `stop`.)*

## Safety & Limits

- Every microVM runs inside a dedicated Linux 6.12 KVM guest with an egress SSRF firewall (private RFC1918 and cloud metadata IPs blocked by default).
- Never exceed `PLAN_LIMIT - ACTIVE` concurrent sandboxes; handle HTTP `402` responses by stopping idle sandboxes or switching to the serial path.
- Always delete temporary sandboxes (`DELETE /edge/v1/sandboxes/{vm_id}`) in an `EXIT`/`finally` handler once artifacts are collected.
- Full docs & benchmarks: `https://chronovm.com/docs/mcp` and `https://chronovm.com/llms.txt`.
