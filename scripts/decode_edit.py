#!/usr/bin/env python3
"""Show how a video is edited: the frames around every cut, and what the sound does at that moment.

    python3 decode_edit.py clip.mp4 study/ [more times in seconds]        run decode_video.py first, it finds the cuts

Writes  study/strips/NN.jpg   rows of 12 frames at 15 a second (0.8 s each), the cut sits after the third picture
        study/edit.json       for every moment: how far bass, highs and stereo sides rise over their usual level within 0.2 s
Read the strips from left to right: what moves first, does the picture blur, how many frames until it is still, does the text leave with the shot?
"""
import json, os, subprocess, sys
import cv2, numpy as np
from scipy.signal import butter, sosfiltfilt
SR, H = 44100, 441

def sound(v):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-i', v, '-vn', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    if not b: return None
    x = np.frombuffer(b, np.float32).reshape(-1, 2); m, s = x.mean(1), (x[:, 0] - x[:, 1]) / 2; f = lambda y, k, a: sosfiltfilt(butter(4, a, k, fs=SR, output='sos'), y); e = lambda y: 20 * np.log10(np.sqrt((y[:len(y) // H * H].reshape(-1, H) ** 2).mean(1)) + 1e-5)
    return dict(bass=e(f(m, 'low', 120)), highs=e(f(m, 'high', 6500)), sides=e(s))

def main():
    if len(sys.argv) < 3: sys.exit(__doc__)
    v, o = sys.argv[1], sys.argv[2]; M = json.load(open(o + '/measured.json')); T = [(0.0, 'start')] + [(s['start'], f"cut to shot {s['n']}") for s in M['shots'][1:]] + [(float(a), 'asked for') for a in sys.argv[3:]]; T.sort(); os.makedirs(o + '/strips', exist_ok=True); S = sound(v); out = []
    for t, n in T:
        r = dict(t=round(t, 2), what=n)
        if S:
            i = int(t * 100)
            for k, q in S.items():
                w = q[max(0, i - 18):i + 22]
                if len(w): usual = np.median(q[max(0, i - 150):i + 150]); j = int(np.argmax(w)) + max(0, i - 18); r[k] = dict(db_over_usual=round(float(w.max() - usual), 1), offset=round(j / 100 - t, 2))
        out.append(r)
    W = 150; hh = int(W * M['height'] / M['width'] / 2) * 2; rows = []
    for r in out:
        a = max(0, r['t'] - .2); b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{a:.3f}', '-i', v, '-t', '0.86', '-vf', f'fps=15,scale={W}:{hh}', '-pix_fmt', 'bgr24', '-f', 'rawvideo', '-'], capture_output=True).stdout; F = np.frombuffer(b, np.uint8).reshape(-1, hh, W, 3)[:12]; row = np.zeros((hh + 22, W * 12, 3), np.uint8)
        for j, f in enumerate(F): row[22:, j * W:(j + 1) * W] = f
        cv2.putText(row, f"{r['t']:.2f} s  {r['what']}   " + '   '.join(f"{k} {r[k]['db_over_usual']:+.0f} dB" for k in ('bass', 'highs', 'sides') if k in r), (6, 16), cv2.FONT_HERSHEY_SIMPLEX, .5, (90, 230, 255), 1, cv2.LINE_AA); rows.append(row)
    n = max(1, min(6, 1500 // (hh + 22))); files = 0
    for i in range(0, len(rows), n): files += 1; cv2.imwrite(f'{o}/strips/{files:02d}.jpg', np.vstack(rows[i:i + n]), [cv2.IMWRITE_JPEG_QUALITY, 82])
    json.dump(out, open(o + '/edit.json', 'w'), indent=1); N = len(out); c = lambda k, d: sum(r.get(k, {}).get('db_over_usual', -99) >= d for r in out)
    print(f"{o}: {N} moments, {files} strip sheets. Bass +10 dB at {c('bass', 10)}, highs +15 dB at {c('highs', 15)}, sides +6 dB at {c('sides', 6)}")

if __name__ == '__main__': main()
