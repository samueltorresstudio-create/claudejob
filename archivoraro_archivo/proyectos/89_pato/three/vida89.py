"""89 · VIDA (v2, 23-12). El usuario: «lo veo generalmente muy parado». Capa de ACTUACIÓN encima del vídeo ya montado: no cambia guion, tiempos ni cortes.
En cada plano pasa algo cada 1–1,5 s con todo el cuerpo: saltos de susto, cascos que vuelan, carreras de fondo, el coco, la espada que se escapa, correr en el sitio,
la cámara lenta con TODOS en el aire, el sargento que se hincha sin respirar, bolos antes de caer, empujones en la cola y la maza al aire."""
import math
from anim89 import *
HIP = lambda c: c.setdefault('legIK', {"hip": [0, 0], "L": [-60, 0], "R": [60, 0], "kneeOut": .5})
def pul(t, a, b, r=.12): return ss(a, a + r, t) * (1 - ss(b - r, b, t))
def sube(c, h):
    if h <= 0: return
    c['air'] = round((c.get('air') or 0) + h, 3); f = c['foot']
    if len(f) == 3: c['foot'] = [f[0], round(f[1] + h, 4), f[2]]
def mueve(c, dx=0, dz=0): f = list(c['foot']); f[0] = round(f[0] + dx, 4); f[-1] = round(f[-1] + dz, 4); c['foot'] = f
def br(c, k, L, R=None, hand=None, front=None):
    """lleva los brazos hacia L y R (k 0..1); al pasar de la mitad suelta lo que tuviera cogido"""
    if k <= 0: return
    c['pose'] = {s: dict(c['pose'][s]) for s in 'LR'}; c['reach'] = dict(c.get('reach') or {})
    for s, v in (('L', L), ('R', R if R is not None else L)):
        if v is None: continue
        c['pose'][s]['d'] = [round(q, 1) for q in mix(list(c['pose'][s]['d']), list(v), k)]
        if k > .5:
            c['reach'].pop(s, 0)
            if hand: c['pose'][s]['hand'] = hand
            if front is not None: c['pose'][s]['front'] = front
    if not c['reach']: c.pop('reach')
def baja(c, k, y, abre=70):
    """se agacha / se sienta: cadera k·y"""
    if k <= 0 or c.get('runW'): return
    I = dict(HIP(c)); h = I.get('hip', [0, 0]); I['hip'] = [round(h[0], 1), round(mix(h[1], y, k), 1)]; I['L'] = mix(I.get('L', [-60, 0]), [-abre, 0], k); I['R'] = mix(I.get('R', [60, 0]), [abre, 0], k); c['legIK'] = I
def lean(c, a): c['lean'] = round((c.get('lean') or 0) + a, 2)
def cab(c, x=0, y=0, r=0): h = c.get('head') or [0, 0, 0]; c['head'] = [round(h[0] + x, 2), round(h[1] + y, 2), round(h[2] + r, 2)]
def fc(c, K, t): c.pop('faceFrom', 0); c.pop('faceU', 0); c.update(cara(K, t))
def pies(c, W, t, t0, v, d=(1, 0), alto=.26):
    """corre EN EL SITIO: las piernas a toda velocidad y no avanza"""
    ft, ph = W.gait(v * max(0, t - t0), .5, .36, alto); w = math.sin(ph * 2 * math.pi); c['runW'] = dict(d=list(d), L=ft['L'], R=ft['R']); c['legIK'] = {"hip": [0, 30 + 24 * abs(w)], "kneeOut": .5}; return w
def polvo(o, p, x, dur=.45, s=.14, n=(-1, 1)):
    if 0 <= x < dur: o += [dict(k="polvo3", p=[p[0] + q * (.12 + .8 * x), p[1] + .06 + .25 * x, p[2]], s=round(s + .5 * x, 3), o=round(.55 * (1 - x / dur), 3)) for q in n]
def gorro(S, W, c, h, rot=0, dx=0, id=None):
    """el gorro salta h metros y vuelve a caerle encima (va enganchado a la cabeza: siempre cae en su sitio)"""
    if h > .005 and not c.get('noHat'): k = 1700 / W.Q.HH[c['who']]; c['hatUp'] = dict(y=round(h * k, 1), r=round(rot, 1), dx=round(dx * k, 1))
def tirito(S, W, t, h, A, B, n=8, pol=1):
    """bala que pasa silbando de A a B"""
    x = t - h
    if -.02 <= x < .10: k = (x + .02) / .09; S['fx'].append(dict(t="traz", a3=mix(A, B, cl(k)), b3=mix(A, B, cl(k - .5)), w=6))
    if .07 <= x: S['obj3'] += W.chispas(t, h + .07, n, B, 1.6, .055, int(h * 10)); polvo(S['obj3'], B, x - .07) if pol else 0
# ============================== TRAMO 1 ==============================
SUSTO = [(.33, .34), (1.13, .38), (1.91, .42), (2.65, .46)]
def t1(S, t, W):
    V = W.V; D = {c['id']: c for c in S['chars'] if not c.get('hatOf')}; o, fx = S['obj3'], S['fx']; pt, tp, sg, lg = (D.get(k) for k in ('pt', 'tp', 'sg', 'lg'))
    # 0–3,6 · el topo pega un bote con cada martillazo y el casco le salta aparte; las balas ya silban
    if t < 3.55 and tp:
        for h, a in SUSTO:
            if h <= t < h + .75:
                j = bota(t, h, a, .36, .15); sube(tp, j); k = pul(t, h, h + .42, .08); br(tp, k, [320, -380], hand="open", front=0); lean(tp, vib(t, h + .36, 7, 16, 6)); baja(tp, k, 0, 110); tp['squash'] = round(.16 * math.exp(-(t - h - .37) * 9) if t > h + .37 else 0, 3)
                fc(tp, [(0, "k_chulo"), (h, "k_sorpresa"), (h + .55, "k_chulo")], t); gorro(S, W, tp, bota(t, h + .06, .34 + a * .3, .50, .12), rot=-60 * math.sin(math.pi * cl((t - h - .06) / .5)), id='casc'); polvo(o, [-1.22, .05, -1.45], t - h - .36, .4, .12)
        for h, A, B in ((.78, [1.5, 1.7, -6.0], [1.75, .9, 2.4]), (1.52, [2.6, 1.55, -6.0], [2.1, .12, -1.2]), (2.28, [.9, 2.0, -6.0], [1.05, .05, -.6])):
            if -.1 <= t - h < .04: fx.append(dict(t="disparo", p=A, p2=B, r=46 if t < h else 30, occ=1, occT=2))
            tirito(S, W, t, h, A, B, pol=B[1] < .3); o += W.hojas(t, h - .06, 3, [A[0], A[1] + .1, -5.5], sd=int(h * 9), w=.6, dur=1.4)
    # 7,3–10,9 · al fondo, media guerra: el topo cruza a la carrera con las balas en los talones y luego el largo
    for id, a, z, v, bl in (('tp', 7.30, -1.95, 3.7, (7.78, 8.10, 8.42)), ('lg', 9.10, -2.05, 4.0, (9.52, 9.82, 10.12))):
        x = t - a
        if 0 < x < 1.7:
            X = -2.7 + v * x; c = W.C(id, t, X, z, dict(face="k_sorpresa"), W.P2((250, -400), (250, -400), "open", "open", 0, 0), (10, 0), (0, 4, 4)); w = pies(c, W, t, a, v); lean(c, 14 + 3 * w); c['pose']['L']['d'][0] += 50 * w; c['pose']['R']['d'][0] -= 50 * w; c['air'] = round(.05 * abs(w), 3); S['chars'].append(c)
        for h in bl: B = [-2.7 + v * (h - a) - .45, .05, z + .2]; o += W.chispas(t, h, 7, B, 1.7, .055, int(h * 10)) if t >= h else []; polvo(o, B, t - h, .5, .16)      # sin trazadora: cruzaría por delante de la cara del herrero
    if 7.9 < t < 8.4: fx[:] = [f for f in fx if f.get('p') != [-2.2, 1.9, -6.0] and f['t'] != 'traz']                       # ese tiro salía justo detrás de su cara: parecía que le daban a él
    if sg and 7.5 < t < 10.35:                                                                     # el sargento bota de rabia con cada grito
        for z in (7.64, 8.04, 8.44, 9.17, 9.62): sube(sg, bota(t, z, .15, .22, .2)); polvo(o, [1.2, .05, .4], t - z - .22, .35, .12)
    # 10,7–15,2 · él frota la punta sin mirar a nadie; el sargento salta, se cae de culo y el martillazo lo dispara para arriba
    if pt and 10.6 < t < 13.2:
        k = pul(t, 10.6, 13.2, .25); s = math.sin((t - 10.6) * 11); e = W.esc1(t); r = dict(pt['reach']); r['L'] = mix(list(r['L']), W.on(e['p'], e['d'], .50 + .19 * s, .045), k); pt['reach'] = r; lean(pt, k * (5 + 4.5 * s)); cab(pt, 0, 3 * k * abs(s), -4 * k * s); baja(pt, k, 34 + 14 * s, 80)
        if s > .6: o += [dict(k="polvo3", p=W.on(e['p'], e['d'], .72, .05), s=.05, o=.35)]
    if sg and 11.0 < t < 15.4:
        a, b = 12.28, 12.74; sube(sg, bota(t, 11.02, .16, .24, .2) + bota(t, a, .42, .44, .0)); q = math.exp(-(t - b) * 6) if t > b else 0; k = ss(b - .06, b + .06, t) * (1 - ss(W.H6 + .02, W.H6 + .08, t)); baja(sg, k, 415, 150); br(sg, pul(t, a, b, .1), [330, -400], hand="open", front=0)
        if k > .5: sg['squash'] = round(.16 * q, 3); lean(sg, 6 * math.sin((t - b) * 7.5)); cab(sg, 0, 5 * abs(math.sin((t - b) * 7.5)), 5 * math.sin((t - b) * 7.5 + .6))
        polvo(o, [1.34, .05, -.35], t - b, .6, .25, (-1, -.4, .4, 1)); fly = bota(t, W.H6 + .04, .72, .58, .12)
        if t > W.H6 and fly > 0:
            sg.pop('runW', 0); sube(sg, fly); br(sg, pul(t, W.H6 + .02, W.H6 + .56, .08), [330 + 30 * math.sin(t * 30), -400], hand="open", front=0); w = math.sin(t * 24); sg['legIK'] = {"hip": [0, 20], "L": [-90 - 60 * w, -160 - 80 * w], "R": [90 - 60 * w, -160 + 80 * w], "kneeOut": .6}; fc(sg, [(0, "k_sorpresa")], t); lean(sg, 8 * math.sin(t * 13))
    # 16,3 · un coco en la cabeza del sargento justo cuando se acerca a mirar
    T_C = 16.62
    if 16.25 < t < 19:
        x = t - T_C; X, Z = -1.20, .12
        if x < 0: p = [X, 2.24 + 5.2 * (x / .37) ** 2, Z] if x > -.37 else None
        else: y = 2.24 + 2.5 * x - 6.0 * x * x; g = .845; p = [X - .55 * min(x, g + .5), max(.13, y) if x < g else .13 + bota(x, g, .16, .22, .3), Z + .9 * min(x, g + .5)]
        if p: o.append(dict(k="coco3", p=[round(q, 4) for q in p], r=[round(6 * x, 3), 0, round(4 * x, 3)], s=1.15))
        if 0 <= x < .14: fx.append(dict(t="chispa", p=[X, 2.2, .2], r=[34, 60, 44, 26, 14][min(4, int(x * 30 + .01))]))
        if sg and x >= 0: q = math.exp(-x * 6); sg['squash'] = round((sg.get('squash') or 0) + .22 * q, 3); baja(sg, q, 120, 90); lean(sg, vib(t, T_C, 9, 15, 4)); cab(sg, 0, 14 * q, vib(t, T_C + .03, -12, 15, 4))
        if sg and 0 <= x < .75: fc(sg, [(0, "k_sorpresa")], t)
        if pt and x >= 0: sube(pt, bota(t, T_C + .05, .05, .16, .2))
    # 17,7–20,6 · la burla: carcajadas a botes, estocadas con salto, y la espada se le escapa de la mano
    if 18.6 < t < 20.2:
        for c, J in ((tp, (18.75, 19.02, 19.32, 19.62, 19.92)), (lg, (18.72, 19.0, 19.28, 19.6, 19.9))):
            if c: sube(c, W.risas(t, J, .13) * 1.0); lean(c, 9 * math.sin((t - 18.6) * 11 + (c is lg)) * pul(t, 18.65, 20.2, .2)); baja(c, pul(t, 18.7, 20.2, .2), 60 + 50 * abs(math.sin((t - 18.6) * 11)), 90)
    if sg:
        for z in (18.93, 19.53): sube(sg, bota(t, z, .10, .22, .2)); lean(sg, 4 * pul(t, z, z + .34, .1)); polvo(o, [-1.2, .05, .1], t - z - .22, .35, .12)
    if t > 20.4:
        for c, h, a in ((tp, 20.5, .38), (lg, 20.53, .34)):
            if c and h < t < h + .5: c.pop('runW', 0); sube(c, bota(t, h, a, .40, .1)); br(c, pul(t, h, h + .42, .1), [320, -400], hand="open", front=0); baja(c, pul(t, h, h + .42, .1), 0, 130)
    # 22,9–26,4 · se planta y las balas le pasan rozando: los otros al suelo; él, ojos cerrados, llevando el ritmo con el pie
    if 22.9 < t < 26.5:
        for h, A, B in ((23.12, [1.9, 1.7, -4.4], [1.45, .1, .9]), (23.72, [-1.6, 1.3, -4.6], [-1.75, .1, -.2]), (24.42, [-1.0, 1.75, -4.4], [-.52, 1.65, 1.6]), (25.05, [.35, 1.95, -4.4], [.12, 1.80, 1.6])): tirito(S, W, t, h, A, B, pol=B[1] < .3)
        for c, y, i in ((tp, 230, 0), (sg, 330, 1), (lg, 430, 2)):
            if not c: continue
            for a, b in ((23.16 + .05 * i, 23.95 + .08 * i), (24.45 + .05 * i, 26.6)):
                if a < t < b:
                    c.pop('runW', 0); sube(c, bota(t, a, .34, .30, .0)); k = pul(t, a + .20, b, .12); br(c, max(k, pul(t, a, a + .3, .08)), [320, -400] if t < a + .22 else [-110, -300], hand="open", front=0 if t < a + .22 else 1); baja(c, k, y + 12 * math.sin(t * 31 + i), 100); lean(c, k * 2.5 * math.sin(t * 27 + i * 2)); fc(c, [(0, "k_sorpresa")], t); polvo(o, [c['foot'][0], .05, c['foot'][-1] - .1], t - a - .30, .4, .16)
        if pt:
            k = ss(24.25, 24.6, t); s = math.sin((t - 24.25) * 8.2); lean(pt, 4.5 * k * s); cab(pt, 0, 4 * k * abs(s), -5 * k * s); I = dict(HIP(pt)); I['L'] = [-60, round(-46 * k * max(0, math.sin((t - 24.25) * 16.4)), 1)]; I['hip'] = [round(9 * k * s, 1), 14 + 12 * k * abs(s)]; pt['legIK'] = I
            gorro(S, W, pt, bota(t, 25.07, .30, .46, .15), rot=360 * cl((t - 25.07) / .46))
    # 27–29 · los cinco se empujan para ver mejor · 29,8 un arbusto que asoma · 35–37,2 apretujones
    if 27.0 < t < 29.0:
        for id, i in (('v1', 0), ('v2', 1), ('v4', 3), ('v5', 4)):
            c = D.get(id)
            if c: q = sum(math.exp(-(t - z) * 5) * math.sin((t - z) * 15) for z in (27.35, 28.05, 28.6) if t > z); lean(c, (12 if i < 2 else -12) * q); mueve(c, (.09 if i < 2 else -.09) * q); sube(c, sum(bota(t, z + .05 * i, .10, .2, .2) for z in (27.4, 28.1, 28.65)))
    if 29.78 < t < 30.75:
        k = back(cl((t - 29.8) / .2), 2.2) * (1 - ss(30.45, 30.66, t)); c = W.C('v2', t, -.64, W.EZ, dict(face="k_chulo"), W.P2((-10, 330), (-10, 330)), kf([(0, [-14, 0]), (30.1, [14, 0], .1)], t), (0, 0, 5 * math.sin((t - 29.8) * 14)), 5 * math.sin((t - 29.8) * 14)); c['foot'] = [-.64, round(-1.0 + 1.12 * k, 4), W.EZ]; S['chars'].append(c)
        S['tiembla'] = dict(x=round(-1.6 + 3.2 * cl((t - 29.75) / .95), 3), a=.30)
    if 30.6 < t < 34.6 and pt:                                                                    # él sigue a lo suyo: baila con los ojos cerrados
        s = math.sin((t - 30.6) * 8.2); k = pul(t, 30.6, 34.6, .3); lean(pt, 4 * k * s); cab(pt, 0, 3 * k * abs(s), -4 * k * s); I = dict(HIP(pt)); I['L'] = [-60, round(-46 * k * max(0, math.sin((t - 30.6) * 16.4)), 1)]; pt['legIK'] = I; gorro(S, W, pt, bota(t, 33.98, .30, .44, .15), rot=-360 * cl((t - 33.98) / .44))
    if 32.3 < t < 33.8:                                                                           # ven los cinco cañones: se cogen aire, las piernas a mil y no avanzan
        for c, d, f_, X in ((tp, -1, 33.74, -.98), (lg, 1, 33.62, .92)):
            if not c: continue
            sube(c, bota(t, 32.36, .30, .30, .15))
            if 32.80 < t < f_: w = pies(c, W, t, 32.8, 5.6, (d, 0), .30); lean(c, d * (12 + 2 * w)); sube(c, .05 * abs(w)); [polvo(o, [X - d * .15, .02, c['foot'][-1] + .1], (t - 32.8 - .13 * j) % .39, .39, .13, (-d,)) for j in range(3)]; br(c, 1, [240 + 90 * w, -330], [240 - 90 * w, -330], "open", 0) if c is tp else 0
    if 35.0 < t < W.CUT1:
        s = math.sin((t - 35.2) * 9.5); k = ss(35.2, 35.5, t)
        for i, id in enumerate(('v1', 'v2', 'v3', 'v4', 'v5')):
            c = D.get(id)
            if not c: continue
            mueve(c, .085 * k * math.sin((t - 35.2) * 9.5 - i * .35)); lean(c, 7 * k * math.sin((t - 35.2) * 9.5 - i * .35 + .6))
            if i == 2 and t > 36.12: pies(c, W, t, 36.12, 4.2, (1, 0), .22); sube(c, .05 * abs(s) + .10 * ss(36.4, 36.8, t))
            elif i != 2: sube(c, .05 * k * max(0, s if i % 2 else -s))
# ============================== TRAMO 2 · EL JARDÍN ==============================
def t2(S, t, W):
    D = {c['id']: c for c in S['chars']}; pj = D.get('pj'); o = S['obj3']
    if pj:
        k = pul(t, 37.5, 38.62, .1); s = math.sin((t - 37.5) * 17); lean(pj, 7 * k * s); sube(pj, .10 * k * max(0, s)); cab(pj, 0, 6 * k * abs(s), 5 * k * s)
        r = W.T_AGUA; mueve(pj, 0, .16 * ss(r, r + .12, t) * (1 - ss(39.1, 39.5, t))); sube(pj, bota(t, r + .02, .16, .26, .2)); polvo(o, [W.JX - .82, .02, 2.75], t - r - .2, .35, .12)
        k = pul(t, 39.2, 41.5, .3); s = math.sin((t - 39.2) * 8.4); lean(pj, 6 * k * s); sube(pj, .06 * k * abs(s)); cab(pj, 0, 0, -6 * k * s); baja(pj, k, 26 + 26 * abs(s), 80)
        k = ss(W.T_DEDO, W.T_ABAN, t) * (t < W.T_ABAN); lean(pj, k * 3.5 * math.sin(t * 47)); cab(pj, 0, 0, 5 * k * math.sin(t * 41)); baja(pj, k, 95, 100)      # aguanta la presión: tiembla entero
        x = t - W.T_ABAN
        if x > 0: mueve(pj, 0, .22 * back(cl(x / .18), 2) * (1 - ss(.6, 1.1, x))); sube(pj, bota(t, W.T_ABAN + .02, .20, .28, .2)); lean(pj, 5 * math.sin(x * 12) * ss(.35, .6, x)); sube(pj, .07 * abs(math.sin(x * 12)) * ss(.35, .6, x))
    for i in range(5):
        c = D.get('b%d' % (i + 1))
        if not c: continue
        if t < 39.4:                                                                              # hacen la ola dos veces
            for a in (37.36 + .11 * i, 38.18 + .11 * i): sube(c, bota(t, a, .34, .34, .1)); br(c, pul(t, a, a + .42, .1), [240, -420], hand="open", front=0); c['squash'] = round((c.get('squash') or 0) + .1 * (math.exp(-(t - a - .34) * 9) if t > a + .34 else 0), 3)
        if i != 2:
            k = pul(t, 39.72 + .04 * abs(i - 2), 43.3, .22); mueve(c, (-.13 if i < 2 else .13) * k); sube(c, bota(t, 39.72 + .05 * abs(i - 2), .22, .26, .1))      # ven venir el chorro: se apartan de un salto
            if 40.4 < t < 43.2: sube(c, .13 * abs(math.sin((t - 40.4) * 9 + i * .8)) * pul(t, 40.45, 43.2, .2)); lean(c, 5 * math.sin((t - 40.4) * 9 + i * .8))
        else:
            sube(c, bota(t, W.T_UNO + .29, .46, .40, .45))
            if W.T_UNO + .3 < t < 41.5: mueve(c, .07 * math.sin((t - 40.3) * 21))
            if 41.5 < t < 43.3: lean(c, 5 * math.sin((t - 41.5) * 26) * pul(t, 41.6, 43.3, .3))          # tirita
        y = t - (W.T_ABAN + .30 + .06 * i)
        if y > .3: sube(c, .20 * abs(math.sin(y * 7.5 + i * .9)))
# ============================== TRAMO 3 ==============================
def E3(b, W):                                                                                     # cámara lenta: sube y flota mientras vuelan los perdigones; al rebobinar baja de golpe
    if not W.bS < b < W.bR + .40: return 0
    return (1 - (1 - cl((b - W.bS) / 2.5)) ** 2.4) * (1 - ss(W.bR, W.bR + .36, b))
def t3(S, t, W):
    V, b = W.V, t - W.B0; D = {c['id']: c for c in S['chars'] if not c.get('hatOf')}; o, fx = S['obj3'], S['fx']; pt, tp, sg, lg = (D.get(k) for k in ('pt', 'tp', 'sg', 'lg')); P2 = W.P2
    if t < 46.7:                                                                                  # el topo salta para ver por encima; el sargento se asoma por los lados
        if tp:
            for a in (45.10, 45.52, 45.94, 46.36): sube(tp, bota(t, a, .36, .36, .0)); br(tp, pul(t, a, a + .36, .09), [250, -300], hand="open", front=0)
        if sg: k = pul(t, 45.05, 46.72, .15); lean(sg, 13 * k * math.sin((t - 45.05) * 5.2)); cab(sg, 0, 0, 7 * k * math.sin((t - 45.05) * 5.2 + .5)); baja(sg, k, 50 + 40 * math.sin((t - 45.05) * 10.4), 90)
    e = E3(b, W)
    if e > 0:
        q = t - 46.72
        if tp: sube(tp, .95 * e); tp['rot'] = round(-26 * e, 2); br(tp, cl(e * 3), [310 + 40 * math.sin(q * 2.2), -330 - 60 * math.sin(q * 1.7)], [330 - 40 * math.sin(q * 2.5), -300 + 80 * math.sin(q * 1.9)], "open", 0); tp['legIK'] = {"hip": [0, 0], "L": [-60 - 110 * e, -230 * e], "R": [60 + 110 * e, -90 * e], "kneeOut": .6}; gorro(S, W, tp, .42 * e, rot=-40 * e, dx=.25 * e)
        if sg: sube(sg, .62 * e); sg['rot'] = round(17 * e, 2); br(sg, cl(e * 3), [330 + 40 * math.sin(q * 2), -300 - 60 * math.sin(q * 2.1)], [300, -360 + 70 * math.sin(q * 1.6)], "open", 0); sg['legIK'] = {"hip": [0, 0], "L": [-60 - 120 * e, -120 * e], "R": [60 + 100 * e, -260 * e], "kneeOut": .6}
        if pt: lean(pt, -7 * e); gorro(S, W, pt, .16 * e, rot=-14 * e)
        for i in range(20):                                                                       # tierra, hojas y dos cocos flotando alrededor
            a = i * 2.399; r = .9 + 1.5 * W.rnd(i, 3); y = .05 + e * (.35 + 1.5 * W.rnd(i, 4)); o.append(dict(k="hojita3", p=[round(r * math.cos(a), 3), round(y, 3), round(-2.2 + r * math.sin(a) * .9, 3)], r=[round(q * 1.3 + i, 3), round(q + i * 2, 3), round(q * .8 + i, 3)], s=round(.9 * cl(e * 4) + .01, 3)))
    x = t - (W.B0 + W.bR + .36)                                                                   # vuelven al suelo de golpe
    if x > 0 and x < .6:
        for c in (tp, sg):
            if c: c['squash'] = round(.2 * math.exp(-x * 8), 3); polvo(o, [c['foot'][0], .04, c['foot'][-1] - .1], x, .45, .2)
        for c, g in ((tp, 1), (pt, 0)): c and gorro(S, W, c, bota(t, W.B0 + W.bR + .36, .14, .2, .2))
    # 49,7 → ¡BUM! · el sargento se hincha y se pone rojo de no respirar
    if sg and 49.6 < t < W.B0 + V.T_BUM:
        k = ss(49.7, 51.6, t); s = math.sin(t * 34); sg['H'] = round(1.96 * (1 + .06 * k + .008 * k * s), 4); sg['skin'] = ['#%02x%02x%02x' % tuple(int(round(mix(int(h[q:q + 2], 16), w, .85 * k))) for q, w in ((1, 238), (3, 84), (5, 62))) for h in ('#fdf6e8', '#f8eedb', '#efe0c6', '#dcc8a8')]; lean(sg, 3.2 * k * math.sin(t * 29)); cab(sg, 0, -6 * k, 3 * k * math.sin(t * 37)); sube(sg, .05 * k * abs(math.sin(t * 7)))
        y = t - 49.95
        if 0 < y < 2.2: fx_, fz = sg['foot'][0], sg['foot'][-1]; u = cl(y / 1.25); hx = .42 * math.sin(y * 5.4) * (1 - u); o.append(dict(k="hojita3", p=[round(fx_ + hx, 3), round(2.75 - .62 * u, 3), fz - .30], r=[1.2 * (1 - u) + .3, y * 1.5 * (1 - u), round(.8 * math.cos(y * 5.4) * (1 - u) + 1.4 * u, 3)], s=1.0)); sg['look'] = [round(-22 * hx, 2), round(-14 + 2 * u, 2)]
    if tp and 49.7 < t < W.B0 + V.T_BUM: k = ss(49.8, 50.2, t); baja(tp, k, 120 + 14 * math.sin(t * 30), 90); lean(tp, 3 * k * math.sin(t * 26))
    if pt and 51.9 < t < W.B0 + V.T_OJO: k = pul(t, 51.9, W.B0 + V.T_OJO, .3); s = math.sin((t - 51.9) * 4.6); lean(pt, 9 * k * s); cab(pt, 0, 0, 6 * k * math.sin((t - 51.9) * 4.6 - .5)); baja(pt, k, 40 + 26 * abs(s), 90)
    # los cinco: el salto de susto de verdad (con gorro al aire), se mueven como bolos y rebotan al caer
    for i, (w, x0) in enumerate(W.Q.FILA):
        c = D.get(w)
        if not c or b > 12: continue
        r_, tc = V.REAC[i], V.T_DOM + i * .13; j = bota(b, r_ + .02, .42, .40, .18) if b < tc else 0; f = c['foot']; c['air'] = 0; sube(c, j)
        if r_ < b < tc:
            gorro(S, W, c, bota(b, r_ + .10, .40, .46, .12), rot=(-1) ** i * 200 * cl((b - r_ - .10) / .46), id='h' + w); k = ss(r_ + .5, r_ + .75, b) * (1 - .0); s = math.sin((b - 6.4) * 11 - i * .5); br(c, pul(b, r_, r_ + .45, .09), [320, -390], hand="open", front=0); lean(c, 5.5 * k * s); mueve(c, .04 * k * s); sube(c, .06 * k * max(0, s))
            if i == 2 and b > r_ + .5: pies(c, W, b, r_ + .5, 4.4, (1, 0), .22)
        elif b > tc + .46: sube(c, bota(b, tc + .47, .20, .26, .3) + sum(bota(b, V.T_DOM + n * .13 + .47, .07, .16, .1) for n in range(i + 1, 5)))
    if 9.6 < b < 12.0:                                                                            # lo celebran a saltos; al herrero le bota el sombrero con cada uno
        for c, T_ in ((sg, (61.92, 62.24)), (tp, (61.86, 62.20, 62.56, 62.92))):
            for z in T_:
                if c and not c.get('runW'): sube(c, bota(t, z, .26, .32, .0)); br(c, pul(t, z, z + .32, .08), [300, -390], hand="open", front=0); c['squash'] = round((c.get('squash') or 0) + (.10 * math.exp(-(t - z - .32) * 10) if t > z + .32 else 0), 3)
        if pt:
            for z in (62.22, 62.56): gorro(S, W, pt, bota(t, z, .12, .24, .2), rot=8 * math.sin((t - z) * 20))
    if pt and 65.2 < t < 66.25: s = math.sin((t - 65.2) * 9); k = pul(t, 65.2, 66.25, .2); lean(pt, 5 * k * s); cab(pt, 0, 4 * k * abs(s), -5 * k * s); baja(pt, k, 26 + 24 * abs(s), 80)
    # remate · empujones en la cola, el herrero tira la maza al aire y la caza, y con el martillazo saltan todos
    if b > 12.9:
        for c, sgn, T_ in ((tp, 1, (65.35, 66.35)), (lg, -1, (65.75, 66.75))):
            if not c: continue
            for z in T_: q = vib(t, z, 1, 11, 4); lean(c, sgn * 15 * q); sube(c, bota(t, z + .03, .13, .24, .2)); mueve(c, sgn * .10 * q)
            if t > 65: sube(c, .05 * abs(math.sin((t - 65) * 8 + sgn)) * pul(t, 65.0, 68.35, .3)); lean(c, 2.5 * math.sin((t - 65) * 8 + sgn) * pul(t, 65.0, 68.35, .3))
        if sg and 65.7 < t < 68.35:
            s = kf([(0, 0), (66.15, 1, .16, 'b'), (66.6, -.5, .2, 'b'), (67.0, 1.1, .16, 'b'), (67.45, -.4, .2)], t); lean(sg, 8 * s); cab(sg, 0, 5 * s, 6 * s); R = kf([(0, [-150, 260]), (66.15, [250, -200], .16, 'b'), (66.6, [-140, 200], .2, 'b'), (67.0, [300, -120], .16, 'b'), (67.5, [240, -330], .2, 'b')], t); br(sg, pul(t, 66.1, 68.3, .15), None, R, "open", 1); sube(sg, bota(t, 66.18, .06, .18, .2) + bota(t, 67.03, .08, .2, .2))
        if t > W.H7:
            for i, (c, a) in enumerate(((sg, .34), (tp, .46), (lg, .38))):
                if c: sube(c, bota(t, W.H7 + .02 + .03 * i, a, .40, .2)); br(c, pul(t, W.H7 + .02, W.H7 + .46, .08), [320, -390], hand="open", front=0) if c is sg else 0
            if tp: gorro(S, W, tp, bota(t, W.H7 + .12, .38, .5, .2), rot=-80 * cl((t - W.H7 - .12) / .5))
def vida(S, t, W):
    {'A': t1, 'J': t2, 'B': t3}[S['name']](S, t, W); return S
