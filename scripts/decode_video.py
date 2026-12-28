#!/usr/bin/env python3
"""Decode a video into measured spatial data, one entry per shot.

    python3 decode_video.py clip.mp4 out_dir [--depth model.onnx] [--no-cards]

Writes out_dir/measured.json, out_dir/overview.jpg and out_dir/cards/NN.jpg (start, middle and end of every
shot with a 0-1 coordinate grid, a depth map, the palette and the numbers).
The numbers are measurements; what the shot MEANS is written by whoever looks at the cards.
Needs: ffmpeg, numpy, opencv-python. Optional: onnxruntime + a Depth-Anything-V2 ONNX file.
"""
import argparse, json, os, subprocess, sys
import cv2, numpy as np

def probe(p):
    d = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', p], capture_output=True, text=True, check=True).stdout)
    v = next(s for s in d['streams'] if s['codec_type'] == 'video'); w, h = v['width'], v['height']
    rot = next((abs(int(x['rotation'])) for x in v.get('side_data_list', []) if 'rotation' in x), 0)
    if rot in (90, 270): w, h = h, w
    a, b = map(int, v['r_frame_rate'].split('/'))
    return dict(width=w, height=h, fps=round(a / b, 3), duration=round(float(d['format']['duration']), 3), audio=any(s['codec_type'] == 'audio' for s in d['streams']))

def frames(p, w, h):
    q = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', p, '-vf', f'scale={w}:{h}:flags=area', '-pix_fmt', 'bgr24', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
    n = w * h * 3
    while True:
        b = q.stdout.read(n)
        if len(b) < n: break
        yield np.frombuffer(b, np.uint8).reshape(h, w, 3)
    q.wait()

def track(a, b):
    """similarity transform a->b from tracked corners: dx, dy (share of width/height), scale, roll deg, inlier share, spread of the leftovers"""
    p = cv2.goodFeaturesToTrack(a, 400, .01, 5)
    if p is None or len(p) < 12: return None
    q, st, _ = cv2.calcOpticalFlowPyrLK(a, b, p, None, winSize=(21, 21), maxLevel=4); ok = st.ravel() == 1; p, q = p[ok], q[ok]
    if len(p) < 12: return None
    M, inl = cv2.estimateAffinePartial2D(p, q, ransacReprojThreshold=1.6)
    if M is None: return None
    h, w = a.shape; s = float(np.hypot(M[0, 0], M[1, 0])); r = float(np.degrees(np.arctan2(M[1, 0], M[0, 0]))); c = np.array([w / 2, h / 2, 1.]); m = M @ c - c[:2]
    res = np.linalg.norm((cv2.transform(p, M) - q).reshape(-1, 2), axis=1)
    return float(m[0] / w), float(m[1] / h), s, r, float(inl.mean()), float(np.percentile(res, 80) / w)

def cuts(F, G):
    """hard cuts: a big colour change that corner tracking cannot follow"""
    n = len(F); H = []
    for f in F:
        q = cv2.cvtColor(f, cv2.COLOR_BGR2HSV); c = cv2.calcHist([q], [0, 1, 2], None, [12, 6, 8], [0, 180, 0, 256, 0, 256]).ravel(); H.append(c / c.sum())
    hd = np.array([0] + [np.abs(H[i] - H[i - 1]).sum() / 2 for i in range(1, n)]); pd = np.array([0] + [np.abs(G[i].astype(float) - G[i - 1]).mean() for i in range(1, n)])
    out = [0]
    for i in range(1, n):
        lo, hi = max(1, i - 8), min(n, i + 9); rest = np.r_[pd[lo:i], pd[i + 1:hi]]; loc = np.median(rest) if len(rest) else 0
        if pd[i] > max(9, 3.2 * loc) and hd[i] > .16 and pd[i] >= pd[lo:hi].max() * .72 and i - out[-1] >= 5:
            t = track(G[i - 1], G[i])
            if t is None or t[4] < .55 or hd[i] > .42: out.append(i)
    return out + [n]

def camera(G, a, b, fps):
    step = max(1, round(fps / 10)); X = [np.zeros(4)]; T = [0]; ins = []; par = []
    for i in range(a, b - step, step):
        t = track(G[i], G[i + step])
        if t is None or t[4] < .25: t = (0, 0, 1, 0, 0, 0)
        X.append(X[-1] + [t[0], t[1], np.log(t[2]), t[3]]); T.append((i + step - a) / fps); ins.append(t[4]); par.append(t[5])
    X = np.array(X); d = X[-1]; j = np.diff(X, axis=0); jit = float(np.std(j[:, 0] - np.convolve(j[:, 0], np.ones(5) / 5, 'same')) + np.std(j[:, 1] - np.convolve(j[:, 1], np.ones(5) / 5, 'same'))) if len(j) > 6 else 0.
    z = float(np.exp(d[2]) - 1); w = []
    if z > .035: w.append(f'push in {z:+.0%}')
    elif z < -.035: w.append(f'pull out {z:+.0%}')
    if abs(d[0]) > .04: w.append(('camera pans left' if d[0] > 0 else 'camera pans right') + f' {abs(d[0]):.2f} of frame')
    if abs(d[1]) > .04: w.append(('camera tilts up' if d[1] > 0 else 'camera tilts down') + f' {abs(d[1]):.2f} of frame')
    if abs(d[3]) > 1.5: w.append(f'roll {d[3]:+.0f} deg')
    pk = float(np.abs(j[:, :2]).sum(1).max() * 10) if len(j) else 0
    if pk > 2.2: w.append('contains a whip pan')
    if jit > .0022: w.append('handheld shake')
    return dict(move=', '.join(w) or 'locked off', zoom=round(z, 3), dx=round(float(d[0]), 3), dy=round(float(d[1]), 3), roll=round(float(d[3]), 1), shake=round(jit, 4), peak_speed=round(pk, 2), parallax=round(float(np.median(par)) if par else 0, 4), trust=round(float(np.mean(ins)) if ins else 0, 2))

def sharp(f, gx=6, gy=10):
    g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY); L = np.abs(cv2.Laplacian(g, cv2.CV_32F)); h, w = g.shape
    y0, y1 = int(h * .64), int(h * .88); q = f[y0:y1]; t = ((q.min(2) > 205) & (cv2.dilate((q.max(2) < 70).astype(np.uint8), np.ones((7, 7))) > 0)).astype(np.uint8)  # burned-in captions are always sharp: leave them out
    if t.any(0).mean() > .08: L[y0:y1][cv2.dilate(t, np.ones((13, 13))) > 0] = 0
    return np.array([[np.percentile(L[y * h // gy:(y + 1) * h // gy, x * w // gx:(x + 1) * w // gx], 95) for x in range(gx)] for y in range(gy)])

def focus(m):
    q = m ** 2 / (m ** 2).sum(); gy, gx = m.shape; x = (q.sum(0) * (np.arange(gx) + .5) / gx).sum(); y = (q.sum(1) * (np.arange(gy) + .5) / gy).sum()
    return [round(float(x), 2), round(float(y), 2)], round(float((m > .45 * m.max()).mean()), 2)

def racked(fs):
    """a focus pull: one place loses its detail while another gains it, and the soft shapes underneath stay where they were"""
    S = [sharp(f) for f in fs]; M = [cv2.resize(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), (6, 10), interpolation=cv2.INTER_AREA).astype(float) for f in fs]
    for i, j in ((0, 4), (0, 2), (2, 4), (1, 3)):
        still = np.abs(M[i] - M[j]) < 14; lose = still & (S[i] > .3 * S[i].max()) & (S[j] < .6 * S[i]); gain = still & (S[j] > .3 * S[j].max()) & (S[i] < .6 * S[j])
        if lose.sum() >= 3 and gain.sum() >= 3: return True
    return False

def palette(f, k=6):
    s = cv2.resize(f, (72, 128)).reshape(-1, 3); L = cv2.cvtColor(s[None], cv2.COLOR_BGR2LAB)[0].astype(np.float32); cv2.setRNGSeed(3)
    _, lb, c = cv2.kmeans(L, k, None, (3, 30, .5), 2, cv2.KMEANS_PP_CENTERS); n = np.bincount(lb.ravel(), minlength=k) / len(L)
    rgb = cv2.cvtColor(np.clip(c, 0, 255).astype(np.uint8)[None], cv2.COLOR_LAB2RGB)[0]
    return [['#%02x%02x%02x' % tuple(rgb[i]), round(float(n[i]), 2)] for i in np.argsort(-n)]

def light(f):
    L = cv2.cvtColor(f, cv2.COLOR_BGR2LAB).astype(float); l = L[..., 0] / 2.55; h, w = l.shape; hi = l >= np.percentile(l, 96); ys, xs = np.where(hi)
    ed = np.r_[l[:h // 8].ravel(), l[-h // 8:].ravel()].mean(); lr = l[:, :w // 3].mean() - l[:, -w // 3:].mean(); tb = l[:h // 3].mean() - l[-h // 3:].mean()
    return dict(brightness=round(float(l.mean())), black=round(float(np.percentile(l, 3))), white=round(float(np.percentile(l, 97))), warm=round(float((L[..., 2] - 128).mean()), 1), brightest_at=[round(float(xs.mean() / w), 2), round(float(ys.mean() / h), 2)], left_minus_right=round(float(lr)), top_minus_bottom=round(float(tb)), edge_falloff=round(float(l[h // 4:-h // 4, w // 4:-w // 4].mean() - ed)), dark_share=round(float((l < 14).mean()), 2), blown_share=round(float((l > 95).mean()), 2))

def textband(fs):
    """bright caption that stays in one place: returns [top, bottom, left, right] in 0-1"""
    acc = 0
    for f in fs:
        g = f.min(2).astype(np.uint8); w = (g > 222).astype(np.uint8); dark = cv2.dilate((f.max(2) < 60).astype(np.uint8), np.ones((5, 5))); acc = acc + (w & dark)
    m = (acc >= max(1, len(fs) * .5)).astype(np.uint8); h, w = m.shape; r = m[:, w // 8:-w // 8].mean(1); r[:int(h * .45)] = 0; ys = np.where(r > .03)[0]
    if len(ys) < 3: return None
    k = np.argmax([((ys >= y) & (ys < y + h * .06)).sum() for y in ys]); y0 = ys[k]; ys = ys[(ys >= y0) & (ys < y0 + h * .07)]; xs = np.where(m[ys.min():ys.max() + 1].any(0))[0]
    if len(ys) < 3 or len(xs) < w * .08: return None
    return [round(float(v), 3) for v in (ys.min() / h, (ys.max() + 1) / h, xs.min() / w, (xs.max() + 1) / w)]

class Depth:
    def __init__(s, p):
        import onnxruntime as o; so = o.SessionOptions(); so.intra_op_num_threads = 4; s.s = o.InferenceSession(p, so, providers=['CPUExecutionProvider']); s.i = s.s.get_inputs()[0].name
    def __call__(s, f):
        h, w = f.shape[:2]; k = 518 / min(h, w); H, W = round(h * k / 14) * 14, round(w * k / 14) * 14; x = cv2.cvtColor(cv2.resize(f, (W, H), interpolation=cv2.INTER_CUBIC), cv2.COLOR_BGR2RGB) / 255.
        x = ((x - [.485, .456, .406]) / [.229, .224, .225]).transpose(2, 0, 1)[None].astype(np.float32); d = s.s.run(None, {s.i: x})[0].squeeze(); d = cv2.resize(d, (w, h)); a, b = np.percentile(d, [1, 99]); return np.clip((d - a) / (b - a + 1e-6), 0, 1)  # 1 = nearest

def layers(d):
    """near / mid / far shares and the middle of the nearest mass"""
    n = d > .66; f = d < .30; ys, xs = np.where(n); h, w = d.shape
    return dict(near=round(float(n.mean()), 2), mid=round(float((~n & ~f).mean()), 2), far=round(float(f.mean()), 2), nearest_at=[round(float(xs.mean() / w), 2), round(float(ys.mean() / h), 2)] if len(xs) else None)

def gridded(f, W=430):
    h, w = f.shape[:2]; o = cv2.resize(f, (W, round(h * W / w))); H = o.shape[0]
    for i in range(1, 10):
        x, y = W * i // 10, H * i // 10; a = .30 if i != 5 else .6
        for p, q in (((x, 0), (x, H)), ((0, y), (W, y))): l = o.copy(); cv2.line(l, p, q, (255, 255, 0), 1); o = cv2.addWeighted(l, a, o, 1 - a, 0)
        for s, at in ((f'.{i}', (x - 8, 11)), (f'.{i}', (1, y + 4))): cv2.putText(o, s, at, 0, .36, (0, 0, 0), 3); cv2.putText(o, s, at, 0, .36, (0, 255, 255), 1)
    return o

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument('video'); ap.add_argument('out'); ap.add_argument('--depth', default=os.environ.get('DEPTH_ONNX')); ap.add_argument('--no-cards', action='store_true', help='numbers and overview only'); A = ap.parse_args()
    I = probe(A.video); os.makedirs(A.out + '/cards', exist_ok=True); w = 360 if I['width'] < I['height'] else 640; h = round(I['height'] * w / I['width'] / 2) * 2; F = [f.copy() for f in frames(A.video, w, h)]; fps = len(F) / I['duration'] if len(F) else 1; fps = I['fps'] if abs(fps - I['fps']) < 2 else fps
    G = [cv2.cvtColor(cv2.resize(f, (w // 2, h // 2), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY) for f in F]; C = cuts([cv2.resize(f, (w // 3, h // 3)) for f in F], G); D = None
    if A.depth and os.path.exists(A.depth):
        try: D = Depth(A.depth)
        except Exception as e: print('no depth:', e, file=sys.stderr)
    S = []
    for k, (a, b) in enumerate(zip(C, C[1:])):
        n = b - a; ix = [min(b - 1, a + max(0, round(n * q))) for q in (.06, .5, .92)]; fs = [F[i] for i in ix]; dif = np.array([np.abs(G[i].astype(float) - G[i - 1]).mean() for i in range(a + 1, b)]); sm = [sharp(f) for f in fs]; fc = [focus(m) for m in sm]
        s = dict(n=k + 1, start=round(a / fps, 2), end=round(b / fps, 2), length=round(n / fps, 2), camera=camera(G, a, b, fps), focus_path=[c[0] for c in fc], in_focus_share=[c[1] for c in fc], light=light(fs[1]), palette=palette(fs[1]), text=textband([F[i] for i in np.linspace(a, b - 1, min(9, n)).astype(int)]), held_frames=round(float((dif < .35).mean()), 2) if len(dif) else 1., motion=round(float(np.median(dif)), 2) if len(dif) else 0)
        s['rack_focus'] = n / fps >= .7 and racked([F[i] for i in np.linspace(a + n * .04, b - 1 - n * .04, 5).astype(int)]); dep = [D(f) for f in fs[1:2]] if D else []
        if dep: s['depth'] = layers(dep[0])
        S.append(s)
        if A.no_cards: continue
        cs = [gridded(f) for f in fs]
        if dep: q = cv2.applyColorMap((dep[0] * 255).astype(np.uint8), cv2.COLORMAP_TURBO); cs.append(gridded(q))
        row = np.hstack(cs); bar = np.full((104, row.shape[1], 3), 24, np.uint8); x = 10
        for c, p in s['palette']: r, g, bb = (int(c[i:i + 2], 16) for i in (1, 3, 5)); q = max(14, int(p * 330)); cv2.rectangle(bar, (x, 74), (x + q, 98), (bb, g, r), -1); x += q
        d = s.get('depth', {}); L = s['light']
        for i, t in enumerate((f"#{k+1}  {s['start']:.2f}-{s['end']:.2f}s ({s['length']}s)   CAMERA: {s['camera']['move']}  (trust {s['camera']['trust']})", f"FOCUS {s['focus_path']} share {s['in_focus_share']} rack={s['rack_focus']}   DEPTH near {d.get('near')} mid {d.get('mid')} far {d.get('far')} nearest {d.get('nearest_at')}", f"LIGHT bright {L['brightness']} black {L['black']} white {L['white']} warm {L['warm']} hot spot {L['brightest_at']} dark {L['dark_share']} blown {L['blown_share']}   TEXT {s['text']}   held {s['held_frames']}")): cv2.putText(bar, t, (10, 20 + i * 21), 0, .47, (235, 235, 235), 1, cv2.LINE_AA)
        cv2.imwrite(f"{A.out}/cards/{k+1:02d}.jpg", np.vstack([row, bar]), [1, 88])
    tw = 230; th = round(h * tw / w); n = len(S); cols = max(4, min(10, int(np.ceil(np.sqrt(n * th / tw * 1.6))))); ov = np.zeros((int(np.ceil(n / cols)) * (th + 4), cols * (tw + 4), 3), np.uint8)
    for k, s in enumerate(S):
        f = cv2.resize(F[min(len(F) - 1, round((s['start'] + s['end']) / 2 * fps))], (tw, th)); cv2.rectangle(f, (0, 0), (92, 17), (0, 0, 0), -1); cv2.putText(f, f"{k+1} {s['start']:.1f}s", (4, 13), 0, .43, (0, 255, 255), 1, cv2.LINE_AA); y, x = divmod(k, cols); ov[y * (th + 4):y * (th + 4) + th, x * (tw + 4):x * (tw + 4) + tw] = f
    cv2.imwrite(A.out + '/overview.jpg', ov, [1, 86])
    L = [s['length'] for s in S]; R = dict(shots=len(S), average_shot=round(float(np.mean(L)), 2), median_shot=round(float(np.median(L)), 2), shortest=min(L), longest=max(L), cuts_per_minute=round((len(S) - 1) / I['duration'] * 60, 1), first_cut_at=S[0]['end'], moving_camera_share=round(sum(s['camera']['move'] != 'locked off' for s in S) / len(S), 2), handheld_share=round(sum('handheld' in s['camera']['move'] for s in S) / len(S), 2), rack_focus_shots=[s['n'] for s in S if s['rack_focus']])
    json.dump(dict(source=os.path.basename(A.video), **I, rhythm=R, shots=S), open(A.out + '/measured.json', 'w'), indent=1); print(json.dumps(dict(**I, **R)))
if __name__ == '__main__': main()
