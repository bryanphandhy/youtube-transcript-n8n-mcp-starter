#!/usr/bin/env bash
# One-liner YouTube -> Obsidian / NotebookLM Markdown, SRT Subtitles, & Quote Search
# Usage: export APIFY_TOKEN="your_token" && bash examples/curl_to_obsidian.sh "https://youtu.be/dQw4w9WgXcQ"

set -euo pipefail
URL="${1:-https://youtu.be/dQw4w9WgXcQ}"
BASE="https://apexfetch--youtube-fast-transcripts-intel.apify.actor"

if [ -z "${APIFY_TOKEN:-}" ]; then
  echo "Please export APIFY_TOKEN first (free \$5/mo credit at https://apify.com/apexfetch/youtube-fast-transcripts-intel)."
  exit 1
fi

echo "1) Streaming clean Obsidian/NotebookLM Markdown -> video_notes.md ..."
curl -fsSL -G "$BASE/extract" \
  --data-urlencode "url=$URL" \
  --data-urlencode "format=md" \
  -H "Authorization: Bearer $APIFY_TOKEN" > video_notes.md
echo "   Saved video_notes.md ($(wc -c < video_notes.md) bytes)"

echo "2) Downloading English .SRT subtitles -> subtitles.srt ..."
curl -fsSL -G "$BASE/extract" \
  --data-urlencode "url=$URL" \
  --data-urlencode "format=srt" \
  -H "Authorization: Bearer $APIFY_TOKEN" > subtitles.srt
echo "   Saved subtitles.srt ($(wc -c < subtitles.srt) bytes)"

echo "3) Searching spoken quotes -> JSON output:"
curl -fsSL -G "$BASE/search-quotes" \
  --data-urlencode "url=$URL" \
  --data-urlencode "q=never gonna give,strangers" \
  -H "Authorization: Bearer $APIFY_TOKEN"
echo ""
