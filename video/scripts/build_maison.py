"""Music and timeline for "Maison" (La maison qu'on bâtit à deux).

No voice-over: on-screen text and an illustrated house being built, over a
soft hopeful piano (same instruments as Charite). The timeline is the single
source of truth for the video.

Usage (from video/):  python3 scripts/build_maison.py
Writes public/maison/music.wav and src/compositions/maison/maison.timeline.json
"""

import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_aime_moi import reverb  # noqa: E402
from build_charite import bell, felt, soft_strings  # noqa: E402
from build_pas_a_pas_audio import SR, add, env, fast_bp, fast_lp, midi, noise, tone, write_wav  # noqa: E402
from voice_source import speaker  # noqa: E402

# voice-over: "kokoro:ff_siwis" (local, natural), an edge-tts voice name, or "none"
VOICE = os.environ.get("MAISON_VOICE", "kokoro:ff_siwis")
GAP_BEFORE = {"intro1": 0.6, "foundation": 0.7, "step0": 0.9, "twist1": 1.2, "twist2": 0.6, "verse": 1.4, "final": 0.9, "cta": 0.9}
LEAD = 0.35

STEP = 5.6
STEPS = [
    ("sam", "POURVOIR", "Pas seulement payer les factures. Donner du temps, de la présence, de la sécurité.", "walls"),
    ("sam", "PROTÉGER", "Ce n'est pas contrôler. C'est se tenir devant la tempête, pour que les siens dorment en paix.", "roof"),
    ("sam", "GUIDER", "Montrer le chemin en marchant devant… comme Christ, qui a aimé jusqu'à se donner.", "path"),
    ("lea", "NOURRIR", "Voir ce qui n'existe pas encore… et l'arroser quand même.", "garden"),
    ("lea", "BÂTIR", "« La femme sage bâtit sa maison. » Elle en façonne la paix, la chaleur, l'atmosphère.", "lights"),
    ("lea", "RESPECTER", "Parler de lui avec honneur… surtout quand il n'est pas là.", "door"),
    ("lea", "FAIRE CONFIANCE", "Pas un chèque en blanc. Une réponse à un amour qui a fait ses preuves.", "key"),
]
T = {"title": 0.0, "intro1": 4.0, "intro2": 7.2, "intro3": 10.4, "foundation": 13.4, "steps": 17.6}
T["twist1"] = T["steps"] + STEP * len(STEPS) + 0.4
T["twist2"] = T["twist1"] + 3.8
T["verse"] = T["twist2"] + 3.8
T["final"] = T["verse"] + 5.2
T["cta"] = T["final"] + 3.6
TOTAL = T["cta"] + 4.4

BPM = 76
BEAT = 60 / BPM
BAR = 4 * BEAT
KEY = [[48, 52, 55], [43, 47, 50], [45, 48, 52], [41, 45, 48]]  # C G Am F
MOTIF = [[76, 79, 81, 79], [74, 79, 83, 81], [76, 72, 76, 79], [77, 76, 72, 74]]
rng = np.random.default_rng(31)


def knock():
    d = 0.35
    t = np.arange(int(d * SR)) / SR
    return (np.sin(2 * np.pi * (150 + 80 * np.exp(-t * 25)) * t) * np.exp(-t * 14) * 0.5
            + fast_lp(noise(d), 1500)[: len(t)] * np.exp(-t * 30) * 0.15).astype(np.float32)


def voice_timeline(here):
    """Lay the sentences end to end and derive every phase time from the voice."""
    import tempfile

    lines = json.load(open(os.path.join(here, "maison_voice.json")))["sentences"]
    times, clips = {}, []
    t = 1.3
    with tempfile.TemporaryDirectory() as tmp:
        speak = speaker(tmp, VOICE, "-6%", "+0Hz")
        for i, s in enumerate(lines):
            if i:
                t += GAP_BEFORE.get(s["key"], 0.75 if s["key"].startswith("step") else 0.55)
            clip, _ = speak(s["text"])
            clips.append((t, clip))
            times[s["key"]] = 0.0 if s["key"] == "title" else round(t - LEAD, 3)
            t += len(clip) / SR
    times["steps"] = times["step0"]
    step_starts = [times[f"step{i}"] for i in range(len(STEPS))]
    total = t + 3.8
    return times, step_starts, clips, total


def main():
    global T, TOTAL
    here = os.path.dirname(os.path.abspath(__file__))
    root = os.path.dirname(here)
    clips = []
    step_starts = [T["steps"] + i * STEP for i in range(len(STEPS))]
    if VOICE != "none":
        T, step_starts, clips, TOTAL = voice_timeline(here)
    n = int(TOTAL * SR) + SR
    out = np.zeros((n, 2), np.float32)
    lifted = T["verse"] - 0.05
    b = 0
    while b * BAR < TOTAL - 1:
        t0 = b * BAR
        up = 2 if t0 >= lifted else 0
        ch = [m + up for m in KEY[b % 4]]
        intro = t0 < T["steps"] - 0.5
        calm = T["twist1"] - 0.5 <= t0 < lifted
        full = t0 >= lifted
        pad = sum(tone(midi(m), BAR + 1.2) + 0.4 * tone(midi(m + 12), BAR + 1.2) for m in ch) / 5
        fade = np.minimum(1, np.arange(len(pad)) / (1.0 * SR)) * np.minimum(1, np.arange(len(pad))[::-1] / (1.0 * SR))
        add(out, fast_lp((pad * fade).astype(np.float32), 900 + 600 * full), t0, 0.07)
        bass = (tone(midi(ch[0] - 12), BAR) * np.minimum(1, np.arange(int(BAR * SR)) / (0.05 * SR))
                * np.exp(-np.arange(int(BAR * SR)) / SR * 0.8)).astype(np.float32)
        add(out, bass, t0, 0.08)
        arp = [ch[0] + 12, ch[1] + 12, ch[2] + 12, ch[1] + 24, ch[2] + 12, ch[1] + 12, ch[2] + 12, ch[1] + 24]
        for k, m in enumerate(arp):
            if (intro or calm) and k % 2:
                continue
            add(out, felt(m, 2.6), t0 + k * BEAT / 2 + rng.uniform(0, 0.012), 0.045 if k % 2 else 0.055, pan=-0.25 + 0.5 * (k % 2))
        if not intro and not calm:
            for k, m in enumerate(MOTIF[b % 4]):
                add(out, felt(m + up, 2.4, 0.45), t0 + k * BEAT, 0.05 if not full else 0.06, pan=0.1)
        if full:
            add(out, soft_strings([m + 12 for m in ch], BAR + 1.0, 0.07), t0, 1.0)
        b += 1
    # gentle construction knocks and chimes
    add(out, knock(), T["foundation"] + 0.6, 0.6)
    for i in range(len(STEPS)):
        st = step_starts[i]
        add(out, knock(), st + 0.9, 0.45, pan=0.2 * ((i % 3) - 1))
        add(out, bell(84 + [0, 2, 4, 7, 9, 7, 4][i], 1.6) * 0.03, st + 1.2, 1.0)
    for k, m in enumerate([72, 76, 79, 84, 88]):
        add(out, bell(m + 2) * 0.045, T["verse"] - 0.3 + k * 0.11, 1.0, pan=0.2 * (k - 2))

    m = reverb(out.mean(1), 2.4, 0.3)
    mix = np.stack([m, m], 1) * 0.6 + out * 0.6
    fade = np.ones(n)
    fade[: int(1.2 * SR)] = np.linspace(0, 1, int(1.2 * SR))
    tail = int((TOTAL - 3.5) * SR)
    fade[tail:] = np.linspace(1, 0, n - tail)
    mix *= fade[:, None]
    mix /= np.max(np.abs(mix))
    name = "music.wav"
    if clips:
        voice = np.zeros((n, 2), np.float32)
        for st, c in clips:
            add(voice, c, st, 1.0)
        vm = reverb(voice[:, 0].copy(), 1.0, 0.08)
        voice = np.stack([vm, vm], 1)
        envv = np.convolve(np.abs(voice[:, 0]), np.ones(2205) / 2205, "same")
        duck = 1 - 0.55 * np.clip(envv / 0.04, 0, 1)
        duck = np.convolve(duck, np.ones(6615) / 6615, "same")[:, None]
        bgm = mix * duck * float(os.environ.get("BGM_LEVEL", "0.22"))
        speaking = envv > 0.02
        v_db = 20 * np.log10(np.sqrt(np.mean(voice[speaking, 0] ** 2)) + 1e-9)
        b_db = 20 * np.log10(np.sqrt(np.mean(bgm[speaking, 0] ** 2)) + 1e-9)
        print(f"voice is {v_db - b_db:.1f} dB above the music while speaking")
        mix = voice + bgm
        name = "mix.wav"
    mix /= np.max(np.abs(mix)) / 0.89
    out_dir = os.path.join(root, "public", "maison")
    os.makedirs(out_dir, exist_ok=True)
    write_wav(os.path.join(out_dir, name), mix[: int(TOTAL * SR)])
    tl = {
        "audioFile": f"maison/{name}",
        "durationSeconds": round(TOTAL, 3),
        "t": {k: round(v, 3) for k, v in T.items()},
        "stepStarts": [round(x, 3) for x in step_starts],
        "steps": [{"who": w, "word": word, "line": line, "part": part} for w, word, line, part in STEPS],
    }
    os.makedirs(os.path.join(root, "src", "compositions", "maison"), exist_ok=True)
    with open(os.path.join(root, "src", "compositions", "maison", "maison.timeline.json"), "w") as f:
        json.dump(tl, f, ensure_ascii=False, indent=1)
    print({k: round(v, 1) for k, v in T.items()}, "total", round(TOTAL, 1))


if __name__ == "__main__":
    main()
