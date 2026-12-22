# audio87o.py salida.wav — audio87n + tramo 6 (capitán a flote, gorra, taza en el pez, avión rasante, plaf final)
import sys, os
_o = sys.argv[1]; H = os.path.dirname(os.path.realpath(__file__)); sys.path.insert(0, H); sys.argv = ['x']
import clip87o as O, clip87r as RI
F = open(H + '/audio87n.py').read(); fin = "m.whoosh(K.B + 1.9, .07, .8)\n'''"
assert F.count(fin) == 1; k = {n: round(getattr(O, n), 3) for n in ('SUB', 'GOR', 'BUS', 'PEZ', 'AV', 'OL', 'PLF')}
EX6 = '''
splash(%(SUB)s, .20, .8); boing(%(SUB)s + .04, .05, 240)
m.add(m.sweep(900, 260, .5, .45), %(GOR)s - .52, .03); thud(%(GOR)s, .16); m.add(L(m.hit(420, 180, .10, .06), m.noise(.06, 500, 2600, .001, .04)), %(GOR)s, .14)
for k in range(5): m.add(m.noise(.12, 600, 3000, .02, .07), %(BUS)s + k * .10, .07, (-1) ** k * .3)
splash(%(PEZ)s, .12, .5); boing(%(PEZ)s + .03, .06, 300)
_n = int(1.25 * SR); _t = np.arange(_n) / SR - .75; _f = np.where(_t < 0, 1.16, .84) + .16 * -np.tanh(_t * 9); _ph = 2 * np.pi * np.cumsum(_f) / SR
_x = sum(np.sin(_ph * f) / a for a, f in ((1, 92), (1.4, 184), (2, 138), (3, 276))) * (.75 + .25 * np.sin(_ph * 24)); m.add(_x * np.exp(-np.abs(_t) * 5.) * .6, %(AV)s - .75, .34); m.whoosh(%(AV)s - .30, .22, .7)
splash(%(OL)s - .10, .26, 1.3); m.add(m.noise(.8, 400, 6000, .12, .35), %(OL)s - .2, .14)
m.whoosh(%(PLF)s - .36, .07, .4); m.add(L(m.hit(330, 110, .16, .09), m.noise(.10, 400, 3500, .001, .06), m.hit(140, 60, .2, .1)), %(PLF)s, .42); splash(%(PLF)s + .01, .10, .5)
for q, g in ((.02, .13), (.16, .07), (.27, .04)): m.add(L(m.tone(1950, .5, .0005, .35, harm=(1, 2.4)), m.hit(600, 300, .05, .03)), %(PLF)s + q, g)
for k in range(4): m.add(m.noise(.05, 500, 2600, .002, .04), %(PLF)s + .45 + k * .22, .05)
''' % k
PAS = [round(RI.T0 + q / 60, 3) for q in range(60, 330) if RI.corre(RI.T0 + q / 60) > .3 and int(RI.fase(RI.T0 + q / 60) / 3.14159) != int(RI.fase(RI.T0 + (q - 1) / 60) / 3.14159)]
EX6 += '''
m.whoosh(%.3f, .03, .3); m.add(L(m.hit(420, 200, .06, .03), m.noise(.03, 900, 4000, .0005, .02)), %.3f, .07); m.add(m.sweep(260, 520, .4, .3), %.3f, .04)
for q in %r: m.add(L(m.noise(.09, 700, 5200, .001, .05), m.hit(150, 70, .08, .05) * .5), q, .075)
for k in range(17): m.add(m.sweep(520, 380, .07, .05), %.3f + k * .115, .022, (-1) ** k * .35)
splash(%.3f, .16, .9); m.add(m.sweep(260, 900, .8, .7), %.3f, .045); thud(%.3f, .06)
''' % (RI.TOS, RI.TOS + .42, RI.TIR - .5, PAS, RI.RAS + .05, RI.TOC + .02, RI.TOC + .25, RI.LEV + .62)
F = F.replace(fin, fin[:-3] + EX6 + "'''")
a = "F = open(H + '/audio87f.py').read()"; assert F.count(a) == 1      # escena de la piedra v2: tiempos nuevos, tres botes y el último
F = F.replace(a, a + ".replace('A.TIR, A.TB1, A.TOC', '%.3f, %.3f, %.3f').replace('((0, V.Q1), (2, V.Q3))', '((0, V.Q1), (1, %.3f), (3, %.3f), (2, V.Q3))').replace('m.whoosh(V.Q1 + .5, .04, 1.6)', 'm.whoosh(%.3f, .05, 1.8)')" % (RI.TIR, RI.B1, RI.TOC, RI.B2, RI.B3, RI.B3 + .1))
V = O.V; V.T_TAZ2 = O.PEZ + .05; V.GOLPES = [(O.K5.B, .5), (O.K5.BO, .45)]
sys.argv = ['x', _o]; exec(compile(F, H + '/audio87n.py', 'exec'), dict(__file__=H + '/audio87n.py', __name__='__main__'))
