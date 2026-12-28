import json, os, sys; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../../scripts')
import numpy as np, soundfile as sf
if not os.path.exists(H + '/voice.wav'): sf.write(H + '/voice.wav', np.zeros(int(44100 * 7) + 1, np.float32), 44100)  # nobody speaks here
from soundkit import Kit
k = Kit(H); D = k.dur
k.fx(k.paper(.3), .02, .05); k.fx(k.wash(.7, 400, 3600, .5), 1.0, .05, 0, .4); k.fx(k.slide(240, 980, .55), 1.35, .02, 0, .5); k.fx(k.thud(62, .6), 1.78, .14, 0, .5); [k.fx(k.bell(q, 1.8), 1.80 + i * .06, .034, (i - 1) * .4, .6) for i, q in enumerate((587, 880, 1175))]; k.fx(k.whoosh(1.4), 2.0, .035, -.2)
k.cut(3.7, .9); k.fx(k.slide(900, 300, .3), 3.80, .014); k.fx(k.clink(1500), 4.12, .075, 0, .7); k.fx(k.clink(2250), 4.18, .045, .2, .6); k.fx(k.thud(88, .4), 4.12, .12, 0, .5); [k.fx(k.clink(1300 + 90 * i), 4.36 + .10 * i, .024 - .005 * i, .2, .5) for i in range(4)]; k.fx(k.pop(260, 620), 4.34, .04); k.cut(6.55, .7)
k.air(250, 1500, .008); k.bars(4, [(k.D, dict(tan=.7, tune=.7)), (k.G, dict(pad=.8, ost=.8, bs=.7, tb=.8, shk=.7)), (k.A, dict(pad=.6, ost=.8, bs=.8, tb=1., shk=.8, tune=.6)), (k.D, dict(pad=.7, tune=.7, tb=.6))], [62, None, 66, 69, None, 71, 69, 66, 64, None, 66, 62, None, 57, 59, None]); k.finish(loop=True)
