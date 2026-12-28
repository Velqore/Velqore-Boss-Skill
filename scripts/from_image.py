#!/usr/bin/env python3
"""Turn a picture into a 3D object that works in our films, on web pages, in games and in Blender.

    python3 from_image.py photo.jpg out_dir [--box x0,y0,x1,y1] [--kind turned|plate|relief] [--height 0.20] [--name "Clay pot"] [--finish matt|gloss|metal]

--box     where the object is, in 0-1 of the picture (look first, then type it). A PNG with a see-through background needs none.
          Plain backgrounds work out of the box. For busy photos set CUTOUT_ONNX to onnx/model.onnx from
          huggingface.co/onnx-community/BiRefNet_lite-ONNX (MIT licence, 225 MB)
--kind    turned  bottles, cups, vases, fruit, lamps, photographed FROM THE SIDE: the outline is spun round. A full 3D body
          plate   logos, keys, tools, tiles, badges: cut out with its holes and given thickness
          relief  everything else: a rounded body whose front follows the depth of the photo. Good for about 50 degrees to each side
          Without --kind the script guesses from symmetry and holes and says how sure it is. You can see the picture, it cannot: decide yourself.
--height  real height in metres

Writes  <name>.js      object module, everything inside: node studio/export.js out_dir/<name>.js out/<name> --game     or  import it in a film
        cutout.png     the object without background, for paper-style films and stickers
        depth.png      near is bright (needs DEPTH_ONNX)        study.json   outline, symmetry, colours, the guess
The back is invented: a picture does not show it. For people, animals, things with arms and legs, and anything seen from above or at an
angle, write the object by hand from what you see (references/objects-web.md); this gives you the outline and the colours.
"""
import argparse, base64, json, os, re, sys
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def deep(img):
    p = os.environ.get('DEPTH_ONNX', '')
    if not os.path.exists(p): return None
    import onnxruntime as o; s = o.InferenceSession(p, providers=['CPUExecutionProvider']); h, w = img.shape[:2]; k = 518 / min(h, w); H, W = round(h * k / 14) * 14, round(w * k / 14) * 14
    x = cv2.cvtColor(cv2.resize(img, (W, H), interpolation=cv2.INTER_CUBIC), cv2.COLOR_BGR2RGB) / 255.; x = ((x - [.485, .456, .406]) / [.229, .224, .225]).transpose(2, 0, 1)[None].astype(np.float32); d = s.run(None, {s.get_inputs()[0].name: x})[0].squeeze(); d = cv2.resize(d, (w, h)); a, b = np.percentile(d, [1, 99]); return np.clip((d - a) / (b - a + 1e-6), 0, 1).astype(np.float32)

def cut_ai(img, box):
    """foreground by BiRefNet lite (MIT licence, 225 MB): finds the main object in busy photos. CUTOUT_ONNX = path of model.onnx (the fp16 file is ten times slower without a graphics card)"""
    p = os.environ.get('CUTOUT_ONNX', '')
    if not os.path.exists(p): return None
    import onnxruntime as o; o.set_default_logger_severity(3); h, w = img.shape[:2]; x0, y0, x1, y1 = [int(v * s) for v, s in zip(box, (w, h, w, h))]; c = img[y0:y1, x0:x1]; s = o.InferenceSession(p, providers=['CPUExecutionProvider']); i = s.get_inputs()[0]
    x = cv2.cvtColor(cv2.resize(c, (1024, 1024), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2RGB) / 255.; x = ((x - [.485, .456, .406]) / [.229, .224, .225]).transpose(2, 0, 1)[None].astype(np.float16 if 'float16' in i.type else np.float32); y = s.run(None, {i.name: x})[-1].squeeze().astype(np.float32)
    if y.min() < 0 or y.max() > 1: y = 1 / (1 + np.exp(-y))
    f = np.zeros((h, w), np.uint8); f[y0:y1, x0:x1] = cv2.resize(y, (c.shape[1], c.shape[0]), interpolation=cv2.INTER_LINEAR) > .5; return f if f.sum() > .005 * h * w else None

def tidy(f):
    n, L, st, _ = cv2.connectedComponentsWithStats(f)
    if n < 2: sys.exit('no object found. Give a tighter --box, or a PNG without background')
    f = (L == 1 + np.argmax(st[1:, 4])).astype(np.uint8); n, L, st, _ = cv2.connectedComponentsWithStats(1 - f)
    for i in range(1, n):
        if st[i, 4] < .0025 * f.sum(): f[L == i] = 1  # small holes are noise, big ones are real
    return f

def cut(img, box, D):
    """foreground by colour (GrabCut), helped by depth"""
    h, w = img.shape[:2]; x0, y0, x1, y1 = [int(v * s) for v, s in zip(box, (w, h, w, h))]; m = np.full((h, w), cv2.GC_BGD, np.uint8); m[y0:y1, x0:x1] = cv2.GC_PR_BGD if D is not None else cv2.GC_PR_FGD; cy, cx = (y0 + y1) // 2, (x0 + x1) // 2
    ring = np.ones((h, w), bool); ring[y0:y1, x0:x1] = False
    if D is not None:
        q = D[y0:y1, x0:x1]; t, _ = cv2.threshold((q * 255).astype(np.uint8), 0, 255, cv2.THRESH_OTSU); m[y0:y1, x0:x1][q > t / 255] = cv2.GC_PR_FGD
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB).astype(np.float32); edge = np.concatenate([lab[ring]] if ring.sum() > 400 else [lab[:6].reshape(-1, 3), lab[-6:].reshape(-1, 3), lab[:, :6].reshape(-1, 3), lab[:, -6:].reshape(-1, 3)]); far = np.min([np.linalg.norm(lab - c, axis=2) for c in cv2.kmeans(edge[::max(1, len(edge) // 4000)], 4, None, (3, 20, 1.), 2, cv2.KMEANS_PP_CENTERS)[2]], axis=0); flat = float(np.std(edge, axis=0).mean()) < 7
    sub = m[y0:y1, x0:x1]; sub[(far[y0:y1, x0:x1] > (14 if flat else 38))] = cv2.GC_PR_FGD
    if flat: sub[far[y0:y1, x0:x1] < 6] = cv2.GC_PR_BGD
    a, b = np.zeros((1, 65)), np.zeros((1, 65)); cv2.grabCut(img, m, None, a, b, 7, cv2.GC_INIT_WITH_MASK); f = ((m == 1) | (m == 3)).astype(np.uint8)
    k = max(3, int(min(h, w) * .004) | 1); f = cv2.morphologyEx(f, cv2.MORPH_OPEN, np.ones((k, k), np.uint8)); f = cv2.morphologyEx(f, cv2.MORPH_CLOSE, np.ones((k, k), np.uint8)); return f

def uri(img, q=88): return 'data:image/jpeg;base64,' + base64.b64encode(cv2.imencode('.jpg', img, [cv2.IMWRITE_JPEG_QUALITY, q])[1].tobytes()).decode()

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument('image'); ap.add_argument('out'); ap.add_argument('--box', default=''); ap.add_argument('--kind', choices=['turned', 'plate', 'relief']); ap.add_argument('--height', type=float, default=.20); ap.add_argument('--name', default=''); ap.add_argument('--finish', choices=['matt', 'gloss', 'metal'], default='matt'); ap.add_argument('--thick', type=float, default=0, help='plate: thickness, relief: depth, as a share of the smaller side'); A = ap.parse_args(); os.makedirs(A.out, exist_ok=True)
    raw = cv2.imread(A.image, cv2.IMREAD_UNCHANGED)
    if raw is None: sys.exit('cannot read ' + A.image)
    k = min(1, 1280 / max(raw.shape[:2])); raw = cv2.resize(raw, None, fx=k, fy=k, interpolation=cv2.INTER_AREA) if k < 1 else raw; alpha = raw[..., 3] if raw.ndim == 3 and raw.shape[2] == 4 and raw[..., 3].min() < 128 else None; img = cv2.cvtColor(raw, cv2.COLOR_GRAY2BGR) if raw.ndim == 2 else raw[..., :3].copy(); D = deep(img); box = [float(v) for v in A.box.split(',')] if A.box else [.02, .02, .98, .98]; ai = cut_ai(img, box) if alpha is None else None; M = tidy((alpha > 127).astype(np.uint8) if alpha is not None else ai if ai is not None else cut(img, box, D))
    ys, xs = np.where(M); X0, X1, Y0, Y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1; M, img = M[Y0:Y1, X0:X1], img[Y0:Y1, X0:X1]; D = D[Y0:Y1, X0:X1] if D is not None else None; h, w = M.shape; soft = cv2.GaussianBlur(M.astype(np.float32), (0, 0), 1.0); cv2.imwrite(A.out + '/cutout.png', np.dstack([img, (np.clip(soft * 1.6 - .5, 0, 1) * 255).astype(np.uint8)]))
    if D is not None: cv2.imwrite(A.out + '/depth.png', (D * M * 255).astype(np.uint8))
    # what kind of thing is it
    rows = [np.flatnonzero(r) for r in M]; mid = np.median([(r[0] + r[-1]) / 2 for r in rows if len(r)]); c = int(round(mid)); W2 = max(c, w - c) + 1; big = np.zeros((h, 2 * W2), np.uint8); big[:, W2 - c:W2 - c + w] = M; sym = 1 - float((big != big[:, ::-1]).sum()) / (2 * big.sum()); solid = M.copy(); cv2.drawContours(solid, cv2.findContours(M, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], -1, 1, -1); holes = 1 - M.sum() / solid.sum(); guess = 'plate' if holes > .02 else 'turned' if sym > .93 else 'relief'; sure = 'fairly' if (holes > .05 or sym > .96 or sym < .85) else 'not very'; kind = A.kind or guess
    px = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)[M > 0].astype(np.float32); _, lb, ce = cv2.kmeans(px[::max(1, len(px) // 20000)], 5, None, (3, 30, .5), 3, cv2.KMEANS_PP_CENTERS); sh = np.bincount(lb.ravel(), minlength=5) / len(lb); hexs = ['#%02x%02x%02x' % tuple(int(v) for v in cv2.cvtColor(np.uint8([[np.clip(q, 0, 255)]]), cv2.COLOR_LAB2RGB)[0, 0]) for q in ce]; pal = sorted(zip(hexs, [round(float(s), 2) for s in sh]), key=lambda q: -q[1])
    # the picture as a skin: colours run on past the edge, so no background shines through
    skin = img.copy(); inner = cv2.erode(M, np.ones((5, 5), np.uint8)); inner = inner if inner.sum() > .4 * M.sum() else M; _, lab = cv2.distanceTransformWithLabels(1 - inner, cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL); py, px_ = np.where(inner > 0); lut = np.zeros(lab.max() + 1, np.int64); lut[lab[py, px_]] = np.arange(len(py)); near = lut[lab]; fillc = skin[py[near], px_[near]]; skin[inner == 0] = fillc[inner == 0]; ts = min(1, 1024 / max(h, w)); T = cv2.resize(skin, None, fx=ts, fy=ts, interpolation=cv2.INTER_AREA) if ts < 1 else skin
    S0 = cv2.GaussianBlur(M.astype(np.float32), (0, 0), max(h, w) * (.0016 if kind == 'plate' else .007), borderType=cv2.BORDER_CONSTANT) > .5; M = S0.astype(np.uint8) if S0.sum() > .8 * M.sum() else M  # the outline of a photo is noisy, a thing is not
    s = A.height / h; data = {}; r3 = lambda v: round(float(v), 5)
    if kind == 'turned':
        R = np.array([(r[-1] - r[0] + 1) / 2 if len(r) else 0 for r in rows]); R = cv2.medianBlur(R.reshape(-1, 1).astype(np.float32), 5).ravel(); R = cv2.GaussianBlur(R.reshape(-1, 1), (1, int(h * .05) | 1), h * .010, borderType=cv2.BORDER_REPLICATE).ravel(); n = 72; yy = np.unique(np.r_[np.linspace(0, h - 1, n), np.linspace(0, h * .04, 6), np.linspace(h * .96, h - 1, 6)].astype(int)); data = dict(profile=[[r3(R[y] * s), r3((h - 1 - y) * s)] for y in yy[::-1]], half=r3(max(R) * s), mid=r3(mid / w), wide=r3(w * s))
    elif kind == 'plate':
        cs, hi = cv2.findContours(cv2.resize(M, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE); eps = .0012 * max(h, w) * 2
        def poly(q): q = q[:, 0].astype(np.float32); m = len(q); q = np.stack([np.convolve(np.r_[q[-4:, i], q[:, i], q[:4, i]], np.ones(9) / 9, 'valid') for i in (0, 1)], 1) if m > 40 else q; q = cv2.approxPolyDP(q.reshape(-1, 1, 2).astype(np.float32), eps, True)[:, 0] / 2; return [[r3((x - w / 2) * s), r3((h - y) * s)] for x, y in q]
        outer = [i for i in range(len(cs)) if hi[0][i][3] < 0 and cv2.contourArea(cs[i]) > .004 * 4 * M.sum()]; data = dict(shapes=[dict(edge=poly(cs[i]), holes=[poly(cs[j]) for j in range(len(cs)) if hi[0][j][3] == i and cv2.contourArea(cs[j]) > .002 * 4 * M.sum()]) for i in outer], depth=r3((A.thick or .10) * min(w, h) * s), size=[r3(w * s), r3(h * s)])
    else:
        g = 120; f = g / max(h, w); gh, gw = max(8, round(h * f)), max(8, round(w * f)); P = np.pad(M, 2); dist = cv2.distanceTransform(P, cv2.DIST_L2, 5)[2:-2, 2:-2]; top = np.percentile(dist[M > 0], 97); body = np.sqrt(np.clip(1 - (1 - np.clip(dist / top, 0, 1)) ** 2, 0, 1)); th = (A.thick or .75) * min(w, h) / 2; d = cv2.GaussianBlur(D, (0, 0), 2) if D is not None else np.zeros((h, w), np.float32)
        if D is not None: a, b = np.percentile(d[M > 0], [4, 96]); d = np.clip((d - a) / (b - a + 1e-6), 0, 1)
        front = th * body * (.55 + .45 * d if D is not None else 1); _, ln = cv2.distanceTransformWithLabels(1 - M, cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL); yy, xx = np.where(M > 0); lt = np.zeros(ln.max() + 1, np.int64); lt[ln[yy, xx]] = np.arange(len(yy)); V, I, idx = [], [], -np.ones((gh + 1, gw + 1), int); ins = lambda j, i: M[min(h - 1, int(j / gh * (h - 1))), min(w - 1, int(i / gw * (w - 1)))]
        for j in range(gh):
            for i in range(gw):
                if not (ins(j, i) or ins(j + 1, i) or ins(j, i + 1) or ins(j + 1, i + 1)): continue
                q = []
                for a, b in ((j, i), (j + 1, i), (j + 1, i + 1), (j, i + 1)):
                    if idx[a, b] < 0:
                        y, x = min(h - 1, int(a / gh * (h - 1))), min(w - 1, int(b / gw * (w - 1)))
                        if not M[y, x]: z = lt[ln[y, x]]; y, x = yy[z], xx[z]; fz = 0.
                        else: fz = float(front[y, x])
                        idx[a, b] = len(V); V.append([r3((x - w / 2) * s), r3((h - y) * s), r3(fz * s)])
                    q.append(int(idx[a, b]))
                I += [q[0], q[1], q[2], q[0], q[2], q[3]]
        E = {}
        for q in range(0, len(I), 3):
            for a, b in ((I[q], I[q + 1]), (I[q + 1], I[q + 2]), (I[q + 2], I[q])): E[(min(a, b), max(a, b))] = E.get((min(a, b), max(a, b)), 0) + 1
        for (a, b), n in E.items():
            if n == 1: V[a][2] = V[b][2] = 0.  # the rim is where front and back meet: no gap
        data = dict(verts=V, faces=I, back=.6, size=[r3(w * s), r3(h * s)])
    name = A.name or re.sub(r'[_-]+', ' ', os.path.splitext(os.path.basename(A.image))[0]).capitalize(); slug = re.sub(r'[^a-z0-9]+', '-', name.lower()).strip('-') or 'object'; fin = dict(matt=(.72, 0), gloss=(.24, 0), metal=(.34, .85))[A.finish]
    code = {'turned': """  const g = K.group(0, 0, 0, o.parent || K.scene), P = D.profile, geo = new THREE.LatheGeometry([[0, P[0][1]], ...P, [0, P[P.length - 1][1]]].map(p => new THREE.Vector2(...p)), 80), p = geo.attributes.position, uv = geo.attributes.uv, H = P[P.length - 1][1];
  for (let i = 0; i < p.count; i++) uv.setXY(i, Math.min(.995, Math.max(.005, D.mid + .985 * p.getX(i) / D.wide)), p.getY(i) / H);   // the photo lies on the front and, mirrored, on the back
  K.add(geo, skin, 0, 0, 0, g);""", 'plate': """  const g = K.group(0, 0, 0, o.parent || K.scene), path = (Q, S) => { Q.forEach(([x, y], i) => i ? S.lineTo(x, y) : S.moveTo(x, y)); S.closePath(); return S; };
  for (const s of D.shapes) { const S = path(s.edge, new THREE.Shape()); S.holes = s.holes.map(h => path(h, new THREE.Path())); const t = (o.depth || D.depth), b = t * .16, geo = new THREE.ExtrudeGeometry(S, { depth: t - 2 * b, bevelEnabled: true, bevelThickness: b, bevelSize: b, bevelOffset: -b, bevelSegments: 3 }), p = geo.attributes.position, uv = geo.attributes.uv; for (let i = 0; i < p.count; i++) uv.setXY(i, p.getX(i) / D.size[0] + .5, p.getY(i) / D.size[1]); geo.translate(0, 0, -(t - 2 * b) / 2); K.add(geo, skin, 0, 0, 0, g); }""", 'relief': """  const g = K.group(0, 0, 0, o.parent || K.scene), n = D.verts.length, pos = new Float32Array(n * 6), uv = new Float32Array(n * 4), idx = [];
  D.verts.forEach(([x, y, z], i) => { pos.set([x, y, z], i * 3); pos.set([x, y, -z * D.back], (n + i) * 3); const U = [x / D.size[0] + .5, y / D.size[1]]; uv.set(U, i * 2); uv.set(U, (n + i) * 2); });   // front follows the photo, the back is a flatter copy
  for (let i = 0; i < D.faces.length; i += 3) { const [a, b, c] = D.faces.slice(i, i + 3); idx.push(a, b, c, n + a, n + c, n + b); }
  const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(pos, 3)); geo.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); geo.setIndex(idx); geo.computeVertexNormals(); K.add(geo, skin, 0, 0, 0, g);"""}[kind]
    js = f"""// {name}: made from a picture by scripts/from_image.py ({kind}). The front is the photo, the back is invented.
export const meta = {{ name: {json.dumps(name)}, elevation: 10, azimuth: 24 }};
const D = {json.dumps(data, separators=(',', ':'))};
const img = new Image(); img.src = '{uri(T)}'; await img.decode();
export function build(K, o = {{}}) {{
  const {{ THREE }} = K, t = new THREE.Texture(img); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; t.needsUpdate = true;
  const skin = new THREE.MeshPhysicalMaterial({{ map: t, roughness: {fin[0]}, metalness: {fin[1]}, clearcoat: {.6 if A.finish == 'gloss' else 0}, clearcoatRoughness: .15 }});
{code}
  g.scale.setScalar(o.scale || 1); return g;
}}
"""
    f = f'{A.out}/{slug}.js'; open(f, 'w').write(js); st = dict(name=name, kind=kind, guess=guess, sure=sure, symmetry=round(sym, 3), holes=round(float(holes), 3), height_m=A.height, width_m=r3(w * s), palette=pal, depth=D is not None, module=os.path.basename(f), kb=round(os.path.getsize(f) / 1024)); json.dump(st, open(A.out + '/study.json', 'w'), indent=1)
    print(f"{f}: {kind}" + ('' if A.kind else f' (guessed, {sure} sure)') + f", symmetry {sym:.2f}, holes {holes:.0%}, {A.height * 100:.0f} cm tall, {w * s * 100:.0f} cm wide, {st['kb']} KB\nLook at {A.out}/cutout.png first: is all of the object there and nothing else? Then: node studio/export.js {f} <out> --game")

if __name__ == '__main__': main()
