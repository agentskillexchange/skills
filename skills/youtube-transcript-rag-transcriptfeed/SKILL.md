---
name: "Extract chapter-aware YouTube transcripts for RAG with TranscriptFeed"
slug: "youtube-transcript-rag-transcriptfeed"
description: "Extract clean, chapter-aware YouTube transcript chunks with timestamp citation URLs, batch backfills, metadata, search, comments, and 0-credit RSS polling using the TranscriptFeed Streamable HTTP MCP server."
category: "Media & Transcription"
framework: "MCP"
verification: listed
source: "https://transcriptfeed.com/mcp-guide"
---

# Extract chapter-aware YouTube transcripts for RAG with TranscriptFeed

Use this skill when building retrieval-augmented generation (RAG) indexes, Q&A assistants, or cited summaries from public YouTube videos, playlists, or channels via the hosted Streamable HTTP MCP server at `https://transcriptfeed.com/mcp` (`protocolVersion: 2025-03-26`).

## Available Read-Only Tools

`initialize` and `tools/list` are public so clients can inspect all 9 closed-schema tool definitions before adding credentials. Invoking `tools/call` requires a TranscriptFeed API key (`tf_` prefix) sent via `Authorization: Bearer <key>` or `X-API-Key: <key>`.

- `youtube_get_account` — inspect credit balance, rate tier, QPS/concurrency limits, and STT availability (`0 credits`)
- `youtube_get_transcript` — retrieve transcripts in `json`, `markdown`, `srt`, or `text` with language fallbacks, noise stripping, and optional chapter-aware RAG chunks (`1 cr` live / `0.5 cr` cached)
- `youtube_batch_transcripts` — retrieve transcripts for up to 100 public videos (`10` max on Trial) from `video_ids`, a `playlist`, or a `channel` tab (`0 cr` discovery)
- `youtube_get_video` — fetch metadata, description-derived chapters, duration, and `available_languages`
- `youtube_get_channel_latest` — fetch the latest 15 public uploads via Atom RSS with Shorts detection (`0 credits` direct RSS within daily caps)
- `youtube_list_channel_videos` — list paginated uploads across `videos`, `shorts`, or `streams` sorted by `latest`, `popular`, or `oldest`
- `youtube_get_playlist` — list paginated public videos from a playlist ID or URL
- `youtube_search_videos` — search public videos and Shorts with `sort`, `upload_date`, `duration`, and `type` filters
- `youtube_get_comments` — fetch paginated top-level comments (`0 cr` when comments are disabled)

## RAG Ingestion Workflow

1. **Check account limits (0 credits):** Call `youtube_get_account` with `{}` to confirm remaining credits and active tier.
2. **Fetch a single video as compact RAG chunks:** Call `youtube_get_transcript` with these arguments:

```json
{
  "video": "M7lc1UVf-VE",
  "lang": "en,auto",
  "format": "json",
  "strip_noise": true,
  "chunk_tokens": 512,
  "overlap_tokens": 64,
  "include_segments": false,
  "stt_fallback": false
}
```

   - Embed `chunk.text` and store `video_id`, `title`, `channel`, `chapter_title`, `start`, `end`, and `timestamp_url` (`youtu.be/<id>?t=<sec>`) as metadata.
   - Valid ranges: `64 <= chunk_tokens <= 4096`, `0 <= overlap_tokens <= 512`, and `2 * overlap_tokens < chunk_tokens`.
   - `include_segments: false` requires `format: "json"` and `chunk_tokens`. `include_timestamps` applies only to `text` (default `false`) and `markdown` (default `true`).
3. **Backfill a playlist or channel:** Call `youtube_batch_transcripts` with exactly one source: `video_ids`, `playlist`, or `channel` (with `tab`, `sort`, and `limit`). Use `youtube_get_video` first when you need to confirm `available_languages` for non-English videos.
4. **Poll for new uploads at 0 credits:** Call `youtube_get_channel_latest` (set `include_shorts: false` to skip Shorts) before fetching transcripts for newly discovered video IDs.

## Cost and Reliability Guardrails

- A live caption fetch costs 1 credit per video. An ordinary cache hit still costs 0.5 credits. An idempotent replay of the same request incurs no second charge. The MCP `idempotentHint` alone does not deduplicate billing.
- Leave `stt_fallback: false` unless the user approves paid speech-to-text for a video without captions. With fallback off, `captions_unavailable` (404) costs 0 credits.
- Speech-to-text requires a paid pack and one explicit language code such as `en`. It costs 6 credits per minute (0.1 per second), with a 10-second minimum and a 45-minute limit per video. Set `max_stt_credits` to limit total batch transcription spend (default 50 credits).
- For retryable HTTP requests, set an `Idempotency-Key` on the first attempt. Confirmed failures cost 0 credits. A settlement 503 or `idempotency_settlement_pending` (409) without `credits_charged` leaves billing unresolved. Retry the same logical request with the same key and unchanged parameters.
- Inspect `structuredContent.transcriptfeed` (`request_id`, `cache`, `credits_used`, `credits_remaining`) on each tool response.

## Installation

### Claude Code project installation

After this entry merges, run these commands from the root of the project where you want Claude Code to discover the skill. The copy is scoped to that project.

```bash
git clone https://github.com/agentskillexchange/skills.git
mkdir -p .claude/skills/youtube-transcript-rag-transcriptfeed
cp skills/skills/youtube-transcript-rag-transcriptfeed/SKILL.md .claude/skills/youtube-transcript-rag-transcriptfeed/SKILL.md
```

For a personal installation across projects, use the same checkout and replace the last two commands with these:

```bash
mkdir -p ~/.claude/skills/youtube-transcript-rag-transcriptfeed
cp skills/skills/youtube-transcript-rag-transcriptfeed/SKILL.md ~/.claude/skills/youtube-transcript-rag-transcriptfeed/SKILL.md
```

Both locations follow [Claude Code skill discovery](https://code.claude.com/docs/en/skills#where-skills-live). Installing the instructions and connecting the MCP server are separate steps.

### Upstream Agent Skills

The upstream MIT-licensed repository [`transcriptfeed/transcriptfeed-mcp`](https://github.com/transcriptfeed/transcriptfeed-mcp) also ships `skills/youtube-transcript-rag/SKILL.md` and `skills/youtube-channel-research/SKILL.md`:

```bash
npx skills add transcriptfeed/transcriptfeed-mcp
```

### Connect the MCP Server

```bash
claude mcp add --transport http transcriptfeed https://transcriptfeed.com/mcp \
  --header "Authorization: Bearer ${TRANSCRIPTFEED_API_KEY}"
```

Create a `tf_` API key at [transcriptfeed.com/sign-up](https://transcriptfeed.com/sign-up) (100 free trial credits for 90 days, no card required; non-expiring PAYG packs start from $0.90/1K). Store the key in your client's secret configuration rather than prompts or reports. See the [MCP guide](https://transcriptfeed.com/mcp-guide) and [docs](https://transcriptfeed.com/docs) for full schema and pricing details.
