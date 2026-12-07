"""Music and timeline for the "Charite" video (1 Corinthiens 13 name test).

No voice-over: the page, the highlighter and the on-screen text tell it,
over a soft piano that lifts a whole tone when "Moi" becomes "Jésus".
The timeline (phases and the moment each clause is highlighted) is the
single source of truth for the video.

Usage (from video/):  python3 scripts/build_charite.py
Writes public/charite/music.wav and src/compositions/charite.timeline.json
"""

import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_aime_moi import piano, reverb  # noqa: E402
from build_pas_a_pas_audio import SR, add, env, fast_bp, fast_lp, midi, noise, tone, write_wav  # noqa: E402

CLAUSES = [
    "est patient",
    "est plein de bonté",
    "n'est point envieux",
    "ne se vante point",
    "ne s'enfle point d'orgueil",
    "ne fait rien de malhonnête",
    "ne cherche point son intérêt",
    "ne s'irrite point",
    "ne soupçonne point le mal",
    "ne se réjouit point de l'injustice, mais se réjouit de la vérité",
    "excuse tout, croit tout, espère tout, supporte tout",
]

BPM = 72
BEAT = 60 / BPM
BAR = 4 * BEAT

T = {
    "intro": 0.0,
    "note": 1.4,
    "boxes": 6.0,
    "names": 7.6,
    "moi": 11.2,
    "read": 13.0,
}
READ_STEP = 1.95
T["pause"] = T["read"] + READ_STEP * len(CLAUSES) + 0.4
T["meToo"] = T["pause"] + 2.2
T["twist"] = T["pause"] + 4.6
T["jesus"] = T["twist"] + 2.0
T["glory"] = T["jesus"] + 1.6
GLORY_STEP = 0.62
T["final"] = T["glory"] + GLORY_STEP * len(CLAUSES) + 1.0
T["final2"] = T["final"] + 3.2
T["cta"] = T["final"] + 6.4
TOTAL = T["cta"] + 4.2

rng = np.random.default_rng(13)

# Hopeful worship-style harmony: I - V - vi - IV in C, lifted to D for "Jésus".
KEY = [[48, 52, 55], [43, 47, 50], [45, 48, 52], [41, 45, 48]]  # C G Am F
# a simple, singable motif on top of each chord (one note per beat)
MOTIF = [[76, 79, 81, 79], [74, 79, 83, 81], [76, 72, 76, 79], [77, 76, 72, 74]]


def lift(t):
    return 2 if t >= T["jesus"] - 0.05 else 0  # C -> D


def chord_at(t):
    return [n + lift(t) for n in KEY[int(t / BAR) % 4]]


def felt(m, dur=3.0, bright=0.35):
    """Soft felt piano: round, warm, no sharp attack."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = midi(m)
    s = np.sin(2 * np.pi * f * t) + bright * np.sin(2 * np.pi * 2 * f * t) + 0.1 * np.sin(2 * np.pi * 3 * f * t)
    s += 0.5 * np.sin(2 * np.pi * f * 1.0015 * t)  # gentle chorus
    a = np.minimum(1, t / 0.012) * np.exp(-t * 1.0)
    return fast_lp((s * a).astype(np.float32), 2400)


def soft_strings(notes, d, gain):
    n = int(d * SR)
    t = np.arange(n) / SR
    s = np.zeros(n, np.float32)
    for m in notes:
        for det in (0.997, 1.0, 1.003):
            f = midi(m) * det
            vib = 1 + 0.003 * np.sin(2 * np.pi * 4.8 * t + m)
            ph = 2 * np.pi * np.cumsum(f * vib) / SR
            s += (np.sin(ph) + 0.25 * np.sin(2 * ph)).astype(np.float32)
    a = np.minimum(1, t / 1.2) * np.minimum(1, (d - t) / 1.0)
    return fast_lp(s / (3 * len(notes)) * a, 1800) * gain


def bell(m, d=2.5):
    n = int(d * SR)
    t = np.arange(n) / SR
    f = midi(m)
    s = np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * f * 3.0 * t) * np.exp(-t * 3)
    return (s * np.minimum(1, t / 0.004) * np.exp(-t * 1.6)).astype(np.float32)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    root = os.path.dirname(here)
    n = int(TOTAL * SR) + SR
    out = np.zeros((n, 2), np.float32)
    b = 0
    while b * BAR < TOTAL - 1:
        t0 = b * BAR
        ch = chord_at(t0 + 0.01)
        up = lift(t0 + 0.01)
        glory = t0 >= T["jesus"] - 0.05 and t0 < T["cta"] + BAR
        reading = T["read"] - 0.5 <= t0 < T["pause"] - 0.5
        quiet = T["pause"] - 0.5 <= t0 < T["jesus"] - 0.05
        # warm pad (sines, slow attack)
        pad = sum(tone(midi(m), BAR + 1.2) + 0.4 * tone(midi(m + 12), BAR + 1.2) for m in ch) / 5
        fade = np.minimum(1, np.arange(len(pad)) / (1.0 * SR)) * np.minimum(1, np.arange(len(pad))[::-1] / (1.0 * SR))
        add(out, fast_lp((pad * fade).astype(np.float32), 900), t0, 0.07 if not quiet else 0.05)
        # soft bass
        bass = (tone(midi(ch[0] - 12), BAR) * np.minimum(1, np.arange(int(BAR * SR)) / (0.05 * SR)) * np.exp(-np.arange(int(BAR * SR)) / SR * 0.8)).astype(np.float32)
        add(out, bass, t0, 0.09 if not quiet else 0.05)
        if quiet:
            # gentle held chord: calm, still hopeful (major), nothing tense
            for k, m in enumerate([ch[0] + 12, ch[1] + 12, ch[2] + 12, ch[1] + 24]):
                add(out, felt(m, 4.5, 0.25), t0 + k * 0.12, 0.05, pan=-0.2 + 0.13 * k)
        else:
            # broken-chord arpeggio in eighths
            arp = [ch[0] + 12, ch[1] + 12, ch[2] + 12, ch[1] + 24, ch[2] + 12, ch[1] + 12, ch[2] + 12, ch[1] + 24]
            for k, m in enumerate(arp):
                if t0 < T["read"] - 0.5 and k % 2:
                    continue  # sparser intro
                add(out, felt(m, 2.6), t0 + k * BEAT / 2 + rng.uniform(0, 0.012), 0.045 if k % 2 else 0.055, pan=-0.25 + 0.5 * (k % 2))
            # hopeful melody once the reading starts
            if reading or glory:
                for k, m in enumerate(MOTIF[b % 4]):
                    add(out, felt(m + up, 2.4, 0.45), t0 + k * BEAT, 0.05 if reading else 0.06, pan=0.1)
        if glory:
            add(out, soft_strings([m + 12 for m in ch], BAR + 1.0, 0.07), t0, 1.0)
            for k in range(8):  # light brush for gentle movement
                sh = fast_bp(noise(0.06), 5000, 11000)[: int(0.06 * SR)] * env(int(0.06 * SR), 0.004, 0.02)
                add(out, sh.astype(np.float32), t0 + k * BEAT / 2, 0.012 if k % 2 else 0.02, pan=0.3)
        b += 1
    # "Jésus": soft rising bells instead of a noise swell
    for k, m in enumerate([72, 76, 79, 84, 88]):
        add(out, bell(m + 2) * 0.05, T["jesus"] - 0.4 + k * 0.11, 1.0, pan=0.2 * (k - 2))
    for i in range(len(CLAUSES)):  # tiny sparkle as each clause turns gold
        add(out, bell(86 + [0, 2, 4, 7][i % 4], 1.2) * 0.022, T["glory"] + i * GLORY_STEP, 1.0, pan=0.3 * ((i % 3) - 1))

    m = reverb(out.mean(1), 2.4, 0.3)
    mix = np.stack([m, m], 1) * 0.6 + out * 0.6
    fade = np.ones(n)
    fade[: int(1.2 * SR)] = np.linspace(0, 1, int(1.2 * SR))
    tail = int((TOTAL - 3.5) * SR)
    fade[tail:] = np.linspace(1, 0, n - tail)
    mix *= fade[:, None]
    mix /= np.max(np.abs(mix)) / 0.85
    out_dir = os.path.join(root, "public", "charite")
    os.makedirs(out_dir, exist_ok=True)
    write_wav(os.path.join(out_dir, "music.wav"), mix[: int(TOTAL * SR)])
    tl = {
        "audioFile": "charite/music.wav",
        "durationSeconds": round(TOTAL, 3),
        "t": {k: round(v, 3) for k, v in T.items()},
        "readStep": READ_STEP,
        "gloryStep": GLORY_STEP,
        "clauses": CLAUSES,
    }
    with open(os.path.join(root, "src", "compositions", "charite.timeline.json"), "w") as f:
        json.dump(tl, f, ensure_ascii=False, indent=1)
    print({k: round(v, 1) for k, v in T.items()}, "total", round(TOTAL, 1))


if __name__ == "__main__":
    main()
