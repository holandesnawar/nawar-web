#!/usr/bin/env python3
"""Change the music of a finished render without rendering again: the picture is copied, the sound is voice + effects (a render
made once with a silent bed) plus a new bed, then the usual master.

    python3 tools/swap_music.py renders/x.mp4 voice-and-effects.wav music-bed.wav renders/y.mp4
"""
import os, subprocess, sys

video, stem, bed, dst = sys.argv[1:5]
tmp = dst[:-4] + ".mix.mov"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-i", stem, "-i", bed, "-filter_complex",
                "[1:a][2:a]amix=inputs=2:duration=longest:normalize=0[a]", "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "pcm_f32le", tmp], check=True)
subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "master.py"), tmp, dst], check=True)
os.remove(tmp)
