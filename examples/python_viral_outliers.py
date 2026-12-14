"""Example: Find Viral Outliers + Exact Spoken Quote Timestamps on Any YouTube Channel.

Install: pip install apify-client
Usage:   APIFY_TOKEN=your_token python examples/python_viral_outliers.py
"""
from __future__ import annotations

import os
import sys
from apify_client import ApifyClient


def main() -> None:
    token = os.environ.get("APIFY_TOKEN", "").strip()
    if not token:
        print("Set APIFY_TOKEN environment variable first (get free $5/mo credit at https://apify.com).", file=sys.stderr)
        sys.exit(1)

    client = ApifyClient(token)
    run_input = {
        "urls": ["https://www.youtube.com/@Apify"],
        "maxResults": 25,
        "channelContentType": "videos_and_shorts",
        "includeTranscript": True,
        "preferredLanguages": ["en"],
        "searchInTranscript": ["AI agent", "MCP", "Actor"],
        "sortOutputBy": "outlier_desc",
        "includeMarkdown": True,
    }

    print("Running YouTube Transcripts, Shorts & Video Intel on Apify Cloud...")
    run = client.actor("contemporary_bluesky/youtube-fast-transcripts-intel").call(run_input=run_input)
    items = list(client.dataset(run["defaultDatasetId"]).iterate_items())

    print(f"\nExtracted {len(items)} videos. Top 5 Viral Outliers:")
    for it in items[:5]:
        print(
            f"- [{it.get('outlierMultiplier')}x median] {it.get('title')}\n"
            f"  Views: {it.get('viewCount'):,} ({it.get('viewsPerDay')}/day) | "
            f"Likes: {it.get('likeCount')} | Quotes matched: {it.get('matchedQuotesCount')} | {it.get('url')}"
        )
        for q in (it.get("matchedQuotes") or [])[:2]:
            print(f"    -> [{q['timestamp']}] ({q['keyword']}) {q['url']}: \"{q['quote'][:95]}...\"")


if __name__ == "__main__":
    main()
