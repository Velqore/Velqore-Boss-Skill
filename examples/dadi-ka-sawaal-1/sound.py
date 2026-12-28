import os, sys; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../../scripts')
from soundkit import Kit
k = Kit(H); D = k.dur; w, S, E = k.word, k.line, k.end
t1, t2, t3, tE, tK, tF, t4, tW, t5, tD, t7, t9, tX, t8 = S('d1') - .05, S('g2') - .05, S('g3') - .06, S('d2') - .05, S('g4') - .06, S('d3') - .05, S('g5') - .06, S('d4') - .06, w('g6', 'IMPORT') - .08, S('d5') - .08, S('d6') - .06, S('d7') - .08, S('d8') - .05, S('g9') - .05
for t, a in ((t1, .7), (t3, 1.), (tE, .5), (tK, .6), (tF, .5), (t4, .9), (tW, .7), (t5, 1.), (tD, .7), (tX, .7), (t8, .8)): k.cut(t, a)
acc = lambda t, q=1175, g=.016: (k.fx(k.tick(q * 1.6, .05), t - .02, g * .8, -.2), k.fx(k.bell(q, .9), t, g, .25, .5))
# a storm at sea: wind, water, two far thunders. Everything stops when the scale flips
z = w('g1', 'DADI') - .30; k.fx(k.wash(1.7, 90, 900, .35), .0, .075, -.3, .5); k.fx(k.wash(1.6, 600, 3400, .5), .05, .034, .4, .5); k.fx(k.wash(1.1, 40, 210, .08), .34, .10, 0, .7); k.fx(k.wash(.9, 40, 190, .08), .62, .07, .3, .7); [k.fx(k.wood(.30), .2 + i * .45, .022, (-.5, .5)[i % 2]) for i in range(3)]; k.fx(k.wash(.8, 300, 2400, .4), D - .66, .05, 0, .5)
k.fx(k.slide(180, 1500, .55), z + .04, .016, 0, .4); k.fx(k.whoosh(.8), z - .05, .085); c = w('g1', 'CHAI') - .02; k.fx(k.clink(1500), c, .055, 0, .7); k.fx(k.clink(2250), c + .06, .030, .3, .6); k.fx(k.thud(64, .6), c, .12, 0, .5)
j = w('d1', 'JAHAAZ') - .06; k.fx(k.thud(60, .6), j + .04, .11, 0, .5); k.fx(k.slide(300, 620, .22), j, .014)
k.fx(k.pop(240, 620), t2 + .02, .050); k.fx(k.wood(.2), t2 + .22, .022); g = w('g2', 'Aise') - .1; k.fx(k.wash(.5, 500, 3800, .4), g - .05, .034, -.3); k.fx(k.slide(420, 980, .42), g, .013, -.3, .5); [k.fx(k.bell(q, 1.4), g + .42 + i * .05, .020, -.3, .6) for i, q in enumerate((880, 1175, 1480))]; [k.fx(k.tick(2100, .03), g + .15 + i * .035, .008, .3) for i in range(8)]
# ships run into each other
a = w('g3', 'ATAK'); [k.fx(k.wood(.22), a - .02 + i * .075, .045 - .005 * i, -.4 + .2 * i) for i in range(5)]; k.fx(k.thud(84, .4), a, .12, 0, .5); k.fx(k.slide(520, 180, .5), a + .02, .014)
q = w('d2', 'KYUN') - .04; k.fx(k.whoosh(.35), q - .14, .036); k.fx(k.thud(74, .4), q + .05, .10, 0, .5)
j = w('g4', 'JUNG'); k.fx(k.wash(2.0, 50, 420, .3), j - .06, .080, 0, .6); k.fx(k.thud(46, 1.1), j, .15, 0, .6); h = w('g4', 'HORMUZ') + .02; k.fx(k.slide(900, 300, .20), h - .22, .016); k.fx(k.thud(78, .5), h - .01, .17, -.1, .5); k.fx(k.wood(.35), h, .050, -.1); k.fx(k.wash(.8, 900, 5200, .06), h + .02, .022)
# the flame sputters
[k.fx(k.wash(.10, 260, 1900, .3), tF + .08 + i * .13 + .03 * (i % 3), .040 - .004 * i, (-.2, .2)[i % 2], .2) for i in range(8)]; k.fx(k.slide(420, 170, .9), tF + .15, .010)
# the long way, one note a pin
acc(w('g5', 'AMERICA'), 880); acc(w('d4', 'DOOR'), 659, .020); y = tW + .10; span = t5 - .30 - y; k.fx(k.paper(.5), t4 + .1, .014)
for i, (p, n) in enumerate(((.02, 587), (.42, 659), (.63, 784), (.93, 988))): k.fx(k.bell(n, 1.3), y + span * p, .028, -.6 + .4 * i, .6); k.fx(k.pop(300 + 60 * i, 560 + 80 * i, .09), y + span * p, .020, -.6 + .4 * i)
# cylinders
s6, s34 = w('g6', '6') - .02, w('g6', '34') - .04; [k.fx(k.clink(1500 + 40 * i), s6 + i * .035, .020, -.7 + .2 * i, .4) for i in range(6)]; k.fx(k.thud(84, .3), s6 + .04, .09); k.rise(s34 - .42, s34, .030); [k.fx(k.clink(1300 + 34 * i), s34 - .02 + i * .016, .011, (i % 7 - 3) * .25, .4) for i in range(28)]; k.fx(k.thud(56, .8), s34, .15, 0, .6); [k.fx(k.bell(n, 2.0), s34 + .04 + i * .03, .026, (i - 1) * .5, .7) for i, n in enumerate((587, 880, 1175))]
r = w('g7', '₹942') - .06; acc(w('d5', 'DAAM'), 784); k.fx(k.whoosh(.35), r - .26, .034); k.fx(k.wood(.22), r, .055); k.fx(k.clink(1100), r + .02, .034, 0, .6); k.fx(k.thud(92, .35), r, .12)
c = w('d6', 'CHAI'); k.fx(k.whoosh(.4), c - .22, .030, .4); k.fx(k.clink(2100), c + .12, .034, .5, .5); k.fx(k.clink(1700), c + .20, .020, .5)
# the phone, then the machine: every layer one note higher, together they are a chord
k.fx(k.slide(900, 340, .45), t9, .016); k.fx(k.whoosh(.6), t9 - .08, .046); k.fx(k.wood(.2), t9 + .46, .030); b = S('g8') - .02; k.fx(k.wash(.34, 700, 5200, .5), b - .18, .040, .1); m = w('g8', 'BOSS') + .06; k.cut(m, .9); k.fx(k.thud(58, .7), m + .06, .15, 0, .6); u = w('g8', 'SKILL') - .02; k.fx(k.thud(66, .5), u + .03, .12, 0, .5); k.fx(k.bell(1175, 1.6), u + .02, .030, 0, .6)
v = w('g8', 'Koi') - .04; k.fx(k.whoosh(.45), v - .06, .050); k.fx(k.paper(.2), v + .16, .020); k.fx(k.wood(.2), w('g8', 'VIDEO') + .06, .040)
for i, (n, f) in enumerate(zip(('CAMERA', 'LIGHT', 'MOTION', 'AWAAZ'), (587, 740, 880, 1175))): x = w('g8', n) - .04; k.fx(k.whoosh(.26), x - .10, .036, (-.4, .4)[i % 2]); k.fx(k.bell(f, 1.7), x + .05, .038, (-.4, .4)[i % 2], .6); k.fx(k.tick(2100 - 200 * i, .05), x + .02, .026); k.fx(k.pop(260 + 70 * i, 500 + 90 * i), x, .026)
o = w('g8', 'KHOL') - .10; k.fx(k.slide(260, 1100, .45), o, .016, 0, .5); k.fx(k.wash(.7, 300, 4200, .3), o, .040, 0, .5); n = w('g8', 'NAYA') - .02; f = w('g8', 'BANA') - .02; k.rise(n - .05, f, .036); k.fx(k.slide(1200, 300, .40), n, .014); k.fx(k.thud(54, .9), f, .17, 0, .6); [k.fx(k.bell(q, 2.2), f + .02 + i * .03, .030, (i - 1.5) * .4, .7) for i, q in enumerate((587, 740, 880, 1175))]; [k.fx(k.tick(1700, .04), f + .15 * i, .026, (-.3, .3)[i % 2]) for i in range(1, 4)]
# comment, send, follow
bs = w('g9', 'BOSS') - .06; k.fx(k.pop(260, 560), t8 + .14, .038); [k.fx(k.tick(1300 + 240 * i, .04), bs + i * .085, .030, -.2 + .12 * i, .2) for i in range(4)]; k.fx(k.pop(420, 980, .12), bs + .46, .050, .3); k.fx(k.whoosh(.4), bs + .44, .034, .3); [k.fx(k.pop(320 + 50 * (i % 4), 620 + 70 * (i % 4), .08), bs + .36 + i * .13, .016, (i % 3 - 1) * .3) for i in range(9)]; fo = w('g9', 'FOLLOW') - .06; k.fx(k.pop(240, 540), fo, .040); k.fx(k.tick(1500, .05), fo + .42, .040); k.fx(k.bell(1175, 1.4), fo + .44, .026, 0, .6)
k.fx(k.whoosh(.7), D - .66, .050); k.air(250, 1400, .008)
tune = [62, None, 66, 69, None, 71, 69, 66, 64, None, 66, 62, None, 57, 59, None]
G = dict(ost=.8, tb=1., bs=.8, shk=.8); L = dict(pad=.7, ost=.9, bs=.9, tb=1., shk=1., tune=.6)
k.bars(20, [(k.Bm, dict(pad=.9, bs=.6)), (k.D, dict(tan=.7, tune=.6, tb=.5)), (k.D, dict(tan=.6, tune=.7, tb=.8, bs=.6)), (k.G, dict(G, tune=.7)), (k.Bm, dict(pad=.9, bs=.7, tb=.5)), (k.Bm, dict(pad=1.0, bs=.8, ost=.5)), (k.Bm, dict(pad=.9, bs=.6)), (k.G, G), (k.A, dict(G, tune=.5)), (k.D, dict(G, pad=.5)), (k.G, dict(G, tune=.6)), (k.A, dict(tan=.7, bs=.5)), (k.D, dict(G, tune=.6)), (k.D, dict(pad=.7, tan=.6, bs=.4)), (k.Bm, L), (k.G, L), (k.A, dict(L, tb=1.)), (k.D, dict(L, tune=.8)), (k.G, dict(G, tune=.7)), (k.A, dict(pad=.9, bs=.6))], tune)
k.hole(z + .02, z + .50, .05, .06); k.hole(j - .22, j + .25, .05, .10); k.hole(tF + .1, tF + .95, .08, .12); k.hole(s34 - .40, s34 - .02, .05, .15); k.hole(tD + .05, tD + .65, .15, .1); k.hole(f - .30, f - .02, .05, .10); k.finish(loop=True)
