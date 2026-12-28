#!/usr/bin/env python3
"""Work with spatial prompts: one JSON file describes where everything is, in space and in time.

    python3 spatial.py lint   shots.json                     find mistakes before anything is drawn
    python3 spatial.py board  shots.json board.jpg           quick blocked-out storyboard (depth, focus, light, text, safe zones)
    python3 spatial.py prompt shots.json [--for video|image] [--shot s03]   text prompts for an AI video or image model
    python3 spatial.py three  shots.json [--shot s03]        camera, light, focus and positions for the engine
    python3 spatial.py new    measured.json shots.json       start a file from a decoded video
The format is explained in references/spatial-prompts.md.
"""
import json, math, sys

def pos(b):
    x, y = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2; h = 'left edge' if x < .2 else 'left third' if x < .4 else 'centre' if x <= .6 else 'right third' if x <= .8 else 'right edge'; v = 'top' if y < .25 else 'upper' if y < .42 else 'middle' if y <= .6 else 'lower' if y <= .8 else 'bottom'; s = (b[2] - b[0]) * (b[3] - b[1]); size = 'filling the frame' if s > .55 else 'large' if s > .22 else 'medium' if s > .07 else 'small'
    return f'{size}, {v} {h}'.replace('middle centre', 'dead centre')
over = lambda a, b: max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(0, min(a[3], b[3]) - max(a[1], b[1])); area = lambda b: max(1e-6, (b[2] - b[0]) * (b[3] - b[1]))
mm = lambda fov: 12 / math.tan(math.radians(fov) / 2); fov_of = lambda m: math.degrees(2 * math.atan(12 / m))
SAFE = dict(top=.11, bottom=.80, right=.88)

WIDE = {'w': 1920, 'h': 1080}
frame_of = lambda D, s: WIDE if s.get('frame') == '16:9' else D.get('frame', {'w': 1080, 'h': 1920})

def lint(D):
    E, W = [], []; keys = {}
    if not D.get('shots'): return ['no shots'], []
    for i, s in enumerate(D['shots']):
        n = s.get('id', i); f = frame_of(D, s); tall = f['h'] > f['w']; e = lambda m: E.append(f'{n}: {m}'); w = lambda m: W.append(f'{n}: {m}')
        for k in ('t', 'place', 'camera', 'layers', 'light', 'action'):
            if not s.get(k): e(f'missing "{k}"')
        L = s.get('layers', []); C = s.get('camera', {})
        for l in L:
            b = l.get('box')
            if not b or len(b) != 4 or b[0] >= b[2] or b[1] >= b[3]: e(f'layer "{l.get("what", "?")[:30]}" needs box [left, top, right, bottom]'); continue
            if b[0] < -.6 or b[2] > 1.6 or b[1] < -.6 or b[3] > 1.6: w(f'"{l["what"][:30]}" is mostly outside the picture')
            if 'z' not in l: e(f'"{l["what"][:30]}" has no distance z')
        L = [l for l in L if l.get('box') and 'z' in l]
        if len(L) and len({round(math.log2(max(.1, l['z']))) for l in L}) < 2 and not s.get('flat'): w('everything sits at one distance; put something near the lens or far behind (or set "flat": true)')
        fo = C.get('focus'); hero = next((l for l in L if l.get('id') == fo), None) if fo else None
        if fo and not hero: e(f'focus is on "{fo}" but no layer has that id')
        if hero:
            for l in L:
                if l is not hero and l['z'] < hero['z'] and over(l['box'], hero['box']) / area(hero['box']) > .4 and not l.get('glass'): w(f'"{l["what"][:26]}" stands in front of the focus subject')
            c = hero['box']; x, y = (c[0] + c[2]) / 2, (c[1] + c[3]) / 2
            if tall and (y < SAFE['top'] or y > SAFE['bottom'] or (x > SAFE['right'] and y > .45)): w('the focus subject sits where the app puts its own buttons and text')
        for t in s.get('text', []):
            b = t.get('box')
            if not b: e('text without a box'); continue
            if len(t['say'].split()) > 5: w(f'text "{t["say"][:30]}" is longer than five words')
            if tall and (b[1] < SAFE['top'] * .8 or b[3] > .82): w(f'text "{t["say"][:20]}" is under the app\'s own interface')
            for l in L:
                if l.get('face') and over(b, l['face'] if isinstance(l['face'], list) else l['box']) / area(b) > .1: e(f'text "{t["say"][:20]}" covers the face of "{l["what"][:20]}"')
        for l in L:
            if l.get('map') == 'india':
                b = l['box']
                if not l.get('complete'): e('India map must be complete: official boundary, Lakshadweep, Andaman and Nicobar ("complete": true once checked)')
                if min(b) < 0 or max(b) > 1: e('India map is cropped by the frame')
                for q in [x for x in L if x is not l and x['z'] < l['z']] + s.get('text', []):
                    if over(q['box'], b) / area(b) > .01: e(f'"{q.get("what", q.get("say"))[:24]}" covers part of the India map')
        k = s.get('light', {}).get('from')
        if k: keys.setdefault(s.get('place'), {}).setdefault(k, []).append(n)
        if any(q in ' '.join(s.get('sound', [])).lower() for q in ('bang', 'boom', 'explosion', 'slam')): w('loud hit in the sound list; use a soft thud')
        if i == 0 and not D.get('library'):
            if s['t'][1] - s['t'][0] > 4 and len(s.get('action', [])) < 2: w('the opening holds more than 4 s with one event')
            if not s.get('text') and not s.get('say'): w('nobody speaks or writes in the opening; the hook needs words or a visible question')
    for p, k in ({} if D.get('library') else keys).items():
        if len(k) > 1 and p: W.append(f'"{p}": the main light comes from different sides {({a: b for a, b in k.items()})}; fine if time passes, wrong otherwise')
    t = [s['t'] for s in D['shots'] if s.get('t')] if not D.get('library') else []
    for a, b in zip(t, t[1:]):
        if b[0] < a[1] - .05: E.append(f'shots overlap at {b[0]}')
    return E, W

def sentence(D, s, kind):
    C, G, k = s['camera'], s.get('light', {}), D.get('look', {}); L = sorted(s['layers'], key=lambda l: l['z']); out = []
    lens = C.get('lens') or round(mm(C['fov'])) if C.get('fov') or C.get('lens') else None; fr = frame_of(D, s); out.append(f"{'Vertical 9:16' if fr.get('h', 1) > fr.get('w', 0) else 'Wide 16:9'} {kind}. {C.get('shot', 'Shot')}{f', {lens} mm lens' if lens else ''}, camera {C.get('height', 'at eye level') if isinstance(C.get('height'), str) else str(C.get('height', 1.5)) + ' m high'}, {C.get('angle', 'level')}.")
    z = [l['z'] for l in L]; third = lambda l: 'Foreground' if l['z'] <= z[0] * 1.35 and len(L) > 1 and l['z'] < z[-1] * .6 else 'Background' if l['z'] >= z[-1] * .75 and len(L) > 1 else 'Middle ground'
    for g in ('Foreground', 'Middle ground', 'Background'):
        q = [l for l in L if third(l) == g]
        if q: out.append(f"{g}: " + '; '.join(f"{l['what']} ({pos(l['box'])}{', soft out of focus' if l.get('sharp') is False else ''}{', ' + l['light'] if l.get('light') else ''})" for l in q) + '.')
    f = next((l['what'] for l in L if l.get('id') == C.get('focus')), None); f and out.append(f"Sharp focus on {f}{', ' + C['blur'] if C.get('blur') else ', shallow depth of field'}.")
    out.append('Light: ' + ', '.join(str(x) for x in (G.get('key'), G.get('pattern'), G.get('fill') and 'fill: ' + G['fill'], G.get('practical'), G.get('ratio') and f"contrast {G['ratio']}") if x) + '.'); s.get('air') and out.append(f"Air: {s['air']}.")
    if kind == 'video': out.append('Camera move: ' + C.get('move', 'locked off') + '.'); out.append('Action: ' + ' '.join(f'[{a:g}s] {b}.' if not isinstance(a, str) else f'{b}.' for a, b in s['action'])); G.get('change') and out.append(f"The light changes: {G['change']}.")
    else: out.append('Moment: ' + s['action'][min(len(s['action']) - 1, s.get('still', 0))][1] + '.')
    k.get('material') and out.append('Materials: ' + k['material'] + '.'); k.get('palette') and out.append('Colours: ' + (', '.join(k['palette']) if isinstance(k['palette'], list) else k['palette']) + '.'); k.get('finish') and out.append('Finish: ' + k['finish'] + '.')
    if s.get('text'): out.append('Leave clean space for a caption added later at ' + ', '.join(pos(t['box']) for t in s['text']) + '; do not draw any letters.')
    k.get('avoid') and out.append('Avoid: ' + k['avoid'] + '.'); return ' '.join(out)

def three(D, s):
    C = s['camera']; fr = frame_of(D, s); fov = C.get('fov') or fov_of(C.get('lens', 45)); h = C['height'] if isinstance(C.get('height'), (int, float)) else 1.5; ty = math.tan(math.radians(fov) / 2); tx = ty * fr['w'] / fr['h']; pit = math.radians(C.get('pitch', 0)); o = [f"// {s.get('id')}  {s['t'][0]}-{s['t'][1]} s  {s.get('job', '')}"]; at = lambda b, z: ((b[0] + b[2]) / 2 * 2 - 1, 1 - (b[1] + b[3]) / 2 * 2, z)
    def world(b, z): u, v, d = at(b, z); y, zz = v * ty * d, -d; return [round(u * tx * d, 2), round(h + y * math.cos(pit) + d * math.sin(pit), 2), round(zz * math.cos(pit) + y * math.sin(pit), 2)]
    far = 3; o.append(f"look([0, {h}, 0], [0, {round(h + math.tan(pit) * far, 2)}, {-far}], {round(fov, 1)}, {{ hand: {C.get('hand', .3)} }}); // {C.get('move', 'locked off')}")
    for l in sorted(s['layers'], key=lambda l: l['z']): p = world(l['box'], l['z']); o.append(f"// {l.get('id', '-'):8s} {l['what'][:48]:48s} centre {p}  size {round((l['box'][2] - l['box'][0]) * 2 * tx * l['z'], 2)} x {round((l['box'][3] - l['box'][1]) * 2 * ty * l['z'], 2)} m")
    hero = next((l for l in s['layers'] if l.get('id') == C.get('focus')), None); hero and o.append(f"focusOn({world(hero['box'], hero['z'])}, {C.get('blur_px', 14)});"); G = s.get('light', {}); d = {'left': [-1, .5, .4], 'right': [1, .5, .4], 'back left': [-1, .6, -.8], 'back right': [1, .6, -.8], 'back': [0, .5, -1], 'front': [0, .6, 1], 'front left': [-.8, .5, .8], 'front right': [.8, .5, .8], 'top': [.1, 1, .1], 'below': [0, -.6, .8]}.get(G.get('from')); d and o.append(f"sunAt({d}, [0, {h}, -2], 2.5, 6, {G.get('power', 8)}, '{G.get('colour', '#ffe0b0')}'); // {G.get('key', '')}"); return '\n'.join(o)

def board(D, out):
    import cv2, numpy as np
    fr = D.get('frame', {'w': 1080, 'h': 1920}); H = 430; W = int(H * fr['w'] / fr['h']); T = []; F = cv2.FONT_HERSHEY_SIMPLEX
    for s in D['shots']:
        p = np.full((H, W, 3), 34, np.uint8); L = sorted(s['layers'], key=lambda l: -l['z']); z = [math.log(max(.05, l['z'])) for l in L] or [0]; a, b = min(z), max(z)
        for l, q in zip(L, z):
            k = 1 - (q - a) / (b - a) if b > a else .5; c = tuple(int(v) for v in cv2.applyColorMap(np.uint8([[int(40 + 190 * k)]]), cv2.COLORMAP_TURBO)[0, 0]); x0, y0, x1, y1 = [int(v * m) for v, m in zip(l['box'], (W, H, W, H))]; o = p.copy(); cv2.rectangle(o, (x0, y0), (x1, y1), c, -1); p = cv2.addWeighted(o, .62, p, .38, 0); foc = l.get('id') and l.get('id') == s['camera'].get('focus'); cv2.rectangle(p, (x0, y0), (x1, y1), (255, 255, 255) if foc else c, 2 if foc else 1); cv2.putText(p, (l.get('id') or l['what'])[:16], (max(2, x0 + 3), min(H - 4, max(12, y0 + 13))), F, .36, (255, 255, 255), 1, cv2.LINE_AA)
            if isinstance(l.get('face'), list): f = [int(v * m) for v, m in zip(l['face'], (W, H, W, H))]; cv2.ellipse(p, ((f[0] + f[2]) // 2, (f[1] + f[3]) // 2), ((f[2] - f[0]) // 2, (f[3] - f[1]) // 2), 0, 0, 360, (255, 255, 255), 1)
        for t in s.get('text', []): x0, y0, x1, y1 = [int(v * m) for v, m in zip(t['box'], (W, H, W, H))]; cv2.rectangle(p, (x0, y0), (x1, y1), (0, 0, 0), -1); cv2.putText(p, t['say'][:18], (x0 + 3, (y0 + y1) // 2 + 4), F, .36, (60, 220, 255), 1, cv2.LINE_AA)
        d = {'left': (0, .4, .2, .5), 'right': (1, .4, .8, .5), 'back left': (.05, .1, .25, .3), 'back right': (.95, .1, .75, .3), 'back': (.5, .02, .5, .2), 'front': (.5, .98, .5, .84), 'front left': (.03, .9, .2, .76), 'front right': (.97, .9, .8, .76), 'top': (.5, 0, .5, .16), 'below': (.5, 1, .5, .86)}.get(s.get('light', {}).get('from'))
        if d: cv2.arrowedLine(p, (int(d[0] * W), int(d[1] * H)), (int(d[2] * W), int(d[3] * H)), (90, 230, 255), 3, cv2.LINE_AA, tipLength=.35)
        if H > W: cv2.line(p, (0, int(.11 * H)), (W, int(.11 * H)), (90, 90, 90), 1); cv2.line(p, (0, int(.80 * H)), (W, int(.80 * H)), (90, 90, 90), 1)
        bar = np.full((40, W, 3), 14, np.uint8); cv2.putText(bar, f"{s.get('id')} {s['t'][0]:g}-{s['t'][1]:g}s", (4, 14), F, .40, (0, 255, 255), 1, cv2.LINE_AA); cv2.putText(bar, s['camera'].get('move', 'locked off')[:int(W / 6.3)], (4, 32), F, .33, (220, 220, 220), 1, cv2.LINE_AA); T.append(np.vstack([bar, p]))
    n = max(1, min(len(T), int(1900 / (W + 6)))); T += [np.zeros_like(T[0])] * (-len(T) % n); cv2.imwrite(out, np.vstack([np.hstack([np.hstack([t, np.zeros((t.shape[0], 6, 3), np.uint8)]) for t in T[i:i + n]]) for i in range(0, len(T), n)]), [1, 88]); print(out)

def new(m, out):
    M = json.load(open(m)); S = []
    for s in M['shots']:
        d = s.get('depth') or {}; b = s['light']; S.append(dict(id=f"s{s['n']:02d}", t=[s['start'], s['end']], job='TODO why this shot exists', place='TODO', camera=dict(shot='TODO', height=1.5, angle='TODO', lens=45, move=s['camera']['move'], focus='hero', measured=dict(zoom=s['camera']['zoom'], pan=s['camera']['dx'], tilt=s['camera']['dy'], roll=s['camera']['roll'], focus_path=s['focus_path'])), layers=[dict(id='hero', what='TODO', z=2.0, box=[.3, .3, .7, .7])], light=dict(key='TODO', ratio=f"{b['white']}:{max(1, b['black'])}", measured=b), action=[[0, 'TODO']], text=[dict(say='TODO', box=[s['text'][2], s['text'][0], s['text'][3], s['text'][1]])] if s.get('text') else [], palette=[p[0] for p in s['palette'][:5]], depth_shares={k: d.get(k) for k in ('near', 'mid', 'far')}))
    json.dump(dict(title=M['source'], frame=dict(w=M['width'], h=M['height'], fps=M['fps']), look={}, shots=S), open(out, 'w'), indent=1, ensure_ascii=False); print(out, len(S), 'shots to describe')

def main():
    A = sys.argv[1:]; opt = lambda k, d=None: A[A.index(k) + 1] if k in A else d
    if len(A) < 2: sys.exit(__doc__)
    if A[0] == 'new': return new(A[1], A[2])
    D = json.load(open(A[1])); S = [s for s in D['shots'] if opt('--shot') in (None, s.get('id'))]
    if A[0] == 'lint': E, W = lint(D); [print('ERROR ', e) for e in E]; [print('check ', w) for w in W]; print(f"{len(D['shots'])} shots, {len(E)} errors, {len(W)} things to check"); sys.exit(1 if E else 0)
    if A[0] == 'board': return board(D, A[2])
    if A[0] == 'prompt': return [print(f"## {s.get('id')}  ({s['t'][0]:g}-{s['t'][1]:g} s)\n{sentence(D, s, opt('--for', 'video'))}\n") for s in S]
    if A[0] == 'three': return [print(three(D, s) + '\n') for s in S]
    sys.exit(__doc__)
if __name__ == '__main__': main()
