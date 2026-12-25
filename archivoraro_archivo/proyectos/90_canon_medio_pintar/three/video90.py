"""90 · EL CAÑÓN A MEDIO PINTAR — vídeo entero (de momento SIN VOZ: tiempos estimados, ~3 palabras por segundo).
Todo cuelga de las frases (FR): cuando llegue el MP3 de ElevenLabs se pone words90.json (tiempos reales) y el vídeo se recoloca solo.
  python3 video90.py frames [paso] > frames.json · words > words.json · info"""
import json, sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from anim90 import *
from suelo90 import gy
FPS = 30; PI = math.pi
rnd = lambda i, k=0: (math.sin(i * 127.1 + k * 311.7) * 43758.5453) % 1
# ================= FRASES (texto, inicio, fin, línea) =================
FR = dict(
 a1=("Este tanquista pinta de blanco medio cañón…", .10, 2.80, 0), a2=("el día antes de enfrentarse al mejor cazador de tanques.", 2.95, 5.85, 0),
 b1=("Siempre dispara primero al del cañón largo:", 6.25, 8.55, 1), b2=("el único que puede atravesarlo.", 8.75, 10.35, 1), b3=("Y ya lleva doce.", 10.75, 11.75, 1),
 c1=("Su vecino se parte:", 12.25, 13.25, 2), c2=("«Pintor, ¿se te ha acabado el bote?»", 13.35, 15.25, 2),
 d1=("Él ni se gira:", 15.60, 16.40, 3), d2=("«Que se ría de él».", 16.60, 17.70, 3),
 e1=("Y se pone más raro:", 18.10, 19.15, 4), e2=("suelda una lata a mitad del cañón,", 19.25, 21.10, 4), e3=("se aleja cien pasos,", 21.30, 22.45, 4), e4=("cierra un ojo…", 22.65, 23.45, 4), e5=("y vuelve a pintar.", 23.85, 24.85, 4), e6=("Así toda la noche.", 25.15, 26.25, 4),
 f1=("Amanece.", 26.85, 27.45, 5), f2=("Y en la colina aparece el cazador.", 27.70, 29.55, 5), f3=("Saca los prismáticos y busca el cañón largo…", 29.80, 32.20, 5),
 g1=("Al vecino se le corta la risa:", 32.60, 34.05, 6), g2=("«¡Escóndelo!»", 34.20, 35.00, 6), g3=("Y él… lo levanta todavía más.", 35.35, 37.25, 6),
 h1=("Verás:", 38.00, 38.45, 7), h2=("pon un vaso de leche delante de una pared blanca.", 38.65, 41.15, 7), h3=("De lejos, desaparece.", 41.50, 42.80, 7),
 i1=("Con los prismáticos, el blanco se borra contra el cielo…", 43.35, 46.25, 8), i2=("la lata parece la punta…", 46.55, 47.95, 8), i3=("y el cañón se queda a la mitad.", 48.25, 49.95, 8),
 j1=("El cazador se ríe:", 50.35, 51.30, 9), j2=("«Ese no me hace ni cosquillas»…", 51.40, 53.05, 9), j3=("y apunta al vecino.", 53.35, 54.45, 9),
 k1=("Entonces, el cañón «corto» gira despacio…", 54.85, 57.25, 10), k2=("¡BUM!", 58.00, 58.45, 10),
 l1=("Del mejor cazador de tanques…", 60.10, 61.60, 11), l2=("solo queda la gorra.", 62.00, 63.25, 11),
 m1=("Y el vecino viene corriendo:", 63.90, 65.35, 12), m2=("«Pintor… ¿me dejas el bote?»", 65.50, 67.30, 12))
WD = []; W0 = {}
_f = HERE + '/words90.json'                                                       # {clave: [[ini, fin, palabra], …]} con los tiempos reales de la voz
_R = json.load(open(_f)) if os.path.exists(_f) else {}
for k, (x, a, b, li) in FR.items():
    q = [[p[0], p[1], p[2], li] for p in _R[k]] if k in _R else palabras(x, a, b, li)
    FR[k] = (x, q[0][0], q[-1][1], li); W0[k] = q; WD += q
A = {k: v[1] for k, v in FR.items()}; Z = {k: v[2] for k, v in FR.items()}
def pal(k, i): return W0[k][i][0]                                                  # inicio de la palabra i de la frase k
TOT = Z['m2'] + 1.35
# ================= TRANSICIONES =================
CUT1 = A['h1'] - .30; CUT2 = A['i1'] - .22
BR = [(Z['a2'] - .02, Z['a2'] + .28, A['b1'] + .42), (Z['b3'] + .06, Z['b3'] + .36, A['c1'] + .42), (Z['l2'] + .12, Z['l2'] + .42, A['m1'] + .30)]          # brochazos: empieza a tapar, todo blanco (cambia el sitio), limpio
SW = [b[1] for b in BR]
# ================= SITIOS =================
VX, KX, HZ, HY = 300., -300., -62., -2.2
GP = (1.02, 2.16); MIT = 2.42; LF = 5.32                                             # eje del cañón del pintor, mitad y largo
def gF(x, el=0., tur=0.):                                                         # punto del mundo a x m del eje del cañón (tanque en el origen)
    r = GP[0] + x * math.cos(el); return [r * math.cos(tur), GP[1] + x * math.sin(el), -r * math.sin(tur)]
def P2(L, R, hl="fist", hr="fist", fl=1, fr=1, **k):
    d = {"L": {"d": list(L), "hand": hl, "front": fl}, "R": {"d": list(R), "hand": hr, "front": fr}}
    for q in ('L', 'R'):
        if 'p' + q in k: d[q].update(prop=k['p' + q][0], ps=k['p' + q][1])
    return d
def mixP(a, b, k):
    o = {}
    for q in ('L', 'R'):
        o[q] = dict(b[q] if k > .5 else a[q]); o[q]['d'] = mix(list(a[q]['d']), list(b[q]['d']), k)
    return o
def poses(K, t):
    """[(t, pose, dur, tipo)]: va de una pose a otra con anticipación (se pasa y vuelve)"""
    v = K[0][1]
    for k in K[1:]:
        if t < k[0]: break
        d = k[2] if len(k) > 2 else .28; u = cl((t - k[0]) / d); v = mixP(v, k[1], back(u, 1.4) if len(k) < 4 else ss(0, 1, u))
    return v
def talk(t, *ks):
    for k in ks:
        for a, b, w, li in W0[k]:
            if a <= t < b: return round(.25 + .75 * abs(math.sin((t - a) / max(.08, b - a) * PI * max(1, round(len(w) / 3)))), 2)
    return 0
def vivo(c, t, sd=0., a=1.):
    """respira, se balancea y parpadea: nadie quieto y sin bucles"""
    c['lean'] = round(c.get('lean', 0) + 1.6 * a * N(t, sd), 2); h = c.get('head', [0, 0, 0]); c['head'] = [round(h[0] + 3 * a * N(t * .8, sd + 2), 1), round(h[1] + 5 * a * N(t * 1.1, sd + 5), 1), round(h[2] + 2.4 * a * N(t * .9, sd + 1), 2)]
    c['squash'] = round(c.get('squash', 0) + .012 * a * N(t * 1.3, sd + 3), 4); x = (t + sd * 1.37) % (2.7 + .5 * math.sin(sd))
    if x < .11 and 'guino' not in c: c['blink'] = 1
    return c
def gait(dist, Ls, st, lift):
    q = dist / (2 * Ls); out = {}
    for sd, off in (("L", 0.), ("R", .5)):
        u = (q + off) % 1
        if u < st: rel, h = Ls * st - 2 * Ls * st * (u / st), 0.
        else: v = (u - st) / (1 - st); rel = -Ls * st + 2 * Ls * st * v * v * (3 - 2 * v) - .35 * Ls * math.sin(PI * v); h = lift * math.sin(PI * v) ** .8
        out[sd] = [round(rel, 3), round(h, 3)]
    return out, q
def corre(c, dist, d, Ls=.5, lift=.26, amp=1.):
    ft, ph = gait(dist, Ls, .38, lift); w = math.sin(ph * 2 * PI); c['runW'] = dict(d=d, L=ft['L'], R=ft['R']); c['legIK'] = {"hip": [0, 26 + 18 * abs(w)], "kneeOut": .45}; c['air'] = round(.055 * amp * abs(math.cos(ph * 2 * PI)), 3)
    c['lean'] = c.get('lean', 0) + 3 * w; c['head'] = [0, 7 * abs(w), 4 * w]; return w
# ================= PARTÍCULAS (sprites y trozos en el 3D) =================
def humo(t, t0, p, n=10, dur=1.6, k='nubeG', r=.5, s0=.3, s1=1.4, up=.9, v=(0, 0, 0), o=.9, sd=0, fr=0.):
    x = t - t0; O = []
    if x < 0: return O
    for i in range(n):
        q = x - fr * i / n
        if q <= 0 or q > dur * (.6 + .4 * rnd(i, sd)): continue
        u = q / (dur * (.6 + .4 * rnd(i, sd))); e = 1 - (1 - u) ** 2.2; a = 2 * PI * rnd(i, sd + 1); b = rnd(i, sd + 2)
        O.append(dict(k=k, p=[round(p[0] + math.cos(a) * r * (.3 + b) * e + v[0] * e, 3), round(p[1] + r * .35 * (rnd(i, sd + 3) - .3) + up * u * (.5 + b) + v[1] * e, 3), round(p[2] + math.sin(a) * r * (.3 + b) * e + v[2] * e, 3)], s=round((s0 + (s1 - s0) * e) * (.7 + .6 * rnd(i, sd + 4)), 3), o=round(o * (1 - u ** 3), 3), spin=round(a, 2)))
    return O
def trozos(t, t0, p, n, k='trozo3', v=5., up=5., s=1., sd=0, dur=2., g=9.8, suelo=None, dr=None):
    x = t - t0; O = []
    if not 0 <= x < dur: return O
    for i in range(n):
        a = 2 * PI * rnd(i, sd); q = v * (.35 + .8 * rnd(i, sd + 1)); vy = up * (.4 + .9 * rnd(i, sd + 2)); vx, vz = math.cos(a) * q, math.sin(a) * q
        if dr: vx += dr[0]; vy += dr[1]; vz += dr[2]
        y = p[1] + vy * x - g / 2 * x * x; xx = x
        if suelo is not None and y < suelo:
            xx = (vy + math.sqrt(vy * vy + 2 * g * (p[1] - suelo))) / g; y = suelo
        f = 1 if dur - x > .3 else (dur - x) / .3
        O.append(dict(k=k, p=[round(p[0] + vx * xx, 3), round(y, 3), round(p[2] + vz * xx, 3)], r=[round(xx * (5 + 6 * rnd(i, 7)), 2), round(xx * 4 + i, 2), round(xx * (3 + 5 * rnd(i, 8)), 2)], s=round(s * (.55 + .8 * rnd(i, sd + 3)) * f, 3)))
    return O
def gotas(t, t0, p, n=9, v=1.8, up=2.4, s=1., sd=0, suelo=.02, dr=None): return trozos(t, t0, p, n, 'gota3', v, up, s, sd, .75, 9.8, suelo, dr)
def explosion(t, t0, p, e=1., sd=0, dur=3.2):
    x = t - t0
    if x < 0: return []
    O = humo(t, t0, p, 16, .55, 'nubeR', 1.5 * e, .5 * e, 2.5 * e, 1.3 * e, sd=sd) + humo(t, t0, p, 14, .42, 'nubeF', 1.2 * e, .6 * e, 2.1 * e, 1.0 * e, sd=sd + 10) + humo(t, t0, p, 9, .26, 'nubeA', .7 * e, .8 * e, 1.9 * e, .5 * e, sd=sd + 20)
    O = humo(t, t0 + .12, p, 22, dur, 'nubeN', 1.7 * e, .6 * e, 2.6 * e, 4.6 * e, o=.92, sd=sd + 30, fr=dur * .35) + O
    return O + trozos(t, t0, p, 22, 'trozo3', 6 * e, 8 * e, 1.1 * e, sd + 40, 2.6) + trozos(t, t0, p, 8, 'eslab3', 5 * e, 7 * e, e, sd + 50, 2.6)
def chispas(t, h, n, c, v=2.2, s=.09, sd=0, dur=.45):
    x = t - h; o = []
    if 0 <= x < dur:
        for i in range(n):
            a = 2 * PI * rnd(i, sd); q = v * (.45 + .8 * rnd(i, sd + 1)); vy = .6 + 2.6 * rnd(i, sd + 2); o.append(dict(k="chispa3", p=[c[0] + math.cos(a) * q * x, c[1] + vy * x - 4.9 * x * x, c[2] + math.sin(a) * q * x], s=round(s * (1 - x / dur) * (.6 + .9 * rnd(i, sd + 3)), 4)))
    return o
# ================= A · EL GANCHO: pintando medio cañón =================
PIN = [4.55, 1.24, -.72]                                                               # de pie en la caja
def cepillo(t, x0, x1, f=2.1, sd=0):
    """mano que va y viene por el cañón pintando (pasadas de distinto largo, sin compás): devuelve x sobre el cañón y altura"""
    s = .5 + .5 * math.sin(t * f * 2 * PI + .7 * math.sin(t * 1.9 + sd)); return x0 + (x1 - x0) * s, .02 + .07 * math.sin(t * f * 2 * PI * .5 + sd)
PN = os.environ.get('PERSONAJES')                                                    # personajes nuevos (personajes90.sh)
def zurdo(c):
    """la misma postura con la otra mano: la brocha no salta de mano al señalar"""
    c['pose'] = dict(L=c['pose']['R'], R=c['pose']['L']); c['lean'] = -c.get('lean', 0); c['head'] = [c['head'][0], c['head'][1], -c['head'][2]]; c['look'] = [-abs(c['look'][0]), c['look'][1]]; return c
def pintor_caja(t, x0, x1, f=2.1, sd=0, mano=None, **k):
    x, y = cepillo(t, x0, x1, f, sd); el = k.pop('el', 0); m = gF(x, el); px = k.pop('px', PIN[0]); vx = math.cos(t * f * 2 * PI)
    der = m[0] > px - .05
    if PN: der = mano == 'R' if mano else gF((x0 + x1) / 2, el)[0] > px + .3                                     # personajes nuevos: la brocha se queda en su mano toda la pasada (antes saltaba de una a otra)
    c = dict(who='pi', id='pi', foot=[px, PIN[1], PIN[2]], zBias=.1, armK=1.12, punos=1, lean=round((m[0] - px) * 7 + 2 * vx, 2), head=[0, 4, round((m[0] - px) * 5, 2)], look=[18 if der else -18, -14], squash=round(.02 * vx, 3))
    c['pose'] = P2((40, 230), (220, -120), pL=('bottle', .82), pR=('brocha90', .95)) if der else P2((220, -120), (40, 230), pL=('brocha90', .95), pR=('bottle', .82))
    c['reach'] = {('R' if der else 'L'): [round(m[0] + (-.17 if der else .17), 3), round(m[1] + .06 + y, 3), .14]}
    if PN: c['look'] = [round(13 * max(-1, min(1, (gF((x0 + x1) / 2, el)[0] - px) * 1.6)), 1), 12]           # mira lo que pinta
    c.update(k); return c
def uA(t): return kf([(0, .10), (.08, .20, .30, 'b'), (.75, .30, .35), (1.4, .38, .35), (2.1, .47, .4), (2.9, .54, .4), (3.7, .58, .4), (4.5, .62, .4)], t)
KA = [(0, (7.7, 2.75, 2.0), (4.75, 2.42, -.2), 46), (1.2, (7.2, 2.6, 2.75), (4.7, 2.4, -.2), 46), (2.7, (5.9, 2.35, 4.3), (4.4, 2.3, 0), 47), (4.0, (4.9, 2.5, 4.9), (4.25, 2.3, 0), 48), (5.0, (4.5, 2.75, 4.6), (4.3, 2.35, -1), 46), (5.9, (4.6, 2.7, 4.2), (4.5, 2.4, -1), 45), (6.6, (4.6, 2.7, 4.1), (4.5, 2.4, -1), 45)]
def F_(u, lata=0, **k): return dict(id='F', p=[0, 0, 0], u=round(u, 4), lata=round(lata, 4), **k)
S_ = lambda **k: dict(dict(id='S', p=[-9.5, 0, -.6], ry=.0), **k)
def A_gancho(t):
    p, l, fov = camara(KA, t); o = []; u = uA(t); tb = BR[0][0]
    x0, x1 = MIT + .1 + 2.4 * max(0, u - .28), MIT + .15 + 2.45 * u
    c = pintor_caja(t, x0 + .15, x1 + .12, 1.9, **(dict(mano='L', px=PIN[0] + .10) if PN else {})); c.update(cara([(0, 'k_esfuerzo'), (.85, 'k_chulo'), (4.3, 'k_contento'), (5.2, 'k_chulo')], t))
    tq = pal('a2', 8); se = tb - .42                                                   # «cazador»: señala la colina con la brocha por encima del hombro; luego pinta la pantalla
    if t > tq - .5:
        q = back(cl((t - tq + .5) / .3), 1.5); c['pose'] = mixP(P2((40, 230), (220, -120), pL=('bottle', .82), pR=('brocha90', .95)), P2((40, 230), (300, -470), pL=('bottle', .82), pR=('brocha90', .95)), q); c['pose']['R'].update(prop='brocha90', ps=.95); c['pose']['L'].update(prop='bottle', ps=.82); c['reach'] = {}; c['look'] = [14, -18]; c['head'] = [0, 0, 8 * q]; c['lean'] = -5 * q
    if t > se:
        q = cl((t - se) / .3); c['pose']['R']['d'] = mix([300, -470], [60, -60], ss(.35, 1, q)); c['pose']['R']['ps'] = round(.95 + 1.6 * ss(.3, 1, q), 3); c['lean'] = -5 - 6 * math.sin(PI * q) + 10 * q; c['look'] = [0, 8]
    if PN and t > tq - .5: zurdo(c)
    vivo(c, t, 1)
    for i, h in enumerate((.10, .62, 1.12, 1.7, 2.25, 2.9, 3.5)): o += gotas(t, h, gF(MIT + .2 + 2.4 * uA(h), 0), 12 if i == 0 else 7, 2.0, 2.6, 1.5 if i == 0 else 1.1, 10 * i, dr=[.6, .2, 1.0])
    fx = [dict(t='salpica', x=230, y=1240, r=96 * back(cl((t - .16) / .12)) * (1 - ss(.75, 1.1, t)), s=1)] if .16 < t < 1.1 else []
    if .3 < t < 1.25: fx.append(dict(t='salpica', x=880, y=520 + 60 * (t - .3), r=60 * back(cl((t - .3) / .12)) * (1 - ss(.85, 1.25, t)), s=4))
    ho = -1.5708; Hh = dict(id='H', p=[0, HY, HZ], ry=ho, tur=.3 * math.sin(t * .8))
    return dict(p=p, l=l, fov=fov, mood='tarde90', tanks=[F_(u, vib_=0, cb=round(.004 * math.sin(t * 24), 4)), S_()], obj3=o, chars=[c, *vecinos_fondo(t)], fx=fx)
def vecinos_fondo(t):
    """el vecino y el mecánico, lejos junto a su tanque: ya se dan codazos"""
    a = dict(who='vb', id='vb', foot=[-5.4, 1.5], pose=P2((-120, 280), (240, 40 + 60 * math.sin(t * 5)), hr='point'), face='k_contento', head=[0, 6 * abs(math.sin(t * 6)), 5 * math.sin(t * 3)]); b = dict(who='me', id='me', foot=[-6.6, 1.2], face='k_contento', lean=6 * math.sin(t * 4.2), pose=P2((-150, 260), (-150, 260)))
    return [vivo(a, t, 4), vivo(b, t, 6)]
# ================= B · EL CAZADOR Y SUS DOCE =================
TT = pal('b1', 5) + .12                                                              # dispara en «cañón largo»
TI = TT + .16
KB = [(SW[0] - .1, (301.7, 6.7, 39.5), (299.7, 3.0, 10), 46), (SW[0] + .7, (302.1, 6.4, 36.5), (299.9, 2.7, 5), 45), (TT - .45, (302.4, 5.4, 28.8), (301.2, 2.0, -6), 32), (TT - .02, (302.4, 5.2, 27.0), (302.4, 2.0, -6), 27), (TT + .9, (302.5, 5.6, 28.2), (300.3, 3.2, -6), 38), (A['b2'] + .85, (304.6, 5.2, 23.6), (300.4, 4.1, 26), 46), (A['b3'] - .15, (301.6, 3.7, 17.6), (300.1, 3.9, 27), 47), (Z['b3'] - .1, (301.2, 3.4, 18.4), (300.1, 3.75, 27), 45), (SW[1] + .1, (301.1, 3.35, 18.7), (300.1, 3.7, 27), 45)]
YH = 1.98
def humo_col(t, p, sd):
    """columna de humo que no para (tanque ardiendo) + llamas en la base"""
    O = []
    for i in range(9):
        f = (t * .33 + i / 9 + sd * .37) % 1; O.append(dict(k='nubeN', p=[round(p[0] + 1.5 * f * f + .35 * math.sin(i * 2.4 + sd), 3), round(p[1] + 7.5 * f, 3), round(p[2] + .3 * math.cos(i * 1.7), 3)], s=round(.9 + 2.9 * f, 3), o=round(.85 * min(1, f * 8) * (1 - f ** 2), 3), spin=round(i * 1.3 + sd, 2)))
    for i in range(5): f = (t * 1.5 + i / 5 + sd) % 1; O.append(dict(k='nubeF' if i % 2 else 'nubeR', p=[round(p[0] + .5 * math.sin(i * 2.1 + sd), 3), round(p[1] - .3 + 1.0 * f, 3), round(p[2] - .5, 3)], s=round(.95 * (1 - .75 * f), 3), o=.95))
    return O
def B_valle(t):
    p, l, fov = camara(KB, t); o = []; x = t - TT; av = min(t, TI) - SW[0]; H0 = [300, YH, 27.5]
    tur = kf([(0, .30), (SW[0] + .15, -.22, .5, 's'), (TT - .95, 0, .5, 'b')], t); ret = .55 * math.exp(-x * 5) * (1 - math.exp(-x * 60)) if x > 0 else 0
    n = 11 if t < pal('b3', 3) - .25 else 12; tc = pal('b3', 3) - .25; cae = 0 if t < tc else 5.5 * (1 - cl((t - tc) / .25) ** 1.6) if t < tc + .25 else bota(t, tc + .25, .12, .16); osc = .10 * math.exp(-max(0, x) * 1.3) * (x > 0) + (.55 * math.exp(-(t - tc - .25) * 3.2) if t > tc + .25 else 0)
    T = [dict(id='H', p=[H0[0], H0[1], H0[2]], ry=PI / 2, tur=round(tur, 4), el=-.035, ret=round(ret, 3), n=n, cae=round(cae, 3), osc=round(osc, 3), rz=round(.05 * math.exp(-x * 5) * math.sin(x * 16) if x > 0 else 0, 4))]
    z = -9.5 + 2.6 * av; xF = 298.6 + 2.2 * av; RB = -PI / 2 + .75; huida = max(0, t - TI - .35); atr = 1.6 * huida ** 1.6
    T.append(dict(id='F', p=[xF, .06, z], ry=RB, u=0, tur=round(.62 * ss(SW[0] + .2, TT - .5, t) + .03 * math.sin(t * 2.3), 4), dist=3.4 * av, tizne=1 if t > TI + .05 else 0, vuela=[-1.2 * cl(t - TI, 0, 1.4), max(-.5, 9.5 * (t - TI) - 6.2 * (t - TI) ** 2), .9 * (t - TI), 2.2 * (t - TI), 3.1 * (t - TI), 1.6 * (t - TI)] if t > TI else None))
    if t > TI + 1.6: T[-1]['vuela'] = [-1.7, -.9, 1.4, 2.6, .8, .5]
    for i, (id_, dx, dz) in enumerate((('S', -6.0, -3.4), ('V', -1.6, -8.6))): T.append(dict(id=id_, p=[xF + dx - .7 * atr, .05, z + dz - atr], ry=RB + (.22 * (1 if i else -1)) * ss(0, .8, huida), dist=3.4 * av - atr, rz=round(.012 * math.sin(t * 17 + i) - .05 * math.exp(-huida * 4) * (huida > 0), 4)))
    for j, (dx, dz) in enumerate(((0, 0), (-6.0, -3.4), (-1.6, -8.6))):
        for k in range(5):
            f = (t * 1.1 + k / 5 + j * .3) % 1; o.append(dict(k='nubeT', p=[xF + dx - 2 - 1.8 * f + (.9 if k % 2 else -.9), .3 + .9 * f, z + dz - 2 - 2 * f], s=.5 + 1.5 * f, o=.6 * (1 - f)))
    if l[2] > p[2]:                                                                      # la cámara ya mira a la ladera: sus presas, humeando detrás de él
        T = T[:1]
        for id_, wx, wz, ry, rz, vu in (('F', 306.6, 50, 2.5, .10, [-.3, .30, .2, .25, .5, -.12]), ('S', 293.2, 47, .5, -.09, [.2, .25, .1, -.3, .9, .1]), ('V', 297.0, 58, 1.0, .06, None)):
            y0 = gy(wx, wz); T.append(dict(id=id_, p=[wx, round(y0 - .12, 3), wz], ry=ry, rx=0, rz=rz, tizne=1, u=0, vuela=vu, el=-.12))
            o += humo_col(t, [wx, y0 + 2.2, wz], wx)
    if x > 0: mz = [300, YH + 1.86, 27.5 - 5.0]; o += [dict(k='llam3', p=mz, d=[0, 0, -1], s=1.15 * (1 - .25 * x / .13), sd=x * 40)] if x < .13 else []; o += humo(t, TT, mz, 14, 1.3, 'nubeB', .8, .4, 1.5, .8, v=(0, .1, -1.6), sd=3)
    o += explosion(t, TI, [xF, 1.6, z], 1.5, 5, 3.6)
    ca = [dict(who='hz', id='hz', foot=dict(tq='H', en='torre', p=[-.62, 1.62, 0]), zBias=.12, pose=poses([(0, P2((-60, -160), (-60, -160))), (TT - .5, P2((40, 220), (360, -260), hr='point')), (TI + .25, P2((180, -480), (200, -500))), (A['b3'] - .5, P2((-60, 330), (260, -180), hr='thumb'))], t), lean=6 * math.exp(-x * 5) * (x > 0))]
    ca[0].update(cara([(0, 'k_chulo'), (TT - .3, 'k_rabia'), (TI + .2, 'k_contento'), (A['b3'], 'k_chulo')], t))
    if t < TI + .7: ca[0]['bino'] = None
    vivo(ca[0], t, 2)
    fx = []
    if 0 <= x < .10: fx.append(dict(t='traz', a3=[300 + (xF - 300) * cl(x / .1), 3.2 - 1.4 * cl(x / .1), 22 - (22 - z) * cl(x / .1)], b3=[300, 3.2, 22], w=14))
    ay = dict(who='ay', id='ay', foot=[302.6, 24.4], pose=poses([(0, P2((-60, -260), (-60, -260))), (TT - .25, P2((-90, -330), (-90, -330))), (tc + .1, P2((220, -420), (220, -420)))], t)); ay.update(cara([(0, 'k_chulo'), (TT - .2, 'k_sorpresa'), (TT + .8, 'k_contento')], t)); ca += [vivo(ay, t, 7)] if l[2] < p[2] else []      # al girarse la cámara se queda fuera de plano
    return dict(p=p, l=l, fov=fov, mood='valle90', tanks=T, obj3=o, chars=ca, fx=fx, flash=60 * (1 - x / .12) if 0 < x < .12 else 0, flashP=[300, YH + 2, 22], tb=x)
# ================= C · EL VECINO SE PARTE · «Que se ría de él» =================
KC = [(SW[1] - .1, (3.6, 2.2, 8.2), (3.6, 1.85, .3), 47), (A['c2'] - .1, (3.4, 1.9, 7.3), (3.5, 1.75, .6), 46), (Z['c2'] - .3, (3.5, 1.95, 7.0), (3.65, 1.9, .5), 46), (A['d1'] + .25, (4.1, 2.4, 4.7), (4.3, 2.3, 0), 45), (A['d2'] + .35, (4.8, 2.5, 4.0), (4.6, 2.5, 0), 43), (Z['d2'], (4.5, 2.6, 4.1), (4.4, 2.5, 0), 44), (A['e1'] + .5, (3.8, 2.7, 4.3), (3.75, 2.4, 0), 46), (A['e2'] + .8, (3.65, 2.75, 3.9), (3.65, 2.35, -.1), 45), (Z['e2'] - .1, (4.1, 3.2, 3.4), (4.1, 2.25, -.4), 47), (A['e3'] + .45, (4.9, 3.6, .8), (5.1, 1.0, -7), 52), (Z['e3'] - .1, (5.1, 3.0, -3.5), (5.25, 1.55, -9.1), 47), (A['e4'] + .35, (5.2, 2.15, -6.1), (5.25, 1.72, -9.1), 44), (Z['e4'] + .02, (5.2, 2.15, -6.2), (5.25, 1.72, -9.1), 43), (Z['e4'] + .50, (5.1, 3.0, -2.6), (5.2, 1.6, -8.4), 48), (Z['e4'] + .95, (4.9, 3.5, 2.6), (4.95, 1.9, -2), 50), (Z['e5'], (4.7, 2.8, 4.7), (4.5, 2.35, -.1), 47), (A['e6'] + .5, (4.1, 2.7, 5.8), (3.8, 2.15, -.1), 47), (Z['e6'], (3.1, 2.6, 7.3), (3.0, 2.1, -1), 47), (A['f1'] + .3, (2.6, 3.0, 6.6), (2.3, 2.6, -6), 46), (A['f2'] + .05, (2.4, 4.0, 2.4), (1.6, 1.6, -20), 48), (A['f2'] + .75, (2.4, 2.8, -34), (.6, .3, -62), 44), (A['f2'] + 1.35, (2.2, .5, -53.6), (.1, .7, -62), 42), (A['f3'] + .2, (1.5, .8, -54.6), (0, 1.1, -62), 40), (A['f3'] + 1.0, (.5, 1.25, -57.4), (0, 1.35, -62), 38), (A['f3'] + 1.45, (.05, 1.38, -60.0), (0, 1.38, -62), 34)]
TV1 = A['f3'] + 1.45                                                                  # entra en los prismáticos
def uC(t): return kf([(0, .62), (A['e5'] + .6, .66, .2), (Z['e5'] - .1, .78, .5), (A['e6'] + .15, .88, .5), (A['e6'] + .75, 1., .5)], t)
TL = pal('e2', 2) - .02                                                               # la lata encaja en «lata»
def lataC(t): return 0 if t < TL - .55 else cl((t - TL + .55) / .55) ** 1.0
def noche(t):
    a, b = A['e5'] - .1, Z['e5'] - .1; c, d = A['f1'] - .55, A['f1'] + .35
    return ['tarde90', 'noche90', round(ss(a, b, t), 3)] if t < c else ['noche90', 'alba90', round(ss(c, d, t), 3)]
def nok(t): return ss(A['e5'] - .1, Z['e5'] - .1, t) * (1 - ss(A['f1'] - .55, A['f1'] + .35, t))
def tinta(c, t, f=1.):
    n = nok(t) * f
    if n > .02: c['tint'] = f'rgba({int(170 - 140 * n)},{int(140 - 98 * n)},{int(80 + 22 * n)},{.07 + .30 * n:.3f})'
    return c
SOP = 250                                                                            # giro del soplete en la mano: la boquilla mira a la junta
def C_camp(t):
    p, l, fov = camara(KC, t); o = []; ca = []; fx = []; u = uC(t); tl = lataC(t); cb = vib(t, TL, .035, 26, 6)
    # ---- pintor
    t1 = A['e3'] - .05; t2 = Z['e3'] - .05; t3 = Z['e4'] + .12; t4 = t3 + .92; Zp = -9.1; tz = lambda u: (lambda q: (q * q / .26 if q < .13 else .065 + q - .13 if q < .87 else .87 - (1 - q) ** 2 / .26) / .87)(cl(u)); Yp = lambda z: None
    if t < A['e1'] + .1:
        c = pintor_caja(t, MIT + 1.05, MIT + 1.62, 1.8, 2, 'R' if PN else None); c.update(cara([(0, 'k_chulo')], t)); ds = A['d2']
        q = back(cl((t - ds + .12) / .3), 1.4) * (1 if PN else 1 - ss(Z['d2'] + .1, Z['d2'] + .35, t))                         # «Que se ría de él»: señala el cañón con el pulgar, sin girarse
        if q > .01:
            c['reach'] = {}; c['pose'] = mixP(P2((40, 230), (220, -120), pL=('bottle', .82), pR=('brocha90', .95)), P2((40, 230), (330, -330), pL=('bottle', .82), pR=('brocha90', .95)), q); c['pose']['R'].update(prop='brocha90', ps=.95); c['pose']['L'].update(prop='bottle', ps=.82); c['look'] = mix([18, -14], [4, 2], ss(0, .5, q)); c['head'] = [0, 4, -5 * q]; c['talk'] = talk(t, 'd2')
    elif t < t1:                                                                       # suelda la lata
        px = 4.55 - .50 * ss(A['e1'] + .1, A['e2'], t); ls = gF(MIT - .3); lanza = ss(A['e1'] + .2, A['e1'] + .5, t)
        c = dict(who='pi', id='pi', foot=[px, PIN[1], PIN[2]], zBias=.1, armK=1.12, punos=1, lean=-6, head=[-6, 6, -5], look=[-20, -8]); so = TL + .22 < t < Z['e2'] + .05
        c['pose'] = P2((200, -100), (60, 200), pL=('soplete90', .8)) if t > TL + .05 else P2((240, -200), (240, -420), pR=None or ('nada', 1)); c['pose']['R'].pop('prop', None)
        if t > TL + .05: c['pose']['L']['pr'] = SOP
        if t > TL + .05: j = .02 * math.sin(t * 31); c['reach'] = {'L': [round(ls[0] + .22 + j, 3), round(ls[1] + .46 + .06 * math.sin(t * 7), 3), .22]}
        elif t > A['e1'] + .45: c['pose'] = poses([(0, P2((60, 200), (250, 120))), (TL - .72, P2((230, -430), (250, -480)), .16), (TL - .1, P2((60, 100), (200, 100)), .15)], t)
        c.update(cara([(0, 'k_chulo'), (TL - .5, 'k_contento'), (TL + .15, 'k_esfuerzo'), (Z['e2'] - .1, 'k_chulo')], t))
        if so:
            for i in range(9):
                h = TL + .24 + i * .16 + .05 * rnd(i, 3)
                if h < Z['e2']: o += chispas(t, h, 16, [ls[0] - .02, ls[1] + .1, .2], 2.6, .11, i * 7)
            fl = .75 + .25 * math.sin(t * 57) * math.sin(t * 33); o += [dict(k='chispa3', p=[ls[0], ls[1] + .1, .24], s=.65 * fl, o=1), dict(k='chispa3', p=[ls[0], ls[1] + .1, .24], s=.28, o=1)]; o += humo(t, TL + .3, [ls[0], ls[1] + .2, .1], 9, 1.3, 'nubeB', .12, .1, .5, .8, o=.6, sd=9, fr=.9)
    elif t < t4:
        zA = -1.9; tj1 = t1 + .30                                                          # baja de las cajas de un salto por detrás, corre, y vuelve
        if t < tj1: z, di = zA, 0
        elif t < t2: z = zA + (Zp - zA) * tz((t - tj1) / (t2 - tj1)); di = -(z - zA)
        elif t < t3: z = Zp; di = Zp - zA
        else: z = Zp + (zA - Zp) * tz((t - t3) / (t4 - t3)); di = z - Zp
        px = 5.25; c = dict(who='pi', id='pi', foot=[px, round(z, 3)])
        if t < tj1: k = cl((t - t1) / .30); c['foot'] = [round(mix(4.05, px, k), 3), round(mix(PIN[1], gy(px, zA), k) + 1.1 * math.sin(PI * k) * (1 - .3 * k), 3), round(mix(PIN[2], zA, k), 3)]
        if t2 <= t < t3:                                                               # cierra un ojo y mide con la brocha
            q = back(cl((t - t2 - .02) / .28), 1.3); c['pose'] = mixP(P2((60, 260), (200, 100), pR=('brocha90', .95)), P2((-40, 300), (130, -330), pR=('brocha90', .95)), q); c['pose']['R'].update(prop='brocha90', ps=.95); c['guino'] = 1 if t > A['e4'] - .02 else 0; c['lean'] = -4 * q; c['head'] = [0, 0, -9 * q]; c['look'] = [0, -6]; c['face'] = 'k_chulo'
            if not c['guino']: c.pop('guino')
        else:
            ade = t >= t3; w = corre(c, di, [0, 1 if ade else -1], .62, .3); c['pose'] = P2((170 + 50 * w, 60 - 60 * w), (170 - 50 * w, 60 + 60 * w), pR=('brocha90', .95)); c['face'] = 'k_chulo'; c['lean'] += 4
            for i in range(5):
                f = i * .07
                if 0 < di - f * 14 - .3: o.append(dict(k='nubeT', p=[px + .15 * (-1) ** i, None, z + (1 if ade else -1) * -(.3 + f * 9)], s=.25 + .1 * i, o=.65 - .12 * i))
    else:                                                                             # toda la noche: pinta a lo largo, y al alba remata
        k = ss(t4 + .1, A['e6'] + .9, t); c = pintor_caja(t, MIT + .75 + 1.1 * k, MIT + 1.35 + 1.1 * k, 2.6, 5, 'R' if PN else None, px=(4.30 + .60 * k) if PN else 4.45 + .45 * k); c.update(cara([(0, 'k_esfuerzo'), (A['e6'], 'k_chulo')], t))
        if t < t4 + .36: x = cl((t - t4) / .34); c['reach'] = {}; c['pose'] = P2((190, -380), (190, -380), pR=('brocha90', .95)); c['foot'] = [round(mix(5.25, 4.30 if PN else 4.45, x), 3), round(mix(gy(5.25, -1.9), PIN[1], x) + 1.0 * math.sin(PI * x), 3), round(mix(-1.9, PIN[2], x), 3)]; c['punos'] = 0; c['zBias'] = .3
        for i in range(7): h = t4 + .5 + i * .42; o += gotas(t, h, gF(MIT + 1.2 + .25 * i), 5, 1.4, 1.8, 1., 70 + i, dr=[.2, 0, .8])
    if 'foot' in c and t < A['f2'] + .4: ca.append(tinta(vivo(c, t, 1), t, .75))
    # ---- vecino: se parte de risa, sacude un bote vacío, y luego se queda dormido
    if t < A['f2'] + .3:
        ts = A['e6'] - .9; r = abs(math.sin(t * 9.5)); s1 = A['c2']
        if t < ts:
            v = dict(who='vb', id='vb', foot=[2.75 if t < A['d2'] else 1.05, 1.85], squash=round(.05 * r, 3), lean=kf([(0, 9), (s1 - .1, -4, .25, 'b'), (Z['c2'], 11, .25, 'b'), (A['e3'], 2, .4)], t), head=[0, 9 * r, 4 * math.sin(t * 6)], legIK={"hip": [0, 14 + 22 * r], "kneeOut": .5}, talk=talk(t, 'c2'))
            sh = 40 * math.sin(t * 24) * (s1 + .5 < t < Z['c2'] + .1)
            v['pose'] = poses([(0, P2((-190, 280), (280, -60), hr='point')), (s1 + .05, P2((-60, 300), (250, -430))), (Z['c2'] + .1, P2((-190, 280), (-190, 290))), (A['e2'] + .2, P2((-190, 280), (280, -60), hr='point'))], t); v.update(cara([(0, 'k_contento'), (s1 + .1, 'k_chulo'), (Z['c2'], 'k_contento'), (TL + .1, 'k_sorpresa'), (TL + .9, 'k_contento')], t)); v['look'] = [14, -8]
            if s1 - .1 < t < Z['c2'] + .6:                                                # el bote boca abajo: cae una sola gota
                hx, hy = 3.42 + sh * .0016, 1.92 + .06 * math.sin(t * 24) * (sh != 0); k = back(cl((t - s1 + .1) / .28), 1.2) if t < Z['c2'] + .15 else 1; y = mix(1.1, hy, k); xx = t - Z['c2'] - .15
                if xx > 0: y -= 4.9 * xx * xx - .5 * xx; hx += .5 * xx
                v['reach'] = {'R': [hx, y + .10, 1.95]} if xx < 0 else {}
                o.append(dict(k='bote3', p=[hx, max(.12, y), 2.0], r=[0, 0, 2.75 + (sh * .004) + min(3, 6 * max(0, xx))], s=1.15)); tg = Z['c2'] - .55
                if t > tg: yg = hy - .15 - 3.2 * (t - tg) ** 2; o += [dict(k='gota3', p=[3.47, yg, 2.02], s=1.3)] if yg > .05 else []
        else:
            q = ss(ts, ts + .35, t); v = dict(who='vb', id='vb', foot=[2.55, 1.95], face='k_contento', legIK={"hip": [0, 150 * q], "L": [-150, -10], "R": [150, -10], "kneeOut": .9}, lean=-7 + 3 * math.sin(t * 2.2), head=[0, 26 + 13 * math.sin(t * 2.2), 13 + 5 * math.sin(t * 1.7)], squash=.05 + .04 * math.sin(t * 2.2), pose=P2((-200, 300), (-200, 310)))
            if A['f1'] + .15 < t: v['head'] = [0, 20 - 24 * ss(A['f1'] + .1, A['f1'] + .3, t), 10 * (1 - ss(A['f1'] + .1, A['f1'] + .3, t))]
        ca.append(tinta(vivo(v, t, 4), t))
        if t < A['e3'] + .2: m = dict(who='me', id='me', foot=[1.65 if t < A['d2'] else .1, 2.0], pose=P2((-150, 260 + 20 * r), (-150, 250 - 20 * r)), lean=-6 + 12 * math.sin(t * 5.1), head=[0, 8 * r, 8 * math.sin(t * 4.3)], squash=.04 * r); m.update(cara([(0, 'k_contento'), (TL + .15, 'k_sorpresa'), (TL + 1.0, 'k_contento')], t)); ca.append(vivo(m, t, 6))
    # ---- el cazador sube a la colina
    T = [F_(u, tl, cb=round(cb, 4)), S_()]
    if t > A['f1'] - .1:                                                               # asoma subiendo por detrás de la loma
        sk = 5.2 * (1 - ss(A['f2'] - .75, A['f2'] - .02, t))
        k = ss(A['f2'] - .2, A['f2'] + 1.15, t); z = -71 + 9 * k; T.append(dict(id='H', p=[0, None if sk <= 0 else round(gy(0, z) - sk, 3), round(z, 3)], ry=-PI / 2, tur=kf([(0, .25), (A['f2'] + 1.1, -.1, .5, 'b')], t), dist=9 * k, el=.02, rz=round(-.16 * sk / 5.2 + .09 * math.sin(PI * ss(.55, 1, k)) * (k < 1) + vib(t, A['f2'] + 1.15, .035, 16, 5), 4), osc=.16 * math.exp(-max(0, t - A['f2'] - 1.15) * 1.6)))
        if A['f2'] - .1 < t < A['f2'] + 1.8: o += [dict(k='nubeT', p=[s * 1.4, None, z - 2.5 - 2 * f], s=.6 + 1.6 * f, o=.6 * (1 - f), h=.3 + f) for s in (-1, 1) for f in ((t * 1.3 + i / 4) % 1 for i in range(4))]
        tp = A['f2'] + .95; up = back(cl((t - tp) / .3), 2.2)
        if t < tp: ca.append(dict(who='hz', id='hz', foot=dict(tq='H', en='torre', p=[-.62, .1, 0]), zBias=.2, face='k_rabia', noCast=True, pose=P2((60, 100), (60, 100))))
        if t > tp: tb = pal('f3', 2) - .1; q = back(cl((t - tb) / .3), 1.3); c = dict(who='hz', id='hz', foot=dict(tq='H', en='torre', p=[-.62, round(.1 + 1.52 * up, 3), 0]), zBias=.12, squash=round(-.06 * math.sin(PI * cl((t - tp) / .3)), 3)); c['pose'] = poses([(0, P2((60, 100), (60, 100))), (tp + .1, P2((220, 160), (220, 160))), (tb - .15, P2((-40, 330), (-40, 330)), .15), (tb, P2((-70, -262), (-70, -262)), .28)], t); c['bino'] = [0, round(560 * (1 - q), 1), 0] if t > tb - .02 else None; c.update(cara([(0, 'k_rabia'), (tb + .3, 'k_chulo')], t)); ca.append(vivo(c, t, 2, .7))
        za = HZ + 2.6 - 4.5 * (1 - k); a = dict(who='ay', id='ay', foot=[-2.5, za] if sk <= 0 else [-2.5, round(gy(-2.5, za) - sk, 3), za], pose=P2((40, 300), (260, -200), hr='point'), face='k_contento'); a.update(face='k_contento'); ca.append(vivo(a, t, 7))
    k = cl((t - TV1 + .22) / .22)
    if k > 0: fx += [dict(t='foco', b=round(26 * k * k, 2)), dict(t='prism', r=round(1500 - (1500 - RP) * ss(0, 1, k), 1), cy=880)]
    return dict(p=p, l=l, fov=fov, mood=noche(t), tanks=T, obj3=o, chars=ca, fx=fx, farol=ss(A['e5'] + .3, Z['e5'], t) * (1 - ss(A['f1'] - .3, A['f1'] + .3, t)), farolOn=t > A['e4'], cajasFuera=t > A['f2'] + 1.0)
# ================= D · PRISMÁTICOS (buscando) → «¡Escóndelo!» =================
RP = 455                                                                               # radio de los prismáticos
RG = 830
OJ = (0, 1.38, -60.0)                                                                 # ojo del cazador
TG = A['g1'] + .12                                                                    # sale de los prismáticos hacia el campamento
KD = [(TV1, OJ, (-22, 1.0, 0), 11), (TV1 + .35, OJ, (-10.4, 1.55, 0), 11), (TG - .25, OJ, (-7.6, 1.5, 0), 11.5), (TG + .12, OJ, (.8, 1.9, 0), 12), (TG + .62, (2.6, 1.6, -22), (2.6, 1.7, 0), 30), (TG + .98, (2.0, 1.9, -12.2), (1.75, 1.95, 0), 52), (A['g2'] + .2, (1.9, 1.95, -11.9), (1.75, 2.0, 0), 51), (A['g2'] + .55, (1.85, 1.95, -11.4), (1.75, 2.05, 0), 50), (A['g3'] + .20, (.5, 2.5, -6.6), (.25, 2.45, 0), 46), (A['g3'] + .55, (.45, 2.5, -6.2), (.2, 2.55, 0), 46), (A['g3'] + 1.25, (2.5, 1.4, -12.4), (2.1, 2.5, 0), 52), (Z['g3'] + .1, (2.7, 1.25, -12.8), (2.2, 2.6, 0), 52), (CUT1 + .1, (2.7, 1.25, -12.8), (2.2, 2.6, 0), 52)]
def elD(t): return kf([(0, 0), (A['g2'] + .30, -.035, .16, 'b'), (A['g3'] - .1, 0, .2), (pal('g3', 2) - .05, .16, .45, 'b'), (pal('g3', 4) - .05, .235, .35, 'b')], t) + .012 * vib(t, A['g2'] + .3, 1, 22, 3)
TSU = pal('g3', 4) + .25                                                               # el vecino se suelta
def D_esconde(t):
    p, l, fov = camara(KD, t); o = []; ca = []; fx = []; el = elD(t)
    c = dict(who='pi', id='pi', foot=dict(tq='F', en='torre', p=[-.35, 1.80, 0]), zBias=.5, pose=P2((-250, 190), (-250, 170))); c.update(cara([(0, 'k_chulo'), (pal('g3', 4), 'k_contento'), (Z['g3'] + .3, 'k_chulo')], t)); c['look'] = kf([(0, [0, 0]), (A['g2'] + .1, [-16, 6], .15), (A['g3'] + .3, [0, -6], .2)], t); c['head'] = [0, 0, kf([(0, 0), (A['g2'] + .1, -6, .2, 'b'), (A['g3'], 3, .3, 'b')], t)]; ca.append(vivo(c, t, 1))
    ts = A['g2'] + .22; gx = 2.80                                                             # se cuelga del cañón para bajarlo… y sube con él
    v = dict(who='vb', id='vb'); g = gF(gx, el)
    if t < ts:
        x = cl((t - (TG + .3)) / (ts - TG - .3)); xx = 1.2 + (g[0] - 1.2) * ss(.45, 1, x); d = max(0, xx - 1.2); v.update(foot=[round(xx, 3), round(-1.95 + 1.53 * ss(2.1, g[0], xx), 3)]); v.update(cara([(0, 'k_contento'), (TG + .75, 'k_sorpresa'), (ts - .1, 'k_rabia')], t))
        if d > .02: w = corre(v, d, [1, 0], .42, .24); v['pose'] = P2((250 + 30 * w, -330), (250 - 30 * w, -330), 'open', 'open'); v['pose'] = P2((250 + 30 * w, -330), (250 - 30 * w, -330))
        else: v['pose'] = poses([(0, P2((-190, 280), (-190, 290))), (TG + .75, P2((150, 260), (240, -420), hr='point'))], t); r = abs(math.sin(t * 9.5)) * (t < TG + .75); v['head'] = [0, 9 * r, 0]; v['squash'] = .05 * r - .07 * bota(t, TG + .76, 1, .25)
    elif t < TSU:
        s = ss(ts, ts + .14, t); sw = .10 * math.sin((t - ts) * 5.2) * math.exp(-(t - ts) * .35); y = mix(0, max(.04, g[1] - 1.93), s); v.update(foot=[round(g[0] + sw * .5, 3), round(y, 3), -.42], rot=round(sw * 60, 1), noCast=False, armK=1.02, pose=P2((90, -520), (90, -520))); v['reach'] = {'L': [gF(gx + .24, el)[0], gF(gx + .24, el)[1] - .02, -.18], 'R': [gF(gx - .24, el)[0], gF(gx - .24, el)[1] - .02, -.18]}
        w = math.sin(t * 13); v['legIK'] = {"hip": [0, 0], "L": [-70 - 50 * w, -60 - 50 * abs(w)], "R": [70 - 50 * w, -60 - 50 * abs(math.cos(t * 13))], "kneeOut": .6}; v.update(cara([(0, 'k_rabia'), (pal('g3', 2) + .1, 'k_sorpresa')], t)); v['talk'] = talk(t, 'g2'); v['look'] = [0, -10]; v['punos'] = 1
        v['air'] = 0; v['shOp'] = .25
    else:
        x = t - TSU; y0 = max(.04, gF(gx, elD(TSU))[1] - 1.93); y = max(0, y0 - 4.9 * x * x); td = TSU + math.sqrt(y0 / 4.9); q = math.exp(-(t - td) * 6) if t > td else 0
        v.update(foot=[round(gF(gx, elD(TSU))[0], 3), -.7], air=round(y, 3), squash=round(.22 * q, 3), pose=poses([(TSU, P2((200, -420), (200, -420))), (td, P2((230, 60), (230, 60)), .12), (td + .3, P2((-150, -330), (-150, -330)))], t), face='k_sorpresa', legIK={"hip": [0, 60 * q], "kneeOut": .6}); o += humo(t, td, [v['foot'][0], .1, -.7], 9, .6, 'nubeT', .7, .2, .6, .2, sd=8)
    ca.append(vivo(v, t, 4, .6))
    if t < TG + .4 or 1: ca.append(vivo(dict(who='me', id='me', foot=[-6.5, -2.6] if t < TG + .5 else [-3.4, -2.9], face='k_contento' if t < TG + .5 else 'k_sorpresa', pose=P2((-150, 260), (-150, 250)) if t < TG + .5 else P2((-110, -300), (-110, -300)), lean=8 * math.sin(t * 5)), t, 6))
    k = ss(TG + .1, TG + .45, t)
    if k < 1: fx += [dict(t='foco', b=round(26 * (1 - ss(TV1, TV1 + .45, t)) + 7 * abs(math.sin((t - TV1) * 6)) * (TV1 + .5 < t < TV1 + .8), 2)), dict(t='prism', r=round(RP + (720 - RP) * ss(TV1 + .5, TV1 + 1.0, t) + 1300 * k ** 1.5, 1), cy=880)]
    H = [] if p[2] < -55 else [dict(id='H', p=[0, HY, HZ], ry=-PI / 2)]
    return dict(p=p, l=l, fov=fov, mood='alba90', tanks=[F_(1, 1, el=round(el, 4)), S_()] + H, obj3=o, chars=ca, fx=fx)
# ================= E · LA COCINA: el vaso de leche =================
KE = [(CUT1, (KX - 1.5, 1.75, 4.0), (KX - 1.35, 1.5, 0), 46), (A['h2'] + .5, (KX - .85, 1.7, 3.8), (KX - .75, 1.5, 0), 46), (pal('h2', 7) + .1, (KX + .9, 1.62, 3.5), (KX + 1.05, 1.45, 0), 45), (Z['h2'], (KX + 1.2, 1.6, 3.4), (KX + 1.2, 1.45, 0), 45), (A['h3'] + .6, (KX + .75, 1.75, 5.7), (KX + .8, 1.5, 0), 47), (Z['h3'] + .1, (KX + .45, 1.85, 6.9), (KX + .5, 1.55, 0), 48), (CUT2 + .2, (KX + .43, 1.85, 7.0), (KX + .48, 1.55, 0), 48)]
def vasoX(t): return kf([(0, -1.55), (pal('h2', 1) - .1, -.75, .3, 'b'), (pal('h2', 5) - .1, 1.05, .62, 's')], t)
def borE(t): return ss(pal('h2', 7), Z['h2'] + .1, t) * .55 + .45 * ss(A['h3'], A['h3'] + .75, t)
def E_cocina(t):
    p, l, fov = camara(KE, t); x = vasoX(t); vx = (vasoX(t + .02) - vasoX(t - .02)) / .04; o = []; b = borE(t); ap = back(cl((t - CUT1 - .02) / .3), 1.7)
    o.append(dict(k='vaso3', p=[KX + x, 1.08 + (1 - ap) * 1.1 * (t < CUT1 + .3), .42], r=[0, 0, round(-.06 * vx + vib(t, pal('h2', 5) + .52, .10, 24, 5), 3)], b=round(b, 3), s=1.25)); o += gotas(t, pal('h2', 5) + .5, [KX + 1.1, 1.62, .42], 6, .5, 1.9, .55, 3, 1.08, dr=[.7, 0, 0])
    c = dict(who='pi', id='pi', foot=[KX + kf([(0, -1.35), (pal('h2', 5) - .15, -.45, .6, 's')], t), 0, -.62], zBias=.3); emp = pal('h2', 1) - .15 < t < pal('h2', 5) + .3
    c['pose'] = poses([(0, P2((-200, 200), (260, -330), hr='point')), (pal('h2', 1) - .2, P2((-60, 260), (260, 60))), (pal('h2', 5) + .35, P2((-220, 190), (-220, 170)))], t)
    if emp: c['reach'] = {'R': [KX + min(x - .24, .62), 1.34, .40]}
    c.update(cara([(0, 'k_contento'), (A['h2'], 'k_chulo'), (A['h3'], 'k_contento')], t)); c['look'] = [18, 14]; c['lean'] = 5 if emp else 0; c['guino'] = 1 if pal('h3', 2) + .1 < t < pal('h3', 2) + .75 else 0
    if not c['guino']: c.pop('guino')
    # el vecino estira la mano, palpa la mesa… y no lo encuentra
    q = A['h3'] - .5; vx0 = KX + 2.35; v = dict(who='vb', id='vb', foot=[vx0 - .25 * ss(q, q + .5, t), 0, -.62], zBias=.3); w = math.sin(t * 7.5)
    v['pose'] = poses([(0, P2((60, 240), (-150, 260))), (pal('h2', 5) + .2, P2((-60, 100), (120, 200))), (q, P2((260, 120), (160, 160))), (pal('h3', 2) + .15, P2((190, -330), (190, -330)))], t)
    if q + .1 < t < pal('h3', 2) + .12: v['reach'] = {'L': [KX + 1.45 + .42 * w, 1.17 + .05 * abs(math.cos(t * 7.5)), .5], 'R': [KX + 2.1 + .16 * math.sin(t * 6.1 + 1), 1.17 + .05 * abs(math.sin(t * 6)), .5]}; v['lean'] = -7 - 3 * w; v['head'] = [0, 26, -6 * w]
    v.update(cara([(0, 'k_chulo'), (pal('h2', 7), 'k_contento'), (q + .1, 'k_sorpresa')], t)); v['look'] = [-18, 16]
    c['cieloCara'] = v['cieloCara'] = False                                               # dentro de casa no hay luz de cielo en la cara
    return dict(p=p, l=l, fov=fov, mood='cocina90', tanks=[], obj3=o, chars=[vivo(c, t, 1), vivo(v, t, 4)], fx=[])
# ================= F · EL MOMENTO ESTRELLA: el cañón se acorta delante de tus ojos =================
EL = .10
KF = [(CUT2, OJ, (3.6, 2.0, 0), 15.5), (A['i1'] + .5, OJ, (2.8, 2.05, 0), 13.6), (A['i1'] + 1.5, OJ, (3.3, 2.25, 0), 11.2), (Z['i1'], OJ, (3.3, 2.35, 0), 9.4), (pal('i2', 1) + .1, OJ, (3.1, 2.38, 0), 7.0), (pal('i2', 3) + .15, OJ, (3.0, 2.34, 0), 6.2), (Z['i2'] + .15, OJ, (2.7, 2.25, 0), 9.0), (pal('i3', 5), OJ, (1.5, 2.0, 0), 13.5), (Z['i3'] + .1, OJ, (-.9, 1.9, 0), 16.5), (A['j1'] + .3, OJ, (-.9, 1.9, 0), 16.5)]
def borF(t): return round(cl((t - pal('i1', 4) + .05) / (Z['i1'] - pal('i1', 4) - .15)), 4)
def pul(t): return [.018 * N(t * 1.5, 1), .014 * N(t * 1.3, 4), 0]
def F_prism(t):
    p, l, fov = camara(KF, t); s = fov / 13; l = add(l, [.55 * s * N(t * 1.7, 2), .38 * s * N(t * 1.5, 7), 0]); k = borF(t); fx = []
    c = dict(who='pi', id='pi', foot=dict(tq='F', en='torre', p=[-.35, 1.80, 0]), zBias=.5, pose=P2((-250, 190), (-250, 170))); c.update(cara([(0, 'k_chulo'), (pal('i2', 0), 'k_contento'), (pal('i3', 0), 'k_chulo')], t)); c['look'] = [-10, 0]
    b = 22 * (1 - ss(CUT2 + .05, CUT2 + .55, t)) + 6 * math.sin(PI * cl((t - A['i1'] - .5) / .35))
    fx += [dict(t='foco', b=round(b, 2)), dict(t='prism', r=round(RP + 40 * (1 - back(cl((t - CUT2) / .3))) + (RG - RP) * ss(CUT2 + .40, CUT2 + 1.15, t) + 14 * N(t * .9, 5) * (t > CUT2 + 1.15), 1), cy=880)]
    v = dict(who='vb', id='vb', foot=[-6.1, -2.3], face='k_sorpresa', pose=P2((-110, -300), (-110, -300)), lean=4 * math.sin(t * 5)); m = dict(who='me', id='me', foot=[-7.4, -2.5], face='k_sorpresa', pose=P2((200, -300), (200, -300)), lean=5 * math.sin(t * 4))
    return dict(p=list(OJ), l=l, fov=fov, mood='alba90', tanks=[F_(1, 1, el=round(EL + .022 * math.sin(t * 2.1) + .012 * math.sin(t * 3.7), 4), k=k), S_(tur=.0)], obj3=[], chars=[vivo(c, t, 1), vivo(v, t, 4), vivo(m, t, 6)], fx=fx)
# ================= G · «Ese no me hace ni cosquillas» · apunta al vecino =================
TW = Z['i3'] + .08; TWf = TW + .34                                                      # se da la vuelta (barrido) y sale delante del cazador
TV2 = A['j3'] + .28; TV3 = TV2 + .46                                                    # «y apunta al vecino»: la cámara se da la vuelta y vuela hacia él
KG = [(TWf, (-.9, 1.1, -55.6), (0, 1.0, -62), 40), (A['j2'] - .1, (-.7, 1.25, -56.6), (0, 1.15, -62), 38), (Z['j2'], (-1.0, 1.0, -56.0), (0, 1.0, -62), 41), (TV2, (-1.2, .95, -55.2), (0, .9, -62), 43), (TV2 + .3, (-1.2, .95, -55.0), (0, .9, -62), 43)]
KG2 = [(TV3 - .3, (-1.6, 1.3, -52.5), (-9.0, 1.3, 0), 30), (TV3, (-1.9, 1.35, -50.0), (-9.0, 1.3, 0), 28), (Z['j3'] - .02, (-3.6, 1.45, -40), (-9.0, 1.45, 0), 24), (Z['j3'] + .28, (-8.7, 1.6, -13.4), (-9.0, 1.8, 0), 40), (Z['j3'] + .6, (-8.6, 1.6, -13.0), (-9.0, 1.8, 0), 40)]
turH = lambda t: kf([(0, -.10), (A['j3'] + .02, .16, .28, 's'), (A['j3'] + .32, -.146, .55, 'b')], t)
def G_cazador(t):
    fx = []; o = []
    if t < TWf:                                                                          # barrido: gira 180° sobre sí mismo mientras sale hacia delante
        u = ss(TW, TWf, t); a = PI * u; q = mix(list(OJ), list(KG[0][1]), u); l0 = [math.sin(a + 0) * 10, .9 + .1 * u, -math.cos(a) * -10]; p = q; l = [q[0] + 10 * math.sin(a), q[1] - .1, q[2] + 10 * math.cos(a)]; fov = mix(15, 40, u); fx.append(dict(t='barrido', dx=round(900 * math.sin(PI * u), 1)))
        if u < .30: fx.append(dict(t='prism', r=round(RG + 2400 * u, 1), cy=880))
    elif t < TV2: p, l, fov = camara(KG, t)
    elif t < TV3:
        u = ss(TV2, TV3, t); a0, b0, f0 = camara(KG, t); a1, b1, f1 = camara(KG2, t); ang = lambda P, L: math.atan2(L[0] - P[0], L[2] - P[2]); g0 = ang(a0, b0) % (2 * PI); g1 = ang(a1, b1) % (2 * PI); g1 += 2 * PI if g1 < g0 - PI else 0
        g = g0 + ((g1 - g0) if abs(g1 - g0) <= PI else (g1 - g0 - 2 * PI)) * u; p = mix(a0, a1, u); l = [p[0] + 12 * math.sin(g), p[1] + .1 * (1 - u), p[2] + 12 * math.cos(g)]; fov = mix(f0, f1, u)
    else: p, l, fov = camara(KG2, t)
    r = abs(math.sin(t * 10)); tj = A['j2']; c = dict(who='hz', id='hz', foot=dict(tq='H', en='torre', p=[-.62, 1.62, 0]), zBias=.12); q = back(cl((t - TWf - .05) / .3), 1.3); c['bino'] = [0, round(470 * q, 1), round(-8 * q, 1)] if t < A['j3'] - .1 else None
    c['pose'] = poses([(0, P2((-70, -262), (-70, -262))), (TWf + .05, P2((-60, 260), (-60, 260))), (tj + .15, P2((-60, 260), (270, -320), hr='point')), (tj + .75, P2((-60, 260), (200, -160))), (A['j3'] - .02, P2((40, 260), (400, -190), hr='point'))], t); c.update(cara([(0, 'k_contento'), (tj + .05, 'k_chulo'), (Z['j2'] - .4, 'k_contento'), (A['j3'], 'k_rabia')], t)); c['talk'] = talk(t, 'j2')
    rr = r * (t < tj or Z['j2'] - .3 < t < A['j3']); c['head'] = [0, 10 * rr, -7 * rr + 6 * math.sin(t * 3)]; c['squash'] = .05 * rr; c['lean'] = -5 * rr; ca = []
    if t > TW + .1 and t < TV3: ca.append(vivo(c, t, 2)); a = dict(who='ay', id='ay', foot=[-2.7, HZ + 3.0], face='k_contento', pose=P2((-190, 270 + 20 * r), (-190, 260 - 20 * r)), head=[0, 14 * r, 6 * math.sin(t * 5)], squash=.07 * r, lean=6 * math.sin(t * 4)); a.update(cara([(0, 'k_contento'), (A['j3'] + .1, 'k_chulo')], t)); ca.append(vivo(a, t, 7))
    s = t > A['j3'] + .5; w = math.sin(t * 11); v = dict(who='vb', id='vb', foot=[-8.3, -6.7], face='k_sorpresa', pose=P2((230 + 40 * w, -430), (230 - 40 * w, -430)), lean=6 * w, head=[0, 8 * abs(w), 6 * w], air=round(.10 * abs(math.sin(t * 9)), 3)); m = dict(who='me', id='me', foot=dict(tq='S', en='torre', p=[-.35, 1.72, 0]), zBias=.5, face='k_sorpresa', pose=P2((200, -470 + 50 * w), (200, -470 - 50 * w)), lean=5 * w)
    if t < TWf: q_ = dict(who='pi', id='pi', foot=dict(tq='F', en='torre', p=[-.35, 1.80, 0]), zBias=.5, pose=P2((-250, 190), (-250, 170)), face='k_chulo'); ca.append(vivo(q_, t, 1))
    if t > TV2 or t < TW + .2: ca += [vivo(v, t, 4), vivo(m, t, 6)]
    T = [F_(1, 1, el=EL, k=1 if t < A['j3'] + .5 else round(1 - ss(Z['j3'] - .4, Z['j3'], t), 3)), S_()] + ([dict(id='H', p=[0, HY, HZ], ry=-PI / 2, tur=round(turH(t), 4), el=.05 * ss(A['j3'] + .3, A['j3'] + .8, t), osc=.05 * r + .2 * math.exp(-abs(t - A['j3'] - .3) * 4))] if not (t < TWf and p[2] < -59.2) else [])
    return dict(p=p, l=l, fov=fov, mood='alba90', tanks=T, obj3=o, chars=ca, fx=fx)
# ================= H · GIRA DESPACIO… ¡BUM! · EL PROYECTIL =================
TB = A['k2']; TJ = TB + .42; TX = TJ + 1.12; TL0 = A['l1'] + .85                                               # ¡BUM! · la cámara monta en el proyectil · impacto
KH = [(Z['j3'] + .28, (-8.7, 1.6, -13.4), (-9.0, 1.8, 0), 40), (A['k1'] + .45, (1.6, 1.4, -13.0), (1.2, 2.2, 0), 42), (A['k1'] + 1.3, (3.2, 1.35, -12.2), (1.55, 2.3, -.6), 45), (Z['k1'] - .1, (2.9, 1.55, -11.2), (.7, 2.25, -3), 45), (TB - .15, (1.9, 1.95, -10.4), (.35, 2.35, -4), 47), (TB + .10, (2.3, 1.95, -11.0), (.3, 2.4, -4), 49), (TJ, (2.2, 1.9, -11.4), (.3, 2.35, -5), 49)]
def turF(t): return PI / 2 * ss(0, 1, cl((t - A['k1'] - .55) / (Z['k1'] + .25 - A['k1'] - .55)))
def elF(t): return EL - (EL + .032) * ss(Z['k1'] - .5, Z['k1'] + .4, t)
P0 = [0, 2.0, -6.5]; P1 = [0, .15, -58.4]
def proy(t):                                                                             # avance del proyectil: sale rápido, cámara lenta, y acelera
    u = cl((t - TB) / (TX - TB)); return kf([(TB, 0), (TB + .02, .10, .40, 's'), (TJ + .05, .55, .72, 's'), (TJ + .72, 1., TX - TJ - .72, 'a')], t)
def H_bum(t):
    x = t - TB; o = []; fx = []; ca = []; tur = turF(t); el = elF(t); mz = gF(LF + .1, el, tur); s = proy(t); pr = mix(P0, P1, s); pr[1] += .9 * math.sin(PI * s)
    if t < TJ: p, l, fov = camara(KH, t); p = add(p, [vib(t, TB, .10, 47, 7), vib(t, TB, .13, 39, 6), 0])
    else:                                                                                # viaja con el proyectil: de delante a detrás, y al final se para y ve el impacto
        u = cl((t - TJ) / (TX - TJ)); a = kf([(TJ, .35), (TJ + .01, 2.86, .78, 's')], t); r = 1.9 + .3 * math.sin(PI * u); q = [pr[0] + r * math.sin(a) * .85, pr[1] + .30 + .35 * u, pr[2] - r * math.cos(a) * 1.15]; k0 = ss(TJ, TJ + .32, t); p = mix(KH[-1][1], q, k0); l = mix(KH[-1][2], add(pr, [.10 * u, -.02, -.2 - 1.3 * u]), k0); fov = mix(49, 46, k0)
        ps = [2.6, 1.9, -47.5]; ls = [0, .6, -61]
        if t > TX - .30: k1 = ss(TX - .30, TX + .12, t); kx = ss(TX - .10, TX + .16, t); p = [mix(p[0], ps[0], kx), mix(p[1], ps[1], k1), mix(p[2], ps[2], k1)]; l = mix(l, mix(pr, ls, ss(TX - .12, TX + .10, t)), k1); p[2] = max(p[2], pr[2] + 2.3) if t < TX else p[2]   # el proyectil no se pierde: la cámara va detrás y lo ve dar
        if t > TX: y = t - TX; p = add(p, [vib(t, TX, .12, 43, 5) + .5 * y, vib(t, TX, .16, 37, 5) + .15 * y, -.9 * y]); l = add(l, [0, 1.5 * ss(.1, .7, y) - 1.9 * ss(1.1, 1.75, y), 0])
    # la pintura salta: la funda blanca desaparece y el cañón vuelve a ser largo y verde
    if 0 <= x:
        ret = .75 * math.exp(-x * 4.2) * (1 - math.exp(-x * 70)); D = [-math.cos(0) * 0, math.sin(el), -1]
        if x < .16: o.append(dict(k='llam3', p=mz, d=D, s=round(1.5 * (1 - .3 * x / .16), 3), sd=x * 50))
        for i in range(4):
            y = x - .02 * i
            if 0 < y < .75: o.append(dict(k='aroB3', p=gF(MIT + .35 + i * .72, el, tur), d=D, r=round(.14 + 1.9 * (1 - math.exp(-y * 4.5)), 3), g=round(.9 * (1 - y / .8), 3), o=round(1 - (y / .75) ** 2, 3)))
        for i in range(6): g = gF(MIT + .2 + i * .5, el, tur); o += humo(t, TB + .01, g, 4, .8, 'nubeB', 1.1, .16, .5, .3, o=.95, sd=20 + i) + trozos(t, TB, g, 6, 'gota3', 4.2, 3.2, 1.3, 60 + i, 1.2, 9.8, .02)
        o += humo(t, TB, add(mz, [0, 0, -.5]), 13, 1.0, 'nubeB', 1.0, .35, 1.0, .9, v=(1.3, .5, -1.2), sd=33) + humo(t, TB, [0, .95, -3], 16, 1.2, 'nubeT', 4.2, .4, 1.3, .5, o=.8, sd=44)
    else: ret = 0
    u = 1 if x < .02 else 0; T = [F_(u, 1, el=round(el, 4), tur=round(tur, 4), ret=round(ret, 3), seca=1, k=0, p_=0)]
    T[0]['rx'] = round(.05 * math.exp(-x * 4) * math.sin(x * 15) if x > 0 else 0, 4); T[0]['p'] = [0, 0, round(.22 * math.exp(-x * 3.5) * (1 - math.exp(-x * 40)) if x > 0 else 0, 3)]; T.append(S_())
    y = t - TX
    if p[2] < -12 or t > TJ:
        H = dict(id='H', p=[0, HY, HZ], ry=-PI / 2, tur=-.146, el=.05); T.append(H)
        if y >= 0: H.update(tizne=round(ss(.0, .12, y), 2), sinTrofeos=1 if y > .05 else 0, vuela=[round(-.5 * y, 3), round(11.5 * y - 5.2 * y * y, 3), round(-1.6 * y, 3), round(1.7 * y, 3), round(3.4 * y, 3), round(2.2 * y, 3)] if y < 2.1 else [-1, -30, 0, 0, 0, 0], rz=round(vib(t, TX, .06, 14, 4), 4))
        if y >= 0: o += humo(t, TX + .5, [0, HY + 1.9, HZ], 34, 3.0, 'nubeN', .9, .5, 2.4, 5.2, o=.9, sd=130, fr=7.0)
        if y >= 0: o += explosion(t, TX, [0, HY + 1.9, HZ + 1.0], 1.75, 90, 3.4) + trozos(t, TX, [0, HY + 1.6, HZ + 3], 12, 'punta3', 5.5, 9.5, 1.1, 77, 2.4)
    # gente
    if t < TJ + .62:
        c = dict(who='pi', id='pi', foot=dict(tq='F', en='torre', p=[-.35, 1.80, 0]), zBias=.5); c['pose'] = poses([(0, P2((-250, 190), (-250, 170))), (Z['k1'] - .3, P2((60, 160), (300, -420), hr='point')), (TB - .03, P2((60, 160), (380, -60), hr='point'), .1), (TB + .1, P2((-90, -330), (-90, -330)))], t); c.update(cara([(0, 'k_chulo'), (TB - .05, 'k_rabia'), (TB + .15, 'k_contento')], t)); c['lean'] = -9 * math.exp(-x * 4) if x > 0 else 0; ca.append(vivo(c, t, 1))
        v = dict(who='vb', id='vb', foot=[-3.6, -2.6] if t > A['k1'] + .4 else [-8.3, -6.7], face='k_sorpresa'); w = math.sin(t * 11); v['pose'] = poses([(0, P2((230 + 40 * w, -430), (230 - 40 * w, -430))), (A['k1'] + .3, P2((-110, -330), (-110, -330)))], t); v['legIK'] = {"hip": [0, 90 * ss(A['k1'] + .3, A['k1'] + .6, t)], "kneeOut": .7}; v['lean'] = 5 * math.sin(t * 8)
        if x > 0: v['foot'] = [-3.6 - .8 * ss(0, .4, x), -2.6]; v['lean'] = -16 * math.exp(-x * 3)
        ca.append(vivo(v, t, 4)); m = dict(who='me', id='me', foot=dict(tq='S', en='torre', p=[-.35, 1.72, 0]), zBias=.5, face='k_sorpresa', pose=P2((-90, -330), (-90, -330)), lean=5 * w); ca.append(vivo(m, t, 6))
    if t > TJ and y < .02:
        h = dict(who='hz', id='hz', foot=dict(tq='H', en='torre', p=[-.62, 1.62, 0]), zBias=.12, face='k_sorpresa', pose=P2((230, -430), (230, -430))); h.update(cara([(0, 'k_contento'), (TJ + .55, 'k_sorpresa')], t)); h['pose'] = poses([(0, P2((-60, 260), (270, -320), hr='point')), (TJ + .6, P2((230, -430), (230, -430)))], t); ca.append(vivo(h, t, 2)); ca.append(vivo(dict(who='ay', id='ay', foot=[-2.7, HZ + 3.0], face='k_sorpresa', pose=P2((230, -430), (230, -430))), t, 7))
    if y >= .02:                                                                         # salen volando enteros, chamuscados, moviendo los brazos
        for w_, vx, vy, sp, x0 in (('hz', 1.5, 11.5, 330, 0), ('ay', -2.4, 9.0, -420, -2.7)):
            yy = HY + (1.62 if w_ == 'hz' else .05) + vy * y - 4.9 * y * y
            if y < 2.2 and yy > HY - 1: w = math.sin(t * 17); ca.append(dict(who=w_, id=w_, foot=[round(x0 + vx * y, 3), round(yy, 3), round(HZ + (-.62 + 3.4 * y if w_ == 'hz' else 3.0 + .8 * y), 3)], rot=round(sp * y, 1), pivot=[595, 1300], noCast=True, noHat=1 if w_ == 'hz' else 0, zBias=3, face='k_sorpresa', pose=P2((300, -300 + 160 * w), (300, -300 - 160 * w)), legIK={"hip": [0, 0], "L": [-120 - 60 * w, -40], "R": [120 - 60 * w, -40], "kneeOut": .7}))
        ca.append(gorra(t))
    if TB + .03 < t < TX: # proyectil y estela
        o.append(dict(k='proy3', p=[round(q, 4) for q in pr], d=[0, -.03, -1], spin=round(t * 13, 3), s=1.7)); z0 = pr[2]
        for i in range(9):
            f = i / 9; o.append(dict(k='nubeB', p=[pr[0] + .10 * math.sin(i * 2.3 + t * 5), pr[1] + .03 * math.sin(i * 1.7), z0 + .75 + i * .62], s=round(.16 + .42 * f, 3), o=round(.85 * (1 - f), 3)))
        if t > TJ:
            for i in range(3): f = ((t - TJ) * 1.5 + i / 3) % 1; o.append(dict(k='aroB3', p=[pr[0], pr[1], z0 - .15 + 3.4 * f], d=[0, 0, -1], r=round(.16 + .75 * f, 3), g=.35, o=round(.75 * (1 - f), 3)))
    if 0 <= x < .067: fx.append(dict(t='flash', a=round(.85 - 8 * x, 2)))
    if 0 <= y < .067: fx.append(dict(t='flashC', a=round(.8 - 8 * y, 2)))
    fl = 90 * math.exp(-x * 20) if x > 0 else 0
    return dict(p=p, l=l, fov=fov, mood='alba90', tanks=T, obj3=o, chars=[c for c in ca if c], fx=fx, flash=round(fl if y < 0 else 120 * math.exp(-y * 9), 2), flashP=mz if y < 0 else [0, 2, -58])
# la gorra: sale disparada hacia arriba y baja planeando como una hoja hasta posarse
TGO = pal('l2', 3) + .10; GF = [.35, HY - .09, HZ + 6.2]
def gorra(t):
    y = t - TX; q = cl(y / (TGO - TX)); up = 6.2 * math.sin(PI * min(1, y / 1.9) ** .8) if y < 1.9 else 0
    if t < TL0: yy = HY + 3 + 9.5 * y - 3.6 * y * y; return dict(who='hz', hatOf='hz', id='gor', face='k_chulo', foot=[round(.3 + .4 * y, 3), round(max(yy, 4.5), 3), HZ + 3 + 1.4 * y], rot=round(300 * y, 1), zBias=3)
    k = cl((t - TL0) / (TGO - TL0)); osc = (1 - k) ** .6; x = GF[0] + 1.15 * osc * math.sin(k * 11); yh = GF[1] + 6.0 * (1 - k) ** 1.5 + .25 * osc * abs(math.cos(k * 11)); r = 24 * osc * math.cos(k * 11)
    if k >= 1: r = vib(t, TGO, 13, 17, 5); yh = GF[1] + bota(t, TGO, .10, .16)
    return dict(who='hz', hatOf='hz', id='gor', face='k_chulo', foot=[round(x, 3), round(yh, 3), GF[2]], rot=round(r, 2), pivot=[590, 640], zBias=.6)
KL = [(TL0, (2.0, 1.0, -48.6), (.2, .9, -60), 44), (TL0 + .7, (1.5, .1, -50.4), (.25, .1, -58), 42), (TGO, (1.0, -1.05, -52.6), (.30, -1.95, -57), 40), (Z['l2'] + .3, (.8, -1.35, -53.0), (.32, -2.05, -57), 38), (SW[2] + .2, (.8, -1.38, -53.1), (.32, -2.05, -57), 38)]
_FH = []
def FINH():
    if not _FH: s = H_bum(TL0 - .001); _FH.append((s['p'], s['l'], s['fov']))
    return _FH[0]
def L_gorra(t):
    p, l, fov = camara(KL, t); y = t - TX; k0 = ss(TL0, TL0 + .70, t); e = FINH(); p = mix(add(e[0], [.5 * (t - TL0), 0, -.9 * (t - TL0)]), p, k0); l = mix(e[1], l, k0); fov = mix(e[2], fov, k0); o = explosion(t, TX, [0, HY + 1.9, HZ + 1.0], 1.75, 90, 3.4)
    H = dict(id='H', p=[0, HY, HZ], ry=-PI / 2, tizne=1, sinTrofeos=1, vuela=[-1, -30, 0, 0, 0, 0], rz=-.05); o += humo(t, TX + .5, [0, HY + 1.9, HZ], 34, 3.0, 'nubeN', .9, .5, 2.4, 5.2, o=.9, sd=130, fr=7.0)
    for i in range(6): f = (t * .8 + i / 6) % 1; o.append(dict(k=('nubeF', 'nubeR')[i % 2], p=[.5 * math.sin(i * 2.1), HY + 1.75 + .9 * f, HZ + .4 * math.cos(i)], s=round(.6 * (1 - f) + .1, 3), o=.95))
    for i in range(9): a = i * .74 + .5; r = 3.0 + 2.6 * rnd(i, 4); xx = math.cos(a) * r; o.append(dict(k='punta3' if i % 2 else 'trozo3', p=[round(xx + (1.4 if abs(xx) < 1.2 else 0), 3), HY + .1, round(HZ + 5.2 + math.sin(a) * r * .5, 3)], r=[1.5, i, .2], s=1.1))
    o += humo(t, TGO, [GF[0], HY + .1, GF[2]], 10, .7, 'nubeT', .8, .15, .5, .25, o=.8, sd=150)
    q = gorra(t)['foot']; hh = max(0, q[1] - GF[1]); o.append(dict(k='somb3', p=[round(q[0] + .25 * hh, 3), round(HY + .035, 3), GF[2] + .02], s=round(.62 + .16 * hh, 3), o=round(.45 / (1 + .8 * hh), 3)))
    for i in range(7): f = (t * .35 + i / 7) % 1; o.append(dict(k='trozo3', p=[2.6 * math.sin(i * 2.4) + .3 * math.sin(t * 2 + i), round(HY + 4.2 * (1 - f), 3), HZ + 4 + 2 * math.cos(i)], r=[t * 3 + i, t * 2, i], s=.22)) if f < .95 else None      # ceniza que cae
    return dict(p=p, l=l, fov=fov, mood='alba90', tanks=[H], obj3=o, chars=[gorra(t)], fx=[])
# ================= M · «¿me dejas el bote?» =================
KM = [(SW[2] - .1, (2.3, 2.1, 7.8), (1.6, 1.8, .6), 50), (Z['m1'] - .3, (3.1, 2.1, 6.7), (3.2, 1.85, .7), 48), (A['m2'] + .6, (3.6, 2.15, 6.2), (3.6, 1.9, .6), 47), (Z['m2'] - .1, (3.65, 2.2, 6.0), (3.62, 1.95, .6), 47), (TOT, (3.6, 2.2, 6.2), (3.6, 1.95, .6), 47)]
def M_final(t):
    p, l, fov = camara(KM, t); o = []; t0 = SW[2]; t1 = Z['m1'] + .02; X0, X1 = -.5, 2.95; u = cl((t - t0) / (t1 - t0)); xx = X0 + (X1 - X0) * (u if u < .8 else .8 + .2 * (1 - (1 - (u - .8) / .2) ** 2) * 1.0); v = dict(who='vb', id='vb', foot=[round(xx, 3), 1.75])
    te = Z['m2'] + .12
    if u < 1: w = corre(v, xx - X0, [1, 0], .46, .28); v['pose'] = P2((200 + 70 * w, -120), (200 - 70 * w, -120)); v['face'] = 'k_sorpresa'; v['lean'] += 8; v['look'] = [16, 0]; o += [dict(k='nubeT', p=[xx - .3 - .35 * i, .12 + .05 * i, 1.7], s=.2 + .12 * i, o=.7 - .16 * i) for i in range(4)]
    else:
        q = t - t1; v['pose'] = poses([(0, P2((200, -120), (200, -120))), (t1, P2((-210, 40), (-210, 30)), .22), (te, P2((-60, 160), (230, -130)), .25)], t); v['squash'] = round(.16 * math.exp(-q * 7) + .02 * math.sin(t * 9), 3); v['talk'] = talk(t, 'm2'); v['look'] = [18, -14]; v['head'] = [0, 8, 8 + 4 * math.sin(t * 4)]; v['lean'] = 5; v['legIK'] = {"hip": [0, 40 + 12 * math.sin(t * 6)], "kneeOut": .6}; v.update(cara([(0, 'k_sorpresa'), (t1 + .15, 'k_contento'), (pal('m2', 1), 'k_chulo'), (te + .1, 'k_contento')], t)); o += humo(t, t1 - .1, [xx + .2, .1, 1.8], 9, .6, 'nubeT', .6, .2, .6, .3, sd=160)
    # el pintor ya vuelve a pintar; sin mirar, le pasa el bote
    c = pintor_caja(t, MIT + .55, MIT + 1.05, 1.9, 3, 'L' if PN else None, px=4.55 if PN else 4.45); c.update(cara([(0, 'k_chulo'), (te - .1, 'k_contento')], t)); U = .10 + .16 * ss(t0, TOT, t)
    if t > te - .30:                                                                   # le lanza el bote por encima del cañón, sin mirar, y sigue pintando
        c['look'] = [18, -14]; h0 = [3.95, 2.55, -.30]; h1 = [4.0, 3.15, -.20]; k = ss(te - .30, te - .06, t); k2 = back(cl((t - te + .06) / .12), 1.5); hp = mix(mix([4.1, 2.45, -.4], h0, k), h1, k2) if t < te + .25 else mix(h1, [4.05, 2.6, -.3], ss(te + .25, te + .5, t))
        c['pose']['L'] = {"d": [220, -100], "hand": "fist", "front": 1}; c['reach'] = {'R': [round(MIT + GP[0] + .75 + .25 * math.sin(t * 11), 3), 2.24, .14], 'L': hp}; tc = te + .50; f = cl((t - te) / .50); fin = [xx + .06, .98, 2.25]
        if t < te: bb = add(hp, [0, -.20, .02])
        elif t < tc: bb = mix(add(h1, [0, -.2, 0]), fin, f); bb[1] += 1.1 * math.sin(PI * f) * (1 - .15 * f)
        else: bb = add(fin, [0, .05 * math.sin((t - tc) * 16) - .10 * math.exp(-(t - tc) * 8), 0])
        o.append(dict(k='bote3', p=bb, s=1.2, r=[0, 0, round(-2 * PI * f, 3)]))
        if te < t < te + 1.2: o += gotas(t, te + .18, mix(h1, fin, .4), 8, 1.2, 1.4, 1.1, 190)
        q = back(cl((t - te) / .3), 1.3)
        if q > .05: v['reach'] = {'R': mix([xx + .4, 1.0, 1.9], [fin[0] + .34, fin[1] + .30, 2.1], cl(q)), 'L': mix([xx - .4, 1.0, 1.9], [fin[0] - .34, fin[1] + .30, 2.1], cl(q))}; v['look'] = [4, -20]
        if t > tc: v['reach'] = {'R': add(bb, [.19, .12, .04]), 'L': add(bb, [-.19, .12, .04])}; v['punos'] = 1; y_ = .14 * abs(math.sin((t - tc) * 9)); v['air'] = round(y_, 3); bb[1] += y_; v['reach']['R'][1] += y_; v['reach']['L'][1] += y_
    m = dict(who='me', id='me', foot=[1.15, 1.56], face='k_contento', lean=5 * math.sin(t * 4), pose=P2((60, 250), (260, -380 + 60 * math.sin(t * 9))))
    for i in range(4): h = t0 + .5 + i * 1.05; o += gotas(t, h, gF(MIT + .8), 6, 1.4, 1.9, 1., 170 + i, dr=[.2, 0, .8])
    return dict(p=p, l=l, fov=fov, mood='dia90', tanks=[F_(U, 1), S_()], obj3=o, chars=[vivo(c, t, 1), vivo(v, t, 4), vivo(m, t, 6)], fx=[])
# ================= MONTAJE =================
def tramo(t):
    if t < SW[0]: return A_gancho
    if t < SW[1]: return B_valle
    if t < TV1: return C_camp
    if t < CUT1: return D_esconde
    if t < CUT2: return E_cocina
    if t < TW: return F_prism
    if t < Z['j3'] + .28: return G_cazador
    if t < TL0: return H_bum
    if t < SW[2]: return L_gorra
    return M_final
def fija(q):
    """huecos None en la altura: suelo de ese sitio (más h)"""
    if isinstance(q.get('p'), list) and len(q['p']) == 3 and q['p'][1] is None: q['p'] = [q['p'][0], round(gy(q['p'][0], q['p'][2]) + (q.pop('h', .15) if q.get('k') else 0), 3), q['p'][2]]
    return q
def estado(i):
    t = i / FPS; f = tramo(t); s = f(t); s['t'] = round(t, 4); s['idx'] = i; s.setdefault('cajasFuera', f in (D_esconde, F_prism, G_cazador, H_bum, L_gorra)); s['tr'] = f.__name__
    for a, b, c in BR:
        if a <= t < b: s['fx'] = s['fx'] + [dict(t='brochazo', u=round(cl((t - a) / (b - a - .03)), 3))]
        elif b <= t < c: s['fx'] = s['fx'] + [dict(t='brochazo', v=round(cl((t - b) / (c - b)), 3))]
    for k in ('p', 'l'): s[k] = [round(x, 4) for x in s[k]]
    if f is not H_bum and not any(e['t'] in ('barrido', 'prism') for e in s['fx']) and not any(abs(t - c) < .05 for c in (CUT1, CUT2, *SW)):
        q = f(t + .5 / FPS if tramo(t + .5 / FPS) is f else t - .5 / FPS); d0 = [s['l'][i] - s['p'][i] for i in range(3)]; d1 = [q['l'][i] - q['p'][i] for i in range(3)]; ya = (math.atan2(d1[0], d1[2]) - math.atan2(d0[0], d0[2]) + PI) % (2 * PI) - PI
        px = abs(ya) * 2 / math.radians(s['fov'] * .5625) * 1080
        if px > 330: s['fx'] = [dict(t='barrido', dx=round(min(700, .55 * px), 1))] + s['fx']
    s['fov'] = round(s['fov'], 3); s['obj3'] = [fija(q) for q in s['obj3'] if q]; s['tanks'] = [{k: v for k, v in fija(q).items() if v is not None} for q in s['tanks']]
    for c in s['chars']:
        for k in [k for k, v in c.items() if v is None]: c.pop(k)
        for q in ('L', 'R'):
            if c.get('pose') and 'prop' in c['pose'][q] and c['pose'][q]['prop'] == 'nada': c['pose'][q].pop('prop')
        if c.get('reach') == {}: c.pop('reach')
        if not c.get('talk'): c.pop('talk', None)
    return s
NF = int(TOT * FPS)
if __name__ == '__main__':
    m = sys.argv[1] if len(sys.argv) > 1 else 'info'
    if m == 'frames': st = int(sys.argv[2]) if len(sys.argv) > 2 else 1; json.dump([estado(i) for i in range(0, NF, st)], sys.stdout)
    elif m == 'words': json.dump(WD, sys.stdout, ensure_ascii=False)
    elif m == 'tiempos':      # para mejoras90.js
        G_ = {k: v for k, v in globals().items() if (k.startswith('T') or k in ('CUT1', 'CUT2', 'SW')) and isinstance(v, (int, float, list)) and not isinstance(v, bool)}
        print(json.dumps(dict(G_, A=A, Z=Z, P={k: [w[0] for w in W0[k]] for k in W0})))
    else: print('total', round(TOT, 2), 'fotogramas', NF, 'palabras', len(WD), 'Verás', round(A['h1'] / TOT * 100, 1), '%', 'cortes', round(CUT1, 2), round(CUT2, 2), 'brochazos', BR, 'BUM', TB, 'impacto', TX, 'gorra', round(TGO, 2))
