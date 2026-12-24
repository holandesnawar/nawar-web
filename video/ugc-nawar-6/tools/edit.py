#!/usr/bin/env python3
"""Edit decision list → edit.json, for one of the two cuts of UGC ad #5 «La vida que viniste a buscar».

    VARIANT=1 python3 tools/edit.py      (or: python3 tools/edit.py 2)

One recording (.raw/test1.mp4 → assets/video/take.mp4, tools/prep_media.py), two ads: two hooks and two ways of saying the
body, the same ending.
  · VIDEO 1 = hook A «Si llevas años en Holanda y aún no te sientes en casa…» + body, way 1;
  · VIDEO 2 = hook C «Si en Holanda te callas más de lo que te gustaría…» + body, way 2;
  · ENDING (both) = «La vida que viniste a buscar existe, pero se habla en neerlandés.» + the CTA.
The cut points are tools/align/takes.json (a copy of .raw/takes.json: chosen and checked on the audio envelope, every
in/out on a frame boundary, pauses kept at her own pace — nothing is sped up or tightened here). Those times are on the
source's presentation timeline; take.mp4 starts both streams at the source's video start, so every time here is
`t − 0.066` (V0). Words: ElevenLabs Scribe (tools/align/scribe_test1.json), same shift.

While she talks to camera the picture is her; when she describes a situation it cuts to a stock clip full frame (her
voice goes on), and on «porque mientras exista alguien que te traduzca…» to the «pains» panel (INSERTS). The ending's
«La vida que viniste a buscar existe» is a stock clip too; on the CTA she stays full frame under the closing overlay (gen.py).
"""
import json, math, os, re, sys, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V0 = 0.066                  # source video start_time: take.mp4 time = source time − V0
FPS = 30
TAIL = 0.40                 # her last frame held this long under the closing overlay (≈0.75 s after her last word)
BEAT = 0.20                 # a short held beat between the punchline and the CTA (her last frame of «…neerlandés.», still,
                            # + room tone): end-vida must stop at 105.167 (then her hand goes to her hair) and «Si» starts
                            # 0.08 s into end-cta, so without it the pause would be ~0.1 s; with it, ~0.3 s, her own pace.
                            # (v1: 0.30 s, also the time the old shrink-to-frame card took; review v2 removed that card)
ROOM_TONE = (105.233, 105.400)   # source seconds right after end-vida: quiet (−44…−51 dB), looped under the beat
# per-segment trims on top of tools/align/takes.json (source seconds, frame boundaries)
SEG_ADJ = {
    "end-vida": {"from": 101.299},   # 0.10 s more air before «La vida…» (101.30–101.40 is quiet, after the 101.15 click);
                                     # the picture there is the stock clip, so it only lengthens the pause (review v1)
}

VARIANTS = {
    1: dict(name="Gancho A + forma 1", segs=["v1-hookA", "v1-llegaste", "v1-cuesta-colegio", "v1-arregla", "v1-mereces"],
            zoom_word="holanda",                     # the stop-scroll zoom lands on this word of the hook
            # the words set in CAPITALS (first occurrence of each phrase, in order; review v3: captions always white)
            caps=["en casa", "estabilidad", "trabajo duro", "te cuesta", "solo asientes", "callas", "no se arregla", "ingles", "nunca",
                  "tu quien", "escuchen"],
            inserts=[  # (id, src, from words, to words | None = the end of its shot)
                ("stock-arrive", "cuando llegaste tenias", "estabilidad para"),
                ("stock-family", "estabilidad para", "y mucho de"),
                ("stock-workhard", "gracias a ese", None),
                ("stock-school", "en el colegio", "y en el trabajo"),
                ("stock-meeting", "y en el trabajo", "pero te las"),
                ("pains", "alguien que te", "nunca te va"),   # «porque mientras exista» stays on her: 3.2 s panel
                ("stock-appt", "quien pregunte", "quien hable"),
            ]),
    2: dict(name="Gancho C + forma 2", segs=["v2-hookC", "v2-llegaste", "v2-afuera", "v2-colegio-arregla", "v2-mereces"],
            zoom_word="callas",
            caps=["te callas", "estabilidad", "futuro mejor", "gran esfuerzo", "desde afuera", "solo asientes", "callas", "no se arregla",
                  "ingles", "nunca", "tu el", "todo el mundo"],
            inserts=[
                ("stock-arrive", "cuando llegaste tenias", "estabilidad y"),   # she counts on her fingers next: on camera
                ("stock-workhard", "y mucho de", None),
                ("stock-school", "en el colegio", "y en el trabajo"),
                ("stock-meeting", "y en el trabajo", "pero te las"),   # «pero te las callas» on her: she zips her lips
                ("pains", "alguien que te", "nunca te va"),
                ("stock-appt", "el que agende", "el que hable"),
            ]),
}
ENDING = ["end-vida", "end-cta"]
END_INSERTS = [("stock-life", "la vida que", "pero se habla")]
END_CAPS = ["existe", "neerlandes", "clic"]


def norm(t):
    t = unicodedata.normalize("NFD", t.lower()); t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]", "", t)


def fl(k):
    """frame k → seconds, floored to 3 decimals: always at or a hair BEFORE the frame's time, never after it (a boundary written
    as 13.267 for frame 398 = 13.26667 used to switch one frame late, and not always on every layer at once)."""
    return (int(k) * 1000 // FPS) / 1000


def fr(t):
    return fl(round(t * FPS))


SNAP_HEAD, SNAP_TAIL = 0.30, 0.20   # a jump cut of the recording this close to the head / tail of a stretch of her moves its edge


def main():
    v = int((sys.argv[1] if len(sys.argv) > 1 else os.environ.get("VARIANT", "1")))
    cfg = VARIANTS[v]
    T = json.load(open(os.path.join(ROOT, "tools", "align", "takes.json")))
    segs = {s["id"]: dict(s, **SEG_ADJ.get(s["id"], {})) for k in ("video1", "video2", "ending") for s in T[k]["segments"]}
    SW = [w for w in json.load(open(os.path.join(ROOT, "tools", "align", "scribe_test1.json")))["words"] if w.get("type") == "word"]
    order = cfg["segs"] + ENDING
    shots, words, K, beat = [], [], 0, None        # K: the edit in whole frames
    for n, sid in enumerate(order):
        if sid == "end-cta" and BEAT > 0:
            pv = shots[-1]; bk = round(BEAT * FPS)
            beat = {"start": fl(K), "duration": round(fl(K + bk) - fl(K), 3), "frame": int(round(pv["media_end"] * FPS)) - 1,
                    "room": [round(ROOM_TONE[0] - V0, 3), round(ROOM_TONE[1] - V0, 3)]}
            K += bk
        s = segs[sid]; a, b = round(s["from"] - V0, 3), round(s["to"] - V0, 3); dk = round((b - a) * FPS)
        t = fl(K); d = round(fl(K + dk) - t, 3)
        shots.append({"n": n + 1, "id": sid, "start": t, "duration": d, "media_start": a, "media_end": b,
                      "ending": sid in ENDING})
        for w in SW:
            ws, we = w["start"] - V0, w["end"] - V0
            if a - 0.02 <= ws < b and not w["text"].endswith("--"):
                m = re.match(r"^([¿¡]?)(.*?)([.,:;?!]*)$", w["text"])
                words.append({"shot": n + 1, "text": m.group(1) + m.group(2), "punct": m.group(3),
                              "t": round(t + ws - a, 3), "end": round(t + min(we, b) - a, 3)})
        K += dk
    # a restart after a false start reads as a new sentence
    for i, w in enumerate(words):
        if i == 0 or words[i - 1]["punct"] in (".", "?", "!") or words[i - 1]["shot"] != w["shot"] and words[i - 1]["punct"]:
            w["text"] = w["text"][:1].upper() + w["text"][1:]
    clip_end = fl(K); total = fl(K + round(TAIL * FPS))
    bounds = [s["start"] for s in shots[1:]] + ([beat["start"]] if beat else [])
    for a, b, c in zip(words, words[1:], words[2:]):       # «te cambie al inglés»: ambiguous by ear (Scribe hears both «el»
        if (norm(a["text"]), norm(b["text"]), norm(c["text"])) == ("cambie", "el", "ingles"):   # and «al»); the script and
            b["text"] = "al"                               # the grammar say «al»
    nw = [norm(w["text"]) for w in words]

    def find(phrase, after=0.0):
        toks = [norm(x) for x in phrase.split()]
        for i in range(len(nw) - len(toks) + 1):
            if words[i]["t"] >= after - 1e-6 and nw[i:i + len(toks)] == toks:
                return i
        raise SystemExit(f"not found: {phrase}")

    def cut_before(i):
        """a cut just before word i: in the pause before it (never later than 0.10 s before its Scribe start), snapped to a
        frame; onto the boundary between shots if one is within 0.35 s before."""
        w = words[i]; prev_end = words[i - 1]["end"] if i else 0.0
        c = max(w["t"] - 0.12, min((prev_end + w["t"]) / 2, w["t"] - 0.10))
        near = [x for x in bounds if c - 0.35 <= x <= w["t"] + 0.02]
        return near[-1] if near else fr(c)

    inserts = []
    for iid, p0, p1 in cfg["inserts"] + END_INSERTS:
        after = inserts[-1]["start"] if inserts else 0.0
        i0 = find(p0, after); start = cut_before(i0)
        if p1:
            end = cut_before(find(p1, words[i0]["t"]))
        else:
            sh = next(s for s in shots if s["n"] == words[i0]["shot"]); end = round(sh["start"] + sh["duration"], 3)
        kind = "pains" if iid == "pains" else "stock"
        inserts.append({"id": iid, "kind": kind, "src": None if kind == "pains" else f"assets/video/{iid}.mp4",
                        "start": start, "duration": round(end - start, 3)})
    inserts.sort(key=lambda x: x["start"])
    for x, y in zip(inserts, inserts[1:]):
        assert x["start"] + x["duration"] <= y["start"] + 1e-6, (x, y)
    # the recording has jump cuts of its own (tools/align/take_cuts.json). One a few frames into a stretch of her used to
    # show those frames of the clip before and then jump (a «mini cut of the previous clip», e.g. 0:30 after the panel):
    #  · near the head of a stretch that follows an insert → the insert lasts until the jump cut;
    #  · near the head of a stretch that starts on a cut between her shots → those frames show the first frame after the
    #    jump cut, frozen (≤ 0.3 s, in her pause; `freeze`);
    #  · near the tail → the next insert starts on the jump cut (or the last frame before it is frozen);
    #  · anywhere else → gen.py changes her framing exactly on it (`jumps`), so it reads as one more cut.
    CUTS = json.load(open(os.path.join(ROOT, "tools", "align", "take_cuts.json")))["frames"]   # take frame numbers

    def girl_of(inserts):
        out, g = [], 0.0
        for ins in inserts:
            if ins["start"] > g + 1e-3:
                out.append({"start": round(g, 3), "end": ins["start"]})
            g = round(ins["start"] + ins["duration"], 3)
        out.append({"start": g, "end": total})
        return out

    def pieces(girl):
        """every stretch of her picture: (first frame, end frame, [(frame where jump cut c first shows, c)]). HyperFrames shows
        source frame floor(media_start·30) + (n − the shot's first frame) at render frame n (an extracted frame k covers
        media_start + k/30), so a media_start like 70.733 (= frame 2121.99) shows frame 2121 first: count with that, not
        with the media time, or the jump cut lands one frame late."""
        for gg in girl:
            for sh in shots:
                a0 = max(gg["start"], sh["start"]); b0 = min(gg["end"], sh["start"] + sh["duration"])
                if b0 - a0 > 1e-3:
                    na, nb, ns = round(a0 * FPS), round(b0 * FPS), round(sh["start"] * FPS)
                    base = math.floor(sh["media_start"] * FPS + 1e-6)
                    yield na, nb, [(ns + c - base, c) for c in CUTS if na < ns + c - base < nb]

    for _ in range(20):
        girl = girl_of(inserts); changed = False
        for na, nb, cs in pieces(girl):
            for nc, c in cs:
                pre = next((i for i in inserts if round((i["start"] + i["duration"]) * FPS) == na), None)
                nxt = next((i for i in inserts if round(i["start"] * FPS) == nb), None)
                if nc - na <= SNAP_HEAD * FPS and pre:
                    pre["duration"] = round(fl(nc) - pre["start"], 3); changed = True
                elif nb - nc <= SNAP_TAIL * FPS and nxt:
                    nxt["duration"] = round(nxt["start"] + nxt["duration"] - fl(nc), 3); nxt["start"] = fl(nc); changed = True
                if changed:
                    break
            if changed:
                break
        if not changed:
            break
    girl = girl_of(inserts)
    freeze, jumps = [], []
    for na, nb, cs in pieces(girl):
        for nc, c in cs:
            if nc - na <= SNAP_HEAD * FPS:
                freeze.append({"start": fl(na), "duration": round(fl(nc) - fl(na), 3), "frame": c})
            elif nb - nc <= SNAP_TAIL * FPS:
                freeze.append({"start": fl(nc), "duration": round(fl(nb) - fl(nc), 3), "frame": c - 1})
            else:
                jumps.append(fl(nc))
    outro = next(s["start"] for s in shots if s["id"] == "end-cta")
    card = beat["start"] if beat else outro          # the held beat before the CTA (the overlay itself starts at `outro`)
    ending = next(s["start"] for s in shots if s["id"] == "end-vida")
    speech_end = words[-1]["end"]
    caps, at0 = [], 0            # words in CAPITALS: each phrase searched after the one before it
    for ph, k in [(x, 0) for x in cfg["caps"]] + [(x, 1) for x in END_CAPS]:
        i = find(ph, ending) if k and at0 is not None else find(ph, words[at0]["t"] if at0 else 0.0)
        n = len(ph.split()) if ph not in ("tu quien", "tu el") else 1      # «ser TÚ (quien / el que)…»: only «tú»
        caps += list(range(i, i + n)); at0 = i + n
    zw = words[find(cfg["zoom_word"])]["t"]
    ed = {"variant": v, "name": cfg["name"], "fps": FPS, "clip_end": clip_end, "total": total, "speech_end": speech_end,
          "ending": ending, "outro": outro, "card": card, "beat": beat, "zoom_word_t": zw, "freeze": freeze, "jumps": jumps, "hold": {"start": clip_end, "duration": TAIL},
          "shots": shots, "inserts": inserts, "girl": girl, "words": words, "caps": caps}
    out = os.path.join(ROOT, "edit.json")
    json.dump(ed, open(out, "w"), ensure_ascii=False, indent=1)
    json.dump(ed, open(os.path.join(ROOT, "tools", f"edit-v{v}.json"), "w"), ensure_ascii=False, indent=1)
    print(f"VIDEO {v} ({cfg['name']}) · total {total}s · clip end {clip_end} · ending {ending} · CTA {outro} · speech end {speech_end}")
    for sh in shots:
        print(f"  shot {sh['n']} {sh['id']:20s} {sh['start']:6.2f}–{sh['start'] + sh['duration']:6.2f}  (take {sh['media_start']}–{sh['media_end']})")
    print(f"  freeze {freeze}\n  jumps {jumps}")
    rows = [(g["start"], g["end"], "her") for g in girl] + [(i["start"], i["start"] + i["duration"], i["id"]) for i in inserts]
    for a, b, k in sorted(rows):
        print(f"  {a:6.2f}–{b:6.2f} {k:15s} " + " ".join(w["text"] + w["punct"] for w in words if a - 1e-6 <= w["t"] < b))


if __name__ == "__main__":
    main()
