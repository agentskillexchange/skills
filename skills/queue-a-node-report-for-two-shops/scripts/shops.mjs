import { createJobHandler } from "./first-job/route.mjs"

// Two preapproved snapshots from a synthetic store, one per signed-in shop.
// Both shop owners use the same report URL. Only the server knows the keys.
const path = "/reports/restock/2026-11"
const reports = new Map([
  ["north", {
    key: "north-2026-11-v1",
    input: Buffer.from('[{"onHand":2,"target":8},{"onHand":15,"target":10},{"onHand":2,"target":7}]'),
  }],
  ["south", {
    key: "south-2026-11-v1",
    input: Buffer.from('[{"onHand":3,"target":3},{"onHand":1,"target":5}]'),
  }],
])

// The CLI picks a test session. A real server must verify the caller on every
// lookup, plus approval and CSRF on save. Never trust a shop from the browser.
const [mode, shop] = process.argv.slice(2)
if (process.argv.length !== 4 || !reports.has(shop) || !["save", "read", "input"].includes(mode)) {
  throw new Error("Usage: node shops.mjs save|read|input north|south")
}

const handle = createJobHandler({
  lookup(request, action) {
    if (new URL(request.url).pathname !== path) return null
    if (action === "save" && mode !== "save") return null
    return reports.get(shop) ?? null
  },
  selectResult(value) {
    const units = value?.units
    if (!Number.isSafeInteger(units) || units < 0) throw new Error("Invalid total")
    return { units }
  },
})

if (mode === "input") {
  // Feed the exact saved bytes to work-checked without a trailing newline.
  process.stdout.write(reports.get(shop).input)
} else {
  const method = mode === "save" ? "POST" : "GET"
  const response = await handle(new Request("https://store.invalid" + path, { method }))
  console.log(shop, response.status, await response.text())
  if (!response.ok) process.exitCode = 1
}
