"""Sound of THE RAIN PACT: 120 BPM, one beat = 0.5 s, every cut on a beat. Frame drum, plucked string, low flute, soft hits. The tabla-like and the northern colours answer each other and play together at the end. No voices, no loud bangs."""
import os, sys; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../../scripts')
import numpy as np
from soundkit import Kit, SR, flt, U, pi2
k = Kit(H); D = 40.0; B = .5; R = np.random.default_rng(7); f = lambda m: 440 * 2 ** ((m - 69) / 12)
def env(n, a, r): e = np.ones(n); i, j = max(1, int(a * SR)), max(1, int(r * SR)); e[:i] = np.linspace(0, 1, i); e[-j:] *= np.linspace(1, 0, j); return e
def drum(m=45, d=.55, tone=.75): u = U(d); q = f(m) * (1 + .5 * np.exp(-u * 26)); return (np.sin(pi2 * np.cumsum(q) / SR) * np.exp(-u * 7.5) * tone + flt(R.standard_normal(len(u)), 'band', [180, 1400]) * np.exp(-u * 34) * .16) * np.minimum(1, u / .003) * np.minimum(1, (d - u) / .05)
def tin(m=69, d=.5): u = U(d); return sum(np.sin(pi2 * f(m) * h * u) * np.exp(-u * (7 + 3 * i)) / (i + 1) for i, h in enumerate((1, 2.0, 3.02, 4.1))) * np.minimum(1, u / .002) * np.minimum(1, (d - u) / .06) * .34
def pluck(m, d=1.4, br=1.0): u = U(d); return sum(np.sin(pi2 * f(m) * h * (1 + .0004 * h * h) * u + .3 * h) * np.exp(-u * (2.2 + br * 1.1 * h)) / h ** 1.15 for h in range(1, 11)) * np.minimum(1, u / .004) * np.minimum(1, (d - u) / .1) * .30
def flute(m, d, bend=0.): u = U(d); vib = 1 + .006 * np.sin(pi2 * 5.1 * u) * np.minimum(1, u / .5); q = f(m) * 2 ** (bend * np.exp(-u * 9) / 12) * vib; ph = pi2 * np.cumsum(q) / SR; return (np.sin(ph) + .28 * np.sin(2 * ph) + .10 * np.sin(3 * ph) + .10 * flt(R.standard_normal(len(u)), 'band', [900, 3600])) * env(len(u), .07, .16) * .22
def low(m, d): u = U(d); ph = pi2 * f(m) * u; return (np.sin(ph) + .5 * np.sin(2 * ph + .4) + .22 * np.sin(3 * ph)) * env(len(u), .05, .2) * .30
def crackle(d, n, hi=6500): x = np.zeros(int(d * SR)); [x.__setitem__(slice(i, i + 260), x[i:i + 260] + R.standard_normal(260) * np.exp(-np.arange(260) / 40) * (.3 + R.random())) for i in R.integers(0, max(1, len(x) - 300), n)]; return flt(x, 'band', [1200, hi]) * .20
def thunder(d=2.4, c=190): u = U(d); x = flt(R.standard_normal(len(u)), 'low', c) * 6; m = np.interp(u, np.linspace(0, d, 14), R.random(14) * .7 + .3); return np.tanh(x * m) * np.minimum(1, u / .03) * np.exp(-u * 1.7) * np.minimum(1, (d - u) / .4) * .55
E_ = k.fx; N = k.note; at = lambda b: b * B
def dr(b, m, g=.5, p=0.): N(drum(m), at(b), g, p, .22)
def tn(b, m, g=.22, p=.3): N(tin(m), at(b), g, p, .3)
def pl(b, m, g=.40, p=-.2, d=1.4): N(pluck(m, d), at(b), g, p, .42)
def fl(b, m, n, g=.40, p=.1, bend=-.6): N(flute(m, at(n) * .96, bend), at(b), g, p, .6)
def lo(b, m, n, g=.44): N(low(m, at(n)), at(b), g, 0, .15)
# D minor pentatonic with a raised colour for the end
# 1 valley: wind, one held note, two flashes (beats 0-4)
k.air(120, 700, .026, 0, 4.2); k.air(500, 2400, .007, 0, 4.2, 9); lo(0, 38, 4, .30); fl(1, 69, 1.4, .26); fl(2.6, 65, 1.2, .24); E_(thunder(1.6), .0, .30, 0, .5); E_(thunder(1.6), 1.0, .28, .2, .5); E_(thunder(2.0), 1.5, .26, -.2, .5); E_(crackle(.3, 26), .0, .16, -.2, .4); E_(crackle(.4, 34), 1.0, .18, .2, .4); E_(crackle(.3, 24), 1.5, .16, -.2, .4)
# 2 Thor: heavy drum, low string  (4-8)
k.cut(2.0, .3, hi=False); [dr(b, m, g) for b, m, g in ((4, 33, .55), (5, 33, .40), (6, 33, .55), (6.84, 33, .46), (7.5, 38, .30))]; [pl(b, m, .42, -.3) for b, m in ((4, 38), (5, 41), (5.5, 43), (6, 45), (7, 38))]; lo(4, 26, 4, .46); E_(k.pop(300, 460), 2.45, .020, -.1, .2); E_(k.thud(52, .8), 3.42, .05, -.2, .4)
# 3 Indra: hand drums, bright string, small bells (8-12)
[tn(b, m, g, p) for b, m, g, p in ((8, 62, .26, .3), (8.5, 69, .16, .4), (8.75, 69, .13, .4), (9, 62, .24, .3), (9.5, 74, .16, .4), (10, 62, .26, .3), (10.5, 69, .17, .4), (10.75, 69, .13, .4), (11, 62, .26, .3), (11.25, 69, .15, .4), (11.5, 74, .18, .4), (11.75, 74, .14, .4))]; [pl(b, m, .38, .25) for b, m in ((8, 62), (8.5, 65), (9, 69), (9.75, 67), (10, 69), (10.5, 72), (11, 74))]; lo(8, 38, 4, .36); E_(k.whoosh(.8), 4.02, .030, .2, .5); [E_(k.bell(2093 + 400 * i, 1.0), 5.42 + .05 * i, .012, .3, .8) for i in range(3)]
# 4 eyes: two hits, one held breath (12-15)
k.cut(6.0, .3); dr(12, 31, .60, -.3); tn(12.5, 57, .34, .3); lo(12, 37, 3, .30); E_(k.ost(37, .9) if hasattr(k, 'ost') else k.thud(60, .5), 6.5, .05, 0, .3); [dr(b, 38, .22) for b in (14, 14.25, 14.5, 14.75)]; E_(crackle(.35, 30), 7.17, .16, 0, .4); E_(k.tick(1500, .05), 6.98, .03, -.2, .2); E_(k.tick(1500, .05), 7.06, .03, .2, .2)
# 5 the throw (15-18)
E_(k.rise(7.5, 8.02, .02) if False else k.wash(.5, 300, 1600, .7), 7.52, .014, -.2, .3); dr(16, 33, .66); E_(k.whoosh(.5), 7.98, .06, -.2, .3); E_(k.whoosh(.9), 8.12, .07, .2, .4); [dr(b, m, .30) for b, m in ((16.5, 38), (17, 38), (17.25, 40), (17.5, 41), (17.75, 43))]; lo(15, 38, 3, .34)
# 6 from above: both patterns together, faster (18-22)
[dr(18 + i * .5, 33 if i % 4 == 0 else 38, .42 if i % 4 == 0 else .22, -.3) for i in range(8)]; [tn(18.25 + i * .5, (69, 74, 69, 76)[i % 4], .16, .35) for i in range(8)]; [pl(18 + i * .5, m, .34, (-.3, .3)[i % 2]) for i, m in enumerate((62, 65, 69, 65, 67, 70, 74, 77))]; lo(18, 34, 2, .36); lo(20, 36, 2, .36); E_(k.wash(2.0, 260, 3200, .85), 9.0, .016, 0, .5); [E_(k.whoosh(.45), 9.0 + .42 * i, .022 + .004 * i, (-.7, .7)[i % 2], .4) for i in range(4)]
# 7 clash (22-26)
E_(k.whoosh(.3), 10.98, .06, 0, .3); k.cut(11.23, .3); E_(drum(28, 1.4, 1.0), 11.25, .085, 0, .5); E_(thunder(2.2, 220), 11.27, .17, 0, .5); [E_(k.bell(620 * r, 2.6), 11.25, .013, p, .8) for r, p in ((1, -.3), (1.48, .3), (2.09, 0))]; E_(crackle(1.0, 110), 11.46, .15, 0, .4); u = U(1.04); E_(flt(R.standard_normal(len(u)), 'band', [300, 900]) * (.5 + .5 * np.sin(pi2 * 18 * u)) * env(len(u), .1, .1), 11.46, .016, 0, .3); [dr(b, 38, .24) for b in (23.5, 24, 24.5)]; dr(25, 31, .55); E_(k.whoosh(.6), 12.5, .05, 0, .4); lo(22.5, 38, 3, .40)
# 8 one drop (26-30): almost nothing
k.cut(12.98, .4, hi=False); k.air(160, 800, .014, 13, 15, 3); E_(thunder(1.6, 150), 13.1, .15, .2, .6); fl(26.4, 69, 1.4, .20); E_(k.pop(900, 1900), 14.0, .070, -.3, .8); E_(k.bell(1760, 1.6), 14.02, .018, -.3, .9); fl(28.8, 74, 1.2, .24, .1, -1.2)
# 9 the cloud that fights (30-34): bouncy, comic
k.cut(14.98, .3, hi=False)
for b in range(30, 34):
    dr(b, 33 if b % 2 == 0 else 36, .46, -.2); tn(b + .5, 69, .22); tn(b + .75, 74, .14); E_(k.pop(260 + 60 * (b % 3), 420), at(b) + .02, .030, (-.5, .5)[b % 2], .2); E_(k.whoosh(.22), at(b) + .2, .020, (.6, -.6)[b % 2], .2)
[pl(30 + i * .5, m, .36, (-.25, .25)[i % 2], .6) for i, m in enumerate((62, 65, 67, 69, 72, 69, 67, 65))]; lo(30, 38, 2, .34); lo(32, 41, 2, .34)
u = U(.42); E_(np.sign(np.sin(pi2 * (430 + 24 * np.sin(pi2 * 21 * u)) * u)) * .12 * env(len(u), .03, .14), 16.05, .030, 0, .3)  # a cross goat
# 9b the duel (34-37): a drum for every blow
k.cut(16.98, .25)
for tt, m, w_ in ((17.25, 33, .30), (17.75, 31, .42), (18.25, 29, .50)): E_(k.whoosh(.26), tt - .10, .045, (-.4, .4)[m % 2], .3); N(drum(m, .8), tt, .46 + w_ * .4, 0, .3)
[tn(b, m, .18) for b, m in ((34, 62), (34.25, 69), (34.75, 69), (35, 74), (35.25, 69), (35.75, 74), (36, 69), (36.25, 74), (36.75, 69))]; [E_(k.bell(700 * r, 1.6), tt, .010, p, .7) for tt in (17.75, 18.25) for r, p in ((1, -.3), (1.5, .3))]; E_(crackle(.3, 40), 17.79, .14, -.3, .4); E_(crackle(.35, 60), 18.36, .16, .2, .4); E_(thunder(1.3, 200), 18.27, .12, 0, .5); lo(34, 38, 3, .38); [pl(b, m, .34, p, .6) for b, m, p in ((34, 62, -.2), (34.5, 65, .2), (35, 67, -.2), (35.5, 70, .2), (36, 69, -.2), (36.5, 74, .2))]
# 10 tug of war (37-40)
[dr(b, m, .46) for b, m in ((37, 33), (38, 36), (39, 33))]; [tn(b, 62, .24) for b in (37.5, 38.5)]; [E_(k.slide(180, 250, .42), at(b), .018, -.3, .2) for b in (37, 39)]; [E_(k.slide(250, 180, .42), at(b), .018, .3, .2) for b in (38,)]; u = U(.8); E_(sum(np.sin(pi2 * (232 + 90 * np.minimum(1, u / .2) - 40 * u) * h * u) / h for h in (1, 2, 3, 4, 5)) * env(len(u), .06, .25) * .10, 18.72, .030, .4, .5); E_(k.pop(500, 1300), 19.71, .06, 0, .3); E_(k.whoosh(.5), 19.72, .05, -.5, .4); [pl(37 + i, m, .34, .1, .7) for i, m in enumerate((62, 60, 65))]; lo(37, 38, 2.6, .34)
# 11 both call the sky (40-46): one long climb
k.cut(19.98, .2, hi=False)
for i in range(12): b = 40 + i * .5; dr(b, 31 if i % 2 == 0 else 38, .30 + .03 * i, (-.2, .2)[i % 2])
[tn(43 + i * .25, 69 + (i % 3) * 5, .12 + .01 * i) for i in range(12)]; [N(low(m, 3.0) * np.linspace(.35, 1, int(3.0 * SR)), 20.0, .36, p, .3) for m, p in ((38, 0), (45, -.3), (50, .3))]; [fl(b, m, n, .34 + .02 * j) for j, (b, m, n) in enumerate(((40, 62, 1.4), (41.5, 65, 1.4), (43, 69, 1.4), (44.5, 74, 1.5)))]; E_(crackle(1.4, 130), 20.05, .13, -.3, .4); E_(crackle(1.45, 170, 8000), 21.5, .15, .3, .4); k.rise(20.4, 23.0, .020); E_(thunder(1.8, 220), 20.05, .20, -.2, .5); E_(thunder(1.8, 220), 21.55, .22, .2, .5)
# 12 the leap (46-47.5), then nothing at all (47.5-48)
E_(k.whoosh(.75), 23.0, .07, 0, .4); [dr(46 + i * .25, 33 + i, .28 + .03 * i) for i in range(6)]; k.cut(23.74, .3)
# 13 the biggest hit (48-52): deep and soft, long tail, then stillness
E_(drum(24, 2.6, 1.0), 24.0, .090, 0, .6); E_(drum(33, 1.2, .8), 24.0, .045, 0, .5); E_(thunder(3.6, 170), 24.02, .18, 0, .7); [E_(k.bell(392 * r, 4.5), 24.0, .012, p, .95) for r, p in ((1, -.4), (1.5, .4), (2.24, 0))]; k.air(90, 420, .020, 24.6, 26.0, 5)
# 14 rain (52-56): first drops, then the melody opens in major
[E_(k.pop(800 + 500 * R.random(), 1700), 25.56 + t, .016 + .02 * R.random(), R.random() * 1.4 - .7, .5) for t in (0, .22, .4, .52, .63, .72, .8, .87, .93, .98)]
for t0, t1, g, s in ((25.8, 30.4, .040, 21), (30.3, 33.0, .022, 22), (37.5, 39.6, .020, 23)): k.air(1400, 7500, g, t0, t1, s)
def song(b0, g=.40): [pl(b0 + b, m, g, p, 1.6) for b, m, p in ((0, 50, -.3), (1, 57, -.2), (1.5, 62, 0), (2, 66, .1), (3, 57, -.2), (3.5, 62, .1), (4, 55, -.3), (5, 59, -.1), (5.5, 62, .1), (6, 67, .2), (7, 59, 0), (7.5, 62, .1))]
song(52, .36); lo(52, 38, 4, .34); fl(53, 74, 1.9, .36); lo(56, 43, 4, .34)
# 15 the children dance (56-61): both drums at last in one rhythm
for b in range(56, 61): dr(b, 38, .40, -.25); dr(b + .5, 45, .20, -.2); tn(b, 62, .20); tn(b + .25, 74, .12); tn(b + .5, 69, .20); tn(b + .75, 74, .14)
fl(56, 78, 1, .36); fl(57, 76, .5, .32); fl(57.5, 74, 1, .34); fl(58.5, 76, .5, .32); fl(59, 78, 1, .36); fl(60, 81, 1, .38); song(57, .30); [E_(k.pop(700 + 90 * i, 1200), 28.0 + .5 * i + .24, .016, (-.4, .4)[i % 2], .4) for i in range(5)]
# 16 up to the roof of the clouds (61-68)
fl(61, 83, 1.5, .34); fl(62.6, 81, 1.2, .30); fl(64, 78, 1.8, .28); fl(66, 74, 2, .26); [pl(61 + i * .5, m, .30 - .012 * i, (-.3, .3)[i % 2], 1.8) for i, m in enumerate((50, 57, 62, 66, 69, 66, 62, 57, 55, 62, 67, 62, 57, 62))]; lo(61, 38, 3.4, .30); lo(64.5, 43, 3.4, .26); E_(k.wash(2.6, 300, 1800, .6), 30.6, .012, 0, .6); k.air(110, 500, .012, 32.5, 37.6, 31)
# 17 the pact (68-75)
[pl(b, m, .34, p, 2.0) for b, m, p in ((68, 50, -.2), (69, 57, .1), (70, 62, .2), (71, 66, 0), (72.5, 69, .1), (73, 62, -.2), (74, 57, 0))]; lo(68, 38, 3.6, .24); lo(72, 43, 3, .24); fl(70, 69, 1.6, .22); E_(k.clink(1450), 35.96, .050, 0, .7); E_(k.bell(1174, 3.0), 35.96, .024, 0, .95); E_(k.bell(1760, 2.6), 35.98, .014, .2, .95); E_(thunder(1.8, 120), 36.02, .13, 0, .7); [E_(k.pop(190 + 30 * (i % 2), 140), 37.02 + i * .125, .024, (-.35, .35)[i % 2], .3) for i in range(4)]
# 18 the first picture again (75-80)
E_(thunder(2.2, 150), 38.0, .20, 0, .6); E_(thunder(2.0, 130), 39.0, .14, .1, .6); fl(75, 74, 1.2, .30); fl(76.2, 78, 1.2, .30); fl(77.4, 81, 2.2, .32); [pl(75 + i * .5, m, .32 - .01 * i, (-.3, .3)[i % 2], 2.0) for i, m in enumerate((50, 57, 62, 66, 55, 62, 67, 62, 50))]; lo(75, 38, 4.4, .26)
k.hole(23.76, 23.99, .0, .02); k.finish(score=-9.0, effects=-10.5, room=-18.0)
