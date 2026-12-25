#!/usr/bin/env bash
# bash tools/build.sh 1|2  → renders/nawar-ad5-v4-video<N>.mp4 (edit → music → html → check → render → opening zoom → master)
set -euo pipefail
cd "$(dirname "$0")/.."; N=$1; O=renders/nawar-ad5-v4-video$N
VARIANT=$N python3 tools/edit.py && python3 tools/build_audio.py && python3 tools/gen.py
npx --yes hyperframes@0.8.139 check
npx --yes hyperframes@0.8.139 render . --quality high --frames-cache-dir off -o "$O.raw.mp4"
python3 tools/open_zoom.py "$O.raw.mp4" "$O.zoom.mp4"
python3 tools/master.py "$O.zoom.mp4" "$O.mp4"
rm -f "$O.zoom.mp4"
