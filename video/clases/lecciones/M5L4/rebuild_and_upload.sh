#!/bin/bash
# Rebuild «Modulo 5 - Leccion 4.mp4» from scratch in a fresh container (the approved version: slides + camera slot,
# no full-camera shots, no music) and upload it to Bunny Stream (library 675650, collection «Modulo 5»).
#   cd video/clases && bash lecciones/M5L4/rebuild_and_upload.sh        (~45–60 min, mostly the interpolation)
# Needs: the Bunny key as a Network secret (host video.bunnycdn.com, header AccessKey, no prefix) — checked first.
set -euo pipefail
cd "$(dirname "$0")/../.."                       # video/clases
LIB=675650; COLL=46b0bbd2-c8e9-47a1-badd-235d7cfb6ac5; TITLE="Modulo 5 - Leccion 4"
B=.raw/m5l4-bruto; mkdir -p $B .raw/out

# 0) the Bunny key works?
c=$(curl -s -o /dev/null -w "%{http_code}" -H "AccessKey: proxy" "https://video.bunnycdn.com/library/$LIB/collections/$COLL?includeThumbnails=false")
[ "$c" = 200 ] || { echo "Bunny responde $c: revisar el secreto (host video.bunnycdn.com, encabezado AccessKey, sin prefijo, API Key de la biblioteca)"; exit 1; }

# 1) the raw (Drive «Les 4 (min. 11.11)»; lesson 4 starts at ~11:11)
[ -s $B/les4.mp4 ] || curl -sS -L --fail --retry 3 -o $B/les4.mp4 \
  "https://drive.usercontent.google.com/download?id=1Ae2hImOSTqpYwNrW9KQvJ_7hYmjwZWU5&export=download&confirm=t"

# 2) motion-interpolate raw 672 s → end to a real 30 fps (the camera delivered ~12 unique fps), 4 chunks of 186 s
if [ ! -s $B/les4_30fps.mp4 ]; then
  for i in 0 1 2 3; do
    T=186; [ $i -eq 3 ] && T=185.6
    ffmpeg -v error -y -ss $((672 + i * 186)) -t $T -i $B/les4.mp4 -an -vf "scale=1280:720:flags=lanczos,mpdecimate=hi=64*6:lo=64*3:frac=0.5,minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,setpts=N/30/TB" \
      -r 30 -c:v libx264 -crf 15 -preset fast -pix_fmt yuv420p $B/part$i.mp4 &
  done; wait
  # every chunk to exactly 5580 frames so the joins stay on the raw's timeline
  ffmpeg -v error -y -i $B/part0.mp4 -i $B/part1.mp4 -i $B/part2.mp4 -i $B/part3.mp4 -filter_complex \
    "[0:v]tpad=stop=8:stop_mode=clone,trim=end_frame=5580,setpts=PTS-STARTPTS[a];[1:v]tpad=stop=8:stop_mode=clone,trim=end_frame=5580,setpts=PTS-STARTPTS[b];[2:v]tpad=stop=8:stop_mode=clone,trim=end_frame=5580,setpts=PTS-STARTPTS[c];[3:v]setpts=PTS-STARTPTS[d];[a][b][c][d]concat=n=4:v=1:a=0[v]" \
    -map "[v]" -r 30 -c:v libx264 -crf 15 -preset fast -pix_fmt yuv420p $B/les4_30fps.mp4
fi

# 3) the synced source: picture from raw 672.0, voice from raw 671.64 (0.36 s later than the raw → matches the lips)
[ -s $B/les4_sync.mp4 ] || ffmpeg -v error -y -i $B/les4_30fps.mp4 -ss 671.64 -i $B/les4.mp4 \
  -filter_complex "[0:v]tpad=stop_mode=clone:stop_duration=0.6[v]" -map "[v]" -map 1:a \
  -c:v libx264 -crf 15 -preset fast -pix_fmt yuv420p -r 30 -c:a aac -b:a 256k $B/les4_sync.mp4

# 4) the slides (final deck approved by Rida) with the highlight states
node tools/render_deck.mjs "lecciones/M5L4/Modulo 5 - Leccion 4 - Bijvoeglijke naamwoorden.html" .raw/render-m5l4 --highlights

# 5) the video (lecciones/M5L4/plan.json is committed) and a quick check
python3 tools/lesson_video.py lecciones/M5L4/plan.json
OUT=".raw/out/$TITLE.mp4"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT"      # expected ≈ 689.5 s
ffmpeg -nostats -i "$OUT" -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak):"   # ≈ −19 LUFS

# 6) upload
python3 tools/bunny_upload.py "$OUT" --library $LIB --collection-id $COLL --title "$TITLE"
