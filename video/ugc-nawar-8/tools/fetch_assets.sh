#!/usr/bin/env bash
# Rebuild every heavy asset of UGC ad #8 («No es para mí»), so the repo only carries sources. Run from anywhere:
#   bash tools/fetch_assets.sh
# Needs: curl, npm, ffmpeg, python3 (numpy, opencv-python, soundfile). Everything heavy lands in .raw/ and assets/ (both git-ignored).
# Kept in the repo: tools/align/scribe_test2.json (the ElevenLabs Scribe words of the take, so it is not transcribed again).
set -euo pipefail
cd "$(dirname "$0")/.."
RAW=.raw && mkdir -p "$RAW/music" "$RAW/stock" assets/fonts assets/vendor assets/sfx assets/img assets/audio assets/video

echo "the take: test2.mp4 — 1080×1920, 30 fps, 118.2 s; video starts at 0.066 s, audio at 0 (the client's file; same in ugc-nawar-7)"
[ -s "$RAW/test2.mp4" ] || { [ -s ../ugc-nawar-7/.raw/test2.mp4 ] && ln ../ugc-nawar-7/.raw/test2.mp4 "$RAW/test2.mp4"; } \
  || { echo "put the client's recording «test2» in $PWD/$RAW/test2.mp4 and run this again"; exit 1; }
[ -s "$RAW/test2.scribe.json" ] || cp tools/align/scribe_test2.json "$RAW/test2.scribe.json"

echo "music (Mixkit Stock Music Free License)"
for m in 1030:i-believe-in-us 1087:a-special-feeling; do id=${m%%:*}; f="$RAW/music/mixkit-$id-${m#*:}.mp3"
  [ -s "$f" ] || curl -sS -L --fail --retry 3 -o "$f" "https://assets.mixkit.co/music/$id/$id.mp3"; done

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
for e in 42264:2160:0:2.42 31218:2160:0.4:4.21 4531:2160:9:4.2 4517:2160:6:4.6 12119:2160:0:4.63 12118:2160:2.2:3.21 12169:2160:2.8:4.42; do
  IFS=: read -r id r ss t <<<"$e"; [ -s "$RAW/stock/mixkit-$id.mp4" ] && continue
  curl -sS -L --fail --retry 3 -o "$RAW/stock/full-$id.mp4" "https://assets.mixkit.co/videos/$id/$id-$r.mp4"
  ffmpeg -v error -y -ss "$ss" -t "$t" -i "$RAW/stock/full-$id.mp4" -an -c:v libx264 -crf 14 -preset medium "$RAW/stock/mixkit-$id.mp4"
  rm -f "$RAW/stock/full-$id.mp4"
done

echo "two teachers of the academy: a few seconds of the recordings of their own lessons (../clases/.raw, only on the editing machine; read, never changed)"
teacher() { [ -s "$RAW/stock/teacher-$1.mp4" ] || ffmpeg -v error -y -ss "$3" -t "$4" -i "../clases/.raw/$2" -an -c:v libx264 -crf 12 "$RAW/stock/teacher-$1.mp4"; }
teacher m5l5 m5l5-bruto/les5.mp4 835.8 4
teacher m6l4 m6l4-bruto/les4.mp4 521.6 2.6

echo "take.mp4 (zero-based, voice levelled and cleaned, −16 LUFS; one file for the two ads) and the stock clips → assets/"
python3 tools/prep_media.py

echo "done. Then: bash tools/build.sh  → renders/nawar-ad8-v2.mp4"
