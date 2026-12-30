# audio87n.py salida.wav — audio87f + tramo 5 (choque, roce, blindaje, explosión y vuelo del capitán)
import sys, os
_o = sys.argv[1]; H = os.path.dirname(os.path.realpath(__file__)); sys.path.insert(0, H); sys.argv = ['x']
import clip87n as K
V = K.V; F = open(H + '/audio87f.py').read()
def P(S, a, b): assert S.count(a) == 1, (S.count(a), a); return S.replace(a, b)
F = P(F, "S = S.replace(\"# mezcla\\n\", EX + \"# mezcla\\n\", 1)", "V.T_CHO = K.H1; S = P(S, 'splash(V.T_CHO + 1.95', 'splash(K.AGU'); S = S.replace('# mezcla\\n', EX + EX5 + '# mezcla\\n', 1)")
F = P(F, "dict(__file__=os.path.realpath(P), ", "dict(__file__=os.path.realpath(P5), K=K, "); F = F.replace("P = H + '/../v3/audio87.py'; S = open(P)", "P5 = H + '/../v3/audio87.py'; S = open(P5)").replace("compile(S, P, 'exec')", "compile(S, P5, 'exec')")
EX5 = '''
clang(K.H2, .34); thud(K.H2, .25); m.whoosh(V.CUT2 + 20.4, .08, .5)
_n = int((K.AGU - K.H2 - .2) * SR); _t = np.arange(_n) / SR; _e = np.minimum(1, _t / .15) * np.minimum(1, (_n / SR - _t) / .1)
m.add(m.noise(_n / SR, 1800, 7500, .05, 9.)[:_n] * _e[:len(m.noise(_n / SR, 1800, 7500, .05, 9.)[:_n])] * (.7 + .3 * np.sin(2 * np.pi * 17 * _t))[:_n], K.H2 + .2, .05)
m.add(m.sweep(150, 70, 1.3, 1.1) * .7, K.H2 + .25, .08)
for k in range(9): m.add(L(m.hit(900 - 40 * k, 240, .06, .03), m.noise(.05, 1200, 7000, .0005, .025)), K.B - .34 + .30 * (k / 9) ** .7, .07 + .01 * k)
for k in range(12): plic(K.ING + .1 + k * .05, .03)
for k in range(16): m.add(L(m.tone(300 + 90 * (k * 7 % 5), .35, .0005, .2, harm=(1, 2.7, 4.6)), m.noise(.05, 1500, 7000, .0005, .03)), K.B + 1.25 + k * .085, .035, rng.uniform(-.7, .7))
for k in range(26): plic(K.B + .9 + k * .06, .035)
m.add(L(m.hit(95, 20, 2.6, 1.7), m.noise(.6, 300, 8000, .001, .4), m.noise(2.4, 60, 700, .01, 1.7) * 1.2), K.BO + .03, .85); splash(K.BO + .06, .45, 2.2); m.add(m.sweep(420, 60, .42, .4), K.BO - .36, .12); m.add(m.noise(1.6, 300, 3800, .15, 1.2), K.BO, .16); m.whoosh(K.B + 1.9, .07, .8)
'''
sys.argv = ['x', _o]; exec(compile(F, H + '/audio87f.py', 'exec'), dict(__file__=os.path.realpath(__file__), __name__='__main__', K=K, EX5=EX5, P=P))
