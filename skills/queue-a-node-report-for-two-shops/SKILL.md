---
name: "Queue a Node.js report for two shops"
slug: "queue-a-node-report-for-two-shops"
description: "Move a TypeScript calculation out of a Node.js request. Return HTTP 202, save one job per shop and check both results after the app restarts."
verification: "listed"
source: "https://github.com/primitivesystemsdev/examples/blob/9f38124e907174f68d89940f9699c9926923c968/examples/function-route.mjs.template"
category: "Developer Tools"
framework: "Codex"
---

# Queue a Node.js report for two shops

Both shops open `/reports/restock/2026-11`. North needs 11 units. South needs 4. Use November alone as the queue key and the second POST gets a 409. Give each approved snapshot a different key, leave the URL alone and check what South sees when only North has finished.

Use this exercise for a first background calculation on one machine with private, persistent local storage. The example is deliberately small. Keep a quick calculation inline. For live stock, decide when to take a snapshot. If the answer has to include orders arriving during the run, use a database worker.

This example comes from Primitive Systems, which publishes the First Worker package it uses. Everything after the download runs locally without an account.

**Saved either request already?** Skip setup and both saves. [Check each shop](#check-each-shop) in the original folder. Stop on any unexpected response.

## Prepare the report

Use macOS or Linux, Bash or Zsh, Node 24.24+ on 24.x or 26.15.1+ on 26.x, and npm 11. Ask before downloading First Worker, writing files or running commands. After [installation](#installation), review `restock.mts` and `shops.mjs` in the installed skill’s `scripts/` folder. The CLI selects a synthetic shop. Requests go directly to the Fetch handler. No port opens.

From the project root, check for one reviewed copy. The project install uses the slug or the dotted title. The catalog’s manual example uses `$HOME/.agent-skills`. If you have multiple copies, set `src` to the reviewed `scripts/` directory yourself and run only the lines from `dir=` onward. Stop on any error.

```sh
manual=.agents/skills/queue-a-node-report-for-two-shops
dotted=.agents/skills/queue-a-node.js-report-for-two-shops
catalog="${HOME:?}/.agent-skills/queue-a-node-report-for-two-shops"
src=
if test -d "$manual" && test ! -e "$dotted" && test ! -e "$catalog"; then
  src="$manual/scripts"
elif test -d "$dotted" && test ! -e "$manual" && test ! -e "$catalog"; then
  src="$dotted/scripts"
elif test -d "$catalog" && test ! -e "$manual" && test ! -e "$dotted"; then
  src="$catalog/scripts"
else
  printf '%s\n' 'Expected one copy of the two-shop skill.'
fi
dir="${HOME:?}/two-shop-restock"
test -n "$src" &&
test -f "$src/restock.mts" && test -s "$src/restock.mts" &&
test -f "$src/shops.mjs" && test -s "$src/shops.mjs" &&
mkdir -m 700 "$dir" && cp "$src/restock.mts" "$src/shops.mjs" "$dir" && cd "$dir" && pwd -P
```

Keep the printed path. Stop if you didn’t get one. If an earlier copy left an empty directory and you never saved a request, leave it alone and use a fresh name in both `dir=` and the check below.

Generate a SQLite worker for the TypeScript export.

```sh
npx --workspaces=false --ignore-scripts --yes @primitivesystemsdev/first-worker@0.62.0 --init --from './restock.mts#restock'
```

In `first-job/`, review `job.json`, `route.mjs`, `client.mjs` and `worker.mjs`. Skip the printed `demo-1` exercise. Send one empty POST per shop. Each process exits after the response.

```sh
node shops.mjs save north && node shops.mjs save south
```

Expect `202 {"status":"pending"}` for each. Close the terminal.

## Check each shop

Return to the original disk and folder. Even after a lost reply, use GET first.

```sh
cd "${HOME:?}/two-shop-restock" && (
  result=0
  node shops.mjs read north || result=1
  node shops.mjs read south || result=1
  exit "$result"
)
```

Read each status. A 202 means pending. A 200 means the report finished, so skip the worker for that shop. Stop on any other status. A 409 indicates different bytes or a different job definition for that key. A 503 leaves the save unconfirmed. This can happen if the first command stopped before South's POST. Keep the files. Check both original records before deciding whether to submit anything.

Only run a pending job with approval and no active worker. Feed the exact saved input into the worker. If interrupted, return to the GET checks.

```sh
node shops.mjs input north | node first-job/worker.mjs work-checked north-2026-11-v1
```

Read both shops again.

```sh
node shops.mjs read north && node shops.mjs read south
```

On the first run, South should still be waiting.

```text
north 200 {"status":"succeeded","result":{"units":11}}
south 202 {"status":"pending"}
```

If South is still pending, finish it under the same conditions and check both results.

```sh
node shops.mjs input south | node first-job/worker.mjs work-checked south-2026-11-v1
```

A successful `read` can still mean pending. Check the completed reports against the two known answers.

```sh
node shops.mjs verify north && node shops.mjs verify south
```

Expect North to stay at 11 and South to return 4. Surplus stock on one item cannot cover a shortage on another. Each `verify` only reads and exits zero for that shop’s expected result. On failure, stop and [check both shops](#check-each-shop) in the original folder. Never save again to check.

## Connect your app

Use `createJobHandler` from `first-job/route.mjs` in a Node route. Replace the synthetic CLI session and records in `shops.mjs` with a server-side `lookup`. On every lookup verify the session, shop and revision. Check approval and CSRF before saving. Return the globally unique key and original JSON bytes for the authorized snapshot, or `null` to deny access. A new snapshot needs a new key. Keep the job input and result within 256 KiB each.

Keep the calculation free of side effects. A retry can run it again. Validate the result in `selectResult` and return only the fields the reader needs. Arrange a separate worker process on the same disk before accepting traffic. The handler only saves and checks.

## Installation

To run these commands by hand, use an existing [project or catalog copy](#prepare-the-report) and skip installation. If the install button reports “No matching skills found”, use the exact `name` from this file. For example, with `skills@1.13.1` the selector for the dotted title is `--skill 'Queue a Node.js report for two shops'`. You can also copy the folder manually.

For Codex, review this skill and both scripts in a checkout of [Agent Skill Exchange](https://github.com/agentskillexchange/skills) at `../skills` alongside your project. With approval, install the skill from your project root. Stop if the destination exists. Start a fresh session in that project.

```sh
(
  set -e
  slug=queue-a-node-report-for-two-shops
  source_dir="../skills/skills/$slug"
  test -s "$source_dir/SKILL.md"
  test -s "$source_dir/scripts/restock.mts"
  test -s "$source_dir/scripts/shops.mjs"
  test ! -e .agents/skills/queue-a-node.js-report-for-two-shops
  test ! -e "${HOME:?}/.agent-skills/$slug"
  mkdir -p .agents/skills
  mkdir ".agents/skills/$slug"
  cp -R "$source_dir/." ".agents/skills/$slug/"
)
```
