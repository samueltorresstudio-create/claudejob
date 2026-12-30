# audio87f.py salida.wav — sonido de los tramos 1-4 (0–51,4 s): v3/audio87.py con los tiempos de clip87d/l/m y los efectos nuevos (red, carreras, fregona)
import sys, os
_o = sys.argv[1]; H = os.path.dirname(os.path.realpath(__file__)); sys.path.insert(0, H); sys.argv = ['x']
import clip87d as D, clip87l as A, clip87m as M
V = D.V; V.T_GIRO, V.T_PEZ, V.T_SUE, V.T_TOC, V.T_SAL = D.TGI, D.TPZ, D.TREL, D.TTOC, D.TSAL
V.T_TIRA, V.Q1, V.Q3 = A.TIR, A.TB1, A.TOC; V.T_SUB = M.IN - .85; V.T_ENR = M.SAR - .1; V.T_BMB = [t - .5 for t in M.BM]
P = H + '/../v3/audio87.py'; S = open(P).read(); a = "enumerate((V.Q1, V.Q2, V.Q3, V.Q4))"; assert a in S and "# mezcla\n" in S
S = S.replace(a, "((0, V.Q1), (2, V.Q3))")
EX = '''
m.whoosh(V.Q1 + .5, .04, 1.6); m.add(m.sweep(300, 900, 1.3, 1.1) * .5, V.Q3 - 1.6, .03); m.whoosh(V.Q3 + .55, .07, .6)
for q in (EN - .95, EN): m.add(L(m.hit(170, 60, .4, .2), m.tone(118, .9, .002, .6, harm=(1, 2.4, 3.9)) * .7, m.noise(.12, 300, 2200, .002, .08)), q, .20); m.add(m.tone(82, .7, .01, .5, harm=(1, 1.5)), q + .05, .10)
motor(EN - 2.0, EN + .5, .03); splash(OU - .1, .20, 1.)
for k in range(12): m.add(m.noise(.16, 900, 4200, .05, .08), V.CUT2 + .15 + k * .56, .016, .5)
for a0, g in ((HV, .05), (HU, .05)):
    for k in range(9): m.add(L(m.hit(260, 120, .06, .035), m.noise(.04, 400, 2600, .001, .025)), a0 + .06 + k * .11, g * (1 - k / 11), .3 + .04 * k)
scream(HV - .3, .35, 520, 900, .035); scream(HU, .45, 480, 820, .03)
m.add(m.sweep(95, 60, 3.2, 2.6) * .8, V.R3 + 1.3, .07)
'''
S = S.replace("# mezcla\n", EX + "# mezcla\n", 1); sys.argv = ['audio87.py', _o]
exec(compile(S, P, 'exec'), dict(__file__=os.path.realpath(P), __name__='__main__', EN=M.ENR, OU=M.OUT, HV=M.HV, HU=M.HU))
