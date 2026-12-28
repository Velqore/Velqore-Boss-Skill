"""Cuts the acted take, gives the two radio people a radio, makes Dadi older, puts every line on its second. Writes voice.wav, timeline.json, mouth.json"""
import json, os, subprocess
import numpy as np, soundfile as sf, parselmouth as pm
from parselmouth.praat import call
from scipy.signal import butter, sosfilt
H = os.path.dirname(os.path.abspath(__file__)); SR = 44100; S = json.load(open(H + '/script.json')); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', H + '/take1.mp3', '-ar', str(SR), '-ac', '1', H + '/.vo.wav'], check=True); A, _ = sf.read(H + '/.vo.wav'); os.remove(H + '/.vo.wav'); out = np.zeros(int((S['dur'] + 1) * SR)); L, M = [], {}
rms = lambda x: np.sqrt((x[np.abs(x) > .01] ** 2).mean()); f = lambda x, k, a, o=4: sosfilt(butter(o, a, k, fs=SR, output='sos'), x); rs = np.random.default_rng(4)
for l in S['lines']:
    a, b = l['cut']; x = A[int(a * SR):int(b * SR)].copy()
    if l['who'] == 'dadi': x = call(pm.Sound(x, SR), 'Change gender', 75, 600, .95, call(pm.Sound(x, SR).to_pitch(), 'Get quantile', 0, 0, .5, 'Hertz') * .80, 1.1, 1.).values[0]
    if l['who'] in ('radio', 'driver'): r = f(x, 'band', [380, 3300]); r = np.tanh(r / rms(r) * .55) * .5; x = r + .25 * f(x, 'low', 1500) * (l['who'] == 'driver'); n = f(rs.standard_normal(len(x)), 'band', [900, 3200]); x += n / n.std() * .006
    x *= dict(voice=.115, radio=.095, driver=.105, dadi=.12)[l['who']] / rms(x); q = int(.012 * SR); x[:q] *= np.linspace(0, 1, q); x[-q * 2:] *= np.linspace(1, 0, q * 2); i = int(l['at'] * SR); out[i:i + len(x)] += x; d = len(x) / SR
    L.append(dict(id=l['id'], who=l['who'], s=l['at'], dur=round(d, 3), words=[dict(w=w, s=round(t - a, 3)) for w, t in l['words']])); m = M.setdefault(l['who'], [0.] * int(S['dur'] * 30 + 2)); e = [np.sqrt((x[int(k / 30 * SR):int((k + 1.5) / 30 * SR)] ** 2).mean()) for k in range(int(d * 30))]
    for k, v in enumerate(e): m[int(l['at'] * 30) + k] = round(float(min(1, v / .16)), 2)
sf.write(H + '/voice.wav', out, SR); json.dump(dict(dur=S['dur'], L=L), open(H + '/timeline.json', 'w'), indent=1); json.dump(M, open(H + '/mouth.json', 'w')); print('voice', round(np.abs(out).max(), 2)); [print(l['id'], l['s'], round(l['s'] + l['dur'], 2)) for l in L]
