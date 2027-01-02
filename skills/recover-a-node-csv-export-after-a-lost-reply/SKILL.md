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

Use a private scratch directory outside source control, macOS or Linux, a POSIX shell, Node 24.24+ on 24.x or 26.15.1+ on 26.x, and npm 11. Get permission to download Primitive's `@primitivesystemsdev/first-worker` package, write local files and run the sample. Stop on any unexpected result. For existing work, skip setup and submission. Keep the original folder, queue and input together. Older workers may lack these checks. Confirm the exact input before picking up any saved work.

## Prepare a small export

The report lists requests that took **more than** 200 ms. Number them from one. Request 3 is exactly on the boundary.

```sh
mkdir -m 700 csv-replay && cd ./csv-replay && pwd -P &&
echo '[90,225,200,335]' | tee sample.json &&
echo 'export function slowRequests(times: number[]) {
  const rows = ["request,ms"]
  for (const [index, ms] of times.entries()) {
    if (ms > 200) rows.push(`${index + 1},${ms}`)
  }
  const lf = String.fromCharCode(10)
  return rows.join(lf) + lf
}' | tee report.mts
```

Stop if `mkdir` fails. The `./` keeps `CDPATH` from sending both writes to an older export. Stay in the new folder and save the absolute path printed by `pwd -P`.

```sh
npx --workspaces=false --ignore-scripts --yes @primitivesystemsdev/first-worker@0.46.0 --init --from './report.mts#slowRequests'
```

Check the export and entry file hash in `first-job/job.json`. Only the entry file is pinned. Keep `first-job/requests.sqlite` private.

## Drop the reply and recover by ID

Discard the output of a successful save. This simulates losing the reply. The process still exits normally.

```sh
(receipt=$(node first-job/worker.mjs request report-1 --input-file sample.json))
```

In a new terminal, use `cd` with the saved absolute path in quotes. Stop if the folder is missing or `pwd -P` shows a different path. Confirm the original input without saving again.

```sh
node first-job/worker.mjs confirm report-1 --input-file sample.json
```

Check the ID and status in the JSON. Stop on `conflict` even though it exits with code 0. Stop on an error, a different ID or an unrecognized status.

For `pending` only, review the function and check that no other worker is running it. This step runs your code with local permissions.

```sh
node first-job/worker.mjs work-checked report-1 --input-file sample.json
```

If the worker's reply went missing, confirm the same ID and input again. Once you see `succeeded`, save the CSV from the original worker using the generated [`save-text.mjs` helper](https://github.com/primitivesystemsdev/examples/blob/57c283db70cea09ef546f5d405bf55ac56ded405/examples/function-save-text.mjs). Use a local disk with hard links. If `save-text.mjs` is missing, stop. If `slow.csv` already exists, skip the save. Use the caller check below even if you lost the save reply.

```sh
node first-job/save-text.mjs report-1 sample.json slow.csv && cat slow.csv
```

Expect `saved` and 23 bytes for `slow.csv`. Each line ends in a line feed, including the last one.

```text
request,ms
2,225
4,335
```

The file digest covers the CSV. The worker receipt covers the 28-byte JSON string, including quotes and escapes.

## Check the receipt from the caller

Check `slow.csv` against the decoded result before using the file. This read-only check also adds one space to the input in memory. Both versions parse to the same array.

```sh
node --input-type=module --eval '
import assert from "node:assert/strict"
import { constants } from "node:fs"
import { open, readFile } from "node:fs/promises"
import { readJobResult, readJobStatusChecked } from "./first-job/client.mjs"

const id = "report-1"
const bytes = await readFile("sample.json")
const saved = await readJobStatusChecked(id, bytes)
assert.ok(saved.ok && saved.receipt.status === "succeeded")
const changed = Buffer.concat([bytes, Buffer.from(" ")])
assert.deepEqual(await readJobStatusChecked(id, changed), { ok: false, outcome: "conflict" })
assert.deepEqual(await readJobStatusChecked(id, bytes), saved)
const result = await readJobResult(saved.receipt)
assert.ok(result.ok && typeof result.value === "string")
const expected = Buffer.from(result.value)
const file = await open("slow.csv", constants.O_RDONLY | constants.O_NOFOLLOW | constants.O_NONBLOCK)
try {
  const info = await file.stat()
  assert.ok(info.isFile() && info.size === expected.length)
  assert.ok((await file.readFile()).equals(expected), "CSV differs from saved result")
} finally {
  await file.close()
}
console.log(JSON.stringify(saved.receipt))
'
```

On error, stop and keep the original files. On success, compare the ID and digest with the worker receipt. `conflict` means the bytes or job definition differ. `unknown` means the save is unconfirmed. Stop in either case. Keep the original ID and exact bytes together.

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
