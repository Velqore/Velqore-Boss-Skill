#!/usr/bin/env python3
"""Turn ONE acted recording of a whole dialogue (a person, or an expressive voice engine) into a tight, timed voice track.

    python3 take_voice.py <film dir> take.mp3 words.json

script.json  every line needs "take": [start, length] in seconds of the recording, besides id, who, say and show.
             "voice_fix": {"dadi": {"pitch": 0.84, "body": 0.95}}   pitch factor and throat size per person (optional, small steps only)
             "speed": 1.1   "pause": 0.12 longest pause inside a line   "gap" between lines, per line or for all
words.json   [["word", start, end], ...] for the whole recording, from faster-whisper with word_timestamps
Writes voice.wav, timeline.json and mouth.json, the same files as speak.py.
Why: a voice engine that hears the whole scene acts much better than one that gets single lines, but it leaves long pauses. Those are cut here.
"""
import json, os, re, subprocess, sys
from difflib import SequenceMatcher
import numpy as np, soundfile as sf, parselmouth as pm
from parselmouth.praat import call
from scipy.signal import butter, sosfilt
SR = 44100; norm = lambda s: re.sub(r'[।,.?!:;…\-"\s़]', '', s.lower()); LAT = {'hormuz': 'होर्मुस', 'gas': 'गैस', 'india': 'इंडिया', 'america': 'अमेरिका', 'import': 'इंपोर्ट', 'delhi': 'दिल्ली', 'june': 'जून', 'video': 'वीडियो', 'boss': 'बॉस', 'skill': 'स्किल', 'camera': 'कैमरा', 'light': 'लाइट', 'motion': 'मोशन', 'comment': 'कॉमेंट', 'percent': '%', 'छह': '6', 'चौंतीस': '34', 'नौ': '9', 'सौ': '4', 'बयालीस': '2'}
like = lambda a, b: max(SequenceMatcher(None, a, b).ratio(), SequenceMatcher(None, norm(LAT.get(a, a)), b).ratio())

def match(A, B):
    """order-keeping alignment of the written words A to the heard words B; missing ones get None"""
    n, m = len(A), len(B); D = np.zeros((n + 1, m + 1)); G = -.35; D[:, 0] = np.arange(n + 1) * G; D[0] = np.arange(m + 1) * G; S = [[like(a, b) * 2 - .7 for b in B] for a in A]
    for i in range(1, n + 1):
        for j in range(1, m + 1): D[i, j] = max(D[i - 1, j - 1] + S[i - 1][j - 1], D[i - 1, j] + G, D[i, j - 1] + G)
    out, i, j = [None] * n, n, m
    while i and j:
        if abs(D[i, j] - D[i - 1, j - 1] - S[i - 1][j - 1]) < 1e-9: out[i - 1] = j - 1; i -= 1; j -= 1
        elif abs(D[i, j] - D[i - 1, j] - G) < 1e-9: i -= 1
        else: j -= 1
    return out

def main():
    if len(sys.argv) < 4: sys.exit(__doc__)
    d, rec, wf = sys.argv[1:4]; S = json.load(open(d + '/script.json')); H = json.load(open(wf)); sp = S.get('speed', 1.); mx = S.get('pause', .12); tmp = d + '/.voice'; os.makedirs(tmp, exist_ok=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', rec, '-ar', str(SR), '-ac', '1', tmp + '/take.wav'], check=True); A, _ = sf.read(tmp + '/take.wav'); flat = [(l, k, w) for l in S['lines'] for k, w in enumerate(l['say'].split())]; M = match([norm(w) for _, _, w in flat], [norm(h[0]) for h in H]); T = {}
    for (l, k, _), j in zip(flat, M): T.setdefault(l['id'], []).append(None if j is None else H[j][1:])
    L, t, parts = [], S.get('lead', .1), []
    for l in S['lines']:
        s, n = l['take']; a = A[int(s * SR):int((s + n) * SR)].copy(); W = T[l['id']]; show = l['show'].split(); assert len(W) == len(show), f"{l['id']}: {len(W)} spoken, {len(show)} caption words"
        W = [None if w is None else [np.clip(w[0] - s, 0, n), np.clip(w[1] - s, 0, n)] for w in W]
        for i, w in enumerate(W):  # words the recogniser missed share the space between their neighbours
            if w is None: p = next((W[j][1] for j in range(i - 1, -1, -1) if W[j]), 0); q = next((W[j][0] for j in range(i + 1, len(W)) if W[j]), n); r = next((j for j in range(i, len(W)) if W[j]), len(W)) - i; W[i] = [p, p + max(.06, (q - p) / max(1, r))]
        h = 441; e = 20 * np.log10(np.sqrt((a[:len(a) // h * h].reshape(-1, h) ** 2).mean(1)) + 1e-6); on = e > e.max() - 32; g = np.flatnonzero(on); keep = np.zeros(len(e), bool); keep[max(0, g[0] - 2):g[-1] + 6] = True; i = g[0]
        while i < g[-1]:  # cut every pause down to mx
            if not on[i]:
                j = i
                while not on[j]: j += 1
                x = j - i - int(mx * 100)
                if x > 3: keep[i + int(mx * 55):i + int(mx * 55) + x] = False
                i = j
            i += 1
        run = np.flatnonzero(np.diff(np.r_[0, keep.astype(int), 0])).reshape(-1, 2); out = np.zeros(0); f = 220; new = lambda z: sum(np.clip(z * 100 - p, 0, q - p) for p, q in run) / 100
        for p, q in run:
            c = a[p * h:q * h].copy(); u = np.linspace(0, 1, f); c[:f] *= u; c[-f:] *= u[::-1]
            if len(out): out[-f:] += c[:f]; out = np.r_[out, c[f:]]
            else: out = c
        W = [[new(p), new(q)] for p, q in W]; fix = S.get('voice_fix', {}).get(l['who'], {})
        if fix:
            z = pm.Sound(out, SR); P = call(z, 'To Pitch', 0, 75, 600); med = call(P, 'Get quantile', 0, 0, .5, 'Hertz'); out = call(z, 'Change gender', 75, 600, fix.get('body', 1), med * fix.get('pitch', 1), 1, 1).values[0]
        f1, f2 = f"{tmp}/{l['id']}.a.wav", f"{tmp}/{l['id']}.wav"; sf.write(f1, np.clip(out, -1, 1), SR); v = sp * l.get('speed', 1.); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f1, '-af', f'atempo={v:.3f}', f2], check=True); b, _ = sf.read(f2); w = []
        for k, (p, q) in enumerate(W): W[k] = [p / v, max(q, p + .05) / v]
        for k in range(1, len(W)): W[k][0] = max(W[k][0], W[k - 1][0] + .04)
        for x, (p, q) in zip(show, W):
            if x == '_': w[-1]['e'] = round(q, 3)
            else: w.append(dict(w=x, s=round(p, 3), e=round(q, 3)))
        parts.append((l, b)); L.append(dict(id=l['id'], who=l['who'], s=round(t, 3), dur=round(len(b) / SR, 3), words=w)); t += len(b) / SR + l.get('gap', S.get('gap', .06))
    dur = round((L[-1]['s'] + L[-1]['dur'] + S.get('tail', .3)) * 30) / 30; N = int(dur * SR) + 1; mix = np.zeros(N, np.float32); F = round(dur * 30); tr = {}; mouth = {}
    for q, (l, b) in zip(L, parts): b = b * (.11 * 10 ** (l.get('db', 0) / 20) / (np.sqrt((b[np.abs(b) > .01] ** 2).mean()) + 1e-6)); i = int(q['s'] * SR); b = b[:N - i]; mix[i:i + len(b)] += b; tr.setdefault(l['who'], np.zeros(N, np.float32))[i:i + len(b)] += b
    for k, v in tr.items(): b = sosfilt(butter(2, [180, 3800], 'band', fs=SR, output='sos'), v); h = SR // 30; r = np.sqrt(np.pad(b, (0, max(0, h * F - len(b))))[:h * F].reshape(F, h).__pow__(2).mean(1) + 1e-12); ref = np.percentile(r[r > 1e-3], 88); m = np.clip((r / ref - .10) / .9, 0, 1) ** .7; mouth[k] = [round(float(x), 3) for x in np.maximum(m, np.r_[m[1:], 0] * .45)]
    sf.write(d + '/voice.wav', np.clip(mix, -1, 1), SR); json.dump(dict(dur=dur, L=L), open(d + '/timeline.json', 'w'), indent=1); json.dump(mouth, open(d + '/mouth.json', 'w')); [print(f"{l['s']:6.2f}-{l['s'] + l['dur']:6.2f} {l['who']:6s}", ' '.join(f"{w['w']}@{l['s'] + w['s']:.2f}" for w in l['words'])) for l in L]; print('length', dur)

if __name__ == '__main__': main()
