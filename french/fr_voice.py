"""French narration for an episode.

Narrator lines (voice == episode.N) are made with Kokoro, like voice.py.
Matt's lines (voice == episode.M, an ElevenLabs voice id) come from
el/lineXX.mp3, made with ElevenLabs from the prompts that `list` prints:
each "|" piece is separated by a <break time="0.6s" /> tag, so the pieces
can be found again as the long silences in the audio.

  python3 fr_voice.py list    # JSON of the Matt lines to make with ElevenLabs
  python3 fr_voice.py         # build lineXX.wav + lines.json (same format as voice.py)
"""
import os, sys, json, subprocess, numpy as np, soundfile as sf
import episode
from episode import LINES

LANG = getattr(episode, "LANG", "fr-fr")
MODELS = os.environ.get("MATT_MODELS", ".")
EL = os.environ.get("MATT_EL", "el")
PAUSE, SR = 0.5, 24000
BREAK = ' <break time="0.6s" /> '

def prompt(text):
    return BREAK.join(p.strip() for p in text.split("|"))

if len(sys.argv) > 1 and sys.argv[1] == "list":
    print(json.dumps([dict(line=i, file=f"{EL}/line{i:02d}.mp3", prompt=prompt(t))
                      for i, (sc, v, t) in enumerate(LINES) if v == episode.M], ensure_ascii=False, indent=1))
    sys.exit()

_k = None
def kokoro(text, v):
    global _k
    if _k is None:
        from kokoro_onnx import Kokoro
        _k = Kokoro(os.path.join(MODELS, "kokoro.onnx"), os.path.join(MODELS, "voices.bin"))
    a, sr = _k.create(text, voice=v, speed=0.9, lang=LANG)
    idx = np.where(np.abs(a) > 0.01)[0]
    return a[max(idx[0] - 800, 0): idx[-1] + 2400], sr

def load_mp3(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).astype(np.float64)

def silences(a, thr=0.012, min_len=0.35):
    """(start, end) of quiet stretches, in samples."""
    hop = SR // 100
    env = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) for i in range(0, len(a), hop)])
    quiet = env < thr * max(1e-6, np.percentile(env, 95)) / 0.3
    out, s = [], None
    for i, q in enumerate(quiet):
        if q and s is None: s = i
        if not q and s is not None:
            if (i - s) * hop >= min_len * SR: out.append((s * hop, i * hop))
            s = None
    return out

def matt_line(path, n):
    a = load_mp3(path)
    idx = np.where(np.abs(a) > 0.01)[0]
    a = a[max(idx[0] - 800, 0): idx[-1] + 2400]
    gaps = [g for g in silences(a) if g[0] > 0.2 * SR and g[1] < len(a) - 0.2 * SR]
    gaps = sorted(sorted(gaps, key=lambda g: g[1] - g[0], reverse=True)[:n - 1])
    if len(gaps) != n - 1:
        raise SystemExit(f"{path}: found {len(gaps)} breaks, expected {n - 1}")
    pieces, prev = [], 0
    for s, e in gaps:
        pieces.append(a[prev: s + int(0.08 * SR)]); prev = max(e - int(0.05 * SR), 0)
    pieces.append(a[prev:])
    return pieces

info = []
for i, (sc, v, t) in enumerate(LINES):
    parts = [p.strip() for p in t.split("|")]
    if v == episode.M:
        chunks_in = matt_line(os.path.join(EL, f"line{i:02d}.mp3"), len(parts)); sr = SR
    else:
        chunks_in = []
        for p in parts:
            c, sr = kokoro(p, v); chunks_in.append(c)
    chunks, marks, pos = [], [], 0
    for j, c in enumerate(chunks_in):
        if j:
            gap = np.zeros(int(PAUSE * sr)); chunks.append(gap); pos += len(gap)
        marks.append(pos / sr); chunks.append(c); pos += len(c)
    a = np.concatenate(chunks)
    fn = f"line{i:02d}.wav"
    sf.write(fn, a, sr)
    info.append(dict(scene=sc, voice=v, text=" ".join(parts), file=fn, dur=len(a) / sr, sr=sr, marks=marks))
    print(sc, v[:12], round(len(a) / sr, 2), [round(m, 2) for m in marks], " ".join(parts))
json.dump(info, open("lines.json", "w"), indent=1)
