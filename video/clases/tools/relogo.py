#!/usr/bin/env python3
"""Swap the old Nawar logo (top right corner of every slide) for the new one in a FINISHED lesson, without the project.
  python3 tools/relogo.py IN.mp4 OUT.mp4 [--from S --to S] [--dry]
The logo never moves and what is behind it is always smooth (the blue gradient or white), so for every frame: fit the
background from the pixels around the logo, check that the old logo is there (the teacher full screen has none: the frame is
not touched), paint the background over it and set the new logo on top, in its version for dark or light grounds. Only the
pixels of the two logos change; the sound is copied. Read and written as BT.709 whatever the file says: our own finals carry no
colour tag, ffmpeg would read them as BT.601 and the patch would come out a shade darker than the blue around it. Prints how many frames carried the logo and any frame in doubt."""
import json, os, subprocess, sys
import numpy as np
from PIL import Image
from scipy.ndimage import distance_transform_edt, label

HERE = os.path.dirname(os.path.abspath(__file__))
BRAND = os.path.join(HERE, "..", "assets", "logo-nuevo", "nawar-{}.png")      # the brand's own PNG/SVG «corto» cut the tip of the tulip
X, Y, W, H = 1680, 24, 220, 104               # the corner that is read (1920×1080)
BX0, BY0, BX1, BY1 = 54, 22, 178, 78          # the old logo inside it, with 4 px to spare
RIGHT, MID, LOGO_H = 1852, 75, 47             # the new logo: same right edge as the old one, letters on its middle line
PAD = 40                                      # it is wider than the old one: room at the left of the corner, only for its own pixels


def arg(n, d=None):
    return sys.argv[sys.argv.index(n) + 1] if n in sys.argv else d


def new_logo(kind):
    im = Image.open(BRAND.format(kind)).convert("RGBA"); im = im.crop(im.getbbox())
    w = round(im.width * LOGO_H / im.height); im = im.resize((w, LOGO_H), Image.LANCZOS)
    at = (RIGHT - X + PAD - w, MID - Y - LOGO_H // 2); assert at[0] > 4 and at[1] > 4 and at[1] + LOGO_H < H - 4, f"the logo does not fit: {at}"
    c = Image.new("RGBA", (W + PAD, H)); c.paste(im, at); return np.asarray(c).astype(np.float32)


def main():
    src, dst = sys.argv[1:3]; dry = "--dry" in sys.argv
    cut = (["-ss", arg("--from")] if arg("--from") else []) + (["-t", str(float(arg("--to")) - float(arg("--from", 0)))] if arg("--to") else [])
    p = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height,r_frame_rate", "-of", "json", src],
                                  capture_output=True, text=True).stdout)["streams"][0]
    assert (p["width"], p["height"]) == (1920, 1080), p
    fps = p["r_frame_rate"]
    rd = subprocess.Popen(["ffmpeg", "-v", "error", *cut, "-i", src, "-an", "-vf", f"fps={fps},crop={W}:{H}:{X}:{Y},scale=in_color_matrix=bt709:in_range=tv:flags=accurate_rnd+full_chroma_int,format=rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    wr = None if dry else subprocess.Popen(
        ["ffmpeg", "-v", "error", "-y", *cut, "-i", src, "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W + PAD}x{H}", "-r", fps, "-i", "-", "-filter_complex",
         f"[0:v]fps={fps}[a];[1:v]scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuva444p[b];[a][b]overlay={X - PAD}:{Y}:format=yuv420:eof_action=pass,format=yuv420p[v]", "-map", "[v]", "-map", "0:a", "-c:v", "libx264",
         "-preset", "medium", "-crf", "17", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "copy" if not cut else "aac", "-movflags", "+faststart", dst], stdin=subprocess.PIPE)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); u, v = xx / W - .5, yy / H - .5
    A = np.stack([np.ones_like(u), u, v, u * u, u * v, v * v], -1)
    ring = np.ones((H, W), bool); ring[BY0:BY1, BX0:BX1] = False
    pinv = np.linalg.pinv(A[ring]); box = np.zeros((H, W), bool); box[BY0:BY1, BX0:BX1] = True
    d = np.maximum(np.maximum(BX0 - xx, xx - (BX1 - 1)), np.maximum(BY0 - yy, yy - (BY1 - 1)))     # px outside the old logo's box
    patch = np.clip(1 - np.maximum(d, 0) / 14, 0, 1)                                             # its edge melts over 14 px
    logos = {k: new_logo(k) for k in ("oscuro", "claro")}
    n = hit = 0; doubt = []; last = None; out = None; seen = None; blank = np.zeros((H, W + PAD, 4), np.uint8).tobytes()
    while True:
        b = rd.stdout.read(W * H * 3)
        if len(b) < W * H * 3:
            break
        if b != last:                                        # most frames repeat the one before
            f = np.frombuffer(b, np.uint8).reshape(H, W, 3).astype(np.float32); last = b
        if seen is None or (f is not seen and ((q := np.abs(f - seen)).max() > 10 or q.mean() > .4)):       # or hardly differ from the last one worked out
            seen = f
            bg = A @ (pinv @ f[ring]); keep = ring; smooth_first = np.abs(f - bg)[ring].mean()
            for _ in range(8 if smooth_first >= 5 else 0):       # a long title reaches this corner: fit without its pixels
                keep = ring & (np.abs(f - bg).max(-1) < max(12, np.percentile(np.abs(f - bg).max(-1)[keep], 85)))
                bg = A @ (np.linalg.pinv(A[keep]) @ f[keep])
            if keep.sum() < .6 * ring.sum(): keep = ring
            # the logo is bigger or further right on some covers: what touches its box and is not background goes too
            lab, k = label(np.abs(f - bg).max(-1) > 10, np.ones((3, 3))); grown = box.copy()
            for i in set(np.unique(lab[BY0 - 2:BY1 + 2, BX0 - 2:BX1 + 2])) - {0}:
                yy0, xx0 = np.where(lab == i)
                if (~box)[yy0, xx0].any() and yy0.max() < H - 3 and xx0.min() > 3:
                    grown[max(0, yy0.min() - 3):yy0.max() + 4, max(0, xx0.min() - 3):xx0.max() + 4] = True
            if grown.sum() > box.sum():
                keep = keep & ~grown; bg = A @ (np.linalg.pinv(A[keep]) @ f[keep])
                pt = np.clip(1 - distance_transform_edt(~grown) / 14, 0, 1)
            else:
                pt = patch
            clear = ring & ~grown & (np.abs(f - bg).max(-1) > 12) if smooth_first >= 5 else np.zeros((H, W), bool)      # that title: never painted over
            smooth = np.abs(f - bg)[keep].mean(); inside = np.abs(f - bg)[box].mean()
            red = ((f[..., 0] > 120) & (f[..., 1] < 60) & (f[..., 2] < 70))[BY0:BY1, BX0:BX0 + 50].mean()     # the red «Na»
            state = "logo" if smooth < 5 and inside > 12 and red > .12 else ("doubt" if red > .05 or (smooth < 2 and inside > 4) else "none")
            if state == "logo":
                L0 = logos["claro" if bg.mean() > 128 else "oscuro"]; L = L0[:, PAD:]; a = L[..., 3:] / 255
                rgb = np.clip(bg, 0, 255) * (1 - a) + L[..., :3] * a
                al = np.where(L[..., 3] > 0, 255, np.where(clear, 0, 255 * pt))[..., None]
                out = np.concatenate([L0[:, :PAD], np.concatenate([rgb + .5, al], -1)], 1).clip(0, 255).astype(np.uint8).tobytes()
            else:
                out = blank
        hit += state == "logo"
        if state == "doubt": doubt.append(n)
        if wr: wr.stdin.write(out)
        n += 1
    if wr: wr.stdin.close(); wr.wait()
    print(json.dumps({"frames": n, "with_logo": hit, "in_doubt": len(doubt), "first_doubts": doubt[:20]}))


if __name__ == "__main__":
    main()
