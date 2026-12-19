#!/usr/bin/env python3
"""Wrap a lesson deck (one <section> 1920×1080 per slide) into an editable artifact page, and get the deck back:
  python3 -I tools/deck_editor.py wrap DECK.html TEMPLATE.html OUT.html "Title"
  python3 -I tools/deck_editor.py unwrap PAGE.html ORIGINAL_DECK.html OUT_DECK.html
wrap: each <section> goes into <div class="slide"> with a label line; the page lets Rida edit text / photos and saves itself.
unwrap: takes the <section>s of the saved page and puts them back into the original deck's document (same head)."""
import html, re, sys

def sections(s):
    return re.findall(r"<section\b[\s\S]*?</section>", s)

def wrap(deck, tpl, out, title):
    s = open(deck, encoding="utf-8").read()
    parts = []
    for i, sec in enumerate(sections(s), 1):
        lab = re.search(r'data-label="([^"]*)"', sec)
        parts.append(f'<div class="slide">{sec}</div><p class="lab"><b>{i:02d}</b>{html.escape(html.unescape(lab.group(1))) if lab else ""}</p>')
    t = open(tpl, encoding="utf-8").read().replace("__TITLE__", html.escape(title)).replace("__DECK__", "\n".join(parts))
    open(out, "w", encoding="utf-8").write(t)
    print(f"{len(parts)} slides → {out}")

def unwrap(page, orig, out):
    p = open(page, encoding="utf-8").read(); o = open(orig, encoding="utf-8").read()
    secs = sections(p)
    a = o.find("<section"); b = o.rfind("</section>") + len("</section>")
    open(out, "w", encoding="utf-8").write(o[:a] + "\n\n".join(secs) + o[b:])
    print(f"{len(secs)} slides → {out}")

if __name__ == "__main__":
    {"wrap": lambda: wrap(*sys.argv[2:6]), "unwrap": lambda: unwrap(*sys.argv[2:5])}[sys.argv[1]]()
