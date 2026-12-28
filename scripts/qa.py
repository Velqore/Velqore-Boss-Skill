#!/usr/bin/env python3
"""Check a finished film the way a viewer and a platform would.

    python3 qa.py film.mp4 [--film <film dir>] [--sheet sheet.jpg] [--loop]

Frame count, black or frozen stretches, sudden jumps between frames, loudness and peak, loop seam, first-second motion, and a contact sheet to LOOK at.
"""
import json, os, re, subprocess, sys
import numpy as np
A = sys.argv[1:]; opt = lambda k, d=None: A[A.index(k) + 1] if k in A else d
if not A: sys.exit(__doc__)
v = A[0]; P = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-count_packets', '-show_entries', 'stream=codec_type,width,height,nb_read_packets,r_frame_rate:format=duration,size', '-of', 'json', v], capture_output=True, text=True).stdout); V = next(s for s in P['streams'] if s['codec_type'] == 'video'); n = int(V['nb_read_packets']); a, b = map(int, V['r_frame_rate'].split('/')); fps = a / b; dur = float(P['format']['duration']); bad = []
print(f"{V['width']}x{V['height']} {fps:g} fps, {n} frames, {dur:.2f} s, {int(P['format']['size']) / 1e6:.1f} MB")
if opt('--film'):
    J = lambda f: json.load(open(f'{opt("--film")}/{f}')) if os.path.exists(f'{opt("--film")}/{f}') else {}; want = round((J('timeline.json').get('dur') or J('film.json').get('dur') or 10) * fps)
    if want != n: bad.append(f'{n} frames, the timeline needs {want}')
w, h = 108, round(108 * V['height'] / V['width']); r = subprocess.run(['ffmpeg', '-v', 'error', '-i', v, '-vf', f'scale={w}:{h}:flags=area', '-pix_fmt', 'gray', '-f', 'rawvideo', '-'], capture_output=True).stdout; F = np.frombuffer(r, np.uint8).reshape(-1, h, w).astype(np.float32); d = np.abs(np.diff(F, axis=0)).mean((1, 2)); m = np.array([np.median(d[max(0, i - 6):i + 7]) for i in range(len(d))]); J = [round((i + 1) / fps, 2) for i in range(len(d)) if d[i] > max(5, 4 * m[i])]
print('cuts or jumps at', J, '(every one should be a cut you planned)')
dark = F.mean((1, 2)) < 5
if dark[1:-1].any(): bad.append(f'black frames at {round(float(np.flatnonzero(dark)[0] / fps), 2)} s')
run = 0
for i, q in enumerate(d):
    run = run + 1 if q < .02 else 0
    if run == int(fps * 1.0): bad.append(f'picture is frozen for a second around {i / fps:.1f} s')
if d[:int(fps)].mean() < .35: bad.append('almost nothing moves in the first second: weak hook')
if '--loop' in A: d = lambda i, j: float(np.abs(F[i].astype(np.float32) - F[j].astype(np.float32)).mean()); s, m = d(-1, 0), max(d(-2, -1), d(0, 1)); print('loop seam', round(s, 1), 'against', round(m, 1), 'for the frames around it (under 3, or close to its neighbours, is invisible)'); s > max(6, 1.6 * m) and bad.append('the loop has a visible jump')
if any(s['codec_type'] == 'audio' for s in P['streams']):
    e = subprocess.run(['ffmpeg', '-hide_banner', '-i', v, '-af', 'ebur128=peak=true', '-vn', '-f', 'null', '-'], capture_output=True, text=True).stderr; g = lambda k: float(re.findall(k + r':\s+(-?[\d.]+)', e)[-1]); I, T = g('I'), g('Peak'); print(f'sound {I} LUFS, peak {T} dB'); abs(I + 14) > 1.2 and bad.append(f'loudness {I}, aim for -14'); T > -1 and bad.append(f'peak {T} dB will clip after upload')
else: bad.append('no sound track')
o = opt('--sheet')
if o: subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', v, '-vf', f"fps={24 / dur},scale={'220' if h > w else '380'}:-2,tile={'8x3' if h > w else '6x4'}", '-frames:v', '1', '-q:v', '3', o]); print('look at', o)
[print('PROBLEM', x) for x in bad]; print('clean' if not bad else f'{len(bad)} problems'); sys.exit(1 if bad else 0)
