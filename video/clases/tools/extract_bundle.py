#!/usr/bin/env python3
"""Extract the slide pages of a Claude Design «bundled» HTML export (one packed page per slide, gzip+base64 in
__bundler/manifest, order in __bundler/page_order) to DIR/page-NN.html, for tools/unbundle_design.mjs.
  python3 -I tools/extract_bundle.py BUNDLE.html DIR"""
import base64, gzip, json, os, re, sys
s = open(sys.argv[1], encoding="utf-8").read(); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
man = json.loads(re.search(r'<script type="__bundler/manifest">([\s\S]*?)</script>', s).group(1))
order = json.loads(re.search(r'<script type="__bundler/page_order">([\s\S]*?)</script>', s).group(1))
for i, k in enumerate(order, 1):
    v = man[k]; b = base64.b64decode(v["data"])
    if str(v.get("compressed")).lower() == "true": b = gzip.decompress(b)
    open(os.path.join(out, f"page-{i:02d}.html"), "wb").write(b)
print(f"{len(order)} pages → {out}")
