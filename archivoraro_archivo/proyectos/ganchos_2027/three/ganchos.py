#!/usr/bin/env python3
# ganchos.py — los clips de gancho. python3 ganchos.py frames CLIP > fV.json  ·  python3 ganchos.py key CLIP t1,t2,… > b.json   (CLIP: noche borra salon hoyo iguales)
import json, math, os, random, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); W_ = sys.argv; sys.argv = ['x', 'x']
src = open(os.path.join(AQUI, 'boc110.py'), encoding='utf8').read().split('# ---- F0')[0]; exec(src); sys.argv = W_
def per_(*a, **k):      # per del 110 sin chivatos
    e = sys.stderr; sys.stderr = open(os.devnull, 'w')
    try: return per(*a, **k)
    finally: sys.stderr = e
def rep(d):
    for v, c in d.items(): MD[v] = _C[c]
rep(dict(la='fino', l2='fuerte', p1='redondo', p2='largo', p3='fina', p4='ancho', r0='fino', r1='redondo', r2='largo', r3='fina', r4='mayor', r5='fuerte'))
def ss(a, b, x): t = max(0, min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t)
def lin(a, b, x): return max(0, min(1, (x - a) / (b - a)))
def kl(t, K):
    if isinstance(K[0][1], (list, tuple)): return [kl(t, [(a, v[i]) for a, v in K]) for i in range(len(K[0][1]))]
    n = len(K); T = [k[0] for k in K]; X = [k[1] for k in K]
    if t <= T[0]: return X[0]
    if t >= T[-1]: return X[-1]
    d = [(X[i + 1] - X[i]) / (T[i + 1] - T[i]) for i in range(n - 1)]; m = [0] + [0 if d[i - 1] * d[i] <= 0 else 2 * d[i - 1] * d[i] / (d[i - 1] + d[i]) for i in range(1, n - 1)] + [0]
    i = max(j for j in range(n - 1) if T[j] <= t); h = T[i + 1] - T[i]; u = (t - T[i]) / h; return (2 * u ** 3 - 3 * u * u + 1) * X[i] + (u ** 3 - 2 * u * u + u) * h * m[i] + (3 * u * u - 2 * u ** 3) * X[i + 1] + (u ** 3 - u * u) * h * m[i + 1]
def golpe(t, t0, k=8, w=22): return math.exp(-(t - t0) * k) * math.cos((t - t0) * w) if t >= t0 else 0
def st(t, K):
    v = K[0][1]
    for a, x in K:
        if t >= a: v = x
    return v
def H(i, s=0): return random.Random(i * 7919 + s * 104729).random()
r3 = lambda v: [round(x, 4) for x in v]
def mezc(a, b, u): return [x + (y - x) * u for x, y in zip(a, b)]
def camara(t, K):      # K = [(t, p, l, fov)]; devuelve p+l+[fov]
    return [round(v, 4) for v in kl(t, [(a, list(p) + list(l) + [f]) for a, p, l, f in K])]
def brocha(C, who, tip, r, esc, off, face, look, **k):      # personaje con la brocha gigante: la punta de las cerdas cae en tip; r = giro; off = pies respecto a la mano
    z = k.pop('z', tip[2] + .8); col = k.pop('col'); _, _, R_, U_, _ = ejes(C); l = 770 * esc * MD[who][0] / 1700 * pr(C, tip)[2] / pr(C, [tip[0], tip[1], z])[2]; a = rad(r); d = lambda m: [-(math.sin(a) * R_[j] + math.cos(a) * U_[j]) * m for j in range(3)]
    q = pr(C, tip); v = d(l); h = [tip[j] - v[j] for j in range(3)]; h[2] = z; m = k.pop('m', .24); h2 = [h[j] + d(m)[j] for j in range(3)]
    f = [h[0] + off[0], h[1] + off[1], z] if len(off) == 2 else off; kk = dict(noContacto=1, legIK=k.pop('legs', dict(hip=[0, 0], L=[-130, -230], R=[80, -50], rotL=34, rotR=-14, kneeOut=.5))); kk.update(k)
    return per_(C, who, f, ('w', h), ('w', h2), face, look, oL=O('brochaG', esc, round(r, 1), cha=kk.pop('cha', 0), **col), oR=dict(k='nada'), **kk), f
def piernas(t, w=7): k = math.sin(t * w); return dict(hip=[0, 0], L=[round(-90 - 50 * k), round(-120 - 100 * k)], R=[round(95 - 40 * k), round(-120 + 90 * k)], rotL=round(12 + 20 * k), rotR=round(-14 + 16 * k), kneeOut=.5)
def andar(t, f=0, w=8.5, a=105): p = t * w + f; s = math.sin(p); q = lambda v: max(0, v); return dict(legIK=dict(hip=[round(math.cos(p) * 16), round(16 - 22 * abs(s))], L=[0, round(-a * q(s))], R=[0, round(-a * q(-s))], rotL=round(10 * q(s)), rotR=round(-10 * q(-s)), kneeOut=.2), lean=round(math.cos(p) * 1.8, 1)), s
def gotas_(tip, n, t, col, sd=0, r=.5, fuerza=1.6):      # gotas que salen de la brocha y caen
    b = []
    for j in range(n):
        y = (t * 1.25 + H(j, sd)) % 1 * .8; v = [(H(j, 1 + sd) - .5) * fuerza * 1.6, .3 + H(j, 2) * fuerza]; b.append(r3([tip[0] + (H(j, 7) - .5) * r + v[0] * y, tip[1] + (H(j, 8) - .5) * r + v[1] * y - 4.9 * y * y, tip[2] + .1 + (.4 + .6 * H(j, 3)) * y]) + [round((.010 + .026 * H(j, 4)) * min(1, (.8 - y) / .2), 4), j + 1, round(360 * H(j, 6), 1), round(1 + .7 * H(j, 5), 2)])
    return b
CLIPS = {}
def clip(n, dura):
    def w(f): CLIPS[n] = (dura, f); return f
    return w
def soga(a, f, w=.055): return dict(t='cuerda94', pts=[r3(a), r3([f[0] + .02, f[1] + 1.02, f[2]])], w=w, sag=[0.])
# ================= 1 · LA NOCHE =================
Z = 300
AZUL = dict(c='#1a2a86', cl='#5f7fe8', co='#0b1046'); AMAR = dict(c='#ffd633', cl='#fff3a0', co='#c98a10')
@clip('noche', 3.9)
def noche(t):
    C = camara(t, [(0, (.95, 8.3, Z + 6.2), (.95, 8.25, Z), 52), (1.1, (.85, 8.3, Z + 6.5), (.85, 8.25, Z), 52), (1.95, (.1, 7.0, Z + 20.5), (.0, 6.0, Z), 55), (2.6, (-.15, 6.3, Z + 22.2), (0, 5.75, Z), 55), (3.9, (-.5, 5.9, Z + 21.2), (0, 5.65, Z), 55)])
    u = kl(t, [(-.3, .15), (0, .30), (.5, .62), (1.0, .92), (1.25, 1.0), (4, 1.0)]); v = max(0, min(1, u)); a = math.pi * .55 - 2 * math.pi * 2.9 * v; r_ = .84 - .68 * max(0, (v - .37) / .63); L0 = [.25, 6.47 + 1.72]; tip = [L0[0] + r_ * math.cos(a), L0[1] + r_ * math.sin(a), .05 + Z]
    est = kl(t, [(0, .18), (1.3, .25), (1.9, .6), (2.6, 1), (4, 1)])
    ch = []; fx = []; bg = []
    if t > 1.3:      # acabada la luna, da toques a las estrellas
        q = kl(t, [(1.25, (.25 + .16 * math.cos(math.pi * .55 - 2 * math.pi * 2.9), 8.19 + .16 * math.sin(math.pi * .55 - 2 * math.pi * 2.9))), (1.62, (1.9, 8.4)), (1.95, (2.4, 7.7)), (2.35, (1.2, 9.2)), (2.75, (2.6, 9.0)), (3.2, (1.7, 7.5)), (3.9, (2.3, 8.6))]); tip = [q[0], q[1], .05 + Z]
    rb = kl(t, [(0, 92), (.5, 74), (1.0, 88), (1.3, 80), (1.9, 60), (2.35, 104), (2.75, 74), (3.2, 50), (3.9, 84)])
    c, f = brocha(C, 'r0', tip, rb, 1.28, (.42, -1.14), 'k_burla' if t < 1.0 else 'k_pillo', (-.8, .0), col=AMAR, lean=round(-9 + 8 * math.sin(t * 5), 1), legs=piernas(t, 6), air=3, n=dict(tilt=round(-7 + 5 * math.sin(t * 4), 1)))
    bg.append(soga([f[0] * .5 + 1.15, 10.15, Z + .95], f)); ch.append(c)
    # los guardias, dormidos dentro
    res = math.sin(t * 2.6)
    ch.append(per_(C, 'p1', [-2.85, 5.95, Z - 1.75], ('l', -.30, 1.16), ('l', .34, 1.16), 'k_alivio', (0, .4), lean=round(7 + 2 * res, 1), noContacto=1, n=dict(tilt=round(13 + 3 * res, 1)), somP=0, sinSil=1))
    ch.append(per_(C, 'p3', [-1.85, 5.95, Z - 1.80], ('l', -.34, 1.16), ('l', .30, 1.16), 'k_alivio', (0, .4), lean=round(-8 - 2 * res, 1), noContacto=1, n=dict(tilt=round(-15 - 3 * res, 1)), somP=0, sinSil=1))
    fx += [dict(t='zzzG', c=[-2.95, 7.45, Z + .1], u=round((t * .55) % 1, 3))]
    # los presos salen al sol en fila
    for i, (w, x, obj) in enumerate([('r2', .15, '#e2853a'), ('r3', -.55, '#e2458a'), ('r1', .5, '#2f9fd8'), ('r5', -.3, '#7a4fd0'), ('r4', .35, '#3fae5a'), ('r2', -.45, '#e2853a')]):
        z = 11.2 - i * 2.55 + (t - 1.6) * 1.75 
        if z > 15.2: continue
        g, s = andar(t, i * 1.7); k = (z - 4) / 8; x += .9 * max(0, k) * (1 if i % 2 == 0 else -1); m = [-.34, .78]; ch.append(per_(C, w, [x, .03, Z + z], ('l', -.44, .74 + .03 * s), ('l', .52, 1.86 + .07 * math.sin(t * 9 + i)) if i % 3 == 0 else ('l', .42, .80), ['k_carcajada', 'k_guinio', 'k_contento', 'k_orgullo', 'k_pillo', 'k_contento'][i], (.1, -.1), id='f%d' % i, oL=dict(k='maleta110', s=.95, r=round(5 * s, 1), c=obj), oR=dict(k='nada'), **g))
    if t < 1.9: fx.append(dict(t='vuela110', col='#ffd633', b=gotas_(tip, 16, t, 0)))
    return C, ch, dict(gan='noche', luna13=round(v, 4), estre=round(est, 3), avan=round(kl(t, [(0, .0), (1.4, .0), (4, .0)]), 3), fx=fx, bgfx=bg, hora=11.5)
# ================= 2 · LA CASA BORRADA =================
VERDE = dict(c='#4fae3a', cl='#b6ea8a', co='#1f6a1c')
BOR = [[(2.55, .2), (2.6, 13.3)], [(3.45, 13.3), (3.42, -.2)], [(4.32, -.2), (4.34, 13.3)], [(5.2, 13.3), (5.2, -.2)], [(6.05, -.2), (6.05, 13.3)]]
@clip('borra', 3.9)
def borra(t):
    C = camara(t, [(0, (3.15, 2.1, 8.3), (3.15, 2.25, 0), 50), (1.1, (3.15, 2.75, 8.5), (3.15, 2.95, 0), 50), (1.95, (.5, 3.5, 25.2), (.35, 5.45, 0), 56), (2.6, (.3, 3.3, 25.9), (.3, 5.35, 0), 56), (3.9, (.3, 3.3, 25.5), (.3, 5.35, 0), 56)])
    f0 = kl(t, [(-.3, .06), (0, .135), (.5, .215), (1.08, .30), (1.5, 1.0)]); T = [1.5, 1.80, 2.10, 2.40, 2.70]
    b = [round(f0 if i == 0 else lin(T[i - 1] if i else 0, T[i], t), 4) for i in range(5)]; i = max([0] + [j for j in range(5) if b[j] > 0]); A, B = BOR[i]; tip = mezc(A, B, b[i]) + [.85]
    if t < 1.2: tip[0] += .10 * math.sin(t * 9)
    ch = []; fx = []; bg = []
    if t < 2.72:
        rb = kl(t, [(0, 118), (.5, 96), (1.1, 112), (1.45, 135), (1.65, 75), (1.8, 70), (1.95, 130), (2.1, 120), (2.25, 60), (2.4, 50), (2.55, 165), (2.72, 170)])
        c, f = brocha(C, 'la', tip, rb, 1.55, (.62, -1.10), 'k_burla' if t < 1.1 else 'k_esfuerzo', (-.8, .1), col=VERDE, lean=round(-8 + 7 * math.sin(t * 5), 1), legs=piernas(t, 7), air=3, n=dict(tilt=round(-7 + 5 * math.sin(t * 4), 1)), z=1.7)
        bg.append(soga([f[0] + .1, max(13.4, f[1] + 2.5), 1.6], f)); ch.append(c)
        if t < 1.8: fx.append(dict(t='vuela110', col='#4fae3a', b=gotas_(tip, 18, t, 0, r=.9)))
    else:      # ha acabado: se asoma por la puerta que no borró
        u = ss(2.72, 2.9, t); ch.append(per_(C, 'la', [round(-1.25 + .98 * 0 + .55 * u, 3), .36, 1.15], ('l', -.34, .82), ('l', .46, 1.72 + .06 * math.sin(t * 16)), 'k_guinio', (.3, 0), lean=round(8 * (1 - u), 1), oL=dict(k='nada'), oR=dict(k='nada')))
    # policías: llegan, buscan la casa y no la ven
    if t > 1.35:
        g1, s1 = andar(t, 0); g2, s2 = andar(t, 1.2); u = ss(1.5, 2.35, t); x1 = 5.4 - 3.9 * u; x2 = 7.0 - 3.9 * u; par = t > 2.35
        rasca = .05 * math.sin(t * 15); q1 = {} if par else g1; q2 = {} if par else g2
        ch.append(per_(C, 'p2', [x1, 0, 12.2], ('l', -.36, 1.02), ('l', .42, 1.05) if not par else ('l', .40, 2.02 + rasca), 'k_duda' if par else 'k_sospecha', (round(-.7 * math.cos(t * 3.1), 2), .1), oL=dict(k='plano110', s=.95, r=-6), oR=dict(k='nada'), **q1))
        ch.append(per_(C, 'p1', [x2, 0, 13.0], ('l', -1.0, 1.50 + .05 * math.sin(t * 8)) if par else ('l', -.52, .9), ('l', .52, .9), 'k_pasmo' if par else 'k_sospecha', (-.8, 0), oL=dict(k='dedo110', s=1.1, r=-90) if par else dict(k='nada'), oR=dict(k='nada'), **q2))
    return C, ch, dict(gan='borra', borra=b, pintado=0, tarjeta=None, sinCordel=1, hide=['vecD', 'vecE', 'mansion', 'baranda', 'lujo', 'reja', 'trono', 'porche', 'viga', 'cordel'], fx=fx, bgfx=bg, patB=[r3([-.55 - 9 * (1 - ss(1.3, 2.25, t))])[0], 16.4, 0])
# ================= 3 · EL FURGÓN EN EL SALÓN =================
X3, Z3 = -200, 300
@clip('salon', 3.9)
def salon(t):
    C = camara(t, [(0, (X3 - .62, 1.85, Z3 + 5.0), (X3 - .62, 1.75, Z3 - 4), 58), (1.0, (X3 - .55, 1.85, Z3 + 5.3), (X3 - .55, 1.75, Z3 - 4), 58), (1.75, (X3 + .4, 3.9, Z3 + 20.5), (X3, 4.0, Z3), 54), (2.5, (X3 + .7, 4.4, Z3 + 23.5), (X3, 4.15, Z3), 54), (3.9, (X3 + .2, 4.2, Z3 + 23.0), (X3, 4.15, Z3), 54)])
    ch = []; fx = []
    hit = [.14, .52, .90]; g = max([golpe(t, h, 9, 26) for h in hit if t >= h] + [0]) if t < 1.3 else 0
    # el ladrón cuelga un cuadro en el costado del furgón a martillazos
    sw = kl(t, [(0, 1.5), (.14, 1.22), (.34, 1.92), (.52, 1.22), (.72, 1.92), (.90, 1.22), (1.15, 1.9), (1.5, 1.4)]); rr = kl(t, [(0, 40), (.14, 96), (.34, 10), (.52, 96), (.72, 10), (.90, 96), (1.15, 20), (1.5, 30)])
    if t < 1.62:
        ch.append(per_(C, 'la', [X3 - 1.95, .07, Z3 - 1.05], ('l', -.40, .96), ('l', .62 + .06 * (sw < 1.4), sw), 'k_burla' if t < .95 else 'k_guinio', (.7, 0) if t < .95 else (.5, 0), lean=round(3 - 5 * (sw - 1.5), 1), oL=dict(k='taza110', s=1.1, r=4), oR=dict(k='martillo110', s=1.0, r=round(rr, 1)), legIK=dict(hip=[8, 12], L=[-40, 0], R=[30, 0], rotL=0, rotR=0, kneeOut=.25)))
        # los dos guardias, dentro de la cabina
        for i, (w, x, k) in enumerate([('p1', -.58, 'k_pasmo'), ('p3', .60, 'k_susto')]): ch.append(per_(C, w, [X3 + x, .62 + .03 * abs(g), Z3 - 2.55], ('l', -.34, .9), ('l', .34, .9), k, (round(-.6 + .3 * i, 2), round(.2 * math.sin(t * 5), 2)), id='c%d' % i, noContacto=1, sinSil=1, somP=0, lean=round(3 * math.sin(t * 6 + i), 1)))
    fa, te, chi = lin(1.30, 1.72, t), lin(1.55, 1.98, t), lin(1.78, 2.18, t)
    fa += max(0, t - 1.72) * 1 if t > 1.72 else 0; te += max(0, t - 1.98) if t > 1.98 else 0; chi += max(0, t - 2.18) if t > 2.18 else 0
    # polvo al caer
    for t0, n, y, zz in ((1.72, 16, .2, .8), (1.98, 10, 4.9, .9)):
        q = t - t0
        if 0 <= q < .9: fx.append(dict(t='vapor92', b=[r3([X3 + (j / (n - 1) - .5) * 9.4 * (1 + .5 * q), y + .5 * q + .5 * H(j), Z3 + zz + .6 * H(j, 2) + 1.2 * q, .5 + 1.1 * q * (.6 + H(j, 3))]) + [round(.55 * (1 - q / .9), 3)] for j in range(n)]))
    # policías que pasan buscándolo: coche por la carretera y, en el jardín, el ladrón riega las flores
    u = kl(t, [(1.9, 15.0), (2.55, 1.9), (3.2, -1.6), (3.9, -9.5)]) if t > 1.9 else None
    if t > 2.25:
        k = ss(2.25, 2.4, t); ch.append(per_(C, 'la', [X3 + 1.05, .03 + .0, Z3 + 1.35 + .0], ('l', -.40, .9), ('l', .50, 1.80 + .08 * math.sin(t * 14)), 'k_contento', (.2, -.1), id='lb', oL=dict(k='taza110', s=1.15, r=4), oR=dict(k='nada'), sq=0))
    if t > 2.0 and u is not None:
        for i, (w, dx, k) in enumerate([('p2', -2.1, 'k_sospecha')]): pass
    hide = []
    return C, ch, dict(gan='salon', salon=dict(fa=round(fa, 4), te=round(te, 4), ch=round(chi, 4), bote=round(.05 * abs(g), 4), pa=None if u is None else [round(u, 3), 11.6, math.pi]), fx=fx, bgfx=[], hora=12.0)
# ================= 4 · EL HOYO =================
NEG = dict(c='#4a3a78', cl='#a48fe0', co='#241848')
P4, L4 = (-19.5, 16.0, 37.6), (-19.5, 1.5, 11.4)
@clip('hoyo', 3.9)
def hoyo(t):
    d = [P4[i] - L4[i] for i in range(3)]; q = lambda k, x=0, y=0: [L4[0] + d[0] * k + x, L4[1] + d[1] * k + y, L4[2] + d[2] * k]
    C = camara(t, [(0, (-18.3, 5.0, 26.6), (-18.3, .9, 18.2), 46), (1.05, (-18.4, 5.1, 26.8), (-18.4, .95, 18.0), 46), (1.9, tuple(q(.97)), L4, 53), (2.25, tuple(q(.97)), L4, 53), (3.5, (-19.5, 13.1, 34.0), (-19.5, .7, 13.9), 51), (3.9, (-19.5, 12.9, 33.7), (-19.5, .7, 14.0), 51)])
    u = kl(t, [(0, 10), (1.05, 10), (1.9, 13), (4, 13)]); zg = kl(t, [(-.2, .12), (0, .2), (1.1, .78), (1.5, 1), (4, 1)])
    ch = []; fx = []
    az_ = zg * math.pi * 8; tip = [-18.95 + .85 * math.sin(az_), .05, 14.9 + 3.9 + 2.1 * zg + .25]; rb = 54 + 15 * math.cos(az_)
    c, f = brocha(C, 'la', tip, rb, 1.25, [round(-17.35 + .62 * math.sin(az_ - .4), 3), .02, 21.0], 'k_burla' if t < 1.2 else 'k_pillo', (-.8, .5), col=NEG, z=20.7, lean=round(-7 + 4 * math.cos(az_), 1), noContacto=0, legs=dict(hip=[-10, 20], L=[-60, 0], R=[50, 0], rotL=-6, rotR=8, kneeOut=.3))
    ch.append(c)
    if t < 1.7: fx.append(dict(t='vuela110', col='#5a46a0', b=gotas_([tip[0], .15, tip[2]], 14, t, 0, r=.5, fuerza=1.1)))
    # el otro cruza por encima del vacío con las sacas
    if t > 1.2:
        g, s = andar(t, 0, 7.5); zz = kl(t, [(1.2, 11.0), (2.3, 14.3), (3.9, 18.4)]); ch.append(per_(C, 'l2', [-19.6 + .1 * math.sin(t * 3), .04, zz], ('l', -.78, 1.02 + .05 * s), ('l', .78, 1.02 - .05 * s), 'k_orgullo', (-.3, -.4), oL=dict(k='saca110', s=1.0, r=round(6 * s, 1)), oR=dict(k='saca110', s=1.0, r=round(-6 * s, 1)), noContacto=1, **g))
    # coches que frenan en el borde y policías espantados
    u1 = ss(1.2, 2.05, t); pat = [[round(-36.1 + 10.0 * u1 + .18 * golpe(t, 2.05, 5, 16) * (t > 2.05), 3), 17.4, 0], [round(-2.9 - 10.0 * ss(1.3, 2.15, t), 3), 16.0, math.pi]]
    if t > 1.9:
        k = ss(1.95, 2.2, t); tem = .03 * math.sin(t * 40)
        ch.append(per_(C, 'p1', [-23.9, 0, 20.6], ('l', -.62 + tem, 1.72), ('l', .62 - tem, 1.72), 'k_espanto', (.6, .6), lean=round(-9 * k, 1), id='q1', oL=dict(k='nada'), oR=dict(k='nada')))
        ch.append(per_(C, 'p3', [-14.9, 0, 20.4], ('l', -.56 + tem, 1.66), ('l', .56 - tem, 1.66), 'k_panico', (-.6, .6), lean=round(9 * k, 1), id='q2', oL=dict(k='nada'), oR=dict(k='nada')))
    return C, ch, dict(gan='hoyo', hoyo=round(u, 4), zig=round(zg, 4), pat=pat, tarjeta=None, sinCordel=1, hide=['enf', 'cordel', 'farolas'], fx=fx, bgfx=[], cajeroTxt=[['HOLA', 110], ['Meta su tarjeta', 60]])
# ================= 5 · TODAS LAS CASAS IGUALES =================
ROSA = dict(c='#e2306f', cl='#ff9cc0', co='#8e0f3c'); X5 = 200
T13 = [[(-3.0, 4.2), (-2.15, 5.05), (-2.15, 1.35)], [(-.05 + 1.05 * math.cos(2.55 - i / 69 * 4), 4.18 + .85 * math.sin(2.55 - i / 69 * 4)) for i in range(70)], [(-.05 + 1.18 * math.cos(1.45 - i / 79 * 4.35), 2.28 + 1.05 * math.sin(1.45 - i / 79 * 4.35)) for i in range(80)]]
def en13(u):
    i = int(min(2, u)); P = T13[i]; w = min(1, u - i); L = [0]
    for a, b in zip(P, P[1:]): L.append(L[-1] + math.dist(a, b))
    q = w * L[-1]; j = next((j for j in range(1, len(L)) if L[j] >= q), len(L) - 1); k = (q - L[j - 1]) / (L[j] - L[j - 1]); return [P[j - 1][0] + (P[j][0] - P[j - 1][0]) * k, P[j - 1][1] + (P[j][1] - P[j - 1][1]) * k + .0]
@clip('iguales', 3.9)
def iguales(t):
    # la casa que se pinta: lado derecho (x = +10,2), mira a −x; su x de fachada corre hacia +z… local lx → z = 304 − (−lx)
    u = kl(t, [(-.3, 1.95), (0, 2.12), (.5, 2.48), (1.0, 2.84), (1.3, 3.0), (4, 3)]); lx, ly = en13(min(2.9999, u)); W = lambda a, y, d: [X5 + 9.0 - d, y, Z + 4 + a]      # d = metros delante de la pared
    C = camara(t, [(0, (X5 + 2.1, 2.3, Z + 5.15), (X5 + 9.0, 2.35, Z + 5.15), 52), (1.1, (X5 + 1.9, 2.35, Z + 5.0), (X5 + 9.0, 2.45, Z + 4.95), 52), (1.55, (X5 + 1.2, 4.6, Z + 12.5), (X5 + 7.5, 3.2, Z - 2.0), 54), (2.1, (X5 - .1, 7.0, Z + 20.5), (X5 + .1, 2.9, Z - 10), 62), (2.7, (X5, 7.6, Z + 22.2), (X5, 2.9, Z - 10), 62), (3.9, (X5, 7.2, Z + 21.4), (X5, 2.9, Z - 10), 62)])
    ch = []; fx = []
    tip = W(lx, ly + .0, .08); _, _, R_, U_, _ = ejes(C)
    if t < 1.75:
        rb = kl(t, [(0, 70), (.5, 40), (1.0, 92), (1.5, 80)]); esc = 1.28; who = 'la'; dd = .85; h3 = W(lx, ly, dd); l = 770 * esc * MD[who][0] / 1700 * pr(C, tip)[2] / pr(C, h3)[2]; a = rad(rb); D = [-(math.sin(a) * R_[j] + math.cos(a) * U_[j]) for j in range(3)]; h = [tip[j] - D[j] * l for j in range(3)]; h[0] = X5 + 9.0 - dd; h2 = [h[j] + D[j] * .24 for j in range(3)]
        pz = h[2] + .42; py = max(.03, h[1] - 1.16); f = [X5 + 9.0 - dd, .03, pz] if py < .3 else [X5 + 9.0 - dd, py, pz]
        ch.append(per_(C, who, r3(f), ('w', h), ('w', h2), 'k_burla' if t < 1.0 else 'k_pillo', (-.8, 0), lean=round(-8 + 6 * math.sin(t * 5), 1), noContacto=1, legIK=piernas(t, 6) if f[1] > .1 else dict(hip=[0, 10], L=[-40, 0], R=[40, 0], rotL=0, rotR=0, kneeOut=.3), air=1, n=dict(tilt=round(-7 + 5 * math.sin(t * 4), 1)), oL=O('brochaG', esc, round(rb, 1), cha=0, **ROSA), oR=dict(k='nada')))
        fx.append(dict(t='vuela110', col='#e2306f', b=[[q[0] - .25, *q[1:]] for q in gotas_(tip, 16, t, 0)]))
    else: ch.append(per_(C, 'la', [X5 + 2.75, .05, Z + 11.2], ('l', -.46, .84), ('l', .46, 1.50), 'k_guinio', (-.5, 0), id='la', oL=O('brochaG', .8, 8, cha=0, **ROSA), oR=dict(k='palma110', s=1, r=round(14 * math.sin(t * 13), 1))))
    # patrullas cruzadas y policías que señalan cada uno a una casa
    f1 = ss(1.2, 1.9, t); pat = [[X5 - 1.7, Z + 6.5 - 12 * (1 - f1) * 0, math.pi / 2 + .25], [X5 + 1.9, Z - 4.5, -math.pi / 2 + .5], [X5 - 1.2, Z - 15.5, math.pi / 2 - .5]]
    if t > 1.15:
        b = .06 * math.sin(t * 10)
        for i, (w, x, z, s, k) in enumerate([('p1', -2.7, 10.0, -1, 'k_duda'), ('p2', .9, 6.4, 1, 'k_sospecha'), ('p3', -.6, 2.0, -1, 'k_sorpresa'), ('p4', 2.9, 1.2, 1, 'k_susto'), ('p2', -3.4, -5.5, 1, 'k_duda'), ('p3', 3.0, -9.5, -1, 'k_pasmo')]):
            señ = ('l', s * .98, 1.50 + b * (1 if i % 2 else -1)); otra = ('l', -s * .42, 2.0 + .05 * math.sin(t * 15 + i)); L_, R__ = (señ, otra) if s < 0 else (otra, señ); ob = dict(k='dedo110', s=1.1, r=s * 90); na = dict(k='nada')
            ch.append(per_(C, w, [X5 + x, .05, Z + z], L_, R__, k, (round(s * .8 * math.cos(t * 2.2 + i), 2), 0), id='w%d' % i, oL=ob if s < 0 else na, oR=ob if s > 0 else na, lean=round(3 * s + 2 * math.sin(t * 5 + i), 1)))
    return C, ch, dict(gan='iguales', u13=round(min(3, u), 4), pat=[[round(a, 3), round(b_, 3), round(c, 3)] for a, b_, c in [[p[0] - X5, p[1] - Z, p[2]] for p in pat]], fx=fx, bgfx=[], hora=11.0)
def estado(n, t):
    C, ch, ex = CLIPS[n][1](t); return dict(dict(name='%s_%03d' % (n, round(t * 100)), t=round(t, 4), hora=12.5, p=C[:3], l=C[3:6], fov=C[6], chars=ch), **ex)
if __name__ == '__main__':
    m, n = sys.argv[1:3]
    if m == 'frames': json.dump([estado(n, i / 30) for i in range(round(CLIPS[n][0] * 30))], sys.stdout, ensure_ascii=False)
    else: json.dump([estado(k, float(t)) for k in n.split('+') for t in sys.argv[3].split(',')], sys.stdout, ensure_ascii=False)
