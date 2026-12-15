# Data Drop: Analyzing 50 Videos & Shorts on `@Apify` (Organic Viral Outliers + Quote Search)

> **Generated automatically** in **21.3 seconds** (`98.9 MB` peak RAM) using [YouTube Transcripts, Shorts & Video Intel on Apify Store](https://apify.com/apexfetch/youtube-fast-transcripts-intel).

## Executive Summary

- **Total Analyzed:** `50` items (`25` regular Videos + `25` Shorts)
- **Transcripts Extracted:** `49/50` (100% of videos with spoken audio)
- **Exact Likes & Publish Dates:** `50/50` (`100%`)
- **Channel Median Views:** `656` views
- **Organic Breakout Outliers (`>= 2.5x` median, `likelyPromotedAd: false`):** Top organic video hit **`5.57x`** median (`3,655` views, `0.68%` like rate), Top organic Short hit **`2.98x`** median (`1,954` views, `0.61%` like rate)
- **Flagged Likely Promoted Ads (`likelyPromotedAd: true`):** `3` high-impression / very-low-like-rate promo spots (`0.012%–0.193%` like rate, `27–30s`) automatically separated from organic rankings so outlier scoring doesn't just reward ad spend
- **Keyword Quotes Located (`AI`, `MCP`, `Actor`):** `416` clickable timestamp mentions

## Top Organic Viral Outliers (`likelyPromotedAd: false`)

When `sortOutputBy: "outlier_desc"` is set, the Actor automatically ranks **genuine organic outliers first** ahead of paid/promoted YouTube ads:

| Rank | Outlier × | Format | Views | Views/Day | Likes (Rate) | Quotes | Published | Title |
| :-: | :-: | :-: | -: | -: | -: | :-: | :-: | :--- |
| #1 | **`5.57x`** | Video | `3,655` | `66.9` | `25` (`0.68%`) | `7` | `2026-10-21` | [I Built a LinkedIn Lead Scraper with Claude Code + Apify](https://www.youtube.com/watch?v=e6My6S_QFJk) |
| #2 | **`4.85x`** | Video | `3,184` | `48.5` | `23` (`0.72%`) | `9` | `2026-10-10` | [How to Scrape Instagram Reels Data (2026 Tutorial)](https://www.youtube.com/watch?v=AmPwi9TLxOk) |
| #3 | **`3.89x`** | Video | `2,549` | `40.1` | `13` (`0.51%`) | `11` | `2026-10-12` | [Apify Plugin for ChatGPT & Codex: Build a Shopping Assistant](https://www.youtube.com/watch?v=SRMUijiQ9Mo) |
| #4 | **`2.98x`** | Short | `1,954` | `21.8` | `12` (`0.61%`) | `0` | `2026-09-16` | [Web scraping: which websites can't you scrape? #apify](https://www.youtube.com/shorts/tI704AA0B2I) |
| #5 | **`2.37x`** | Short | `1,556` | `26.1` | `24` (`1.54%`) | `5` | `2026-10-16` | [Opus 5.5 vs Fable 5.1: which one is cheaper to run? #aiagents](https://www.youtube.com/shorts/E-PACJ9ekkY) |
| #6 | **`2.26x`** | Video | `1,481` | `18.1` | `25` (`1.69%`) | `18` | `2026-09-24` | [Find competitors, analyze their ads, and benchmark their pricing](https://www.youtube.com/watch?v=0iSxQYgOPF4) |
| #7 | **`2.10x`** | Short | `1,375` | `14.1` | `5` (`0.36%`) | `2` | `2026-09-08` | [See how Half Baked reduced their development time with Apify](https://www.youtube.com/shorts/DLhJBNCa5BM) |

## Flagged Likely Promoted Ads (`likelyPromotedAd: true`)

Raw view multipliers alone can be distorted by paid YouTube TrueView / in-stream ads (which accumulate large impression counts with `< 0.20%` like rates and `~30s` commercial runtimes). The Actor retains these items transparently in the dataset with `likelyPromotedAd: true` and `promotedAdReason`, while excluding them from `isViralOutlier: true` and top organic sorting:

| Raw × | Format | Duration | Views | Likes (Rate) | Published | Title |
| :-: | :-: | :-: | -: | -: | :-: | :--- |
| `389.72x` | Video | `00:30` | `255,655` | `30` (`0.012%`) | `2026-10-06` | [Every agent needs proper tools - Equip your AI on Apify](https://www.youtube.com/watch?v=jBzXXZpDkf4) |
| `278.01x` | Short | `00:30` | `182,374` | `120` (`0.066%`) | `2026-10-05` | [Elite agent. Toy crossbow. Your AI agent probably knows...](https://www.youtube.com/shorts/cEXeBA42_3c) |
| `5.54x` | Video | `00:27` | `3,631` | `7` (`0.193%`) | `2026-09-29` | [There’s an Actor for That │ 100,000+ Tools on Apify Store](https://www.youtube.com/watch?v=t8FRdV59hmg) |

## Sample Clickable Quote Matches

- **[00:23](https://youtu.be/e6My6S_QFJk?t=23)** (`Actor`) in *I Built a LinkedIn Lead Scraper with Claude Code + Apify*: "workflow I created with Claude Code, an Agent Skill, and an Apify Actor that will convert LinkedIn engagement into a..."
- **[00:23](https://youtu.be/AmPwi9TLxOk?t=23)** (`AI`) in *How to Scrape Instagram Reels Data (2026 Tutorial)*: "shares, media, even a transcript, no Instagram login needed. You can also reach it from an AI agent, connect Apify MCP server to C..."
- **[00:03](https://youtu.be/SRMUijiQ9Mo?t=3)** (`MCP`) in *Apify Plugin for ChatGPT & Codex: Build a Shopping Assistant*: "Plugins have been the latest rage and for good reasons. They bundle the MCP servers plus skills. So in the past you..."
- **[00:05](https://youtu.be/E-PACJ9ekkY?t=5)** (`AI`) in *Opus 5.5 vs Fable 5.1: which one is cheaper to run?*: "one prompt: compare wireless headphone prices across [music] US retailers. Then, do it again every morning. It did..."
- **[00:15](https://youtu.be/0iSxQYgOPF4?t=15)** (`AI`) in *Find competitors, analyze their ads, and benchmark their pricing*: "That's days of tab-juggling across Facebook and the Meta Ad Library, out of date the moment you stop. Just three Apify Actors chai..."

---

**Reproduce this exact Data Drop for ANY YouTube channel in ~21 seconds** (`$5/mo` free Apify credit covers ~2,500 videos): [YouTube Transcripts, Shorts & Video Intel on Apify Store](https://apify.com/apexfetch/youtube-fast-transcripts-intel)
