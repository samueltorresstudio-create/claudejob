"""89 · EL PATO — CLIP DE PRUEBA (22-12-2026). Dos trozos SIN VOZ (palabras a ritmo estimado, 3 por segundo):
  A = arranque (martillazos, tiros desde la selva, el sargento salta y le agarra el brazo) · B = EL DISPARO (aviso, ¡BUM!, telón, dominó, corredera)
El usuario pidió «mejora las animaciones en general y la de la escopeta sobre todo»: la boca se hunde golpe a golpe, salta en el yunque y cimbrea;
al disparar el pico se hincha, el retroceso sienta al pato, humea y luego la carga (corredera atrás, cartucho rojo que sale girando).
  python3 prueba89.py A|B frames [paso] > frames.json · python3 prueba89.py words · eventos"""
import json, sys, math, io, contextlib, os
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); sys.path.insert(0, HERE)
with contextlib.redirect_stdout(io.StringIO()): import planos89 as Q
from anim89 import *
FPS = 30; G0, D0, on = [-.66, .60, 1.0], [1, 0, 0], Q.on; QU = Q.QU
P2 = lambda L, R, hl="fist", hr="fist", fl=1, fr=1: {"L": {"d": list(L), "hand": hl, "front": fl}, "R": {"d": list(R), "hand": hr, "front": fr}}
rnd = lambda i, k=0: (math.sin(i * 127.1 + k * 311.7) * 43758.5453) % 1

# ============================== A · ARRANQUE ==============================
TA = 10.7
WA = palabras("Este soldado le aplasta la punta a su escopeta a martillazos…", .12, 3.45, 0) + palabras("con el enemigo cazándolos desde la selva.", 3.6, 5.55, 0) \
   + palabras("Su sargento le agarra el brazo:", 5.8, 7.35, 1) + palabras("«¡No los vemos ni venir…", 7.5, 8.75, 1) + palabras("y tú rompiendo la escopeta!»", 8.95, 10.35, 1)
HIT = [.30, 1.10, 1.88, 2.62, 4.72]; MD = [0, .32, .52, .70, .80, .86]
T_TIRO, T_DING, T_CAE, T_AG = 3.62, 5.02, 5.62, 6.42                 # le vuelan el casco al topo · bala en la maza · cae el sargento · le agarra
T_MIRA0, T_MIRA1 = 3.0, 4.2                                         # con las balas silbando, levanta la escopeta y mira la punta tan tranquilo
gi, gu = [.55, .80, .86], [.54, 1.18, .80]; AI, AU = 187., 80.
def maza(t):
    """s = 0 golpe … 1 arriba (se pasa un poco: impulso) → agarre y dirección"""
    nx = next((h for h in HIT if h > t), None); pv = max([h for h in HIT if h <= t], default=None)
    if nx is not None and t > nx - .13: s = 1.1 * (1 - ((t - nx + .13) / .13) ** 2.2)                          # cae acelerando
    else:
        a = pv if pv is not None else -.6; x = t - a; fin = (nx - .13 if nx else a + .85)
        reb = .13 * math.sin(math.pi * cl(x / .16)) if x < .16 else 0                                          # rebota en el hierro
        s = reb + 1.0 * ss(a + .16, max(a + .5, min(fin - .16, a + .75)), t) + (.1 * ss(fin - .16, fin, t) if nx else 0)     # sube y coge impulso
    if pv == HIT[3] and t < HIT[4] - .13:                                                                       # maza baja mientras mira la punta
        s = max(.13 * math.sin(math.pi * cl((t - pv) / .16)), 0) + .42 * ss(pv + .16, pv + .5, t) + .62 * ss(T_MIRA1 - .1, HIT[4] - .2, t) + .06 * ss(HIT[4] - .25, HIT[4] - .13, t)
    an = math.radians(AI + (AU - AI) * s) ; g = mix(gi, gu, s); g[0] += .10 * math.sin(math.pi * cl(s)); g = [g[0], g[1], g[2]]
    if pv == HIT[3]:                                                                                           # mientras mira la punta, la maza cuelga a un lado
        k = ss(T_MIRA0 - .15, T_MIRA0 + .2, t) * (1 - ss(T_MIRA1 - .25, T_MIRA1 + .05, t)); g = mix(g, [.60, .66, .70], k); an = mix(an, math.radians(-62), k)
    if t > T_DING: an += vib(t, T_DING, .22, 34, 5)
    if t > T_AG:
        k = ss(T_AG, T_AG + .16, t); g = mix(g, [.50, 1.02, .86], k); an = mix(an, math.radians(52), k); tir = .03 * math.sin((t - T_AG) * 9) * math.exp(-(t - T_AG) * 1.1); g = add(g, [tir, tir * .4, 0]); an += tir * 3 + vib(t, T_AG, .3, 22, 5)
        for z in (7.62, 8.02, 8.42, 9.15, 9.6): g = add(g, [vib(t, z, .05, 30, 7), 0, 0]); an += vib(t, z, .18, 30, 7)      # le zarandea en cada palabra
    return g, [math.cos(an), math.sin(an), .28 - .4 * cl(s)], s
def escA(t):
    m = 0; v = 0; y = 0; p = 0
    for i, h in enumerate(HIT):
        if t >= h: x = cl((t - h) / .07); m = MD[i] + (MD[i + 1] - MD[i]) * back(x, 3.2); y += bota(t, h + .02, .05); v += vib(t, h, -.035, 62, 7); p += vib(t, h + .02, .05, 26, 7)
    for z in (9.38, 9.82): y += bota(t, z, .035, .14); v += vib(t, z, -.022, 62, 7); p += vib(t, z, .04, 26, 7)
    y += bota(t, T_CAE, .07, .24); p += vib(t, T_CAE, .06, 24, 6)
    n = sum(t >= h for h in HIT); dn = [[.4, 1], [.4, 1], [1, .75], [1, 1], [1, .9], [1, 1]][n]
    P, D, U = [G0[0], G0[1] + y + .015, G0[2]], [1, p, 0], [0, .86, .50]       # un poco girada hacia la cámara: se ve cómo se ensancha
    k = back(cl((t - T_MIRA0) / .38), 1.3) * (1 - ss(T_MIRA1 - .3, T_MIRA1, t)) if t > T_MIRA0 else 0
    if k:                                                                                                      # la gira para verla por los dos lados
        gi_ = .35 * math.sin((t - T_MIRA0 - .4) * 5.2) * ss(T_MIRA0 + .4, T_MIRA0 + .6, t); P = mix(P, [-.50, .84, 1.12], k); D = mix(D, [.80, .40, .30], k); U = mix(U, [-.15 + gi_, .42, .9], k)
    return dict(k="escopeta3", p=[round(q, 4) for q in P], d=[round(q, 4) for q in D], m=round(m, 4), vib=round(v, 4), dent=dn, up=U)
def chispas(t, h, n, c=(.12, .70, 1.1), v=2.2, s=.07, sd=0):
    x = t - h; o = []
    if 0 <= x < .5:
        for i in range(n):
            a = 2 * math.pi * rnd(i, sd); q = v * (.45 + .8 * rnd(i, sd + 1)); vy = 1.0 + 2.2 * rnd(i, sd + 2)
            y = c[1] + vy * x - 4.9 * x * x; o.append(dict(k="chispa3", p=[c[0] + math.cos(a) * q * x, max(.03, y), c[2] + math.sin(a) * q * x * .6], s=round(s * (1 - x / .5) * (.6 + .8 * rnd(i, sd + 3)), 4)))
    return o
def hojas(t, h, n, c, sd=0, dur=2.4, w=2.2):
    x = t - h; o = []
    if 0 <= x < dur:
        for i in range(n):
            y = c[1] + .5 * rnd(i, sd) - .85 * x - .1 * math.sin(x * 5 + i)
            if y > .04: o.append(dict(k="hojita3", p=[c[0] + (rnd(i, sd + 1) - .5) * w + .18 * math.sin(x * 3.2 + i * 2), y, c[2] + (rnd(i, sd + 2) - .5) * 1.2], r=[x * 2.2 + i, x * 1.4 + i * 2, .8 * math.sin(x * 3.2 + i)], s=.95))
    return o
KA = [(0, (.80, 1.95, 3.25), (.04, .90, .55), 55), (1.6, (.62, 1.98, 3.65), (.0, .94, .5), 53), (2.9, (.30, 1.90, 4.0), (-.14, 1.04, .5), 50), (3.6, (.0, 1.75, 4.15), (-.28, 1.12, .4), 49), (4.4, (-.05, 1.85, 5.0), (-.22, 1.1, .3), 47),
      (5.2, (.15, 1.85, 5.95), (.0, 1.1, .2), 45), (6.3, (.62, 1.75, 6.0), (.42, 1.12, .25), 44), (7.7, (.80, 1.70, 5.5), (.52, 1.2, .28), 44), (8.6, (.80, 1.78, 5.2), (.43, 1.2, .3), 45), (9.5, (.78, 2.05, 4.5), (.44, 1.02, .5), 50), (TA, (.70, 2.0, 4.35), (.43, 1.04, .5), 50)]
def gait(dist, Ls, st, lift):
    q = dist / (2 * Ls); out = {}
    for sd, off in (("L", 0.), ("R", .5)):
        u = (q + off) % 1
        if u < st: rel, h = Ls * st - 2 * Ls * st * (u / st), 0.
        else: v = (u - st) / (1 - st); rel = -Ls * st + 2 * Ls * st * v * v * (3 - 2 * v) - .35 * Ls * math.sin(math.pi * v); h = lift * math.sin(math.pi * v) ** .8
        out[sd] = [round(rel, 3), round(h, 3)]
    return out, q
def pato_A(t):
    g, d, s = maza(t); e = escA(t); b = sum(math.exp(-(t - h) * 9) for h in HIT if t >= h)
    agarrado = ss(T_AG, T_AG + .15, t)
    lean = -9 * s + 6 * (1 - s) + 0; lean = lean * (1 - agarrado) + (-2 * agarrado + vib(t, T_AG, 7, 18, 4))
    for z in (7.62, 8.02, 8.42, 9.15, 9.6): lean += vib(t, z, 12, 21, 5)
    ZR = (7.62, 8.02, 8.42, 9.15, 9.6); zz = sum(math.exp(-(t - z) * 7) for z in ZR if t >= z); hop = max([bota(t, z, .07, .16, .2) for z in ZR])
    sr = maza(max(0, t - .07))[2]                                                                   # la cabeza va con retraso
    c = dict(who="pt", id="pt", foot=[-.05, .35], air=round(hop, 3), lean=lean, head=[0, 16 - 14 * sr + 10 * b, 7 - 12 * sr], look=[6, 20 - 4 * s], squash=round(.09 * b, 3),
             legIK={"hip": [0, 30 + 34 * (1 - s) + 24 * b], "L": [-120, 0], "R": [120, 0], "kneeOut": .5}, pose=P2((60, 200), (200, -60)), reach=dict(R=add(g, [0, 0, 0]), L=on(e['p'], e['d'], .15, .02)))
    if T_MIRA0 < t < T_MIRA1: q = ss(T_MIRA0, T_MIRA0 + .3, t) * (1 - ss(T_MIRA1 - .25, T_MIRA1, t)); c['head'] = mix(c['head'], [6, 10, 9], q); c['look'] = mix(c['look'], [14, 12], q); c['lean'] = mix(lean, 3, q)
    c.update(cara([(0, "k_esfuerzo"), (.62, "k_chulo"), (.95, "k_esfuerzo"), (2.9, "k_chulo"), (3.75, "k_contento"), (4.4, "k_esfuerzo"), (4.95, "k_chulo"), (T_AG, "k_sorpresa"), (T_AG + .5, "k_chulo")], t))
    if t > T_AG: c['look'] = kf([(0, [6, 18]), (T_AG, [14, -4], .1), (T_AG + .7, [6, 20], .2), (8.5, [-10, 4], .15), (9.1, [6, 20], .15)], t); c['head'] = [0, 8, kf([(0, 0), (T_AG, 8, .2, 'b'), (T_AG + .7, 4, .25), (8.5, -5, .25, 'b'), (9.1, 5, .25, 'b')], t) + sum(vib(t - .05, z, -13, 20, 4.5) for z in ZR)]
    if any(a < t < a + .12 for a in (3.2, 5.3, 7.3, 9.0, 10.2)): c['blink'] = 1
    return c
def topo_A(t):
    y = kf([(0, 60), (T_TIRO, 10, .08, 'b'), (T_TIRO + .35, 210, .16, 'a'), (4.9, 90, .3, 'b'), (T_DING, 210, .12, 'a'), (6.1, 80, .3, 'b')], t)   # cadera: abajo = agachado
    c = dict(who="tp", id="tp", foot=[-1.22, -1.5], legIK={"hip": [0, y], "L": [-70, 0], "R": [70, 0], "kneeOut": .7}, look=kf([(0, [-6, -4]), (1.1, [10, 4], .15), (T_TIRO, [6, -10], .1), (4.9, [0, -16], .1), (6.1, [14, 0], .15)], t),
             head=[0, 0, kf([(0, -4), (1.12, 5, .3, 'b'), (2.0, -4, .3), (T_TIRO, 14, .12, 'b'), (4.2, 0, .3), (4.95, -8, .2, 'b'), (6.2, 7, .3, 'b'), (8.6, -4, .3)], t)], squash=round(.12 * math.exp(-(t - T_TIRO - .35) * 6) if t > T_TIRO + .35 else 0, 3))
    A, S = [(300, -330), (330, -300)], [(-60, -330), (-60, -330)]; q = ss(T_TIRO, T_TIRO + .12, t) * (1 - ss(T_TIRO + .35, T_TIRO + .5, t)); k = ss(T_TIRO + .38, T_TIRO + .52, t); B = [(20, 330), (20, 330)]
    f = lambda j: mix(mix(list(B[j]), list(A[j]), q), list(S[j]), k); c['pose'] = P2(f(0), f(1), "open", "open", int(k > .5), int(k > .5))
    c.update(cara([(0, "k_chulo"), (T_TIRO, "k_sorpresa")], t)); o = [c]
    if t > 5.16:                                                                                               # sale corriendo con los brazos en alto
        x = t - 5.16; ds = 3.6 * x * min(1, .35 + x * 1.6); ft, ph = gait(ds, .5, .36, .24); w = math.sin(ph * 2 * math.pi)
        if ds > 3.4: o = []
        c.pop('legIK'); c.update(foot=[-1.22 - ds, -1.5], runW=dict(d=[-1, 0], L=ft['L'], R=ft['R']), legIK={"hip": [0, 30 + 22 * abs(w)], "kneeOut": .45}, air=round(.06 * abs(math.cos(ph * 2 * math.pi)), 3), lean=-13 + 3 * w, head=[0, 6 * abs(w), 4 * w], look=[-12, 0], pose=P2((250 + 40 * w, -400), (250 - 40 * w, -400), "open", "open", 0, 0), squash=0)
    if t >= T_TIRO:
        c['noHat'] = 1; x = t - T_TIRO; h = dict(who="tp", hatOf="tp", id="casc", face="k_chulo", foot=[-1.30 - .55 * x, 1.62 + 2.75 * x - 2.6 * x * x, -1.5 + .35 * x], rot=-380 * x)
        if h['foot'][1] > .2 and x < 1.4: o.append(h)
    return o
def sargento_A(t):
    t0 = T_CAE - .62
    if t < t0: return []
    u = cl((t - t0) / .62); x = 2.75 - 1.55 * u; z = -.9 + 1.15 * u; air = max(0, 4 * .85 * u * (1 - u)); q = math.exp(-(t - T_CAE) * 7) if t >= T_CAE else 0
    ag = ss(T_AG - .2, T_AG, t); G = sum(math.exp(-(t - z_) * 5) for z_ in (7.62, 8.02, 8.42, 9.15, 9.6) if t >= z_)
    c = dict(who="sg", id="sg", foot=[round(x, 3), round(z, 3)], air=round(air, 3), lean=kf([(0, 16), (T_CAE, -4, .15), (T_AG - .3, 4, .12), (T_AG - .15, -8, .15, 'b'), (7.4, -3, .2), (7.6, -9, .1, 'b'), (8.55, 1, .25), (8.95, -8, .14, 'b')], t), squash=round(.2 * q + .03 * min(1, G), 3), look=kf([(0, [-14, 10]), (7.95, [-10, -14], .1), (8.8, [-14, 14], .1)], t),
             head=[-8 * ag, 4 + 7 * min(1, G), kf([(0, 6), (T_CAE, -6, .15, 'b'), (7.6, -11, .12, 'b'), (8.0, 2, .15, 'b'), (8.95, -8, .12, 'b'), (9.6, -5, .15, 'b')], t)],
             legIK={"hip": [0, (70 if t < T_CAE else 15 + 130 * q + 120 * math.exp(-((t - 8.28) / .11) ** 2))], "L": [-60, -90 * (1 - u) if t < T_CAE else 0], "R": [60, -30 * (1 - u) if t < T_CAE else 0], "kneeOut": .5})
    R = kf([(0, [330, -300]), (T_CAE, [260, 80], .15, 'b'), (7.6, [250, -420], .16, 'b'), (8.05, [300, -330], .1, 'b'), (8.4, [240, -430], .12, 'b'), (8.8, [230, -120], .18, 'b'), (9.2, [270, -230], .12, 'b'), (9.45, [230, -110], .12, 'b'), (9.7, [270, -230], .12, 'b'), (9.95, [120, 260], .25, 'b')], t); L = mix([300, -300], [200, 60], ss(T_CAE - .05, T_CAE + .1, t))
    c['pose'] = P2(L, R, "fist", "point" if 7.6 < t < 8.8 else "fist", 1, 1)
    if ag > .5: g, d, s = maza(t); c['reach'] = dict(L=add(g, [-.13, .06, -.06]))                       # le coge la muñeca
    c.update(cara([(0, "k_rabia")], t))
    if t > 8.85:                                                                                               # le señala la punta y le da dos toques: la escopeta tiembla
        y_ = .84 + .16 * math.exp(-((t - 9.28) / .09) ** 2) + .14 * math.exp(-((t - 9.72) / .09) ** 2); A_ = add(g, [-.13, .06, -.06]); c['reach'] = dict(L=mix(A_, [.42, y_, 1.10], ss(8.85, 9.08, t))); c['pose']['L']['hand'] = 'point'
    on_ = [w for w in WA if w[3] == 1 and w[0] - .02 <= t <= w[1] and w[0] > 7.4]; c['talk'] = round(.35 + .6 * abs(math.sin(t * 13.5)), 2) if on_ else 0
    return [c]
def stateA(t):
    p, l, f = camara(KA, t); a = sum(k * math.exp(-(t - h) * 9) for h, k in [(h, .022) for h in HIT] + [(T_CAE, .04), (T_TIRO, .02), (T_DING, .015)] if t >= h)
    p = [p[0] + .014 * N(t * .6) + a * math.sin(t * 71), p[1] + .012 * N(t * .5, 1) + a * math.cos(t * 63), p[2]]; l = [l[0] + a * .5 * math.sin(t * 71), l[1] + a * .5 * math.cos(t * 63), l[2]]
    g, d, s = maza(t); o = [escA(t), dict(k="maza3", p=g, d=d)]; fx = []; S = dict(name="A", p=p, l=l, fov=f, t=t, mood="selva")
    for i, h in enumerate(HIT):
        x = t - h; o += chispas(t, h, 16, sd=i * 5)
        if 0 <= x < .10: fx.append(dict(t="chispa", p=[.12, .67, 1.16], r=[34, 62, 44, 24][min(3, int(x * 30 + .01))]))
        if 0 <= x < .16: S['flash'], S['flashP'] = round(1.3 * (1 - x / .16), 3), [.15, 1.0, 1.7]
        o += hojas(t, h + .1, 3, [-.1 + .5 * (i % 2), 2.6, -.4], sd=i * 7)
        if 0 <= x < .5: o += [dict(k="polvo3", p=[.1 + sg * (.45 + .5 * x), .12 + .15 * x, 1.25], s=round(.2 + .5 * x, 3), o=round(.55 * (1 - x / .5), 3)) for sg in (-1, 1)]
    # tiros desde la selva: fogonazo entre las hojas, trazadora y golpe
    TIR = [(T_TIRO, [-1.05, 2.0, -6.0], [-1.28, 1.72, -1.4]), (4.02, [1.5, 1.5, -6.0], [1.9, 1.0, 3.0]), (T_DING, [1.6, 1.9, -6.0], None), (5.3, [-1.7, 1.5, -6.0], [-2.3, .75, -1.6]), (7.18, [.05, 2.35, -6.0], [.35, 1.95, 2.5]), (8.2, [-2.2, 1.9, -6.0], [-1.3, 1.7, 2.5])]
    for i, (h, A, B) in enumerate(TIR):
        if B is None: G, D, _ = maza(h); B = add(G, D, .43)
        x = t - h
        if -.10 <= x < .04: fx.append(dict(t="disparo", p=A, p2=B, r=54 if x < 0 else 34, occ=1, occT=2))
        if -.08 <= x < .02: k = (x + .08) / .08; fx.append(dict(t="traz", a3=mix(A, B, cl(k)), b3=mix(A, B, cl(k - .55)), w=6))
        if 0 <= x < .1 and B[2] < 1.2: fx.append(dict(t="chispa", p=B, r=30 if h == T_DING else 22))
        if B[2] < 1.2: o += chispas(t, h, 9, B, 1.6, .06, sd=40 + i)
        o += hojas(t, h - .08, 4, [A[0], A[1] + .1, A[2] + .5], sd=60 + i, w=.7, dur=1.8)
    x = t - 3.72                                                                                               # sopla la punta: nubecita
    if 0 <= x < .5: b_ = on(escA(3.72)['p'], escA(3.72)['d'], .95, .02); o += [dict(k="polvo3", p=add(b_, [.12 * k_ + .7 * x, .05 + .25 * x, .05]), s=round(.10 + .35 * x, 3), o=round(.8 * (1 - x / .5), 3)) for k_ in range(3)]
    x = t - T_CAE
    if 0 <= x < .6: o += [dict(k="polvo3", p=[1.2 + sg * (.25 + .9 * x), .1 + .25 * x, .5], s=round(.3 + .7 * x, 3), o=round(.7 * (1 - x / .6), 3)) for sg in (-1, -.4, .4, 1)]
    if 7.5 < t < 8.75 or 8.95 < t < 10.3: k = (t * 1.6) % 1; fx.append(dict(t="vapor", p=[1.12, 2.36 + .12 * k, .25], r=16 + 16 * k))
    if t < 5.2: o.append(dict(k="humo3", p=[2.4, 1.0, 3.6], s=.3))
    S['chars'] = [pato_A(t)] + topo_A(t) + sargento_A(t); S['obj3'] = o; S['fx'] = fx
    return S

# ============================== B · EL DISPARO ==============================
TB = 9.7
WB = palabras("El pato escucha…", .1, 1.0, 13) + palabras("y cruje una rama.", 1.15, 2.1, 13) + [[3.33, 3.9, "¡BUM!", 14]] + palabras("Un solo disparo barre la selva de lado a lado…", 4.05, 6.15, 14) + palabras("y caen los cinco.", 6.35, 7.4, 14)
T_RAMA, T_OJO, T_ALZA, T_BUM = 1.55, 2.0, 2.15, 3.35; T_LLEGA = 4.02; T_DOM = 6.35; T_CLAC = 8.5
gR, dR = [.30, .70, -2.65], [.18, -.85, -.1]                                           # descansando, boca abajo
gA, dA = [.34, .86, -2.50], [-.16, .03, -1]                                            # encarada
def slow(t): return t if t < T_BUM else T_BUM + (t - T_BUM)                            # reloj del pato
def pz(t):                                                                             # el retroceso lo lleva hacia atrás y lo sienta
    u = cl((t - T_BUM - .03) / .52); return -2.35 + .75 * (1 - (1 - u) ** 2)
def sienta(t): return ss(T_BUM + .12, T_BUM + .55, t)
def escB(t):
    k = back(cl((t - T_ALZA) / .3), 1.9) if t > T_ALZA else 0; p = mix(gR, gA, k); d = mix(dR, dA, k); p[1] += .12 * math.sin(math.pi * cl(k)); up = mix([0, .1, -1], [0, 1, 0], cl(k)) ; m = 1; q = 0; bk = 0; bo = 0
    if t < T_ALZA: d = add(d, [.01 * math.sin(t * 2), 0, 0])
    if T_OJO + .6 < t < T_BUM: p = add(p, [.004 * math.sin(t * 70), .003 * math.cos(t * 83), 0]); p[2] += .05 * ss(T_BUM - .4, T_BUM - .05, t)          # aprieta: tiembla y se recoge
    if t >= T_BUM:
        x = t - T_BUM; q = math.exp(-x * 4.5) * ss(.02, .14, x); z = pz(t) + .30 - 0
        S = sienta(t); F_ = t > 5.6; lap = [.18, .56, pz(t) + .50] if F_ else [.10, .56, pz(t) + .26]; LD = [-.84, .40, .06] if F_ else [.62, .62, -.34];  p = mix(add(gA, [0, .08 * q, .22 * q + (pz(t) + 2.35)]), lap, S); d = mix([-.16 + .25 * q, .03 + .75 * q, -1], LD, S); bk = math.exp(-x * 9) * min(1, x / .02) + .35 * max(0, math.sin(x * 40)) * math.exp(-x * 5)
        bo = kf([(0, 0), (T_CLAC, 1, .1, 'b'), (T_CLAC + .3, 0, .1, 'b')], t); d = add(d, [0, vib(t, T_CLAC, .10, 30, 9) + vib(t, T_CLAC + .3, -.08, 30, 9), 0]); up = mix([0, 1, 0], [.1, .74, .67] if F_ else [.1, .5, .9], S)
    return dict(k="escopeta3", p=[round(v, 4) for v in p], d=[round(v, 4) for v in d], up=up, m=1, vib=round(vib(t, T_BUM, .05, 55, 5), 4), boca=round(bk, 3), bomba=round(bo, 3))
def boca(e): return on(e['p'], e['d'], .92, .02)
def pato_B(t):
    e = escB(t); S = sienta(t) if t >= T_BUM else 0; x = t - T_BUM; q = math.exp(-x * 5) if x >= 0 else 0; al = ss(T_ALZA, T_ALZA + .25, t)
    air = .30 * math.sin(math.pi * cl((x - .03) / .52)) if 0 <= x else 0; b = math.exp(-(x - .55) * 7) if x > .55 else 0
    c = dict(who="pt", id="pt", foot=[0, round(pz(t) if x >= 0 else -2.35, 3)], air=round(max(0, air), 3), squash=round(.05 * ss(T_BUM - .4, T_BUM - .05, t) * (x < 0) + .2 * b, 3))
    hip = 30 * al + 440 * S if x >= 0 else 40 * al + 14 * ss(T_BUM - .4, T_BUM, t)
    c['legIK'] = {"hip": [0, hip - 0], "L": [-60 - 60 * al - 90 * S, -260 * math.sin(math.pi * S)], "R": [60 + 60 * al + 90 * S, -200 * math.sin(math.pi * S)], "kneeOut": .4}
    c['lean'] = kf([(0, 0), (T_RAMA, 5, .15, 'b'), (T_ALZA, -4, .1), (T_ALZA + .1, 6, .2, 'b'), (T_BUM, -24, .1), (T_BUM + .5, 5, .2, 'b'), (T_BUM + .8, 0, .3)], t); c['head'] = [0, kf([(0, 0), (T_ALZA, 14, .2, 'b'), (T_BUM, -20, .08), (T_BUM + .55, 26, .12, 'b'), (T_BUM + .8, 0, .3)], t), kf([(0, 4), (.5, 9, .4), (T_RAMA, -7, .12, 'b'), (T_ALZA, 5, .2, 'b'), (T_BUM, -12, .1), (T_BUM + .55, 6, .2, 'b'), (7.8, -4, .3, 'b'), (8.95, 7, .3, 'b')], t)]
    lo = mix([20, -420], [120, 100], al); c['pose'] = P2((40, 300), lo, "fist", "open" if al < .3 else "fist", 1, 1)
    h = Q.coge(e['p'], e['d']); hb = on(e['p'], e['d'], .42 - .13 * e['bomba'], -.05)
    c['reach'] = dict(L=[e['p'][0], e['p'][1] - .04, e['p'][2]]) if t < T_ALZA else dict(L=h['R'], R=hb) if False else dict(R=h['R'], L=hb)
    if t > 5.6: c['reach'] = dict(R=on(e['p'], e['d'], -.02, -.10), L=on(e['p'], e['d'], .42 - .15 * e['bomba'], -.13))      # los puños asoman por debajo: uno en la empuñadura y otro tirando de la corredera
    if t < T_ALZA: c['reach'] = dict(L=[e['p'][0], e['p'][1] - .04, e['p'][2]])
    c.update(cara([(0, "k_contento"), (T_OJO, "k_sorpresa"), (T_ALZA + .1, "k_rabia"), (T_BUM, "k_esfuerzo"), (T_BUM + .55, "k_sorpresa"), (7.7, "k_chulo"), (T_CLAC + .45, "k_contento")], t)); c['look'] = kf([(0, [0, 0]), (T_OJO, [-14, 0], .1), (T_ALZA, [-4, 2], .15), (T_BUM + .6, [0, -8], .2), (7.8, [-8, 14], .2), (8.95, [4, 0], .15)], t)
    return c
def otros_B(t):
    x = t - T_BUM; q = math.exp(-x * 4) if x > 0 else 0; o = []; s_ = kf([(0, 0), (T_RAMA, .55, .15, 'b'), (T_BUM + .05, 1.0, .1, 'b')], t); w = lambda a, b: mix(list(a), list(b), s_)
    if 3.0 < t < 7.001: return []                                                            # fuera de plano: que no asomen cortados por una esquina
    for i, (who, X, Z) in enumerate((("sg", -1.05, -.75), ("tp", .92, -.35))):
        if who == 'tp' and 2.6 < t < 5.6: continue
        if who == 'tp' and t < 5.6: X, Z = .95, 1.3
        if t >= 5.6: X, Z = (-.86, -2.15) if who == 'sg' else (.84, -2.05)                 # al final, un paso por detrás: la escopeta queda delante y grande
        c = dict(who=who, id=who, foot=[X, Z], lean=vib(t, T_BUM + .05 + i * .05, (-1) ** i * 9, 12, 2.6) + 1.2 * N(t, i), head=[0, 0, 4 * N(t * .8, i * 3)], look=[-6 + 5 * math.sin(math.floor(t / 1.1) * 7 + i), 0], squash=round(.12 * q, 3), air=round(bota(t, T_BUM + .03 + .05 * i, .16, .3), 3))
        c['pose'] = P2(w((-120, -150), (320, -400)), w((-120, -150), (320, -400)), "open" if s_ > .6 else "fist", "open" if s_ > .6 else "fist", int(s_ < .8), int(s_ < .8)); kb = ss(8.05 + .5 * i, 8.4 + .5 * i, t)
        if kb: c['pose'] = P2(mix([320, -400], [-10, 470], kb), mix([320, -400], [-10, 470], kb), "open", "open", 0, 0)
        if t > 7.0:                                                                          # entran corriendo desde los lados y frenan junto al pato (el pie de apoyo, clavado)
            sg = 1 if i == 0 else -1; te = 7.0 + .12 * i; u = cl((t - te) / .85); L_ = 2.3; ds = L_ * (1 - (1 - u) ** 1.8); X0 = X; c['foot'] = [round(X0 - sg * (L_ - ds), 3), Z]
            if u < 1:
                ft, ph = gait(ds, .5, .36, .24); w_ = math.sin(ph * 2 * math.pi); f_ = 1 - ss(.7, 1, u); g_ = lambda v: [round(v[0] * f_ + (0 if f_ else 0), 3), round(v[1] * f_, 3)]
                c.update(runW=dict(d=[sg, 0], L=ft['L'], R=ft['R']) if u < .86 else None, legIK={"hip": [0, (30 + 22 * abs(w_)) * f_], "kneeOut": .45} if u < .86 else {"hip": [0, 40 * (1 - u) / .14], "L": [-60, 0], "R": [60, 0], "kneeOut": .45}, air=round(.05 * abs(math.cos(ph * 2 * math.pi)) * f_, 3))
                if not c['runW']: c.pop('runW')
            c['lean'] = sg * (11 * (1 - ss(.55, .8, u))) - sg * 8 * math.exp(-(t - te - .8) * 5) * math.sin((t - te - .8) * 13) * (t > te + .8) + 1.2 * N(t, i)
        c.update(cara([(0, "k_sorpresa"), (8.2 + .5 * i, "k_contento" if i else "k_chulo")], t)); o.append(c)
    return o
CTX = [-.62, -.12, .46, .98, 1.55]
def cinco_B(t):
    if t < T_LLEGA + .1: return []
    o = []; ap = T_LLEGA + .42
    for i, (w, x0) in enumerate(Q.FILA):
        tc = T_DOM + (4 - i) * .13; u = cl((t - tc) / .5); a = -86 * (1 - math.cos(u * math.pi / 2)) ** 1.0 if t > tc else 0; a += (vib(t, tc + .5, 7, 16, 6) if t > tc + .5 else 0)
        sw = vib(t, ap + .06 * i, 6, 13, 2.2) + 1.3 * N(t * 1.1, i) if t < tc else 0
        emp = ss(ap, ap + .15, t); mir = kf([(0, [0, 0]), (ap + .55, [(-1) ** i * 14, 2], .12), (ap + 1.15, [(-1) ** (i + 1) * 12, 2], .12), (ap + 1.7, [0, 12], .15)], t)
        c = dict(who=w, id=w, foot=[round(x0 + (CTX[i] - x0) * (u * u), 3), round((-.4 if w == 'v3' else -.85) * (1 - back(cl((t - T_LLEGA - .12 - .03 * i) / .4), 1.4)), 3), round(Q.EZ + .02 * i, 3)], rot=round(a, 2), lean=sw if u == 0 else 0, air=round(bota(t, ap + .05 * i, .10, .22) * (t < tc), 3), look=mir, head=[0, 0, 5 * math.sin(math.floor((t - ap) / .55) * 5 + i) * emp * .6])
        up = [320, -400]; c['pose'] = P2(mix([-10, 470], up, back(emp) * (1 if i % 2 == 0 else .15)) if t < tc else mix([-10, 470], up, back(cl((t - tc) / .2))), mix([-10, 470], up, back(emp) * (1 if i % 2 == 0 else .15)) if t < tc else mix([-10, 470], up, back(cl((t - tc) / .2))), "open", "open", 0, 0)
        c.update(cara([(0, "k_chulo"), (ap, "k_sorpresa")], t)); hat = w in ("v1", "v3", "v5") and t > tc + .16
        if hat:
            c['noHat'] = 1; y = t - tc - .16; X = x0 - .5 - (.9 + .3 * (i % 3)) * y * (1 if y < .8 else .8 / y); Y = Q.HH[w] * .9 + 2.0 * y - 5.2 * y * y
            gy = .16; Y = Y if Y > gy else gy + bota(t, tc + .16 + .85, .12, .25); o.append(dict(who=w, hatOf=w, id="h" + w, face="k_chulo", foot=[round(X, 3), round(max(gy, Y), 3), Q.EZ + .5 + .1 * i], rot=round(-420 * min(y, 1.0), 1)))
        o.append(c)
    return o
KB = [(0, (-.25, 1.62, -7.0), (.0, 1.10, -2.35), 43), (1.3, (.35, 1.58, -6.5), (.0, 1.14, -2.35), 42), (2.0, (1.9, 1.75, -5.8), (.0, 1.12, -2.4), 43), (2.55, (3.75, 2.25, -3.5), (-.02, 1.05, -2.5), 46), (3.0, (3.75, 2.8, -.5), (-.08, 1.0, -2.75), 48),
      (3.4, (2.65, 2.95, 1.45), (-.27, .84, -3.05), 53), (3.85, (2.2, 3.05, 1.8), (-.42, .66, -3.3), 54), (4.4, (1.15, 2.85, .8), (-.08, .92, -6.2), 52), (5.0, (.35, 2.45, -.8), (-.05, 1.14, -8.1), 49), (5.7, (.0, 2.25, -1.55), (-.05, 1.12, Q.EZ), 47), (6.35, (-.15, 2.25, -1.5), (-.22, 1.02, Q.EZ), 48), (7.2, (-.2, 2.8, .8), (-.4, .85, -7.4), 49),
      (8.05, (.12, 2.25, 3.3), (-.04, .74, -1.8), 47), (8.5, (.16, 1.95, 2.75), (-.04, .80, -1.5), 47), (TB, (.24, 1.75, 2.5), (-.03, .84, -1.4), 47)]
def stateB(t):
    p, l, f = camara(KB, t); x = t - T_BUM; a = (.11 * math.exp(-x * 5) if x >= 0 else 0) + (.03 * math.exp(-(t - T_LLEGA) * 5) if t > T_LLEGA else 0) + sum(.012 * math.exp(-(t - T_DOM - .5 - .13 * i) * 9) for i in range(5) if t > T_DOM + .5 + .13 * i) + sum(.015 * math.exp(-(t - z) * 10) for z in (T_CLAC, T_CLAC + .3) if t > z)
    p = [p[0] + .012 * N(t * .6, 5) + a * math.sin(t * 67), p[1] + .01 * N(t * .5, 6) + a * math.cos(t * 59), p[2]]; l = [l[0] + a * .6 * math.sin(t * 67), l[1] + a * .6 * math.cos(t * 59), l[2]]
    e = escB(t); o = [e]; fx = []; S = dict(name="B", p=p, l=l, fov=f, t=t, mood="selva", brisa=round(1 - .95 * ss(T_RAMA + .2, T_OJO + .4, t) + ss(T_LLEGA + 1, T_LLEGA + 2, t), 3))
    if t < 2.6: S['hide'] = ["telon", "tallos"]                                          # la cámara está metida en la selva: fuera las matas que la taparían
    if t < T_BUM:                                                                       # la hoja del aviso: pasa por delante de su cara
        y = t - .55
        if y > 0: o.append(dict(k="hojita3", p=[-.55 + .22 * math.sin(y * 3.1), max(.05, 2.15 - .62 * y), -3.0], r=[1.1 + y * 1.3, .3 + y, .7 * math.sin(y * 3.1)], s=.95))
    else:
        bm = on(gA, dA, .92, .02); D = [-.10, 0, -1]; b0 = boca(e) if x < .12 else boca(escB(T_BUM + .12))                 # el fogonazo sale de la boca, no del aire
        if x < .5: r = .7 + 1.9 * (1 - (1 - cl(x / .10)) ** 3); o.append(dict(k="abanico3", p=b0, d=D, r=round(r, 3), a=.80, o=round(1 - ss(.12, .30, x), 3), seed=int(x * 30) % 3)); S['flash'], S['flashP'] = round(4.6 * math.exp(-x * 8), 3), [bm[0], bm[1] + .8, bm[2] - .5]
        # perdigones a cámara lenta: salen rápidos, se ven volar en línea y siegan las hojas
        rr = .5 + 3.05 * lin(0, T_LLEGA - T_BUM, x) ** .8 + 3.6 * max(0, t - T_LLEGA)
        if x < T_LLEGA - T_BUM + .5: op = 1 - ss(T_LLEGA + .12, T_LLEGA + .45, t); o += [dict(k="perdigones3", p=bm, d=D, r=round(rr, 3), a=.80, tr=1.3, hot=.35 * op, ps=round(1.15 * max(.01, op), 3), o=op), dict(k="ondaP3", p=bm, d=D, r=round(rr + .25, 3), o=round(.9 * op, 3))]
        if x < 1.1: o += [dict(k="humo3", p=[bm[0] + (.5 * rnd(i) - .25) + (-.12) * 2.2 * (1 - math.exp(-x * 3)) * (i / 7), bm[1] + .12 * rnd(i, 1) + .35 * x, bm[2] - 1.6 * (1 - math.exp(-x * 3)) * (i / 7)], s=round(.28 + .55 * (1 - math.exp(-x * 2)) * (.6 + .6 * rnd(i, 2)), 3), o=round(.4 * (1 - x / 1.1) * min(1, x / .1), 3)) for i in range(9)]
        o += chispas(t, T_BUM, 16, bm, 3.2, .07, 90)
        b = boca(e)                                                                     # hilillo de humo que sale del pico
        if x > .8: o += [dict(k="humo3", p=[b[0] + .05 * math.sin(t * 3 + i * 1.3) * i * .5, b[1] + .05 + .17 * (i + (t * 1.7) % 1), b[2]], s=round(.10 + .045 * (i + (t * 1.7) % 1), 3), o=round(.5 * (1 - (i + (t * 1.7) % 1) / 6), 3)) for i in range(6)]
        z = x - .55
        if 0 <= z < .6: o += [dict(k="polvo3", p=[sg * (.2 + .9 * z), .1 + .25 * z, pz(t) + .1], s=round(.3 + .7 * z, 3), o=round(.7 * (1 - z / .6), 3)) for sg in (-1, -.4, .4, 1)]
    if t > T_LLEGA:
        y = t - T_LLEGA; S['telon'] = round(.30 * y if y < .5 else .15 + (y - .5) * 1.05, 4)                     # medio segundo a cámara lenta y luego se desploma
        for i in range(26):
            vx = (rnd(i, 7) - .5) * 1.6; vy = 1.1 + 1.6 * rnd(i, 8); q = y * (.55 if y < .5 else 1) ; X = (rnd(i, 9) - .5) * 5 + vx * q; Y = 1.1 + .8 * rnd(i, 10) + vy * q - 1.35 * q * q
            if Y > .1: o.append(dict(k="hojita3", p=[X, Y, -6.0 + .9 * rnd(i, 11)], r=[q * 4 + i, q * 3 + i * 2, q * 2 + i], s=1.15))
    for i in range(5):
        z = t - T_DOM - (4 - i) * .13 - .48
        if 0 <= z < .5: fx.append(dict(t="polvo", p=[Q.FILA[i][1] - .9, .12, Q.EZ + .5], r=12 + 26 * z))
    z = t - T_CLAC - .06                                                                # cartucho rojo gastado: sale girando hacia la cámara
    if z > 0:
        ec = escB(T_CLAC + .06); c0 = on(ec['p'], ec['d'], .16, .05); q = min(z, .92); Y = c0[1] + 2.6 * q - 4.4 * q * q; X = c0[0] + .75 * q; Z = c0[2] + 1.25 * q
        o.append(dict(k="cartucho3", p=[X, max(.05, Y), Z], r=[q * 13, q * 4, q * 9] if z < .92 else [1.5, .4, .3], s=1.5))
        if z < .7: o += [dict(k="humo3", p=[c0[0] + .5 * q * (1 - k * .12), c0[1] + max(-.3, 2.6 * q - 4.4 * q * q) * (1 - k * .12), c0[2] + 1.0 * q * (1 - k * .12)], s=.10, o=round(.4 * (1 - z / .7), 3)) for k in range(4)]
    vz = [l[i] - p[i] for i in range(3)]; nv = math.dist(l, p)                              # nadie pegado a la cámara ni detrás (se proyecta gigante y atasca el dibujo)
    S['chars'] = [c for c in [pato_B(t)] + otros_B(t) + cinco_B(t) if sum(v * (q - w) for v, q, w in zip(vz, [c['foot'][0], .9, c['foot'][-1]], p)) / nv > 1.1]; S['obj3'] = o; S['fx'] = fx
    return S

if __name__ == '__main__':
    P, m = sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else 'frames'; ST, T, W = (stateA, TA, WA) if P == 'A' else (stateB, TB, WB)
    if m == 'words': json.dump(W, sys.stdout, ensure_ascii=False)
    else:
        st = int(sys.argv[3]) if len(sys.argv) > 3 else 1; out = []
        for i in range(0, int(T * FPS), st): s = ST(i / FPS); s['idx'] = i; out.append(s)
        json.dump(out, sys.stdout, separators=(',', ':'))
