#!/usr/bin/env python3
"""Upload a finished lesson to Bunny Stream (no download / re-upload by hand).
  python3 tools/bunny_upload.py VIDEO.mp4 --library ID [--title "Modulo 5 - Leccion 4"] [--collection "Modulo 5" | --collection-id GUID]
                                [--replace] [--no-wait] [--thumbnail auto|IMG.jpg]
  python3 tools/bunny_upload.py --set-thumbnail IMG.jpg --library ID --video GUID
The API key is NOT read here: the session's proxy adds the `AccessKey` header to every request to video.bunny.net
(environment → Network secrets). The library ID can also come from $BUNNY_LIBRARY_ID.
Steps: find/create the collection → if a video with the same title exists, stop (or delete it with --replace) →
create the video → upload the file with one PUT (streamed from disk) → wait until Bunny has encoded it
(status 4) → set the thumbnail (auto: the cover frame where the teacher smiles, tools/cover_thumbnail.py)
→ print the embed URL as JSON."""
import json, os, subprocess, sys, time, urllib.error, urllib.parse, urllib.request

API = "https://video.bunnycdn.com"
STATUS = {0: "created", 1: "uploaded", 2: "processing", 3: "transcoding", 4: "finished", 5: "error", 6: "upload failed",
          7: "jit segmenting", 8: "jit playlists created"}


def arg(name, default=None):
    a = sys.argv
    return a[a.index(name) + 1] if name in a else default


def call(method, path, body=None, data=None, headers=None, timeout=60):
    h = {"Accept": "application/json", "AccessKey": "proxy"}       # the proxy replaces the placeholder with the real key
    h.update(headers or {})
    if body is not None:
        data = json.dumps(body).encode()
        h["Content-Type"] = "application/json"
    req = urllib.request.Request(API + path, data=data, method=method, headers=h)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            raw = r.read()
    except urllib.error.HTTPError as e:
        sys.exit(f"Bunny {method} {path} → HTTP {e.code}: {e.read()[:500].decode(errors='replace')}")
    return json.loads(raw) if raw.strip() else {}


class FileBody:
    """streams the file to urllib in 8 MB chunks, printing progress (no 700 MB in memory)"""
    def __init__(self, path):
        self.f, self.size, self.sent, self.last = open(path, "rb"), os.path.getsize(path), 0, 0

    def __len__(self):
        return self.size

    def __iter__(self):
        while True:
            b = self.f.read(8 << 20)
            if not b:
                return
            self.sent += len(b)
            pct = self.sent * 100 // self.size
            if pct >= self.last + 10:
                self.last = pct - pct % 10
                print(f"  subido {pct}%", file=sys.stderr)
            yield b


def set_thumbnail(lib, guid, img):
    with open(img, "rb") as f:
        res = call("POST", f"/library/{urllib.parse.quote(lib)}/videos/{guid}/thumbnail", data=f.read(),
                   headers={"Content-Type": "image/jpeg"})
    if res and res.get("success") is False:
        sys.exit(f"la miniatura falló: {res}")
    print(f"miniatura puesta: {img}", file=sys.stderr)


def main():
    lib = arg("--library", os.environ.get("BUNNY_LIBRARY_ID"))
    if "--set-thumbnail" in sys.argv:
        return set_thumbnail(lib, arg("--video"), arg("--set-thumbnail"))
    video = sys.argv[1]
    if not lib:
        sys.exit("falta --library ID (o BUNNY_LIBRARY_ID)")
    title = arg("--title", os.path.splitext(os.path.basename(video))[0])
    coll_name = arg("--collection")
    L = f"/library/{urllib.parse.quote(lib)}"

    coll = arg("--collection-id")
    if coll:
        coll_name = call("GET", f"{L}/collections/{coll}?includeThumbnails=false").get("name", coll)
    elif coll_name:
        found = call("GET", f"{L}/collections?" + urllib.parse.urlencode({"page": 1, "itemsPerPage": 100, "search": coll_name}))
        coll = next((c["guid"] for c in found.get("items", []) if c.get("name") == coll_name), None)
        if not coll:
            coll = call("POST", f"{L}/collections", {"name": coll_name})["guid"]
            print(f"colección creada: {coll_name}", file=sys.stderr)

    q = {"page": 1, "itemsPerPage": 100, "search": title}
    if coll:
        q["collection"] = coll
    same = [v for v in call("GET", f"{L}/videos?" + urllib.parse.urlencode(q)).get("items", []) if v.get("title") == title]
    if same and "--replace" not in sys.argv:
        sys.exit(f"ya existe «{title}» en Bunny ({same[0]['guid']}); usa --replace para sustituirlo")
    for v in same:
        call("DELETE", f"{L}/videos/{v['guid']}")
        print(f"borrado el anterior: {v['guid']}", file=sys.stderr)

    body = {"title": title}
    if coll:
        body["collectionId"] = coll
    guid = call("POST", f"{L}/videos", body)["guid"]
    print(f"vídeo creado: {guid}; subiendo {os.path.getsize(video) / 1e6:.0f} MB…", file=sys.stderr)
    fb = FileBody(video)
    res = call("PUT", f"{L}/videos/{guid}", data=fb, headers={"Content-Type": "application/octet-stream",
                                                                 "Content-Length": str(fb.size)}, timeout=3600)
    if res and res.get("success") is False:
        sys.exit(f"la subida falló: {res}")

    st = None
    if "--no-wait" not in sys.argv:
        for _ in range(240):                                  # up to ~40 min
            v = call("GET", f"{L}/videos/{guid}")
            st = v.get("status")
            print(f"  Bunny: {STATUS.get(st, st)} {v.get('encodeProgress', 0)}%", file=sys.stderr)
            if st in (4, 5, 6) or (st in (7, 8) and v.get("encodeProgress", 0) >= 100):
                break
            time.sleep(10)
        if st in (5, 6):
            sys.exit(f"Bunny no pudo procesar el vídeo (estado {STATUS[st]}): {v.get('transcodingMessages')}")
    thumb = arg("--thumbnail")
    if thumb == "auto":
        thumb = os.path.splitext(video)[0] + " (miniatura).jpg"
        subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "cover_thumbnail.py"), video, thumb], check=True)
    if thumb:
        set_thumbnail(lib, guid, thumb)
    print(json.dumps({"guid": guid, "title": title, "collection": coll_name, "status": STATUS.get(st, st),
                      "embed": f"https://iframe.mediadelivery.net/embed/{lib}/{guid}"}, ensure_ascii=False))


if __name__ == "__main__":
    main()
