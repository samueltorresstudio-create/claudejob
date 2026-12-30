# escenas98.py — lo que pasa en cada sitio (lo carga video98.py). Cada función añade a s: ch, fx, bg, ob, hide, offs, rot, sc, pos.
NOCT = dict(col="#5b5a78", som="#45466a", ink=0)   # polvo de noche
YL = D0 + .10                                    # pies encima de los listones
def act(K, t):   # actuación por posturas clave [(instante, valores, llegada)]: s suave · g golpe (acelera) · d frena · o se pasa y se asienta
    if t <= K[0][0]: return list(K[0][1])
    for (a, x, *_), (b, y, *e) in zip(K, K[1:]):
        if t < b: u = lin(a, b, t); e = (e or ["s"])[0]; return mix(x, y, u ** 1.7 if e == "g" else eo(u, 2.4) if e == "d" else back(u, 1.7) if e == "o" else u * u * (3 - 2 * u))
    return list(K[-1][1])
bk = lambda a, b, t, k=1.7: back(lin(a, b, t), k)   # llega pasándose un poco
def tiro(t, B, rep, car, gol, a=.34, b=.08, c=.34):   # golpe con la pala: carga lenta, golpe rápido, vuelve. Cada postura = (dx, dy, giro, inclinación)
    v = list(rep)
    for q in B:
        if q - a <= t < q - b: v = mix(rep, car, ss(q - a, q - b - .05, t))
        elif q - b <= t < q: v = mix(car, gol, ((t - q + b) / b) ** 2)
        elif q <= t < q + c: v = mix(gol, rep, ss(q + .10, q + c, t))
    return v
def conpala(s, who, foot, face, lado, v, tierra=0, otra=None, u=0, n=1, mi=None, **k):   # v = (dx, dy, giro, inclinación[, cadera x, cadera y]) · personaje con la pala; otra = postura de la mano libre, u = cuánto la suelta
    if len(v) > 4: k["cad"] = v[4:6]
    d = pala(lado, v[0], v[1], v[2], v[3], tierra, who=who); q = "R" if lado == "L" else "L"
    if otra and u > 0: d[q] = mz(d[q], otra, u)
    s.ch.append(PH(who, foot, face, d.pop("L"), d.pop("R"), n, mi, lean=v[3], emp=round(1 - min(1, max(0, u)), 3) if otra else 1, **d, **k))
def camina(s, who, foot, d, face, lado=1, n=1, mi=None, prisa=1, brazos=1, **k):   # corre o anda hacia la derecha (lado 1) o la izquierda (-1)
    lg, br = anda(d, 1.0, HH[who]) if prisa else pasos(d * 1.2, HH[who]); f = list(foot); f[1] += (.05 if prisa else .02) * br * br; A = 120 if prisa else 60
    L = k.pop("L", None) or F(A - 40 * br, (-160 if prisa else 60) + 90 * br * lado); R = k.pop("R", None) or F(A - 40 * br, (-160 if prisa else 60) - 90 * br * lado)
    s.ch.append(PH(who, f, face, L, R, n, mi or (.7 * lado, 0), legIK=lg, lean=k.pop("lean", (13 if prisa else 4) * lado), **k))
def media(t, a, d=.32):   # media vuelta: el cuerpo se estrecha (nunca menos de 0,6) y pasa de espaldas a frente justo en lo más estrecho; se agacha un pelo al girar
    u = lin(a, a + d, t); return dict(nuca=1 if u < .5 else None, sx=round(1 - .38 * math.sin(pi * u) ** 1.5, 3) if 0 < u < 1 else None), ss(0, 1, u), hop(u)
def suelo98(x, w): return -FON(x, w) + .10
# ------------------------------------------------ 1-3 · derriba la pared; el sargento; «es que así no cabe»
A0, A1, A2 = [-.63, YL, 1.35], [-.12, YL, 1.35], [.06, YL, 1.35]; TG = [-.03, T_PAR, T_TRI]; GX_ = [.98, YL, 1.35]
TL = T_TRI + 1.20; TJ = [TL - .42, TL - .20]; TB = TL + .62; TH = T_AG - .76   # palanca: dos tirones y cede; saco en el casco; tablón a un lado
ZAR = [(T_AG + .16, .9), (T_AG + .44, -1), (T_ES + .02, 1), (T_ES + .26, -1), (T_ES + .54, .7), (T_NOS + .05, 1), (T_NOS + .30, -.8), (T_TU + .10, 1), (T_TU + .34, -.9), (T_TU + .60, .6)]
BG = [T_AG + .38 + .52 * j for j in range(int((T_SU - T_AG - .40) / .52) + 1)]   # paladas en el aire, con la mano que le queda
def zaran(t): return sum(g * hop((t - a) / .27) for a, g in ZAR)
def panel(s, t, n, x, a, d, A, r0=0):   # un panel de tablas que cae hacia él y rebota
    u = lin(a, a + d, t) ** 2; b = abs(golpe(t, a + d, 9, 20)) * .10; s.pos[f"pf{n}"] = mix([x, -1.57, -.40], A, u); s.rot[f"pf{n}"] = [r0 + (1.48 - r0) * u - b, -.10 * u, .10 * u]
REP, CAR, GOL = (.44, .92, 24, 2, 0, 12), (.41, 1.18, -22, -13, -75, 45), (.46, .88, 70, 15, 75, 62)
KD = []   # los tres golpes a la pared: carga con la cadera, pega, rebota, la pala se queda clavada, dos tirones y sale
for a_ in TG: KD += [(a_ - .46, REP), (a_ - .22, CAR), (a_ - .14, (.41, 1.20, -28, -15, -35, 72)), (a_, GOL, "g"), (a_ + .07, (.44, .94, 52, 10, 62, 26), "d"), (a_ + .15, (.45, .91, 63, 13, 62, 46)), (a_ + .25, (.44, .92, 60, 4, -5, 78)), (a_ + .32, (.45, .91, 63, 10, 40, 50)), (a_ + .45, (.39, 1.03, 6, -9, -50, 22) if a_ > 0 else (.41, .98, 14, -2, 0, 18)), (a_ + .55, REP)]
PLb = (-.13, .32, -176, -3, 0, 0); TC = T_TRI + .52; MET, TIR = (-.34, .86, -62, -12, -60, 50), (-.20, .98, -34, 17, 80, 62)
KP = [(TC + .02, PLb), (TJ[0] - .10, MET), (TJ[0], (-.35, .85, -64, -15, -78, 78)), (TJ[0] + .10, mix(MET, TIR, .46), "d"), (TJ[1] - .02, mix(MET, TIR, .22)), (TJ[1] + .11, mix(MET, TIR, .85), "d"), (TL, mix(MET, TIR, .80)), (TL + .13, (-.24, 1.02, -26, 17, 80, 24), "d"), (TL + .32, (-.42, .82, -8, -3, -30, 24)), (TL + .46, (-.46, .76, -5, 1, 0, 6)), (TB, (-.46, .76, -5, 1, 0, 6)),
      (TB + .07, (-.45, .70, -7, 4, 8, 105), "d"), (TB + .24, (-.46, .76, -5, -1, -5, -4), "o"), (TH - .46, (-.44, .66, -9, 18, 80, 175)), (TH - .36, (-.44, .64, -9, 15, 55, 195)), (TH - .15, (-.47, .78, -3, -10, -70, 40)), (TH - .09, (-.47, .78, -3, -11, -55, 62)), (TH + .02, (-.42, .84, -8, 17, 100, 25), "g"), (TH + .16, (-.41, .86, -9, 19, 92, 38), "d"), (TH + .40, (-.46, 1.08, 8, 3, -10, 10)), (TH + .56, (-.43, 1.14, 14, 9, 0, 8))]
def derriba(t, s):
    if t > T_R + .42: return
    s.hide += ["sf3"] + (["sf4"] if t >= T_TRI else []) + (["sf2"] if t >= TL + .02 else [])
    # --- paneles que caen hacia él, sacos que ruedan, la tabla del primer golpe ---
    u = lin(-.62, .24, t) ** 1.35; b = abs(golpe(t, .24, 9, 20)) * .10; s.pos["pf3"] = mix([.02, -1.57, -.40], [.42, -1.44, -.15], u); s.rot["pf3"] = [mix([0], [1.50], u)[0] - b, .08 * u, -.12 * u]
    panel(s, t, 4, 1, T_PAR + .05, .46, [1.42, -1.40, -.22], .06 * hop((t - T_PAR) / .12))
    panel(s, t, 2, -1, TL, .46, [-1.12, -1.40, -.20], .10 * eo((t - TJ[0]) / .10) + .12 * eo((t - TJ[1]) / .10) - .02 * math.sin(t * 40) * visto(t, TJ[0], TL))
    saco(s, t, -.22, .70, [.95, .55, .05], [-.35, -1.44, 1.05], .16, [.5, .3, -1.0], [1.55, .1, .95], "tabla3")
    saco(s, t, -.22, .62, [.10, .45, -.55], [.62, -1.35, .75], .1, [0, .2, 0], [2.1, .7, 0]); saco(s, t, -.08, .70, [.35, .30, -.6], [-.30, -1.36, .35], .1, [0, .1, 0], [-1.9, .3, .1])
    if t >= T_TRI:
        for j, (x, y, B, r) in enumerate([(.75, .12, [.70, -1.34, .55], [2.2, .3, 0]), (1.25, .12, [2.05, -1.35, .55], [1.9, -.4, 0]), (.95, .31, [1.22, -1.16, .30], [2.6, .8, 0]), (1.45, .31, [1.95, -1.35, .10], [3.2, .2, 0]), (.75, .50, [1.95, -1.35, 1.15], [4.2, -.5, 0]), (1.25, .50, [1.62, -1.17, .45], [3.6, .5, 0])]): saco(s, t, T_TRI + .02 + .03 * j, .50 + .03 * j, [x, y, -.74], B, .22 + .05 * (j % 3), [0, 0, 0], r)
    if t >= TL + .02:
        for j, (x, y, B, r) in enumerate([(-1.25, .12, [-1.35, -1.20, .50], [2.2, .3, 0]), (-.75, .12, [-.78, -1.20, .25], [1.9, -.4, 0]), (-1.05, .31, [-1.10, -1.20, .95], [2.6, .8, 0]), (-1.25, .50, [-1.55, -1.18, .10], [3.2, .2, 0])]): saco(s, t, TL + .04 + .04 * j, .50 + .03 * j, [x, y, -.74], B, .22 + .05 * (j % 3), [0, 0, 0], r)
        CAS = [A2[0] + .02, YL + 1.74, 1.33]   # y este, al casco: rebota y rueda
        if t < TB: saco(s, t, TL + .04, TB - TL - .04, [-.75, .50, -.74], CAS, .42, [0, 0, 0], [3.0, .2, .1])
        else: saco(s, t, TB, .50, CAS, [-.62, -1.24, 1.30], .22, [3.0, .2, .1], [3.1, .6, 2.9])
    for a, P, n in ((.0, [.3, -.1, -.2], 9), (T_PAR, [1.0, -.4, -.3], 11), (T_TRI, [1.0, .35, -.6], 9), (TJ[0], [-.5, -.2, -.3], 5), (TL, [-.7, -.1, -.4], 11)): s.ob += vuelan(t, a, P, [.1, 2.2, 1.3], n, 7, .55, 1.6, D0 + .05, vida=1.1, bota=.25)
    for a, P in ((.30, [.4, -1.45, .55]), (T_PAR + .51, [1.35, -1.45, .5]), (T_TRI + .55, [1.1, -1.2, .7]), (TL + .46, [-1.0, -1.40, .7]), (TB + .50, [-.62, -1.35, 1.3])): polvo(s, t, a, P, 12, .11, 61, 1.2); sacude(s, t, a, 5, 9, .35)
    for a in TG[1:] + [TL]: sacude(s, t, a, 9, 7, .3)
    # --- el tablón: del suelo a la mano, y a volar ---
    TAB = [A2[0] + .75, -1.33, 1.62]; TM_ = [A2[0] + 1.31, YL + .98, 1.385]
    if t >= TL + .46 - .2 and t < TH: q = ss(TH - .42, TH - .32, t); g = ss(TH - .32, TH - .10, t); s.ob.append(dict(k="tablon3", p=r3(mix(TAB, TM_, 0)), r=r3(mix([1.45, .1, 1.2], [0, .1, 1.15], g)), s=1.0, en=dict(id="al_1", lado="R", d=r3([.20 + .28 * g, -.02 - .19 * g, .10]), u=round(q, 3))))
    elif t >= TH: saco(s, t, TH, .62, TM_, [3.3, -1.3, .9], .55, [0, .1, 1.15], [.6, .4, -5.6], "tablon3", 1.0)
    # --- el albañil ---
    if t < T_P + 1.0:
        x = keys([(.40, 0), (.92, 1)], t); f = mix(A0, A1, x); m = 0 < x < 1; k = {}; hd = None; tk = None; otra = None; so = 0; face = "k_chulo"; mi = (.5, .1); tr = 0; lado = "R"; pz = 1
        if m: k["legIK"] = pasos((f[0] - A0[0]) * 1.3, 1.28)[0]
        PR, PL_ = (.13, .32, 176, 3, 0, 14), PLb   # se pasa la pala de mano por abajo, sin taparse la cara
        if t < TC:
            v = act(KD, t); w = ss(T_TRI + .20, TC - .04, t); v = mix(v, PR, w); otra = M("al", -.13, .32, "L", front=1); so = ss(TC - .26, TC - .05, t)
        else:
            lado = "L"; q = ss(TC, TC + .30, t); f = mix(A1, A2, q); mi = (-.6, .1)
            if 0 < q < 1: k["legIK"] = pasos((f[0] - A1[0]) * 1.4, 1.28)[0]
            v = act(KP, t); f[0] += .05 * hop((t - TL) / .5); face = "k_esfuerzo" if TJ[0] - .1 < t < TL + .1 else "k_chulo"
            if t > TL: so = ss(TL + .05, TL + .35, t); otra = F(60, 70, front=1)
            if t > TL: mi = (-.6, -.3); hd = [0, 3 * hop((t - TL - .05) / .3), 0]
            c = hop((t - TB) / .26); k["squash"] = .09 * c; hd = [0, 9 * c, 3 * c] if t > TB else hd
            if TB < t < TB + .30: face = "k_sorpresa"; mi = (0, .8)
            if t > TB + .22:   # recoge el tablón del suelo y lo lanza a un lado sin mirar
                q = ss(TB + .24, TH - .42, t) * (1 - ss(TH - .34, TH - .10, t)); g = ss(TH - .34, TH - .12, t); c = ss(TH - .12, TH, t) ** 2; so = 1 - ss(TH + .14, TH + .70, t); otra = mz(mz(F(60, 70, front=1), M("al", .50, .22, "R", v[3], front=1, s=1), q), M("al", .40, 1.14, "R", v[3], front=1, s=1), g); otra = mz(otra, M("al", .80, .92, "R", v[3], front=1), c); mi = (.7, -.6) if t < TH - .3 else (.7, .2); hd = [4 * q, 6 * q, 5 * q]
                if t > TH + .10: mi = (-.5, .2)
        ba = (T_SU + .02, T_SU + .40)
        if t > T_AG - .02:   # el sargento lo levanta del cuello y lo zarandea; él sigue dándole a la pala en el aire
            z = zaran(t); xn = .17 * z; xf = .19 * zaran(t - .10); u = lin(T_SU, T_SU + .17, t) ** 2; lv = (bk(T_AG + .04, T_AG + .30, t, 1.5) - .10 * ss(T_NOS - .1, T_NOS + .1, t) * (1 - ss(T_TU - .1, T_TU, t)) - .05 * abs(z)) * (1 - u); DA, DB_ = (-.44, .34, -163, 0, 0, 0), (-.52, .60, -108, 0, 0, 0)
            v = mix(v, DB_, ss(T_AG, T_AG + .22, t))
            for b in BG: v = mix(v, DA, lin(b - .10, b, t) ** 2 * (1 - ss(b + .05, b + .30, t)))
            v = mix(v, (-.46, .74, -5, 0, 0, 0), ss(T_SU, T_SU + .3, t)); kk = min(1, lv * 1.4) if lv > 0 else 0; v[3] = 57 * (xn - xf) * kk - 4 * lv + 6 * ss(T_AG - .02, T_AG + .05, t) * (1 - ss(T_AG + .05, T_AG + .2, t)); v[4:] = [0, 125 * hop((t - T_SU - .15) / .30) - 14 * hop((t - T_SU - .43) / .25)]; pz = 0 if lv > .03 else 1; v[2] += 10 * z * lv; f = [A2[0] + xf * lv - .06 * lv, YL + .42 * lv, f[2]]; mi = (-.6, -.4) if t < T_NOS or t > T_TU + .3 else (.75, .35); face = "k_sorpresa" if t < T_AG + .30 else "k_chulo" if t < T_SU + .3 else "k_chulo"
            w = ss(T_AG + .5, T_AG + .75, t) * (1 - ss(T_SU, T_SU + .2, t)); so = ss(T_AG, T_AG + .1, t); otra = mz(F(120, -120 + 70 * math.sin(t * 9) * lv, front=1), F(95, 20 + 60 * math.sin(t * 7), front=1), w); otra = mz(otra, F(60, 60), ss(T_SU + .05, T_SU + .3, t)); hd = [3 * lv - 9 * zaran(t - .13) * lv, 3 * abs(z) * lv, -13 * zaran(t - .12) * lv]
            if lv > .03: k["legIK"] = patas(math.sin((t - T_AG) * 9.5) * lv, 1.25); k["air"] = .42 * lv
            c = hop((t - T_SU - .15) / .28); k["squash"] = .07 * c
            q = ss(T_SU + .36, T0[2] + .20, t); f = mix(f, [-.32, YL, f[2]], q)
            if 0 < q < 1: k["legIK"] = pasos(-.38 * q * 1.3, 1.28)[0]
        if t > T0[2] - .1:   # mide el hueco con la pala atravesada y señala el tanque
            face = "k_contento" if t > T_ASI - .05 else "k_chulo"; TX = T0[2] + .28; q = ss(TX, TX + .36, t); g = ss(T_CABE - .22, T_CABE + .02, t); w = hop((t - T_ASI + .05) / .30) + hop((t - T_ASI - .35) / .30)
            mi_ = .15 * math.sin((t - TX) * 5.2) * ss(TX + .2, TX + .5, t) * (1 - ss(T_NOCA - .1, T_NOCA + .1, t)); lado = "L" if t < TX else "R"; v = mix([-.46, .74, -5, 0, 0, 0], PL_, ss(T0[2] - .1, TX, t)) if t < TX else mix(PR, [.28 + .05 * w + mi_, .74 + .03 * w, 90, 2, 260 * mi_, 26 + 24 * w - 40 * g], q); v[1] -= .40 * (q - q ** 2.6) if t >= TX else 0; v[0] += .16 * hop(q) if t >= TX else 0; v[3] += 3 * g + 30 * mi_; so = g if t >= TX else 1; otra = mz(F(40, 150) if t >= TX else mz(F(60, 60), M("al", .13, .32, "R", front=1), ss(TX - .25, TX - .04, t)), M("al", -.40, 1.40 + .03 * hop((t - T_CABE) / .2), "L", v[3], front=1), g); tk = habla(t, T_ASI, ult(2)); mi = (.5, .3 + .5 * g); hd = [3 * q, 3 * w - 6 * g, 6 * q * math.sin((t - T_NOCA) * 9) * ss(T_NOCA - .1, T_NOCA, t) + 5 * g]
        conpala(s, "al", f, face, lado, v, tr, otra, so, 1, mi, head=hd, talk=tk, peso=pz, **k)
        for j, b in enumerate(BG): s.ob += vuelan(t, b, [A2[0] - .72, D0 + .22, 1.40], [-.5, 2.7, .5], 7, 25 + j, .6, 1.3, D0 + .05, vida=.9, bota=.2)
    # --- el sargento ---
    if T_SG < t < T_P + 1.0:
        x = keys([(T_SG, 3.6), (T_AG - .06, GX_[0])], t); f = [x, YL, GX_[2]]
        if t < T_AG - .06: q = hop((t - TH - .08) / .42); camina(s, "sg", f, 3.6 - x, "k_rabia" if q < .3 else "k_sorpresa", -1, squash=.22 * q, lean=-9 - 10 * q + 5 * ss(T_AG - .35, T_AG - .1, t))   # se agacha: el tablón le pasa por encima de la gorra
        else:
            al = s.ch[-1]; z = zaran(t); tira = eo((t - T_AG + .06) / .12); u = ss(T_SU, T_SU + .14, t); b = ss(T_SU + .10, T_SU + .55, t); za = zaran(t + .04); q0 = ss(T_NOS - .10, T_NOS + .10, t) * (1 - ss(T_TU - .12, T_TU, t)); KS = act([(T_AG - .06, (-9, 30, 10)), (T_AG + .03, (-15, -70, 95), "d"), (T_AG + .12, (-6, -10, 125)), (T_AG + .30, (-9, 35, -8), "o"), (T_AG + .46, (-11, 20, 14)), (T_SU, (-11, 10, 30)), (T_SU + .13, (6, 60, 8), "d"), (T_SU + .34, (-2, -20, 26)), (T_SU + .62, (3, 18, 10)), (T_ASI - .30, (-5, -34, 22)), (T_ASI + .12, (4, 26, 12)), (T_NOCA - .06, (-3, -20, 26)), (T_CABE + .10, (3, 14, 4), "o"), (T_CABE + .5, (0, 0, 10))], t); lean = KS[0] + (6.5 * za + 3 * q0) * (1 - u); cad = [KS[1] + (55 * za + 18 * q0) * (1 - u), KS[2] + 34 * abs(za) * (1 - u)]; f = mix([f[0] + .10 * z, YL, f[2]], [.80, YL, .10], b); k_ = 1 - u
            c1, c2 = HP(al["foot"], .06, .80, al["lean"]), HP(al["foot"], .20, .76, al["lean"]); L = mz(F(150, -200, front=1), MP("sg", f, c1, "L", lean, front=1), tira); R = mz(F(190, -190, front=1), MP("sg", f, c2, "R", lean, front=1), tira)
            q = q0; R = mz(R, M("sg", .38 + .07 * hop((t - T_NOS - .12) / .2) + .05 * hop((t - T_NOS - .38) / .2), 1.33, "R", lean, front=1), bk(T_NOS - .20, T_NOS + .14, t) if t < T_NOS + .2 else q); p = ss(T_TU - .10, T_TU + .06, t) * k_; w = max(hop((t - a) / .24) for a in (T_TU + .06, T_TU + .36, T_TU + .66)); R = mz(R, M("sg", -.10 - .17 * w, .93 + .03 * w, "R", lean, front=1), p)
            hands = ss(T_SU + .25, T_SU + .60, t) * (1 - ss(T_ASI + .1, T_ASI + .4, t)); L = mz(L, F(70, 60), u); R = mz(R, F(70, 60), u); L = mz(L, F(150, -330, front=1), hands); R = mz(R, F(150, -330, front=1), hands); sh = ss(T_NOCA, T_NOCA + .3, t); L = mz(L, F(190, -40), sh); R = mz(R, F(190, -40), sh)
            s.ch.append(PH("sg", f, "k_rabia" if t < T_SU + .2 else "k_sorpresa", L, R, 1, (-.7, .15) if t < T_CABE else (-.2, .7), lean=lean, head=[-4 * abs(z) * k_, 5 * abs(z) * k_ - 3, -4 + 6 * q], talk=habla(t, T_ES, T_SU), legIK=pasos((f[2] - 1.35) * 1.2, 1.4)[0] if 0 < b < 1 else None, cad=cad, squash=.03 * hop((t - T_SU) / .2)))
            polvo(s, t, T_AG - .06, [GX_[0], YL, GX_[2]], 9, .08, 62)
GOLPES += [dict(quien="al_1", t=round(a, 3), tipo="casco", fuerza=q) for a, q in ((TB + .01, 1.0), (T_AG + .04, .9), (T_ES + .05, .7), (T_ES + .55, .6), (T_NOS + .08, .7), (T_TU + .13, .8), (T_TU + .62, .6), (T_SU + .17, .9))] + [dict(quien="sg_1", t=round(TH + .24, 3), tipo="casco", fuerza=.5)]
# ------------------------------------------------ el tanque: humo, chorros de tierra, sombra, encendido
def tanq(t, s):
    v = vel(t); z = tanque(t)[1]
    if abs(v) > .25:   # polvo detrás de las cadenas y tierra que escupen
        for q in range(2):
            for j in range(5):
                e = (t * 1.6 + j / 5 + q * .1) % 1; sx = 1.25 * (1 if q else -1); s.ob.append(dict(k="polvo3", p=r3([sx + .35 * (H(j, 3 + q) - .5), .15 + .55 * e, z - 2.3 - .9 * e]), s=round((.5 + 1.0 * e) * min(1, abs(v) * .8), 2), o=round(.55 * (1 - e) * min(1, abs(v)), 2), spin=j))
    enc = t > T_P + .5 and not T_PARA + .25 < t < T_ARR and t < T_CRA + .4
    if enc and not C1 <= t < C2:
        for sx in (-.62, .62):
            for j in range(3): e = (t * 1.9 + j / 3 + (.2 if sx > 0 else 0)) % 1; P = TK([sx, 1.7 + .7 * e, -2.95 - .55 * e], t); s.ob.append(dict(k="humo3", p=r3(P), s=round(.22 + .55 * e, 2), o=round(.5 * (1 - e), 2), spin=j))
    if t < T_P: # ralentí: el casco vibra un pelo cuando nos apunta
        pass
    for sx in (-.62, .62): humo(s, t, T_ARR - .08, TK([sx, 1.7, -2.95], t), [.2, .9, -1.3], 7, 43, .9, .4, 1.6, .9, .4)
# ------------------------------------------------ 4 · todo le rebota y cruza la de delante como quien pisa una raya
FBU, FBV = W(CP, 385, 6.2, .06), W(CP, 830, 6.1, .06)
HP4 = [[1.05, 2.75, 1.0], [1.60, 1.30, 1.9], [1.15, 2.95, -.5], [1.60, 1.25, -1.9]]; VA = [[3.2, 3.4, 2.4], [4.5, 2.2, 3.6], [6.5, 1.1, .6], [3.5, 3.6, -2.6]]
def mirones(t, s):
    if not visto(t, T_P + .30, T_N + .85): return
    for a, P, V in zip(HB, HP4, VA):
        H0 = TK(P, a); y = t - a
        if -.20 <= y < 0: u = 1 + y / .20; A = [H0[0] + 3.4, H0[1] + .5, H0[2] + 6.5]; s.ob.append(dict(k="obus", p=r3(mix(A, H0, u)), r=[.05, .48, 0], s=1.6))
        if 0 <= y < .85: s.ob.append(dict(k="obus", p=r3([H0[0] + V[0] * y, H0[1] + V[1] * y - 4.0 * y * y, H0[2] + V[2] * y]), r=[round(y * 17, 2), .5, 0], s=1.6))
        if 0 <= y < .16: s.ob.append(dict(k="chispa8", p=r3([H0[0] + .25, H0[1], H0[2]]), s=round(1.25 * (1 - .55 * y / .16), 2), o=1))
        sacude(s, t, a, 6, 6, .25)
    for a, z in ((T_PISA + .10, -16.35), (T_RAY - .05, -15.95)): polvo(s, t, a, [2.2, .05, z], 14, .16, 64, 1.3); s.ob += vuelan(t, a, [2.0, .1, z], [.6, 1.6, .4], 8, 65, .7, 1.2, 0, vida=.9)
    # a cada obús se encogen (él primero, ella… el flaco un pelo después); luego el gordo se anima, le da con el codo y señala el tanque; el flaco dice que no, traga saliva y se le agarra al brazo
    d = max(hop((t - a - .06) / .34) for a in HB); dd = max(hop((t - a - .13) / .36) for a in HB); gu_, su, hu = media(t, HB[3] + .50); gv_, sv, hv = media(t, HB[3] + .33 + .68); tb = .012 * math.sin(t * 70) * tiembla(t); m = ss(T_RAY - .10, T_RAY + .08, t); A = HB[3] + .33
    jj = hop((t - T_RAY + .10) / .26); j2 = hop((t - T_RAY + .02) / .28); poke = max(hop((t - A - .48) / .20), hop((t - A - .70) / .20)); CO = [A + .58, A + .80]
    q = act([(A - .15, (0, 0, 10, 0, 0)), (A + .22, (7, 35, -14, 4, -7), "o"), (A + .44, (-4, -30, 28, 0, 0)), (CO[0], (13, 78, 20, 5, 6), "g"), (CO[0] + .10, (1, 5, 22, 1, 0)), (CO[1], (13, 78, 20, 5, 6), "g"), (A + 1.02, (-2, -10, 6, -2, -5)), (A + 1.22, (9, 45, -12, 5, 7), "o"), (T_CRU + .20, (5, 15, 15, 3, 2)), (T_CRU + .42, (5, 28, 30, 3, 4), "d"), (T_PISA - .1, (2, 0, 55, 0, -2)), (T_RAY - .16, (-7, -55, 118, -3, -8)), (T_RAY - .04, (-2, 0, -10, 0, 0), "d"), (T_RAY + .16, (3, 15, 98, 0, 4), "g"), (T_RAY + .36, (0, 0, 0, 0, 0), "o"), (T_RAY + .66, (-5, -38, 24, -5, -5)), (T_RAY + 1.0, (5, 32, 34, 4, 6))], t)
    sen = ss(A + .98, A + 1.14, t) * (1 - ss(T_CRU + .16, T_CRU + .34, t)); ref = ss(A + .34, A + .46, t) * (1 - ss(A + .92, A + 1.04, t)); jb = max(hop((t - A - 1.14) / .18), hop((t - A - 1.36) / .20)); ca_ = ss(T_PISA - .15, T_PISA + .10, t); cb_ = ss(T_PISA + .05, T_PISA + .32, t); bj = ss(A - .1, A + .2, t) * (1 - ca_)
    L = mz(F(150, -200 - 60 * d), F(40, -300, front=1), d); R = mz(F(150, -230 - 60 * d), F(40, -310, front=1), d); L = mz(L, F(95, -20 + 30 * hop((t - A - .3) / .9)), bj); R = mz(R, F(90, 20), bj); R = mz(R, M("bu", .36 + .16 * poke, .86, "R", q[0], front=1), ref); R = mz(R, M("bu", .50 + .06 * jb, 1.16 + .04 * jb, "R", q[0], front=1), sen); L = mz(L, F(60, -300, front=1), ca_); R = mz(R, F(60, -300, front=1), cb_); L = mz(L, F(150, -330, front=1), m); R = mz(R, F(150, -330, front=1), m)
    ac = .26 * ss(A + .16, A + .40, t) * (1 - ss(A + .92, A + 1.12, t)) + .20 * ss(T_CRU + .18, T_CRU + .42, t) * (1 - m); s.ch.append(PH("bu", [FBU[0] - .07 * su, FBU[1] + tb + .10 * jj + .19 * su, FBU[2] - ac], "k_sorpresa" if t < T_CRU + .30 or t > T_RAY - .08 else "k_preocupado", L, R, 2, (.6, .1) if t < T_RAY + .5 else (.7 * (1 if t < T_RAY + .8 else -.6), .1), **gu_, lean=q[0] + 3 * d, cad=[q[1], q[2] + 95 * d + 34 * hu], squash=.04 * d, head=[q[3], 8 * d, q[4]]))
    w = act([(HB[0], (0, 0, 20, 0, 0)), (A - .1, (3, 15, 60, 0, 0)), (CO[0] + .01, (0, 0, 66, 0, 0)), (CO[0] + .10, (10, 62, 45, 2, 10), "d"), (CO[1] + .01, (1, 8, 60, 0, 0)), (CO[1] + .10, (11, 66, 48, 2, 10), "d"), (A + 1.06, (0, 0, 30, -7, 0)), (A + 1.20, (0, 0, 30, 8, 0)), (A + 1.34, (0, 0, 34, -8, 0)), (A + 1.48, (-2, -10, 40, 5, 3)), (T_CRU + .16, (2, 10, 45, 0, 0)), (T_CRU + .40, (-5, -30, 40, -3, -5), "d"), (T_PISA - .05, (-3, -24, 90, -2, 4)), (T_RAY - .10, (-5, -34, 140, -3, 5)), (T_RAY + .04, (-2, 0, -10, 0, 0), "d"), (T_RAY + .26, (2, 10, 110, 0, -4), "g"), (T_RAY + .46, (-1, 0, 12, 0, 0), "o"), (T_RAY + .80, (5, 38, 60, 5, 7)), (T_RAY + 1.1, (-3, -20, 95, -4, -5))], t); p = ss(T_CRU + .12, T_CRU + .28, t) * (1 - m); gu = hop((t - A - 1.52) / .26)
    L = mz(F(150, -200 - 60 * dd), M("bv", -.50, .60, "L", w[0], front=1, s=1), p); L = mz(L, F(110, -10, front=1), ss(A - .05, A + .25, t) * (1 - p) * (1 - m)); R = mz(F(150, -230), F(60, -260, front=1), max(dd, ss(T_PISA, T_PISA + .3, t))); R = mz(R, F(170, -260, front=1), m); L = mz(L, F(170, -260, front=1), m)
    s.ch.append(PH("bv", [FBV[0] + .05 * sv, FBV[1] + tb + .12 * j2 + .23 * sv, FBV[2]], "k_preocupado" if HB[3] + .90 < t < T_RAY - .02 else "k_miedo", L, R, 2, (-.7, .2), **gv_, lean=w[0], cad=[w[1], w[2] + 105 * dd + 34 * hv], squash=.04 * dd, head=[w[3], 6 * dd + 9 * gu - 4 * hop((t - A - 1.74) / .2), w[4]]))
# ------------------------------------------------ 5 · solo lo ha parado la noche
FA5, FS5 = [-.20, YL, 1.55], [.90, YL, 1.40]; FAR = [.30, -1.32, .95]
def parada(t, s):
    if t > T_P + 1.0 and t < T_R + .42:
        if t > T_N: s.pos["farol2"] = FAR
        if t > T_N - .05:
            tb = .012 * math.sin(t * 66) * tiembla(t); gir = ss(T_PARA + .36, T_PARA + .62, t); P = T_PARA; tug = [T_N + .62, T_N + 1.02, T_N + 1.44]; tu = sum(hop((t - a - .05) / .30) for a in tug)   # el sargento se le arrima, se le cuelga del brazo y le da tirones; él ni se inmuta
            q = act([(T_N, (-2, -20, 14, 0, 0)), (T_N + .55, (1, 10, 8, 0, 2)), (T_N + 1.2, (-3, -28, 20, -2, -4)), (P, (-2, -18, 16, -2, -3)), (P + .05, (-1, -10, 60, 0, 0), "d"), (P + .22, (0, 0, -6, 0, 0), "o"), (P + .40, (0, 0, 14, 0, 0)), (P + .70, (-4, -40, 22, -3, -5), "o"), (P + 1.05, (2, 22, 12, 2, 4))], t); la_ = q[0] + 7 * tu; af = [FA5[0], FA5[1] + tb, FA5[2]]
            conpala(s, "al", af, "k_chulo", "L", [-.40, .78 + .06 * hop((t - P - .30) / .3), -4 + 5 * tu, la_, q[1] + 46 * tu, q[2] + 12 * tu], 0, mz(F(40, 150), M("al", .34, 1.02, "R", front=1), gir), 1, 5, (.35, .45) if not visto(t, tug[1] + .1, tug[2] + .1) else (.8, -.1), head=[q[3] - 5 * tu, 5 * hop((t - P - .1) / .3) + 4 * hop((t - P - .72) / .3), q[4] - 5 * tu])
            x = keys([(T_N + .18, FS5[0]), (T_N + .56, .62), (P + .62, .62), (P + .95, .74)], t); mo = visto(t, T_N + .18, T_N + .56) or visto(t, P + .62, P + .95); f = [x, FS5[1] + tb, FS5[2]]; ga = bk(T_N + .58, T_N + .94, t, 1.2) * (1 - ss(P + .50, P + .68, t)); tr_ = sum(hop((t - a) / .28) for a in tug)
            w = act([(T_N, (7, 40, 50, 2, 0, 4)), (T_N + .20, (4, 20, 75, 2, 0, 4)), (T_N + .56, (-8, -45, 62, -3, 0, -4)), (T_N + .95, (-4, -20, 98, -2, 2, -2)), (T_N + 1.35, (-9, -46, 92, -4, 0, -5)), (P - .12, (-6, -34, 138, -3, 3, -5)), (P + .03, (-10, -52, 182, -4, 8, -8), "g"), (P + .26, (-9, -48, 178, -4, 8, -8)), (P + .50, (-2, -8, 70, -1, -2, -2)), (P + .72, (3, 18, -10, 1, -8, 2), "o"), (P + .98, (1, 5, 62, 0, 5, 4)), (P + 1.2, (0, 0, 40, 0, 2, 0))], t); gul = [P - .42, P + .30]
            lean = w[0] + 6 * tr_; fr = ss(P + .52, P + .66, t); an = ss(P + .66, P + .95, t); L = mz(F(150, -330, front=1), MP("sg", f, HP(af, .22, .80, la_), "L", lean, front=1), ga) if t < P + .45 else mz(F(60, 90), MP("sg", f, HP(af, .22, .80, la_), "L", lean, front=1), ga); R = mz(F(150, -330, front=1), M("sg", .07, 1.03, "R", lean, front=1), ss(T_N + .30, T_N + .52, t)); R = mz(R, M("sg", .04 + .20 * an, 1.40 - .20 * an * an, "R", lean, front=1), fr)
            s.ch.append(PH("sg", f, "k_miedo" if t < P + .42 else "k_contento", L, R, 5, (-.3, .5), lean=lean, cad=[w[1] + 40 * tr_, w[2]], legIK=pasos((FS5[0] - x) * 1.5, 1.4)[0] if mo else None, head=[w[3] - 4 * tr_, w[4] + sum(9 * hop((t - g) / .22) - 5 * hop((t - g - .18) / .22) for g in gul), w[5]]))
    sacude(s, t, T_PARA - .05, 5, 10, .4)
    if visto(t, T_PARA - .05, T_PARA + .6): polvo(s, t, T_PARA - .05, [0, .1, -6.5], 14, .16, 66, 1.6, NOCT)
GOLPES += [dict(quien="al_5", t=round(T_PARA, 3), tipo="casco", fuerza=.4)]
# ------------------------------------------------ 6 · cava hasta el amanecer
def pie(w): return [.35, suelo98(0, w) - .10 * ss(0, .25, w), max(-3.0, min(.04, zF(0, w) + 1.0))]
GOLP, TIRA = (-.50, .58, -78, -13, -72, 72), (-.47, 1.02, -16, 9, 55, -6)
def palada(j, y):   # clava con todo el cuerpo · se queda clavada · tirón de riñón · la tierra sale por encima del hombro · se pasa · vuelve a cargar
    a = .85 + .35 * H(j, 311); g = lambda v: (v[0], v[1], v[2], v[3] * a, v[4] * a, v[5] * a)
    return act([(0, g(GOLP)), (.045, g((-.50, .565, -80, -15, -80, 92)), "d"), (.10, g((-.49, .65, -70, -3, 12, 90))), (.19, g(TIRA), "d"), (.25, g((-.45, 1.07, -6, 13, 74, -14)), "d"), (DB - .13, g((-.45, 1.0, -20, 5, 28, 22))), (DB - .085, g((-.46, .98, -26, 6, 34, 34))), (DB, GOLP, "g")], y)
FC = [.45, suelo98(0, 1) - .1, -1.7]
def cava(t, s):
    if t > T_R + .42 and t < T_VT + .8: s.pos["farol2"] = [-1.2, -FON(0, zanja(t)) + .23, .12]
    fa = (.30 + .70 * ss(T_FAR, T_FAR + .10, t)) * (1 - ss(T_CAL, T_B + .4, t))
    if fa > 0 and "farol2" in s.pos and t < T_SOL: q = s.pos["farol2"]; s.vela = [q[0], q[1] + .10, q[2] + (.18 if t < T_R + .42 else -.24)]; s.velaI = round(1.05 * fa * (1 + .25 * golpe(t, T_FAR, 9, 30)), 3)
    for j, b in enumerate(BL):
        w = zanja(b + .14); z = zF(.1, w); fo = -FON(0, w); s.ob += vuelan(t, b, [.2, fo + .9, z + .15], [.2, .9, 1.0], 7, 30 + j, .8, 1.6, fo + .05, vida=.8, bota=.2); s.ob += vuelan(t, b + .13, [pie(w)[0] + .05, fo + 1.35, pie(w)[2]], [-.1, 3.9, 2.7], 8, 50 + j, .8, .9, 0, vida=1.0); sacude(s, t, b, 5, 6, .22)
    if visto(t, T_R + .42, T_B + .02):
        w = zanja(t); wn = min(1, w + .01); f = pie(wn); face = "k_chulo"; k = {}; hd = None; otra = None; so = 0; tr = 0; mi = (-.4, -.1)
        if t < T_CAVA - .30:   # enciende el farol y se escupe en las manos
            q = ss(T_FAR - .35, T_FAR - .05, t) * (1 - ss(T_FAR + .15, T_FAR + .40, t)); f = mix(f, [-.45, f[1], .0], 1 - ss(T_FAR + .2, T_CAVA - .28, t)); v = [.42, .78, 6, 4 * q + 9 * q, 30 * q, 12 + 150 * q]; so = 1; otra = mz(F(40, 150), M("al", -.30, .10, "L", v[3], front=1), q); mi = (-.4, -.6 * q); hd = [-3 * q, 7 * q, 0]
            if T_FAR + .2 < t: k["legIK"] = pasos((f[2] + f[0]) * 1.2, 1.28)[0]
            lado = "R"
        else:
            lado = "L"; v = list(TIRA)   # esfuerzo · aprieta los dientes · mira lo que lleva cavado · le gusta · el último empujón · orgulloso
            face = "k_esfuerzo" if t < BL[1] + .16 else "k_rabia" if t < BL[3] + .10 else "k_chulo" if t < BL[5] + .06 else "k_contento" if t < BL[6] + .26 else "k_esfuerzo"
            vo = ss(BL[3] + .06, BL[3] + .24, t) * (1 - ss(BL[5] - .10, BL[5] + .10, t)); hd = [6 * vo, 5 * vo, 5 * vo]; mi = (.8, .5) if vo > .3 else mi
            if t < BL[0]: v = act([(T_CAVA - .30, (-.46, .80, -8, 0, 0, 10)), (BL[0] - .12, (-.45, 1.05, -14, 10, 62, 10)), (BL[0] - .08, (-.45, 1.05, -20, 8, 50, 30)), (BL[0], GOLP, "g")], t)
            else:
                j = max(i for i, b in enumerate(BL) if b <= t); y = t - BL[j]; tr = y < .15; v = palada(j, y) if j < NB - 1 else act([(0, GOLP), (.045, (-.50, .565, -80, -15, -80, 92), "d"), (.10, (-.49, .65, -70, -3, 12, 95)), (.20, TIRA, "d"), (.28, (-.45, 1.07, -6, 13, 74, -14), "d")], y)
            if t < T_CAL + .5: k["legIK"] = pasos(f[2] * 1.4, 1.28)[0]
            fin = ss(T_CAL + .14, T_CAL + .46, t)
            if fin > 0: f = mix(f, FC, fin); v = mix(v, (-.48, .82, -4, -3, -25, 8), fin); face = "k_orgullo" if t > T_CAL - .02 else face; otra = M("al", .46, 1.12, "R", front=1); so = fin; mi = (0, .1); hd = [0, -4 * fin, 0]
        conpala(s, "al", f, face, lado, v, tr, otra, so, 6, mi, head=hd, **k)
    if visto(t, T_AMA - .2, T_B + .9):   # el sargento se despierta y se encuentra la calle
        S = T_CAL + .06; q = ss(S, S + .2, t); q2 = ss(S + .07, S + .30, t); j = hop((t - S) / .30); w = act([(T_AMA - .2, (-3, -25, 10, -6, -6)), (T_AMA + .35, (4, 20, -14, -9, 5), "o"), (T_AMA + .8, (2, 12, 8, 0, 0)), (T_AMA + 1.2, (-2, -16, 20, 5, -5)), (S - .06, (-1, -8, 16, 2, 0)), (S + .04, (-5, -30, 88, 3, 0), "d"), (S + .16, (5, 45, -22, -7, 6), "d"), (S + .36, (3, 25, 60, 0, 2), "g"), (S + .55, (4, 28, 8, -2, 4), "o"), (S + .85, (-7, -46, 26, 0, -7)), (S + 1.25, (6, 40, 20, -2, 7)), (S + 1.7, (-3, -20, 40, 5, -4))], t); de = hop((t - T_AMA + .1) / .9)   # se despereza… y se encuentra la calle
        s.ch.append(PH("sg", [3.12, suelo98(3.12, zanja(t)) + .12 * j, .02], "k_chulo" if q < .5 else "k_sorpresa", mz(mz(F(60, 60), F(190, -230), de), F(150, -330, front=1), q), mz(mz(M("sg", .10, 1.05, "R", front=1), F(170, -270), de), F(150, -330, front=1), q2), 6, (-.6, -.2) if t < S + .9 else (.6, -.2) if t < S + 1.3 else (-.5, -.4), lean=w[0], cad=w[1:3], head=[0, w[3], w[4]]))
# ------------------------------------------------ 7 · «el albañil»
B7 = dict(al=[-.74, suelo98(0, 1), -.10], bv=[.10, suelo98(0, 1), .12], bu=[.99, suelo98(0, 1), .42])
TV0 = T_2 + .06; TV1 = T_2 + .50; TV2 = T_VEN - .36; NUD = [T_VEN - .08, T_VEN + .06, T_VEN + .20]; TV3 = T_VEN + .32; TEC = T_VEN + .30; TLL = TEC + .34   # la planta · la abre · la cierra · toc toc toc · la reabre · paletada · les cae
def burla(t, s):
    if not visto(t, T_B + .02, T_VT + .75): return
    u = ss(T_B + .02, T_B + .85, t); f = mix(FC, B7["al"], u); av = 1 - ss(T_B + .5, T_B + 1.0, t)
    ESP = (-.38, .80, -5, 0, 0, 8); v = act([(T_B, (-.42, .80, -5, -2, -18, 8)), (T_B + .9, ESP), (T_ALB + .1, (-.38, .80, -5, -4, -45, 22)), (T_ALB + .45, (-.38, .80, -5, -4, -45, 20)), (T_2 + .4, (-.37, .81, -3, 3, 40, 16)), (TV2 - .40, (-.38, .80, -5, 1, 12, 10)), (TV2 - .20, (-.42, .96, -24, 7, 50, 12)), (TV2 + .02, (-.46, .58, -84, -9, -30, 118), "g"), (TV2 + .10, (-.46, .57, -86, -10, -34, 126)), (TV2 + .22, (-.46, .64, -74, 0, 25, 102)), (TV2 + .34, (-.46, .68, -72, 2, 30, 66)), (TEC - .15, (-.48, .62, -84, -8, -24, 98)), (TEC, (-.24, 1.16, 24, 11, 78, -8), "g"), (TEC + .10, (-.21, 1.20, 36, 15, 92, -16), "d"), (TEC + .30, (-.36, .88, 2, -4, -28, 18)), (TEC + .50, ESP), (T_SOL + .5, (-.38, .80, -5, -3, -30, 16)), (T_SOL + 1.0, (-.38, .80, -5, 3, 30, 14))], t); so = 1 - ss(TV2 - .35, TV2 - .2, t) + ss(TEC + .25, TEC + .5, t); tr = visto(t, TV2 + .02, TEC)
    conpala(s, "al", f, "k_chulo", "L", v, tr, mz(mz(F(60, 100), M("al", .10 + .14 * ss(T_B + .35, T_B + .62, t), 1.33, "R", v[3], front=1), hop((t - T_B - .10) / .75) ** .6), M("al", .10 + .02 * math.sin(t * 9), .90, "R", v[3], front=1), ss(T_2 + .50, T_2 + .72, t) * (1 - ss(TV2 - .52, TV2 - .34, t))), min(1, so), 6, (.5, .0) if t < T_2 + .6 else (-.5, -.4) if t < TEC else (.5, .1), head=[0, 4 * hop((t - T_ALB - .15) / .35) + 3 * hop((t - TLL) / .4), 5 * ss(T_ALB + .1, T_ALB + .3, t) - 6 * ss(T_2 + .55, T_2 + .75, t)], legIK=pasos((f[2] + f[0]) * 1.2, 1.28)[0] if 0 < u < 1 else None)
    s.ob += vuelan(t, TV2 + .02, [f[0] - .75, f[1] + .1, .2], [-.3, 1.6, .5], 6, 91, .6, .9, -2.15, vida=.7)
    for (cx, cy), sd in (((B7["bv"][0], 1.50), 92), ((B7["bu"][0], 1.62), 93)):   # la tierra: sale de la pala por encima del hombro y les cae en la cabeza
        for q in range(9):
            y = t - TEC - .012 * q; d = TLL - TEC + .03 * (sd - 92)
            if 0 <= y < d + .5:
                A = [f[0] - .05, f[1] + 1.85, .45]; B = [cx + (H(q, sd) - .5) * .42, f[1] + cy + .12 * H(q, sd + 1), .55]; w = min(1, y / d); P = [A[0] + (B[0] - A[0]) * w, A[1] + (B[1] - A[1]) * w + .45 * 4 * w * (1 - w), A[2] + (B[2] - A[2]) * w]
                if y > d: z = y - d; P = [B[0] + (1.1 if q % 2 else -1.1) * (.6 + H(q, sd + 2)) * z, B[1] + 1.3 * z - 4.9 * z * z, B[2] - .7 * z]
                P[1] > f[1] and s.ob.append(dict(k="terron8", p=r3(P), r=[q + y * 9, q * 2, 0], s=round(.7 + .8 * H(q, sd + 4), 2)))
    polvo(s, t, TLL, [B7["bv"][0], f[1] + 1.55, .5], 9, .09, 94, .7); polvo(s, t, TLL + .03, [B7["bu"][0], f[1] + 1.65, .6], 9, .09, 95, .7); sacude(s, t, TLL, 4, 7, .3); g = ss(TLL - .02, TLL + .10, t); c = hop((t - TLL) / .28)
    for who, a, x0, d in (("bv", T_B + .10, 4.3, 1.05), ("bu", T_B + .10, 5.19, 1.05)):
        q = lin(a, a + d, t); q = q * (2 - q) * .5 + q * .5; e = B7[who]; x = x0 + (e[0] - x0) * q; y = suelo98(x, 1) if x > 2.6 else e[1]; f = [x, y, e[2] * ss(0, .6, q)]
        if who == "bv":   # trae la ventana, la planta, abre los postigos, asoma, cierra… y vuelve a abrir
            al_ = ss(T_ALB + .02, TV0 - .10, t); cl = lin(TV0 - .10, TV0, t) ** 2; dy = -.52 * (1 - al_) + .12 * al_ * (1 - cl) + .02 * abs(math.sin(x * 6)) * (q < 1); W_ = [x, y - .10 + dy, f[2] + .50]
            ab = back(lin(TV1, TV1 + .26, t), 1.2) * (1 - lin(TV2, TV2 + .13, t) ** 2) + back(lin(TV3, TV3 + .20, t), 1.4); an = 1.66 * ab + .05 * abs(golpe(t, TV2 + .13, 9, 26)); s.pos["ventana"] = W_; s.pos["vent_i"] = [W_[0] - .385, W_[1] + 1.28, W_[2] + .045]; s.pos["vent_d"] = [W_[0] + .385, W_[1] + 1.28, W_[2] + .045]; s.rot["vent_i"] = [0, -an, 0]; s.rot["vent_d"] = [0, an, 0]
            as_ = hop((t - TV1 - .10) / (TV2 - TV1 - .05)); z = max(as_, ss(TV3, TV3 + .2, t)); hy = 1.16 + dy - SUB["bv"]   # pesa: la trae echado atrás, la sube con las piernas, la clava
            k7 = act([(T_B + .1, (5, 40, 45, 0, 0, 3)), (T_2 - .16, (6, 45, 62, 0, 0, 3)), (TV0 - .13, (4, 20, -16, 0, -3, 0), "d"), (TV0, (-2, 0, 118, 0, 6, 0), "g"), (TV0 + .22, (-1, 0, -8, 0, -3, 0), "o"), (TV1 - .06, (1, 5, 42, 0, 4, 0)), (TV1 + .18, (4, 36, 4, 2, -4, 4), "o"), (TV1 + .46, (-5, -42, 26, -3, 0, -7)), (TV1 + .80, (5, 42, 20, 3, 0, 7)), (TV2 - .04, (0, 0, 34, 0, 2, 0)), (TV2 + .12, (-3, -18, 78, 0, 6, -4), "g"), (NUD[2], (-1, -5, 70, 0, 4, 2)), (TV3 + .18, (3, 14, -12, 0, -5, 4), "o"), (TLL, (0, 0, 12, 0, 0, 0)), (TLL + .07, (3, 12, 168, 0, 12, 6), "g"), (TLL + .27, (2, 6, 150, 0, 9, 4)), (TLL + .50, (-2, -12, -6, 0, -4, -3), "o"), (TLL + .64, (1, 8, 14, 5, 0, 11)), (TLL + .78, (-1, -8, 14, -5, 0, -11)), (TLL + .92, (1, 5, 12, 4, 0, 8)), (TLL + 1.2, (-3, -26, 20, 0, 2, -3))], t); lean = k7[0]
            L = M("bv", -.44, hy, "L", lean, front=1, s=1); R = M("bv", .44, hy, "R", lean, front=1, s=1); L = mz(L, M("bv", -.26, .98 - SUB["bv"], "L", lean, front=1, s=1), z); R = mz(R, M("bv", .26, .98 - SUB["bv"], "R", lean, front=1, s=1), z)
            face = "k_contento" if t < TLL else "k_sorpresa"
            if q < 1: camina(s, "bv", f, x0 - x, face, -1, 7, L=L, R=R, lean=lean, cad=k7[1:3], prisa=0)
            else: s.ch.append(PH("bv", f, face, L, R, 7, (-.6, .1) if t < TLL + .26 else (0, .8) if t < TLL + .6 else (-.6, .1), lean=lean, cad=k7[1:3], head=k7[3:], talk=habla(t, T_2, T_VEN + .3) if t < TV2 + .1 else None))
            polvo(s, t, TV0, [x, y + .02, f[2] + .6], 12, .10, 96, 1.0); sacude(s, t, TV0, 5, 9, .3)
        else:   # el gordo la trae por el otro lado, la planta con él y se desternilla
            W_ = s.pos["ventana"]; r = ss(T_ALB - .05, T_ALB + .15, t) * (1 - ss(TLL, TLL + .1, t)); g = ss(TLL + .05, TLL + .16, t) * (1 - ss(TLL + .42, TLL + .62, t)); co = 1 - ss(TV0 + .05, TV0 + .18, t); p = ss(TV0 + .08, TV0 + .24, t) * (1 - ss(TV0 + .52, TV0 + .70, t)); k_ = ss(NUD[0] - .32, NUD[0] - .08, t) * (1 - ss(NUD[2] + .06, NUD[2] + .22, t)); no = max(hop((t - a_ + .07) / .14) for a_ in NUD); la = math.sin(t * 17) * r * (1 - k_); mu = hop((t - TV1 - .10) / .42)
            q7 = act([(T_B + .1, (-6, -40, 50, 0, 0, -3)), (T_ALB - .10, (-6, -40, 48, 0, 0, -3)), (T_ALB + .12, (3, 20, 6, 0, -8, 6), "o"), (TV0 - .13, (-3, -10, -14, 0, -3, 0), "d"), (TV0, (-5, -25, 105, 0, 7, -3), "g"), (TV0 + .22, (-9, -62, 8, -2, 0, -6), "o"), (TV0 + .44, (-6, -40, 34, -2, -4, 0)), (TV0 + .64, (6, 48, -14, 2, -9, 7), "o"), (TV1 + .30, (-8, -45, 118, -3, 11, -6)), (TV1 + .56, (4, 26, 0, 2, -7, 5)), (NUD[0] - .30, (0, 0, 14, 0, 0, 0)), (NUD[0] - .08, (-6, -48, 20, -3, 0, -5)), (NUD[2] + .05, (-6, -48, 26, -3, 0, -5)), (NUD[2] + .26, (4, 30, -8, 2, -8, 6), "o"), (TLL + .05, (2, 12, 6, 0, -4, 2)), (TLL + .14, (-4, -14, 158, 0, 13, -7), "g"), (TLL + .36, (-3, -10, 138, 0, 9, -6)), (TLL + .60, (3, 24, -8, 0, -4, 0), "o"), (TLL + .76, (-1, -8, 16, -5, 0, -11)), (TLL + .92, (2, 12, 14, 5, 0, 11)), (TLL + 1.06, (-1, -5, 14, -3, 0, -7)), (TLL + 1.4, (4, 34, 24, 2, 2, 5))], t); lean = q7[0] + 1.3 * la - 1.5 * no * k_
            agarra = MP("bu", f, [W_[0] + .43, W_[1] + .92, W_[2]], "L", lean, front=1); hit = [B7["bv"][0] + .30 + .07 * (1 - no), e[1] + 1.02, .72]; L = mz(F(60, 60), M("bu", -.52, .98, "L", lean, front=1), p); L = mz(L, MP("bu", f, hit, "L", lean, front=1), k_); L = mz(L, agarra, co)
            R = mz(F(60, 60), F(-60, 10 + 40 * la, front=1), r * (1 - k_)); R = mz(R, M("bu", .20, .34, "R", lean, front=1), mu); L = mz(L, F(140, -240, front=1), g); R = mz(R, F(140, -240, front=1), g); sa = ss(TLL + .95, TLL + 1.10, t); R = mz(R, M("bu", -.06 - .10 * hop((t - TLL - 1.08) / .16) - .10 * hop((t - TLL - 1.28) / .16), .92, "R", lean, front=1), sa)   # se sacude la tierra del hombro
            kw = dict(lean=lean, cad=[q7[1], q7[2] + 10 * la]); face = "k_sorpresa" if t > TLL + .04 else "k_carcajada" if r > .5 and k_ < .5 else "k_contento"
            if q < 1: camina(s, "bu", f, x0 - x, face, -1, 7, L=L, R=R, prisa=0, **kw)
            else: s.ch.append(PH("bu", f, face, L, R, 7, (-.6, .1) if t < TLL + .30 else (0, .8) if t < TLL + .66 else (-.7, 0), head=[q7[3], q7[4] + 2 * la - 2 * no * k_, q7[5] + 2 * la], **kw))
GOLPES += [dict(quien="bu_7", t=round(TLL + .03, 3), tipo="casco", fuerza=.5)]
# ------------------------------------------------ 8-9 · el del tanque se parte; ni frena
def chofer(t, s):
    if not visto(t, T_MIRA - .1, T_CIE + .5): return
    r = ss(T_RIS - .04, T_RIS + .12, t); la = math.sin(t * 18) * r; p = ss(T_PASO - .1, T_PASO + .15, t); pr = 1 - r; e = ss(T_MIRA + .1, T_MIRA + .4, t)
    M_ = T_MIRA; w = act([(M_ + .05, (0, 0, 0, 0, 0)), (M_ + .20, (-3, -18, 6, -4, -3), "d"), (M_ + .48, (4, 34, 26, 4, 5), "o"), (M_ + .74, (3, 24, 20, 2, 7)), (M_ + .96, (-5, -46, 30, 4, -7), "o"), (M_ + 1.22, (-4, -34, 22, 2, -4)), (T_RIS - .22, (1, 6, 42, 5, 1)), (T_RIS + .02, (0, 0, 4, 0, 0), "o")], t)   # da un respingo, se arrima a la rendija y busca a un lado y a otro
    lx = keys([(M_ + .15, .1), (M_ + .40, .5), (M_ + .74, .5), (M_ + .92, -.5), (M_ + 1.25, -.5), (T_RIS - .15, .15)], t)
    s.ch.append(PH("cn", [.02 + .012 * la, .51 + .02 * la, -9.0 + 1.0], "k_sorpresa" if r < .5 else "k_carcajada", F(40, 190), F(40, 190), 1, (lx * (1 - r), -.55 * pr * e), lean=3 * la + 5 * p * math.sin(t * 5) + w[0], head=[0, -5 * r + 2.5 * la + w[3], 4 * la + w[4]], talk=habla(t, T_PASO, ult(7)), zBias=.02, cuerpo=.5, cad=[30 * p * math.sin(t * 5) + w[1], 14 * r + 14 * la + w[2]]))
    sacude(s, t, T_CIE + .11, 6, 9, .3)
# ------------------------------------------------ 10 · «Verás»: el charco
def charco(t, s):
    x = keys([(C1, -2.28), (T_ZA0 - .85, -2.28), (T_ZA0 - .05, -2.02)], t); y = .02; k = {}; face = "k_contento"; L, R = F(80, 60), F(80, 60); lean = 0; hd = None; mi = (.5, -.4); u1 = lin(T_ZA0, T_ZA, t); u2 = lin(T_SAL, T_ACA, t)
    if t < T_ZA0:   # mira el charco, coge carrerilla
        b = hop((t - C1 - .35) / .45); c = ss(T_ZA0 - .22, T_ZA0 - .04, t); L = mz(F(80, 60), F(150, 90), c); R = mz(mz(F(80, 60), M("nc", .42, .52, "R", front=1), ss(C1 + .15, C1 + .4, t) * (1 - ss(C1 + .8, C1 + 1.0, t))), F(150, 90), c); lean = 6 * c + 3 * b; k["cad"] = [50 * c, 95 * c + 20 * b]; hd = [0, 5 * b, 0]
        if visto(t, T_ZA0 - .85, T_ZA0 - .05): k["legIK"] = pasos((x + 2.28) * 1.6, .98)[0]
    elif t < T_PERO:
        x = -2.02 + 1.05 * u1; y = .02 + .42 * 4 * u1 * (1 - u1); a = hop(u1); L = mz(F(120, -60), F(170, -260), a); R = mz(F(120, -60), F(170, -300), a); lean = 9 * a; c = hop((t - T_ZA) / .26); k["cad"] = [30 * c, 110 * c - 14 * hop((t - T_ZA - .24) / .3)]; mi = (.4, 0)
        if u1 < 1: k["legIK"] = dict(hip=[0, 0], L=[-150 * a, -20], R=[150 * a, -60 * a], rotL=24 * a, rotR=-14 * a, kneeOut=.3); k["air"] = y - .02
        else: q = hop((t - T_ZA - .12) / .5); L = F(150 + 20 * q, -120 - 200 * q, front=1); R = F(150 + 20 * q, -120 - 200 * q, front=1); hd = [0, -5 * q, 0]; face = "k_orgullo" if t > T_ZA + .15 else face
    elif t < T_SAL:
        x = keys([(T_PERO, -.97), (T_PERO + .75, -.10), (T_SAL - .45, -.10), (T_SAL - .02, .18)], t); d = x + .97; c = ss(T_SAL - .24, T_SAL - .05, t); m = visto(t, T_PERO, T_PERO + .75) or visto(t, T_SAL - .45, T_SAL - .02); L = mz(F(90, 40), F(150, 90), c); R = mz(F(90, 40), F(150, 90), c); lean = 4 + 5 * c; k["cad"] = [50 * c, 100 * c]
        if m: k["legIK"] = pasos(d * 1.6, .98)[0]
        e = hop((t - T_PERO - .80) / .55); R = mz(R, F(60, -300, front=1), e); face = "k_sorpresa" if e > .15 else "k_chulo"; hd = [0, 4 * e, -4 * e]
    else:
        x = .18 + 1.16 * u2; y = .02 + .50 * 4 * u2 * (1 - u2) * (1 - .1 * u2); a = hop(u2); q = ss(T_SAL + .30, T_ACA - .05, t); face = "k_contento" if u2 < .45 else "k_sorpresa"; f_ = math.sin(t * 26) * q * (u2 < 1); L = mz(F(170, -260), F(200, -330 + 120 * f_), q); R = mz(F(170, -300), F(200, -330 - 120 * f_), q); lean = 9 * a - 8 * q; mi = (.2, -.5)
        if u2 < 1: k["legIK"] = dict(hip=[0, 0], L=[-150 * a, -20 - 40 * a], R=[150 * a, -60 * a], rotL=24 * a, rotR=-14 * a, kneeOut=.3); k["air"] = y - .02
        else:
            y = .0; z = t - T_ACA; c = ss(.45, .75, z); L = mz(L, F(130, 60), c); R = mz(R, F(130, 60), c); face = "k_sorpresa" if z < .5 else "k_triste"; k.update(noCast=1, noShadow=1, zBias=.02); k["squash"] = .12 * hop(z / .3); k["peso"] = 0; lean = 0; mi = (0, -.3); hd = [0, 6 * c, 3 * math.sin(z * 26) * c]
    z = t - T_ACA; ZC = .55
    if z >= 0:   # acaba DENTRO: se hunde hasta el pecho, el sueste se queda flotando y sale escurriendo
        sa = ss(.55, 1.02, z); x = 1.34 + .52 * sa; ZC = .55 + .10 * sa; y = -.40 * eo(z / .10) - .05 * golpe(t, T_ACA + .1, 6, 16) + .37 * sa; w = ss(.12, .26, z); q = 1 - ss(.50, .68, z); L = mz(F(200, -330, front=1), F(175, -215 + 25 * math.sin(t * 20), front=1), w); R = mz(F(200, -330, front=1), F(175, -215 - 25 * math.sin(t * 20), front=1), w); L = mz(F(110, 20), L, q); R = mz(F(110, 20), R, q); face = "k_sorpresa" if z < .60 else "k_triste"; k = dict(noCast=1, noShadow=1, zBias=.02, peso=0, cuerpo=.5, legIK=pasos((x - 1.34) * 2.2, .98)[0] if sa > 0 else None); lean = -4 * w * q + 7 * sa * (1 - sa) * 2; mi = (0, .5 * q - .3 * sa); hd = [0, -6 * w * q + 6 * sa, 5 * math.sin(z * 24) * sa]
        hx = [X2 + 1.34, .95, .55]; hf = [X2 + 1.06, .035, .93]; u = lin(0, .34, z); P = arco(z, 0, .34, hx, hf, .30) if u < 1 else [hf[0] - .05 * (z - .34), hf[1] + .018 * math.sin(z * 11), hf[2]]; s.ob.append(dict(k="sueste3", p=r3(P), r=r3([.10 * math.sin(z * 9) + 5.9 * u * (u < 1), .3, .16 * math.sin(z * 8 + 1)]), s=.80))
        if z > .30:
            for j in range(9): e = (z * 2.6 + H(j, 40)) % 1; dx = (H(j, 41) - .5) * .46; yy = y + .75 * (.35 + .5 * H(j, 42)) - 1.1 * e * e; yy > .02 and s.ob.append(dict(k="gota3", p=r3([X2 + x + dx, yy, ZC + .08]), r=[0, 0, 0], s=round(.30 + .30 * H(j, 43), 2)))
        for a_ in (.12, .40, .62, .82):
            e = (z - a_) / .5
            if 0 < e < 1: s.fx.append(dict(t="aroG", p=[X2 + x, .03, ZC], r=round(.30 + .55 * e, 3), a=round(.8 * (1 - e), 2), col="#eaf6fb"))
    s.ch.append(PH("nc" if z < 0 else "nd", [X2 + x, y, ZC], face, L, R, 1, mi, lean=lean, head=hd, **k))
    polvo(s, t, T_ZA, [X2 - .97, .02, .6], 8, .06, 68, .7, dict(col="#e8f4f8", som="#a9cede", ink=0)); z = t - T_ACA
    if z >= 0:
        h = 1.55 * eo(z / .13) * (1 - .95 * ss(.16, .50, z)); a = .75 + .75 * eo(z / .5); s.pos["salpica"] = [X2 + 1.35, .02, .55]; s.sc["salpica"] = [round(1.1 * a, 3), round(max(.03, 1.05 * h), 3), round(.80 * a, 3)]; b = []
        for j in range(26): an = (-.95 + 1.9 * (j % 13) / 12) + (pi if j > 12 else 0); vy = 3.2 + 2.4 * H(j, 6); yy = .1 + vy * z - 4.9 * z * z; q = .42 + (.8 + 1.1 * H(j, 7)) * z; yy > 0 and b.append(r3([X2 + 1.35 + math.cos(an) * q, yy, .6 + abs(math.sin(an)) * q * .5, .028 + .038 * H(j, 8), math.cos(an) * 1.2, vy - 9.8 * z]))
        s.fx.append(dict(t="agua", b=b)); sacude(s, t, T_ACA, 8, 16, .4)

# ------------------------------------------------ 11 · tiembla todo; todos corren; él, una palada más
A11 = [-.28, suelo98(0, 1), -.08]; R11 = dict(bu=([.46, 0, -2.45], T_COR + .30, 5.25), sg=([1.10, 0, -2.25], T_COR + .08, 4.55), bv=([1.72, 0, -2.05], T_COR - .10, 5.95))
HS, LS = (-.52, .52, -108, -12), (-.40, .80, -46, -3)
SAL = T_PAL + .62; A12 = [.46, A11[1], -.08]; LS2 = (-.40, .95, -20, 6, 30, 10)   # donde da la última palada: en medio del cuadro
def corre11(t, A, a, xf, vm=3.9):   # del foso al recodo: primero en diagonal, luego por el pasillo
    d = max(0, t - a); d = vm * (d - .22 * (1 - math.exp(-d / .22))); x = min(xf, A[0] + d); u = ss(A[0], 3.1, x); z = A[2] + (.05 - A[2]) * u + (2.3 * ss(5.0, 6.5, x)); return [x, suelo98(x, 1) - .10 * (1 - ss(3.0, 3.6, x)) * (abs(z) > .45), z], x - A[0], x < xf - .01
def temblor(t, s):
    if t < C2 or t > T_CAE + .15 and t < T_CRA: pass
    if t < C2: return
    k = tiembla(t)
    if t < T_EQ:   # listones que bailan, tierra que cae del borde, agua que hace ondas
        s.pos["listones"] = [.010 * k * math.sin(t * 61), -FON(0, zanja(t)) + .018 * k * abs(math.sin(t * 47)), .008 * k * math.sin(t * 53)]
        for j in range(12):
            e = (t * 1.1 + H(j, 21)) % 1; n = int(t * 1.1 + H(j, 21)); x = -2.6 + 5.2 * H(j * 31 + n, 22)
            if k > .5: y = -.05 - 4.9 * (e * .75) ** 2; y > -2.15 and s.ob.append(dict(k="terron8", p=r3([x, y, zF(x, 1) + .12 + .25 * e]), r=r3([e * 7, j, e * 4]), s=round(.45 + .7 * H(j, 23), 2)))
        if t > T_L:
            for cx, cz in ((4.45, -6.2),):
                for j in range(3): e = (t * 2.2 + j / 3) % 1; s.fx.append(dict(t="aroG", p=[cx, -.41, cz], r=round(.25 + 1.55 * e, 3), a=round(.75 * (1 - e) * k, 2), col="#e4f1f2"))
    # el albañil: a lo suyo, una palada más, y se va andando con la pala al hombro
    if t < SAL:
        if 1:   # a lo suyo: clava, tiembla el suelo y se le cae la tierra de la pala, los ve salir corriendo… y la última
            v = act([(C2, (-.42, 1.00, -24, 4, 35, 34)), (C2 + .26, HS + (-66, 98), "g"), (C2 + .32, (-.52, .51, -110, -14, -72, 108), "d"), (C2 + .44, (-.51, .60, -94, -3, 10, 100)), (T_TIE + .16, (-.46, .70, -72, 2, 36, 42)), (T_TIE + .45, (-.44, .73, -62, -1, -12, 30)), (T_TIE + .68, LS + (-16, 18)), (T_COR + .18, (-.39, .82, -32, 4, 44, 12)), (T_COR + .62, (-.39, .82, -34, 2, 26, 18)), (T_COR + .80, (-.38, .86, -26, -4, -20, 26)), (T_COR + 1.10, (-.38, .84, -30, 5, 26, 14)), (T_PAL - .52, (-.40, .84, -36, 1, 0, 20)), (T_PAL - .18, (-.40, 1.10, -8, 12, 66, 12)), (T_PAL - .10, (-.40, 1.12, -12, 13, 60, 38)), (T_PAL, (-.52, .47, -122, -13, -78, 110), "g"),
                     (T_PAL + .06, (-.52, .44, -126, -17, -90, 130), "d"), (T_PAL + .15, (-.52, .47, -122, -13, -70, 134)), (T_PAL + .25, (-.47, .66, -84, 6, 42, 98), "d"), (T_PAL + .34, (-.45, .72, -70, 3, 18, 76)), (T_PAL + .46, (-.37, 1.14, -14, 15, 78, -12), "g"), (T_PAL + .53, (-.36, 1.18, -4, 17, 86, -20), "d"), (SAL, LS2)], t); tr = visto(t, C2 + .30, T_TIE + .35) or visto(t, T_PAL + .04, T_PAL + .44)   # clava, hace palanca, la levanta (pesa) y la tira por encima del hombro
            pw = ss(T_COR + .72, T_PAL - .48, t); xw = A11[0] + (A12[0] - A11[0]) * pw; kw = dict(legIK=pasos((xw - A11[0]) * 1.3, 1.28)[0]) if 0 < pw < 1 else {}; enc = hop((t - T_COR - .74) / .36); cara = "k_chulo" if t < T_TIE + .24 else "k_preocupado" if t < T_COR + .04 else "k_chulo" if t < T_COR + .72 else "k_orgullo" if t < T_PAL - .30 else "k_esfuerzo" if t < T_PAL + .38 else "k_contento"
            mk = (-.3, .1) if t < T_TIE + .24 else (-.6, .7) if t < T_COR else (.8, 0) if t < T_COR + .75 else (-.5, .5); m = hop((t - T_COR - .10) / 1.0); by = .014 * k * math.sin(t * 19) ** 2
            conpala(s, "al", [xw, A11[1] + by, A11[2]], cara, "L", v, tr, None, 0, 11, mk, head=[4 * m, 3 * hop((t - T_PAL) / .4) - 4 * hop((t - T_PAL - .38) / .4), 3 * m + 5 * enc], **kw)
            s.ob += vuelan(t, T_PAL + .01, [A12[0] - 1.15, -2.08, -.05], [-.4, 1.8, .4], 9, 88, .6, 1.0, -2.15, vida=.8); s.ob += vuelan(t, T_PAL + .43, [A12[0] - .55, A11[1] + 1.75, -.25], [2.3, 2.6, -.5], 13, 89, .8, .9, -2.15, vida=.8)
    for who, (A, a, xf) in R11.items():
        A = [A[0], suelo98(0, 1) - .10, A[2]]
        if t > T_EQ + .2: continue
        if t < a:   # se les doblan las rodillas, pegan un brinco, se agarran unos a otros… y a correr, uno detrás de otro
            y = T_TIE + dict(bv=0, sg=.08, bu=.17)[who]; z = dict(bv=-1, sg=1, bu=1)[who]; sus = ss(y + .04, y + .20, t); j = hop((t - y - .12) / .26); by = .014 * k * math.sin(t * 19 + A[0]) ** 2; ab_ = ss(y + .34, y + .54, t) * (1 - ss(a - .16, a - .02, t))
            w = act([(C2, (0, 0, 10, 0, 0)), (y, (-2 * z, -12 * z, 14, 0, 0)), (y + .10, (4 * z, 30 * z, 125, 9, 3 * z), "d"), (y + .24, (-3 * z, -10, -18, -6, -3 * z), "d"), (y + .44, (8 * z, 52 * z, 108, 5, 6 * z), "g"), (y + .66, (3 * z, 20 * z, 82, -2, -4 * z)), (y + .86, (8 * z, 50 * z, 104, 4, 5 * z)), (max(y + .9, a - .16), (-7, -58, 96, 0, -5)), (a, (12, 60, 40, 0, 4), "g")], t); lean = w[0]
            G = {"bv": (M("bv", -.50, .56, "L", lean, front=1, s=1), M("bv", -.08, .48, "R", lean, front=1)), "sg": (M("sg", -.10, 1.06, "L", lean, front=1), M("sg", .44, .98, "R", lean, front=1, s=1)), "bu": (F(60, -290, front=1), M("bu", .46, .92, "R", lean, front=1, s=1))}[who]
            s.ch.append(PH(who, [A[0], A[1] + by + .11 * j, A[2]], ("k_miedo" if who != "sg" else "k_sorpresa") if sus > .4 else "k_chulo", mz(mz(F(70, 60), F(140, -250, front=1), sus), G[0], ab_), mz(mz(F(70, 60), F(140, -250, front=1), sus), G[1], ab_), 11, (-.4, .1) if t < y + .52 else (-.1, .8), lean=lean, cad=w[1:3], head=[0, w[3], w[4]]))
        else:
            f, d, mov = corre11(t, A, a, xf)
            if mov: camina(s, who, f, d * .9, "k_miedo" if who != "sg" else "k_sorpresa", 1, 11)
            else: c = t > T_CRA; j = hop((t - T_CRA - .05) / .3); s.ch.append(PH(who, [f[0], f[1] + .12 * j, f[2]], "k_sorpresa" if c else "k_miedo", F(150, -330, front=1) if c else F(120, -200, front=1), F(150, -330, front=1) if c else F(120, -200, front=1), 11, (-.6, .1), lean=-5, head=[0, 5 * hop((t - T_CLA - .16) / .3) + 4 * hop((t - T_CUL - .2) / .35), (9 * ss(T_CLA + 1.2, T_CLA + 1.4, t) - 16 * ss(T_CUL + .3, T_CUL + .5, t)) * (-1 if who == "bu" else 1)]))
for a in (T_TIE + .05, T_TIE + .45, T_TIE + .9, T_PAL): GOLPES.append(dict(quien="al_11", t=round(a, 3), tipo="casco", fuerza=.55))
# ------------------------------------------------ 12-13 · asoma, se queda en equilibrio y cae
TP = T_CRA + .80
S12 = dict(sg=(3.30, -.14, .04, .24), al=(3.85, .15, .11, .16), bv=(4.40, -.15, .19, .36), bu=(4.95, .13, .28, .24))   # sitio, cuándo salta y cuánto
def salto(t, s):   # encogidos en el pasillo: el tanque rebota y, al caer otra vez, saltan en fila; cuando aterriza el gordo, botan los demás
    if not visto(t, T_VU + .06, T_CLA + .1): return
    gor = TP + .28 + .31
    for who, (x, z, dl, h) in S12.items():
        if CAM[0] < x + .55: continue      # la cámara ya les ha pasado por encima
        a = TP + dl; d = .22 + .35 * h; u = lin(a, a + d, t); y = h * 4 * u * (1 - u); b = .07 * hop((t - gor - .03 - .05 * dl) / .22) * (who != "bu"); y += b; g = 1 if who in ("al", "bv") else -1; fu = 0 if who == "al" else 1
        w = act([(T_CRA, (3 * g, 20 * g, 60 + 70 * fu, 6, 0)), (T_CRA + .16, (5 * g, 30 * g, 60 + 110 * fu, 8, 4 * g), "d"), (T_CRA + .46, (-3 * g, -20 * g, 30 + 80 * fu, 2, -4 * g)), (a - .04, (2 * g, 10 * g, 40 + 70 * fu, 3, 2)), (a + .05, (-3 * g, -10, -24, -6, -4 * g), "d"), (a + d, (0, 0, -6, 4, 3 * g)), (a + d + .08, (4 * g, 20 * g, 40 + 110 * fu, 9, 5 * g), "d"), (a + d + .26, (-2 * g, -12, 4 + 30 * fu, -2, -4 * g), "o"), (a + d + .55, (2 * g, 14, 16 + 40 * fu, 2, 3))], t); f = [x, suelo98(x, 1) + y, z]; k = {}
        if y > .03: k["air"] = y; k["legIK"] = patas(math.sin((t - a) * 11) * .7, 1.0)
        if who == "al": conpala(s, "al", f, "k_chulo", "R", (.38, .80, 5, w[0], w[1], w[2]), 0, M("al", -.34, 1.02, "L", w[0], front=1), 1, 12, (.6, .3), head=[0, w[3], w[4]], **k)
        else: e = ss(a - .02, a + .10, t) * (1 - ss(a + d, a + d + .2, t)); s.ch.append(PH(who, f, "k_sorpresa" if t > a else "k_miedo", mz(F(70, -300, front=1), F(190, -120), e), mz(F(70, -310, front=1), F(190, -150), e), 12, (.6, .3), lean=w[0], cad=w[1:3], head=[0, w[3], w[4]], **k))
        polvo(s, t, a + d, [x, suelo98(x, 1) + .02, z + .1], 7, .07, 171, .7)
    sacude(s, t, TP, 12, 18, .4); sacude(s, t, gor, 5, 9, .25); polvo(s, t, TP, [1.3, -1.7, -1.4], 14, .2, 181, 1.6); s.ob += vuelan(t, TP, [1.4, -1.8, -1.5], [1.0, 2.6, .4], 10, 184, .6, 1.6, -2.15, vida=.9, bota=.2)
def miran(t, s):   # desde el pasillo, con el culo del tanque en alto: el sargento boquiabierto, él tan orgulloso, el flaco que se agarra al gordo y el gordo que lo señala
    if not visto(t, T_CLA + .6, T_CUL + .34): return
    s.hide += ["atr_sacos"]
    M0 = T_CLA + 1.05; C_ = T_CUL
    for who, x, z, dl in (("sg", 2.90, -.10, .04), ("al", 3.72, .06, .11), ("bv", 4.42, -.10, .19), ("bu", 5.04, .06, .28)):   # subidos al escalón de tiro para ver por encima
        if CAM[0] < x + .55 or CAM[2] < z + .9: continue
        g = 1 if who in ("al", "bv") else -1; y = hop((t - C_ - .02 - .6 * dl) / .24) * .10
        w = act([(M0 + dl, (-3 * g, -22 * g, 34, 0, -3)), (M0 + .34 + dl, (5 * g, 36 * g, 12, -5, 5), "o"), (M0 + .74 + dl, (-4 * g, -30 * g, 30, -2, -4)), (C_ + dl * .6, (2 * g, 10 * g, 44, 2, 3)), (C_ + .10 + dl * .6, (-3 * g, -14 * g, -18, -6, -4), "d"), (C_ + .34 + dl * .6, (2 * g, 18 * g, 34, 1, 4))], t); f = [x, -.98 + y + .10 * (who == "bv"), z]
        if who == "al": conpala(s, "al", f, "k_chulo" if t < M0 + .55 else "k_contento", "R", (.38, .80, 5, w[0], w[1], w[2]), 0, M("al", -.36, .74, "L", w[0], front=1), 1, 12, (-.7, -.4), head=[-3, w[3], w[4]], noCast=1)
        else:
            p = bk(M0 + .20, M0 + .44, t); G = {"sg": (F(70, 60), F(70, 60)), "bv": (F(60, -290, front=1), M("bv", .46, .92, "R", w[0], front=1, s=1)), "bu": (F(70, 60), F(60, -280, front=1))}[who]; L = mz(F(70, 60), G[0], p); R = mz(F(70, 60), G[1], p)
            s.ch.append(PH(who, f, {"sg": "k_sorpresa", "bv": "k_miedo", "bu": "k_sorpresa" if t < M0 + .75 else "k_carcajada"}[who], L, R, 12, (-.7, -.5), lean=w[0], cad=w[1:3], head=[-3, w[3], w[4]], noCast=1))
# debajo de la panza: ha ido a mirarlo de cerca, tan tranquilo; le cae tierra en el casco, se la sacude, mira a cámara… y al crujido se quita de un salto
QX, QZ, QY = -.27, -2.0, -2.16; T_TER = T_DEB - .02; T_LIM = [T_DEB + .42, T_DEB + .64, T_DEB + .84]; T_MIR = T_DEB + 1.02; T_ALZ = T_EQ + .06; T_CRJ = T_EQ + .50 * (T_CAE - T_EQ) + .04; T_BRI = T_CRJ + .27
GOLPES += [dict(quien="al_11", t=round(T_TER, 3), tipo="casco", fuerza=.45), dict(quien="al_11", t=round(T_TER + .16, 3), tipo="casco", fuerza=.3)]
def enpan(X, Y, z):   # punto del mundo que se ve en (X, Y) de la pantalla, a z metros
    p, f, r, u, k = base(CAM); return [p[q] + f[q] * z + r[q] * (X - 540) * z / k - u[q] * (Y - 960) * z / k for q in range(3)]
def panza(t, s):
    if t < SAL or t > T_CAE + .1: return
    q = ss(SAL, SAL + 1.25, t); f = [A12[0] + (QX - A12[0]) * q, A12[1] + (QY - A12[1]) * ss(.55, 1, q), A12[2] + (QZ - A12[2]) * q]; k = {}
    if 0 < q < 1: k["legIK"] = pasos(1.9 * q * 1.2, 1.28)[0]
    u = lin(T_BRI, T_BRI + .42, t); y = .34 * 4 * u * (1 - u); pa = ss(T_TER + .30, T_TER + .62, t); f = [f[0] + .33 * pa - 2.1 * u, f[1] + y, f[2]]
    if 0 < pa < 1: k["legIK"] = pasos(.32 * pa, 1.28)[0]   # un pasito a un lado
    if u > 0: k["air"] = y; k["legIK"] = patas(math.sin(u * 5) * .8, 1.0)
    v = act([(SAL, LS2), (SAL + .30, (.20, 1.0, -28, 3, 20, 16)), (SAL + 1.25, PQ + (0, 0, 14)), (T_MED + .55, PQ + (-3, -20, 10)), (T_MED + 1.05, PQ + (-4, -26, 2)), (T_MED + 1.45, PQ + (2, 18, 18)), (T_TER - .03, PQ + (2, 20, 14)),
             (T_TER + .09, PQ + (4, 26, 62), "d"), (T_TER + .16, PQ + (3, 22, 40)), (T_TER + .24, PQ + (4, 26, 66), "d"), (T_LIM[0] - .10, PQ + (0, 4, 10), "o"), (T_LIM[1], PQ + (3, 20, 16)), (T_LIM[2], PQ + (-2, -10, 14)), (T_MIR + .16, PQ + (-3, -22, 20)), (T_ALZ, PQ + (-2, -14, 14)), (T_ALZ + .32, PQ + (-4, -28, 4)),
             (T_CRJ, PQ + (-4, -28, 6)), (T_CRJ + .09, PQ + (-2, -16, -14), "d"), (T_BRI - .02, (.44, .54, 10, 5, 44, 96), "d"), (T_BRI + .10, (.36, .66, 14, -12, -40, -24), "g"), (T_BRI + .42, (.36, .66, 18, -9, -20, 0))], t)
    h = act([(SAL, (0, 0)), (T_MED + .5, (-15, -1)), (T_TER - .02, (-15, 1)), (T_TER + .08, (8, 2), "d"), (T_TER + .30, (7, -1)), (T_LIM[0], (4, 2)), (T_LIM[2], (3, 1)), (T_MIR + .16, (0, -1)), (T_ALZ + .1, (0, -1)), (T_ALZ + .3, (-15, 0)), (T_CRJ + .02, (-15, 0)), (T_CRJ + .14, (2, 1), "d"), (T_BRI, (6, 2)), (T_BRI + .2, (-3, 3))], t)
    mi = [keys([(SAL, .4), (T_MED + .3, .35), (T_TER + .16, .35), (T_TER + .26, 0), (T_MIR - .10, -.2), (T_MIR + .04, 0), (T_ALZ, 0), (T_ALZ + .14, .35), (T_BRI - .06, .35), (T_BRI + .04, -.6)], t), keys([(SAL, 0), (T_MED + .3, -.95), (T_TER + .16, -.95), (T_TER + .26, .1), (T_MIR - .10, -.5), (T_MIR + .04, .1), (T_ALZ, .1), (T_ALZ + .14, -.95), (T_BRI - .06, -.95), (T_BRI + .04, 0)], t)]   # y negativa = arriba
    w = act([(T_LIM[0] - .48, (0, -.44, 1.10)), (T_LIM[0] - .06, (1, -.45, 1.58)), (T_LIM[0] + .08, (1, -.25, 1.71)), (T_LIM[1] - .02, (1, -.45, 1.58)), (T_LIM[1] + .10, (1, -.24, 1.71)), (T_LIM[2], (1, -.38, 1.70)), (T_LIM[2] + .12, (1, -.58, 1.40), "g"), (T_LIM[2] + .36, (0, -.44, 1.0))], t); L = mz(F(60, 70), M("al", w[1], w[2], "L", v[3], front=1), w[0]) if t > T_LIM[0] - .48 else F(60, 70)
    e = ss(T_BRI - .16, T_BRI - .02, t); L = mz(L, F(150, 120), e * (1 - ss(T_BRI, T_BRI + .10, t))); L = mz(L, F(190, -160), ss(T_BRI, T_BRI + .12, t))
    cara = "k_orgullo" if T_TER < t < T_TER + .46 else "k_contento" if t > T_CRJ else "k_chulo"
    conpala(s, "al", f, cara, "L" if t < SAL + .15 else "R", v if t >= SAL + .15 else LS2, 0, L, 1 if t > SAL + .4 else ss(SAL + .15, SAL + .4, t), 11, mi, head=[0, h[0], h[1]], **k)
    if t > T_MED + .5:   # la tierra que le cae en el casco: rebota en el ala y sigue bajando
        g = pyr(CAM, f); X0, Y0, S = g[0], g[1] - HCAS * abs(g[1] - pyr(CAM, [f[0], f[1] + 1, f[2]])[1]), 1.55
        for j in range(12):
            a = T_TER - .30 + (.16 if j > 6 else 0) + .05 * H(j, 201); d = .30; dx = (H(j, 202) - .5) * 230; z = t - a
            if 0 <= z < d: s.ob.append(dict(k="terron8", p=r3(enpan(X0 + dx, -120 + (Y0 + 120) * (.25 * z / d + .75 * (z / d) ** 2), S)), r=[round(z * 9, 2), j, 0], s=round(.35 + .75 * H(j, 203), 2)))
            elif d <= z < .85: z -= d; s.ob.append(dict(k="terron8", p=r3(enpan(X0 + dx + (1 if dx > 0 else -1) * (220 + 260 * H(j, 204)) * z, Y0 - 520 * z + 2600 * z * z, S)), r=[round(3 + z * 7, 2), j, 0], s=round((.35 + .75 * H(j, 203)) * .8, 2)))
        for a, n, r in ((T_TER, 9, .05), (T_LIM[0] + .02, 7, .035), (T_LIM[1] + .02, 7, .035), (T_LIM[2], 8, .04)): polvo(s, t, a, enpan(X0 - (0 if a == T_TER else 90), Y0, S), n, r, 211, .35)
    if t > T_BRI: polvo(s, t, T_BRI + .02, [QX, QY + .05, QZ], 9, .10, 213, .8)
PQ = (.35, .62, 7); HCAS = 1.80
def caida(t, s):
    if t < T_L: return
    salto(t, s); miran(t, s)
    s.hide += ["refu"]
    if t > T_MED: s.hide += ["atr_ref", "atr_farol"] if t < T_CAE + .35 else []
    # tierra que se desprende del borde: poca en el equilibrio (hilillos), mucha al caer
    for a, n, sd in ((T_MOR - .1, 7, 60), (T_MED + .5, 8, 61), (T_DEB - .1, 9, 62), (T_EQ - .1, 7, 63), (T_EQ + .42, 6, 64), (T_CAE - .02, 14, 65), (T_CAE + .12, 12, 66)): s.ob += vuelan(t, a, [H(sd, 1) * 1.6 - .8, -.15, -3.72], [0, .3, .8], n, sd, .55, 1.9 if n > 7 else 1.2, -2.15, vida=1.0, bota=.2)
    if visto(t, T_EQ + .05, T_CAE):
        for j in range(16): e = ((t - T_EQ) * 1.5 + H(j, 71)) % 1; x = (-.95, .55)[j % 2] + .10 * H(j, 72); s.ob.append(dict(k="terron8", p=r3([x, -.12 - 1.95 * e * e, -3.62 + .10 * e]), r=[j, e * 6, 0], s=round(.18 + .22 * H(j, 73), 2)))
    sacude(s, t, T_CRA, 30, 42, .8); sacude(s, t, T_CLA + .12, 14, 22, .5); sacude(s, t, T_EQ + .02, 4, 6, .3)
    polvo(s, t, T_CRA, [.3, -1.7, -1.6], 20, .30, 81, 2.2); polvo(s, t, T_CRA + .02, [1.7, -.1, -3.6], 16, .22, 82, 1.8); humo(s, t, T_CRA, [.6, -1.6, -1.8], [1.6, 1.5, .4], 14, 83, 1.4, .7, 2.0, .62, 2.4, k="polvo3")
    s.ob += vuelan(t, T_CRA, [.3, -.6, -3.3], [.8, 3.2, .8], 18, 84, .8, 3.0, -2.15, vida=1.3, bota=.25); s.ob += vuelan(t, T_CRA, [.2, -1.9, -.9], [.4, 3.4, .1], 14, 85, .8, 2.6, -2.15, vida=1.3, bota=.25)
    if t >= T_CLA + .08:   # el cañón se clava: corona de barro
        z = t - T_CLA - .08; h = back(z / .20, 2.4); s.pos["salpM"] = [0, -2.16, -.28]; q = 1.35 * (1 - .10 * ss(.25, .8, z)); s.sc["salpM"] = [round(q * (.6 + .4 * eo(z / .2)), 3), round(q * max(.05, h) * (1 - .30 * ss(.22, .8, z)), 3), round(q * (.6 + .4 * eo(z / .2)), 3)]; s.pos["cascotes"] = [0, -2.2, -.9]
    s.ob += vuelan(t, T_CLA + .10, [0, -1.7, -.25], [.5, 4.2, .2], 20, 86, .55, 2.6, -2.12, "barro3", 1.2); s.ob += vuelan(t, T_CLA + .15, [.3, -1.8, -.2], [1.2, 2.8, .1], 10, 87, .45, 1.6, -2.12, "barro3", 1.0)
    for a, n in ((T_CUL + .06, 5), (T_CUL + .42, 4), (T_CUL + .95, 3)):
        for sx in (-.62, .62): humo(s, t, a, TK([sx, 1.62, -2.95], t), [.2, 1.1, -.5], n, 90, .9, .25, 1.0, .85, .25)
# ------------------------------------------------ 13b · en el silencio asoman por el recodo, uno a uno, y se miran
AS = [("al", T_CUL + .36, 1.88, -.14), ("sg", T_CUL + .76, 2.50, -.32), ("bv", T_CUL + 1.10, 3.40, -.40), ("bu", T_CUL + 1.42, 3.96, -.20)]
def asoman(t, s):   # vistos desde el foso: entran por la izquierda, frenan, se echan atrás al ver el tanque y se miran unos a otros
    if not visto(t, T_CUL + .3, T_PUE + .80): return
    for n, (who, a, x1, z1) in enumerate(AS):
        x0 = min(4.7, x1 + 2.5); d = .62; q = lin(a, a + d, t); q = 1 - (1 - q) ** 2.2
        if t <= a or who == "sg" and t >= T_PUE - .15: continue
        iq = ss(T_RE + .42, T_RE + 1.10, t) if who == "al" else 0   # él se va el primero, tan tranquilo
        if iq >= 1: continue
        x = x0 + (x1 - x0) * q - 1.5 * iq; z = .05 + (z1 - .05) * ss(.35, 1, q) + .22 * iq; f = [x, suelo98(x, 1) - .10 * (1 - ss(3.0, 3.6, x)), z]; b = a + d; dl = .09 * n; m1 = ss(T_RE + .28 + dl, T_RE + .46 + dl, t); m2 = ss(T_RE + .74 + dl, T_RE + .92 + dl, t); k = {}
        w = act([(a, (11, 40, 30, 0, 0)), (b - .10, (9, 40, 30, 0, 0)), (b + .06, (15, 78, 64, 5, 6), "d"), (b + .24, (-8, -52, 26, -6, -6), "o"), (b + .48, (3, 20, 12, 0, 2)), (max(b + .6, T_RE + .26 + dl), (-1, -8, 16, 0, 0)), (max(b + .8, T_RE + .50 + dl), (4, 30, 22, 0, 5)), (T_RE + .76 + dl, (3, 24, 14, 0, 5)), (T_RE + .98 + dl, (-5, -36, -10, -3, -5), "o"), (T_RE + 1.3 + dl, (-2, -14, 24, 3, -2))], t)
        otro = {"al": -.7, "sg": -.75, "bv": .75, "bu": .75}[who]; mira = (.55 * (1 - m1) + otro * m1 * (1 - m2) + (-otro if who in ("sg", "bv") else .55) * m2, .15 * (1 - m1)); hd = [4 * (1 if mira[0] > 0 else -1) * m1, w[3], w[4]]
        if 0 < q < 1 or 0 < iq < 1: k["legIK"] = pasos((x0 - x) * 1.3, HH[who])[0]
        if who == "al": conpala(s, "al", f, "k_orgullo" if t < T_RE + .3 else "k_chulo", "L", (-.40, .82, -4, w[0] * .5, w[1] * .6, w[2] * .7), 0, mz(F(40, 150), M("al", .34, 1.02, "R", front=1), ss(b + .1, b + .35, t) * (1 - iq)), 1, 13, mira if not iq else (.7, 0), head=hd, **k)
        else:
            e = m2 * hop((t - T_RE - .76 - dl) / .75); m = ss(b + .28, b + .52, t); L = mz(F(120, -200, front=1), F(70, 60), m); R = mz(F(120, -200, front=1), F(70, 60), m); L = mz(L, F(150, -90, front=1), e); R = mz(R, F(150, -90, front=1), e)
            s.ch.append(PH(who, f, {"sg": "k_sorpresa", "bv": "k_miedo", "bu": "k_sorpresa"}[who] if t < T_RE + .85 else {"sg": "k_preocupado", "bv": "k_sorpresa", "bu": "k_preocupado"}[who], L, R, 13, mira, head=hd, lean=w[0], cad=[w[1], w[2] - 20 * e], **k))
# ------------------------------------------------ 14 · el sargento sube, resbala, se coloca la gorra… toc, toc, toc
TS = [T_PUE + .44, T_PUE + .76, T_PUE + .95, T_PUE + 1.12, T_ACE + .98, T_ACE + 1.18]   # manos arriba · tirón · resbala · otra vez · encima del borde · en el tablón
TSI = tw(13, "sí"); TCB = tw(13, "cabía")   # el gesto va con las palabras fuertes
PIE = [.58, .30, -.52]
def remate(t, s):
    if t < T_PUE - .15: return
    s.pos["puente"] = [.64, .165, .25]; s.rot["puente"] = [.133, 0, 0]; s.sc["puente"] = [.9, 1, .58]; s.hide += ["atr_sacos"]
    x = keys([(T_PUE - .15, 2.50), (TS[0] + .12, .06), (TS[4] - .05, .06), (TS[5] + .10, PIE[0])], t); y = keys([(TS[0], -2.10), (TS[1], -.92), (TS[2] - .04, -.84), (TS[2] + .10, -1.36), (TS[3], -1.36), (TS[4], .12), (TS[5] + .10, PIE[1])], t); z = keys([(T_PUE - .15, -.32), (TS[0], -.10), (TS[4], -.10), (TS[5] + .10, PIE[2])], t); f = [x, y, z]
    sube = 1 - ss(TS[4] - .16, TS[4] + .04, t); gor = ss(TS[5] + .10, TS[5] + .28, t) * (1 - ss(TS[5] + .52, TS[5] + .70, t)); lle = ss(TOC[0] - .42, TOC[0] - .14, t); pu = ss(TOC[2] + .10, TOC[2] + .28, t); re = hop((t - TS[2] + .04) / .26)
    e = max(ss(a - .15, a - .06, t) * (1 - ss(a - .06, a, t)) for a in TOC) if t < TOC[2] + .05 else 0; ir = 0 if t < TOC[2] else 1
    H = TK([-.06 + .10 * e, 3.36 + .26 * e, -.04 + .05 * e], t); H[2] += .05
    toca = max(hop((t - a + .05) / .16) for a in TOC)   # el cuerpo empuja en cada golpe
    q9 = act([(TS[0], (0, 0, 30, 0, 0)), (TS[0] + .10, (-5, -30, 70, 5, -4)), (TS[1], (4, 25, -20, -6, 4), "d"), (TS[2] - .05, (-4, -20, -10, -4, -3)), (TS[2] + .07, (13, 60, 40, 7, -9), "g"), (TS[2] + .20, (-9, -45, 30, 2, 7)), (TS[3] + .02, (6, 28, 60, 5, -4)), (TS[3] + .25, (-6, -35, -10, -5, 5), "d"), (TS[4] - .14, (7, 40, -14, -5, -4)), (TS[4] + .06, (14, 60, 90, 4, 6), "d"), (TS[5] + .06, (9, 50, 74, 3, 4)), (TS[5] + .28, (-5, -28, -10, -5, -3), "o"), (TS[5] + .62, (1, 10, 14, 0, 3)), (TOC[0] - .62, (-6, -46, 26, -2, -6), "o"), (TOC[0] - .40, (-3, -22, 12, 0, -3)), (TOC[0] - .14, (-7, -50, 14, -3, -5), "o"), (TOC[2] + .06, (-8, -56, 20, -3, -5)), (TOC[2] + .20, (-11, -72, 44, -5, -11)), (T_PUES - .06, (-10, -66, 40, -5, -10)), (T_PUES + .16, (6, 46, -12, -4, 8), "o"), (TSI + .12, (8, 56, 46, 10, 6), "d"), (TSI + .30, (3, 20, -8, -6, 3), "o"), (TCB - .02, (5, 40, 20, 0, 6)), (TCB + .18, (-6, -36, 30, -3, -8), "o"), (T_FIN + .02, (-4, -26, 14, 1, -4)), (T_FIN + .28, (6, 42, -6, 4, 9), "o"), (T_FIN + .9, (2, 14, 22, 1, 5))], t)
    lean = q9[0] - 2.5 * toca; P1_ = [f[0] - .27, -.12, f[2]]; P2_ = [f[0] + .27, -.12, f[2]]
    if t < TS[0] + .06: camina(s, "sg", [x, y, z], (2.50 - x) * .7, "k_preocupado", -1, 14, lean=-6)
    else:
        L = mz(F(60, 70), MP("sg", f, P1_, "L", lean, front=1), sube); R = mz(F(60, 70), MP("sg", f, P2_, "R", lean, front=1), sube); g = .03 * math.sin(t * 26) * gor; L = mz(L, M("sg", -.30, .98 + g, "L", lean, front=1), gor); R = mz(R, M("sg", .32, 1.67 - g, "R", lean, front=1), gor)   # una mano a la visera, por fuera de la cara; la otra se estira la guerrera
        q = lle * (1 - pu); L = mz(L, MP("sg", f, H, "L", lean, front=1), q); R = mz(R, M("sg", .34, .82, "R", lean, front=1), max(q, 0)); g = hop((t - T_PUES - .55) / .6); R = mz(R, F(120, -60 - 60 * g, front=1), pu); L = mz(L, F(90, 60), pu); L = mz(L, M("sg", -.22, 1.16, "L", lean, front=1), ss(TSI + .1, TCB - .02, t)); L = mz(L, M("sg", -.52, .92, "L", lean, front=1), bk(TCB - .02, TCB + .20, t) * (1 - ss(T_FIN + .12, T_FIN + .40, t))); L = mz(L, F(70, 40), ss(T_FIN + .12, T_FIN + .40, t))
        k = dict(legIK=patas(math.sin(t * 13) * sube, 1.25), peso=0) if sube > .05 else dict(legIK=pasos((TS[4] - t) * 1.6, 1.4)[0]) if t < TS[5] + .10 else {}
        s.ch.append(PH("sg", f, "k_esfuerzo" if t < TS[5] + .05 else "k_chulo" if t < TOC[0] - .4 or t > T_PUES - .1 else "k_preocupado", L, R, 14, (-.6, .5) if t < TOC[2] + .1 else (.7, -.25) if t < T_FIN + .1 else (.05, 0), lean=lean, cad=[q9[1] - 22 * toca, q9[2] + 10 * toca], head=[-3 * q, q9[3] + 4 * toca - 3 * g * pu, q9[4]], talk=habla(t, T_PUES, T_FIN), **k))
        polvo(s, t, TS[2] + .06, [f[0], -.08, .5], 9, .07, 97, .8); s.ob += vuelan(t, TS[2], [.06, -.05, .35], [0, 1.2, .8], 9, 98, .5, 1.2, .02, vida=.8, bota=.2)
    for a in TOC:
        sacude(s, t, a, 5, 6, .18); P = TK([.03, 3.36, -.02], t)
        for j in range(5):
            y = t - a
            if 0 <= y < .22: an = 1.0 + j * .52; r = .15 + 1.4 * y; s.ob.append(dict(k="chispa8", p=r3([P[0] + math.cos(an) * r * 1.2, P[1] + math.sin(an) * r * .8, P[2] + .15]), s=round(.13 * (1 - y / .22) + .03, 3), o=1))
    # el albañil lo espera arriba, apoyado en la pala; sonríe el último
    x = keys([(T_PUE + .22, 1.70), (T_PUE + .62, 1.34)], t); yq = ss(T_PUE + .22, T_PUE + .62, t); o = ss(T_PUES + .30, T_PUES + .55, t); an = t < T_PUE + .62; f = [x, -2.3 + 2.32 * yq + .10 * hop(yq), .30]; w = hop((t - T_ACE - .85) / .6)
    v9 = act([(T_PUE + .62, (4, -2, -10, 80)), (T_PUE + .84, (4, -1, -5, 4), "o"), (TS[2] + .12, (3, 0, 0, 12)), (TS[2] + .30, (3, 5, 42, -4), "o"), (TS[2] + .62, (3, 4, 30, 18)), (T_ACE + .85, (4, -3, -30, 18)), (T_ACE + 1.2, (4, -4, -42, 24)), (TOC[0] - .5, (3, 3, 26, 14)), (TOC[2] + .1, (3, 4, 36, 18)), (T_PUES + .28, (4, 2, 14, 14)), (T_PUES + .52, (3, -5, -44, -8), "o"), (T_FIN - .1, (3, -3, -28, 16)), (T_FIN + .16, (3, -1, -10, 58), "g"), (T_FIN + .40, (3, -3, -28, 2), "o"), (T_FIN + 1, (3, -2, -16, 12))], t)
    ap = ss(T_PUES - .40, T_PUES - .12, t) * (1 - ss(T_FIN - .14, T_FIN + .16, t)); f[0] += .42 * ap   # deja solo al sargento en su frase y asoma sonriendo al acabar
    if t < T_PUE + .22: pass   # sale cuando la cámara ya no mira al fondo
    elif an: conpala(s, "al", f, "k_chulo", "R", (.36, .84, 4, -3), 0, F(60, 80), 1, 14, (-.6, -.1), legIK=pasos(yq * 1.5, 1.28)[0])
    else: conpala(s, "al", f, "k_chulo" if o < .5 else "k_contento", "R", (.36, .80 + .03 * hop((t - T_FIN - .05) / .35), v9[0], v9[1], v9[2], v9[3]), 0, mz(F(40, 150), M("al", -.30, .74, "L", v9[1], front=1), max(w, o)), 1, 14, (-.6, .35 if t > TS[4] else -.2) if o < .5 else (-.35, .25), head=[-2, 3 * max(hop((t - a) / .22) for a in TOC) - 3 * o + 4 * re, -4 + 5 * o], legIK=pasos(.6 * ap, 1.28)[0] if 0 < ap < 1 else None)
    # los otros dos asoman la cabeza por el borde y se agachan a cada golpe
    for who, x, a in (("bv", -.56, T_PUE + .75), ("bu", -1.10, T_PUE + 1.0)):
        if t < a - .02: continue
        q = bk(a, a + .36, t, 1.4); n = .07 * (who == "bu"); ag = max(hop((t - b - .03 - n) / .24) for b in TOC); g = 1 if who == "bv" else -1; f = [x, -2.1 + 1.02 * q - .16 * ag - .10 * hop((t - TS[2] - .06 - n) / .3), -.05 + .1 * (who == "bu")]; ri = ss(T_PUES + .25 + n, T_PUES + .45 + n, t)
        w = act([(a, (0, 0, 0, 5, 0)), (a + .40, (-3, 0, 0, -3, -3), "o"), (TS[2] + .10 + n, (-2, 0, 0, 0, 0)), (TS[2] + .30 + n, (3, 0, 0, 3, 5), "o"), (TS[4] + n, (-4, 0, 0, 0, -5)), (TS[5] + .4 + n, (4 * g, 0, 0, 0, 7 * g), "o"), (TOC[0] - .5 + n, (4 * g, 0, 0, 2, 6 * g)), (TOC[0] - .2 + n, (3, 0, 0, 4, 2)), (TOC[2] + .4 + n, (3, 0, 0, -3, 3)), (T_PUES + .2 + n, (4, 0, 0, -4, 4)), (T_PUES + .6 + n, (5 * g, 0, 0, 3, 8 * g), "o"), (T_FIN + .05 + n, (4 * g, 0, 0, 0, 6 * g)), (T_FIN + .40 + n, (-3 * g, 0, 0, -5, -4 * g), "o"), (T_FIN + 1.1, (0, 0, 0, 0, 0))], t); y0 = -.03
        s.ch.append(PH(who, f, "k_miedo" if t < T_PUES + .2 + n else "k_contento", MP(who, f, [x - .27, y0, f[2] + .05], "L", w[0], front=1), MP(who, f, [x + .27, y0, f[2] + .05], "R", w[0], front=1), 14, ((.5, .5) if t < T_PUES else (.8, .1)) if not visto(t, TS[5] + .3 + n, TOC[0] - .45 + n) and ri < .5 else (-.8 * g, .1) if ri < .5 or t < T_FIN + .3 else (.8, .1), head=[2, 6 * ag + w[3] + 3 * ri * math.sin(t * 15), w[4]], lean=w[0], peso=0))
GOLPES += [dict(quien="sg_14", t=round(TS[2] + .02, 3), tipo="casco", fuerza=1.0)]
