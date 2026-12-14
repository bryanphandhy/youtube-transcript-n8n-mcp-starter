# YouTube Transcripts, Viral Outliers & Quote Search — n8n, MCP & AI Starter Kit

> **Turn any YouTube video, Short, channel, playlist, or 3-hour podcast into clean Obsidian/NotebookLM Markdown, `.SRT`/`.VTT` subtitles (130+ languages), RAG chunks, clickable quote timestamps, and VidIQ-style Viral Outlier scores.**

Powered by [**YouTube Transcripts, Shorts & Video Intel on Apify Store**](https://apify.com/contemporary_bluesky/youtube-fast-transcripts-intel) — runs in **256 MB RAM**, extracts **50 videos + transcripts + exact likes & dates in 21.3s**, translates a **3h40m podcast (`55,000+` words) in 16.8s**, and charges **`$0` on failed or filtered videos** (Apify's Free plan includes `$5/month` credit — enough to test ~2,500 videos free).

---

## 1. One-Line `curl` to Obsidian / NotebookLM / Claude (`format=md`)

Stream any YouTube video directly as clean YAML Markdown (just like `r.jina.ai` for YouTube!):

```bash
# Pipe any YouTube video straight into a clean Obsidian / NotebookLM Markdown note
curl "https://contemporary-bluesky--youtube-fast-transcripts-intel.apify.actor/extract?url=https://youtu.be/dQw4w9WgXcQ&format=md" \
  -H "Authorization: Bearer $APIFY_TOKEN" > video_notes.md

# Download translated .SRT subtitles directly (130+ languages: en, vi, es, de, ja, ko...)
curl "https://contemporary-bluesky--youtube-fast-transcripts-intel.apify.actor/extract?url=https://youtu.be/dQw4w9WgXcQ&translate=es&format=srt" \
  -H "Authorization: Bearer $APIFY_TOKEN" > subtitles_es.srt

# Jump directly to spoken quotes inside a video (returns clickable https://youtu.be/ID?t=SEC links)
curl "https://contemporary-bluesky--youtube-fast-transcripts-intel.apify.actor/search-quotes?url=https://youtu.be/dQw4w9WgXcQ&q=never+gonna+give,strangers" \
  -H "Authorization: Bearer $APIFY_TOKEN"
```

---

## 2. One-Click n8n Workflow (`n8n/youtube_viral_outlier_radar.json`)

Automatically monitor competitor YouTube channels every week, detect **Viral Outlier videos (`>= 2.5×` above channel median views)**, search transcripts for your keywords, and generate an executive Markdown summary:

1. Download [`n8n/youtube_viral_outlier_radar.json`](./n8n/youtube_viral_outlier_radar.json).
2. In n8n, open a new workflow → click **`⋮` → Import from File**.
3. Set your `APIFY_TOKEN` in the HTTP Request node's Bearer Auth credential and add your target YouTube channel handles (e.g., `@Apify`, `@lexfridman`).
4. Connect the final node to **Slack, Telegram, Notion, Google Sheets, or OpenAI/Claude**!

---

## 3. Claude Desktop / Cursor / Windsurf MCP Setup (`mcp/claude_cursor_mcp.json`)

Add this to your MCP config so Claude or Cursor can autonomously extract YouTube transcripts, translate podcasts, search spoken quotes, and rank viral channel outliers:

```json
{
  "mcpServers": {
    "apify-youtube-intel": {
      "url": "https://mcp.apify.com/?actors=contemporary_bluesky/youtube-fast-transcripts-intel",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

---

## 4. Python Quickstart (`examples/python_viral_outliers.py`)

```bash
pip install apify-client
export APIFY_TOKEN="your_token_here"
python examples/python_viral_outliers.py
```

---

## Measured Cloud Benchmarks

| Workload | Time | Peak RAM | Result |
| :--- | :---: | :---: | :--- |
| **50-Video Channel + Shorts + Transcripts + Quote Search** | **`21.3s`** | **`98.9 MB`** | `50/50` likes & dates, `416` matched quotes, Outlier scores up to `389.7×` |
| **3h40m Mega-Podcast → Full Translation + SRT + 123 RAG Chunks + Markdown** | **`16.8s`** | **`83.7 MB`** | `55,202` translated words with exact timestamps preserved |
| **Single-Video Minimal MCP / API Call** | **`0.47s`** | **`~65 MB`** | Full metadata, transcript, likes & publish date |
| **Repeat Standby Hit (5-min LRU Cache)** | **`<10ms`** | Warm | Instant raw Markdown / SRT / VTT / JSON |

---

## Pricing & Links

- **Try free (`$5/mo` Apify Free Credit = ~2,500 videos):** [YouTube Transcripts, Shorts & Video Intel on Apify Store](https://apify.com/contemporary_bluesky/youtube-fast-transcripts-intel)
- **Transparent Tiered Pricing:** `$2.00` (Free) → `$1.80` (Bronze) → `$1.60` (Silver) → `$1.40` (Gold+) per 1,000 extracted videos. **Failed, private, or filtered-out videos are never charged (`$0`).**
- **License:** MIT (Starter Kit & n8n Templates)
