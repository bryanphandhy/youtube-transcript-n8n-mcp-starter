# YouTube Transcripts, Viral Outliers & Quote Search: n8n, MCP, GEO & Obsidian Starter Kit

> **1-Command AI Agent Plugin (Claude Code, Cursor, Gemini CLI & `skills.sh`):** Install all ApexFetch Actors at once via [`bryanphandhy/apexfetch-agent-tools`](https://github.com/bryanphandhy/apexfetch-agent-tools) (`npx skills add bryanphandhy/apexfetch-agent-tools` or `gemini extensions install https://github.com/bryanphandhy/apexfetch-agent-tools`).

Turn any YouTube video, Short, channel, playlist, or multi-hour podcast into structured Obsidian/NotebookLM Markdown, translated `.SRT`/`.VTT` subtitles (130+ languages), sentence-aware RAG chunks, clickable spoken-quote timestamps, and VidIQ-style Viral Outlier scores.

<p align="center">
  <img src="https://apify-image-uploads-prod.s3.us-east-1.amazonaws.com/xsn96UgvWXEabNl0M-actor-RWTMNgURMzuIdquui-CnVdF9KBG4-viral_outliers_visual.png" alt="YouTube Viral Outlier Radar & Quote Search Preview" width="100%" />
</p>

Powered by [**YouTube Transcript & Subtitles Scraper by ApexFetch Studio on Apify Store**](https://apify.com/apexfetch/youtube-fast-transcripts-intel) (256 MB RAM container, 50 channel videos + transcripts + exact likes & publish dates in `21.3s`, 3h40m podcast translated to `.SRT` + Markdown + 123 RAG chunks in `16.8s`, and `$0` charged on failed, private, or filtered videos). Apify's free plan includes `$5/month` credit (~2,500 videos/month free to test).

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
| [`n8n/youtube_viral_outlier_radar.json`](./n8n/youtube_viral_outlier_radar.json) | n8n Competitor Monitoring | Importable 4-node n8n workflow detecting `>= 2.5x` viral breakout videos + spoken quotes every week. |
| [`mcp/claude_cursor_mcp.json`](./mcp/claude_cursor_mcp.json) | Claude Desktop / Cursor / Windsurf MCP | Zero-code MCP config giving AI coding agents direct access to YouTube transcripts, translation, and channel outlier intelligence. |
| [`examples/python_viral_outliers.py`](./examples/python_viral_outliers.py) | Python SDK Automation | Runs channel outlier + quote extraction via `apify-client` and prints top breakout videos. |
| [`examples/curl_to_obsidian.sh`](./examples/curl_to_obsidian.sh) | Standby HTTP 1-Liners | Streams raw Markdown (`?format=md`), translated `.SRT` (`?format=srt`), or spoken quote matches (`search-quotes`). |
| [`data_drop/apify_channel_outliers_report.md`](./data_drop/apify_channel_outliers_report.md) | Live Benchmark Data Drop | Real 21.3-second analysis of 50 videos & Shorts on `@Apify` (`389.72x` top outlier, 416 timestamped quotes). |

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

---

## 2. Claude Desktop / Cursor / Windsurf MCP Config (`mcp/claude_cursor_mcp.json`)

```json
{
  "mcpServers": {
    "apexfetch-youtube-intel": {
      "url": "https://mcp.apify.com/?actors=apexfetch/youtube-fast-transcripts-intel",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

---

## More Lightweight 256 MB Actors by ApexFetch Studio

- **[Google Ads Transparency Center Scraper & API](https://apify.com/apexfetch/google-ads-transparency-scraper)**
- **[Website Email Scraper & B2B Contact Extractor](https://apify.com/apexfetch/b2b-website-leads-contact-enricher)**
- **[Facebook Ads & Meta Ad Library Scraper](https://apify.com/apexfetch/meta-ad-library-winning-ads-scraper)**
- **License:** MIT
