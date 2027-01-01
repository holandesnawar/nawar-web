#!/usr/bin/env python3
"""Edit decision list → edit.json for UGC ad #8 «No es para mí»: video B of the recording «Este año puede ser el tuyo»
(video A is ../ugc-nawar-7).

    python3 tools/edit.py

One recording (.raw/test2.mp4 → assets/video/take.mp4, tools/prep_media.py). The cut points are tools/align/takes.json
(videoB), in whole take frames; take.mp4 starts both streams at the source's video start, so a frame is all there is
to know of a cut. Words: ElevenLabs Scribe (tools/align/scribe_test2.json), checked against a second pass over the
assembled voice of this ad.

INSERTS are what covers her: stock clips, full frame. Everything drawn goes over the picture (gen.py, linea.py), never instead of it.
Nothing is ever held or frozen: if a jump cut of the recording falls where it would flash, this script moves an insert onto
it or stops and says so.
"""
import json, math, os, re, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V0 = 0.066 - 0.020          # Scribe time → take.mp4 time: the source's video starts at 0.066 s, and its first audio packet lasts 20 ms more
                            # than its samples, so a transcript (which counts samples) runs 20 ms early. Checked: a second Scribe
                            # pass over the assembled voice gives the same words, median difference 0.00 s
FPS = 30

NAME = "No es para mí (gancho B)"
VIDEO, VARIANT = "videoB", 2
# the words set in CAPITALS (first occurrence of each phrase, in order; captions are always white)
CAPS = ["no es para ti", "lo mas dificil", "de cero", "mucho mas cerca", "a la vez", "en espanol", "algo pequeno", "en neerlandes",
        "vives aqui", "nativos", "cuando tu puedas", "en directo", "pierdas el miedo"]
END_CAPS = ["tuyo", "clic"]

# ============================================================================== INSERTS
# (id, kind, from words, to words | None = the end of its shot[, frames to move the start by]). One line per clip, in order; the word anchors are the
# storyboard's. Change the clips here (split, move, rename); the source file and crop of each id go in prep_media.py STOCK.
INSERTS = [
    # hook: quote headline over her. «Ya hiciste lo más difícil: dejar tu país»: her, headline
    ("stock-boxes", "stock", "y empezar", "sin tus"),               # starting from nothing: a man alone with the moving boxes
    ("stock-hug", "stock", "sin tus", None),                        # the goodbye to the people he left
    # «Comparado con eso…»: her, clean
    ("stock-study", "stock", "a muchos", "aprenderlo"),             # studying in a library, head on her hand
    ("stock-tired", "stock", "aprenderlo", "que es como"),          # over her papers, rubs her temples
    # «que es como… a la vez. Pero si te explican en español…»: her, headline. «Y un día…»: her, clean
    ("stock-door", "stock", "empiezas", "neerlandes", -5),          # the neighbour at the door; clean (5 frames early, still in the pause)
    # «neerlandés en la panadería»: her
    ("stock-neighbour", "stock", "con tu vecina", None),            # the same neighbour, talking to her; rows Tú / Ella
    ("stock-life", "stock", "ese dia", "nosotros"),                 # living there for real: coffee on the balcony; clean
    # «Nosotros te acompañamos hasta que ese día llegue»: her, clean
    ("stock-teacher-1", "stock", "con un equipo", "que hablan"),    # two real teachers of the academy, from their own lessons
    ("stock-teacher-3", "stock", "que hablan", None),
    # «Lecciones grabadas…»: she counts on her fingers, the list over her. «Este año puede ser tuyo.»: her, headline. CTA: her, button
]
# ======================================================================================

# where Scribe starts a word late after a pause: Scribe's start → the voice on the 10 ms envelope (source seconds)
ONSET = {14.04: 13.90, 37.16: 37.01, 42.74: 42.62, 48.14: 48.06, 52.32: 52.24, 59.44: 59.42, 63.92: 63.88, 67.46: 67.38,
         73.46: 73.37, 76.38: 76.31, 92.10: 91.98, 101.26: 101.18, 109.82: 109.77}


def norm(t):
    t = unicodedata.normalize("NFD", t.lower()); t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]", "", t)


def fl(k):
    """frame k → seconds, floored to 3 decimals: always at or a hair BEFORE the frame's time, never after it (a boundary written
    as 13.267 for frame 398 = 13.26667 used to switch one frame late, and not always on every layer at once)."""
    return (int(k) * 1000 // FPS) / 1000


def fr(t):
    return fl(round(t * FPS))


def ms(k):
    """take frame k → data-media-start: rounded UP to 3 decimals. The renderer shows source frame floor(media_start·30) + n, so
    a value a hair under the frame's time (51.633 for frame 1549 = 51.63333) would open the shot on the frame before."""
    return math.ceil(k * 1000 / FPS - 1e-9) / 1000


SNAP_HEAD, SNAP_TAIL = 0.30, 0.20   # a jump cut of the recording this close to the head / tail of a stretch of her moves its edge


def main():
    T = json.load(open(os.path.join(ROOT, "tools", "align", "takes.json")))[VIDEO]
    SW = [dict(w, start=ONSET.get(round(w["start"], 2), w["start"]))
          for w in json.load(open(os.path.join(ROOT, "tools", "align", "scribe_test2.json")))["words"] if w.get("type") == "word"]
    shots, words, K = [], [], 0                    # K: the edit in whole frames
    for n, s in enumerate(T["segments"] + T["ending"]):
        k0, k1 = s["frames"][0], s["frames"][1] + 1; a, b = k0 / FPS, k1 / FPS; dk = k1 - k0
        t = fl(K); d = round(fl(K + dk) - t, 3)
        shots.append({"n": n + 1, "id": s["id"], "start": t, "duration": d, "media_start": ms(k0), "media_end": ms(k1),
                      "take_frames": [k0, k1 - 1], "ending": s in T["ending"]})
        for w in SW:
            ws, we = w["start"] - V0, w["end"] - V0
            if a - 0.02 <= ws < b - 0.02:
                m = re.match(r"^([¿¡]?)(.*?)([.,:;?!]*)$", w["text"])
                words.append({"shot": n + 1, "text": m.group(1) + m.group(2), "punct": m.group(3),
                              "t": round(K / FPS + ws - a, 3), "end": round(K / FPS + min(we, b) - a, 3)})
        got = " ".join(w["text"] + w["punct"] for w in words if w["shot"] == n + 1)
        assert got == s["words"], f"shot {s['id']}: Scribe «{got}» ≠ takes.json «{s['words']}»"
        K += dk
    total = fl(K); bounds = [s["start"] for s in shots[1:]]
    nw = [norm(w["text"]) for w in words]

    def find(phrase, after=0.0):
        toks = [norm(x) for x in phrase.split()]
        for i in range(len(nw) - len(toks) + 1):
            if words[i]["t"] >= after - 1e-6 and nw[i:i + len(toks)] == toks:
                return i
        raise SystemExit(f"not found: {phrase}")

    def cut_before(i):
        """a cut just before word i: in the pause before it (never later than 0.10 s before its start), snapped to a frame; onto
        the boundary between shots if one is within 0.35 s before."""
        w = words[i]; prev_end = words[i - 1]["end"] if i else 0.0
        c = max(w["t"] - 0.12, min((prev_end + w["t"]) / 2, w["t"] - 0.10))
        near = [x for x in bounds if c - 0.35 <= x <= w["t"] + 0.02]
        return near[-1] if near else fr(c)

    inserts = []
    for iid, kind, p0, p1, *shift in INSERTS:
        after = inserts[-1]["start"] if inserts else 0.0
        i0 = find(p0, after); start = cut_before(i0)
        if shift: start = fl(round(start * FPS) + shift[0])
        if p1:
            end = cut_before(find(p1, words[i0]["t"]))
        else:
            sh = next(s for s in shots if s["n"] == words[i0]["shot"]); end = round(sh["start"] + sh["duration"], 3)
        inserts.append({"id": iid, "kind": kind, "src": f"assets/video/{iid}.mp4", "start": start, "duration": round(end - start, 3)})
    for x, y in zip(inserts, inserts[1:]):
        assert x["start"] + x["duration"] <= y["start"] + 1e-6, (x, y)
    # the recording has jump cuts of its own (tools/align/take_cuts.json). One a few frames into a stretch of her would show those
    # frames of the clip before and then jump (a «mini cut of the previous clip»):
    #  · near the head of a stretch that follows an insert → the insert lasts until the jump cut;
    #  · near the tail of a stretch before an insert → that insert starts on the jump cut;
    #  · near an edge with no insert beside it → error: the shot has to be cut elsewhere (never a held frame);
    #  · anywhere else → gen.py changes her framing exactly on it (`jumps`), so it reads as one more cut.
    CUTS = json.load(open(os.path.join(ROOT, "tools", "align", "take_cuts.json")))["frames"]   # take frame numbers

    def girl_of(inserts):
        out, g = [], 0.0
        for ins in inserts:
            if ins["start"] > g + 1e-3:
                out.append({"start": round(g, 3), "end": ins["start"]})
            g = round(ins["start"] + ins["duration"], 3)
        if total > g + 1e-3:
            out.append({"start": g, "end": total})
        return out

    def pieces(girl):
        """every stretch of her picture: (first frame, end frame, [frames where a jump cut of the recording first shows])."""
        for gg in girl:
            for sh in shots:
                a0 = max(gg["start"], sh["start"]); b0 = min(gg["end"], sh["start"] + sh["duration"])
                if b0 - a0 > 1e-3:
                    na, nb, ns = round(a0 * FPS), round(b0 * FPS), round(sh["start"] * FPS); base = sh["take_frames"][0]
                    yield na, nb, [ns + c - base for c in CUTS if na < ns + c - base < nb]

    changed = True
    while changed:
        changed = False
        for na, nb, cs in pieces(girl_of(inserts)):
            for nc in cs:
                pre = next((i for i in inserts if round((i["start"] + i["duration"]) * FPS) == na), None)
                nxt = next((i for i in inserts if round(i["start"] * FPS) == nb), None)
                if nc - na <= SNAP_HEAD * FPS:
                    assert pre, f"the recording's jump cut at edit frame {nc} is {nc - na} frames into a shot and no insert covers it"
                    pre["duration"] = round(fl(nc) - pre["start"], 3); changed = True
                elif nb - nc <= SNAP_TAIL * FPS:
                    assert nxt, f"the recording's jump cut at edit frame {nc} is {nb - nc} frames before the end of a shot"
                    nxt["duration"] = round(nxt["start"] + nxt["duration"] - fl(nc), 3); nxt["start"] = fl(nc); changed = True
                if changed: break
            if changed: break
    girl = girl_of(inserts); jumps = [fl(nc) for _, _, cs in pieces(girl) for nc in cs]
    for i in inserts:                       # exact frame counts for prep_media.py (a clip needs at least this many source frames)
        i["frames"] = round((i["start"] + i["duration"]) * FPS) - round(i["start"] * FPS)
    outro = next(s["start"] for s in shots if s["id"] == "end-cta")
    ending = next(s["start"] for s in shots if s["id"] == "end-este")
    caps, at0 = [], 0            # words in CAPITALS: each phrase searched after the one before it
    for ph, k in [(x, 0) for x in CAPS] + [(x, 1) for x in END_CAPS]:
        i = find(ph, max(ending if k else 0.0, words[at0]["t"] if at0 else 0.0)); n = len(ph.split())
        caps += list(range(i, i + n)); at0 = i + n
    # beat, freeze, hold: kept for gen.py's sake, always empty (no held frame anywhere)
    ed = {"variant": VARIANT, "name": NAME, "fps": FPS, "clip_end": total, "total": total, "speech_end": words[-1]["end"],
          "ending": ending, "outro": outro, "card": outro, "beat": None, "freeze": [], "jumps": jumps, "hold": {"start": total, "duration": 0.0},
          "shots": shots, "inserts": inserts, "girl": girl, "words": words, "caps": caps}
    json.dump(ed, open(os.path.join(ROOT, "edit.json"), "w"), ensure_ascii=False, indent=1)
    print(f"{NAME} · total {total}s ({K} frames) · ending {ending} · CTA {outro} · speech end {words[-1]['end']}")
    for sh in shots:
        print(f"  shot {sh['n']} {sh['id']:13s} {sh['start']:6.3f}–{sh['start'] + sh['duration']:6.3f}  take frames {sh['take_frames'][0]}–{sh['take_frames'][1]}")
    print(f"  jumps {jumps}")
    rows = [(g["start"], g["end"], "her") for g in girl] + [(i["start"], i["start"] + i["duration"], i["id"]) for i in inserts]
    for a, b, k in sorted(rows):
        print(f"  {a:6.2f}–{b:6.2f} {b - a:5.2f} {k:15s} " + " ".join(
            (w["text"].upper() if n in caps else w["text"]) + w["punct"] for n, w in enumerate(words) if a - 0.06 <= w["t"] < b - 0.06))


if __name__ == "__main__":
    main()
