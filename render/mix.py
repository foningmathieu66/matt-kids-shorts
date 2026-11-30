"""Build narration track + soft music-box bed, duck music under voice."""
import numpy as np, soundfile as sf
from timeline import SCENES, TOTAL

SR = 48000
n = int(TOTAL * SR) + SR
voice = np.zeros(n)
active = np.zeros(n)
for s in SCENES:
    for l in s["lines"]:
        a, sr = sf.read(l["file"])
        if sr != SR:
            x = np.linspace(0, len(a) - 1, int(len(a) * SR / sr))
            a = np.interp(x, np.arange(len(a)), a)
        i = int((s["start"] + l["start"]) * SR)
        voice[i:i + len(a)] += a
        active[i:i + len(a)] = 1
# normalise voice peak
voice *= 0.89 / np.max(np.abs(voice))

# --- gentle music box in C major pentatonic, 84 bpm ---
rng = np.random.default_rng(3)
bpm = 84
beat = 60 / bpm
music = np.zeros(n)
def note(freq, t, dur, amp):
    i = int(t * SR); m = int(dur * SR)
    if i >= n: return
    m = min(m, n - i)
    tt = np.arange(m) / SR
    env = np.exp(-tt * 3.2) * np.minimum(1, tt / 0.004)
    w = np.sin(2*np.pi*freq*tt) + 0.25*np.sin(2*np.pi*2*freq*tt)*np.exp(-tt*6) + 0.08*np.sin(2*np.pi*3*freq*tt)*np.exp(-tt*9)
    music[i:i+m] += amp * env * w
def pad(freqs, t, dur, amp):
    i = int(t * SR); m = min(int(dur * SR), n - i)
    if m <= 0: return
    tt = np.arange(m) / SR
    env = np.minimum(1, tt / 0.8) * np.minimum(1, (dur - tt) / 0.8)
    w = sum(np.sin(2*np.pi*f*tt + k) for k, f in enumerate(freqs)) / len(freqs)
    music[i:i+m] += amp * env * w

C4 = 261.63
st = lambda k: C4 * 2 ** (k / 12)
chords = [[0, 4, 7], [-3, 0, 4], [-7, -3, 0], [-5, -1, 2]]   # C, Am, F, G
melody_pool = [0, 2, 4, 7, 9, 12, 14, 16]
t = 0.0; bar = 0
while t < TOTAL + 2:
    ch = chords[bar % 4]
    pad([st(k - 12) for k in ch], t, beat * 4 + 0.8, 0.10)
    note(st(ch[0] - 12), t, 2.0, 0.18)
    phrase = [melody_pool[(bar * 3 + j * 2) % len(melody_pool)] for j in range(4)]
    for j in range(4):
        if (bar + j) % 5 == 4:   # leave little rests
            continue
        note(st(phrase[j] + 12), t + j * beat, 1.6, 0.11)
    t += beat * 4; bar += 1
music = music[:n]
music /= np.max(np.abs(music))

# ducking envelope (smooth)
k = int(0.25 * SR)
duck = np.convolve(active, np.ones(k) / k, mode="same")
gain = 0.20 - 0.11 * np.clip(duck, 0, 1)   # ~-14 dB bed, ~-19 dB under voice
fade = np.ones(n)
fi = int(1.0 * SR); fo = int(2.5 * SR)
fade[:fi] = np.linspace(0, 1, fi)
end = int(TOTAL * SR)
fade[end - fo:end] = np.linspace(1, 0, fo); fade[end:] = 0
mix = voice + music * gain * fade
mix = mix[:end]
mix *= 0.95 / np.max(np.abs(mix))
sf.write("mix.wav", np.stack([mix, mix], 1), SR, subtype="PCM_24")
print("wrote mix", len(mix) / SR)
