# escenas98.py — lo que pasa en cada sitio (lo carga video98.py). Cada función añade a s: ch, fx, bg, ob, hide, offs, rot, sc, pos.
NOCT = dict(col="#5b5a78", som="#45466a", ink=0)   # polvo de noche
YL = D0 + .10                                    # pies encima de los listones
def tiro(t, B, rep, car, gol, a=.34, b=.08, c=.34):   # golpe con la pala: carga lenta, golpe rápido, vuelve. Cada postura = (dx, dy, giro, inclinación)
    v = list(rep)
    for q in B:
        if q - a <= t < q - b: v = mix(rep, car, ss(q - a, q - b - .05, t))
        elif q - b <= t < q: v = mix(car, gol, ((t - q + b) / b) ** 2)
        elif q <= t < q + c: v = mix(gol, rep, ss(q + .10, q + c, t))
    return v
def conpala(s, who, foot, face, lado, v, tierra=0, otra=None, u=0, n=1, mi=None, **k):   # personaje con la pala; otra = postura de la mano libre, u = cuánto la suelta
    d = pala(lado, v[0], v[1], v[2], v[3], tierra, who=who); q = "R" if lado == "L" else "L"
    if otra and u > 0: d[q] = mz(d[q], otra, u)
    s.ch.append(PH(who, foot, face, d.pop("L"), d.pop("R"), n, mi, lean=v[3], **d, **k))
def camina(s, who, foot, d, face, lado=1, n=1, mi=None, prisa=1, brazos=1, **k):   # corre o anda hacia la derecha (lado 1) o la izquierda (-1)
    lg, br = anda(d, 1.0, HH[who]) if prisa else pasos(d * 1.2, HH[who]); f = list(foot); f[1] += (.05 if prisa else .02) * br * br; A = 120 if prisa else 60
    L = k.pop("L", None) or F(A - 40 * br, (-160 if prisa else 60) + 90 * br * lado); R = k.pop("R", None) or F(A - 40 * br, (-160 if prisa else 60) - 90 * br * lado)
    s.ch.append(PH(who, f, face, L, R, n, mi or (.7 * lado, 0), legIK=lg, lean=k.pop("lean", (13 if prisa else 4) * lado), **k))
def suelo98(x, w): return -FON(x, w) + .10
# ------------------------------------------------ 1-3 · derriba la pared; el sargento; «es que así no cabe»
A0, A1, A2 = [-.63, YL, 1.35], [-.12, YL, 1.35], [.06, YL, 1.35]; TG = [-.03, T_PAR, T_TRI]; GX_ = [.98, YL, 1.35]
TL = T_TRI + 1.20; TJ = [TL - .42, TL - .20]; TB = TL + .62; TH = T_AG - .76   # palanca: dos tirones y cede; saco en el casco; tablón a un lado
ZAR = [(T_AG + .16, .9), (T_AG + .44, -1), (T_ES + .02, 1), (T_ES + .26, -1), (T_ES + .54, .7), (T_NOS + .05, 1), (T_NOS + .30, -.8), (T_TU + .10, 1), (T_TU + .34, -.9), (T_TU + .60, .6)]
BG = [T_AG + .38 + .52 * j for j in range(int((T_SU - T_AG - .40) / .52) + 1)]   # paladas en el aire, con la mano que le queda
def zaran(t): return sum(g * hop((t - a) / .27) for a, g in ZAR)
def panel(s, t, n, x, a, d, A, r0=0):   # un panel de tablas que cae hacia él y rebota
    u = lin(a, a + d, t) ** 2; b = abs(golpe(t, a + d, 9, 20)) * .10; s.pos[f"pf{n}"] = mix([x, -1.57, -.40], A, u); s.rot[f"pf{n}"] = [r0 + (1.48 - r0) * u - b, -.10 * u, .10 * u]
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
    TAB = [A2[0] + .75, -1.33, 1.62]; TM_ = [A2[0] + .70, YL + 1.38, 1.40]
    if t >= TL + .46 - .2 and t < TH: q = ss(TH - .42, TH - .32, t); g = ss(TH - .32, TH - .10, t); s.ob.append(dict(k="tablon3", p=r3(mix(TAB, TM_, 0)), r=r3(mix([1.45, .1, 1.2], [0, .1, 1.15], g)), s=1.0, en=dict(id="al_1", lado="R", d=[0, 0, .10], u=round(q, 3))))
    elif t >= TH: saco(s, t, TH, .62, TM_, [3.3, -1.3, .9], .55, [0, .1, 1.15], [.6, .4, -5.6], "tablon3", 1.0)
    # --- el albañil ---
    if t < T_P + 1.0:
        x = keys([(.40, 0), (.92, 1)], t); f = mix(A0, A1, x); m = 0 < x < 1; k = {}; hd = None; tk = None; otra = None; so = 0; face = "k_chulo"; mi = (.5, .1); tr = 0; lado = "R"
        if m: k["legIK"] = pasos((f[0] - A0[0]) * 1.3, 1.28)[0]
        TC = T_TRI + .52; PR, PL_ = (.13, .32, 176, 3), (-.13, .32, -176, -3)   # se pasa la pala de mano por abajo, sin taparse la cara
        if t < TC:
            v = tiro(t, TG, (.44, .92, 24, 2), (.43, 1.16, -14, -10), (.45, .90, 66, 13)); w = ss(T_TRI + .20, TC - .04, t); v = mix(v, PR, w); otra = M("al", -.13, .32, "L", front=1); so = ss(TC - .26, TC - .05, t)
            if t < 0.12: v = mix((.44, .90, 58, 9), (.45, .90, 66, 13), ss(0, .1, t))
        else:
            lado = "L"; q = ss(TC, TC + .30, t); f = mix(A1, A2, q); mi = (-.6, .1)
            if 0 < q < 1: k["legIK"] = pasos((f[0] - A1[0]) * 1.4, 1.28)[0]
            MET, TIR = (-.34, .86, -62, -12), (-.20, .98, -34, 17); e = .42 * eo((t - TJ[0]) / .10) + .58 * eo((t - TJ[1]) / .10); v = mix(mix(PL_, MET, ss(TC + .02, TJ[0] - .10, t)), TIR, e); face = "k_esfuerzo" if TJ[0] - .1 < t < TL + .1 else "k_chulo"
            if t > TL: so = ss(TL + .05, TL + .35, t); otra = F(60, 70, front=1)
            if t > TL: v = mix(v, (-.46, .76, -5, 2), ss(TL + .08, TL + .42, t)); v[3] += 9 * hop((t - TL) / .34); mi = (-.6, -.3); hd = [0, 3 * hop((t - TL - .05) / .3), 0]
            c = hop((t - TB) / .26); k["squash"] = .13 * c; hd = [0, 9 * c, 3 * c] if t > TB else hd
            if TB < t < TB + .30: face = "k_sorpresa"; mi = (0, .8)
            if t > TB + .22:   # recoge el tablón del suelo y lo lanza a un lado sin mirar
                q = ss(TB + .24, TH - .42, t) * (1 - ss(TH - .34, TH - .10, t)); g = ss(TH - .34, TH - .12, t); c = ss(TH - .12, TH, t) ** 2; so = 1 - ss(TH + .12, TH + .34, t); otra = mz(mz(F(60, 70, front=1), M("al", .50, .22, "R", 13, front=1), q), M("al", .44, 1.16, "R", front=1), g); otra = mz(otra, M("al", .66, 1.18, "R", 9, front=1), c); v = mix(v, (-.46, .72, -5, 13 * q - 7 * g * (1 - c) + 10 * c * (1 - ss(TH + .05, TH + .3, t))), 1); k["squash"] = max(k["squash"], .09 * q); mi = (.7, -.6) if t < TH - .3 else (.7, .2); hd = [4 * q, 6 * q, 5 * q]
                if t > TH + .10: v = mix(v, (-.43, 1.14, 14, 10), ss(TH + .12, TH + .52, t)); mi = (-.5, .2)
        ba = (T_SU + .02, T_SU + .40)
        if t > T_AG - .02:   # el sargento lo levanta del cuello y lo zarandea; él sigue dándole a la pala en el aire
            z = zaran(t); u = lin(T_SU, T_SU + .17, t) ** 2; lv = eo((t - T_AG - .03) / .24) * (1 - u); DA, DB_ = (-.44, .34, -163, 0), (-.52, .60, -108, 0)
            v = mix(v, DB_, ss(T_AG, T_AG + .22, t))
            for b in BG: v = mix(v, DA, lin(b - .10, b, t) ** 2 * (1 - ss(b + .05, b + .30, t)))
            v = mix(v, (-.46, .74, -5, 0), ss(T_SU, T_SU + .3, t)); v[3] = 11 * z * lv - 4 * lv; v[2] += 10 * z * lv; f = [A2[0] + .16 * z * lv - .06 * lv, YL + .42 * lv, f[2]]; mi = (-.6, -.4) if t < T_NOS or t > T_TU + .3 else (.75, .35); face = "k_sorpresa" if t < T_AG + .30 else "k_chulo" if t < T_SU + .3 else "k_chulo"
            w = ss(T_AG + .5, T_AG + .75, t) * (1 - ss(T_SU, T_SU + .2, t)); so = ss(T_AG, T_AG + .1, t); otra = mz(F(120, -120 + 70 * math.sin(t * 9) * lv, front=1), F(95, 20 + 60 * math.sin(t * 7), front=1), w); otra = mz(otra, F(60, 60), ss(T_SU + .05, T_SU + .3, t)); hd = [3 * lv, 0, -11 * z * lv]
            if lv > .03: k["legIK"] = patas(math.sin((t - T_AG) * 9.5) * lv, 1.25); k["air"] = .42 * lv
            c = hop((t - T_SU - .15) / .28); k["squash"] = .13 * c
            q = ss(T_SU + .36, T0[2] + .20, t); f = mix(f, [-.32, YL, f[2]], q)
            if 0 < q < 1: k["legIK"] = pasos(-.38 * q * 1.3, 1.28)[0]
        if t > T0[2] - .1:   # mide el hueco con la pala atravesada y señala el tanque
            face = "k_contento" if t > T_ASI - .05 else "k_chulo"; TX = T0[2] + .28; q = ss(TX, TX + .36, t); g = ss(T_CABE - .22, T_CABE + .02, t); w = hop((t - T_ASI + .05) / .30) + hop((t - T_ASI - .35) / .30)
            mi_ = .11 * math.sin((t - TX) * 5.2) * ss(TX + .2, TX + .5, t) * (1 - ss(T_NOCA - .1, T_NOCA + .1, t)); lado = "L" if t < TX else "R"; v = mix([-.46, .74, -5, 0], PL_, ss(T0[2] - .1, TX, t)) if t < TX else mix(PR, [.28 + .05 * w + mi_, .74 + .03 * w, 90, 2], q); v[1] -= .40 * (q - q ** 2.6) if t >= TX else 0; v[0] += .16 * hop(q) if t >= TX else 0; v[3] += 3 * g; so = g if t >= TX else 1; otra = mz(F(40, 150) if t >= TX else mz(F(60, 60), M("al", .13, .32, "R", front=1), ss(TX - .25, TX - .04, t)), M("al", -.40, 1.40 + .03 * hop((t - T_CABE) / .2), "L", v[3], front=1), g); tk = habla(t, T_ASI, ult(2)); mi = (.5, .3 + .5 * g); hd = [3 * q, 3 * w - 6 * g, 6 * q * math.sin((t - T_NOCA) * 9) * ss(T_NOCA - .1, T_NOCA, t) + 5 * g]
        conpala(s, "al", f, face, lado, v, tr, otra, so, 1, mi, head=hd, talk=tk, **k)
        for j, b in enumerate(BG): s.ob += vuelan(t, b, [A2[0] - .72, D0 + .22, 1.40], [-.5, 2.7, .5], 7, 25 + j, .6, 1.3, D0 + .05, vida=.9, bota=.2)
    # --- el sargento ---
    if T_SG < t < T_P + 1.0:
        x = keys([(T_SG, 3.6), (T_AG - .06, GX_[0])], t); f = [x, YL, GX_[2]]
        if t < T_AG - .06: q = hop((t - TH - .08) / .42); camina(s, "sg", f, 3.6 - x, "k_rabia" if q < .3 else "k_sorpresa", -1, squash=.22 * q, lean=-9 - 10 * q + 5 * ss(T_AG - .35, T_AG - .1, t))   # se agacha: el tablón le pasa por encima de la gorra
        else:
            al = s.ch[-1]; z = zaran(t); tira = eo((t - T_AG + .06) / .12); u = ss(T_SU, T_SU + .14, t); b = ss(T_SU + .10, T_SU + .55, t); lean = -7 + 6 * z - 4 * ss(T_AG, T_AG + .25, t) + 11 * u; f = mix([f[0] + .10 * z, YL, f[2]], [.80, YL, .10], b); k_ = 1 - u
            c1, c2 = HP(al["foot"], .06, .80, al["lean"]), HP(al["foot"], .20, .76, al["lean"]); L = mz(F(150, -200, front=1), MP("sg", f, c1, "L", lean, front=1), tira); R = mz(F(190, -190, front=1), MP("sg", f, c2, "R", lean, front=1), tira)
            q = ss(T_NOS - .10, T_NOS + .10, t) * (1 - ss(T_TU - .12, T_TU, t)); R = mz(R, M("sg", .54, 1.24, "R", lean, front=1), q); p = ss(T_TU - .10, T_TU + .06, t) * k_; w = max(hop((t - a) / .24) for a in (T_TU + .06, T_TU + .36, T_TU + .66)); R = mz(R, M("sg", .02 - .22 * w, 1.34, "R", lean, front=1), p)
            hands = ss(T_SU + .25, T_SU + .60, t) * (1 - ss(T_ASI + .1, T_ASI + .4, t)); L = mz(L, F(70, 60), u); R = mz(R, F(70, 60), u); L = mz(L, F(150, -330, front=1), hands); R = mz(R, F(150, -330, front=1), hands); sh = ss(T_NOCA, T_NOCA + .3, t); L = mz(L, F(190, -40), sh); R = mz(R, F(190, -40), sh)
            s.ch.append(PH("sg", f, "k_rabia" if t < T_SU + .2 else "k_sorpresa", L, R, 1, (-.7, .15) if t < T_CABE else (-.2, .7), lean=lean, head=[-4 * abs(z) * k_, 5 * abs(z) * k_ - 3, -4 + 6 * q], talk=habla(t, T_ES, T_SU), legIK=pasos((f[2] - 1.35) * 1.2, 1.4)[0] if 0 < b < 1 else None, squash=.05 * hop((t - T_SU) / .2) + .04 * hop((t - T_AG) / .25)))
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
    d = max(hop((t - a - .06) / .34) for a in HB); gi = t > T_RAY - .10; tb = .012 * math.sin(t * 70) * tiembla(t); sg_ = ss(T_CRU, T_RAY, t)
    m = ss(T_RAY - .10, T_RAY + .08, t); jj = hop((t - T_RAY + .10) / .26)
    L = mz(F(150, -200 - 60 * d), F(40, -300, front=1), d); R = mz(F(150, -230 - 60 * d), F(40, -310, front=1), d); L = mz(L, F(150, -330, front=1), m); R = mz(R, F(150, -330, front=1), m)
    s.ch.append(PH("bu", [FBU[0], FBU[1] + tb + .08 * jj, FBU[2]], "k_sorpresa", L, R, 2, (.6, .1), nuca=None if gi else 1, lean=5 * sg_ * (1 - m) + 3 * d, squash=.10 * d, head=[0, 8 * d, -7 * sg_ * (1 - m)]))
    p = ss(T_CRU - .1, T_CRU + .15, t) * (1 - m); dd = max(hop((t - a - .12) / .34) for a in HB); L = mz(F(150, -200 - 60 * dd), M("bv", -.62, 1.02, "L", front=1), p); R = mz(F(150, -230), F(60, -260, front=1), dd); R = mz(R, F(170, -260, front=1), m); L = mz(L, F(170, -260, front=1), m)
    s.ch.append(PH("bv", [FBV[0], FBV[1] + tb + .10 * jj, FBV[2]], "k_miedo", L, R, 2, (-.7, .2), nuca=None if gi else 1, lean=-6 * sg_ * (1 - m), squash=.12 * dd, head=[0, 6 * dd, 6 * p]))
# ------------------------------------------------ 5 · solo lo ha parado la noche
FA5, FS5 = [-.44, YL, 1.55], [.64, YL, 1.40]; FAR = [.30, -1.32, .95]
def parada(t, s):
    if t > T_P + 1.0 and t < T_R + .42:
        if t > T_N: s.pos["farol2"] = FAR
        if t > T_N - .05:
            f = ss(T_PARA + .02, T_PARA + .25, t); mie = 1 - f; tb = .012 * math.sin(t * 66) * tiembla(t); gir = ss(T_PARA + .10, T_PARA + .35, t)
            conpala(s, "al", [FA5[0], FA5[1] + tb, FA5[2]], "k_chulo", "R", [.44, .76, 5 - 3 * mie, 0], 0, mz(F(40, 150), M("al", -.34, 1.02, "L", front=1), gir), 1, 5, (.35, .45), head=[0, -3 + 5 * hop((t - T_PARA - .1) / .3), 3 * gir])
            v = hop((t - T_PARA - .15) / .5); L = mz(F(150, -330 + 14 * math.sin(t * 31), front=1), F(60, 90), f); R = mz(F(150, -330 - 14 * math.sin(t * 31), front=1), M("sg", .16, 1.05, "R", front=1), f); s.ch.append(PH("sg", [FS5[0], FS5[1] + tb, FS5[2]], "k_miedo" if t < T_PARA + .05 else "k_contento", L, R, 5, (-.3, .5), lean=5 * mie + 2 * math.sin(t * 28) * mie * .4, squash=.07 * mie + .05 * v, head=[0, 5 * mie - 4 * v, 0]))
    sacude(s, t, T_PARA - .05, 5, 10, .4)
    if visto(t, T_PARA - .05, T_PARA + .6): polvo(s, t, T_PARA - .05, [0, .1, -6.5], 14, .16, 66, 1.6, NOCT)
GOLPES += [dict(quien="al_5", t=round(T_PARA, 3), tipo="casco", fuerza=.4)]
# ------------------------------------------------ 6 · cava hasta el amanecer
def pie(w): return [.35, suelo98(0, w) - .10 * ss(0, .25, w), max(-3.0, min(.04, zF(0, w) + 1.0))]
GOLP, TIRA = (-.50, .58, -78, -13), (-.47, 1.02, -16, 9)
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
            q = ss(T_FAR - .35, T_FAR - .05, t) * (1 - ss(T_FAR + .15, T_FAR + .40, t)); f = mix(f, [-.45, f[1], .0], 1 - ss(T_FAR + .2, T_CAVA - .28, t)); v = [.42, .78, 6, 4 * q]; so = 1; otra = mz(F(40, 150), M("al", -.30, .10, "L", v[3], front=1), q); k["squash"] = .12 * q; mi = (-.4, -.6 * q); hd = [-3 * q, 7 * q, 0]
            if T_FAR + .2 < t: k["legIK"] = pasos((f[2] + f[0]) * 1.2, 1.28)[0]
            lado = "R"
        else:
            lado = "L"; face = "k_esfuerzo"; v = list(TIRA)
            if t < BL[0]: v = mix(mix((-.46, .80, -8, 0), TIRA, ss(T_CAVA - .30, T_CAVA - .11, t)), GOLP, lin(BL[0] - .09, BL[0], t) ** 2)
            else:
                j = max(i for i, b in enumerate(BL) if b <= t); y = t - BL[j]; v = mix(GOLP, TIRA, ss(.02, .17, y)); tr = y < .15
                if j < NB - 1: v = mix(v, GOLP, lin(DB - .10, DB, y) ** 2)
            fin = ss(T_CAL + .22, T_CAL + .46, t)
            if fin > 0: f = mix(f, FC, fin); v = mix(v, (-.48, .82, -4, 0), fin); face = "k_orgullo" if t > T_CAL + .3 else face; otra = M("al", .46, 1.12, "R", front=1); so = fin; mi = (0, .1); hd = [0, -4 * fin, 0]
        conpala(s, "al", f, face, lado, v, tr, otra, so, 6, mi, head=hd, **k)
    if visto(t, T_AMA - .2, T_B + .9):   # el sargento se despierta y se encuentra la calle
        q = ss(T_CAL - .5, T_CAL - .3, t); j = hop((t - T_CAL + .5) / .28); s.ch.append(PH("sg", [3.12, suelo98(3.12, zanja(t)) + .10 * j, .02], "k_chulo" if q < .5 else "k_sorpresa", mz(F(60, 60), F(150, -330, front=1), q), mz(M("sg", .10, 1.05, "R", front=1), F(150, -330, front=1), q), 6, (-.6, -.2), lean=-4 * q, head=[0, 0, 4 * math.sin(t * 3) * (1 - q)]))
# ------------------------------------------------ 7 · «el albañil»
B7 = dict(al=[-.74, suelo98(0, 1), -.10], bv=[.10, suelo98(0, 1), .12], bu=[.99, suelo98(0, 1), .42])
TV0 = T_2 + .06; TV1 = T_2 + .50; TV2 = T_VEN - .36; NUD = [T_VEN - .08, T_VEN + .06, T_VEN + .20]; TV3 = T_VEN + .32; TEC = T_VEN + .30; TLL = TEC + .34   # la planta · la abre · la cierra · toc toc toc · la reabre · paletada · les cae
def burla(t, s):
    if not visto(t, T_B + .02, T_VT + .75): return
    u = ss(T_B + .02, T_B + .85, t); f = mix(FC, B7["al"], u); av = 1 - ss(T_B + .5, T_B + 1.0, t)
    ESP, CAR, LAN = (-.38, .80, -5, 0), (-.50, .58, -84, -13), (-.24, 1.16, 24, 10); v = mix(ESP, CAR, ss(TV2 - .25, TV2 + .05, t)); v = mix(v, LAN, lin(TEC - .14, TEC, t) ** 2); v = mix(v, ESP, ss(TEC + .22, TEC + .5, t)); so = 1 - ss(TV2 - .35, TV2 - .2, t) + ss(TEC + .25, TEC + .5, t); tr = visto(t, TV2 + .02, TEC)
    conpala(s, "al", f, "k_chulo", "L", v, tr, F(60, 100), min(1, so), 6, (.5, .0) if t < T_2 + .6 else (-.5, -.4) if t < TEC else (.5, .1), head=[0, 4 * hop((t - T_ALB - .15) / .35) + 3 * hop((t - TLL) / .4), 5 * ss(T_ALB + .1, T_ALB + .3, t) - 6 * ss(T_2 + .55, T_2 + .75, t)], legIK=pasos((f[2] + f[0]) * 1.2, 1.28)[0] if 0 < u < 1 else None)
    s.ob += vuelan(t, TV2 + .02, [f[0] - .75, f[1] + .1, .2], [-.3, 1.6, .5], 6, 91, .6, .9, -2.15, vida=.7)
    for (cx, cy), sd in (((B7["bv"][0], 1.50), 92), ((B7["bu"][0], 1.62), 93)):   # la tierra: sale de la pala por encima del hombro y les cae en la cabeza
        for q in range(9):
            y = t - TEC - .012 * q; d = TLL - TEC + .03 * (sd - 92)
            if 0 <= y < d + .5:
                A = [f[0] - .05, f[1] + 1.85, .45]; B = [cx + (H(q, sd) - .5) * .42, f[1] + cy + .12 * H(q, sd + 1), .55]; w = min(1, y / d); P = [A[0] + (B[0] - A[0]) * w, A[1] + (B[1] - A[1]) * w + .45 * 4 * w * (1 - w), A[2] + (B[2] - A[2]) * w]
                if y > d: z = y - d; P = [B[0] + (1.1 if q % 2 else -1.1) * (.6 + H(q, sd + 2)) * z, B[1] + 1.3 * z - 4.9 * z * z, B[2] - .7 * z]
                P[1] > f[1] and s.ob.append(dict(k="terron8", p=r3(P), r=[q + y * 9, q * 2, 0], s=round(.7 + .8 * H(q, sd + 4), 2)))
    polvo(s, t, TLL, [B7["bv"][0], f[1] + 1.55, .5], 9, .09, 94, .7); polvo(s, t, TLL + .03, [B7["bu"][0], f[1] + 1.65, .6], 9, .09, 95, .7); sacude(s, t, TLL, 4, 7, .3); g = ss(TLL - .02, TLL + .10, t); c = hop((t - TLL) / .28)
    for who, a, x0, d in (("bv", T_B + .10, 4.3, 1.05), ("bu", T_B + .25, 5.0, 1.15)):
        q = lin(a, a + d, t); q = q * (2 - q) * .5 + q * .5; e = B7[who]; x = x0 + (e[0] - x0) * q; y = suelo98(x, 1) if x > 2.6 else e[1]; f = [x, y, e[2] * ss(0, .6, q)]
        if who == "bv":   # trae la ventana, la planta, abre los postigos, asoma, cierra… y vuelve a abrir
            al_ = ss(T_2 - .16, TV0 - .10, t); cl = lin(TV0 - .10, TV0, t) ** 2; dy = -.52 * (1 - al_) + .12 * al_ * (1 - cl) + .02 * abs(math.sin(x * 6)) * (q < 1); W_ = [x, y - .10 + dy, f[2] + .50]
            ab = back(lin(TV1, TV1 + .26, t), 1.2) * (1 - lin(TV2, TV2 + .13, t) ** 2) + back(lin(TV3, TV3 + .20, t), 1.4); an = 1.66 * ab + .05 * abs(golpe(t, TV2 + .13, 9, 26)); s.pos["ventana"] = W_; s.pos["vent_i"] = [W_[0] - .385, W_[1] + 1.28, W_[2] + .045]; s.pos["vent_d"] = [W_[0] + .385, W_[1] + 1.28, W_[2] + .045]; s.rot["vent_i"] = [0, -an, 0]; s.rot["vent_d"] = [0, an, 0]
            as_ = hop((t - TV1 - .10) / (TV2 - TV1 - .05)); lean = -2 + 2.5 * math.sin((t - TV1) * 7) * as_; hy = 1.16 + dy - SUB["bv"]; L = M("bv", -.44, hy, "L", lean, front=1); R = M("bv", .44, hy, "R", lean, front=1); z = max(as_, ss(TV3, TV3 + .2, t)); L = mz(L, M("bv", -.26, .98 - SUB["bv"], "L", lean, front=1), z); R = mz(R, M("bv", .26, .98 - SUB["bv"], "R", lean, front=1), z)
            face = "k_contento" if t < TV2 else "k_contento" if t < TLL else "k_sorpresa"
            if q < 1: camina(s, "bv", f, x0 - x, face, -1, 7, L=L, R=R, lean=lean, prisa=0)
            else: s.ch.append(PH("bv", f, face, L, R, 7, (-.6, .1) if t < TLL else (0, .8), lean=lean, head=[0, -2 * as_ + 6 * c, 6 * as_ * math.sin((t - TV1) * 5)], squash=.14 * c, talk=habla(t, T_2, T_VEN + .3) if t < TV2 + .1 else None))
            polvo(s, t, TV0, [x, y + .02, f[2] + .6], 12, .10, 96, 1.0); sacude(s, t, TV0, 5, 9, .3)
        elif q < 1: camina(s, "bu", f, x0 - x, "k_contento", -1, 7, prisa=0)
        else:
            r = ss(T_ALB - .05, T_ALB + .15, t) * (1 - g); p = r * (1 - ss(T_2 + .1, T_2 + .4, t)); la = math.sin(t * 19) * r; k_ = ss(NUD[0] - .32, NUD[0] - .08, t) * (1 - ss(NUD[2] + .06, NUD[2] + .22, t)); no = max(hop((t - a_ + .07) / .14) for a_ in NUD); lean = -5 * p + 4 * (1 - p) * r * (1 - k_) + 1.6 * la * (1 - k_) - 6 * k_
            hit = [B7["bv"][0] + .30 + .07 * (1 - no), e[1] + 1.02, .72]; L = mz(F(60, 60), M("bu", -.52, .98, "L", lean, front=1), p); L = mz(L, MP("bu", f, hit, "L", lean, front=1), k_); R = mz(F(60, 60), F(-60, 10 + 40 * la, front=1), r * (1 - k_)); L = mz(L, F(140, -240, front=1), g); R = mz(R, F(140, -240, front=1), g)
            s.ch.append(PH("bu", f, "k_sorpresa" if g > .5 else "k_carcajada" if r > .5 and k_ < .5 else "k_contento", L, R, 7, (-.6, .1) if g < .5 else (0, .8), lean=lean, head=[0, -5 * r * (1 - k_) + 2 * la + 7 * c - 2 * no, 3 * la - 4 * k_], squash=.02 * la * (1 - k_) + .02 + .12 * c))
GOLPES += [dict(quien="bu_7", t=round(TLL + .03, 3), tipo="casco", fuerza=.5)]
# ------------------------------------------------ 8-9 · el del tanque se parte; ni frena
def chofer(t, s):
    if not visto(t, T_MIRA - .1, T_CIE + .5): return
    r = ss(T_RIS - .04, T_RIS + .12, t); la = math.sin(t * 18) * r; p = ss(T_PASO - .1, T_PASO + .15, t); pr = 1 - r; e = ss(T_MIRA + .1, T_MIRA + .4, t)
    s.ch.append(PH("cn", [.02 + .012 * la, .51 + .02 * la, -9.0 + 1.0], "k_sorpresa" if r < .5 else "k_carcajada", F(40, 190), F(40, 190), 1, (.15 * (1 - r), -.55 * pr * e), lean=3 * la + 5 * p * math.sin(t * 5), head=[0, 5 * pr * e - 5 * r + 2.5 * la, 4 * la], talk=habla(t, T_PASO, ult(7)), zBias=.02))
    sacude(s, t, T_CIE + .11, 6, 9, .3)
# ------------------------------------------------ 10 · «Verás»: el charco
def charco(t, s):
    x = keys([(C1, -2.28), (T_ZA0 - .85, -2.28), (T_ZA0 - .05, -2.02)], t); y = .02; k = {}; face = "k_contento"; L, R = F(80, 60), F(80, 60); lean = 0; hd = None; mi = (.5, -.4); u1 = lin(T_ZA0, T_ZA, t); u2 = lin(T_SAL, T_ACA, t)
    if t < T_ZA0:   # mira el charco, coge carrerilla
        b = hop((t - C1 - .35) / .45); c = ss(T_ZA0 - .22, T_ZA0 - .04, t); L = mz(F(80, 60), F(150, 90), c); R = mz(mz(F(80, 60), M("nc", .42, .52, "R", front=1), ss(C1 + .15, C1 + .4, t) * (1 - ss(C1 + .8, C1 + 1.0, t))), F(150, 90), c); lean = 6 * c + 3 * b; k["squash"] = .10 * c; hd = [0, 5 * b, 0]
        if visto(t, T_ZA0 - .85, T_ZA0 - .05): k["legIK"] = pasos((x + 2.28) * 1.6, .98)[0]
    elif t < T_PERO:
        x = -2.02 + 1.05 * u1; y = .02 + .42 * 4 * u1 * (1 - u1); a = hop(u1); L = mz(F(120, -60), F(170, -260), a); R = mz(F(120, -60), F(170, -300), a); lean = 9 * a; c = hop((t - T_ZA) / .24); k["squash"] = .09 * c; mi = (.4, 0)
        if u1 < 1: k["legIK"] = dict(hip=[0, 0], L=[-150 * a, -20], R=[150 * a, -60 * a], rotL=24 * a, rotR=-14 * a, kneeOut=.3); k["air"] = y - .02
        else: q = hop((t - T_ZA - .12) / .5); L = F(150 + 20 * q, -120 - 200 * q, front=1); R = F(150 + 20 * q, -120 - 200 * q, front=1); hd = [0, -5 * q, 0]; face = "k_orgullo" if t > T_ZA + .15 else face
    elif t < T_SAL:
        x = keys([(T_PERO, -.97), (T_PERO + .75, -.10), (T_SAL - .45, -.10), (T_SAL - .02, .18)], t); d = x + .97; c = ss(T_SAL - .24, T_SAL - .05, t); m = visto(t, T_PERO, T_PERO + .75) or visto(t, T_SAL - .45, T_SAL - .02); L = mz(F(90, 40), F(150, 90), c); R = mz(F(90, 40), F(150, 90), c); lean = 4 + 5 * c; k["squash"] = .11 * c
        if m: k["legIK"] = pasos(d * 1.6, .98)[0]
        e = hop((t - T_PERO - .80) / .55); R = mz(R, F(60, -300, front=1), e); face = "k_sorpresa" if e > .15 else "k_chulo"; hd = [0, 4 * e, -4 * e]
    else:
        x = .18 + 1.16 * u2; y = .02 + .50 * 4 * u2 * (1 - u2) * (1 - .1 * u2); a = hop(u2); q = ss(T_SAL + .30, T_ACA - .05, t); face = "k_contento" if u2 < .45 else "k_sorpresa"; f_ = math.sin(t * 26) * q * (u2 < 1); L = mz(F(170, -260), F(200, -330 + 120 * f_), q); R = mz(F(170, -300), F(200, -330 - 120 * f_), q); lean = 9 * a - 8 * q; mi = (.2, -.5)
        if u2 < 1: k["legIK"] = dict(hip=[0, 0], L=[-150 * a, -20 - 40 * a], R=[150 * a, -60 * a], rotL=24 * a, rotR=-14 * a, kneeOut=.3); k["air"] = y - .02
        else:
            y = .0; z = t - T_ACA; c = ss(.45, .75, z); L = mz(L, F(130, 60), c); R = mz(R, F(130, 60), c); face = "k_sorpresa" if z < .5 else "k_triste"; k.update(noCast=1, noShadow=1, zBias=.02); k["squash"] = .12 * hop(z / .3); lean = 0; mi = (0, -.3); hd = [0, 6 * c, 3 * math.sin(z * 26) * c]
    z = t - T_ACA; ZC = .55
    if z >= 0:   # acaba DENTRO: se hunde hasta el pecho, el sueste se queda flotando y sale escurriendo
        sa = ss(.55, 1.02, z); x = 1.34 + .52 * sa; ZC = .55 + .10 * sa; y = -.40 * eo(z / .10) - .05 * golpe(t, T_ACA + .1, 6, 16) + .37 * sa; w = ss(.12, .26, z); q = 1 - ss(.50, .68, z); L = mz(F(200, -330, front=1), F(175, -215 + 25 * math.sin(t * 20), front=1), w); R = mz(F(200, -330, front=1), F(175, -215 - 25 * math.sin(t * 20), front=1), w); L = mz(F(110, 20), L, q); R = mz(F(110, 20), R, q); face = "k_sorpresa" if z < .60 else "k_triste"; k = dict(noCast=1, noShadow=1, zBias=.02, legIK=pasos((x - 1.34) * 2.2, .98)[0] if sa > 0 else None); lean = -4 * w * q + 7 * sa * (1 - sa) * 2; mi = (0, .5 * q - .3 * sa); hd = [0, -6 * w * q + 6 * sa, 5 * math.sin(z * 24) * sa]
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
A11 = [-.28, suelo98(0, 1), -.08]; R11 = dict(bu=([.46, 0, -2.45], T_COR + .06, 5.25), sg=([1.10, 0, -2.25], T_COR, 4.55), bv=([1.72, 0, -2.05], T_COR - .06, 5.95))
HS, LS = (-.52, .52, -108, -12), (-.40, .80, -46, -3)
SAL = T_PAL + .40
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
    if t < T_EQ + .2:
        if t < SAL:
            v = tiro(t, [C2 + .30, T_PAL], LS, (-.42, 1.02, -22, 4), HS, .42, .09, .40); tr = visto(t, C2 + .32, T_TIE + .35) or t > T_PAL + .02; m = hop((t - T_COR - .15) / .75); by = .02 * k * abs(math.sin(t * 40))
            conpala(s, "al", [A11[0], A11[1] + by, A11[2]], "k_chulo", "L", v, tr, None, 0, 11, (.7 * m - .3 * (1 - m), .1 - .5 * hop((t - T_PAL + .1) / .5)), head=[4 * m, 3 * hop((t - T_PAL) / .4), 3 * m])
            s.ob += vuelan(t, T_PAL + .01, [A11[0] - .7, -2.0, .25], [-.4, 1.8, .4], 9, 88, .6, 1.0, -2.15, vida=.8)
        else:
            f, d, mov = corre11(t, A11, SAL, 3.95, 2.6); u = ss(SAL, SAL + .25, t); lado = "R"; vv = mix((-.40, .92, -52, -4), (.20, 1.0, -28, 3), u)
            if mov and t < T_CRA: conpala(s, "al", f, "k_chulo", "L", mix(LS, (-.30, .92, -24, 3), u), 0, F(60, 80 + 60 * math.sin(d * 5)), u, 11, (.6, 0), legIK=pasos(d * 1.2, 1.28)[0])
            else: asoma = ss(T_CRA + .15, T_CRA + .4, t); conpala(s, "al", [3.95, suelo98(3.95, 1), .05], "k_orgullo" if t > T_CLA else "k_chulo", "L", (-.40, .84 + .08 * hop((t - T_CUL - .1) / .35) + .06 * hop((t - T_CLA - .5) / .3), -6, 0), 0, mz(F(50, 120), M("al", .34, 1.45, "R", front=1), ss(T_CLA + 1.0, T_CLA + 1.25, t) * (1 - ss(T_CUL - .1, T_CUL + .1, t))), 1, 11, (-.6, -.1), head=[0, 5 * hop((t - T_CUL - .1) / .4) + 4 * hop((t - T_CLA - .5) / .35), 6 * ss(T_CLA + 1.0, T_CLA + 1.25, t) - 12 * ss(T_CUL + .5, T_CUL + .75, t)])
    for who, (A, a, xf) in R11.items():
        A = [A[0], suelo98(0, 1) - .10, A[2]]
        if t > T_EQ + .2: continue
        if t < a:
            sus = ss(T_TIE + .02, T_TIE + .20, t); j = hop((t - T_TIE - .03 * len(who) - A[0] * .04) / .26); by = .02 * k * abs(math.sin(t * 44 + A[0])); s.ch.append(PH(who, [A[0], A[1] + by + .09 * j, A[2]], ("k_miedo" if who != "sg" else "k_sorpresa") if sus > .4 else "k_chulo", mz(F(70, 60), F(140, -250 + 16 * math.sin(t * 33), front=1), sus), mz(F(70, 60), F(140, -250 - 16 * math.sin(t * 33), front=1), sus), 11, (-.4, .1) if sus < .5 else (-.1, .8), lean=2 * math.sin(t * 37) * sus * .5, head=[0, -4 * sus, 0]))
        else:
            f, d, mov = corre11(t, A, a, xf)
            if mov: camina(s, who, f, d * .9, "k_miedo" if who != "sg" else "k_sorpresa", 1, 11)
            else: c = t > T_CRA; j = hop((t - T_CRA - .05) / .3); s.ch.append(PH(who, [f[0], f[1] + .12 * j, f[2]], "k_sorpresa" if c else "k_miedo", F(150, -330, front=1) if c else F(120, -200, front=1), F(150, -330, front=1) if c else F(120, -200, front=1), 11, (-.6, .1), lean=-5, head=[0, 5 * hop((t - T_CLA - .16) / .3) + 4 * hop((t - T_CUL - .2) / .35), (9 * ss(T_CLA + 1.2, T_CLA + 1.4, t) - 16 * ss(T_CUL + .3, T_CUL + .5, t)) * (-1 if who == "bu" else 1)]))
for a in (T_TIE + .05, T_TIE + .45, T_TIE + .9, T_PAL): GOLPES.append(dict(quien="al_11", t=round(a, 3), tipo="casco", fuerza=.55))
# ------------------------------------------------ 12-13 · asoma, se queda en equilibrio y cae
def caida(t, s):
    if t < T_L: return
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
AS = [("al", T_CUL + .36, .16, 2.72, .08, .60), ("sg", T_CUL + .76, 4.4, 3.10, -.28, 0), ("bv", T_CUL + 1.12, 4.6, 2.70, -.60, 0), ("bu", T_CUL + 1.45, 4.8, 3.05, -1.10, 0)]
def asoman(t, s):
    if not visto(t, T_CUL + .3, T_PUE + .80): return
    for who, a, x0, x1, z1, _ in AS:
        x0 = 4.4; q = ss(a, a + .50, t)
        if q <= 0 or who == "sg" and t >= T_PUE - .15: continue
        iq = ss(T_RE + .42, T_RE + 1.05, t) if who == "al" else 0   # él se va el primero, tan tranquilo
        if iq >= 1: continue
        x = x0 + (x1 - x0) * q - 2.0 * iq; z = .05 + (z1 - .05) * ss(.35, 1, q) + .34 * iq; f = [x, suelo98(x, 1) - .10 * (1 - ss(3.0, 3.6, x)), z]; tt = t - a; m1 = ss(T_RE + .30, T_RE + .48, t); m2 = ss(T_RE + .72, T_RE + .90, t); j = hop((t - a - .52) / .30); k = {}
        lado = {"al": 1, "sg": -1, "bv": 1, "bu": 1}[who]; mira = (-.45 * (1 - m1) + .8 * lado * m1 * (1 - m2) - .8 * lado * m2 * (who in ("sg", "bv")) + .75 * m2 * (who == "bu"), .25 * (1 - m1)); hd = [5 * (mira[0] > 0) * m1 - 3 * (mira[0] < 0) * m1, 5 * j - 2, 7 * m1 * lado * (1 - 2 * m2) if who != "al" else 4 * m1]
        if 0 < q < 1 or 0 < iq < 1: k["legIK"] = pasos((x0 - x) * 1.3, HH[who])[0]
        if who == "al": conpala(s, "al", f, "k_orgullo" if t < T_RE + .3 else "k_chulo", "R", (.40, .82 + .05 * j, 4, 2), 0, mz(F(40, 150), M("al", -.34, 1.02, "L", front=1), ss(a + .5, a + .75, t)), 1, 13, mira, head=hd, squash=.05 * j, **k)
        else:
            e = m2 * hop((t - T_RE - .74) / .75); L = mz(F(120, -200, front=1), F(70, 60), ss(a + .45, a + .75, t)); R = mz(F(120, -200, front=1), F(70, 60), ss(a + .45, a + .75, t)); L = mz(L, F(150, -90, front=1), e); R = mz(R, F(150, -90, front=1), e)
            s.ch.append(PH(who, f, {"sg": "k_sorpresa", "bv": "k_miedo", "bu": "k_sorpresa"}[who] if t < T_RE + .85 else {"sg": "k_preocupado", "bv": "k_sorpresa", "bu": "k_preocupado"}[who], L, R, 13, mira, head=hd, squash=.05 * j + .04 * e, lean=-4 * (1 - m1), **k))
# ------------------------------------------------ 14 · el sargento sube, resbala, se coloca la gorra… toc, toc, toc
TS = [T_PUE + .44, T_PUE + .76, T_PUE + .95, T_PUE + 1.12, T_ACE + .98, T_ACE + 1.18]   # manos arriba · tirón · resbala · otra vez · encima del borde · en el tablón
PIE = [.70, .30, -.52]
def remate(t, s):
    if t < T_PUE - .15: return
    s.pos["puente"] = [.64, .165, .25]; s.rot["puente"] = [.133, 0, 0]; s.sc["puente"] = [.9, 1, .58]; s.hide += ["atr_sacos"]
    x = keys([(T_PUE - .15, 3.10), (TS[0] + .12, .06), (TS[4] - .05, .06), (TS[5] + .10, PIE[0])], t); y = keys([(TS[0], -2.10), (TS[1], -.92), (TS[2] - .04, -.84), (TS[2] + .10, -1.36), (TS[3], -1.36), (TS[4], .12), (TS[5] + .10, PIE[1])], t); z = keys([(T_PUE - .15, -.28), (TS[0], -.10), (TS[4], -.10), (TS[5] + .10, PIE[2])], t); f = [x, y, z]
    sube = 1 - ss(TS[4] - .16, TS[4] + .04, t); gor = ss(TS[5] + .10, TS[5] + .28, t) * (1 - ss(TS[5] + .52, TS[5] + .70, t)); lle = ss(TOC[0] - .42, TOC[0] - .14, t); pu = ss(TOC[2] + .10, TOC[2] + .28, t); re = hop((t - TS[2] + .04) / .26)
    e = max(ss(a - .15, a - .06, t) * (1 - ss(a - .06, a, t)) for a in TOC) if t < TOC[2] + .05 else 0; ir = 0 if t < TOC[2] else 1
    H = TK([-.06 + .10 * e, 3.36 + .26 * e, -.04 + .05 * e], t); H[2] += .05
    lean = 5 * math.sin((t - TS[0]) * 11) * sube * (1 - re) + 12 * re - 6 * lle * (1 - pu) - 2 * e + 5 * pu; P1_ = [f[0] - .27, -.12 + .03 * math.sin(t * 13), f[2]]; P2_ = [f[0] + .27, -.12 - .03 * math.sin(t * 13), f[2]]
    if t < TS[0] + .06: camina(s, "sg", [x, y, z], (3.10 - x) * .7, "k_preocupado", -1, 14, lean=-6)
    else:
        L = mz(F(60, 70), MP("sg", f, P1_, "L", lean, front=1), sube); R = mz(F(60, 70), MP("sg", f, P2_, "R", lean, front=1), sube); g = .03 * math.sin(t * 26) * gor; L = mz(L, M("sg", -.27, 1.50 + g, "L", lean, front=1), gor); R = mz(R, M("sg", .27, 1.50 - g, "R", lean, front=1), gor)
        q = lle * (1 - pu); L = mz(L, MP("sg", f, H, "L", lean, front=1), q); R = mz(R, M("sg", .34, .82, "R", lean, front=1), max(q, 0)); g = hop((t - T_PUES - .55) / .6); R = mz(R, F(120, -60 - 60 * g, front=1), pu); L = mz(L, F(90, 60), pu)
        k = dict(legIK=patas(math.sin(t * 15) * sube, 1.2)) if sube > .05 else dict(legIK=pasos((TS[4] - t) * 1.6, 1.4)[0]) if t < TS[5] + .10 else {}
        s.ch.append(PH("sg", f, "k_esfuerzo" if t < TS[2] or TS[2] + .20 < t < TS[5] + .05 else "k_sorpresa" if t < TS[5] else "k_chulo" if t < TOC[0] - .4 or t > T_PUES - .1 else "k_preocupado", L, R, 14, (-.6, .5) if t < TOC[2] + .1 else (.7, -.25) if t < T_FIN + .1 else (.05, 0), lean=lean, head=[-3 * q, 5 * e + 2 * q - 3 * g * pu - 6 * sube * (1 - re), -5 * q + 5 * pu - 8 * re], talk=habla(t, T_PUES, T_FIN), squash=.05 * hop((t - TS[5] - .08) / .22), **k))
        polvo(s, t, TS[2] + .06, [f[0], -.08, .5], 9, .07, 97, .8); s.ob += vuelan(t, TS[2], [.06, -.05, .35], [0, 1.2, .8], 9, 98, .5, 1.2, .02, vida=.8, bota=.2)
    for a in TOC:
        sacude(s, t, a, 5, 6, .18); P = TK([.03, 3.36, -.02], t)
        for j in range(5):
            y = t - a
            if 0 <= y < .22: an = 1.0 + j * .52; r = .15 + 1.4 * y; s.ob.append(dict(k="chispa8", p=r3([P[0] + math.cos(an) * r * 1.2, P[1] + math.sin(an) * r * .8, P[2] + .15]), s=round(.13 * (1 - y / .22) + .03, 3), o=1))
    # el albañil lo espera arriba, apoyado en la pala; sonríe el último
    x = keys([(T_PUE + .02, 1.75), (T_PUE + .62, 1.34)], t); yq = ss(T_PUE + .02, T_PUE + .55, t); o = ss(T_PUES + .30, T_PUES + .55, t); an = t < T_PUE + .62; f = [x, -2.9 + 2.92 * yq + .10 * hop(yq), .30]; w = hop((t - T_ACE - .85) / .6)
    if t < T_PUE + .02: pass
    elif an: conpala(s, "al", f, "k_chulo", "R", (.36, .84, 4, -3), 0, F(60, 80), 1, 14, (-.6, -.1), legIK=pasos(yq * 1.5, 1.28)[0])
    else: conpala(s, "al", f, "k_chulo" if o < .5 else "k_contento", "R", (.36, .80 + .03 * hop((t - T_FIN - .05) / .35), 3, -2 * o), 0, mz(F(40, 150), M("al", -.32, 1.02, "L", front=1), max(w, o)), 1, 14, (-.6, .35 if t > TS[4] else -.2) if o < .5 else (-.35, .25), head=[-2, 3 * max(hop((t - a) / .22) for a in TOC) - 3 * o + 4 * re, -4 + 5 * o])
    # los otros dos asoman la cabeza por el borde y se agachan a cada golpe
    for who, x, a in (("bv", -.56, T_PUE + .75), ("bu", -1.10, T_PUE + 1.0)):
        q = eo((t - a) / .3); ag = max(hop((t - b - .03) / .24) for b in TOC); s.ch.append(PH(who, [x, -2.1 + 1.02 * q - .16 * ag, -.05 + .1 * (who == "bu")], "k_miedo" if t < T_PUES + .2 else "k_contento", F(150, -260, front=1), F(150, -260, front=1), 14, (.5, .5) if t < T_PUES else (.8, .1), head=[2, 6 * ag, -3], lean=-2))
GOLPES += [dict(quien="sg_14", t=round(TS[2] + .02, 3), tipo="casco", fuerza=1.0)]
