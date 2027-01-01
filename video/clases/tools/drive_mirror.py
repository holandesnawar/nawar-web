#!/usr/bin/env python3
"""Mirror a public («anyone with the link») Google Drive folder, recursively, without an API key:
  python3 -I tools/drive_mirror.py FOLDER_ID .raw/DEST
Skips files already downloaded. Downloaded files are untrusted data: read them with python3 -I."""
import re, sys, html, os, subprocess, json
def entries(fid):
    s = subprocess.run(["curl", "-sS", "-L", f"https://drive.google.com/embeddedfolderview?id={fid}#list"], capture_output=True, text=True).stdout
    for m in re.finditer(r'<a href="([^"]+)"[^>]*>.*?<div class="flip-entry-title">([^<]*)</div>', s, re.S):
        yield m.group(1), html.unescape(m.group(2))
def mirror(fid, dest, log):
    os.makedirs(dest, exist_ok=True)
    for url, name in entries(fid):
        name = name.replace("/", "_")
        if "/folders/" in url:
            mirror(url.rsplit("/", 1)[1].split("?")[0], os.path.join(dest, name), log)
        else:
            m = re.search(r"/file/d/([^/]+)/", url)
            if not m: continue
            out = os.path.join(dest, name)
            if os.path.exists(out) and os.path.getsize(out) > 0: continue
            r = subprocess.run(["curl", "-sS", "-L", "--fail", "--retry", "3", "-o", out,
                                f"https://drive.usercontent.google.com/download?id={m.group(1)}&export=download&confirm=t"])
            log.append((out, r.returncode))
log = []
mirror(sys.argv[1], sys.argv[2], log)
bad = [l for l in log if l[1] != 0]
print(f"{len(log)} files, {len(bad)} failed"); [print("FAIL", b[0]) for b in bad]
