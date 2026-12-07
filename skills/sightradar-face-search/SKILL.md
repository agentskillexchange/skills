---
name: "SightRadar Face Search"
slug: "sightradar-face-search"
description: "Find every photo a person appears in from one selfie with the SightRadar face recognition REST API. Use for event, wedding, school or sports galleries, 1:N face search, face compare (1:1) and face detection."
category: "Integrations & Connectors"
framework: "Claude Code"
verification: listed
source: "https://github.com/sightradar-hq/sightradar-skills"
---

# SightRadar Face Search

Use this skill when a user wants to find one person across a set of photos: a guest's pictures in an event gallery, a child's photos in a school album, or every image of an athlete from a race. It drives the SightRadar face recognition API (`https://api.sightradar.com`, OpenAPI spec at `/openapi.json`) with plain `curl`, so it works in any agent that can run shell commands.

The flow has two steps. **Index** each photo once with `POST /v1/collections/{id}/index` (multipart `file` or JSON `url`, plus your own `photoId`). The API stores a faceprint per face, never the image. Then **search** with a selfie using `POST /v1/collections/{id}/search`; the response is `matches[{photo_id, score}]`, ranked by cosine similarity from 0 to 1.

```bash
B="https://api.sightradar.com"; AUTH="Authorization: Bearer $SIGHTRADAR_API_KEY"
curl -s -X POST "$B/v1/collections/my-event/index" -H "$AUTH" -H "Idempotency-Key: idx-my-event-001" -F "file=@./photos/001.jpg" -F "photoId=001"
curl -s -X POST "$B/v1/collections/my-event/search" -H "$AUTH" -F "file=@./selfie.jpg" -F "limit=50"
```

Related calls the skill covers: `POST /v1/compare` (are two photos the same person), `POST /v1/detect` (face count, boxes as ratios, quality gate), `POST /v1/batches` (1,000 photo URLs per call with signed webhooks), and `DELETE /v1/collections/{id}` (soft delete, restorable) for clean-up or erasure requests.

Rules for the agent:

- Read the key from `SIGHTRADAR_API_KEY` (create one at https://sightradar.com/dashboard/keys). Never print it or ask the user to paste it in chat.
- The API is paid with prepaid credits: 93 credits per photo indexed or searched, 62 in batch, 1 credit = $0.00001 (1,000 photos is about $0.93). State the cost and check `GET /v1/wallet` before indexing a folder.
- Send an `Idempotency-Key` header on index calls so a retry is not charged twice: one stable key per operation (for example `idx-my-event-001` for photo 001). Retry 429, 502 and 503 with the same key; use a different key for each different photo.
- Use it only on photos of people who agreed to it. Do not use it to identify strangers.

The upstream repository has seven skills (search, compare, detect, batch indexing, data deletion, AWS Rekognition migration) and a standard-library Python script that indexes and searches a local folder.

## Installation

### OpenClaw

```bash
clawhub install sightradar-face-search
```

### Manual install (Claude Code)

Clone the Agent Skill Exchange repository and copy this skill into Claude Code's personal skills directory (`~/.claude/skills`):

```bash
git clone https://github.com/agentskillexchange/skills.git
mkdir -p ~/.claude/skills
cp -R skills/skills/sightradar-face-search ~/.claude/skills/sightradar-face-search
```

### Optional Third-Party Installer

The `skills` npm package is maintained by Vercel Labs / third parties, not AgentSkillExchange. If you choose to use it, pin the package version:

```bash
npm exec --package=skills@1.5.7 -- skills add agentskillexchange/skills --skill sightradar-face-search
```
