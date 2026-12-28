import os, sys; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../../scripts')
from soundkit import Kit
k = Kit(H); D = k.dur; w, S, E = k.word, k.line, k.end
# the drawer
k.fx(k.wood(.75), .10, .035); k.fx(k.thud(120, .25), .88, .07); [k.fx(k.clink(1500 + 260 * i), .55 + i * .07, .010, (i - 2) * .3) for i in range(5)]
k.fx(k.bell(880, 2.2), w('n1', 'chaabi'), .040, .1, .7); k.fx(k.clink(2400), w('n1', 'chaabi') + .02, .022, 0, .6)
# the lens finds her
k.fx(k.whoosh(.6), S('n2') - .25, .035); k.fx(k.clink(2100), S('n2') + .1, .018); k.fx(k.slide(300, 180, .8), w('n2', 'nahi') - .1, .014, .4, .6)
k.fx(k.pop(300, 640), S('b1') - .08, .035); k.fx(k.clink(1900), w('b1', 'phenk'), .022, .3); k.fx(k.clink(2300), w('b1', 'phenk') + .12, .016, .3)
k.fx(k.whoosh(.4), S('d1') - .18, .06); k.fx(k.thud(76, .5), S('d1') + .04, .16, 0, .4); k.fx(k.paper(.2), S('d1') + .02, .030); k.fx(k.wash(1.0, 400, 2600, .5), w('d1', 'Kaam') - .2, .022, -.4)
# nine days in a second: a ticking that speeds up, one bell a day
a, b = S('n3') - .20, S('m1') - .10
for i in range(9):
    x = (-.6 + (.36 + 1.6 * (i + .5) / 9) ** .5) / .8; k.fx(k.tick(900 + 60 * i, .07), a + (b - a) * x, .030, (-.3, .3)[i % 2], .3); k.fx(k.paper(.12), a + (b - a) * x + .02, .014)
k.fx(k.bell(587, 2.4), w('n3', 'Bees'), .036, 0, .8); k.fx(k.pop(260, 520), S('m1') - .08, .030); k.fx(k.clink(1900), S('m1') + .35, .020, .3)
k.fx(k.thud(70, .6), S('d2') - .10, .09, 0, .6); k.fx(k.paper(.3), S('d2') - .06, .014)
k.fx(k.whoosh(.5), S('n4') - .16, .035); k.fx(k.clink(1750), S('n4') + .16, .034, 0, .6); k.fx(k.wood(.55), D - .64, .035); k.fx(k.thud(104, .3), D - .10, .08)
k.air(250, 1500, .010); k.air(3200, 6800, .003, seed=9)
tune = [62, None, 65, 69, None, 67, 65, None, 64, None, 65, 62, None, None, 57, None]
k.bars(8, [(k.Dm, dict(tan=.7, tune=.7)), (k.Dm, dict(tan=.7, tune=.7, bs=.5)), (k.Gm, dict(pad=.8, tune=.6, bs=.6)), (k.A7, dict(pad=.9, bs=.7, tb=.5)), (k.Dm, dict(pad=.6, ost=.9, tb=.8, shk=.7, bs=.8)), (k.Bb, dict(pad=.8, tune=.6, bs=.6)), (k.A7, dict(pad=.4)), (k.Dm, dict(tan=.7, tune=.7))], tune)
k.hole(S('d2') - .35, S('d2') + .75, .0); k.finish(loop=True)
