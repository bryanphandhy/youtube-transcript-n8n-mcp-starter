#!/usr/bin/env bash
# Drop any YouTube video or 3-hour podcast straight into an Obsidian / Claude Code vault as clean YAML Markdown.
# Usage:
#   export APIFY_TOKEN="apify_api_..."
#   bash obsidian/youtube_to_vault.sh "https://www.youtube.com/watch?v=dQw4w9WgXcQ" "$HOME/vault/raw"

set -euo pipefail

VIDEO_URL="${1:?Usage: $0 <youtube_url> [output_dir]}"
OUT_DIR="${2:-./vault/raw}"
: "${APIFY_TOKEN:?Set APIFY_TOKEN first (free \$5/mo tier at https://apify.com/contemporary_bluesky/youtube-fast-transcripts-intel)}"

mkdir -p "$OUT_DIR"

# Extract a safe filename slug from the video ID or timestamp
VIDEO_ID="$(echo "$VIDEO_URL" | sed -E 's/.*(v=|youtu\.be\/|shorts\/)([A-Za-z0-9_-]{11}).*/\2/' )"
if [ -z "$VIDEO_ID" ] || [ "$VIDEO_ID" = "$VIDEO_URL" ]; then
  VIDEO_ID="yt_$(date +%Y%m%d_%H%M%S)"
fi

OUT_FILE="$OUT_DIR/yt_${VIDEO_ID}.md"
echo "Fetching clean Markdown for $VIDEO_URL -> $OUT_FILE ..."

curl -fsSL \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  --get \
  --data-urlencode "url=$VIDEO_URL" \
  --data-urlencode "format=md" \
  "https://contemporary-bluesky--youtube-fast-transcripts-intel.apify.actor/extract" \
  -o "$OUT_FILE"

echo "Saved $(wc -c < "$OUT_FILE") bytes to $OUT_FILE"
