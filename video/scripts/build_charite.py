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

KEY1 = [[50, 54, 57, 61], [47, 50, 54, 57], [43, 47, 50, 54], [45, 49, 52, 55]]  # D: Dmaj7 Bm7 Gmaj7 A7


def chords_for(t):
    up = 2 if t >= T["jesus"] - 0.05 else 0  # key change D -> E
    bar = int(t / BAR)
    return [[n + up for n in ch] for ch in KEY1][bar % 4]


def swell(d):
    n = int(d * SR)
    x = fast_bp(noise(d), 300, 7000)[:n]
    return (x * np.linspace(0, 1, n) ** 3 * 0.25).astype(np.float32)


def strings(notes, d, gain):
    n = int(d * SR)
    t = np.arange(n) / SR
    s = np.zeros(n, np.float32)
    for m in notes:
        f = midi(m)
        vib = 1 + 0.004 * np.sin(2 * np.pi * 5.2 * t)
        ph = 2 * np.pi * np.cumsum(f * vib) / SR
        saw = sum(np.sin(ph * k) / k for k in range(1, 7))
        s += saw.astype(np.float32)
    s = fast_lp(s / len(notes), 2600)
    a = np.minimum(1, t / 0.8) * np.minimum(1, (d - t) / 0.8)
    return (s * a * gain).astype(np.float32)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    root = os.path.dirname(here)
    n = int(TOTAL * SR) + SR
    out = np.zeros((n, 2), np.float32)
    b = 0
    while b * BAR < TOTAL - 1:
        t0 = b * BAR
        ch = chords_for(t0 + 0.01)
        glory = t0 >= T["jesus"] - 0.05 and t0 < T["cta"]
        tense = T["pause"] - 0.5 <= t0 < T["jesus"] - 0.05
        # pad
        pad = sum(tone(midi(m), BAR + 1.0) for m in ch) / 4
        fade = np.minimum(1, np.arange(len(pad)) / (0.7 * SR)) * np.minimum(1, np.arange(len(pad))[::-1] / (0.7 * SR))
        add(out, fast_lp((pad * fade).astype(np.float32), 1100 + 1500 * glory), t0, 0.06)
        # piano
        if not tense:
            pat = [ch[0] + 12, ch[2] + 12, ch[3] + 12, ch[1] + 24, ch[2] + 12, ch[3] + 12, ch[1] + 24, ch[3] + 24]
            for k, m in enumerate(pat):
                if not glory and k % 2 and t0 < T["read"]:
                    continue
                add(out, piano(m, 2.8), t0 + k * BEAT / 2 + rng.uniform(0, 0.015), 0.05 if k % 2 else 0.065, pan=-0.3 + 0.6 * (k % 2))
        else:
            add(out, piano(ch[0] + 12, 4.0), t0, 0.06)
            add(out, piano(ch[2] + 24, 4.0), t0 + 2 * BEAT, 0.045)
        # bass
        bass = (tone(midi(ch[0] - 12), BAR) * env(int(BAR * SR), 0.01, 1.4)).astype(np.float32)
        add(out, bass, t0, 0.10 if not tense else 0.05)
        if glory:
            add(out, strings([m + 12 for m in ch[:3]], BAR + 0.6, 0.05), t0, 1.0, pan=0.0)
            for k in (0, 2):
                kk = np.arange(int(0.45 * SR)) / SR
                kick = np.sin(2 * np.pi * (48 + 60 * np.exp(-kk * 18)) * kk) * np.exp(-kk * 6)
                add(out, kick.astype(np.float32), t0 + k * BEAT, 0.22)
            for k in range(8):
                sh = fast_bp(noise(0.05), 6000, 12000)[: int(0.05 * SR)] * env(int(0.05 * SR), 0.002, 0.015)
                add(out, sh.astype(np.float32), t0 + k * BEAT / 2, 0.02 if k % 2 else 0.035, pan=0.35)
        b += 1
    # transitions
    add(out, swell(2.0), T["jesus"] - 2.0, 1.0)
    for k, m in enumerate([86, 90, 93, 98]):
        bell = (tone(midi(m), 2.0) + 0.3 * tone(midi(m) * 2.76, 2.0)) * env(int(2.0 * SR), 0.002, 0.5)
        add(out, (bell * 0.06).astype(np.float32), T["jesus"] + k * 0.09, 1.0, pan=0.2 * (k - 1.5))
    for i in range(len(CLAUSES)):  # tiny sparkle as each clause turns gold
        sp = (tone(midi(96 + (i % 4) * 2), 0.5) * env(int(0.5 * SR), 0.002, 0.12)).astype(np.float32)
        add(out, sp * 0.03, T["glory"] + i * GLORY_STEP, 1.0, pan=0.3 * ((i % 3) - 1))

    m = reverb(out.mean(1), 2.6, 0.35)
    mix = np.stack([m, m], 1) * 0.7 + out * 0.55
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
