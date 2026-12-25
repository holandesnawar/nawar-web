#!/usr/bin/env python3
"""Final audio master of a render: integrated −14 LUFS, true peak ≤ −1 dBTP (two-pass loudnorm, linear), picture copied.

    python3 tools/master.py renders/nawar-ad5-v1-video1.raw.mp4 renders/nawar-ad5-v1-video1.mp4
"""
import json, subprocess, sys

src, dst = sys.argv[1], sys.argv[2]
TGT = "I=-14:TP=-1.5:LRA=11"
m = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", src, "-vn", "-af", f"loudnorm={TGT}:print_format=json", "-f", "null", "-"],
                   capture_output=True, text=True).stderr
j = json.loads(m[m.rindex("{"):m.rindex("}") + 1])
ln = (f"loudnorm={TGT}:linear=true:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:"
      f"measured_thresh={j['input_thresh']}:offset={j['target_offset']}")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-map", "0:v", "-map", "0:a", "-c:v", "copy", "-af", ln + ",alimiter=limit=0.80:attack=2:release=40:level=0,aresample=48000",
                "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-movflags", "+faststart", dst], check=True)
print(f"in {j['input_i']} LUFS / {j['input_tp']} dBTP → {dst}")
