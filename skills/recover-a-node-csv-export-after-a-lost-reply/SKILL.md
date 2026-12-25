---
name: "Recover a Node CSV export after a lost reply"
slug: "recover-a-node-csv-export-after-a-lost-reply"
description: "Use a local Node.js background worker to recover a TypeScript CSV export when the caller loses its reply. Check the SQLite receipt and replay the original bytes with requestJob."
verification: "listed"
source: "https://github.com/primitivesystemsdev/examples/blob/264ef394656c39d15d70ad373f37b7743a7a31be/skills/first-node-csv-worker/SKILL.md"
category: "Developer Tools"
framework: "Codex"
---

# Recover a Node CSV export after a lost reply

A caller asks for a CSV, then exits before it gets a receipt. Can you recover the export without queuing a second copy? Use this exercise before moving a slow, deterministic report out of a request handler. The caller saves the input in SQLite. A separate Node process builds the CSV. The caller can restart with just the request ID and the original bytes.

Use a private scratch directory outside source control, a POSIX shell, Node 24.20+ on 24.x and npm 11. Get permission to download Primitive's `@primitivesystemsdev/first-worker` package, write local files and run the sample. Stop on any unexpected result. For a real pending job, skip the exercise and look up its saved ID first.

## Prepare a small export

The report lists requests that took **more than** 200 ms. Number them from one. Request 3 is exactly on the boundary.

```sh
mkdir csv-replay && cd csv-replay &&
echo '[90,225,200,335]' > sample.json &&
echo 'export function slowRequests(times: number[]) {
  const rows = ["request,ms"]
  for (const [index, ms] of times.entries()) {
    if (ms > 200) rows.push(`${index + 1},${ms}`)
  }
  const lf = String.fromCharCode(10)
  return rows.join(lf) + lf
}' > report.mts
```

Stay in the new `csv-replay` directory. Leave any existing directory untouched.

```sh
npx --workspaces=false --ignore-scripts --yes @primitivesystemsdev/first-worker@0.3.0 --init --from ./report.mts#slowRequests
```

Check the export and entry file hash in `first-job/job.json`. Only the entry file is pinned. Keep `first-job/requests.sqlite` private.

## Drop the reply and recover by ID

Discard the output of a successful save. This simulates losing the reply. The process still exits normally.

```sh
cat sample.json | node first-job/worker.mjs request report-1 > /dev/null
```

In a new terminal in `csv-replay`, run the lookup first. Expect `pending` for `report-1`.

```sh
node first-job/worker.mjs status report-1
```

Review the function before running it. `work-next` imports it with normal local permissions. Pick up only this ID.

```sh
node first-job/worker.mjs work-next --id report-1
node first-job/worker.mjs result report-1
```

Require `succeeded`. The result is a JSON string. When decoded, it must have a line feed after each of these three lines, including the last one.

```text
request,ms
2,225
4,335
```

The receipt describes the stored JSON, including its quotes and escapes.

## Test the caller's retry

The generated client can save a request or look it up without running the export. Compare the entire receipt, then add one space to the synthetic input. Both documents parse to the same array.

```sh
node --input-type=module --eval '
import assert from "node:assert/strict"
import { readFile } from "node:fs/promises"
import { requestJob, readJobStatus } from "./first-job/client.mjs"

const id = "report-1"
const bytes = await readFile("sample.json")
const saved = await readJobStatus(id)
assert.ok(saved.ok && saved.receipt.status === "succeeded")
assert.deepEqual(await requestJob(id, bytes), saved)
const changed = Buffer.concat([bytes, Buffer.from(" ")])
assert.deepEqual(await requestJob(id, changed), { ok: false, outcome: "unknown" })
assert.deepEqual(await readJobStatus(id), saved)
console.log(JSON.stringify(saved.receipt))
'
```

Show the matching ID and digest. A byte mismatch returns `unknown` here. A timeout can give the same outcome. Look up the original ID and stop if the input is uncertain. Status alone cannot tell you which bytes were saved. Retain the exact bytes before submission and reuse the ID only for that input. A new report needs a new ID.

Use this single-user pattern for pure functions with JSON input and output up to 256 KiB each. A pending calculation may run more than once. Keep external effects out of it. Agree on who can read each result and how the worker will start before connecting an app.

## Installation

For Codex, review this skill in a checkout of [Agent Skill Exchange](https://github.com/agentskillexchange/skills) at `../skills` alongside your project. From the project root, install the selected skill with the third-party `skills` CLI from Vercel Labs. Get permission first. The command writes to `.agents/skills` and updates `skills-lock.json`.

```sh
slug=recover-a-node-csv-export-after-a-lost-reply
if test -e ".agents/skills/$slug" || test -L ".agents/skills/$slug"; then
  echo "Review the existing skill before updating it." >&2
else
  npx --ignore-scripts skills@1.11.0 add "../skills/skills/$slug" --skill 'Recover a Node CSV export after a lost reply' --agent codex --copy --yes
fi
```
