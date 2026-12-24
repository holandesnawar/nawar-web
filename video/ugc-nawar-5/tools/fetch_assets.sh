#!/usr/bin/env bash
# Rebuild every heavy asset of UGC ad #5 («La vida que viniste a buscar», two cuts: hook A and hook C), so the repo only
# carries sources. Run from anywhere:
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

echo "music candidates (Mixkit Stock Music Free License), all solo piano / soft score, no vocals, no drums"
mk() { curl -sS -L --fail --retry 3 -o "$RAW/music/mixkit-$1-$2.mp3" "https://assets.mixkit.co/music/$1/$1.mp3"; echo "  got $1 $2"; }
mk 952  dreaming-of-you   # PICK. Michael Ramir C., «Dreaming of You», film score, G major, 2:28. Soft piano; sections:
                          #   0–18.2 s intro (≈ −30 LUFS-S), 18.2–56 fuller (−24), 56–61.5 thins to a breath, 61.6–100.6
                          #   calm (−28), 100.6–139 lifts again (−24), fade 140–148. For a ~60 s ad start it at 61.6 s:
                          #   the lift lands at ad ≈ 39 s («Y te mereces…» / «La vida que viniste a buscar…»).
mk 1081 well-be-okay      # ALT 1. Michael Ramir C., «We'll Be Okay», film score, D major, 70 BPM, 1:44. The softest:
                          #   sparse piano, steady (−24 LUFS master), thinner 40–50 s, small lift 88.4–95 s, ends 1:43.
mk 955  i-believe-2       # ALT 2. Michael Ramir C., «I Believe 2», film score, D major, 1:44. Piano, starts at 5 s,
                          #   steady −24…−25 from 10 s, a touch fuller from 29 s, thins after 80 s.
mk 587  discover          # spare. Eugenio Mininni, «Discover», orchestral pop, F major: strings/pads, 32 s swelling intro,
                          #   full from 32 s (more cinematic: risk of the «TV ad» feel the client dislikes).
mk 599  possible-dreams   # spare. Eugenio Mininni, «Possible Dreams», classical piano, C major: sparse 0–23 s, then a
                          #   ~10 dB jump to full (too sudden for a bed unless cut after it).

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
rm -rf "$SFX"

echo "the NEW logo (brand/logo-1) → assets/img/*.png (trimmed) + assets/img/svg/"
python3 tools/brand_logos.py

echo "stock clips (Mixkit Stock Video Free License) used by the two cuts (spares: .raw/stock/chosen.json)"
mkdir -p "$RAW/stock"
for s in 4725:2160 39767:1080 1436:2160 8717:2160 42666:2160 12137:2160 41875:2160; do id=${s%%:*}; r=${s##*:}
  [ -s "$RAW/stock/mixkit-$id.mp4" ] || curl -sS -L --fail --retry 3 -o "$RAW/stock/mixkit-$id.mp4" "https://assets.mixkit.co/videos/$id/$id-$r.mp4"
done

echo "take.mp4 (zero-based, voice cleaned, −16 LUFS) + the 9:16 stock clips → assets/video/"
python3 tools/prep_media.py

echo "done. Then, for each video:"
echo "  VARIANT=1 python3 tools/edit.py && python3 tools/build_audio.py && python3 tools/gen.py && npx --yes hyperframes@0.8.139 check"
echo "  npx --yes hyperframes@0.8.139 render . --quality high --frames-cache-dir off -o renders/nawar-ad5-v1-video1.raw.mp4"
echo "  python3 tools/master.py renders/nawar-ad5-v1-video1.raw.mp4 renders/nawar-ad5-v1-video1.mp4"
