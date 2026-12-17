# YouTube Transcripts, Viral Outliers & Quote Search: n8n, MCP, GEO & Obsidian Starter Kit
[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-bryanphandhy-youtube-transcript-n8n-mcp-starter-69b24487/badge.svg)](https://www.tensorblock.co/mcp/servers/github-bryanphandhy-youtube-transcript-n8n-mcp-starter-69b24487)
[![Free Live Sandbox](https://img.shields.io/badge/ApexFetch.cv-Free%20Live%20Sandbox-38bdf8?style=flat-square)](https://apexfetch.cv/tools/youtube-transcript.html)

Turn any YouTube video, Short, channel, playlist, or multi-hour podcast into structured Obsidian/NotebookLM Markdown, translated `.SRT`/`.VTT` subtitles (130+ languages), sentence-aware RAG chunks, clickable spoken-quote timestamps, and VidIQ-style Viral Outlier scores.

<p align="center">
  <img src="https://apify-image-uploads-prod.s3.us-east-1.amazonaws.com/xsn96UgvWXEabNl0M-actor-RWTMNgURMzuIdquui-CnVdF9KBG4-viral_outliers_visual.png" alt="YouTube Viral Outlier Radar & Quote Search Preview" width="100%" />
</p>

Powered by [**YouTube Transcripts & Shorts Scraper on Apify Store**](https://apify.com/apexfetch/youtube-fast-transcripts-intel) (256 MB RAM container, 50 channel videos + transcripts + exact likes & publish dates in `21.3s`, 3h40m podcast translated to `.SRT` + Markdown + 123 RAG chunks in `16.8s`, and `$0` charged on failed, private, or filtered videos). Apify's free plan includes `$5/month` credit (~2,500 videos/month free to test).

- **Try Free Online (No Login):** [ApexFetch.cv YouTube Transcript Extractor](https://apexfetch.cv/tools/youtube-transcript.html) | [YouTube API Comparison Guide](https://apexfetch.cv/alternatives/youtube-transcript-api.html)
- **Also Available as Standard REST APIs (Sub-Second Edge-Cached JSON):** [RapidAPI (`YouTube`, `Instagram Reels`, `TikTok` Transcript APIs)](https://rapidapi.com/search?term=ApexFetch&sortBy=ByRelevance) · [ZylaLabs (+ MCP)](https://zylalabs.com/api-marketplace/natural+language+processing+%28nlp%29/youtube+transcript+captions+quote+search+api/16720) · [api.market](https://api.market/store/apexfetch)
- **60-Second Live Walkthrough (YouTube):** [Watch 50 Videos + Shorts Scanned in 21.3s](https://www.youtube.com/watch?v=_wmToAV1i-8) ([Shorts](https://www.youtube.com/shorts/_wmToAV1i-8))
- **Full Benchmark Deep-Dive (Medium):** [I Scanned 50 @Apify YouTube Videos in 21 Seconds (98.9 MB RAM) — Here’s What Actually Went Viral](https://medium.com/@bryanphandhy/i-scanned-50-apify-youtube-videos-in-21-seconds-98-9-mb-ram-heres-what-actually-went-viral-48ca8877e6d3)
- **Open 50-Video Benchmark Dataset (Hugging Face, MIT):** [bryanphandhy/youtube-viral-outliers-transcripts-benchmark](https://huggingface.co/datasets/bryanphandhy/youtube-viral-outliers-transcripts-benchmark)

<p align="center">
  <img src="https://apify-image-uploads-prod.s3.us-east-1.amazonaws.com/xsn96UgvWXEabNl0M-actor-RWTMNgURMzuIdquui-yKrivGE1nk-workflow_all_inclusive.png" alt="3-Step Pipeline and All-Inclusive Tiered Pricing" width="100%" />
</p>

---

## Included Templates & Ready-to-Run Scripts

| Path | Use Case | What It Does |
| :--- | :--- | :--- |
| [`obsidian/youtube_to_vault.sh`](./obsidian/youtube_to_vault.sh) | Obsidian / Claude Code / NotebookLM Vault | Drops any YouTube lecture or 3h podcast straight into `~/vault/raw/*.md` with YAML frontmatter, clickable chapters, and clean transcript text. |
| [`geo/brand_mention_monitor.py`](./geo/brand_mention_monitor.py) | GEO & Brand Mention Tracking | Scans YouTube videos & Shorts for exact spoken brand/competitor mentions inside transcripts (`onlyMatchingQuotes: true` = `$0` charged on non-matching videos). |
| [`n8n/youtube_viral_outlier_radar.json`](./n8n/youtube_viral_outlier_radar.json) | n8n Competitor Monitoring | Importable 4-node n8n workflow detecting `>= 2.5x` organic viral breakout videos (`likelyPromotedAd: false`) + spoken quotes every week. |
| [`mcp/claude_cursor_mcp.json`](./mcp/claude_cursor_mcp.json) | Claude Desktop / Cursor / Windsurf MCP | Zero-code MCP config giving AI coding agents direct access to YouTube transcripts, translation, and channel outlier intelligence. |
| [`examples/python_viral_outliers.py`](./examples/python_viral_outliers.py) | Python SDK Automation | Runs channel outlier + quote extraction via `apify-client` and prints top organic breakout videos (separating likely promoted ads). |
| [`examples/curl_to_obsidian.sh`](./examples/curl_to_obsidian.sh) | Standby HTTP 1-Liners | Streams raw Markdown (`?format=md`), translated `.SRT` (`?format=srt`), or spoken quote matches (`search-quotes`). |
| [`data_drop/apify_channel_outliers_report.md`](./data_drop/apify_channel_outliers_report.md) | Live Benchmark Data Drop | Real 21.3-second analysis of 50 videos & Shorts on `@Apify` (`5.57x` top organic outlier, 3 paid promo spots auto-flagged via `likelyPromotedAd`, 416 timestamped quotes). |

---

## 1. One-Line `curl` to Obsidian / Claude Code Vault (`format=md`)

Stream any YouTube video or 3-hour podcast straight into clean YAML Markdown:

```bash
# Drop any YouTube video straight into an Obsidian / Claude Code knowledge vault
curl "https://apexfetch--youtube-fast-transcripts-intel.apify.actor/extract?url=https://youtu.be/dQw4w9WgXcQ&format=md" \
  -H "Authorization: Bearer $APIFY_TOKEN" > video_notes.md

# Download translated .SRT subtitles directly (130+ languages: en, vi, es, de, ja, ko...)
curl "https://apexfetch--youtube-fast-transcripts-intel.apify.actor/extract?url=https://youtu.be/dQw4w9WgXcQ&translate=es&format=srt" \
  -H "Authorization: Bearer $APIFY_TOKEN" > subtitles_es.srt

# Jump directly to spoken quotes inside a video (returns clickable https://youtu.be/ID?t=SEC links)
curl "https://apexfetch--youtube-fast-transcripts-intel.apify.actor/search-quotes?url=https://youtu.be/dQw4w9WgXcQ&q=never+gonna+give,strangers" \
  -H "Authorization: Bearer $APIFY_TOKEN"
```

Or use the batch vault script:

```bash
export APIFY_TOKEN="your_token_here"
bash obsidian/youtube_to_vault.sh "https://www.youtube.com/watch?v=69lmLakvDdE" ~/vault/raw
```

---

## 2. GEO Spoken Brand Mention Monitor (`geo/brand_mention_monitor.py`)

Most YouTube product recommendations happen inside a 45-minute podcast or tutorial, never in the video title. This script scans niche videos/channels and returns only videos where your target terms were actually spoken (`onlyMatchingQuotes: true`), with clickable `youtu.be/ID?t=SEC` jump links:

```bash
pip install apify-client
export APIFY_TOKEN="your_token_here"
python geo/brand_mention_monitor.py --query "best MCP servers for Claude" --terms "Apify,Claude Code,n8n" --max 25
```

---

## 3. One-Click n8n Workflow (`n8n/youtube_viral_outlier_radar.json`)

Monitor competitor channels weekly, flag organic breakout videos (`>= 2.5x` above channel median views with `likelyPromotedAd: false`), extract matching spoken quotes, and send a clean Markdown digest:

1. Download [`n8n/youtube_viral_outlier_radar.json`](./n8n/youtube_viral_outlier_radar.json).
2. In n8n, open a new workflow and choose **Import from File**.
3. Set `APIFY_TOKEN` in the HTTP Request node's Bearer Auth credential and add target channel handles (e.g., `@Apify`, `@lexfridman`).
4. Connect the final node to Slack, Telegram, Notion, or Google Sheets.

---

## 4. Claude Desktop / Cursor / Windsurf MCP Config (`mcp/claude_cursor_mcp.json`)

```json
{
  "mcpServers": {
    "apify-youtube-intel": {
      "url": "https://mcp.apify.com/?actors=apexfetch/youtube-fast-transcripts-intel",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

---

## Measured Apify Cloud Benchmarks (`256 MB` Container)

| Workload | Time | Peak RAM | Verified Output |
| :--- | :---: | :---: | :--- |
| **50-Video Channel + Shorts + Transcripts + Quote Search** | **`21.3s`** | **`98.9 MB`** | `50/50` exact likes & publish dates, `416` quote timestamps, organic outlier ranking + `likelyPromotedAd` filtering |
| **3h40m Podcast (`41,600+` words) -> Translation + `.SRT` + 123 RAG Chunks + Markdown** | **`16.8s`** | **`83.7 MB`** | `55,202` translated words with exact timestamps preserved |
| **Single-Video Minimal MCP / API Call** | **`0.47s`** | **`~65 MB`** | Full metadata, transcript, likes & publish date |
| **Repeat Standby Request (Edge / LRU Cache)** | **`<200ms`** | Warm | Instant raw Markdown, `.SRT`, `.VTT`, or JSON |

---

## Pricing & License

- **Free No-Login Sandbox:** [ApexFetch.cv YouTube Transcript Tool](https://apexfetch.cv/tools/youtube-transcript.html)
- **Run on Apify Store (`$5/mo` Free Credit = ~2,500 videos):** [YouTube Transcripts, Shorts & Video Intel](https://apify.com/apexfetch/youtube-fast-transcripts-intel)
- **Run via REST API (Freemium):** [RapidAPI (`YouTube`, `Instagram Reels`, `TikTok` Transcript APIs)](https://rapidapi.com/search?term=ApexFetch&sortBy=ByRelevance) · [ZylaLabs](https://zylalabs.com/api-marketplace/natural+language+processing+%28nlp%29/youtube+transcript+captions+quote+search+api/16720) · [api.market](https://api.market/store/apexfetch)
- **Unified AI Agent Plugin (Claude Code / Cursor / Gemini CLI / Codex):** [github.com/bryanphandhy/apexfetch-agent-tools](https://github.com/bryanphandhy/apexfetch-agent-tools)
- **More 256 MB Actors by ApexFetch Studio:** [Meta Ad Library Scraper](https://apify.com/apexfetch/meta-ad-library-winning-ads-scraper) · [Google Ads Transparency Scraper](https://apify.com/apexfetch/google-ads-transparency-scraper) · [B2B Website Leads & Email Enricher](https://apify.com/apexfetch/b2b-website-leads-contact-enricher)
- **License:** MIT
