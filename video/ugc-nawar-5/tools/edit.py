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
«La vida que viniste a buscar existe» is a stock clip too; the CTA is the closing card (gen.py) from its first word.
"""
import json, os, re, sys, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V0 = 0.066                  # source video start_time: take.mp4 time = source time − V0
FPS = 30
TAIL = 0.40                 # her last frame held this long on the closing card (≈0.75 s after her last word)
BEAT = 0.30                 # a held beat between the punchline and the CTA (her last frame of «…neerlandés.» + room tone):
                            # the line lands and the closing card forms in it, before «Si quieres…» (review v1)
ROOM_TONE = (105.233, 105.400)   # source seconds right after end-vida: quiet (−44…−51 dB), looped under the beat
# per-segment trims on top of tools/align/takes.json (source seconds, frame boundaries)
SEG_ADJ = {
    "end-vida": {"from": 101.299},   # 0.10 s more air before «La vida…» (101.30–101.40 is quiet, after the 101.15 click);
                                     # the picture there is the stock clip, so it only lengthens the pause (review v1)
}

VARIANTS = {
    1: dict(name="Gancho A + forma 1", segs=["v1-hookA", "v1-llegaste", "v1-cuesta-colegio", "v1-arregla", "v1-mereces"],
            zoom_word="holanda",                     # the stop-scroll zoom lands on this word of the hook
            hl=[["en", "casa"]],                     # celeste words of the hook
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
            hl=[["te", "callas"]],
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
END_HL = [["neerlandes"]]


def norm(t):
    t = unicodedata.normalize("NFD", t.lower()); t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]", "", t)


def fr(t):
    return round(round(t * FPS) / FPS, 3)


def main():
    v = int((sys.argv[1] if len(sys.argv) > 1 else os.environ.get("VARIANT", "1")))
    cfg = VARIANTS[v]
    T = json.load(open(os.path.join(ROOT, "tools", "align", "takes.json")))
    segs = {s["id"]: dict(s, **SEG_ADJ.get(s["id"], {})) for k in ("video1", "video2", "ending") for s in T[k]["segments"]}
    SW = [w for w in json.load(open(os.path.join(ROOT, "tools", "align", "scribe_test1.json")))["words"] if w.get("type") == "word"]
    order = cfg["segs"] + ENDING
    shots, words, t, beat = [], [], 0.0, None
    for n, sid in enumerate(order):
        if sid == "end-cta" and BEAT > 0:
            pv = shots[-1]
            beat = {"start": round(t, 3), "duration": BEAT, "frame": int(round(pv["media_end"] * FPS)) - 1,
                    "room": [round(ROOM_TONE[0] - V0, 3), round(ROOM_TONE[1] - V0, 3)]}
            t = round(t + BEAT, 3)
        s = segs[sid]; a, b = round(s["from"] - V0, 3), round(s["to"] - V0, 3); d = round(b - a, 3)
        shots.append({"n": n + 1, "id": sid, "start": round(t, 3), "duration": d, "media_start": a, "media_end": b,
                      "ending": sid in ENDING})
        for w in SW:
            ws, we = w["start"] - V0, w["end"] - V0
            if a - 0.02 <= ws < b and not w["text"].endswith("--"):
                m = re.match(r"^([¿¡]?)(.*?)([.,:;?!]*)$", w["text"])
                words.append({"shot": n + 1, "text": m.group(1) + m.group(2), "punct": m.group(3),
                              "t": round(t + ws - a, 3), "end": round(t + min(we, b) - a, 3)})
        t = round(t + d, 3)
    # a restart after a false start reads as a new sentence
    for i, w in enumerate(words):
        if i == 0 or words[i - 1]["punct"] in (".", "?", "!") or words[i - 1]["shot"] != w["shot"] and words[i - 1]["punct"]:
            w["text"] = w["text"][:1].upper() + w["text"][1:]
    clip_end = t; total = round(clip_end + TAIL, 3)
    bounds = [s["start"] for s in shots[1:]] + ([beat["start"]] if beat else [])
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
    girl, g = [], 0.0
    for ins in inserts:
        if ins["start"] > g + 1e-3:
            girl.append({"start": round(g, 3), "end": ins["start"]})
        g = round(ins["start"] + ins["duration"], 3)
    girl.append({"start": g, "end": total})
    outro = next(s["start"] for s in shots if s["id"] == "end-cta")
    card = beat["start"] if beat else outro          # the closing card starts forming here (she shrinks into its frame)
    ending = next(s["start"] for s in shots if s["id"] == "end-vida")
    speech_end = words[-1]["end"]
    hl = []
    for ph in cfg["hl"]:       # the hook's celeste words: the first occurrence only
        i = find(" ".join(ph)); hl.append(list(range(i, i + len(ph))))
    for ph in END_HL:
        i = find(" ".join(ph), ending); hl.append(list(range(i, i + len(ph))))
    zw = words[find(cfg["zoom_word"])]["t"]
    ed = {"variant": v, "name": cfg["name"], "fps": FPS, "clip_end": clip_end, "total": total, "speech_end": speech_end,
          "ending": ending, "outro": outro, "card": card, "beat": beat, "zoom_word_t": zw, "hold": {"start": clip_end, "duration": TAIL},
          "shots": shots, "inserts": inserts, "girl": girl, "words": words, "hl": hl}
    out = os.path.join(ROOT, "edit.json")
    json.dump(ed, open(out, "w"), ensure_ascii=False, indent=1)
    json.dump(ed, open(os.path.join(ROOT, "tools", f"edit-v{v}.json"), "w"), ensure_ascii=False, indent=1)
    print(f"VIDEO {v} ({cfg['name']}) · total {total}s · clip end {clip_end} · ending {ending} · CTA {outro} · speech end {speech_end}")
    for sh in shots:
        print(f"  shot {sh['n']} {sh['id']:20s} {sh['start']:6.2f}–{sh['start'] + sh['duration']:6.2f}  (take {sh['media_start']}–{sh['media_end']})")
    rows = [(g["start"], g["end"], "her") for g in girl] + [(i["start"], i["start"] + i["duration"], i["id"]) for i in inserts]
    for a, b, k in sorted(rows):
        print(f"  {a:6.2f}–{b:6.2f} {k:15s} " + " ".join(w["text"] + w["punct"] for w in words if a - 1e-6 <= w["t"] < b))


if __name__ == "__main__":
    main()
