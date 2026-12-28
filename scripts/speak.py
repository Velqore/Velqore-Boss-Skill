#!/usr/bin/env python3
"""Turn a cast script into a timed, performed voice track with free voices.

    python3 speak.py <film dir> [line ids to redo]

Reads  <film dir>/script.json   {"gap":0.12,"lead":0.1,"tail":0.3,"cast":{...},"lines":[...]}
  cast   : name -> preset from voices/cast.json, or {"voice":"hi-IN-SwaraNeural","rate":-6,"pitch":-10,"melody":1.1,"body":1.0,"wobble":0}
  lines  : {"id":"n1","who":"narrator","say":"text for the voice (native script reads best)","show":"CAPTION WORDS",
            "key":["CHAABI"],"rate":0,"pitch":0,"gap":0.2}      one spoken word per caption word, "_" to swallow one
Writes voice.wav, timeline.json (every word with its start and end) and mouth.json (30 values a second per speaker).
Lines that are already done are kept, so run it again after a dropped connection.
melody widens the pitch movement, body moves the size of the throat (over 1 = smaller, younger), wobble adds an old shake.
"""
import asyncio, json, os, re, subprocess, sys
import numpy as np, soundfile as sf, parselmouth as pm
from parselmouth.praat import call
import edge_tts
SR = 44100; HERE = os.path.dirname(os.path.abspath(__file__)); norm = lambda s: re.sub(r'[।,.?!:;…\-"\s]', '', s.lower())

async def fetch(say, c, rate, pitch):
    for k in range(7):
        try:
            b, w = b'', []
            async for h in edge_tts.Communicate(say, c['voice'], rate=f'{c.get("rate", 0) + rate:+d}%', pitch=f'{c.get("pitch", 0) + pitch:+d}Hz', proxy=os.environ.get('HTTPS_PROXY'), boundary='WordBoundary').stream():
                if h['type'] == 'audio': b += h['data']
                elif h['type'] == 'WordBoundary': w.append((h['text'], h['offset'] / 1e7, (h['offset'] + h['duration']) / 1e7))
            if b: return b, w
        except Exception as e:
            if k == 6: raise
        await asyncio.sleep(1.5 + 2 * k)
    raise RuntimeError('no audio for: ' + say)

def align(say, show, W):
    """give every caption word the time of its spoken word, even when the voice engine splits or joins words"""
    fl = []
    for q, s, e in W:
        p = q.split(); T = sum(len(z) for z in p) or 1; c = s
        for z in p: g = c + (e - s) * len(z) / T; fl.append((norm(z), c, g)); c = g
    out, j = [], 0
    for q in say:
        m = norm(q); hit = next((z for z in range(j, min(j + 4, len(fl))) if fl[z][0] == m), None)
        if hit is not None: out.append(fl[hit][1:]); j = hit + 1; continue
        acc, z = '', j
        while z < len(fl) and len(acc) < len(m): acc += fl[z][0]; z += 1
        if acc == m: out.append((fl[j][1], fl[z - 1][2])); j = z
        else: out.append(fl[min(j, len(fl) - 1)][1:]); j += 1; print('   check timing near', q)
    return [[w, a, b] for w, (a, b) in zip(show, out)]

def perform(a, W, c, keys):
    """wider melody, key words lifted, throat size, age shake"""
    s = pm.Sound(a, SR)
    if c.get('body', 1) != 1: s = call(s, 'Change gender', 65, 500, c['body'], 0, 1, 1); a = s.values[0]
    m = call(s, 'To Manipulation', .01, 65, 500); p = call(m, 'Extract pitch tier'); P = [(call(p, 'Get time from index', k), call(p, 'Get value at index', k)) for k in range(1, call(p, 'Get number of points') + 1)]; hot = [w for w in W if norm(w[0]) in keys]
    if P:
        med = np.median([v for _, v in P]); q = call('Create PitchTier', 'x', 0, len(a) / SR)
        for t, v in P:
            st = 12 * np.log2(v / med) * c.get('melody', 1.2) + c.get('wobble', 0) * np.sin(2 * np.pi * 5.6 * t)
            for w in hot:
                if w[1] - .02 < t < w[2]: st += 1.6 * np.sin(np.pi * np.clip((t - w[1]) / max(.08, w[2] - w[1]), 0, 1)) ** .7
            call(q, 'Add point', t, med * 2 ** (np.clip(st, -10, 12) / 12))
        call([q, m], 'Replace pitch tier'); a2 = call(m, 'Get resynthesis (overlap-add)').values[0]; a = np.pad(a2, (0, max(0, len(a) - len(a2))))[:len(a)]
    t = np.arange(len(a)) / SR; g = np.ones(len(a))
    for w in hot: g *= 1 + .26 * np.clip(np.minimum((t - w[1] + .03) / .04, (w[2] + .02 - t) / .05), 0, 1)
    if c.get('wobble'): g *= 1 + .10 * np.sin(2 * np.pi * 5.6 * t + 1)
    return a * g

def tighten(a, W, mx):
    """no dead air inside a line"""
    for z in range(len(W) - 1, 0, -1):
        g = W[z][1] - W[z - 1][2]
        if g > mx:
            m0 = int((W[z - 1][2] + mx * .55) * SR); cut = int((g - mx) * SR); h = 220
            a = np.r_[a[:m0 - h], a[m0 - h:m0] * np.linspace(1, 0, h) + a[m0 - h + cut:m0 + cut] * np.linspace(0, 1, h), a[m0 + cut:]]
            for y in range(z, len(W)): W[y][1] -= cut / SR; W[y][2] -= cut / SR
    return a

async def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    d = sys.argv[1]; only = set(sys.argv[2:]); S = json.load(open(d + '/script.json')); pre = json.load(open(HERE + '/../voices/cast.json'))['presets']; tmp = d + '/.voice'; os.makedirs(tmp, exist_ok=True); sem = asyncio.Semaphore(3)
    cast = {k: pre[v] if isinstance(v, str) else v for k, v in S['cast'].items()}
    async def one(l):
        f = f"{tmp}/{l['id']}"
        c = cast[l['who']]; sig = json.dumps([l, c, S.get('pause')], sort_keys=True, ensure_ascii=False)
        if l['id'] not in only and all(os.path.exists(f + e) for e in ('.wav', '.json', '.sig')) and open(f + '.sig').read() == sig: return  # finished before with the same text and voice
        say, show = l['say'].split(), l['show'].split()
        if len(say) != len(show): sys.exit(f"{l['id']}: {len(say)} spoken words but {len(show)} caption words (use _ to swallow one)")
        async with sem: b, w = await fetch(l['say'], c, l.get('rate', 0), l.get('pitch', 0))
        open(f + '.mp3', 'wb').write(b); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f + '.mp3', '-ar', str(SR), '-ac', '1', f + '.wav'], check=True); a, _ = sf.read(f + '.wav'); nz = np.where(np.abs(a) > .008)[0]; o = max(0, nz[0] - 200); a = a[o:nz[-1] + 900]
        W = [[x, max(0, s - o / SR), e - o / SR] for x, s, e in align(say, show, w)]; a = tighten(a, W, l.get('pause', S.get('pause', .42))); a = perform(a, W, c, {norm(k) for k in l.get('key', [])}); sf.write(f + '.wav', np.clip(a, -1, 1), SR); json.dump(dict(dur=len(a) / SR, words=W), open(f + '.json', 'w')); open(f + '.sig', 'w').write(sig)
    await asyncio.gather(*[one(l) for l in S['lines']])
    t = S.get('lead', .1); L = []; tr = {}
    for l in S['lines']:
        q = json.load(open(f"{tmp}/{l['id']}.json")); w = []
        for x, a, b in q['words']:
            if x == '_': w[-1]['e'] = round(b, 3)
            else: w.append(dict(w=x, s=round(a, 3), e=round(b, 3)))
        L.append(dict(id=l['id'], who=l['who'], s=round(t, 3), dur=round(q['dur'], 3), words=w)); t += q['dur'] + l.get('gap', S.get('gap', .12))
    dur = round((t - S['lines'][-1].get('gap', S.get('gap', .12)) + S.get('tail', .3)) * 30) / 30; N = int(dur * SR) + 1; mix = np.zeros(N, np.float32); F = int(round(dur * 30)); mouth = {}
    from scipy.signal import butter, sosfilt
    for l in L:
        a, _ = sf.read(f"{tmp}/{l['id']}.wav", dtype='float32'); a *= .11 / (np.sqrt((a[np.abs(a) > .01] ** 2).mean()) + 1e-6); i = int(l['s'] * SR); a = a[:N - i]; mix[i:i + len(a)] += a; tr.setdefault(l['who'], np.zeros(N, np.float32))[i:i + len(a)] += a
    for k, v in tr.items():
        b = sosfilt(butter(2, [180, 3800], 'band', fs=SR, output='sos'), v); h = SR // 30; r = np.sqrt(np.pad(b, (0, h * F - len(b) if h * F > len(b) else 0))[:h * F].reshape(F, h).__pow__(2).mean(1) + 1e-12); ref = np.percentile(r[r > 1e-3], 88); m = np.clip((r / ref - .10) / .9, 0, 1) ** .7; mouth[k] = [round(float(x), 3) for x in np.maximum(m, np.r_[m[1:], 0] * .45)]
    sf.write(d + '/voice.wav', np.clip(mix, -1, 1), SR); json.dump(dict(dur=dur, L=L), open(d + '/timeline.json', 'w'), indent=1); json.dump(mouth, open(d + '/mouth.json', 'w')); [print(f"{l['s']:6.2f}-{l['s'] + l['dur']:6.2f} {l['who']:9s}", ' '.join(w['w'] for w in l['words'])) for l in L]; print('length', dur)
asyncio.run(main())
