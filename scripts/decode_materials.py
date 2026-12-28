#!/usr/bin/env python3
"""Measure how surfaces and objects in a video or picture are made.

    python3 decode_materials.py clip.mp4 patches.json out_dir

patches.json: [{"name":"knit cap","t":30.5,"box":[x0,y0,x1,y1],"kind":"surface|object|line"}]   box in 0-1 of the frame, read it off a card grid
Writes out_dir/materials.json and out_dir/materials.jpg (each crop with its numbers).
What it reports for a surface
  lit / shade    the colour in light and in shadow, their brightness ratio (contrast of the light) and how much warmer the lit side is
  grain          size of the dominant texture as a share of the crop, its direction, and how strong it is (0 flat .. 30 busy)
  gloss          0 matte .. 1 mirror, from how small and hard the highlights are
  edge           how many pixels an edge takes to change (1-2 = crisp ink or in focus, 6+ = lens blur or soft shadow)
  outline        thickness of dark contour lines, as a share of the crop width
"""
import json, os, subprocess, sys
import cv2, numpy as np

def frame(p, t):
    import decode_video as d
    if p.lower().endswith(('.jpg', '.jpeg', '.png', '.webp')): return cv2.imread(p)
    i = d.probe(p); b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t), '-i', p, '-frames:v', '1', '-pix_fmt', 'bgr24', '-f', 'rawvideo', '-'], capture_output=True).stdout
    return np.frombuffer(b, np.uint8)[:i['width'] * i['height'] * 3].reshape(i['height'], i['width'], 3)
hexof = lambda lab: '#%02x%02x%02x' % tuple(int(v) for v in cv2.cvtColor(np.uint8([[np.clip(lab, 0, 255)]]), cv2.COLOR_LAB2RGB)[0, 0])
WAY = {0: 'horizontal lines', 45: 'diagonal', 90: 'vertical lines', 135: 'diagonal'}

def measure(c):
    L = cv2.cvtColor(c, cv2.COLOR_BGR2LAB).astype(np.float32); l = L[..., 0] / 2.55; h, w = l.shape; px = L.reshape(-1, 3); ink = l < 16; use = px[~ink.ravel()] if (~ink).mean() > .2 else px; q = use[:, 0]; a, b = np.percentile(q, [22, 78]); sh, li = use[q <= a].mean(0), use[q >= b].mean(0); lum = lambda v: ((v[0] / 2.55 + 16) / 116) ** 3 if v[0] / 2.55 > 8 else v[0] / 2.55 / 903.3
    g = cv2.GaussianBlur(l, (0, 0), max(h, w) * .03); d = (l - g) * (~cv2.dilate(ink.astype(np.uint8), np.ones((3, 3))).astype(bool)); st = float(d.std()); n = min(h, w); y, x = (h - n) // 2, (w - n) // 2; F = np.abs(np.fft.fftshift(np.fft.fft2(d[y:y + n, x:x + n] * np.outer(np.hanning(n), np.hanning(n))))) ** 2; yy, xx = np.mgrid[-(n // 2):n - n // 2, -(n // 2):n - n // 2]; r = np.hypot(xx, yy); ok = (r > 3) & (r < n * .42); R = np.array([F[ok & (r >= k) & (r < k + 1)].sum() for k in range(3, int(n * .42))]); k = 3 + int(np.average(np.arange(len(R)), weights=R)) if R.sum() > 0 else 3
    an = np.degrees(np.arctan2(yy, xx)) % 180; H = np.array([F[ok & (np.minimum(np.abs(an - t), 180 - np.abs(an - t)) < 22.5)].sum() for t in (90, 45, 0, 135)]); H = H / (H.sum() + 1e-9); di = int(H.argmax()); hi = l > max(np.percentile(l, 99) - 6, 60); cnt, _, s, _ = cv2.connectedComponentsWithStats(hi.astype(np.uint8)); small = s[1:, 4].mean() / (h * w) if cnt > 1 else 1; med = np.median(l[~ink]) if (~ink).any() else l.mean(); gloss = float(np.clip((np.percentile(l, 99.6) - med) / 60, 0, 1) * np.clip(1 - small * 12, .1, 1))
    G = np.hypot(cv2.Sobel(l, cv2.CV_32F, 1, 0) / 8, cv2.Sobel(l, cv2.CV_32F, 0, 1) / 8); t = np.percentile(G, 99); m = G > t * .8; rng = cv2.dilate(l, np.ones((15, 15))) - cv2.erode(l, np.ones((15, 15))); edge = float(np.median(rng[m] / (G[m] + 1e-6))) if m.any() else 0; runs = []
    for row in ink[::max(1, h // 60)]:
        z = np.flatnonzero(np.diff(np.r_[0, row.astype(int), 0])); runs += [q - p for p, q in zip(z[::2], z[1::2]) if p > 0 and q < w and q - p < w * .3]
    return dict(lit=hexof(li), shade=hexof(sh), light_ratio=round(float(lum(li) / max(lum(sh), 1e-3)), 1), warmer_when_lit=round(float(li[2] - sh[2]), 1), grain_size=round(1 / k, 3), grain_way=WAY[(0, 45, 90, 135)[di]] if H[di] > .38 else 'no direction', grain_strength=round(st, 1), gloss=round(gloss, 2), edge_px=round(edge, 1), outline=round(float(np.median(runs)) / w, 3) if len(runs) > 12 else None, ink_share=round(float(ink.mean()), 2))

def main():
    if len(sys.argv) < 4: sys.exit(__doc__)
    v, P, o = sys.argv[1], json.load(open(sys.argv[2])), sys.argv[3]; os.makedirs(o, exist_ok=True); out, T = [], []
    for p in P:
        f = frame(v, p.get('t', 0)); H, W = f.shape[:2]; x0, y0, x1, y1 = p['box']; c = f[int(y0 * H):int(y1 * H), int(x0 * W):int(x1 * W)]; m = measure(c); out.append({**p, **m}); k = 300 / max(c.shape[:2]); i = cv2.resize(c, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC); q = np.full((418, 300, 3), 22, np.uint8); q[(300 - i.shape[0]) // 2:(300 - i.shape[0]) // 2 + i.shape[0], (300 - i.shape[1]) // 2:(300 - i.shape[1]) // 2 + i.shape[1]] = i
        for z, h in enumerate((m['lit'], m['shade'])): r, g, b = (int(h[j:j + 2], 16) for j in (1, 3, 5)); cv2.rectangle(q, (6 + z * 40, 306), (42 + z * 40, 324), (b, g, r), -1)
        for z, s in enumerate((p['name'], f"light x{m['light_ratio']}  warm {m['warmer_when_lit']:+}", f"grain {m['grain_size']} {m['grain_way']} s{m['grain_strength']}", f"gloss {m['gloss']}  edge {m['edge_px']}px  line {m['outline']}")): cv2.putText(q, s, (92 if z == 0 else 6, 321 if z == 0 else 326 + z * 24), 0, .46 if z else .5, (240, 240, 240), 1, cv2.LINE_AA)
        T.append(q)
    n = 6; T += [np.full_like(T[0], 22)] * (-len(T) % n); cv2.imwrite(o + '/materials.jpg', np.vstack([np.hstack(T[i:i + n]) for i in range(0, len(T), n)]), [1, 88]); json.dump(out, open(o + '/materials.json', 'w'), indent=1); [print(f"{m['name']:22s}", m['lit'], m['shade'], 'x', m['light_ratio'], 'warm', m['warmer_when_lit'], '| grain', m['grain_size'], m['grain_way'], m['grain_strength'], '| gloss', m['gloss'], 'edge', m['edge_px'], 'line', m['outline']) for m in out]
if __name__ == '__main__': main()
