"""Soft synthesised sound for a film: effects, instruments, room, mix. No samples, nothing to license, no loud bangs.

    from soundkit import Kit
    k = Kit('examples/chaabi')            # reads timeline.json and voice.wav
    k.fx(k.pop(), k.word('n1', 'chaabi'), .06)
    k.bars(6, [(k.Dm, dict(pad=.8, bs=.6))])
    k.finish('audio.wav')                 # -14 LUFS, true peak under -1.5 dB
Gains in fx() are small on purpose: .03 is a detail, .08 is clearly there, .2 is the biggest hit you should need.
"""
import json, os, re, subprocess
from functools import lru_cache
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, oaconvolve, resample_poly
SR = 48000; pi2 = 2 * np.pi; U = lambda d: np.arange(int(d * SR)) / SR; midi = lambda m: 440 * 2 ** ((m - 69) / 12); flt = lambda x, k, a, o=2: sosfilt(butter(o, a, k, fs=SR, output='sos'), x); env = lambda u, d, a, r: np.minimum(1, u / a) * np.minimum(1, np.maximum(0, d - u) / r)

class Kit:
    Dm, Bb, Gm, A7, F, C, Am, Em = [50, 57, 62, 65], [46, 58, 62, 65], [43, 58, 62, 67], [45, 57, 61, 64], [41, 57, 60, 65], [48, 55, 60, 64], [45, 57, 60, 64], [40, 55, 59, 64]; D, G, A, Bm = [50, 57, 62, 66], [43, 59, 62, 67], [45, 57, 61, 64], [47, 59, 62, 66]
    def __init__(s, d, tail=3.0, seed=11):
        s.dir = d; s.T = json.load(open(d + '/timeline.json')); s.dur = s.T['dur']; s.n = int((s.dur + tail) * SR); s.N = int(s.dur * SR); s.rs = np.random.default_rng(seed); s.sfx, s.sfx_r, s.mus, s.mus_r, s.amb = (np.zeros((s.n, 2), np.float32) for _ in range(5)); s.L = {l['id']: l for l in s.T['L']}
        s.vo = np.zeros(s.n, np.float32); v = d + '/voice.wav'
        if os.path.exists(v):
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', v, '-af', 'highpass=f=75,equalizer=f=150:t=q:w=0.9:g=2.5,equalizer=f=420:t=q:w=1.1:g=-2,equalizer=f=3400:t=q:w=0.9:g=3,equalizer=f=10500:t=q:w=0.7:g=2,deesser=i=0.35,acompressor=threshold=-24dB:ratio=3:attack=6:release=90:makeup=3,acompressor=threshold=-14dB:ratio=5:attack=2:release=50:makeup=2,asoftclip=type=tanh:threshold=0.95', '-ar', str(SR), '-ac', '1', d + '/.vo.wav'], check=True); x = sf.read(d + '/.vo.wav', dtype='float32')[0][:s.n]; s.vo[:len(x)] = x
    def line(s, i): return s.L[i]['s']
    def end(s, i): return s.L[i]['s'] + s.L[i]['dur']
    def word(s, i, w, k=0):
        m = [q for q in s.L[i]['words'] if re.sub(r'[.,?!]+$', '', q['w']).lower() == w.lower()]
        if not m: raise KeyError(f'no word {w} in {i}')
        return s.L[i]['s'] + m[min(k, len(m) - 1)]['s']
    def put(s, b, x, t, g, pan=0.):
        i = int(t * SR)
        if i < 0: x = x[-i:]; i = 0
        x = x[:max(0, s.n - i)]
        if len(x): b[i:i + len(x), 0] += x * g * np.sqrt(.5 * (1 - pan)) * 1.414; b[i:i + len(x), 1] += x * g * np.sqrt(.5 * (1 + pan)) * 1.414
    def fx(s, x, t, g=.05, pan=0., wet=.25): s.put(s.sfx, x, t, g, pan); s.put(s.sfx_r, x, t, g * wet, pan)
    # ---- effects: every one starts softly, none has a hard crack
    def wash(s, d, lo, hi, at=.25): x = flt(s.rs.standard_normal(int(d * SR)), 'band', [lo, hi]); u = U(d)[:len(x)] / d; return x / x.std() * np.minimum(1, u / at) ** 1.5 * (1 - u) ** 1.8
    def whoosh(s, d=.55): return s.wash(d, 350, 3600, .55)
    def bell(s, q=880, d=1.6): u = U(d); return sum(a * np.sin(pi2 * q * k * u) * np.exp(-u * r) for k, a, r in ((1, 1, 2.6), (2.01, .45, 4), (3.02, .2, 7), (4.2, .08, 10))) * np.minimum(1, u / .004) * np.minimum(1, (d - u) / .2)
    def clink(s, q=1800): u = U(.35); return sum(np.sin(pi2 * q * k * u) * np.exp(-u * (16 + 9 * k)) / k for k in (1, 2.76, 5.4)) * np.minimum(1, u / .002)
    def tick(s, q=1500, d=.09): u = U(d); return (np.sin(pi2 * q * u) + .5 * np.sin(pi2 * q * 1.52 * u)) * np.exp(-u * 70) * np.minimum(1, u / .0015)
    def pop(s, a=320, b=760, d=.13): u = U(d); q = a + (b - a) * np.minimum(1, u / .06); return np.sin(pi2 * np.cumsum(q) / SR) * np.exp(-u * 26) * np.minimum(1, u / .004)
    def thud(s, q=88, d=.45): u = U(d); return np.sin(pi2 * np.cumsum(q * (1 + .5 * np.exp(-u * 26))) / SR) * np.exp(-u * 11) * np.minimum(1, u / .010)
    def creak(s, d=1.1, q=128): u = U(d); return sum(np.sin(pi2 * (q * h + 15 * np.sin(pi2 * 1.7 * u)) * u) / h for h in (1, 2.3, 3.6)) * np.sin(np.pi * u / d) ** 2
    def slide(s, a, b, d): u = U(d); return np.sin(pi2 * np.cumsum(a * (b / a) ** (u / d)) / SR) * env(u, d, .03, .12)
    def wood(s, d=.8): x = flt(s.rs.standard_normal(int(d * SR)), 'band', [160, 900]); u = U(d)[:len(x)] / d; return x / x.std() * np.sin(np.pi * u) ** .7 * (.6 + .4 * np.sin(pi2 * 17 * u * d))  # a drawer sliding
    def paper(s, d=.25): x = flt(s.rs.standard_normal(int(d * SR)), 'band', [1800, 7800]); u = U(d)[:len(x)]; return x / x.std() * np.exp(-u * 16) * np.minimum(1, u / .012)
    def cut(s, t, size=1., before=.22, after=.55, g=.11, hi=True):
        """the sound of an edit, measured in samples 02-04: air that rushes up to the cut, a soft thump under 110 Hz exactly on it, a wide tail behind it"""
        d = before + after; n = int(d * SR); u = np.arange(n) / SR; e = np.where(u < before, (u / before) ** 2.6, np.exp(-(u - before) / (after * .30)))
        for ch, pan in ((0, -.85), (1, .85)):
            a = flt(s.rs.standard_normal(n), 'band', [240, 2400]); b = flt(s.rs.standard_normal(n), 'band', [2400, 7600]); x = a / a.std() * .7 + (b / b.std() * .5 * np.clip(u / before, 0, 1) if hi else 0); s.fx(x * e, t - before, .055 * size, pan, .30)
        s.fx(s.thud(58, .55), t - .012, g * size, 0, .35)
    def rise(s, t0, t1, g=.03): d = t1 - t0; x = flt(s.rs.standard_normal(int(d * SR)), 'band', [500, 6000]); u = U(d)[:len(x)] / d; s.fx(x / x.std() * u ** 3, t0, g, 0, .5)
    def air(s, lo=200, hi=1800, g=.01, a=0, b=None, seed=5):
        """a quiet bed: room tone, wind, birds far away"""
        b = b or s.dur; x = flt(np.random.default_rng(seed).standard_normal(s.n), 'band', [lo, hi]); u = np.arange(s.n) / SR; x = x / x.std() * (.7 + .3 * np.sin(pi2 * u / 3.7)) * np.clip(np.minimum((u - a) / .3, (b - u) / .3), 0, 1) * g; s.amb[:, 0] += x; s.amb[:, 1] += np.roll(x, 2400)
    # ---- instruments
    @lru_cache(None)
    def pad(s, m, d, br=1.7): u = U(d); x = sum(np.sin(pi2 * midi(m) * h * (1 + dt) * u + h * dt * 900) / h ** br for dt in (-.0035, 0, .0032) for h in range(1, 8)); return flt(x, 'low', 1100) * env(u, d, min(1.1, d * .3), min(1.4, d * .35)) * .10
    @lru_cache(None)
    def pluck(s, m, d=1.9): u = U(d); q = midi(m); return sum((np.sin(pi2 * q * h * u) + .6 * np.sin(pi2 * q * h * 1.0022 * u)) * np.exp(-u * (2.2 + 1.5 * h)) / h ** 1.1 for h in range(1, 8)) * np.minimum(1, u / .003) * env(u, d, .003, .25) * .22
    @lru_cache(None)
    def bass(s, m, d): u = U(d); q = midi(m); return (np.sin(pi2 * q * u) + .30 * np.sin(2 * pi2 * q * u) + .10 * np.sin(3 * pi2 * q * u)) * env(u, d, .018, min(.4, d * .5)) * np.exp(-u * .9) * .5
    @lru_cache(None)
    def ost(s, m, d=.30): u = U(d); q = midi(m); return flt(sum(np.sin(pi2 * q * h * u) / h ** 1.25 for h in range(1, 11)), 'low', 1700) * np.exp(-u * 11) * np.minimum(1, u / .010) * .22
    @lru_cache(None)
    def tabla(s, hi=0, k=0): return (lambda u: np.sin(pi2 * np.cumsum(78 + (34 + k * 14) * np.exp(-u * (9 if k else 22))) / SR) * np.exp(-u * 8.5) * np.minimum(1, u / .006) * .55)(U(.42)) if not hi else (lambda u: (np.sin(pi2 * (392 + 40 * k) * u) + .45 * np.sin(pi2 * (392 + 40 * k) * 2.02 * u)) * np.exp(-u * 24) * np.minimum(1, u / .0025) * .26)(U(.22))
    @lru_cache(None)
    def shaker(s, k=0): x = flt(np.random.default_rng(k).standard_normal(int(.07 * SR)), 'high', 5200); return x * np.exp(-U(.07) * 55) * .05
    @lru_cache(None)
    def tanpura(s, m, d=5.2): u = U(d); q = midi(m); return sum(np.sin(pi2 * q * h * u) * np.exp(-u * (.35 + .10 * h)) * (1 + .6 * np.sin(pi2 * .35 * h * u + h)) / h ** .8 for h in range(1, 13)) * env(u, d, .02, 1.2) * .060
    def note(s, x, t, g=1, pan=0, wet=.35): s.put(s.mus, x, t, g, pan); s.put(s.mus_r, x, t, g * wet, pan)
    def bars(s, n, plan, tune=None, trans=0, start=0., length=None):
        """n bars that fill the film exactly (so a loop has no seam). plan: [(chord, {pad,bs,ost,tune,tb,shk,tan: loudness})], last one repeats"""
        bar = (length or s.dur) / n; b = bar / 4
        for k in range(n):
            c, o = plan[min(k, len(plan) - 1)]; g = lambda q: o.get(q, 0); t0 = start + k * bar
            if g('pad'): [s.note(s.pad(m + trans, round(bar + .9, 2)), t0, .85 * g('pad'), (j - 1.5) * .35) for j, m in enumerate(c)]
            if g('bs'): [s.note(s.bass((c[0] - 12 if c[0] > 47 else c[0]) + trans, round(b * 1.3, 2)), t0 + q * b, .42 * g('bs'), 0, .05) for q in (0, 1.5, 2.5)]
            if g('ost'): [s.note(s.ost((c[0] + 12, c[1], c[0] + 12, c[2], c[0] + 12, c[1], c[3], c[2])[q] + trans), t0 + q * b / 2, .42 * g('ost') * (1 if q % 2 == 0 else .7), (-.3, .3)[q % 2], .25) for q in range(8)]
            if g('tune') and tune: [s.note(s.pluck(m + trans), t0 + q * b / 2, .36 * g('tune') * (1 if q % 2 == 0 else .75), .25 * np.sin(q + k), .55) for q in range(8) for m in [tune[(k * 8 + q) % len(tune)]] if m]
            if g('tb'): [s.note(s.tabla(h, kk), t0 + q * b, .34 * g('tb') * v, .1, .18) for q, h, kk, v in ((0, 0, 1, 1), (.75, 1, 0, .6), (1, 1, 1, .9), (1.5, 1, 0, .6), (2, 0, 0, .8), (2.5, 1, 1, .9), (3, 1, 0, .7), (3.5, 0, 1, .6), (3.75, 1, 1, .5))]
            if g('shk'): [s.note(s.shaker(q % 4), t0 + q * b / 2, .55 * g('shk') * (1 if q % 2 else .55), .4, .1) for q in range(8)]
            if g('tan'): [s.note(s.tanpura(m + trans), t0 + j * b, .62 * g('tan'), (-.5, .5)[j % 2], .3) for j, m in enumerate((45, 50, 50, 38))]
    def hole(s, a, b, to=0., r=.25):
        """silence is an instrument: clear the music before a punchline"""
        i, j, q = int(a * SR), int(b * SR), int(r * SR); e = np.ones(s.n, np.float32); e[i:j] = to; e[max(0, i - q):i] = np.linspace(1, to, min(q, i)); e[j:j + q] = np.linspace(to, 1, len(e[j:j + q])); s.mus *= e[:, None]; s.mus_r *= e[:, None]
    def finish(s, out='audio.wav', lufs=-14., score=-9.5, effects=-10.5, room=-19., loop=False):
        """score, effects and room are levels in dB under the voice"""
        ir = np.random.default_rng(3).standard_normal((int(2.3 * SR), 2)) * np.exp(-U(2.3) * 2.9)[:, None]; ir = np.stack([flt(ir[:, c], 'band', [180, 5200]) for c in range(2)], 1); ir[:int(.012 * SR)] = 0; ir /= np.sqrt((ir ** 2).sum(0)); rev = lambda b: np.stack([oaconvolve(b[:, c], ir[:, c])[:s.n] for c in range(2)], 1).astype(np.float32); N = s.N
        def fold(x):
            y = x[:N].copy()
            if loop: y[:s.n - N] += x[N:]
            return y
        mus, sfx, amb, vo = fold(s.mus + rev(s.mus_r)), fold(s.sfx + rev(s.sfx_r)), s.amb[:N], s.vo[:N]; db = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9); ref = db(vo) if np.abs(vo).max() > 0 else -20.; duck = np.clip(oaconvolve(np.abs(vo), np.ones(7200, np.float32) / 7200, 'same') / .055, 0, 1)[:, None]; gain = lambda x, d: 10 ** ((ref + d - db(x)) / 20) if np.abs(x).max() > 0 else 0
        gm, ge, ga = gain(mus, score), gain(sfx, effects), gain(amb, room); lim = lambda x: np.tanh(x / .34) * .34; mix = mus * gm * (1 - .55 * duck) + amb * ga * (1 - .4 * duck) + lim(sfx * ge) * (1 - .30 * duck) + vo[:, None] * .85
        if not loop: u = np.arange(N) / SR; mix = mix * np.minimum(1, np.minimum(u / .05, (s.dur - u) / .35))[:, None]
        h = int(.006 * SR); mix[:h] *= np.linspace(0, 1, h)[:, None]; mix[-h:] *= np.linspace(1, 0, h)[:, None]; m, o = s.dir + '/.mix.wav', os.path.join(s.dir, out); sf.write(m, np.clip(mix, -1.3, 1.3), SR, subtype='FLOAT')
        I = lambda p: float(re.findall(r'I:\s+(-?[\d.]+) LUFS', subprocess.run(['ffmpeg', '-hide_banner', '-i', p, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr)[-1]); g = lufs - I(m)
        for _ in range(3): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', m, '-af', f'volume={g}dB,alimiter=limit=0.80:attack=4:release=60:level=0', '-ar', str(SR), o], check=True); g += lufs - I(o)
        x = sf.read(o)[0]; e = np.sqrt((x[:len(x) // 2400 * 2400].reshape(-1, 2400, 2) ** 2).mean((1, 2))); jump = 20 * np.log10(e.max() / np.sqrt((x ** 2).mean())); print(f'{o}: {I(o)} LUFS, peak {20 * np.log10(np.abs(x).max()):.1f} dB, loudest moment {np.argmax(e) * .05:.2f}s is {jump:.1f} dB over average' + ('  <- TOO SUDDEN, soften it' if jump > 11 else ''))
