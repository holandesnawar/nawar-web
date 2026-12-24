#!/usr/bin/env bash
# Rebuild every heavy asset of UGC ad #6 («Te callas»), so the repo only carries sources. Run from anywhere:
#   bash tools/fetch_assets.sh
# Needs: curl, npm, ffmpeg, python3 (pillow, cairosvg). Everything heavy lands in .raw/ and assets/ (both git-ignored).
# Sources kept in the repo: brand/logo-1/ (the client's NEW logo kit, Dec 2026) and tools/align/scribe_test1.json (the
# ElevenLabs Scribe words of the take, so it does not have to be transcribed again).
set -euo pipefail
cd "$(dirname "$0")/.."
RAW=.raw && mkdir -p "$RAW/music" assets/fonts assets/vendor assets/sfx assets/img assets/audio assets/video

echo "the take (Drive, «2026-27 ADS»): test1.mp4 — 1080×1920, 30 fps, 117.5 s; video starts at 0.066 s, audio at 0"
[ -s "$RAW/test1.mp4" ] || curl -sS -L --fail --retry 3 -o "$RAW/test1.mp4" \
  "https://drive.usercontent.google.com/download?id=1GqYC6bGNAuma2Aso6DECDHQOt5msJfSa&export=download&confirm=t"
[ -s "$RAW/test1.scribe.json" ] || cp tools/align/scribe_test1.json "$RAW/test1.scribe.json"

echo "music (Mixkit Stock Music Free License): #834 «It's Love», Michael Ramir C. — tools/arrange_834.py fits it to the ad"
[ -s "$RAW/music/mixkit-834-its-love.mp3" ] || curl -sS -L --fail --retry 3 -o "$RAW/music/mixkit-834-its-love.mp3" "https://assets.mixkit.co/music/834/834.mp3"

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
sfx 1489 whoosh        # «Air woosh», 2.3 s, soft and dark (peak 0.72 s, centroid ≈ 190 Hz): section changes
sfx 168  whoosh-short  # «Fast air sweep transition», 0.9 s (peak 0.33 s): quick cuts, cards in/out
sfx 1471 whoosh-alt    # «Cinematic wind swoosh», 1.5 s (peak 0.44 s): a second soft whoosh so they do not repeat
sfx 1492 swoosh-rise   # «Cinematic whoosh fast transition», 1.3 s, rises to a stop at 1.08 s: into a punch-in
sfx 2608 zoom          # «Air zoom vacuum», 1.3 s, short airy suck (peak 0.45 s): the opening zoom
sfx 790  riser         # «Cinematic trailer riser», 2.6 s, low riser that peaks at its end: before the opening lands
sfx 3005 pop           # «Explainer video pops whoosh light pop», 0.2 s, warm (≈ 1 kHz): labels and icons popping in
sfx 3124 click-soft    # «Modern technology select», tiny clean tick: the CTA button press, small UI beats
sfx 2568 click         # «Cool interface click tone», 0.2 s: a brighter click
mkdir -p "$RAW/sfx"   # the chat sounds: tools/prep_media.py trims and softens them into typing / backspace / tick / send
for e in 1396:soft-typing-phone 2539:backspace-delete 1120:soft-tick 2925:bubble-send; do id=${e%%:*}
  curl -sS -L --fail --retry 3 -o "$RAW/sfx/mixkit-$id-${e##*:}.mp3" "https://assets.mixkit.co/active_storage/sfx/$id/$id-preview.mp3"
done
rm -rf "$SFX"

echo "the NEW logo (brand/logo-1) → assets/img/*.png (trimmed) + assets/img/svg/"
python3 tools/brand_logos.py

echo "stock clips (Mixkit Stock Video Free License): short extracts of the full files, cropped and graded by prep_media.py"
mkdir -p "$RAW/stock"
# clip:source id:resolution:from s:length s
for e in 4368:4368:1080:2:4 50036:50036:2160:3.6:3 42128:42128:2160:4.2:3 4511:4511:2160:3.8:2.27 4788:4788:2160:3.6:5 \
         4794a:4794:2160:0:3.6 305:305:2160:0:4.7 4794b:4794:2160:7.2:3.9 13763:13763:2160:7.5:3.4; do
  IFS=: read -r c id r ss t <<<"$e"; [ -s "$RAW/stock/mixkit-$c.mp4" ] && continue
  [ -s "$RAW/stock/full-$id.mp4" ] || curl -sS -L --fail --retry 3 -o "$RAW/stock/full-$id.mp4" "https://assets.mixkit.co/videos/$id/$id-$r.mp4"
  ffmpeg -v error -y -ss "$ss" -t "$t" -i "$RAW/stock/full-$id.mp4" -an -c:v libx264 -crf 14 -preset medium "$RAW/stock/mixkit-$c.mp4"
done
rm -f "$RAW"/stock/full-*.mp4

echo "take.mp4 (zero-based, voice cleaned, −16 LUFS), the chat sounds and the stock clips → assets/"
python3 tools/prep_media.py

echo "done. Then: bash tools/build.sh  → renders/nawar-ad6-v1.mp4"
