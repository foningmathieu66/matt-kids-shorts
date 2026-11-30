import json
LINES = json.load(open("lines.json"))
FPS = 30
LEAD, GAP, TAIL = 0.7, 0.6, 1.1
XF = 0.5  # crossfade length at start of each scene (except first)

def build():
    scenes = []
    t0 = 0.0
    last = max(l["scene"] for l in LINES)
    for s in range(1, last + 1):
        ls = [l for l in LINES if l["scene"] == s]
        t = LEAD + (0.3 if s == 1 else 0)
        items = []
        for l in ls:
            items.append(dict(l, start=t, end=t + l["dur"]))
            t += l["dur"] + GAP
        t = t - GAP + (3.0 if s == last else TAIL)
        nfr = round(t * FPS)
        dur = nfr / FPS
        scenes.append(dict(scene=s, start=t0, dur=dur, nframes=nfr, lines=items))
        t0 += dur
    return scenes

SCENES = build()
TOTAL = sum(s["dur"] for s in SCENES)

if __name__ == "__main__":
    for s in SCENES:
        print(s["scene"], round(s["start"], 2), round(s["dur"], 2), [round(l["start"], 2) for l in s["lines"]])
    print("total", round(TOTAL, 2))
