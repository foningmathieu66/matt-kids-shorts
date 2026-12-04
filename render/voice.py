"""Narration: one wav per line of episode.LINES, plus lines.json with durations.
A "|" in a line splits it into pieces recorded separately with a calm pause between
(used for counting); each piece's start time is saved in "marks".
The language comes from episode.LANG (default "en-us"; "es" for Spanish)."""
import os, json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
import episode
from episode import LINES

LANG = getattr(episode, "LANG", "en-us")
MODELS = os.environ.get("MATT_MODELS", ".")
PAUSE = 0.5
k = Kokoro(os.path.join(MODELS, "kokoro.onnx"), os.path.join(MODELS, "voices.bin"))

def say(text, v):
    a, sr = k.create(text, voice=v, speed=0.9, lang=LANG)
    idx = np.where(np.abs(a) > 0.01)[0]          # trim silence at edges
    return a[max(idx[0] - 800, 0): idx[-1] + 2400], sr

info = []
for i, (sc, v, t) in enumerate(LINES):
    parts = [p.strip() for p in t.split("|")]
    chunks, marks, pos = [], [], 0
    for j, p in enumerate(parts):
        a, sr = say(p, v)
        if j:
            gap = np.zeros(int(PAUSE * sr)); chunks.append(gap); pos += len(gap)
        marks.append(pos / sr); chunks.append(a); pos += len(a)
    a = np.concatenate(chunks)
    fn = f"line{i:02d}.wav"
    sf.write(fn, a, sr)
    info.append(dict(scene=sc, voice=v, text=" ".join(parts), file=fn, dur=len(a) / sr, sr=sr, marks=marks))
    print(sc, v, round(len(a) / sr, 2), [round(m, 2) for m in marks], " ".join(parts))
json.dump(info, open("lines.json", "w"), indent=1)
