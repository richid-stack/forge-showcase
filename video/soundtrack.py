"""Original music and street sound made from scratch (nothing sampled, so nothing to license), mixed under the narration.
usage: python soundtrack.py plan.json out.wav
plan.json: {"duration": s, "voice": [[start_s, file]], "street": [[from_s, to_s, level]], "passes": [[at_s, pan_from, pan_to]]}"""
import json, subprocess, sys, wave
import numpy as np

SR = 48000
plan = json.load(open(sys.argv[1]))
N = int(plan["duration"] * SR)
rng = np.random.default_rng(7)
T = np.arange(N) / SR


def shape(x, lo, hi):
    """Zero-phase band filter with soft edges."""
    f = np.fft.rfftfreq(len(x), 1 / SR)
    g = 1 / (1 + (lo / np.maximum(f, 1e-3)) ** 4) / (1 + (f / hi) ** 4)
    return np.fft.irfft(np.fft.rfft(x) * g, len(x))


def env(start, length, attack, release):
    e = np.zeros(N)
    a, b = int(start * SR), min(N, int((start + length) * SR))
    if b <= a:
        return e
    t = np.arange(b - a) / SR
    e[a:b] = np.clip(t / attack, 0, 1) * np.clip((length - t) / release, 0, 1)
    return e


def hz(midi):
    return 440.0 * 2 ** ((midi - 69) / 12)


# ---- music: slow pad, low root and a sparse bell line, in D major at 72 bpm
BAR = 60 / 72 * 4
CHORDS = [(38, [62, 66, 69, 73]), (35, [59, 62, 66, 69]), (31, [59, 62, 66, 67]), (33, [57, 61, 64, 69])]
pad = np.zeros((2, N)); low = np.zeros(N); bell = np.zeros((2, N))
for k in range(int(plan["duration"] / BAR) + 1):
    root, notes = CHORDS[k % 4]
    t0 = k * BAR
    e = env(t0, BAR + 1.2, 1.1, 1.2)
    idx = np.nonzero(e)[0]
    if not len(idx):
        continue
    t = T[idx]
    for note in notes:
        for ch, detune in ((0, -0.0025), (1, 0.0025)):
            f = hz(note) * (1 + detune)
            pad[ch, idx] += e[idx] * (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(4 * np.pi * f * t + ch) + 0.12 * np.sin(6 * np.pi * f * t))
    low[idx] += e[idx] * np.sin(2 * np.pi * hz(root) * t)
    for step, note in enumerate([notes[0], notes[2], notes[3], notes[1]]):
        at = t0 + step * BAR / 4 + (BAR / 8 if step == 3 else 0)
        a = int(at * SR)
        if a >= N:
            break
        tt = np.arange(min(N - a, int(2.5 * SR))) / SR
        f = hz(note + 12)
        tone = np.exp(-tt * 2.6) * np.clip(tt / 0.008, 0, 1) * (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * 2.01 * f * tt) * np.exp(-tt * 4))
        pan = 0.35 + 0.3 * (step % 2)
        bell[0, a:a + len(tt)] += tone * (1 - pan)
        bell[1, a:a + len(tt)] += tone * pan
music = pad * 0.045 + bell * 0.11 + low * 0.09
# a plain room reverb: decaying noise
L = int(2.2 * SR)
for ch in range(2):
    ir = rng.standard_normal(L) * np.exp(-np.arange(L) / SR * 3.0)
    ir = shape(ir, 200, 6000)
    ir /= np.sqrt((ir ** 2).sum())
    size = N + L
    wet = np.fft.irfft(np.fft.rfft(music[ch], size) * np.fft.rfft(ir, size), size)[:N]
    music[ch] = 0.75 * music[ch] + 0.45 * wet

# ---- street: distant traffic hum, and cars going by
street = np.zeros((2, N))
for start, stop, level in plan.get("street", []):
    e = env(start, stop - start, 0.8, 0.8)
    for ch in range(2):
        hum = shape(rng.standard_normal(N), 60, 420)
        air = shape(rng.standard_normal(N), 800, 3500)
        swell = 1 + 0.25 * np.sin(2 * np.pi * 0.13 * T + ch * 2)
        street[ch] += level * e * swell * (0.05 * hum / hum.std() + 0.006 * air / air.std())
for at, p0, p1 in plan.get("passes", []):
    body = shape(rng.standard_normal(N), 120, 1600)
    d = (T - at) / 0.9
    amp = np.exp(-d * d) * 0.07 / body.std()
    pan = np.clip(p0 + (p1 - p0) * (T - at + 1.5) / 3.0, min(p0, p1), max(p0, p1))
    street[0] += body * amp * (1 - pan)
    street[1] += body * amp * pan

# ---- narration, and the music stepping back while someone speaks
voice = np.zeros(N)
for start, path in plan.get("voice", []):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         stdout=subprocess.PIPE, check=True).stdout
    x = np.frombuffer(raw, np.float32).astype(float)
    x *= 0.11 / max(np.sqrt((x[np.abs(x) > 0.01] ** 2).mean()), 1e-6)       # every line at the same loudness
    a = int(start * SR)
    b = min(N, a + len(x))
    voice[a:b] += x[:b - a]
talk = np.convolve((np.abs(voice) > 0.015).astype(float)[::480], np.ones(50) / 50, "same")
talk = np.interp(np.arange(N), np.arange(len(talk)) * 480, np.clip(talk * 4, 0, 1))
duck = 1 - 0.55 * talk

mix = music * duck + street * (1 - 0.35 * talk) + voice
for start, path, gain in plan.get("extra", []):                            # ready-made stereo effects, under the voice
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
                         stdout=subprocess.PIPE, check=True).stdout
    x = np.frombuffer(raw, np.float32).astype(float).reshape(-1, 2).T
    a = int(start * SR)
    b = min(N, a + x.shape[1])
    mix[:, a:b] += gain * x[:, :b - a] * (1 - 0.35 * talk[a:b])
mix *= np.clip(T / 1.0, 0, 1) * np.clip((plan["duration"] - T) / 2.0, 0, 1)
peak = np.abs(mix).max()
if peak > 0.89:
    mix = np.tanh(mix / peak * 1.3) / np.tanh(1.3) * 0.89
with wave.open(sys.argv[2], "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix.T * 32767).astype(np.int16).tobytes())
print("sound", plan["duration"], "s, peak", round(float(np.abs(mix).max()), 2), "voice lines", len(plan.get("voice", [])))
