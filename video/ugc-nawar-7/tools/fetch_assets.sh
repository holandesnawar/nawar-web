#!/usr/bin/env bash
# Rebuild every heavy asset of UGC ad #7 («Propósito de año nuevo»), so the repo only carries sources. Run from anywhere:
#   bash tools/fetch_assets.sh
# Needs: curl, npm, ffmpeg, python3 (numpy, opencv-python, soundfile). Everything heavy lands in .raw/ and assets/ (both git-ignored).
# Kept in the repo: tools/align/scribe_test2.json (the ElevenLabs Scribe words of the take, so it is not transcribed again).
set -euo pipefail
cd "$(dirname "$0")/.."
RAW=.raw && mkdir -p "$RAW/music" "$RAW/stock" assets/fonts assets/vendor assets/sfx assets/img assets/audio assets/video

echo "the take: test2.mp4 — 1080×1920, 30 fps, 118.2 s; video starts at 0.066 s, audio at 0 (the client's file; same in ugc-nawar-8)"
[ -s "$RAW/test2.mp4" ] || { [ -s ../ugc-nawar-8/.raw/test2.mp4 ] && ln ../ugc-nawar-8/.raw/test2.mp4 "$RAW/test2.mp4"; } \
  || { echo "put the client's recording «test2» in $PWD/$RAW/test2.mp4 and run this again"; exit 1; }
[ -s "$RAW/test2.scribe.json" ] || cp tools/align/scribe_test2.json "$RAW/test2.scribe.json"

echo "music (Mixkit Stock Music Free License)"
[ -s "$RAW/music/mixkit-690-hollidays.mp3" ] || curl -sS -L --fail --retry 3 -o "$RAW/music/mixkit-690-hollidays.mp3" "https://assets.mixkit.co/music/690/690.mp3"

echo "fonts + gsap (npm, pinned)"
NPM=$(mktemp -d)
(cd "$NPM" && npm pack --silent @fontsource/poppins@5.3.1 @fontsource/inter@5.3.2 gsap@3.15.0 >/dev/null \
  && for t in *.tgz; do mkdir -p "${t%.tgz}" && tar xzf "$t" -C "${t%.tgz}"; done)
for w in 500 600 700 800 900; do cp "$NPM"/fontsource-poppins-5.3.1/package/files/poppins-latin-$w-normal.woff2 assets/fonts/; done
for w in 500 600 700; do cp "$NPM"/fontsource-inter-5.3.2/package/files/inter-latin-$w-normal.woff2 assets/fonts/; done
cp "$NPM"/gsap-3.15.0/package/dist/gsap.min.js assets/vendor/
rm -rf "$NPM"

echo "sound effects (Mixkit Sound Effects Free License) → mp3, 48 kHz, metadata and cover art stripped"
SFX=$(mktemp -d)
sfx() {
  curl -sS -L --fail --retry 3 -o "$SFX/$1.wav" "https://assets.mixkit.co/active_storage/sfx/$1/$1.wav"
  ffmpeg -v error -y -i "$SFX/$1.wav" -map 0:a -map_metadata -1 -ar 48000 -ac 2 -c:a libmp3lame -q:a 2 "assets/sfx/$2.mp3"
  echo "  $2.mp3 ← $1"
}
sfx 168  whoosh-short  # «Fast air sweep transition», 0.9 s (peak 0.33 s): cuts into a clip
sfx 1471 whoosh-alt    # «Cinematic wind swoosh», 1.5 s (peak 0.44 s): a second soft whoosh so they do not repeat
sfx 3124 click-soft    # «Modern technology select», tiny clean tick: the CTA button on «clic»
rm -rf "$SFX"

echo "stock clips (Mixkit Stock Video Free License): short extracts of the full files, cropped and graded by prep_media.py"
# source id:resolution:from s:length s
for e in 39781:2160:9.05:3.66 995:2160:14.6:3.17 41229:2160:2.0:4.5 42730:2160:12.2:3.9 4602:2160:0.9:5.4 4844:2160:0.0:6.0 261:2160:2.8:5.2; do
  IFS=: read -r id r ss t <<<"$e"; [ -s "$RAW/stock/mixkit-$id.mp4" ] && continue
  curl -sS -L --fail --retry 3 -o "$RAW/stock/full-$id.mp4" "https://assets.mixkit.co/videos/$id/$id-$r.mp4"
  ffmpeg -v error -y -ss "$ss" -i "$RAW/stock/full-$id.mp4" -t "$t" -an -vf setpts=PTS-STARTPTS -fps_mode passthrough -pix_fmt yuv420p -c:v libx264 -crf 15 -preset veryfast "$RAW/stock/mixkit-$id.mp4"
  rm -f "$RAW/stock/full-$id.mp4"
done
# 101720 (native vertical) has no public file address: its page has the download button (1080p)
[ -s "$RAW/stock/mixkit-101720.mp4" ] || { [ -s "$RAW/stock/101720-full.mp4" ] \
  && ffmpeg -v error -y -ss 4.5 -i "$RAW/stock/101720-full.mp4" -t 5.0 -an -vf setpts=PTS-STARTPTS -fps_mode passthrough -pix_fmt yuv420p -c:v libx264 -crf 15 -preset veryfast "$RAW/stock/mixkit-101720.mp4"; } \
  || { echo "download https://mixkit.co/free-stock-video/couple-dropping-onto-couch-101720/ (1080p) to $PWD/$RAW/stock/101720-full.mp4 and run this again"; exit 1; }

echo "three clips made from the above: the video call without the app's badge, the bread without the handwriting on its boards, and a real lesson of the academy on the tablet"
[ -s "$RAW/stock/call-clean.mp4" ] || python3 tools/make_call_clean.py "$RAW/stock/mixkit-39781.mp4" "$RAW/stock/call-clean.mp4"
[ -s "$RAW/stock/bread-clean.mp4" ] || python3 tools/make_bread_clean.py "$RAW/stock/mixkit-995.mp4" "$RAW/stock/bread-clean.mp4"
LESSON="../clases/.raw/out/Modulo 7 - Leccion 5.mp4"          # the finished lesson (video/clases); not in git either
[ -s "$RAW/stock/lesson-tablet.mp4" ] || { [ -s "$LESSON" ] && python3 tools/make_lesson_tablet.py "$RAW/stock/mixkit-4602.mp4" "$LESSON" "$RAW/stock/lesson-tablet.mp4"; } \
  || { echo "missing $LESSON (render it in video/clases)"; exit 1; }

echo "take.mp4 (zero-based, voice levelled and cleaned, −16 LUFS; one file for the two ads) and the stock clips → assets/"
python3 tools/prep_media.py

echo "done. Then: bash tools/build.sh  → renders/nawar-ad7-v2.mp4"
