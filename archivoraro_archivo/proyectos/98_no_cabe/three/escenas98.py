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
A0, A1 = [-.63, YL, 1.35], [-.12, YL, 1.35]; TG = [-.03, T_PAR, T_TRI]; GX_ = [1.0, YL, 1.35]
ZAR = [(T_ES + .02, 1), (T_ES + .26, -1), (T_ES + .54, .7), (T_NOS + .05, 1), (T_NOS + .30, -.8), (T_TU + .10, 1), (T_TU + .34, -.9), (T_TU + .60, .6)]
def zaran(t): return sum(g * hop((t - a) / .27) for a, g in ZAR)
def cae(t, t0, d): u = lin(t0, t0 + d, t) ** 2; return u + .06 * abs(golpe(t, t0 + d, 9, 20)) * (-1 if t > t0 + d else 0)
def derriba(t, s):
    if t > T_R + .42: return
    s.hide += ["sf3"] + (["sf4"] if t >= T_TRI else [])
    # --- paneles que caen hacia él, sacos que ruedan, la tabla del primer golpe ---
    u = lin(-.62, .24, t) ** 1.35; b = abs(golpe(t, .24, 9, 20)) * .10; s.pos["pf3"] = mix([.02, -1.57, -.40], [.42, -1.44, -.15], u); s.rot["pf3"] = [mix([0], [1.50], u)[0] - b, .08 * u, -.12 * u]
    a = T_PAR + .05; u = lin(a, a + .46, t) ** 2; b = abs(golpe(t, a + .46, 9, 20)) * .10; s.pos["pf4"] = mix([1, -1.57, -.40], [1.42, -1.40, -.22], u); s.rot["pf4"] = [.06 * hop((t - T_PAR) / .12) + 1.48 * u - b, -.10 * u, .10 * u]
    saco(s, t, -.22, .70, [.95, .55, .05], [-.35, -1.44, 1.05], .16, [.5, .3, -1.0], [1.55, .1, .95], "tabla3")
    saco(s, t, -.22, .62, [.10, .45, -.55], [.62, -1.35, .75], .1, [0, .2, 0], [2.1, .7, 0]); saco(s, t, -.08, .70, [.35, .30, -.6], [-.30, -1.36, .35], .1, [0, .1, 0], [-1.9, .3, .1])
    if t >= T_TRI:
        for j, (x, y, B, r) in enumerate([(.75, .12, [.70, -1.34, .55], [2.2, .3, 0]), (1.25, .12, [2.05, -1.35, .55], [1.9, -.4, 0]), (.95, .31, [1.22, -1.16, .30], [2.6, .8, 0]), (1.45, .31, [1.95, -1.35, .10], [3.2, .2, 0]), (.75, .50, [1.95, -1.35, 1.15], [4.2, -.5, 0]), (1.25, .50, [1.62, -1.17, .45], [3.6, .5, 0])]): saco(s, t, T_TRI + .02 + .03 * j, .50 + .03 * j, [x, y, -.74], B, .22 + .05 * (j % 3), [0, 0, 0], r)
    for a, P, n in ((.0, [.3, -.1, -.2], 9), (T_PAR, [1.0, -.4, -.3], 11), (T_TRI, [1.0, .35, -.6], 9)): s.ob += vuelan(t, a, P, [.1, 2.2, 1.3], n, 7, .55, 1.6, D0 + .05, vida=1.1, bota=.25)
    for a, P in ((.30, [.4, -1.45, .55]), (T_PAR + .51, [1.35, -1.45, .5]), (T_TRI + .55, [1.1, -1.2, .7])): polvo(s, t, a, P, 12, .11, 61, 1.2); sacude(s, t, a, 5, 9, .35)
    for a in TG[1:]: sacude(s, t, a, 9, 7, .3)
    # --- el albañil ---
    if t < T_P + 1.0:
        x = keys([(.40, 0), (.92, 1)], t); f = mix(A0, A1, x); m = 0 < x < 1; k = {}; hd = None; tk = None; otra = None; so = 0; face = "k_chulo"; mi = (.5, .1); tr = 0
        if m: k["legIK"] = pasos((f[0] - A0[0]) * 1.3, 1.28)[0]
        v = tiro(t, TG, (.44, .92, 24, 2), (.43, 1.16, -14, -10), (.45, .90, 66, 13))
        if t < 0.12: v = mix((.44, .90, 58, 9), (.45, .90, 66, 13), ss(0, .1, t))
        if t > T_TRI + .3:   # planta la pala y saluda al tanque, tan ancho
            q = ss(T_TRI + .34, T_TRI + .66, t); v = mix(v, (.46, .76, 5, 0), q); w = ss(T_TAN - .25, T_TAN + .02, t); otra = mz(F(40, 150), M("al", -.40 + .10 * math.sin(t * 13), 1.18, "L", front=1), w); so = q; mi = (.35, .5 * w + .1); hd = [2 * w, -4 * w, 4 * w * math.sin(t * 6)]
        if t > T_SG:   # le llega el sargento: lo levanta del cuello y lo zarandea
            z = zaran(t); lv = eo((t - T_AG - .03) / .18) * (1 - ss(T_SU, T_SU + .16, t)); w = ss(T_AG - .35, T_AG, t); otra = mz(otra, F(70, 40 + 50 * math.sin(t * 6) * lv), w); v = [.46 - .08 * w, .72, 5 - 9 * w + 12 * z * lv, 11 * z * lv - 4 * lv]; f = [f[0] + .13 * z * lv - .22 * ss(T_SU + .02, T_SU + .40, t), f[1] + .13 * lv, f[2]]; mi = (.75, .15 + .1 * lv); hd = [3 * lv, 0, -9 * z * lv]
            if lv > .05: k["legIK"] = patas(math.sin((t - T_AG) * 6.2) * lv, 1.2); k["air"] = .13 * lv
            f[1] -= 0; c = hop((t - T_SU - .14) / .26); k["squash"] = .07 * c
        if t > T0[2] - .2:   # mide el hueco con la pala atravesada y señala el tanque
            face = "k_contento" if t > T_ASI - .05 else "k_chulo"; q = ss(T0[2] + .35, T0[2] + .75, t); g = ss(T_CABE - .22, T_CABE + .02, t); w = hop((t - T_ASI + .05) / .30) + hop((t - T_ASI - .35) / .30)
            v = mix([.46, .76, 5, 0], [.28 + .05 * w, .74 + .03 * w, 90, 2], q); v[3] += 3 * g; so = max(1 - q, g); otra = mz(F(40, 150), M("al", -.40, 1.40 + .03 * hop((t - T_CABE) / .2), "L", v[3], front=1), g); tk = habla(t, T_ASI, ult(2)); mi = (.5, .3 + .5 * g); hd = [3 * q, 3 * w - 6 * g, 6 * q * math.sin((t - T_NOCA) * 9) * ss(T_NOCA - .1, T_NOCA, t) + 5 * g]
        conpala(s, "al", f, face, "R", v, tr, otra, so, 1, mi, head=hd, talk=tk, **k)
    # --- el sargento ---
    if T_SG < t < T_P + 1.0:
        x = keys([(T_SG, 3.6), (T_AG - .06, GX_[0])], t); f = [x, YL, GX_[2]]
        if t < T_AG - .06: camina(s, "sg", f, 3.6 - x, "k_rabia", -1)
        else:
            al = s.ch[-1]; z = zaran(t); tira = eo((t - T_AG + .06) / .12); u = ss(T_SU, T_SU + .14, t); b = ss(T_SU + .10, T_SU + .55, t); lean = -9 + 5 * z + 7 * u; f = mix([f[0] + .09 * z, YL, f[2]], [.76, YL, .10], b)
            cu = HP(al["foot"], .10, .80, al["lean"]); L = mz(F(150, -200, front=1), MP("sg", f, cu, "L", lean, front=1), tira); w = sum(hop((t - a) / .30) for a in (T_ES, T_ES + .45, T_NOS)); R = F(190 + 40 * w, -190 - 190 * w, front=1)
            q = ss(T_NOS - .10, T_NOS + .10, t) * (1 - ss(T_TU - .12, T_TU, t)); R = mz(R, M("sg", .22, 1.52, "R", lean, front=1), q); p = ss(T_TU - .10, T_TU + .06, t) * (1 - u); R = mz(R, M("sg", -.28, .80 + .08 * hop((t - T_TU - .2) / .3), "R", lean, front=1), p)
            hands = ss(T_SU + .25, T_SU + .60, t) * (1 - ss(T_ASI + .1, T_ASI + .4, t)); L = mz(L, F(70, 60), u); R = mz(R, F(70, 60), u); L = mz(L, F(150, -330, front=1), hands); R = mz(R, F(150, -330, front=1), hands); sh = ss(T_NOCA, T_NOCA + .3, t); L = mz(L, F(190, -40), sh); R = mz(R, F(190, -40), sh)
            s.ch.append(PH("sg", f, "k_rabia" if t < T_SU + .2 else "k_sorpresa", L, R, 1, (-.7, -.05) if t < T_CABE else (-.2, .7), lean=lean, head=[-4 * w * (1 - u), 5 * w * (1 - u) - 3, -4 + 6 * q], talk=habla(t, T_ES, T_SU), legIK=pasos((f[2] - 1.35) * 1.2, 1.4)[0] if 0 < b < 1 else None, squash=.05 * hop((t - T_SU) / .2)))
            polvo(s, t, T_AG - .06, [GX_[0], YL, GX_[2]], 9, .08, 62)
GOLPES += [dict(quien="al_1", t=round(T_AG + .03, 3), tipo="casco", fuerza=.8), dict(quien="al_1", t=round(T_ES + .05, 3), tipo="casco", fuerza=.5), dict(quien="al_1", t=round(T_TU + .13, 3), tipo="casco", fuerza=.6), dict(quien="al_1", t=round(T_SU + .16, 3), tipo="casco", fuerza=.6)]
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
def pie(w): return [.35, suelo98(0, w) - .10 * ss(0, .25, w), max(-3.0, min(.30, zF(0, w) + 1.0))]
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
            q = ss(T_FAR - .35, T_FAR - .05, t) * (1 - ss(T_FAR + .15, T_FAR + .40, t)); f = mix(f, [-.45, f[1], .28], 1 - ss(T_FAR + .2, T_CAVA - .28, t)); v = [.42, .78, 6, 4 * q]; so = 1; otra = mz(F(40, 150), M("al", -.30, .10, "L", v[3], front=1), q); k["squash"] = .12 * q; mi = (-.4, -.6 * q); hd = [-3 * q, 7 * q, 0]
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
B7 = dict(al=[-.60, suelo98(0, 1), -.15], bv=[.13, suelo98(0, 1), .35], bu=[.90, suelo98(0, 1), -.05])
def burla(t, s):
    if not visto(t, T_B + .02, T_VT + .75): return
    u = ss(T_B + .02, T_B + .85, t); f = mix(FC, B7["al"], u); w = ss(T_ALB, T_ALB + .2, t); g = ss(T_VEN + .1, T_VEN + .35, t); en = hop((t - T_VEN - .2) / .4)
    conpala(s, "al", f, "k_chulo", "L", [-.40, .80, -3, 0], 0, mz(F(60, 120), M("al", .36, 1.0 + .05 * en, "R", front=1), g), 1, 6, (.5, .0) if t < T_2 + .6 or t > T_VEN else (0, .05), head=[0, -3 * en + 4 * hop((t - T_ALB - .15) / .35), -5 * g + 5 * ss(T_ALB + .1, T_ALB + .3, t) - 6 * ss(T_2 + .55, T_2 + .75, t)], legIK=pasos((f[2] + f[0]) * 1.2, 1.28)[0] if 0 < u < 1 else None)
    for who, a, x0, d in (("bv", T_B + .10, 4.3, 1.05), ("bu", T_B + .25, 5.0, 1.15)):
        q = lin(a, a + d, t); q = q * (2 - q) * .5 + q * .5; e = B7[who]; x = x0 + (e[0] - x0) * q; y = suelo98(x, 1) if x > 2.6 else e[1]; f = [x, y, e[2] * ss(0, .6, q)]
        if who == "bv":
            sube = ss(T_2 - .10, T_2 + .22, t); as_ = hop((t - T_VEN) / .45); la = math.sin(t * 17) * ss(T_VEN + .45, T_VEN + .6, t); lean = -3 + 4 * as_ + 1.5 * la; dy = .30 + .53 * sube + .02 * la; o = dict(oR=dict(k="marco98", s=1.48, r=round(-lean, 1)))
            L = M("bv", -.40, dy, "L", lean, front=1); R = M("bv", .40, dy, "R", lean, front=1); face = "k_contento" if t < T_VEN + .4 else "k_carcajada"
            if q < 1: camina(s, "bv", f, x0 - x, face, -1, 7, L=L, R=R, lean=lean, prisa=0, **o)
            else: s.ch.append(PH("bv", f, face, L, R, 7, (-.5 + .5 * as_, .1), lean=lean, head=[0, -3 * as_, 6 * as_], talk=habla(t, T_2, T_VEN + .45), **o))
        elif q < 1: camina(s, "bu", f, x0 - x, "k_contento", -1, 7, prisa=0)
        else:
            r = ss(T_ALB - .05, T_ALB + .15, t); p = r * (1 - ss(T_2 + .3, T_2 + .6, t)); la = math.sin(t * 19) * r; lean = -5 * p + 4 * (1 - p) * r + 1.6 * la; s.ch.append(PH("bu", f, "k_carcajada" if r > .5 else "k_contento", mz(F(60, 60), M("bu", -.52, .98, "L", lean, front=1), p), mz(F(60, 60), F(-60, 10 + 40 * la, front=1), r), 7, (-.6, .1), lean=lean, head=[0, -5 * r + 2 * la, 3 * la], squash=.02 * la + .02))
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
    s.ch.append(PH("nc", [X2 + x, y, .55], face, L, R, 1, mi, lean=lean, head=hd, **k))
    polvo(s, t, T_ZA, [X2 - .97, .02, .6], 8, .06, 68, .7, dict(col="#e8f4f8", som="#a9cede", ink=0)); z = t - T_ACA
    if z >= 0:
        h = eo(z / .13) * (1 - .93 * ss(.18, .62, z)); a = .55 + .75 * eo(z / .5); s.pos["salpica"] = [X2 + 1.35, .02, .55]; s.sc["salpica"] = [round(1.1 * a, 3), round(max(.03, 1.05 * h), 3), round(1.1 * a, 3)]; b = []
        for j in range(18): an = (-.95 + 1.9 * (j % 9) / 8) + (pi if j > 8 else 0); vy = 2.6 + 1.8 * H(j, 6); yy = .1 + vy * z - 4.9 * z * z; q = .42 + (.8 + 1.1 * H(j, 7)) * z; yy > 0 and b.append(r3([X2 + 1.35 + math.cos(an) * q, yy, .6 + abs(math.sin(an)) * q * .5, .022 + .03 * H(j, 8), math.cos(an) * 1.2, vy - 9.8 * z]))
        s.fx.append(dict(t="agua", b=b)); sacude(s, t, T_ACA, 6, 12, .35)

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
    if t < T_EQ + .2 or t > T_CRA + .15 and t < T_RE + .45:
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
        if T_EQ + .2 < t < T_CRA + .15 or t > T_RE + .45: continue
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
# ------------------------------------------------ 14 · toc, toc, toc
def remate(t, s):
    if t < T_RE + .45: return
    s.pos["puente"] = [.42, .46, -.32]; s.rot["puente"] = [.36, 0, 0]; s.hide += ["atr_sacos"]; py = lambda z: .53 - .376 * (z + .32) if z < 1.05 else .02
    x = keys([(T_RE + .3, -2.7), (T_ACE + .05, .30), (T_LLA + .30, .66)], t); z = keys([(T_RE + .3, 1.55), (T_ACE - .1, 1.40), (T_ACE + .25, 1.10), (T_LLA + .55, -1.16)], t); f = [x, max(.02, py(z)) if x > .1 else .02, z]; d = (x + 2.7) + (1.55 - z); an = t < T_LLA + .55; lle = ss(T_LLA + .45, T_LLA + .75, t); pu = ss(T_PUES - .25, T_PUES, t)
    if an: camina(s, "sg", f, d * .9, "k_preocupado" if t < T_LLA else "k_chulo", 1, 14, (.5, .1) if t < T_LLA else (-.4, 0), prisa=0)
    else:
        e = max(ss(a - .13, a - .05, t) * (1 - ss(a - .05, a, t)) for a in TOC); lean = -5 * lle - 2 * e + 6 * pu; q = lle * (1 - pu); L = mz(F(60, 60), M("sg", -.60 + .05 * e, 1.02 + .26 * e, "L", lean, front=1), q); L = mz(L, F(60, 120), pu); g = hop((t - T_PUES - .75) / .5); R = mz(F(60, 120), M("sg", .40, 1.16 + .08 * g, "R", lean, front=1), pu); s.ch.append(PH("sg", f, "k_chulo" if t < T_FIN + .12 else "k_guino", L, R, 14, (-.6, -.1) if t < T_PUES - .2 else (.45, -.35) if t < T_FIN + .1 else (.05, 0), lean=lean, head=[-3 * q, 4 * e + 2 * q - 3 * g, -4 * q + 6 * pu], talk=habla(t, T_PUES, T_FIN)))
    o = ss(T_PUES + .25, T_PUES + .5, t); g = hop((t - T_FIN - .05) / .35); w = hop((t - T_ACE) / .7); conpala(s, "al", [1.36, .02, .98], "k_chulo" if t < T_PUES + .3 else "k_orgullo", "R", (.34, .80 + .03 * g, 3, 0), 0, mz(F(40, 150), M("al", -.30, 1.05, "L", front=1), w), 1, 14, (0, .05) if T_LLA + .75 < t < T_NUD - .1 or t > T_PUES + .3 else (-.6, .25), head=[-2 * (1 - o) + 5 * visto(t, T_LLA + .75, T_NUD - .1) * ss(T_LLA + .75, T_LLA + .95, t) * (1 - ss(T_NUD - .3, T_NUD - .1, t)), 3 * max(hop((t - a) / .22) for a in TOC) - 4 * o, -4 * (1 - o) + 3 * o])
