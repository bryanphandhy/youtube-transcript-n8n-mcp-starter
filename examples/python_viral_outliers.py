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
        print("Set APIFY_TOKEN environment variable first (free $5/mo credit at https://apify.com/apexfetch/youtube-fast-transcripts-intel).", file=sys.stderr)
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
    run = client.actor("apexfetch/youtube-fast-transcripts-intel").call(run_input=run_input)
    items = list(client.dataset(run["defaultDatasetId"]).iterate_items())

    organic = [it for it in items if not it.get("likelyPromotedAd")]
    promoted = [it for it in items if it.get("likelyPromotedAd")]

    print(f"\nExtracted {len(items)} videos ({len(organic)} organic, {len(promoted)} likely promoted ads). Top 5 Organic Viral Outliers:")
    for it in organic[:5]:
        print(
            f"- [{it.get('outlierMultiplier')}x median] {it.get('title')}\n"
            f"  Views: {it.get('viewCount'):,} ({it.get('viewsPerDay')}/day) | "
            f"Likes: {it.get('likeCount')} ({it.get('engagementRatePct')}%) | "
            f"Quotes matched: {it.get('matchedQuotesCount')} | {it.get('url')}"
        )
        for q in (it.get("matchedQuotes") or [])[:2]:
            print(f"    -> [{q['timestamp']}] ({q['keyword']}) {q['url']}: \"{q['quote'][:95]}...\"")

    if promoted:
        print(f"\nFiltered {len(promoted)} likely promoted ad(s) out of top organic ranking:")
        for it in promoted[:3]:
            print(f"  * [{it.get('outlierMultiplier')}x raw | {it.get('promotedAdReason')}] {it.get('title')} ({it.get('url')})")


if __name__ == "__main__":
    main()
