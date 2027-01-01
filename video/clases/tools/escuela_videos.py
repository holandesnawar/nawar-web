#!/usr/bin/env python3
"""Put the «(logo completo)» videos of Bunny in their lessons in the school (LearnHouse), in place: same class, so nobody loses progress.
  python3 tools/escuela_videos.py BACKUP_DIR [M7L6 M5L1 …] [--dry]      (no ids: every lesson that has a finished new video)
Per lesson: the class «N - Video | …» of «MODULE M» → its Bunny guid → the new guid, only that text, everything else as it was. Before:
the new video has to be encoded and last what the one in the school lasts (±2 s). The class as it was goes to BACKUP_DIR/ID.json (first
time only) and the school keeps its own previous version too. After: read again and compared. Already changed → nothing. Never creates,
deletes or publishes. Keys: the network proxy puts them (school: Claves de acceso, courses + activities, read + update)."""
import json, os, re, subprocess, sys

SCHOOL, COURSE = "https://app.holandesnawar.com/api/v1", "course_8a1d1fab-ffbb-44ef-8f21-04ef63676d6e"
GUID = re.compile(r"mediadelivery\.net/(?:embed|play)/675650/([0-9a-fA-F-]{36})")


def call(url, method="GET", body=None, head=()):
    a = ["curl", "-sS", "--max-time", "60", "-X", method, url, "-w", "\n%{http_code}"]
    for h in head: a += ["-H", h]
    if body is not None: a += ["-H", "Content-Type: application/json", "--data-binary", "@-"]
    r = subprocess.run(a, input=None if body is None else json.dumps(body), capture_output=True, text=True).stdout
    t, code = r.rsplit("\n", 1)
    if code != "200": raise RuntimeError(f"{method} {url.split('/api/')[-1][:80]} → {code} {t[:300]}")
    return json.loads(t)


def main():
    dry = "--dry" in sys.argv; args = [a for a in sys.argv[1:] if a != "--dry"]; back, want = args[0], args[1:]; os.makedirs(back, exist_ok=True)
    vids, page = [], 1
    while True:
        d = call(f"https://video.bunnycdn.com/library/675650/videos?itemsPerPage=100&page={page}", head=["AccessKey: proxy"]); vids += d["items"]
        if page * 100 >= d["totalItems"]: break
        page += 1
    by = {v["guid"]: v for v in vids}; new = {}
    for v in vids:
        m = re.fullmatch(r"Modulo (\d) - Leccion (\d) \(logo completo\)", v["title"].strip())
        if m:
            k = f"M{m[1]}L{m[2]}"; assert k not in new, f"two new videos for {k}: pick one by hand"; new[k] = v
    course = call(f"{SCHOOL}/courses/{COURSE}/meta?with_unpublished_activities=true"); bad = 0
    for c in course["chapters"]:
        mod = re.match(r"\s*MODULE (\d+)\b", c["name"])
        for a in c["activities"]:
            les = re.match(r"\s*(\d+)\s*-\s*v[ií]deo\s*\|", a["name"], re.I)
            if not (mod and les): continue
            k = f"M{mod[1]}L{les[1]}"
            if k not in new or (want and k not in want): continue
            try:
                u = f"{SCHOOL}/activities/{a['activity_uuid']}"; was = call(u); n = new[k]; have = set(GUID.findall(json.dumps(was["content"])))
                if have == {n["guid"]}: print(k, "already", a["name"]); continue
                if len(have) != 1 or GUID.search(json.dumps(was.get("details"))): raise RuntimeError(f"not one video: {have}")
                old = have.pop()
                if n["status"] != 4: raise RuntimeError(f"new video not encoded yet (status {n['status']})")
                if old not in by or abs(by[old]["length"] - n["length"]) > 2: raise RuntimeError(f"lengths differ: {by.get(old, {}).get('length')} / {n['length']}")
                content = json.loads(json.dumps(was["content"]).replace(old, n["guid"]))
                if dry: print(k, "would change", a["name"], old, "→", n["guid"]); continue
                f = os.path.join(back, k + ".json")
                if not os.path.exists(f): json.dump(was, open(f, "w"), ensure_ascii=False, indent=1)
                call(u, "PUT", {"content": content}); now = call(u)
                diff = [x for x in was if x not in ("content", "update_date", "current_version", "last_modified_by_id", "last_modified_by_username") and was[x] != now.get(x)]
                if now["content"] != content or diff: raise RuntimeError(f"after the change something else differs: {diff or 'content'}")
                print(k, "OK", a["name"], old, "→", n["guid"], flush=True)
            except RuntimeError as e:
                bad += 1; print(k, "NO", a["name"], e, flush=True)
    sys.exit(1 if bad else 0)


main()
