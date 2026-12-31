#!/usr/bin/env python3
"""Create the video classes «N - Video | Title» of a module in the school, published, in order, with their Bunny video.
  python3 tools/escuela_crear.py LESSONS.json      {"module": 8, "lessons": {"1": ["Title", "bunny guid"], …}}
Skips a lesson whose «N - Video |» is already there, so it can be run again. Needs the school key with permission to create."""
import json, re, subprocess, sys
S, C = "https://app.holandesnawar.com/api/v1", "course_8a1d1fab-ffbb-44ef-8f21-04ef63676d6e"


def call(url, method="GET", body=None):
    a = ["curl", "-sS", "--max-time", "60", "-X", method, url, "-w", "\n%{http_code}"] + (["-H", "Content-Type: application/json", "--data-binary", "@-"] if body else [])
    t, code = subprocess.run(a, input=json.dumps(body) if body else None, capture_output=True, text=True).stdout.rsplit("\n", 1)
    if code != "200": sys.exit(f"{method} {url[len(S):][:70]} → {code} {t[:300]}")
    return json.loads(t)


def chapter():
    m = call(f"{S}/courses/{C}/meta?with_unpublished_activities=true")
    return next(c for c in m["chapters"] if re.match(rf"\s*MODULE {J['module']}\b", c["name"]))


J = json.load(open(sys.argv[1])); ch = chapter(); have = {m[1] for a in ch["activities"] if (m := re.match(r"\s*(\d+)\s*-\s*v[ií]deo\s*\|", a["name"], re.I))}
for n, (title, guid) in sorted(J["lessons"].items()):
    if n in have: print(n, "already there"); continue
    a = call(f"{S}/activities/external_video", "POST", {"name": f"{n} - Video | {title}", "uri": f"https://player.mediadelivery.net/play/675650/{guid}", "type": "bunny",
                                                        "chapter_id": ch["id"], "details": json.dumps({"startTime": 0, "autoplay": False, "muted": False})})
    call(f"{S}/activities/{a['activity_uuid']}", "PUT", {"published": True}); print(n, "created", a["name"], a["activity_uuid"], flush=True)
print("now in", ch["name"]); [print("  ", a["name"], a["published"], a["content"].get("uri")) for a in chapter()["activities"]]
