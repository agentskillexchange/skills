---
name: "Review a Seedream Layer Handoff"
slug: "review-seedream-layer-handoff"
description: "Turn a completed Seedream image-decomposition response into an ordered, reviewable layer inventory for designers, with missing layers called out before delivery."
category: "Image & Creative Automation"
framework: "Codex"
verification: "listed"
source: "https://docs.acedata.cloud/en/guides/seedream/seedream_images"
---

# Review a Seedream Layer Handoff

Use this skill when a designer receives the result of a Seedream layer-decomposition job and needs to transfer it to an editor. The Seedream API returns the base image at `z_index: 0`, with higher indices for layers stacked above it. It can also return bounding boxes describing each layer's position and optional recognized text. Preserve the original task ID and the chosen model in the handoff. A visible PNG alone is too little evidence to decide whether the order produced a usable set. Keep available layers, returned errors, and text that needs review in the same inventory.

This workflow starts from a saved response and can be rehearsed with the fixture below without API access. Using an external image editor or generating a new layer set is a separate operation. The Ace Data Cloud team authored this skill and publishes the linked Seedream API.

## Installation

### Manual installation for Codex

From the Codex project directory, copy the skill from a local checkout and start a new session.

```bash
mkdir -p .agents/skills
cp -R /path/to/ase-checkout/skills/review-seedream-layer-handoff .agents/skills/
```

### Optional third-party installer

After the repository has merged and made the skill available, request its full name with the pinned installer.

```bash
npm exec --package=skills@1.5.7 -- skills add agentskillexchange/skills --skill 'Review a Seedream Layer Handoff' -a codex
```

## 1. Select the completed response

Use the original image request's response. An asynchronous task record wraps the finished result under `response`. Wait for the task's finish time before deciding which outputs were delivered. Compare the input reference and expected layer count with the approved brief. A layer cap is an estimate of how many outputs can be generated. Review actual returned items and errors before reporting delivery or cost.

## 2. Build an inventory

Save the response as `seedream-response.json` in the project workspace. The script emits indices, names, placement data, and a count of flagged entries. Review the original response privately for asset URLs, item error details, and billing usage.

```python
import json
from collections import Counter
from pathlib import Path

raw = json.loads(Path("seedream-response.json").read_text())
if "request" in raw or "response" in raw:
    if not raw.get("finished_at") or not raw.get("response"):
        raise SystemExit("The original task is still pending or has no response.")
    raw = raw["response"]

if raw.get("success") is False:
    raise SystemExit("The original task failed. Review its response before a new job.")
if not isinstance(raw.get("data"), list):
    raise SystemExit("The response does not contain a layer list.")

layers = []
flagged = 0
for item in raw["data"]:
    z_index = item.get("z_index")
    if type(z_index) is not int or z_index < 0 or item.get("error"):
        flagged += 1
        continue
    if not (item.get("url") or item.get("b64_json")):
        flagged += 1
        continue
    layers.append({
        "z_index": z_index,
        "name": item.get("name"),
        "bounding_box": item.get("bounding_box"),
        "review_text": bool(item.get("text_recognition")),
    })
layers.sort(key=lambda layer: layer["z_index"])
counts = Counter(layer["z_index"] for layer in layers)
print(json.dumps({
    "layers": layers,
    "flagged_items": flagged,
    "has_one_base": counts[0] == 1,
    "duplicate_indices": sorted(index for index, count in counts.items() if count > 1),
}, indent=2))
```

Use a synthetic fixture to check the inventory before processing project data.

```json
{
  "data": [
    {"z_index": 2, "name": "title", "url": "https://example.com/title.png", "text_recognition": [{"text": "Sample"}]},
    {"z_index": 0, "name": "base", "url": "https://example.com/base.png"},
    {"z_index": 1, "name": "subject", "error": {"message": "fixture failure"}}
  ]
}
```

The expected inventory has indices 0 and 2, one flagged item, exactly one base, and the title marked for text review. The example URLs represent fixture values.

## 3. Review before handoff

- Open the base and each delivered PNG in your editor. Confirm transparency on the overlay layers and inspect each one using its returned bounding box and the source canvas size.
- Compare the composited result with the reference. Review recognized text against the original, including punctuation, price and line breaks.
- Record missing or repeated indices for a human reviewer. Some sets use fewer layers than requested, so compare against the agreed elements before deciding that an index represents a missing asset.
- Keep the original task record and the final observed usage separate from the delivery checklist. A paid revision needs its own scope and cost approval.
