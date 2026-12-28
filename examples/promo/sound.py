import os, sys; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../../scripts')
from soundkit import Kit
k = Kit(H); D = k.dur; w, S, E = k.word, k.line, k.end
# the shot
k.fx(k.paper(.2), .02, .020); k.fx(k.bell(1175, 1.2), .30, .020, -.4); k.fx(k.tick(1900, .05), .9, .012, -.5); k.fx(k.tick(1900, .05), 1.5, .012, -.5); k.fx(k.slide(900, 300, .22), w('n1', 'nahi') - .02, .020, -.4)
# taken apart
t = w('n2', 'code'); k.fx(k.thud(62, .7), t - .02, .17, 0, .6); k.fx(k.whoosh(1.1), t - .10, .08); [k.fx(k.wood(.22), t + .10 + i * .11, .020, (-.6, .6)[i % 2]) for i in range(4)]; [k.fx(k.pop(300 + 60 * i, 700 + 90 * i), t + .28 + i * .07, .026, (i - 2) * .3) for i in range(5)]; [k.fx(k.bell(q, 1.8), t + .55 + j * .05, .018, (j - 1) * .4, .7) for j, q in enumerate((587, 880, 1175))]
k.fx(k.pop(260, 540), S('d1') - .10, .035); k.fx(k.whoosh(.5), S('d1') - .05, .035)
# any video is a door
k.fx(k.thud(84, .4), S('n3') + .14, .13, 0, .4); k.fx(k.paper(.25), S('n3') + .12, .018); a = w('n3', 'skill'); k.fx(k.whoosh(.5), a - .30, .04, .4); k.fx(k.clink(2300), a + .16, .040, 0, .6); k.fx(k.clink(1500), a + .24, .026)
o = w('n3', 'khol'); [k.fx(k.tick(700 + 90 * i, .05), o + i * .05, .024) for i in range(4)]; k.fx(k.thud(110, .22), o + .20, .10); k.fx(k.creak(.7, 104), o + .20, .030); k.fx(k.wash(.9, 300, 3800, .4), o + .18, .034)
# five measurements, each a note higher
for i, (n, q) in enumerate(zip(('Camera', 'Light', 'Depth', 'Material', 'Awaaz'), (587, 659, 740, 880, 988))):
    x = w('n4', n) - .10; k.fx(k.whoosh(.3), x - .10, .035, (-.4, .4)[i % 2]); k.fx(k.bell(q, 1.5), x + .06, .036, 0, .5); k.fx(k.tick(2100, .05), x + .22, .016)
[k.fx(k.pop(240 + 70 * i, 460 + 90 * i), w('n4', 'Material') - .04 + i * .10, .034, (i % 2 - .5)) for i in range(4)]
# typing
x0 = S('n5') + .02; [k.fx(k.tick(1300 + 260 * ((i * 7) % 5), .03), x0 + i * .052, .010, ((i * 3) % 5 - 2) * .15, .1) for i in range(30)]; k.fx(k.bell(1175, 1.8), w('n5', 'spatial'), .036, 0, .6)
s6 = S('n6') - .10; [k.fx(k.tick(900 + 70 * i, .05), s6 + i * .085, .018, 0, .2) for i in range(13)]; k.fx(k.whoosh(.5), w('n6', 'naye') - .45, .055)
v = w('n6', 'naye') - .10; [k.fx(k.pop(220 + 40 * i, 480 + 60 * i, .12), v + .04 + i * .035, .026, (i % 3 - 1) * .5) for i in range(9)]
b = w('n6', '3D') - .14; k.fx(k.slide(240, 960, .65), b + .08, .016, 0, .5); k.fx(k.bell(1319, 1.4), b + .66, .030, .3, .6); k.fx(k.clink(1900), b + .72, .024)
c = w('n6', 'website') - .14; k.fx(k.pop(260, 620), c + .05, .045); k.fx(k.tick(1700, .06), c + .52, .034, -.2); k.fx(k.slide(420, 640, .5), c + .58, .010); k.fx(k.tick(1500, .06), c + 1.22, .030, .3)
# rewind
r = S('n7') - .10; k.fx(k.slide(1500, 260, 1.7), r + .15, .010); [k.fx(k.tick(2300 - 40 * i, .035), r + .10 + i * .062, .012, (-.3, .3)[i % 2], .1) for i in range(32)]; k.fx(k.whoosh(.6), S('n8') - .60, .045)
# the key finds its lock
l = S('n8') - .22; k.fx(k.clink(2400), l + .40, .050, 0, .7); k.fx(k.wood(.2), l + .26, .024); u = w('n8', 'Boss'); [k.fx(k.tick(620 + 60 * i, .06), u + .04 + i * .06, .034) for i in range(4)]; k.fx(k.thud(96, .3), u + .32, .15, 0, .5); k.fx(k.clink(1250), u + .34, .055, 0, .7); k.fx(k.creak(.6, 92), w('n8', 'GitHub') - .04, .030); k.fx(k.wash(1.4, 260, 4200, .3), w('n8', 'GitHub') - .06, .045, 0, .5); [k.fx(k.bell(q, 2.4), w('n8', 'GitHub') + .08 + j * .06, .032, (j - 1.5) * .35, .7) for j, q in enumerate((587, 740, 880, 1175))]
k.fx(k.thud(88, .35), S('d2') - .13, .11, 0, .4); k.fx(k.paper(.2), S('d2') - .12, .022)
k.air(250, 1500, .008)
tune = [74, 78, 81, 83, 81, 78, 76, 78, 74, 78, 81, 86, 85, 81, 78, None]
L = dict(pad=.6, ost=.75, bs=.8, tb=.9, shk=.8)
k.bars(14, [(k.Dm, dict(tan=.8, ost=.35)), (k.D, dict(pad=.8, ost=.7, bs=.7, shk=.5)), (k.D, dict(pad=.5, ost=.4, bs=.4)), (k.G, L), (k.A, L), (k.Bm, dict(L, tb=1.)), (k.G, dict(L, tb=1.)), (k.D, dict(pad=.8, ost=.8, bs=.6)), (k.A, dict(L, tune=.4)), (k.D, dict(L, tune=.8)), (k.G, dict(L, tune=.8)), (k.A, dict(pad=.8, ost=.6, bs=.6, shk=.5)), (k.D, dict(L, tune=.9, tb=1.)), (k.D, dict(pad=.7, tan=.7, tune=.5))], tune)
k.hole(w('n2', 'code') - .42, w('n2', 'code') - .04, .0, .12); k.hole(S('d2') - .20, S('d2') + .62, .15, .15); k.finish(loop=True)
