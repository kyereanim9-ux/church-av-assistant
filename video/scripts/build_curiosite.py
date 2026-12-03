"""Build voice, music, SFX and timeline for the "Curiosite" illustrated video.

Reads scripts/curiosite_script.json (one entry per sentence, each with the
scene that illustrates it). The voice comes from voice_source: a natural
recording split with split_voice.py (VOICE_DIR=...) or edge-tts by default.

Usage (from video/):  python3 scripts/build_curiosite.py
Writes public/curiosite/mix.wav and src/compositions/curiosite.timeline.json
"""

import json
import os
import sys
import tempfile

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_aime_moi import piano, reverb  # noqa: E402
from build_pas_a_pas_audio import SR, add, env, fast_bp, fast_lp, midi, noise, tone, write_wav  # noqa: E402
from voice_source import VOICE_DIR, speaker  # noqa: E402

VOICE = os.environ.get("CURIOSITE_VOICE", "fr-FR-RemyMultilingualNeural")
START = 1.0
GAP = 0.75 if VOICE_DIR else 0.55
SCENE_TAIL = 0.35
CTA_LEN = 4.0
rng = np.random.default_rng(3)


# ---------------------------------------------------------------- sfx
def pop():
    d = 0.14
    return (tone(lambda t: 500 + 900 * np.minimum(t / 0.06, 1), d) * env(int(d * SR), 0.002, 0.04) * 0.5).astype(np.float32)


def whoosh(d=0.7):
    n = int(d * SR)
    return (fast_bp(noise(d), 400, 6000)[:n] * np.sin(np.linspace(0, np.pi, n)) ** 2 * 0.25).astype(np.float32)


def chime(notes=(84, 88, 91)):
    out = np.zeros(int(1.6 * SR), np.float32)
    for i, m in enumerate(notes):
        s = (tone(midi(m), 1.2) + 0.3 * tone(midi(m) * 2.76, 1.2)) * env(int(1.2 * SR), 0.002, 0.3)
        out[int(i * 0.08 * SR): int(i * 0.08 * SR) + len(s)] += s
    return out * 0.18


def brick():
    d = 0.25
    t = np.arange(int(d * SR)) / SR
    return (np.sin(2 * np.pi * (120 + 60 * np.exp(-t * 30)) * t) * np.exp(-t * 18) * 0.5 + fast_lp(noise(d), 1200)[: len(t)] * np.exp(-t * 25) * 0.3).astype(np.float32)


def crack():
    d = 0.4
    return (fast_bp(noise(d), 1500, 8000)[: int(d * SR)] * env(int(d * SR), 0.001, 0.06) * 0.35).astype(np.float32)


def thunder_soft():
    d = 2.5
    t = np.arange(int(d * SR)) / SR
    return (fast_lp(noise(d), 120)[: len(t)] * np.minimum(1, t / 0.2) * np.exp(-t / 0.9) * 1.4).astype(np.float32)


def bubble_up():
    d = 0.35
    return (tone(lambda t: 300 + 1200 * (t / d), d, "tri") * env(int(d * SR), 0.01, 0.12) * 0.25).astype(np.float32)


def door():
    d = 1.2
    t = np.arange(int(d * SR)) / SR
    creak = np.sin(2 * np.pi * (180 + 40 * np.sin(t * 9)) * t) * np.exp(-t * 2) * 0.08
    return (creak + fast_bp(noise(d), 300, 3000)[: len(t)] * np.exp(-t * 4) * 0.05).astype(np.float32)


SCENE_SFX = {
    "title": [(0.2, chime((79, 84, 88, 91)))],
    "poison": [(1.5, crack())],
    "asking": [(0.3, pop()), (1.2, pop()), (2.1, pop())],
    "noreturn": [(0.6, bubble_up())],
    "magnifier": [(0.2, whoosh()), (1.0, chime())],
    "gap": [(0.4, pop()), (2.0, crack())],
    "storm": [(0.1, thunder_soft()), (2.2, chime((76, 81, 84)))],
    "iceberg": [(0.1, whoosh(1.0))],
    "dive": [(0.2, bubble_up()), (0.9, chime((72, 76, 79)))],
    "unsafe": [(0.4, pop())],
    "dismissed": [(0.5, pop()), (1.3, crack())],
    "wall": [(0.4 + 0.22 * i, brick()) for i in range(12)],
    "price": [(1.2, crack())],
    "door": [(0.3, door()), (1.4, chime((72, 76, 79, 84)))],
}


# ---------------------------------------------------------------- music
PROG = [[48, 52, 55, 59], [45, 48, 52, 55], [41, 45, 48, 52], [43, 47, 50, 53]]  # Cmaj7 Am7 Fmaj7 G7


def music(total):
    out = np.zeros((int(total * SR) + SR, 2), np.float32)
    beat = 60 / 74
    bar = 4 * beat
    for b in range(int(total / bar) + 1):
        t0 = b * bar
        ch = PROG[b % 4]
        pad = sum(tone(midi(n), bar + 1.2) for n in ch) / 4
        fade = np.minimum(1, np.arange(len(pad)) / (0.6 * SR)) * np.minimum(1, np.arange(len(pad))[::-1] / (0.6 * SR))
        add(out, fast_lp((pad * fade).astype(np.float32), 1400), t0, 0.07)
        pattern = [ch[0] + 12, ch[2] + 12, ch[3] + 12, ch[1] + 24, ch[2] + 12, ch[3] + 12, ch[1] + 24, ch[2] + 24]
        for k, m in enumerate(pattern):
            add(out, piano(m, 2.6), t0 + k * beat / 2 + rng.uniform(0, 0.02), 0.045 if k % 2 else 0.06, pan=-0.25 + 0.5 * (k % 2))
        bass = (tone(midi(ch[0] - 12), bar) * env(int(bar * SR), 0.01, 1.2)).astype(np.float32)
        add(out, bass, t0, 0.12)
        # soft brush-like shaker
        for k in range(8):
            sh = fast_bp(noise(0.05), 6000, 12000)[: int(0.05 * SR)] * env(int(0.05 * SR), 0.002, 0.015)
            add(out, sh.astype(np.float32), t0 + k * beat / 2, 0.02 if k % 2 else 0.035, pan=0.3)
    m = reverb(out.mean(1), 2.2, 0.3)
    return np.stack([m, m], 1) * 0.7 + out * 0.5


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    root = os.path.dirname(here)
    script = json.load(open(os.path.join(here, "curiosite_script.json")))
    sentences, clips = [], []
    t = START
    with tempfile.TemporaryDirectory() as tmp:
        speak = speaker(tmp, VOICE, "-6%", "+0Hz")
        for s in script["sentences"]:
            clip, words = speak(s["text"])
            clips.append((t, clip))
            sentences.append({
                "scene": s["scene"], "start": round(t, 3), "end": round(t + len(clip) / SR, 3), "text": s["text"],
                "words": [{"w": w, "t": round(wt, 3)} for w, wt in words],
            })
            t += len(clip) / SR + GAP
    # each scene runs from its sentence start (minus a beat) to the next one
    for i, s in enumerate(sentences):
        s["sceneStart"] = round(max(0.0, s["start"] - SCENE_TAIL) if i else 0.0, 3)
    for i, s in enumerate(sentences):
        s["sceneEnd"] = sentences[i + 1]["sceneStart"] if i + 1 < len(sentences) else round(t + 0.2, 3)
    cta_start = t + 0.2
    total = cta_start + CTA_LEN

    n = int(total * SR) + SR
    voice = np.zeros((n, 2), np.float32)
    for st, c in clips:
        add(voice, c, st, 1.0)
    vm = reverb(voice[:, 0].copy(), 1.0, 0.08)
    voice = np.stack([vm, vm], 1)

    mus = music(total)[:n]
    fade = np.ones(n)
    fade[: int(1.5 * SR)] = np.linspace(0, 1, int(1.5 * SR))
    fade[-int(2 * SR):] = np.linspace(1, 0, int(2 * SR))
    mus *= fade[:, None]
    fx = np.zeros((n, 2), np.float32)
    for s in sentences:
        for dt, sig in SCENE_SFX.get(s["scene"], []):
            add(fx, sig, s["sceneStart"] + dt, 1.0, pan=rng.uniform(-0.3, 0.3))
        add(fx, whoosh(0.5), s["sceneStart"] - 0.25, 0.6)
    add(fx, chime((79, 84, 88, 91, 96)), cta_start + 0.2, 1.0)

    envv = np.convolve(np.abs(voice[:, 0]), np.ones(2205) / 2205, "same")
    duck = 1 - 0.55 * np.clip(envv / 0.04, 0, 1)
    duck = np.convolve(duck, np.ones(6615) / 6615, "same")[:, None]
    BGM = float(os.environ.get("BGM_LEVEL", "0.3"))
    bgm = mus * duck * BGM + fx * 0.55
    speaking = envv > 0.02
    v_db = 20 * np.log10(np.sqrt(np.mean(voice[speaking, 0] ** 2)) + 1e-9)
    b_db = 20 * np.log10(np.sqrt(np.mean(bgm[speaking, 0] ** 2)) + 1e-9)
    print(f"voice is {v_db - b_db:.1f} dB above the background while speaking")
    mix = voice + bgm
    mix /= np.max(np.abs(mix)) / 0.89
    out_dir = os.path.join(root, "public", "curiosite")
    os.makedirs(out_dir, exist_ok=True)
    write_wav(os.path.join(out_dir, "mix.wav"), mix[: int(total * SR)])
    tl = {
        "audioFile": "curiosite/mix.wav",
        "durationSeconds": round(total, 3),
        "title": script["title"],
        "sentences": sentences,
        "cta": {"start": round(cta_start, 3), "text": script["cta"]},
    }
    with open(os.path.join(root, "src", "compositions", "curiosite.timeline.json"), "w") as f:
        json.dump(tl, f, ensure_ascii=False, indent=1)
    for s in sentences:
        print(f"{s['sceneStart']:6.2f}-{s['sceneEnd']:6.2f} {s['scene']:10} {s['text'][:50]}")
    print("total", round(total, 2))


if __name__ == "__main__":
    main()
