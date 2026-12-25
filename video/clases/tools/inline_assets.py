#!/usr/bin/env python3
"""Make a single self-contained copy of a deck: every relative <img src="…"> is embedded as a data: URI, so the
file opens anywhere (Open Design, a browser, an email) without its assets/ folder.
  python3 tools/inline_assets.py DECK.html OUT.html"""
import base64, html, mimetypes, os, re, sys


def main():
    src, out = sys.argv[1], sys.argv[2]
    base = os.path.dirname(os.path.abspath(src))
    text = open(src, encoding="utf-8").read()

    def repl(m):
        url = html.unescape(m.group(2))
        if re.match(r"^(data:|https?:|//)", url):
            return m.group(0)
        path = os.path.normpath(os.path.join(base, url))
        if not os.path.isfile(path):
            print(f"missing: {url}", file=sys.stderr)
            return m.group(0)
        mime = mimetypes.guess_type(path)[0] or "application/octet-stream"
        data = base64.b64encode(open(path, "rb").read()).decode()
        return f'{m.group(1)}"data:{mime};base64,{data}"'

    text = re.sub(r'(<img\b[^>]*?\bsrc=)"([^"]+)"', repl, text)
    open(out, "w", encoding="utf-8").write(text)
    print(out, f"{os.path.getsize(out) / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
