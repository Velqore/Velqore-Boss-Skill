"""All sound of BOSS ONE, made from numbers: a six-cylinder engine from its firing pulses, wind, tyres, a dark street pulse with a tabla in it, and silence where the world stops."""
import os, sys; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../../scripts')
import numpy as np
from soundkit import Kit, SR, flt, U, pi2
if not os.path.exists(H + '/voice.wav'): import subprocess; subprocess.run([sys.executable, H + '/voice.py'], check=True)
k = Kit(H); D = k.dur; rs = np.random.default_rng(8); u = np.arange(k.n) / SR; cur = lambda P: np.interp(u, [p[0] for p in P], [p[1] for p in P])
CUT = dict(glass=1.58, sig=3.06, burst=4.62, chase=6.10, helm=8.36, wheel=9.76, front=11.20, freeze=12.14, go=18.42, br1=18.74, br2=20.02, red=21.30, brake=21.86, helm2=23.10, dadi=25.66, hero=27.90)
# ---- engine: rpm over the film with gear changes, three pulses a turn, gentle saturation, the body of the exhaust as two soft resonances
rpm = [(0, 2300), (1.5, 2600), (3.1, 3000), (4.5, 5200), (4.66, 10200), (4.95, 8800), (5.0, 6800), (5.6, 7400), (5.62, 9200), (6.05, 11600)]
def gears(a, b, lo, hi, n):
    d = (b - a) / n
    return [q for i in range(n) for q in ((a + i * d + .03, lo + (hi - lo) * .12 * i / n), (a + (i + 1) * d - .01, hi))]
rpm += [(6.12, 8200)] + gears(6.14, 8.34, 8000, 11400, 4) + gears(8.4, 9.74, 8600, 11600, 2) + gears(9.8, 12.05, 8200, 11900, 4) + [(12.14, 9800), (12.5, 1500), (18.2, 1450), (18.38, 9400)] + gears(18.45, 21.26, 8300, 11900, 5) + [(21.3, 9000), (21.86, 11200), (21.95, 9800), (22.12, 11000), (22.3, 8200), (22.44, 9600), (22.65, 6200), (22.95, 3300), (23.3, 2500), (25.6, 2300), (27.9, 2300), (31.4, 2300), (40, 2300)]
rpm.sort(); r = cur(rpm); r *= 1 + .006 * np.sin(pi2 * 6.1 * u) + .004 * np.interp(u, np.arange(0, D + 4, .04), rs.standard_normal(len(np.arange(0, D + 4, .04)))); dop = cur([(0, 1), (5.7, 1.05), (5.93, 1.05), (6.06, .84), (6.1, 1), (18.74, 1.05), (18.98, 1.05), (19.16, .86), (20.0, .80), (20.02, 1), (40, 1)]); f = r / 60 * 3 * dop; ph = np.cumsum(f) / SR
x = sum(np.sin(pi2 * h * ph + h * h * .7) / h ** e for h, e in ((.5, .2), (1, .55), (1.5, .9), (2, .75), (2.5, 1.0), (3, .85), (4, .95), (5, 1.05), (6, 1.1), (8, 1.25))); x += .35 * np.sin(pi2 * ph / 3 + .4); n = flt(rs.standard_normal(k.n), 'band', [500, 3600]); x += .55 * n / n.std() * (.5 + .5 * np.sin(pi2 * ph)); x = np.tanh(x * .62); x = .60 * flt(x, 'low', 2100) + .55 * flt(x, 'band', [150, 520]) + .16 * flt(x, 'band', [2100, 4200])
lvl = cur([(0, .10), (1.5, .16), (3.0, .22), (3.9, .30), (4.45, .16), (4.60, .2), (4.72, .92), (5.1, .55), (5.6, .62), (5.95, 1.0), (6.08, .72), (6.3, .50), (8.3, .50), (8.4, .36), (9.7, .42), (9.85, .56), (12.0, .62), (12.12, .55), (12.30, .03), (18.2, .03), (18.36, .7), (18.7, .85), (18.98, 1.0), (19.3, .62), (19.95, .42), (20.05, .74), (21.25, .78), (21.32, .16), (21.84, .2), (21.95, .75), (22.7, .5), (23.0, .24), (23.3, .10), (27.6, .07), (28.2, .10), (31.0, .13), (31.4, .12), (40, 0)]); x *= lvl
pan = cur([(0, 0), (5.7, 0), (6.05, .5), (6.1, 0), (18.74, -.5), (19.1, .25), (20, 0), (40, 0)]); i = np.arange(k.n)
for ch, s in ((0, -1), (1, 1)): y = x * np.sqrt(.5 * (1 + s * pan)) * 1.41; k.sfx[:, ch] += .115 * y; k.sfx_r[:, ch] += .115 * .16 * y
# ---- wind and road, tyres
w = flt(rs.standard_normal(k.n), 'band', [180, 1500]); w /= w.std(); wl = cur([(0, 0), (4.6, 0), (4.8, .5), (6.05, 1), (12.1, 1), (12.3, .05), (18.3, .05), (18.6, 1), (21.2, 1), (21.3, .1), (21.86, .7), (22.9, .1), (23.2, 0), (40, 0)]); k.sfx[:, 0] += .013 * w * wl; k.sfx[:, 1] += .013 * np.roll(w, 911) * wl
def tyre(a, b, g, q=780):
    m = int((b - a) * SR); v = np.arange(m) / SR; z = flt(rs.standard_normal(m), 'band', [q * .80, q * 1.25]); s = z / z.std() * .7 + .35 * np.sin(pi2 * np.cumsum(q * (1 + .03 * np.sin(pi2 * 23 * v) - .10 * v / (b - a))) / SR); e = np.minimum(1, v / .06) * np.minimum(1, (b - a - v) / .22); k.fx(flt(s, 'low', 2600) * e, a, g, 0, .4)
tyre(11.45, 12.26, .020); tyre(22.02, 23.02, .030, 700)
# cabs that fall behind, lamp posts, bridge cables: short breaths of air, left and right
for j, t in enumerate((6.62, 7.12, 7.72, 8.20, 8.62, 8.98, 9.36, 9.9, 10.25, 10.6, 11.0, 11.35)): k.fx(k.whoosh(.34), t - .15, .030, (-.7, .7)[j % 2], .2)
for j in range(9): k.fx(k.whoosh(.16), 20.06 + j * .135, .017, .75, .25)
# ---- hook: glass, pigeons, signal
for t in np.arange(.06, 1.52, .067): k.fx(k.clink(2050 + 260 * np.sin(t * 40)), t, .013 * (1.2 - .5 * (t > .8)), .15, .35)
k.fx(k.creak(.9, 210), 1.62, .012, .2, .5); k.fx(k.creak(.7, 190), 2.4, .010, .2, .5); [k.fx(k.paper(.10), 1.92 + .058 * j + .012 * np.sin(j * 7), .018 * (1 - j / 26), -.6 + 1.2 * ((j * 37) % 10) / 10, .4) for j in range(20)]; k.fx(k.wash(1.6, 900, 5200, .5), 3.0, .012, 0, .5)
for t, g in ((.20, .06), (.92, .07), (1.70, .07), (2.45, .08), (3.10, .09), (3.70, .10), (4.05, .11), (4.30, .12)): k.fx(k.thud(41, .8), t, g, 0, .4)
k.rise(3.5, 4.5, .020); k.cut(4.62, 1.15); k.fx(k.thud(46, 1.0), 4.66, .15, 0, .5)
for c, s in (('glass', .5), ('sig', .5), ('chase', 1.0), ('helm', .6), ('wheel', .9), ('front', .6), ('br1', 1.1), ('br2', .9), ('red', .5), ('brake', .8), ('dadi', .35), ('hero', .7)): k.cut(CUT[c], s)
# ---- the world stops: everything is pulled away, one breath, one heart
v = U(.9); k.fx(np.sin(pi2 * np.cumsum(420 * np.exp(-v * 4.2) + 34) / SR) * np.minimum(1, v / .01) * np.minimum(1, (.9 - v) / .3), 12.12, .085, 0, .6); k.fx(k.wash(1.1, 600, 6400, .08), 12.14, .020, 0, .7)
for t in np.arange(12.95, 18.0, .98): k.fx(k.thud(50, .5), t, .070, 0, .3); k.fx(k.thud(46, .45), t + .22, .045, 0, .3)
for t, q in ((13.4, 1175), (14.6, 880), (15.1, 1320), (16.05, 988), (16.6, 1480), (17.35, 1175), (17.95, 1760)): k.fx(k.bell(q, 2.4), t, .012, .5 * np.sin(q), .9)
k.rise(17.7, 18.4, .030); k.fx(k.thud(44, .9), 18.42, .13, 0, .4)
k.fx(k.tick(900, .12), 21.46, .05, .1, .3); k.fx(k.bell(622, .5), 21.47, .022, 0, .3); k.fx(k.thud(70, .4), 23.0, .06, 0, .3); k.fx(k.pop(420, 900), 24.03, .05, 0, .3); k.fx(k.pop(300, 640), 24.10, .035, 0, .3)
for t in (26.62, 26.80, 26.98, 27.16, 27.34): k.fx(k.whoosh(.12), t, .012, .2, .2)
k.fx(k.clink(1900), 29.52, .055, .3, .7); k.fx(k.clink(2850), 29.55, .028, .3, .7); k.rise(30.7, 31.35, .010)
for l in ('e1', 'd1', 'e2', 'd2'): k.fx(k.tick(2100, .05), k.line(l) - .07, .022, 0, .1); k.fx(k.paper(.06), k.line(l) - .05, .016, 0, .1)
# ---- music in D minor, 126 beats a minute: a low engine of strings and bass that starts with the car
b = 60 / 126
def drive(a, e, prog, full=1.):
    t, j = a, 0
    while t < e - .02:
        c = prog[(j // 16) % len(prog)]; root = c[0] - 12 if c[0] > 47 else c[0]
        if j % 4 == 0: k.note(k.tabla(0, 1), t, .46 * full, 0, .12); k.note(k.bass(root - 0, round(b * .9, 3)), t, .42 * full, 0, .05)
        if j % 8 == 4: x_ = k.wash(.16, 900, 5200, .04); k.note(x_, t, .030 * full, 0, .35); k.note(k.tabla(1, 0), t, .22 * full, .15, .2)
        if j % 2 == 1: k.note(k.shaker(j % 5), t, .52 * full, .35 * (-1) ** (j // 2), .1)
        if j % 16 in (3, 6, 11, 14): k.note(k.tabla(1, j % 3 == 0), t, .20 * full, -.2, .2)
        k.note(k.ost((c[0], c[0] + 12, c[2] - 12, c[0] + 12, c[0], c[3] - 12, c[2] - 12, c[0] + 12)[j % 8], .24), t, .40 * full * (1 if j % 4 == 0 else .72), (-.35, .35)[j % 2], .2); t += b / 4; j += 1
    for q in range(int(np.ceil((e - a) / (b * 4)))): c = prog[q % len(prog)]; d = min(b * 4 + .5, e - a - q * b * 4 + .3); [k.note(k.pad(m, round(d, 2)), a + q * b * 4, .62 * full, (z - 1.5) * .35) for z, m in enumerate(c)]
drive(4.66, 12.14, [k.Dm, k.Bb, k.F, k.C]); drive(18.42, 21.30, [k.Dm, k.Bb], 1.1)
[k.note(k.pad(m, 4.2, 1.9), .0, .45, z * .3) for z, m in enumerate((38, 45, 50))]; [k.note(k.pad(m, 6.2, 1.5), 12.3, .62, (z - 1.5) * .4) for z, m in enumerate((50, 57, 62, 69))]; [k.note(k.pluck(m, 2.4), t, .30, .2, .8) for t, m in ((13.05, 74), (14.55, 69), (15.30, 77), (16.0, 76), (16.75, 72), (17.32, 74), (18.0, 81))]
# Dadi's theme: the same key, but home
[k.note(k.tanpura(m), t, .55, p, .3) for t, m, p in ((24.75, 45, -.4), (25.2, 50, .4), (25.7, 50, -.4), (26.6, 45, .4), (27.1, 50, -.3))]; [k.note(k.pluck(m), t, .34, .1, .5) for t, m in ((25.70, 74), (25.93, 77), (26.16, 76), (27.45, 74), (27.68, 69))]
[k.note(k.pad(m, 3.6), 27.95, .75, (z - 1.5) * .35) for z, m in enumerate((38, 50, 57, 62, 66))]; k.note(k.bass(38, 2.4), 27.95, .55); [k.note(k.pluck(m, 2.6), t, .36, .15, .6) for t, m in ((28.0, 74), (28.24, 78), (28.48, 81), (29.42, 86), (29.9, 81), (30.4, 78))]; k.note(k.tabla(0, 1), 27.95, .5); k.note(k.tabla(0, 1), 29.42, .5)
k.air(120, 900, .010, 0, 4.7); k.air(200, 1400, .008, 22.9, 27.9, 7)
k.finish(loop=True, score=-8.5, effects=-8.0)
