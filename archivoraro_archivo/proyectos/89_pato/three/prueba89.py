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
LIFT, POSA, MIRA2 = {}, set(), []                                     # vídeo entero (video89.py): golpe n → cuándo la levanta del suelo · golpes tras los que se queda apoyada · otras veces que levanta la escopeta para mirarla
PX = -.32                                                           # el pato, un paso a la izquierda: la punta le queda al alcance de la maza
# ---- LA MAZA (v2) ---- a dos manos, arco por encima de la cabeza. Las manos mandan y la cabeza de hierro va con retraso (pesa).
ML = .56; IMP = [.13, .815, 1.0]; FI = .345                          # mango · centro de la cabeza en el golpe (la cara plana sobre la punta) · el mango va un poco hacia cámara
T_BAJA, T_SUELO = 5.28, 5.68                                        # al caer el sargento, la maza baja al suelo y se queda apoyada
def dirM(a): a = math.radians(a); c, s_ = math.cos(a), math.sin(a); cf, sf = math.cos(FI), math.sin(FI); return [c * cf, s_, c * sf], [-s_ * cf, c, -s_ * sf]
A0, A1 = -2., 138.; H0 = add(IMP, dirM(A0)[0], -ML); H1 = [PX - .06, 1.98, .74]; HS, AS = [.50, .625, .70], -74.      # manos y ángulo: golpe · arriba · apoyada en el suelo
def bez(k, cx): c = [cx, 1.34, .92]; return [(1 - k) ** 2 * p + 2 * k * (1 - k) * q + k * k * r for p, q, r in zip(H0, c, H1)]
def maza(t):
    """→ manos (la de abajo), dirección, s = 0 golpe … 1 arriba, arriba-del-hierro, separación de la otra mano"""
    nx = next((h for h in HIT if h > t), None); pv = max([h for h in HIT if h <= t], default=None); C = .15; cx = .82; k = 0; km = 0; ip = HIT.index(pv) if pv is not None else -1; tl = LIFT.get(ip)
    if ip >= 4 and (tl is None or t < tl): nx = None                                             # sigue apoyada en el suelo hasta que la vuelve a levantar
    if nx is not None and t > nx - C: w = (t - nx + C) / C; hs = 1 - w ** 1.7; as_ = 1.06 - 1.06 * w ** 2.5; cx = .72                         # cae: tiran las manos, la cabeza sale tarde y llega a tope
    elif pv is None: hs, as_ = 1, 1.06 - .04 * math.cos(t * 9)
    else:
        x = t - pv; reb = math.sin(math.pi * cl(x / .15)) if x < .15 else 0; tar = nx - C - .07 if nx else 9
        if pv == HIT[3]: a, b = T_MIRA1 - .02, tar                                                              # mientras mira la punta está apoyada en el suelo
        elif nx: a, b = (tl or pv + .15), tar
        else: a, b = pv + .15, pv + .70
        d_ = b - a; hs = ss(a, a + .78 * d_, t); as_ = ss(a + .10 * d_, b - .04, t) + (.06 * ss(b - .05, nx - C, t) if nx else 0)      # sube despacio: primero las manos, la cabeza cuelga
        if not nx: hs *= .22; as_ *= .24                                                                         # el quinto golpe ya no lo remata: se queda a medias
        hs += .05 * reb; as_ += .11 * reb
        if pv == HIT[3]: k = ss(pv + .22, pv + .52, t) * (1 - ss(T_MIRA1 - .10, T_MIRA1 + .14, t))
        if not nx: k = ss(T_BAJA, T_SUELO, t) ** 1.25 if ip < 5 else ss(pv + .22, pv + .58, t)
        elif tl: k = 1 - ss(tl, tl + .34, t)
    g = bez(max(0, hs), cx); an = A0 + (A1 - A0) * as_
    if k: ar = 4 * k * (1 - k); g = add(mix(g, HS, k), [.06 * ar, .24 * ar, .10 * ar]); an = an + (AS - an) * k ** 1.5      # baja al suelo rodeando el tocón
    if t > T_DING: an += vib(t, T_DING, 9, 34, 6)
    if t > T_AG:
        for z in ZR: g = add(g, [vib(t, z, .035, 30, 7), 0, 0]); an += vib(t, z, -4, 30, 7)                         # le zarandea: el mango baila, la cabeza no se levanta del suelo
    D, U = dirM(an); return g, D, cl(as_) * (1 - k), U, mix(.25, .12, cl(hs)) * (1 - k) + .14 * k, k
ZR = (7.62, 8.02, 8.42, 9.15, 9.6)
def escA(t):
    m = 0; v = 0; y = 0; p = 0
    for i, h in enumerate(HIT):
        if t >= h: x = cl((t - h) / .07); m = MD[i] + (MD[i + 1] - MD[i]) * back(x, 3.2); y += bota(t, h + .02, .05); v += vib(t, h, -.035, 62, 7); p += vib(t, h + .02, .05, 26, 7)
    for z in (9.38, 9.82): y += bota(t, z, .035, .14); v += vib(t, z, -.022, 62, 7); p += vib(t, z, .04, 26, 7)
    y += bota(t, T_CAE, .07, .24); p += vib(t, T_CAE, .06, 24, 6)
    n = sum(t >= h for h in HIT); dn = [[.4, 1], [.4, 1], [1, .75], [1, 1], [1, .9], [1, 1], [1, 1], [1, 1]][n]
    P, D, U = [G0[0], G0[1] + y + .015, G0[2]], [1, p, 0], [0, .86, .50]       # un poco girada hacia la cámara: se ve cómo se ensancha
    m0, m1 = next(((a, b) for a, b in MIRA2 if a < t < b + .1), (T_MIRA0, T_MIRA1)); k = back(cl((t - m0) / .38), 1.3) * (1 - ss(m1 - .3, m1, t)) if t > m0 else 0
    if k:                                                                                                      # la gira para verla por los dos lados
        gi_ = .35 * math.sin((t - m0 - .4) * 5.2) * ss(m0 + .4, m0 + .6, t); P = mix(P, [PX - .45, .84, 1.12], k); D = mix(D, [.80, .40, .30], k); U = mix(U, [-.15 + gi_, .42, .9], k)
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
KA = [(0, (.62, 1.98, 3.62), (-.13, 1.12, .55), 55), (1.6, (.52, 2.0, 3.8), (-.10, 1.13, .5), 54), (2.6, (.36, 1.95, 3.95), (.0, 1.10, .5), 53), (3.6, (.12, 1.80, 4.15), (-.0, 1.12, .4), 52), (4.4, (.0, 1.85, 4.95), (-.10, 1.14, .3), 49),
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
    g, d, s, U, sep, sue = maza(t); e = escA(t); b = sum(math.exp(-(t - h) * 7) for h in HIT if t >= h); S_ = lambda dt: maza(max(0, t + dt))[2]
    lv = min(LIFT.values(), default=99); agarrado = ss(T_AG, T_AG + .15, t) * (1 - ss(lv - .1, lv + .2, t)); ocu = 1 - sue                                                # ocu: 1 = las dos manos en la maza
    cad, tor, cab = S_(.06), S_(.03), S_(-.03)                                                       # el cuerpo tira en orden: cadera, torso, (maza), cabeza
    lean = (-11 * tor + 15 * (1 - tor)) * ocu + 3 * b * ocu + (1 - ocu) * 3; lean = lean * (1 - agarrado) + (-1 * agarrado + vib(t, T_AG, 7, 18, 4))
    for z in ZR: lean += vib(t, z, 12, 21, 5)
    zz = sum(math.exp(-(t - z) * 7) for z in ZR if t >= z); hop = max([bota(t, z, .07, .16, .2) for z in ZR])
    c = dict(who="pt", id="pt", punos=1, zBias=.2, foot=[PX, .35], air=round(hop, 3), lean=lean, head=[0, (22 - 26 * cab) * ocu + 10 * b, (9 - 17 * cab) * ocu], look=[10 * ocu + 6 * (1 - ocu), 20 - 6 * s], squash=round(.11 * b - .05 * s, 3),
             legIK={"hip": [10 * (1 - cad) * ocu, (6 + 92 * (1 - cad)) * ocu + 30 * (1 - ocu) + 40 * b], "L": [-120, 0], "R": [120, 0], "kneeOut": .5}, pose=P2((60, 200), (200, -60)))
    lib = ss(.35, .75, sue); c['reach'] = dict(L=mix(add(g, d, .0), on(e['p'], e['d'], .15, .02), lib), R=mix(add(g, d, sep), add(g, d, .02), lib))       # izquierda en la punta del mango, derecha a media altura; al dejarla en el suelo, una sola
    c['armW'] = 32; c['armK'] = round(1 + .30 * s, 3)                                                              # codo siempre doblado hacia fuera: con la maza arriba los brazos asoman a los lados de la cabeza
    if s > .45: c['pose']['L']['front'] = c['pose']['R']['front'] = 0            # con la maza arriba los brazos suben por detrás de la cara, no la cruzan
    if T_MIRA0 < t < T_MIRA1: q = ss(T_MIRA0, T_MIRA0 + .3, t) * (1 - ss(T_MIRA1 - .25, T_MIRA1, t)); c['head'] = mix(c['head'], [6, 10, 9], q); c['look'] = mix(c['look'], [14, 12], q); c['lean'] = mix(lean, 3, q)
    c.update(cara([(0, "k_esfuerzo"), (.62, "k_chulo"), (.95, "k_esfuerzo"), (2.9, "k_chulo"), (3.75, "k_contento"), (4.4, "k_esfuerzo"), (4.95, "k_chulo"), (T_AG, "k_sorpresa"), (T_AG + .5, "k_chulo")], t))
    if T_AG < t < lv: c['look'] = kf([(0, [6, 18]), (T_AG, [14, -4], .1), (T_AG + .7, [6, 20], .2), (8.5, [-10, 4], .15), (9.1, [6, 20], .15)], t); c['head'] = [0, 8, kf([(0, 0), (T_AG, 8, .2, 'b'), (T_AG + .7, 4, .25), (8.5, -5, .25, 'b'), (9.1, 5, .25, 'b')], t) + sum(vib(t - .05, z, -13, 20, 4.5) for z in ZR)]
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
    if ag > .5: g = maza(t)[0]; c['reach'] = dict(L=add(g, [-.13, .10, -.06]))                       # le coge la muñeca
    c.update(cara([(0, "k_rabia")], t))
    if t > 8.85:                                                                                               # le señala la punta y le da dos toques: la escopeta tiembla
        y_ = .84 + .16 * math.exp(-((t - 9.28) / .09) ** 2) + .14 * math.exp(-((t - 9.72) / .09) ** 2); A_ = add(g, [-.13, .10, -.06]); c['reach'] = dict(L=mix(A_, [.42, y_, 1.10], ss(8.85, 9.08, t))); c['pose']['L']['hand'] = 'point'
    on_ = [w for w in WA if w[3] == 1 and w[0] - .02 <= t <= w[1] and w[0] > 7.4]; c['talk'] = round(.35 + .6 * abs(math.sin(t * 13.5)), 2) if on_ else 0
    return [c]
def stateA(t):
    p, l, f = camara(KA, t); a = sum(k * math.exp(-(t - h) * 9) for h, k in [(h, .022) for h in HIT] + [(T_CAE, .04), (T_TIRO, .02), (T_DING, .015)] if t >= h)
    p = [p[0] + .014 * N(t * .6) + a * math.sin(t * 71), p[1] + .012 * N(t * .5, 1) + a * math.cos(t * 63), p[2]]; l = [l[0] + a * .5 * math.sin(t * 71), l[1] + a * .5 * math.cos(t * 63), l[2]]
    g, d, s, U, _, _ = maza(t); o = [escA(t), dict(k="maza3", p=[round(q, 4) for q in g], d=[round(q, 4) for q in d], up=[round(q, 4) for q in U], L=ML)]; fx = []; S = dict(name="A", p=p, l=l, fov=f, t=t, mood="selva")
    for i, h in enumerate(HIT[:6]):
        x = t - h; o += chispas(t, h, 16, sd=i * 5)
        if 0 <= x < .10: fx.append(dict(t="chispa", p=[.12, .67, 1.16], r=[34, 62, 44, 24][min(3, int(x * 30 + .01))]))
        if 0 <= x < .16: S['flash'], S['flashP'] = round(1.3 * (1 - x / .16), 3), [.15, 1.0, 1.7]
        o += hojas(t, h + .1, 3, [-.1 + .5 * (i % 2), 2.6, -.4], sd=i * 7)
        if 0 <= x < .5: o += [dict(k="polvo3", p=[.1 + sg * (.45 + .5 * x), .12 + .15 * x, 1.25], s=round(.2 + .5 * x, 3), o=round(.55 * (1 - x / .5), 3)) for sg in (-1, 1)]
    # tiros desde la selva: fogonazo entre las hojas, trazadora y golpe
    TIR = [(T_TIRO, [-1.05, 2.0, -6.0], [-1.28, 1.72, -1.4]), (4.02, [1.5, 1.5, -6.0], [1.9, 1.0, 3.0]), (T_DING, [1.6, 1.9, -6.0], None), (5.3, [-1.7, 1.5, -6.0], [-2.3, .75, -1.6]), (7.18, [.05, 2.35, -6.0], [.35, 1.95, 2.5]), (8.2, [-2.2, 1.9, -6.0], [-1.3, 1.7, 2.5])]
    for i, (h, A, B) in enumerate(TIR):
        if B is None: G, D = maza(h)[:2]; B = add(G, D, ML)
        x = t - h
        if -.10 <= x < .04: fx.append(dict(t="disparo", p=A, p2=B, r=54 if x < 0 else 34, occ=1, occT=2))
        if -.08 <= x < .02: k = (x + .08) / .08; fx.append(dict(t="traz", a3=mix(A, B, cl(k)), b3=mix(A, B, cl(k - .55)), w=6))
        if 0 <= x < .1 and B[2] < 1.2: fx.append(dict(t="chispa", p=B, r=30 if h == T_DING else 22))
        if B[2] < 1.2: o += chispas(t, h, 9, B, 1.6, .06, sd=40 + i)
        o += hojas(t, h - .08, 4, [A[0], A[1] + .1, A[2] + .5], sd=60 + i, w=.7, dur=1.8)
    x = t - 3.72                                                                                               # sopla la punta: nubecita
    if 0 <= x < .5: b_ = on(escA(3.72)['p'], escA(3.72)['d'], .95, .02); o += [dict(k="polvo3", p=add(b_, [.12 * k_ + .7 * x, .05 + .25 * x, .05]), s=round(.10 + .35 * x, 3), o=round(.8 * (1 - x / .5), 3)) for k_ in range(3)]
    for tz in (HIT[3] + .52, T_SUELO):                                                                          # la maza se posa: polvillo
        x = t - tz
        if 0 <= x < .4: o += [dict(k="polvo3", p=[.66 + sg * (.1 + .5 * x), .06 + .1 * x, .78], s=round(.10 + .3 * x, 3), o=round(.5 * (1 - x / .4), 3)) for sg in (-1, 1)]
    x = t - T_CAE
    if 0 <= x < .6: o += [dict(k="polvo3", p=[1.2 + sg * (.25 + .9 * x), .1 + .25 * x, .5], s=round(.3 + .7 * x, 3), o=round(.7 * (1 - x / .6), 3)) for sg in (-1, -.4, .4, 1)]
    if 7.5 < t < 8.75 or 8.95 < t < 10.3: k = (t * 1.6) % 1; fx.append(dict(t="vapor", p=[1.12, 2.36 + .12 * k, .25], r=16 + 16 * k))
    if t < 5.2: o.append(dict(k="humo3", p=[2.4, 1.0, 3.6], s=.3))
    S['chars'] = [pato_A(t)] + topo_A(t) + sargento_A(t); S['obj3'] = o; S['fx'] = fx
    return S

# ============================== B · EL DISPARO ==============================
TB = 11.6
OREJA = [150, -395] if __import__('os').environ.get('PERSONAJES') else [20, -420]            # la mano que escucha: con los personajes nuevos, en la oreja (antes tapaba medio ojo)
T_RAMA, T_OJO, T_ALZA, T_BUM = 1.55, 2.0, 2.15, 3.35
# v2: la revelación va POR ORDEN: cruzan los perdigones (cámara ya quieta) · medio segundo de nada · las hojas caen en ola → · cada uno se sorprende al quedar descubierto · se miran · dominó →
T_LLEGA, T_OLA = 4.50, 5.05; VOLA, XOLA = .34, -1.7; T_BARRIGA, T_MIRAN, T_DOM = 7.06, 7.50, 7.96; SR = 1.96; T_CLAC = 8.5 + SR
WB = palabras("El herrero escucha…", .1, 1.0, 13) + palabras("y cruje una rama.", 1.15, 2.1, 13) + [[3.33, 3.9, "¡BUM!", 14]] + palabras("Un solo disparo", 4.45, 5.05, 14) + palabras("barre la selva", 5.10, 5.85, 14) + palabras("de lado a lado…", 5.9, 6.7, 14) \
   + palabras("y caen los cinco.", T_DOM, T_DOM + .9, 14) + [[T_DOM + 1.02, T_DOM + 1.1, "…", 14]]                     # el «…» final apaga el subtítulo antes de que vuelva la cara del pato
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
    c['lean'] = kf([(0, 0), (T_RAMA, 5, .15, 'b'), (T_ALZA, -4, .1), (T_ALZA + .1, 6, .2, 'b'), (T_BUM, -24, .1), (T_BUM + .5, 5, .2, 'b'), (T_BUM + .8, 0, .3)], t); c['head'] = [0, kf([(0, 0), (T_ALZA, 14, .2, 'b'), (T_BUM, -20, .08), (T_BUM + .55, 26, .12, 'b'), (T_BUM + .8, 0, .3)], t), kf([(0, 4), (.5, 9, .4), (T_RAMA, -7, .12, 'b'), (T_ALZA, 5, .2, 'b'), (T_BUM, -12, .1), (T_BUM + .55, 6, .2, 'b'), (7.8 + SR, -4, .3, 'b'), (8.95 + SR, 7, .3, 'b')], t)]
    lo = mix(OREJA, [120, 100], al); c['pose'] = P2((40, 300), lo, "fist", "open" if al < .3 else "fist", 1, 1)
    h = Q.coge(e['p'], e['d']); hb = on(e['p'], e['d'], .42 - .13 * e['bomba'], -.05)
    c['reach'] = dict(L=[e['p'][0], e['p'][1] - .04, e['p'][2]]) if t < T_ALZA else dict(L=h['R'], R=hb) if False else dict(R=h['R'], L=hb)
    if t > 5.6: c['reach'] = dict(R=on(e['p'], e['d'], -.02, -.10), L=on(e['p'], e['d'], .42 - .15 * e['bomba'], -.13))      # los puños asoman por debajo: uno en la empuñadura y otro tirando de la corredera
    if t < T_ALZA: c['reach'] = dict(L=[e['p'][0], e['p'][1] - .04, e['p'][2]])
    c.update(cara([(0, "k_contento"), (T_OJO, "k_sorpresa"), (T_ALZA + .1, "k_rabia"), (T_BUM, "k_esfuerzo"), (T_BUM + .55, "k_sorpresa"), (7.7 + SR, "k_chulo"), (T_CLAC + .45, "k_contento")], t)); c['look'] = kf([(0, [0, 0]), (T_OJO, [-14, 0], .1), (T_ALZA, [-4, 2], .15), (T_BUM + .6, [0, -8], .2), (7.8 + SR, [-8, 14], .2), (8.95 + SR, [4, 0], .15)], t)
    return c
def otros_B(t):
    x = t - T_BUM; q = math.exp(-x * 4) if x > 0 else 0; o = []; s_ = kf([(0, 0), (T_RAMA, .55, .15, 'b'), (T_BUM + .05, 1.0, .1, 'b')], t); w = lambda a, b: mix(list(a), list(b), s_)
    if 3.0 < t < 7.001 + SR: return []                                                            # fuera de plano: que no asomen cortados por una esquina
    for i, (who, X, Z) in enumerate((("sg", -1.05, -.75), ("tp", .92, -.35))):
        if who == 'tp' and 2.6 < t < 5.6: continue
        if who == 'tp' and t < 5.6: X, Z = .95, 1.3
        if t >= 5.6: X, Z = (-.86, -2.15) if who == 'sg' else (.84, -2.05)                 # al final, un paso por detrás: la escopeta queda delante y grande
        c = dict(who=who, id=who, foot=[X, Z], lean=vib(t, T_BUM + .05 + i * .05, (-1) ** i * 9, 12, 2.6) + 1.2 * N(t, i), head=[0, 0, 4 * N(t * .8, i * 3)], look=[-6 + 5 * math.sin(math.floor(t / 1.1) * 7 + i), 0], squash=round(.12 * q, 3), air=round(bota(t, T_BUM + .03 + .05 * i, .16, .3), 3))
        c['pose'] = P2(w((-120, -150), (320, -400)), w((-120, -150), (320, -400)), "open" if s_ > .6 else "fist", "open" if s_ > .6 else "fist", int(s_ < .8), int(s_ < .8)); kb = ss(8.05 + SR + .5 * i, 8.4 + SR + .5 * i, t)
        if kb: c['pose'] = P2(mix([320, -400], [-10, 470], kb), mix([320, -400], [-10, 470], kb), "open", "open", 0, 0)
        if t > 7.0 + SR:                                                                          # entran corriendo desde los lados y frenan junto al pato (el pie de apoyo, clavado)
            sg = 1 if i == 0 else -1; te = 7.0 + SR + .12 * i; u = cl((t - te) / .85); L_ = 2.3; ds = L_ * (1 - (1 - u) ** 1.8); X0 = X; c['foot'] = [round(X0 - sg * (L_ - ds), 3), Z]
            if u < 1:
                ft, ph = gait(ds, .5, .36, .24); w_ = math.sin(ph * 2 * math.pi); f_ = 1 - ss(.7, 1, u); g_ = lambda v: [round(v[0] * f_ + (0 if f_ else 0), 3), round(v[1] * f_, 3)]
                c.update(runW=dict(d=[sg, 0], L=ft['L'], R=ft['R']) if u < .86 else None, legIK={"hip": [0, (30 + 22 * abs(w_)) * f_], "kneeOut": .45} if u < .86 else {"hip": [0, 40 * (1 - u) / .14], "L": [-60, 0], "R": [60, 0], "kneeOut": .45}, air=round(.05 * abs(math.cos(ph * 2 * math.pi)) * f_, 3))
                if not c['runW']: c.pop('runW')
            c['lean'] = sg * (11 * (1 - ss(.55, .8, u))) - sg * 8 * math.exp(-(t - te - .8) * 5) * math.sin((t - te - .8) * 13) * (t > te + .8) + 1.2 * N(t, i)
        c.update(cara([(0, "k_sorpresa"), (8.2 + SR + .5 * i, "k_contento" if i else "k_chulo")], t)); o.append(c)
    return o
CTX = [-1.70, -1.38, -1.05, -.82, -.62]
DESC = [T_OLA + (x * .76 - XOLA) * VOLA + .43 for _, x in Q.FILA]                       # cuándo cae la mata que tapa a cada uno (vista desde la cámara)
REAC = [d if i != 2 else DESC[4] + .34 for i, d in enumerate(DESC)]                      # se sorprenden en el orden de la ola; el pequeño, el último
def cinco_B(t):
    if t < 2.6: return []
    o = []
    for i, (w, x0) in enumerate(Q.FILA):
        r_ = REAC[i]; tc = T_DOM + i * .13; u = cl((t - tc) / .46); a = 86 * (1 - math.cos(u * math.pi / 2)) if t > tc else 0; a -= (vib(t, tc + .46, 7, 16, 6) if t > tc + .46 else 0)
        su = cl((t - r_) / .20); emp = back(su, 2.2) if t > r_ else 0; baj = ss(T_BARRIGA + .03 * i, T_BARRIGA + .14 + .03 * i, t) * (1 - ss(T_MIRAN, T_MIRAN + .12, t)); vec = ss(T_MIRAN, T_MIRAN + .14, t) * (t < tc or 1)
        lado = [1, 1, 0, -1, -1][i]; ag = 1 - emp                                                # ag 1 = agachado y quieto tras las hojas
        mir = add(mix([lado * 26, 6 if i != 2 else -20], [0, 0], 1 - vec), [0, 30 * baj]); tem = emp * (t < tc) * .8 * math.sin(t * 38 + i * 2) * math.exp(-(t - r_) * 2.5) if t > r_ else 0
        cae_ = ss(tc, tc + .12, t); c = dict(who=w, id=w, foot=[round(x0 + (CTX[i] - x0) * u ** 1.6, 3), 0, round(Q.EZ + .02 * i, 3)], rot=round(a, 2), lean=round((tem * 2 + lado * 4 * vec) * (u == 0), 2), air=round(bota(t, r_ + .02, .13, .24, .2) * (t < tc), 3), look=[round(q, 2) for q in mir],
                 head=[0, round(6 * ag + 24 * baj, 2), round(lado * 9 * vec, 2)], squash=round(.10 * math.exp(-(t - r_ - .26) * 9) * (t > r_ + .26) + .05 * ag, 3), legIK={"hip": [0, round(20 + HAG[i] * max(0, ag), 1)], "L": [-60, 0], "R": [60, 0], "kneeOut": .7})
        en = mix([-10, 330], [70, -120], emp); en = mix(en, [-150, 250], baj); en = mix(en, [-60, 330], vec * (1 - cae_)) if t < tc + .2 else en; en = mix(en, [320, -400], cae_)          # quieto · manos arriba del susto · a la barriga · cae con los brazos al aire
        c['pose'] = P2(en, en, "open" if emp > .4 else "fist", "open" if emp > .4 else "fist", 1 if baj > .3 or t < r_ else 0, 1 if baj > .3 or t < r_ else 0)
        c.update(cara([(0, "k_chulo"), (r_, "k_sorpresa")], t)); hat = w in ("v1", "v3", "v5") and t > tc + .16
        if hat:
            c['noHat'] = 1; y = t - tc - .16; hd = -1 if i == 2 else 1; X = x0 + hd * (.5 + (.9 + .3 * (i % 3)) * y * (1 if y < .8 else .8 / y)); Y = Q.HH[w] * .9 + 2.0 * y - 5.2 * y * y
            gy = .16; Y = Y if Y > gy else gy + bota(t, tc + .16 + .85, .12, .25); o.append(dict(who=w, hatOf=w, id="h" + w, face="k_chulo", foot=[round(X, 3), round(max(gy, Y), 3), Q.EZ + .5 + .1 * i], rot=round(hd * 420 * min(y, 1.0), 1)))
        o.append(c)
    return o
HAG = [330, 340, 160, 320, 350]                                                          # cuánto se agacha cada uno para que no asome
CQ = ((.0, 2.0, -1.95), (-.04, 1.02, Q.EZ), 52)                                          # cámara de la revelación: colocada antes de que lleguen los perdigones y QUIETA hasta que cae el último
KB = [(0, (-.25, 1.62, -7.0), (.0, 1.10, -2.35), 43), (1.3, (.35, 1.58, -6.5), (.0, 1.14, -2.35), 42), (2.0, (1.9, 1.75, -5.8), (.0, 1.12, -2.4), 43), (2.55, (3.75, 2.25, -3.5), (-.02, 1.05, -2.5), 46), (3.0, (3.75, 2.8, -.5), (-.08, 1.0, -2.75), 48),
      (3.4, (2.65, 2.95, 1.45), (-.27, .84, -3.05), 53), (3.72, (2.15, 2.95, 1.0), (-.36, .74, -3.9), 54), (4.08, (1.62, 2.55, -1.25), (.25, .95, -7.4), 53), (4.46, *CQ, 1), (T_DOM + .92, *CQ, 1), (7.2 + SR, (-.2, 2.8, .8), (-.4, .85, -7.4), 49),
      (8.05 + SR, (.12, 2.25, 3.3), (-.04, .74, -1.8), 47), (8.5 + SR, (.16, 1.95, 2.75), (-.04, .80, -1.5), 47), (TB, (.24, 1.75, 2.5), (-.03, .84, -1.4), 47)]
def stateB(t):
    p, l, f = camara(KB, t); x = t - T_BUM; a = (.11 * math.exp(-x * 5) if x >= 0 else 0) + 0 + sum(.012 * math.exp(-(t - T_DOM - .5 - .13 * i) * 9) for i in range(5) if t > T_DOM + .5 + .13 * i) + sum(.015 * math.exp(-(t - z) * 10) for z in (T_CLAC, T_CLAC + .3) if t > z)
    qt = 1 - .85 * ss(4.3, 4.5, t) * (1 - ss(T_DOM + .9, T_DOM + 1.2, t)); p = [p[0] + qt * .012 * N(t * .6, 5) + a * math.sin(t * 67), p[1] + qt * .01 * N(t * .5, 6) + a * math.cos(t * 59), p[2]]; l = [l[0] + a * .6 * math.sin(t * 67), l[1] + a * .6 * math.cos(t * 59), l[2]]
    e = escB(t); o = [e]; fx = []; S = dict(name="B", p=p, l=l, fov=f, t=t, mood="selva", brisa=round(1 - .95 * ss(T_RAMA + .2, T_OJO + .4, t) + ss(T_DOM + .5, T_DOM + 1.5, t), 3))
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
    y = t - T_LLEGA; XC = -2.6 + 5.2 * cl(y / .17)                                          # el corte: una raya de luz cruza las matas de lado a lado
    if 0 <= y < T_OLA - T_LLEGA + 1.6: S['corte'] = dict(x=round(XC + 3 * max(0, y - .17), 3), a=1)
    if 0 <= y < .50:
        op = 1 - ss(.22, .50, y); fx.append(dict(t="traz", a3=[XC, .98, -5.3], b3=[-2.6, .98, -5.3], w=round(1 + 11 * op, 1), a=round(op, 3)))
        for i in range(14):                                                               # recortes de hoja que saltan justo por la raya
            x_ = -2.0 + 4.0 * i / 13; q = y - .17 * (x_ + 2.6) / 5.2
            if q > 0: o.append(dict(k="hojita3", p=[x_ + .25 * (rnd(i, 3) - .5) * q, .98 + (1.0 + .8 * rnd(i, 4)) * q - 3.2 * q * q, -5.25], r=[q * 9 + i, q * 5, q * 7], s=round(.6 * (1 - ss(.35, .5, y)) + .01, 3)))
    if t > T_OLA:
        S['ola'] = dict(t=round(t - T_OLA, 4), x0=XOLA, v=VOLA)
        for i in range(22):                                                               # hojas sueltas: saltan donde va la ola y ya no estorban cuando se miran
            X0 = -1.9 + 3.8 * rnd(i, 9); q = t - T_OLA - (X0 - XOLA) * VOLA - .08
            if q < 0: continue
            Y = .9 + .5 * rnd(i, 10) + (.8 + .9 * rnd(i, 8)) * q - 2.4 * q * q
            if Y > .1: o.append(dict(k="hojita3", p=[X0 + (.3 + .4 * rnd(i, 7)) * q, Y, -5.9 + .5 * rnd(i, 11)], r=[q * 5 + i, q * 4 + i * 2, q * 3 + i], s=.95))
    for i in range(5):
        z = t - T_DOM - i * .13 - .44
        if 0 <= z < .5: fx.append(dict(t="polvo", p=[Q.FILA[i][1] + .9, .12, Q.EZ + .5], r=12 + 26 * z))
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
