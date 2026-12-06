#!/usr/bin/env bash
# Order the missing AI clips through GitHub Actions (which holds the Modal key) and wait for them.
# Usage: bash tools/cloud_clips.sh OUT_DIR NAME     (run from the repo root; NAME e.g. 2026-12-07 or 2026-12-07-r1)
set -e
OUT="$1"; NAME="$2"; REPO="$(pwd)"
[ -f "$OUT/clip_order.json" ] || { echo "no clip order in $OUT"; exit 1; }
mkdir -p jobs && cp "$OUT/clip_order.json" "jobs/$NAME.json"
git add "jobs/$NAME.json" && git commit -q -m "Clip order $NAME" && git -c push.negotiate=true push -q
echo "ordered $(python3 -c "import json;print(len(json.load(open('jobs/$NAME.json'))['clips']))") clips as $NAME; waiting (about 4-5 min per clip)..."
for i in $(seq 1 150); do
  sleep 60
  git pull -q --rebase 2>/dev/null || git pull -q
  if [ -f "jobs/$NAME/DONE" ]; then cp jobs/$NAME/clip_*.mp4 "$OUT/"; echo "clips ready: $(cat jobs/$NAME/DONE)"; exit 0; fi
  if [ -f "jobs/$NAME/FAILED" ]; then echo "cloud clips FAILED: $(cat jobs/$NAME/FAILED)"; exit 2; fi
done
echo "cloud clips not back after 150 minutes"; exit 2
