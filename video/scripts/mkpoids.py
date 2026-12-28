import json, subprocess, sys
src, pub, out = sys.argv[1:4]
L = json.load(open(f"{src}/lines.json"))
FPS = 30
t = 3.2  # after the title
lines, verses = [], []
VERSES = {7: ("Jacques 1:3", "Sachant que l'épreuve de votre foi produit la patience.", 5.5),
          12: ("2 Corinthiens 4:17", "Car nos légères afflictions du moment présent produisent pour nous, au delà de toute mesure, un poids éternel de gloire.", 7.5)}
for i, (who, text) in enumerate(L, 1):
    wav = f"poids_{i}.wav"
    subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", f"{src}/l{i}.mp3", "-ar", "48000", "-ac", "1", f"{pub}/{wav}"], check=True)
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{pub}/{wav}"], capture_output=True, text=True).stdout)
    raw = json.load(open(f"{src}/l{i}.json"))
    # attach punctuation from the text to the boundary words
    toks = text.replace(" ?", "\u00a0?").replace("…", "… ").split(" ")
    words, k = [], 0
    for w, s in raw:
        while k < len(toks) and w not in toks[k]:
            k += 1
        shown = toks[k] if k < len(toks) else w
        k += 1
        words.append([shown.replace(" ?", "\u00a0?").strip(), round(s, 2)])
    # glue lone punctuation tokens
    fixed = []
    for w, s in words:
        if fixed and w in ("?", "!", ":", ";"):
            fixed[-1][0] += "\u00a0" + w
        else:
            fixed.append([w, s])
    for tk in toks:
        pass
    lines.append({"who": who, "audio": wav, "from": round(t * FPS), "seconds": round(d, 2), "words": fixed})
    t += d + (0.35 if who == "A" else 0.55)
    if i in VERSES:
        ref, txt, dur = VERSES[i]
        verses.append({"ref": ref, "text": txt, "from": round(t * FPS), "dur": round(dur * FPS)})
        t += dur
t += 4.5
data = {"durationInFrames": round(t * FPS), "lines": lines, "verses": verses}
open(out, "w").write("// Généré par mkpoids.py à partir des voix (temps des mots en secondes).\n"
    "import type { PoidsData } from \"./Poids\";\n\nexport const poidsData: PoidsData = " + json.dumps(data, ensure_ascii=False) + ";\n")
print("duration", round(t, 1))
