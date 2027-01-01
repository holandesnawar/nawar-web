#!/bin/bash
# verify_out.sh OUT.mp4 RAW_SCRIBE.json PLAN.json WORKDIR
# Loudness / true peak, black frames, contact sheets (one frame every 8 s) and a Scribe transcript of the output diffed
# against the words the plan keeps from the raw transcript.
set -e
V="$1"; RS="$2"; PLAN="$3"; W="$4"; mkdir -p "$W"
T=$(dirname "$0")
ffmpeg -nostdin -nostats -i "$V" -af ebur128=peak=true -f null - 2>&1 | grep -A12 "Summary" | grep -E "I:|Peak:" | tr -s ' ' | tr '\n' ' '; echo
echo -n "black frames: "; ffmpeg -nostdin -nostats -i "$V" -an -vf "blackdetect=d=0.02:pix_th=0.06" -f null - 2>&1 | grep -c black_start || true
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V")
ffmpeg -nostdin -loglevel error -y -i "$V" -vf "fps=1/8,scale=384:-2,drawtext=text='%{pts\:hms}':x=6:y=6:fontsize=18:fontcolor=yellow:box=1:boxcolor=black@0.6,tile=6x5" "$W/sheet-%02d.jpg"
ffmpeg -nostdin -loglevel error -y -i "$V" -vn -ac 1 -ar 22050 -b:a 64k "$W/out.mp3"
curl -sS https://api.elevenlabs.io/v1/speech-to-text -H "xi-api-key: proxy" -F model_id=scribe_v1 -F timestamps_granularity=word -F diarize=false -F file=@"$W/out.mp3" -o "$W/out.scribe.json"
python3 -I - "$RS" "$PLAN" "$W/out.scribe.json" <<'PY'
import json, re, sys, difflib
rs, plan, os_ = (json.load(open(p)) for p in sys.argv[1:4])
keep = plan['keep']; norm = lambda t: re.sub(r'[^\wäëïöüéáíóúñ]', '', t.lower())
def kept(w):
    m = (w['start'] + w['end']) / 2
    return any(a <= m <= b for a, b in keep)
A = [norm(w['text']) for w in rs['words'] if w.get('type') == 'word' and kept(w)]
B = [norm(w['text']) for w in os_['words'] if w.get('type') == 'word']
A = [x for x in A if x]; B = [x for x in B if x]
sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
print(f'words kept by plan {len(A)}, words in output {len(B)}, match ratio {sm.ratio():.3f}')
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op != 'equal' and (i2 - i1 + j2 - j1) > 2:
        print(f'  {op}: plan «{" ".join(A[i1:i2])[:120]}» / out «{" ".join(B[j1:j2])[:120]}»')
PY
echo "duration $DUR"
