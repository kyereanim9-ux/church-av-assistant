"""Voice, music and timeline for "Roles" (Ce que la Bible dit vraiment).

Reads scripts/roles_script.json (sections → sentences, some with a verse
card). Voice from voice_source (default: local Kokoro French voice).

Usage (from video/):  KOKORO_DIR=... python3 scripts/build_roles.py
Writes public/roles/mix.wav and src/compositions/roles/roles.timeline.json
"""

import json
import os
import sys
import tempfile

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_aime_moi import reverb  # noqa: E402
from build_charite import bell, felt, soft_strings  # noqa: E402
from build_pas_a_pas_audio import SR, add, fast_lp, midi, tone, write_wav  # noqa: E402
from voice_source import speaker  # noqa: E402

VOICE = os.environ.get("ROLES_VOICE", "kokoro:ff_siwis")
START = 1.2
GAP = 0.5
TITLE_GAP = 0.9  # after the one-word title of a section
SECTION_GAP = 1.4
END_PAD = 3.6
BPM = 70
BEAT = 60 / BPM
BAR = 4 * BEAT
KEY = [[48, 52, 55], [43, 47, 50], [45, 48, 52], [41, 45, 48]]  # C G Am F
rng = np.random.default_rng(41)


def music(total, sections):
    n = int(total * SR) + SR
    out = np.zeros((n, 2), np.float32)
    fin = next(s["start"] for s in sections if s["id"] == "fin")
    b = 0
    while b * BAR < total - 1:
        t0 = b * BAR
        up = 2 if t0 >= fin - 0.05 else 0
        ch = [m + up for m in KEY[b % 4]]
        pad = sum(tone(midi(m), BAR + 1.2) + 0.4 * tone(midi(m + 12), BAR + 1.2) for m in ch) / 5
        fade = np.minimum(1, np.arange(len(pad)) / (1.0 * SR)) * np.minimum(1, np.arange(len(pad))[::-1] / (1.0 * SR))
        add(out, fast_lp((pad * fade).astype(np.float32), 900), t0, 0.07)
        bass = (tone(midi(ch[0] - 12), BAR) * np.minimum(1, np.arange(int(BAR * SR)) / (0.05 * SR))
                * np.exp(-np.arange(int(BAR * SR)) / SR * 0.8)).astype(np.float32)
        add(out, bass, t0, 0.07)
        arp = [ch[0] + 12, ch[1] + 12, ch[2] + 12, ch[1] + 24, ch[2] + 12, ch[1] + 12, ch[2] + 12, ch[1] + 24]
        for k, m in enumerate(arp):
            if k % 2 and t0 < fin:
                continue
            add(out, felt(m, 2.6), t0 + k * BEAT / 2 + rng.uniform(0, 0.012), 0.05, pan=-0.25 + 0.5 * (k % 2))
        if t0 >= fin:
            add(out, soft_strings([m + 12 for m in ch], BAR + 1.0, 0.06), t0, 1.0)
        b += 1
    for s in sections[1:]:
        for k, m in enumerate([84, 88, 91]):
            add(out, bell(m, 1.6) * 0.03, s["start"] + 0.1 + k * 0.08, 1.0, pan=0.2 * (k - 1))
    m = reverb(out.mean(1), 2.4, 0.3)
    mix = np.stack([m, m], 1) * 0.6 + out * 0.6
    return mix / np.max(np.abs(mix))


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    root = os.path.dirname(here)
    # ROLES_SCRIPT / ROLES_NAME let the same builder make the short version
    name = os.environ.get("ROLES_NAME", "roles")
    script = json.load(open(os.path.join(here, os.environ.get("ROLES_SCRIPT", "roles_script.json"))))
    sections, clips = [], []
    t = START
    with tempfile.TemporaryDirectory() as tmp:
        speak = speaker(tmp, VOICE, "-6%", "+0Hz")
        for k, sec in enumerate(script["sections"]):
            if k:
                t += SECTION_GAP
            out = {k2: sec[k2] for k2 in ("id", "who", "title", "icon")}
            out["start"] = round(t - 0.4, 3)
            out["sentences"] = []
            for j, s in enumerate(sec["sentences"]):
                clip, _ = speak(s["text"])
                clips.append((t, clip))
                item = {"text": s["text"], "start": round(t, 3), "end": round(t + len(clip) / SR, 3)}
                if "verse" in s:
                    item["verse"] = s["verse"]
                if "i" in s:
                    item["i"] = s["i"]  # position in the full script, for the scene timing
                out["sentences"].append(item)
                t += len(clip) / SR + (TITLE_GAP if (j == 0 and sec["title"]) else GAP)
            sections.append(out)
    for i, s in enumerate(sections):
        s["end"] = sections[i + 1]["start"] if i + 1 < len(sections) else round(t + END_PAD, 3)
    total = t + END_PAD

    n = int(total * SR) + SR
    voice = np.zeros((n, 2), np.float32)
    for st, c in clips:
        add(voice, c, st, 1.0)
    vm = reverb(voice[:, 0].copy(), 1.0, 0.06)
    voice = np.stack([vm, vm], 1)
    mus = music(total, sections)[:n]
    fade = np.ones(n)
    fade[: int(1.2 * SR)] = np.linspace(0, 1, int(1.2 * SR))
    fade[-int(3 * SR):] = np.linspace(1, 0, int(3 * SR))
    mus *= fade[:, None]
    envv = np.convolve(np.abs(voice[:, 0]), np.ones(2205) / 2205, "same")
    duck = 1 - 0.5 * np.clip(envv / 0.04, 0, 1)
    duck = np.convolve(duck, np.ones(6615) / 6615, "same")[:, None]
    bgm = mus * duck * float(os.environ.get("BGM_LEVEL", "0.19"))
    speaking = envv > 0.02
    v_db = 20 * np.log10(np.sqrt(np.mean(voice[speaking, 0] ** 2)) + 1e-9)
    b_db = 20 * np.log10(np.sqrt(np.mean(bgm[speaking, 0] ** 2)) + 1e-9)
    print(f"voice is {v_db - b_db:.1f} dB above the music while speaking")
    mix = voice + bgm
    mix /= np.max(np.abs(mix)) / 0.89
    os.makedirs(os.path.join(root, "public", name), exist_ok=True)
    write_wav(os.path.join(root, "public", name, "mix.wav"), mix[: int(total * SR)])
    os.makedirs(os.path.join(root, "src", "compositions", "roles"), exist_ok=True)
    tl = {"audioFile": f"{name}/mix.wav", "durationSeconds": round(total, 3), "title": script["title"], "sections": sections}
    with open(os.path.join(root, "src", "compositions", "roles", f"{name}.timeline.json"), "w") as f:
        json.dump(tl, f, ensure_ascii=False, indent=1)
    for s in sections:
        print(f"{s['start']:6.1f}-{s['end']:6.1f} {s['id']}")
    print("total", round(total, 1))


if __name__ == "__main__":
    main()
