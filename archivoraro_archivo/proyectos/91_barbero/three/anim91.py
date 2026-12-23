# anim91.py — EL MOMENTO ANIME del 91 (frases 13–16): espejo → fogonazo → bala → cámara lenta → afeitado → alas de fuego → molino.
# python3 anim91.py frames|words|key [n por segundo]
import json, math, random, sys
FPS = 30; TOT = 14.4
MY = 6.6308; ANG = .221165
def ss(a, b, x): t = max(0, min(1, (x - a) / (b - a))) if b != a else float(x >= a); return t * t * (3 - 2 * t)
def lin(a, b, x): return max(0, min(1, (x - a) / (b - a)))
def eo(u, n=3): u = max(0, min(1, u)); return 1 - (1 - u) ** n
def mix(a, b, k): return [x + (y - x) * k for x, y in zip(a, b)]
def add(a, b, k=1): return [x + y * k for x, y in zip(a, b)]
def sub(a, b): return [x - y for x, y in zip(a, b)]
def nor(a): n = math.sqrt(sum(x * x for x in a)) or 1; return [x / n for x in a]
def N(x, s): return (math.sin(x + s * 1.7) + .6 * math.sin(x * 2.3 + s * 3.1) + .3 * math.sin(x * 4.1 + s * .7)) / 1.9
def H(i, s=0): return random.Random(i * 7919 + s * 104729).random()
def keys(K, T):   # hermite suave (sin parones): K = [(t, [valores])…]
    if T <= K[0][0]: return list(K[0][1])
    if T >= K[-1][0]: return list(K[-1][1])
    i = max(j for j in range(len(K)) if K[j][0] <= T); n = len(K); t0, a = K[i]; t1, b = K[i + 1]; h = t1 - t0; u = (T - t0) / h
    def m(j):
        if j == 0 or j == n - 1: return [0] * len(a)
        return [(y - x) / (K[j + 1][0] - K[j - 1][0]) for x, y in zip(K[j - 1][1], K[j + 1][1])]
    ma, mb = m(i), m(i + 1); u2, u3 = u * u, u ** 3
    return [(2 * u3 - 3 * u2 + 1) * x + (u3 - 2 * u2 + u) * h * p + (-2 * u3 + 3 * u2) * y + (u3 - u2) * h * q for x, y, p, q in zip(a, b, ma, mb)]

# ---- momentos ----
T_ASOMA, T_GLINT, T_SW = 1.05, 1.95, 2.5         # la cabeza asoma en el espejo · brilla su mira · del espejo pasamos al molino de verdad
Z1, Z2, T_F = 2.72, 2.94, 3.16                   # triple zoom · FOGONAZO
T_OUT = T_F + .09                                # la bala sale (tapado por el destello)
SL0, SL1 = 4.62, 6.40                            # cámara lenta
T_POLE = 6.60; T_BACK = 7.02                     # la bala corta el poste · latigazo de vuelta
T_SMILE, T_PULL, T_B = 8.45, 9.95, 10.45         # sonríe · la cuerda se tensa · ¡BUUM!
T_GO, T_HIT = 11.08, 11.42                       # la cámara se va con la bala · le da al fusil del otro
T_RET, T_CLAC = 12.80, 13.12      # se queda enganchado al aspa · vuelta · el sillón frena
W = [(0.15, 'Y', 13), (0.32, 'en', 13), (0.45, 'el', 13), (0.58, 'espejo,', 13), (1.12, 'entre', 13), (1.36, 'la', 13), (1.48, 'espuma…', 13), (2.0, 'asoma', 13), (2.3, 'una', 13), (2.45, 'cabeza.', 13),
     (3.12, '¡Fogonazo!', 14), (4.05, 'El', 14), (4.17, 'barbero', 14), (4.55, 'inclina', 14), (4.95, 'el', 14), (5.05, 'cuello…', 14), (5.5, 'y', 14), (5.6, 'la', 14), (5.72, 'bala', 14), (5.95, 'le', 14), (6.05, 'pasa', 14), (6.25, 'rozando.', 14),
     (7.12, 'Tan', 15), (7.28, 'cerca…', 15), (7.72, 'que', 15), (7.85, 'le', 15), (7.95, 'afeita', 15), (8.3, 'la', 15), (8.4, 'otra', 15), (8.58, 'mitad.', 15),
     (9.0, 'Él', 16), (9.12, 'sonríe,', 16), (9.5, 'tira', 16), (9.66, 'de', 16), (9.74, 'la', 16), (9.84, 'cuerda…', 16), (10.3, 'y', 16), (10.38, 'su', 16), (10.46, 'espalda', 16), (10.84, 'ruge.', 16)]
WORDS = [[a, min(W[i + 1][0], a + .45) if i + 1 < len(W) else a + .5, w, l] for i, (a, w, l) in enumerate(W)]

# ---- la bala del francotirador ----
S = [0.0, MY + 4.35, -42.9]; C = [.27, 1.655, .05]; D1 = nor(sub(C, S)); LC = math.dist(S, C); POLE_Z = 4.1; PP = add(C, D1, (POLE_Z - C[2]) / D1[2])
def b1(T):   # metros recorridos
    zc = lambda z: LC + (z - C[2]) / D1[2]
    if T < T_OUT: return 0
    if T < 3.72: return .15 + 1.6 * lin(T_OUT, 3.72, T) ** 1.4                       # sale a cámara lenta
    if T < SL0: u = lin(3.72, SL0, T); a, b = 1.75, zc(-1.25); return a + (b - a) * (u * u * (3 - 2 * u))
    if T < SL1: u = lin(SL0, SL1, T); return zc(-3.2) + (zc(1.15) - zc(-3.2)) * (1.12 * u - .12 * u * u)
    return zc(1.15) + (zc(POLE_Z) - zc(1.15)) * lin(SL1, T_POLE, T)
def bp(T): return add(S, D1, b1(T))
# ---- la nuestra ----
MZ = [.1, 1.655, -1.30]; D2 = [0, math.sin(ANG), -math.cos(ANG)]; EN = [.05, MY + 4.4, -43.0]

def phi(T):   # giro del sillón (rad): empieza cuando la bala ya ha salido
    if T < T_B + .07: return 0
    u = lin(T_B + .07, T_CLAC, T); a = 12 * math.pi * eo(u, 2.1)
    if T > T_CLAC: x = T - T_CLAC; a = 12 * math.pi + .10 * math.exp(-7 * x) * math.sin(26 * x)
    return a

# ---- cámara ----
MIR = [-.85, 1.8, 1.25]; YM = math.atan2(.35, -2.0)
def sway(p, T, k=1): return [p[0] + .018 * k * N(T * 1.3, 1), p[1] + .013 * k * N(T * 1.1, 2), p[2] + .012 * k * N(T * .9, 3)]
def orb(az, r, y): a = math.radians(az); return [r * math.sin(a), y, .1 + r * math.cos(a)]
def camara(T):
    if T < T_SW:
        k = ss(.1, T_SW + .15, T) * .72 + .28 * lin(0, T_SW, T) ** 3; k = min(1, k)
        return sway(mix([-.60, 2.02, -1.62], [-.80, 1.83, .30], k), T), mix([-.74, 1.80, 1.25], MIR, ss(.2, 1.4, T)), 50 - 17 * k
    if T < T_OUT:   # molino con teleobjetivo: tres golpes de zoom
        f = 5.4 if T < Z1 else 3.6 if T < Z2 else 2.35
        t0 = T_SW if T < Z1 else Z1 if T < Z2 else Z2; f *= 1 + .16 * math.exp(-(T - t0) * 26) - .05 * lin(t0, t0 + .22, T)
        return [-.715, .6, 6.3], [0, MY + 4.55 + .18 * (T < Z2), -43.3], f
    if T < SL0:   # alrededor de la bala: la vemos venir de frente y la cámara se pone detrás
        b = bp(T); al = math.radians(14 + 152 * ss(T_OUT, 3.86, T)); R = 1.0 + .25 * ss(3.5, 4.1, T)
        p = add(add(b, D1, math.cos(al) * R), [1, 0, 0], math.sin(al) * R * .8); p[1] += .10 + .14 * ss(3.6, 4.1, T)
        l = add(b, D1, .10 + 1.5 * ss(3.74, 4.1, T)); f = 46 + 16 * ss(3.6, 3.95, T) - 12 * ss(4.2, SL0 + .5, T)
        return p, l, f
    if T < T_POLE - .16: return camL(T)
    if T < T_BACK + .18:   # latigazos: de su cara al poste y vuelta
        p, l, f = camL(T_POLE - .16); d = sub(l, p); r = math.hypot(d[0], d[2]); a = math.atan2(d[0], d[2]); at = math.atan2(.36 - p[0], 4.15 - p[2]); at += 2 * math.pi * round((a + math.pi - at) / (2 * math.pi)); a += (at - a) * (ss(T_POLE - .16, T_POLE - .02, T) - ss(T_BACK, T_BACK + .18, T))
        q = ss(T_POLE - .16, T_POLE, T) - ss(T_BACK, T_BACK + .18, T); r2 = r; l = [p[0] + r2 * math.sin(a), p[1] + d[1] - .33 * q, p[2] + r2 * math.cos(a)]
        p = mix(p, [-.05, 1.76, 2.25], ss(T_BACK, T_BACK + .18, T)); return p, l, f + 8 * q
    if T < T_GO:
        o = lambda az, r, y, lx, ly, lz, f: orb(az, r, y) + [lx, ly, lz, f]
        K = [(T_BACK + .18, [-.05, 1.76, 2.25, -.06, 1.58, .1, 47]), (7.9, o(3, 1.95, 1.76, -.02, 1.60, .1, 45)), (8.6, o(6, 2.2, 1.60, 0, 1.54, .1, 46)), (9.2, o(14, 2.45, 1.45, .06, 1.48, 0, 47)), (9.7, o(23, 2.5, 1.3, .09, 1.46, 0, 47)), (10.1, o(12, 2.45, 1.12, .04, 1.52, 0, 48)), (T_B - .02, [.12, 1.02, 2.4, 0, 1.62, 0, 48])]
        if T < T_B: v = keys(K, T); return sway(v[:3], T, .8), v[3:6], v[6]
        u = eo((T - T_B) / .42, 4); return mix([.12, 1.02, 2.4], [.06, 1.16, 3.45], u), mix([0, 1.62, 0], [0, 1.72, 0], u), 48 + 16 * u
    if T < T_RET:
        k = ss(T_GO, T_HIT, T) ; K = [(0, [.06, 1.16, 3.45]), (.35, [.1, 3.6, 1.2]), (1, [1.7, MY + 4.0, -34.5])]
        p = keys([(a, v) for a, v in K], k); l = mix([0, 1.72, 0], add(EN, [0, .3, 0]), ss(T_GO, T_GO + .13, T)); f = 64 - 14 * k
        k2 = ss(T_HIT + .05, T_HIT + .75, T); p = mix(p, [1.9, MY + 4.6, -31.8], k2); l = mix(l, [0, MY + 6.3, -42.6], k2); f = f + 4 * k2
        return sway(p, T, 3), l, f
    K = [(T_RET, [.45, 1.5, 3.1, -.36, 1.5, -.2, 50]), (T_CLAC, [.32, 1.5, 3.2, -.36, 1.5, -.2, 50]), (TOT + .2, [.12, 1.55, 2.85, -.36, 1.54, -.2, 48])]
    v = keys(K, T); return sway(v[:3], T, .7), v[3:6], v[6]
def camL(T):   # cámara lenta: media vuelta alrededor de su cabeza
    az, r, y, f = keys([(4.6, [-13, 2.75, 1.62, 47]), (5.2, [-6, 2.5, 1.66, 46]), (5.9, [8, 2.3, 1.70, 46]), (6.5, [14, 2.25, 1.72, 47]), (6.9, [14, 2.25, 1.72, 47])], T)   # siempre de frente: la bala viene del molino hacia nosotros
    return orb(az, r, y), [.05 - .08 * incl(T), 1.58, .06], f

# ---- barbero ----
SEN = {"hip": [0, 560], "L": [-90, 0], "R": [90, 0], "kneeOut": .5}
NAV = lambda dx=60, dy=-330: {"d": [dx, dy], "hand": "fist", "prop": "navaja", "ps": .7, "front": 1}
def incl(T):
    a = lin(5.0, 5.62, T); a = a * a * (3 - 2 * a) + .10 * math.sin(math.pi * lin(5.45, 6.1, T)) - .10 * math.sin(math.pi * lin(4.78, 5.12, T))
    return a * (1 - ss(7.35, 8.15, T))
def pela(T): return ss(5.72, 6.32, T)                                                              # la bala se lleva la espuma
def barbero(T, p):
    ph = phi(T); th = math.atan2(p[0], p[2] - .1) - ph; th = (th + math.pi) % (2 * math.pi) - math.pi; c, sn = math.cos(th), math.sin(th); k = incl(T)
    lento = SL0 < T < SL1; q = T if not lento else SL0 + (T - SL0) * .35
    kc = -k if math.cos(th) < 0 else k
    hd = [-22 * kc + 3 * N(q * .9, 1), 10 * abs(k) + 3 * math.sin(q * 2), -19 * kc + 1.5 * N(q, 4)]; lean = -7 * kc + 1.2 * N(q * .6, 2)
    R = {"d": [190, 60 + 14 * math.sin(q * 2)], "hand": "fist"}; L = NAV(60 + 10 * math.sin(q * 3), -330 + 16 * math.sin(q * 3.6)); face = "k_chulo"; look = [-26 * sn, 0]; sq = 0
    if T < T_ASOMA + .9 and not (abs(th) > 1.6): L = NAV(40 + 26 * math.sin(T * 5), -330 + 46 * math.sin(T * 5))         # se afeita tan tranquilo
    if 4.6 < T <= T_BACK: L = NAV(300 + 150 * k, -190 + 170 * k)
    if T_BACK < T < 8.4: L = NAV(300, -120 + 12 * math.sin(T * 3)); R = {"d": [120, -300 + 50 * ss(8.1, 8.4, T)], "hand": "fist", "front": 1} if T > 7.5 else R
    if T >= 8.4: L = NAV(310, -60); look = [-26 * sn + 4, 0]
    if T_SMILE <= T < T_B: face = "k_contento"; R = {"d": [210 + 40 * ss(8.6, 9.4, T), 40 - 60 * ss(8.6, 9.3, T)], "hand": "fist", "front": 1}; hd = add(hd, [0, -8 * ss(8.5, 8.9, T), 5 * ss(8.5, 9, T)])
    if T_PULL <= T < T_B: g = ss(T_PULL, T_B, T); R = {"d": [250 + 150 * g + 7 * g * math.sin(T * 90), -20 - 150 * g], "hand": "fist", "front": 1}; hd = add(hd, [0, 22 * g, 0]); sq = .05 * g; face = "k_chulo"
    if T >= T_B: g = math.exp(-(T - T_B) * 5); face = "k_contento" if T < T_CLAC else "k_chulo"; L = NAV(330, -120); R = {"d": [330, -60], "hand": "fist"}; hd = [0, -30 * g, 0]; lean = 0; sq = -.06 * g
    if T >= T_CLAC: x = T - T_CLAC; g = math.exp(-6 * x); g = math.exp(-4 * x); hd = [0, 6 * g + 3 * math.sin(T * 2.2), 11 * g * math.sin(13 * x) - 4 * ss(13.4, 13.9, T)]; R = {"d": [150, 40 + 10 * math.sin(T * 2)], "hand": "fist"}; L = NAV(260 - 60 * ss(13.3, 13.7, T), -90 - 200 * ss(13.3, 13.7, T)); look = [-26 * sn + 6 * ss(13.9, 14.1, T), 0]
    det = abs(th) > math.pi / 2 and not ph                              # de espaldas del todo (nunca media cara y media nuca)
    if det: a, b = 205, 560
    else: a = 560; b = 980 - 420 * pela(T)
    ch = dict(who="bb", id="bb", foot=[.12 * math.sin(ph), .24, .12 * math.cos(ph)], face=face, rampa=.03, legIK=SEN, zBias=.2 if SL0 - .4 < T < T_POLE else .3, pose={"L": L, "R": R}, head=[round(v, 2) for v in hd], lean=round(lean, 2), look=[round(look[0], 1), look[1]], squash=round(sq, 3), noCast=False)
    if b - a > 75 and T < 7: ch["esp"] = dict(a=round(a), b=round(b))
    if det: ch["nu"] = dict(c=-1, s=1); ch["nuca"] = 1; ch["look"] = [0, 0]
    if ph and T < T_CLAC + .02: ch["giro"] = round(ss(T_B + .07, T_B + .2, T) * (1 - .75 * ss(T_CLAC - .22, T_CLAC, T)), 3); ch["gph"] = round(ph, 3); ch["zBias"] = 3; ch["look"] = [0, 0]
    if (T * 1.0) % 2.7 < .1 and not lento: ch["blink"] = 1
    return ch
def sargento(T):
    f = dict(who="sj", id="sj", foot=[-1.12, -.75], face="k_rabia", look=[8, 0], pose={"L": {"d": [230, 130], "hand": "fist"}, "R": {"d": [230, 130], "hand": "fist"}}, head=[4 * N(T, 5), 5 * math.sin(T * 2.4), 3 * N(T * .8, 7)], lean=2 * N(T * .6, 3))
    if T > 4.4: f.update(face="k_sorpresa", look=[10, 2], pose={"L": {"d": [300, -380], "hand": "fist"}, "R": {"d": [300, -380], "hand": "fist"}}); f["lean"] = -5
    if T_BACK < T < T_B: f.update(face="k_sorpresa", pose={"L": {"d": [120, 340], "hand": "fist"}, "R": {"d": [160, -200], "hand": "fist", "front": 1}}, lean=-3)
    if T_B <= T < T_GO + .1: g = eo((T - T_B) / .25); f.update(face="k_sorpresa", lean=-20 * g, head=[-20 * g, -20, -14 * g], pose={"L": {"d": [420, -380], "hand": "fist"}, "R": {"d": [420, -300], "hand": "fist"}}, legIK={"hip": [0, 30], "L": [-60, 0], "R": [120 * g, -170 * g], "kneeOut": .4})
    if T >= T_RET - .1: f.update(foot=[-1.32, -.75], face="k_sorpresa" if T < 13.75 else "k_rabia", nariz=round(.2 + .8 * ss(13.3, 14.2, T), 2), look=[-3, 14] if T < 13.75 else [12, 0], lean=0, pose={"L": {"d": [150, 380], "hand": "fist"}, "R": {"d": [150, 380], "hand": "fist"}} if T < 13.75 else {"L": {"d": [230, 130], "hand": "fist"}, "R": {"d": [230, 130], "hand": "fist"}})
    return f
# ---- francotirador ----
T_HOOK = T_HIT + .26
def aspa(T): return -.60 + .02 * T + (0 if T < T_HIT + .06 else 1.05 * 2 * math.pi * ((T - T_HIT - .06) * .55 + .75 * (T - T_HIT - .06) ** 2))
def enemigo(T):
    up = ss(T_ASOMA, T_ASOMA + .5, T); base = [0, MY + 3.37, -43.75]
    if T < T_HOOK:
        f = dict(who="fr", id="fr", foot=[base[0], base[1] - 1.25 * (1 - up), base[2]], corte=MY + 3.80, face="k_chulo", look=[0, 6], noCast=True, zBias=.4, head=[0, 20 * ss(1.7, 2.0, T) + 3 * math.sin(T * 3), 7], pose={"L": {"d": [-20, -60], "hand": "fist", "front": 1}, "R": {"d": [20, -120], "hand": "fist", "front": 1}})
        if T_F <= T < 4: g = math.exp(-(T - T_F) * 14); f["head"] = [0, 10 - 40 * g, 7 - 12 * g]; f["face"] = "k_contento"
        if T >= T_HIT: f.update(face="k_sorpresa", head=[0, -30, 0], pose={"L": {"d": [430, -380], "hand": "fist"}, "R": {"d": [430, -380], "hand": "fist"}})
        return f
    a = -math.pi / 2 + aspa(T) - aspa(T_HOOK); r = 2.75; c = [0, MY + 7, -42.35]
    return dict(who="fr", id="fr", foot=[c[0] + r * math.cos(a), c[1] + r * math.sin(a), c[2]], H=2.35, pivot=[595, 1330], rot=round(-math.degrees(a + math.pi / 2), 2), face="k_sorpresa", noCast=True, zBias=1.5, look=[0, 0], pose={"L": {"d": [430, -330 + 60 * math.sin(T * 31)], "hand": "fist"}, "R": {"d": [430, -330 - 60 * math.sin(T * 31)], "hand": "fist"}}, legIK={"hip": [0, 0], "L": [-120 + 60 * math.sin(T * 26), -60], "R": [120 + 60 * math.sin(T * 26), -60], "kneeOut": .5})

while aspa(T_HOOK) < math.pi / 4: T_HOOK += .002      # justo cuando un aspa pasa por el balcón
# ---- espuma volando (masas en el mundo) ----
def espuma(T, p):
    B = []
    if 5.70 < T < 7.6:   # la ola: cada pegote sale cuando la bala pasa por su sitio y la sigue por la mejilla
        for i in range(46):
            t0 = 5.70 + .60 * H(i, 1) ** .9; x = T - t0
            if x < 0: continue
            lentoF = .34; xt = min(x, max(0, SL1 - t0)) * lentoF + max(0, T - max(SL1, t0)) * 1.0      # tiempo del mundo (a cámara lenta y luego normal)
            z0 = -.22 + .5 * (t0 - 5.70) / .60; y0 = 1.40 + .32 * H(i, 2); v = [.9 + 1.5 * H(i, 3), .5 + 1.9 * H(i, 4), .3 + 2.0 * H(i, 5)]
            q = [.17 + .12 * H(i, 16) + v[0] * xt, y0 + v[1] * xt - 4.9 * xt * xt, z0 + v[2] * xt]; r = (.026 + .05 * H(i, 6)) * min(1, x * 9)
            if q[1] < .03: q[1] = .03
            B.append([round(v_, 3) for v_ in q] + [round(r, 4)])
        if T < SL1 + .1:   # cresta de la ola pegada a la bala
            b = bp(T)
            for i in range(20):
                u = i / 19; q = add(b, D1, -.02 - .42 * u); w = .085 * math.sin(math.pi * min(1, u * 1.15)) * ss(5.68, 5.9, T) * (1 - ss(6.2, 6.42, T)); a = 1.1 + 2.2 * u + T * 3
                if w > .008 and q[2] > -.35: B.append([round(q[0] + .05 * math.cos(a) + .03, 3), round(q[1] + .07 * math.sin(a) - .03, 3), round(q[2], 3), round(w, 4)])
    if SL0 < T < 6.4:   # copos flotando, sin pasar por delante de la cara
        for i in range(0):
            y = 1.15 + ((H(i, 7) * 1.3 + T * (.05 + .05 * H(i, 8))) % 1.3); B.append([round(-.95 + 1.9 * H(i, 9) + .05 * math.sin(T + i), 3), round(y, 3), round(-.5 + 1.3 * H(i, 10), 3), round(.012 + .014 * H(i, 11), 4)])
    if T_B + .07 < T < 13.3:   # espiral de espuma que sale despedida del sillón
        for i in range(44):
            t0 = T_B + .07 + .5 * H(i, 12); x = T - t0
            if x < 0 or x > 1.3: continue
            a = phi(t0) + i; v = 1.5 + 2.6 * H(i, 13); y = 1.1 + .7 * H(i, 14) + 1.5 * x - 4.9 * x * x
            if y > .02: B.append([round(math.sin(a) * (.35 + v * x), 3), round(y, 3), round(math.cos(a) * (.35 + v * x), 3), round((.03 + .045 * H(i, 15)) * (1 - .4 * x), 4)])
    G = []
    for j, b in enumerate(B):
        G.append(b); r = b[3]
        if r > .02: a = j * 2.1; G += [[round(b[0] + r * .95 * math.cos(a), 3), round(b[1] + r * .8 * math.sin(a), 3), b[2], round(r * .72, 4)], [round(b[0] + r * .9 * math.cos(a + 2.3), 3), round(b[1] + r * .85 * math.sin(a + 2.3), 3), b[2], round(r * .6, 4)]]
    return [b for b in G if math.dist(b[:3], p) > .45]
def polvo(T):   # polvo de los sacos y del suelo
    B = []
    if SL0 < T < 6.4:
        for i in range(22):
            x = max(0, T - 4.75 - .4 * H(i, 20)) * .7; B.append([round(-1.2 + 2.6 * H(i, 21), 3), round(1.42 + .55 * x * (.4 + H(i, 22)), 3), round(-2.0 + .3 * H(i, 23) + .25 * x, 3), round(.05 + .10 * x, 3)])
    if T_PULL - .3 < T < T_B:
        for i in range(26):
            u = (H(i, 24) + (T - T_PULL) * 1.4) % 1; a = i * 2.4; r = .75 + .9 * H(i, 25); B.append([round(r * math.cos(a), 3), round(.05 + 1.0 * u, 3), round(r * math.sin(a), 3), round(.055 * (1 - u) + .01, 3)])
    if T_B < T < T_GO + .3:
        x = T - T_B; R = 3.6 * eo(x / .5, 2.2)
        for i in range(48): a = i / 48 * 2 * math.pi + .1 * H(i, 26); q = R * (.92 + .16 * H(i, 27)); B.append([round(q * math.cos(a), 3), round(.08 + .55 * H(i, 28) * min(1, x * 3), 3), round(q * math.sin(a), 3), round((.12 + .16 * H(i, 29)) * min(1, x * 6) * (1 - .5 * lin(.4, .9, x)), 3)])
    return B

def frame(i):
    T = i / FPS; p, l, f = camara(T); s = dict(p=[round(v, 4) for v in p], l=[round(v, 4) for v in l], fov=round(f, 3), t=round(T, 3)); fx, bg, o3 = [], [], []
    ph = phi(T); rot = {"aspas": [0, 0, round(aspa(T), 4)]}
    if ph: rot["sillon"] = [0, round(ph, 4), 0]; rot["fusilE"] = [0, round(ph, 4), 0]
    n2 = i // 2
    A = T < T_SW; M = T_SW <= T < T_OUT; V = T_OUT <= T < SL0; L_ = SL0 <= T < SL1; lejos = T_GO + .16 < T < T_RET
    s["chars"] = []
    if not M and not lejos: s["chars"] += ([] if A else [sargento(T)]) + [barbero(T, p)]
    if M or T_OUT <= T < 4.0 or lejos: s["chars"] += [enemigo(T)]
    if 8.9 < T < T_GO + .2:   # con la cámara baja y el sol de frente, la sombra proyectada salía en el cielo
        for c in s["chars"]: c["shOp"] = round(.42 * (1 - ss(8.9, 9.25, T)), 3)
    # cuerda gatillo → muñeca
    if not (M or lejos or (T_OUT <= T < 4.2)):
        c, sn = math.cos(ph), math.sin(ph); g = [.1, 1.42, -.3]; g = [g[0] * c + g[2] * sn, g[1], -g[0] * sn + g[2] * c]; dv = nor([l[0] - p[0], 0, l[2] - p[2]]); near = [round(-.6 * dv[2], 3), 1.35, round(.12 + .6 * dv[0], 3)]
        (fx if abs(math.atan2(p[0], p[2])) > 1.6 else bg).append(dict(t="cuerda", pts=[g, dict(hand="bb", near=near)], w=6, sag=0 if T >= T_PULL else .12 * (1 - ss(9.0, T_PULL, T)) + .02))
    # --- 1 · el espejo ---
    if A:
        k = ss(1.5, T_SW, T); cx = .66; hd0 = [.27, .6 + 6.2 * math.tan(math.radians(11.3)), .1]
        u0, u1 = nor(sub(hd0, [cx, .6, 6.3])), nor(sub([0, MY + 4.75, -43.3], [cx, .6, 6.3])); d = nor(mix(u0, u1, ss(1.15, 2.35, T))); mp = [cx, .6, 6.3]
        mfx = [dict(t="flare", p=[.04, MY + 4.62, -43.0], r=round(60 * math.exp(-((T - T_GLINT - .2) / .16) ** 2) + 26 * ss(1.8, 2.1, T), 1), rot=round(T * .5, 2))] if T > 1.75 else []
        ch = [barbero(T, mp)]; ch[0]["nu"] = None; s["mir"] = dict(p=mp, l=[round(v, 4) for v in add(mp, d, 20)], fov=round(20 - 9.5 * ss(1.0, 2.5, T), 3), t=s["t"], rot=rot, hide=["fachada", "cartel_txt", "vigas", "poste", "espejo"], chars=ch + [enemigo(T)], fx=mfx, obj3=[dict(k="fusil3", p=[.0, MY + 4.32 - 1.2 * (1 - ss(T_ASOMA, T_ASOMA + .5, T)), -43.35], r=[0, math.pi, 0], s=1.15)])
        nrm = [math.sin(YM), 0, math.cos(YM)]; rg = [math.cos(YM) * .315, 0, -math.sin(YM) * .315]; vista = sub(MIR, p)
        if rg[0] * vista[2] - rg[2] * vista[0] > 0: rg = [-v for v in rg]
        bg.append(dict(t="espejo", c=[round(v, 4) for v in add(MIR, nrm, .035)], r=rg, u=[0, .315, 0], br=round(.25 * math.sin(T * 1.2), 3)))
        if .55 < T < 1.15: fx.append(dict(t="flare", p=[-.32, 1.66, -.1], r=round(70 * math.sin((T - .55) / .6 * math.pi), 1), rot=T))
        if T > .9: fx.append(dict(t="latido", a=round(.35 * max(0, math.sin((T - .9) * 7.5)) ** 3, 3)))
        if T > T_SW - .14: fx.append(dict(t="zoomb", k=round(.5 * ss(T_SW - .14, T_SW, T), 3), x=540, y=960))
    # --- 2 · triple zoom y fogonazo ---
    if M:
        s["hide"] = ["fachada", "cartel_txt", "vigas", "poste", "espejo", "sillon", "fusilE"]; o3.append(dict(k="fusil3", p=[.0, MY + 4.32, -43.35], r=[0, math.pi, 0], s=1.15))
        for z in (T_SW, Z1, Z2):
            if 0 <= T - z < .1: fx.append(dict(t="zoomb", k=round(.32 * (1 - (T - z) / .1), 3), x=540, y=900))
        fx.append(dict(t="conc", x=540, y=930, r0=560 if T < Z2 else 470, sd=n2, col="rgba(20,10,8,.85)" if T > Z1 else "rgba(255,255,255,.75)", n=64))
        mz = [0, S[1], -42.85]
        if T < T_F: fx.append(dict(t="flare", p=mz, r=round(40 + 90 * lin(Z2, T_F, T), 1), rot=round(T, 2)))
        else: fx += [dict(t="disparo", p=mz, r=430, ang=1.57), dict(t="flare", p=mz, r=330, l=9), dict(t="flash", a=round(.25 + .75 * lin(T_F + .02, T_OUT, T), 2))]
    # --- 3 · la bala ---
    if T_OUT <= T < T_POLE + .02:
        b = bp(T); esc = 2.6 + .5 * ss(4.4, 4.9, T); o3.append(dict(k="bala", p=[round(v, 4) for v in b], d=D1, spin=round(T * (9 if L_ else 34), 2), s=round(esc, 2)))
        tl = [add(b, D1, -k * (.10 if L_ else .22)) for k in range(12, 0, -1) if b1(T) > k * (.10 if L_ else .22)]
        if len(tl) > 2: (fx if not L_ else bg).append(dict(t="rastro", pts=[[round(v, 3) for v in q] for q in tl], w=13 if L_ else 20, a=.8))
        for k in range(1, 7):
            st = (.34 if L_ else .75); sN = math.floor(b1(T) / st) * st - (k - 1) * st; dd = b1(T) - sN
            if sN > .1 and dd > .06: q = add(S, D1, sN); (bg if L_ and q[2] < .3 else fx).append(dict(t="aro3", p=[round(v, 3) for v in q], n=D1, r=round((.05 + .11 * dd / st * .55) * (1.0 if L_ else 1.35), 3), w=round(8 / (1 + dd), 1), a=round(max(0, .95 - dd / (6 * st)), 2)))
        if V: fx.append(dict(t="cono", p=[round(v, 3) for v in add(b, D1, .063 * esc)], d=D1, r=.24, l=.95, sd=n2, w=5, a=round(.65 - .35 * ss(3.7, 3.95, T), 2)))
    if T_OUT <= T < T_OUT + .16: fx.append(dict(t="flash", a=round(1 - (T - T_OUT) / .16, 2)))
    if T_OUT <= T < 3.95: mz = [0, S[1], -42.85]; bg.append(dict(t="disparo", p=mz, r=round(190 * math.exp(-(T - T_OUT) * 5), 1), ang=1.2)); 
    if 3.72 < T < 4.4: fx.append(dict(t="conc", x=540, y=880, r0=620, sd=n2, g=1.1, a=round(.85 * math.sin(lin(3.72, 4.4, T) * math.pi), 2))); s["blur"] = 0
    # la hoja que parte en dos
    TH = 4.02; hz = add(S, D1, b1(TH) + .25)
    if 3.8 < T < 4.5:
        if T < TH: fx.append(dict(t="hoja", p=hz, r=.17, ang=round(T * 3, 2), sq=.8))
        else:
            for m in (-1, 1): x = T - TH; fx.append(dict(t="hoja", p=[hz[0] + .25 * x * 1.5, hz[1] + m * (.06 + 1.1 * x), hz[2] + 14 * x], r=.17, ang=round(T * 3 + m * 7 * x, 2), sq=.8, m=-m))
    if SL0 - .13 <= T < SL0: fx.append(dict(t="zoomb", k=round(.7 * ss(SL0 - .13, SL0, T), 3), x=540, y=820)); fx.append(dict(t="flash", a=round(.9 * ss(SL0 - .10, SL0, T), 2)))
    if SL0 <= T < SL0 + .16: fx.append(dict(t="zoomb", k=round(.3 * (1 - (T - SL0) / .16), 3), x=540, y=820)); fx.append(dict(t="flash", a=round(.85 * (1 - (T - SL0) / .16), 2)))
    if L_:   # todo se apaga menos ellos
        k = ss(SL0, SL0 + .3, T) * (1 - ss(6.2, SL1, T)); g = round(255 - 90 * k); bg.append(dict(t="tinte", col=f"rgb({g - 14},{g - 4},{min(255, g + 22)})")); fx.append(dict(t="latido", a=round(.28 * max(0, math.sin((T - SL0) * 5)) ** 3, 3)))
        if 5.3 < T < 6.35: fx.append(dict(t="conc", p=[.2, 1.68, .1], r0=640, sd=i // 3, n=46, g=.8, a=round(.55 * math.sin(lin(5.3, 6.35, T) * math.pi), 2)))
        if T > 5.36: fx.append(dict(t="brasas", b=[[round(v, 3) for v in add(bp(T), D1, -.03 * j)] + [.013] for j in range(5)], a=.4)); fx.append(dict(t="flare", p=[round(v, 3) for v in add(bp(T), D1, .19)], r=round(40 + 12 * math.sin(T * 30), 1), rot=round(T * 2, 2), l=8))
    E = espuma(T, p)
    if E and not M and not lejos: fx.append(dict(t="masa", b=E, occ=0 if L_ else 1))
    Pv = [b for b in polvo(T) if math.dist(b[:3], p) > 1.3]
    if Pv: (bg if T < T_B else fx if 0 else bg).append(dict(t="masa", b=Pv, col="#d8c39a", som="#b89c70", ink=.6, ic="#7a6240", a=.92, occ=1))
    # --- 4 · corta el poste ---
    if T >= T_POLE and T < T_BACK + .2:
        x = T - T_POLE; s.setdefault("pos", {})["poste_t"] = [round(.3 + .25 * x, 3), round(.62 + 3.3 * x - 4.9 * x * x, 3), round(4.15 + .35 * x, 3)]; rot["poste_t"] = [round(1.2 * x, 3), 0, round(-9 * x, 3)]
        if x < .4: fx.append(dict(t="chispasI", p=[.3, .72, 4.05], u=round(x, 3)))
        if x < .16: fx.append(dict(t="flare", p=[.3, .74, 4.05], r=round(230 * (1 - x / .16), 1), l=7))
        fx.append(dict(t="conc", p=[.3, .9, 4.1], r0=520, sd=n2, a=round(max(0, .9 - x * 2.6), 2)))
    elif T >= T_BACK + .2: s.setdefault("pos", {})["poste_t"] = [1.15, .12, 3.6]; rot["poste_t"] = [0, .5, 1.57]
    for a, b in ((T_POLE - .16, T_POLE - .02), (T_BACK, T_BACK + .18)):
        if a < T < b: fx.append(dict(t="barrido", dx=round(520 * math.sin((T - a) / (b - a) * math.pi))))
    # --- 5 · cara limpia, sonrisa, cuerda ---
    if 7.35 < T < 8.2: fx.append(dict(t="flare", p=[.13, 1.53, .3], r=round(80 * math.sin((T - 7.35) / .85 * math.pi), 1), rot=round(T, 2), l=4))
    if T_SMILE < T < T_B:
        k = ss(T_SMILE, T_B, T); g = round(255 - 105 * k); bg.append(dict(t="tinte", col=f"rgb({g},{g - 14},{g - 22})")); bg.append(dict(t="aura", occM=1, p=[0, 1.45, -.75], r=round(1.0 + .75 * k + .05 * math.sin(T * 24), 3), a=round(k, 2), time=round(T, 3)))
        em = [[round(1.0 * (H(j, 30) - .5) * 2, 3), round(.5 + ((H(j, 31) + (T - 8) * (.35 + .4 * H(j, 32))) % 1) * 2.0, 3), round(-.9 + .9 * H(j, 33), 3), round(.006 + .009 * H(j, 34), 4)] for j in range(44)]
        bg.append(dict(t="brasas", b=em, a=round(k, 2))); fx.append(dict(t="brasas", b=[[q[0], q[1], .5, q[3]] for q in em if abs(q[0]) > .5], a=round(k, 2)))
        if T > T_PULL - .35: fx.append(dict(t="conc", p=[0, 1.6, 0], r0=600 - 90 * ss(T_PULL, T_B, T), sd=n2, a=round(.8 * ss(T_PULL - .35, T_B, T), 2), n=80, col="rgba(255,240,205,.9)"))
        if T > T_PULL: g = ss(T_PULL, T_B, T); fx.append(dict(t="sacude", dx=round(9 * g * math.sin(i * 2.4), 1), dy=round(9 * g * math.sin(i * 3.1), 1)))
        s["flash"] = round(1.2 * k, 2)
    # --- 6 · su espalda ruge ---
    if T_B <= T < T_GO + .2:
        x = T - T_B; s["flash"] = round(9 * math.exp(-x * 4), 2)
        g = round(255 - 120 * math.exp(-x * 2)); bg.append(dict(t="tinte", col=f"rgb({g},{g - 26},{max(0, g - 40)})")); bg.append(dict(t="onda3", p=[0, .03, 0], r=round(.4 + 6.2 * eo(x / .6, 2), 2), w=round(.9 * (1 - x), 2), a=round(max(0, 1 - x * 1.3), 2)))
        for k in range(3):
            y = x - k * .07
            if y > 0: bg.append(dict(t="aro", occM=1, p=[0, 1.55, -.75], r=round(.4 + 4.6 * eo(y / .5, 2), 2), w=round(26 * (1 - y), 1), a=round(max(0, .95 - y * 1.9), 2)))
        bg.append(dict(t="alas", occM=1, p=[0, 1.45, -.75], s=1.95, u=round(eo(x / .17, 2.5), 3), v=round(ss(.42, .8, x), 3), time=round(T, 3), rot=round(.05 * math.sin(T * 30), 3)))
        fx.append(dict(t="brasas", b=[[round((.3 + 5 * H(j, 40) * x + .8 * H(j, 41)) * math.cos(j * 2.4), 3), round(.9 + 1.3 * H(j, 48) + (2.4 * H(j, 42) - .6) * x * 2 - .8 * x * x, 3), round(-.7 + (.6 + 3 * H(j, 43)) * x * math.sin(j * 2.4), 3), round(.01 + .016 * H(j, 44), 4)] for j in range(60)], a=round(max(0, 1 - x * .9), 2)))
        fx.append(dict(t="conc", p=[0, 1.6, 0], r0=640 + 500 * x, sd=n2, n=84, col="rgba(255,246,220,.95)", a=round(max(0, 1 - x * 1.6), 2)))
        if x < .04: fx.append(dict(t="golpe", inv=1, c=4))
        elif x < .075: fx.append(dict(t="golpe", c=4, b=1.3))
        elif x < .2: fx.append(dict(t="flash", a=round(.5 * (1 - (x - .075) / .125), 2)))
        g = math.exp(-x * 4.5); fx.append(dict(t="sacude", dx=round(46 * g * math.sin(i * 2.6), 1), dy=round(46 * g * math.sin(i * 3.7 + 1), 1), r=round(3.2 * g * math.sin(i * 2.1), 2)))
        for j in range(12): y = x; a = j * 2.3; q = [1.1 * math.cos(a) * (1 + 2 * y), .05 + 2.6 * H(j, 46) * y * 2 - 4.9 * y * y, 1.1 * math.sin(a) * (1 + 2 * y)]; q[1] = max(.03, q[1]); o3.append(dict(k="terron", p=[round(v, 3) for v in q], r=[round(T * 9 + j, 2), j, round(T * 7, 2)], s=round(1 + H(j, 47), 2)))
    # --- 7 · con la bala hasta el molino ---
    if T_GO <= T < T_HIT + .05:
        k = lin(T_GO, T_HIT, T); s["hide"] = ["vigas", "fachada", "cartel_txt"]; q = add(MZ, D2, 41.5 * min(1, .15 + .85 * k)); o3.append(dict(k="bala", p=[round(v, 3) for v in q], d=D2, spin=T * 40, s=5)); tr = [add(q, D2, -j * 1.1) for j in range(14, 0, -1)]
        fx.append(dict(t="rastro", pts=[[round(v, 3) for v in t] for t in tr if t[2] < .5] or [MZ, q], w=26)); fx.append(dict(t="tunel", x=540, y=880, r0=230, u=round(T * 3.1, 3), a=.95)); fx.append(dict(t="zoomb", k=round(.30 * math.sin(k * math.pi), 3), x=540, y=880))
    if lejos:
        x = T - T_HIT; s["hide"] = ["vigas", "fachada", "cartel_txt"]
        if x < 0: o3.append(dict(k="fusil3", p=[.0, MY + 4.32, -43.35], r=[0, math.pi, 0], s=1.3))
        else:   # su fusil sale girando
            o3.append(dict(k="fusil3", p=[round(-.2 - 2.6 * x, 3), round(MY + 4.4 + 6.2 * x - 4.2 * x * x, 3), round(-43 + 5.5 * x, 3)], r=[round(9 * x, 2), round(math.pi + 3 * x, 2), round(14 * x, 2)], s=1.6))
            if x < .5: fx.append(dict(t="chispasI", p=EN, u=round(x, 3)))
            if x < .2: fx += [dict(t="flare", p=EN, r=round(260 * (1 - x / .2), 1), l=7), dict(t="flash", a=round(.55 * (1 - x / .2), 2))]
            if x < .5: bg.append(dict(t="aro", p=EN, r=round(.3 + 6 * x, 2), w=round(24 * (1 - 2 * x), 1), a=round(1 - 2 * x, 2)))
            fx.append(dict(t="conc", p=EN, r0=700, sd=n2, a=round(max(0, .9 - 2 * x), 2)))
            if x > .15:   # estelas de las aspas
                w = min(1, (x - .15) * 1.6); L9 = []
                for m in range(4):
                    a = aspa(T) + m * math.pi / 2 + math.pi / 4
                    for r in (4.25, 3.3): bg.append(dict(t="rastro", pts=[[round(r * math.cos(a - j * .09 * (1 + w)), 3), round(MY + 7 + r * math.sin(a - j * .09 * (1 + w)), 3), -42.4] for j in range(9, -1, -1)], w=round(7 + 6 * w, 1), a=round(.65 * w, 2)))
                fx.append(dict(t="masa", b=[[round(4.6 * math.cos(j * 1.9 + T * 5), 3), round(MY + 3.2 + 1.4 * H(j, 50) + .5 * math.sin(T * 6 + j), 3), round(-42.6 + 1.6 * math.sin(j * 1.9 + T * 5), 3), round(.12 + .16 * H(j, 51), 3)] for j in range(18)], col="#d8c39a", som="#b89c70", ink=.6, ic="#7a6240", a=round(.8 * w, 2), occ=1))
            fx.append(dict(t="sacude", dx=round(34 * math.exp(-x * 5) * math.sin(i * 2.6), 1), dy=round(34 * math.exp(-x * 5) * math.sin(i * 3.7), 1), r=round(1.5 * math.exp(-x * 5) * math.sin(i * 2.1), 2)))
    for a, b, dy in ((T_RET - .14, T_RET + .14, 700),):
        if a < T < b: fx.append(dict(t="barrido", dx=round(300 * math.sin((T - a) / (b - a) * math.pi)), dy=round(dy * math.sin((T - a) / (b - a) * math.pi))))
    # --- 8 · el sillón frena ---
    if T >= T_RET:
        if T < T_CLAC: fx.append(dict(t="arco", p=[0, 1.7, .1], r=300, a0=-2.6 + T * 9, a1=-1.2 + T * 9, a=.8)); fx.append(dict(t="arco", p=[0, 1.2, .1], r=290, a0=.6 + T * 9, a1=2.0 + T * 9, a=.7))
        x = T - T_CLAC
        if 0 <= x < .35: fx.append(dict(t="conc", p=[0, 1.7, .1], r0=560, sd=n2, a=round(.9 - x * 2.5, 2))); fx.append(dict(t="sacude", dx=round(16 * math.exp(-x * 9) * math.sin(i * 2.6), 1), dy=0))
        if 13.62 < T < 14.25: fx.append(dict(t="flare", p=[.23, 1.50, .3], r=round(62 * math.sin((T - 13.62) / .63 * math.pi), 1), rot=round(T, 2), l=4))
        bg.append(dict(t="brasas", b=[[round(3 * (H(j, 60) - .5), 3), round(3.0 - ((H(j, 61) + (T - 12) * .25) % 1) * 2.8, 3), round(-1.2 + 2 * H(j, 62), 3), round(.008 + .008 * H(j, 63), 4)] for j in range(26)], a=.8))
    if T >= T_B: s.setdefault("pos", {})["espejo"] = [-2.6, 0, 1.6]
    s["rot"] = rot; s["fx"] = fx; s["bgfx"] = bg
    if o3: s["obj3"] = o3
    s.pop("blur", None)
    return s
if __name__ == "__main__":
    m = sys.argv[1]
    if m == "frames": print(json.dumps([frame(i) for i in range(int(TOT * FPS))]))
    elif m == "words": print(json.dumps(WORDS, ensure_ascii=False))
    elif m == "key": T = [float(x) for x in sys.argv[2].split(",")]; print(json.dumps([dict(frame(round(t * FPS)), name=f"t{t:05.2f}") for t in T]))
