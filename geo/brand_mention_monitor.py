"""
GEO Spoken Brand Mention Monitor for YouTube Videos & Shorts.

Finds exact spoken mentions of your brand, product, or competitors inside YouTube transcripts
and exports a Markdown report with clickable https://youtu.be/ID?t=SEC jump links.

Sets `onlyMatchingQuotes=True` so videos without any spoken match are filtered out and cost $0.

Usage:
    pip install apify-client
    export APIFY_TOKEN="apify_api_..."
    python geo/brand_mention_monitor.py --query "best MCP servers for Claude" --terms "Apify,Claude Code,n8n" --max 25
"""

import argparse
import os
from pathlib import Path
from apify_client import ApifyClient

ACTOR_ID = "apexfetch/youtube-fast-transcripts-intel"


def main() -> None:
    parser = argparse.ArgumentParser(description="Monitor spoken YouTube brand mentions for GEO.")
    parser.add_argument("--query", help="YouTube search query (e.g., 'best MCP servers for Claude')")
    parser.add_argument("--channel", help="Optional channel URL or @handle (e.g., 'https://www.youtube.com/@Apify')")
    parser.add_argument("--terms", required=True, help="Comma-separated brand/product terms to search in transcripts")
    parser.add_argument("--max", type=int, default=25, help="Max videos to inspect (default: 25)")
    parser.add_argument("--out", default="geo_mentions_report.md", help="Output Markdown path")
    args = parser.parse_args()

    token = os.getenv("APIFY_TOKEN")
    if not token:
        raise SystemExit("Set APIFY_TOKEN first: https://apify.com/apexfetch/youtube-fast-transcripts-intel")
    if not args.query and not args.channel:
        raise SystemExit("Pass either --query or --channel.")

    terms = [t.strip() for t in args.terms.split(",") if t.strip()]
    run_input = {
        "maxResults": args.max,
        "includeTranscript": True,
        "searchInTranscript": terms,
        "onlyMatchingQuotes": True,
        "channelContentType": "videos_and_shorts",
        "sortOutputBy": "outlier_desc",
    }
    if args.query:
        run_input["searchQueries"] = [args.query]
    if args.channel:
        run_input["urls"] = [args.channel]

    client = ApifyClient(token)
    print(f"Scanning up to {args.max} YouTube videos for spoken mentions of: {terms} ...")
    run = client.actor(ACTOR_ID).call(run_input=run_input)
    items = list(client.dataset(run["defaultDatasetId"]).iterate_items())

    lines = [
        "# YouTube Spoken Brand Mention Report (GEO)",
        "",
        f"- **Tracked Terms:** {', '.join(terms)}",
        f"- **Matching Videos Returned:** `{len(items)}` (non-matching videos filtered out at `$0`)",
        "",
    ]

    for item in items:
        title = item.get("title", "Untitled")
        url = item.get("url", "")
        channel = item.get("channelName", "")
        views = item.get("viewCount") or 0
        published = item.get("publishedAt") or ""
        outlier = item.get("outlierMultiplier") or item.get("outlierScore")
        outlier_str = f" | Outlier: `{outlier}x`" if outlier else ""
        ad_tag = " | `likelyPromotedAd`" if item.get("likelyPromotedAd") else ""
        lines.append(f"## [{title}]({url})")
        lines.append(f"**Channel:** {channel} | **Views:** `{views:,}` | **Published:** `{published}`{outlier_str}{ad_tag}")
        lines.append("")
        for m in (item.get("matchedQuotes") or [])[:8]:
            ts = m.get("timestamp", "00:00")
            jump = m.get("url") or m.get("jumpUrl") or url
            term = m.get("keyword") or m.get("term") or ""
            snippet = (m.get("quote") or m.get("snippet") or "").replace("\n", " ").strip()
            lines.append(f"- **[{ts}]({jump})** (`{term}`): \"{snippet}\"")
        lines.append("")

    Path(args.out).write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {len(items)} matching video(s) to {args.out}")


if __name__ == "__main__":
    main()
