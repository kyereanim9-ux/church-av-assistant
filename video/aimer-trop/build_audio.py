"""Pick the best cloned take per sentence, assemble the voiceover, add music + water
ambience, and write timeline.json (word timings, caption pages, mood cues).
Usage: python3 build_audio.py <takes_dir> <out_dir>"""
import json, os, re, sys, subprocess, difflib, glob
import numpy as np
from faster_whisper import WhisperModel

HERE = os.path.dirname(os.path.abspath(__file__))
TAKES, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
SR = 44100
S = json.load(open(os.path.join(HERE, 'script.json')))
wm = WhisperModel('small', compute_type='int8')


def load(path, sr=SR):
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', path, '-f', 's16le', '-ac', '1', '-ar', str(sr), '-'],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768


def norm(s):
    s = s.lower().replace('’', "'")
    s = re.sub(r"[^a-zàâäçéèêëîïôöùûüœ' ]", ' ', s)
    return re.sub(r'\s+', ' ', s).strip()


def trim(x, thr=0.012, pad=0.06):
    idx = np.where(np.abs(x) > thr)[0]
    if not len(idx):
        return x
    a = max(0, idx[0] - int(pad * SR)); b = min(len(x), idx[-1] + int(pad * 1.6 * SR))
    return x[a:b]


def transcribe(x):
    a16 = x[::1] if False else np.interp(np.arange(0, len(x), SR / 16000), np.arange(len(x)), x).astype(np.float32)
    segs, _ = wm.transcribe(a16, language='fr', word_timestamps=True)
    words = []
    for sg in segs:
        for w in sg.words:
            words.append((w.word.strip(), w.start, w.end))
    return words


def pitchvar(x):
    # spread of the voice melody in semitones: flat (robotic) takes score low
    y = np.interp(np.arange(0, len(x), SR / 16000), np.arange(len(x)), x).astype(np.float32)
    N = 640; f0 = []
    for i in range(0, len(y) - N, N // 2):
        q = y[i:i + N]
        if np.abs(q).mean() < 0.02: continue
        q = q - q.mean(); c = np.correlate(q, q, 'full')[N - 1:]; k = 40 + np.argmax(c[40:230])
        if c[k] > 0.45 * c[0]: f0.append(16000 / k)
    if len(f0) < 5: return 0.0
    st = 12 * np.log2(np.array(f0) / np.median(f0)); st = st[np.abs(st) < 8]
    return float(np.std(st))


# ---------- choose takes ----------
chosen = []
report = []
for i, s in enumerate(S):
    best = None
    forced = os.path.join(TAKES, f's{i:02d}_9.wav')
    for f in ([forced] if os.path.exists(forced) else sorted(glob.glob(os.path.join(TAKES, f's{i:02d}_*.wav')))):
        x = trim(load(f))
        words = transcribe(x)
        heard = norm(' '.join(w[0] for w in words))
        score = difflib.SequenceMatcher(None, heard, norm(s['t'])).ratio()
        # penalise takes that run long for their text (rambling / artefacts)
        dur = len(x) / SR; cps = len(s['t']) / max(dur, 0.1)
        if cps < 9: score -= 0.1
        pv = pitchvar(x)
        if score >= 0.96: score += 0.06 * min(pv, 3.5)
        if best is None or score > best[0]:
            best = (score, f, x, words, heard)
    chosen.append(best)
    report.append({'i': i, 'score': round(best[0], 3), 'file': os.path.basename(best[1]), 'heard': best[4], 'want': s['t'], 'pv': round(pitchvar(best[2]), 2)})
json.dump(report, open(os.path.join(OUT, 'qc.json'), 'w'), ensure_ascii=False, indent=1)
for r in report:
    print(f"{r['i']:2d} {r['score']:.2f} pv={r['pv']} {r['file']} | {r['heard']}")

# ---------- assemble voice ----------
LEAD = 0.25
voice = [np.zeros(int(LEAD * SR), np.float32)]
t = LEAD
sent_times, all_words = [], []
for i, (s, (score, f, x, words, heard)) in enumerate(zip(S, chosen)):
    start = t
    # map script words onto heard word timings
    sw = [w for w in s['t'].replace('« ', '«').replace(' »', '»').split(' ') if w]
    hw = [norm(w[0]) for w in words]
    sm = difflib.SequenceMatcher(None, [norm(w) for w in sw], hw)
    times = [None] * len(sw)
    for a, b, n in sm.get_matching_blocks():
        for k in range(n):
            times[a + k] = (words[b + k][1], words[b + k][2])
    dur = len(x) / SR
    # fill gaps by interpolation on character position
    for k in range(len(sw)):
        if times[k] is None:
            prev = next((times[j][1] for j in range(k - 1, -1, -1) if times[j]), 0.0)
            nxt = next((times[j][0] for j in range(k + 1, len(sw)) if times[j]), dur)
            gap = [j for j in range(k, len(sw)) if times[j] is None]
            gap = gap[:next((n for n, j in enumerate(gap) if j != k + n), len(gap))]
            step = (nxt - prev) / (len(gap))
            for n, j in enumerate(gap):
                times[j] = (prev + n * step, prev + (n + 1) * step)
    for w, (a, b) in zip(sw, times):
        all_words.append({'w': w.replace('«', '«\u00a0').replace('»', '\u00a0»'), 's': round(start + a, 3), 'e': round(start + b, 3), 'sent': i})
    fl = int(0.012 * SR); x = x.copy(); x[:fl] *= np.linspace(0, 1, fl); x[-fl:] *= np.linspace(1, 0, fl)
    voice.append(x)
    t += dur
    sent_times.append((start, t))
    p = np.zeros(int(s.get('pause', 0.5) * SR), np.float32)
    voice.append(p); t += len(p) / SR
voice = np.concatenate(voice)
total = len(voice) / SR + 1.0
open(os.path.join(OUT, 'voice_raw.wav'), 'wb').close()
import wave
def save(path, y, ch=1):
    y = np.clip(y, -1, 1)
    with wave.open(path, 'wb') as w:
        w.setnchannels(ch); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((y * 32767).astype(np.int16).tobytes())
save(os.path.join(OUT, 'voice_raw.wav'), voice)

# polish the voice: gentle EQ, de-ess, compression, a touch of room
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', os.path.join(OUT, 'voice_raw.wav'), '-af',
                'highpass=f=75,equalizer=f=180:t=q:w=1.2:g=2,equalizer=f=3200:t=q:w=1.5:g=1.5,'
                'deesser=i=0.4,acompressor=threshold=-22dB:ratio=2:attack=15:release=200:makeup=2,'
                'loudnorm=I=-16:TP=-1.5:LRA=9',
                '-ar', str(SR), os.path.join(OUT, 'voice.wav')], check=True)
voice = load(os.path.join(OUT, 'voice.wav'))

# ---------- music + ambience ----------
N = int(total * SR); tt = np.arange(N) / SR
mood_at = {}
for i, s in enumerate(S):
    if 'mood' in s:
        mood_at[s['mood']] = round(sent_times[i][0], 3)
rng = np.random.default_rng(3)


def note(f): return 440 * 2 ** ((f - 69) / 12)
chords = [[50, 57, 62, 66, 69], [47, 54, 59, 62, 66], [43, 50, 55, 59, 62, 69], [45, 52, 57, 61, 64]]  # D, Bm, G, A
music = np.zeros(N, np.float32)
bar = 4.8
for ci in range(int(total / bar) + 1):
    ch = chords[ci % 4]; t0 = ci * bar
    a = int(t0 * SR); b = min(N, int((t0 + bar + 2.0) * SR))
    if a >= N: break
    seg = tt[a:b] - t0
    envl = np.clip(seg / 1.6, 0, 1) * np.clip((bar + 2.0 - seg) / 2.0, 0, 1)
    for k, m in enumerate(ch):
        f = note(m)
        v = (np.sin(2 * np.pi * f * seg + k) + 0.18 * np.sin(2 * np.pi * f * 2 * seg + k))
        music[a:b] += (0.035 / len(ch)) * envl * v * (1 + 0.15 * np.sin(2 * np.pi * 0.2 * seg + k))
    # sparse felt-piano notes
    for j in range(3):
        nt = t0 + 0.4 + j * 1.6 + rng.uniform(0, 0.3)
        m = ch[rng.integers(1, len(ch))] + 12
        pa = int(nt * SR); pb = min(N, pa + int(3.5 * SR))
        if pa >= N: continue
        ps = tt[pa:pb] - nt; f = note(m)
        pv = np.clip(ps / 0.008, 0, 1) * np.exp(-ps * 1.4) * (np.sin(2 * np.pi * f * ps) + 0.4 * np.sin(2 * np.pi * 2 * f * ps) * np.exp(-ps * 3))
        music[pa:pb] += 0.022 * pv
# swell for rise/full, thinner during dim
def ramp(t0, d): return np.clip((tt - t0) / d, 0, 1) if t0 is not None else np.zeros(N)
level = 1.0 - 0.35 * ramp(mood_at.get('dim'), 2) * (1 - ramp(mood_at.get('mend'), 3)) + 0.45 * ramp(mood_at.get('rise'), 6)
music *= level.astype(np.float32)
# ambience: soft low lapping water (no hiss) + real dawn birdsong if available
wn = rng.standard_normal(N).astype(np.float32)
from numpy.fft import rfft, irfft
spec = rfft(wn); fr = np.fft.rfftfreq(N, 1 / SR)
spec *= (1 / (1 + (fr / 350) ** 8)) * (fr > 50)          # steep low-pass: no high hiss
water = irfft(spec, N).astype(np.float32)
water /= np.abs(water).max() + 1e-9
laps = np.zeros(N, np.float32)                            # gentle irregular laps against the pier
tl_ = 0.0
while tl_ < total:
    tl_ += rng.uniform(1.6, 3.2); a = int(tl_ * SR); d = int(rng.uniform(0.8, 1.5) * SR)
    if a + d >= N: break
    e = np.sin(np.linspace(0, np.pi, d)) ** 2
    laps[a:a + d] = np.maximum(laps[a:a + d], e * rng.uniform(0.5, 1.0))
water *= 0.03 * (0.25 + 0.75 * laps)
birds_path = os.path.join(HERE, 'amb_birds.wav')
if os.path.exists(birds_path):
    b = load(birds_path)
    b = np.tile(b, int(np.ceil(N / len(b))) + 1)[:N]
    b = b / (np.sqrt(np.mean(b ** 2)) + 1e-9) * 0.012       # quiet, far away
    water = water + b.astype(np.float32)
# duck music under speech
venv = np.convolve(np.abs(voice), np.ones(int(0.25 * SR)) / int(0.25 * SR), 'same')
venv = np.pad(venv, (0, max(0, N - len(venv))))[:N]
venv = np.convolve(venv, np.ones(int(0.4 * SR)) / int(0.4 * SR), 'same')
duck = 1 - 0.3 * np.clip(venv / 0.05, 0, 1)
bed = music * duck + water
v = np.pad(voice, (0, max(0, N - len(voice))))[:N]
mix = v + bed
# fade tail
fo = int(1.2 * SR); mix[-fo:] *= np.linspace(1, 0, fo)
save(os.path.join(OUT, 'mix_pre.wav'), mix)
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', os.path.join(OUT, 'mix_pre.wav'),
                '-af', 'loudnorm=I=-14:TP=-1.2:LRA=9', '-ar', str(SR), '-ac', '2', os.path.join(OUT, 'mix.wav')], check=True)

# ---------- caption pages ----------
pages = []
for i in range(len(S)):
    if S[i].get('nocap'):
        continue
    ws = [w for w in all_words if w['sent'] == i]
    chunk = []
    for k, w in enumerate(ws):
        chunk.append(w)
        brk = i > 0 and len([c for c in chunk if re.search(r'\w', c['w'])]) >= 6 or i > 0 and (len(chunk) >= 3 and re.search(r'[,.…?]$', w['w']) and k < len(ws) - 1)
        if brk or k == len(ws) - 1:
            pages.append({'start': round(chunk[0]['s'] - 0.08, 3), 'words': chunk}); chunk = []
for k, p in enumerate(pages):
    nxt = pages[k + 1]['start'] if k + 1 < len(pages) else total
    p['end'] = round(min(nxt, p['words'][-1]['e'] + 1.2), 3)
pages[0]['start'] = 0.0  # the hook is on screen from the very first frame
last = len(S) - 1
tl = {'duration': round(total, 3), 'audio': os.path.abspath(os.path.join(OUT, 'mix.wav')), 'moods': mood_at,
      'refAt': None, 'refText': '',
      'verse': next(({'at': round(sent_times[k][0] - 0.2, 3), 'text': S[k]['verseText'], 'ref': S[k]['verseRef']}
                     for k in range(len(S)) if S[k].get('verseText')), None), 'pages': pages}
json.dump(tl, open(os.path.join(OUT, 'timeline.json'), 'w'), ensure_ascii=False)
print('duration', round(total, 2), 'moods', mood_at)
