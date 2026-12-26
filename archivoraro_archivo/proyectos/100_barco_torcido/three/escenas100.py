# escenas100.py — lo que pasa en cada sitio (lo carga video100.py). Cada función añade a s: ch, fx, bg, ob, hide, rot, sc, pos, ex.
AGUA_ = dict(t="agua", col="#a9dde0")
def act(K, t):   # actuación por posturas clave [(instante, valores, llegada)]: s suave · g golpe (acelera) · d frena · o se pasa y se asienta
    if t <= K[0][0]: return list(K[0][1])
    for (a, x, *_), (b, y, *e) in zip(K, K[1:]):
        if t < b: u = lin(a, b, t); e = (e or ["s"])[0]; return mix(x, y, u ** 1.7 if e == "g" else eo(u, 2.4) if e == "d" else back(u, 1.7) if e == "o" else u * u * (3 - 2 * u))
    return list(K[-1][1])
bk = lambda a, b, t, k=1.7: back(lin(a, b, t), k)
def cu(q): return dict(lean=q[0], cad=[q[1], q[2]], head=[q[3], q[4], q[5]])      # postura del cuerpo: inclinación, cadera (x, y), cabeza (x, y, giro)
def media(t, a, d=.30, haciatras=1):   # media vuelta: el cuerpo se estrecha y pasa de frente a espaldas justo en lo más estrecho
    u = lin(a, a + d, t); n = (u >= .5) if haciatras else (u < .5); return dict(nuca=1 if n else None, sx=round(1 - .38 * math.sin(pi * u) ** 1.5, 3) if 0 < u < 1 else None)
def go(K, t): return keys(K, t)
def andar(d, amp, h): return pasos(d, h, .50 * amp, 55)      # de lado, sin cruzar nunca las piernas en X
def and_(t, K, who, prisa=1, ab=1.0):   # piernas al andar según la x de verdad; quieto → None
    v = abs(keys(K, t + .02) - keys(K, t - .02)) / .04
    if v < .12: return None, 0
    x = keys(K, t); lg, br = (andar(x, 1.0, HH[who]) if prisa else pasos(x * 1.1, HH[who])); return lg, br
def chof(s, t, t0, P, r=.8, alto=1.3, d=.55, bg=0, **k):   # manotazo de agua
    y = t - t0
    if 0 <= y < d: (s.bg if bg else s.fx).append(dict(t="salpica", p=r3(P), r=r, u=round(.12 + .88 * y / d, 3), alto=alto, a=round(1 - lin(d * .65, d, y), 2), sem=round(t0 * 7) % 9, **k))
def gotas(s, t, t0, P, V, n, sd, vida=.8, r=.035, disp=1.6, suelo=-9):   # gotas sueltas que vuelan (dibujadas)
    b = []
    for j in range(n):
        y = t - t0 - .06 * H(j, sd + 9)
        if not 0 < y < vida: continue
        v = [V[q] * (.7 + .6 * H(j, sd + q)) + (H(j, sd + 3 + q) - .5) * disp for q in range(3)]; Y = P[1] + v[1] * y - 4.9 * y * y
        if Y < suelo: continue
        b.append([round(P[0] + v[0] * y, 3), round(Y, 3), round(P[2] + v[2] * y, 3), round(r * (.5 + H(j, sd + 6)) * min(1, (vida - y) / .15), 4), round(v[0], 2), round(v[1] - 9.8 * y, 2)])
    if b: s.fx.append(dict(AGUA_, b=b))
def cae(P, V, u, g=9.8): return [P[0] + V[0] * u, P[1] + V[1] * u - g / 2 * u * u, P[2] + V[2] * u]
def desl(t, a, d, x0, x1, reb=.0):   # resbala cuesta abajo: arranca despacio, acelera, choca y rebota un poco
    u = lin(a, a + d, t); x = x0 + (x1 - x0) * u ** 2; y = t - a - d
    return x if y < 0 else x1 - (x1 - x0) * reb * abs(math.sin(min(pi, y * 9))) * math.exp(-y * 6)
# ------------------------------------------------ estado del barco y del enemigo
TIR = [-.16, .40, .96, 1.62, 2.18, 2.72, 3.40, 3.95, 4.55, 5.15, 5.75, 6.35, T_AHO + .02, T_AHO + .62, T_BAL + .1]; GI = [1.25, 1.25, 1.25, 1.3, 1.2, 2.1, 1.3, 1.2, 1.2, 1.2, 1.2, 1.2, 2.0, 1.25, 1.2]
def tirada(u): return eo(u / .36, 1.7) if u > 0 else 0
def rueda(t): return .5 - sum(g * tirada(t - a) for a, g in zip(TIR, GI)) + 1.0 * (ss(T_TU - .16, T_TU + .20, t)) - .9 * ss(T_ENT + .9, T_ENT + 1.3, t)
CAD = [(C2 - .1, 7.5), (T_TOP1 - .18, 8.2), (T_TOP1 + .12, 13.0)]
def canon(t):
    if t < C2 - .2: return 13
    v = 1.0 + 12 * ss(C2 + .05, T_TOP1 + .10, t) ** 1.6; v -= 3.0 * hop((t - T_TOP1 - .12) / .42) + 6.0 * ss(T_TOP1 + .50, T_TOP2 - .22, t) * (1 - lin(T_TOP2 - .20, T_TOP2 + .04, t) ** 2); return v - 1.0 * hop((t - T_TOP2 - .05) / .24)
def retro(t): return sum(A * (lin(0, .05, t - a) - ss(.10, .85, t - a)) for a, A in ((T_RESP + .04, .55), (T_BUM, .75)) if t > a)
def RAY(t): return eo(lin(T_PIN + .14, T_PIN + 1.05, t), 1.25)
def barco(t, s):
    e = s.ex; ho = t < T0[2] + .2 or T0[5] - .55 < t < T0[6] - .25
    e.update(agua=round(agua(t), 4), raya=round(RAY(t), 4), lamp=round(lamp(t), 3), canon=round(canon(t), 3), retro=round(retro(t), 3), chim=1 if t < T_ARR else 0, pared=1 if t > T_PIA + .16 else 0, rueda=round(rueda(t), 4), puerta=round(8 + 62 * ss(E6, E6 + .5, t), 2) if t > E6 else 0, luces=[1.6, 1.15, .9])
    e["humoE"] = round(1 - ss(T_MOT - .12, T_MOT + .10, t), 3); e["humoT"] = round(min(t, T_MOT) + 4 * 0, 3)
    if ho: s.sc["enemigo"] = [.62] * 3; s.pos["enemigo"] = [29.5, 0, -138]
    if t > T_PIA + .16 and t > T_PIA + 1.6: s.pos["piano"] = [-60, 0, 0]
    if t < C2 and t > T0[7] - .1 and t < T_MER - .30: s.hide += ["mesa_en", "te_en", "sombrilla"]
    if t < T0[7]: s.hide += ["merienda"]
    s.hide += ["manga"]
    if t < T0[5]: s.pos["mesa"] = [-60, 0, 0]      # la mesa, fuera hasta que toca que resbalen las cosas
    if not T_NUE + .12 < t < T0[4] - .10 and t < T_V: s.hide += ["bandera"]      # la bandera, entera o fuera de cuadro
    if T_ARR + 1.7 < t < T0[7] + 1.4 and t > T0[7] - .8: s.pos["chimenea"] = Bi([35, -.25 + .08 * math.sin(t * 2), -62]); s.rot["chimenea"] = [1.25, .3, .5 - math.radians(ES)]      # la chimenea sigue flotando por ahí
    if t > T_CAE: e["mesa"] = round(max(.02, eo((t - T_CAE) / .34, 1.6)), 3); e["agujero"] = 1
    if t > T_BUM2: u = t - T_BUM2; e["partido"] = round(21 * eo(u / 1.5, 1.8) + 3 * ss(1.4, 5, u), 2); e["hundeE"] = round(1.2 * ss(.2, 1.4, u) + 2.6 * ss(1, 6, u), 3); s.hide += ["sombrilla", "mesa_r"]; e["humoE"] = 0
# ------------------------------------------------ 1 · la rueda, el chorro, el fogonazo y el cañonazo que cae al lado
FT0 = (-1.60, -.62, -2.05); BO1, BO2 = [19.2, 5.0, -130.5], [22.6, 6.2, -130.5]
def ftrueda(t, s, face="k_esfuerzo", talk=None, mi=None, n=1):   # el fontanero a la rueda: agarra arriba, tira con todo el cuerpo, suelta y vuelve a agarrar
    i = max([j for j, a in enumerate(TIR) if t >= a - .16] or [0]); a, g = TIR[i], min(GI[i], 1.35); u = t - a; q = tirada(u); nx = TIR[i + 1] if i + 1 < len(TIR) else a + 9; v = ss(a + .37, min(nx - .02, a + .56), t); aR = 1.28 - g * q * (1 - v); aL = 3.62 - g * q * (1 - v); sep = .07 * hop(v)
    P = lambda an: [RUE[0] + (RUE[3] + sep) * math.cos(an), RUE[1] + (RUE[3] + sep) * math.sin(an), RUE[2] + .05]
    W_ = 1.35 if GI[i] > 1.6 else 1.0; K = act([(a - .16, (3, -30, 0, -3, 0, -3)), (a - .02, (-4, -48, -10, -5, -5, -5)), (a + .15, (15 * W_, 55, 46 * W_, 6, 12, 7), "g"), (a + .34, (17 * W_, 66, 38 * W_, 8, 8, 9), "d"), (a + .54, (4, -20, 4, -2, 0, -2))], t)
    f = B(*FT0); f = [f[0], f[1] + .10 * hop((t - T_EXP - .03) / .34), f[2]]; pr, pl = P(aR), P(aL); s.ch.append(PH("ft", f, face, MP("ft", f, B(*pl), "L", K[0], front=1), MP("ft", f, B(*pr), "R", K[0], front=1), n, mi, noShadow=1, noCast=1, libre=[[*r3(B(*pl)), .15], [*r3(B(*pr)), .15]], talk=talk, **{**cu(K), "zBias": .10}))
def chorro(t, s):   # sale de la boca de la tubería y cae dentro de la bodega; cada vuelta, más gordo
    g = .10 + .065 * lin(0, 4.2, t) + .03 * sum(math.exp(-((t - a - .2) / .16) ** 2) for a in TIR if a < t + .5); w = agua(t); m = B(*TUB); k = 1 + .25 * lin(0, 4, t); L = [m, [m[0] - .03, m[1] + .10 * k, m[2] + .42], [m[0] - .08, m[1] + .06 * k, m[2] + .85], [m[0] - .15, w + .10, m[2] + 1.28]]
    if w > m[1] + .16 or t > T0[4]: (s.bg if t > T0[4] else s.fx).append(dict(t="salpica", p=r3([m[0], w, m[2] + .35]), r=.42, u=round(.45 + .12 * math.sin(t * 13), 3), alto=.8, sem=int(t * 12) % 7, n=7)); return
    s.fx.append(dict(t="chorro", pts=[r3(p) for p in L], r0=round(g, 3), r1=round(g * 1.45, 3), s=round(t, 3), got=34, esp=1))
def gancho(t, s):
    if t > T0[2] + .30 and not T0[5] - .55 < t < T0[6] + .3: return
    chorro(t, s)
    if t > T0[2] + .30: return
    for a, P, r in ((-.03, BO1, 4.2), (.08, BO2, 3.8), (T_F2, BO2, 4.0), (T_F2 + .10, BO1, 4.0), (5.9, BO1, 3.6)):
        if visto(t, a, a + .24): u = (t - a) / .24; s.bg.append(dict(t="boca", p=P, r=round(r * (1.05 - .45 * u), 2), ang=pi, a=round(1 - .5 * u ** 3, 2), clip=BOQ))
    if visto(t, .42, T_EXP + .02): u = lin(.42, T_EXP, t); s.pos["proyectil"] = [19.2 + (.15 - 19.2) * u, 5.0 - 5.2 * u + 4 * 3.4 * u * (1 - u), -130 + 125 * u]; s.rot["proyectil"] = giroY([-.1, .1 - .5 * u, 1], t * 8); s.sc["proyectil"] = [2.6 - 1.7 * u] * 3
    if visto(t, .5, T_EXP): u = lin(.42, T_EXP, t); s.bg.append(dict(t="vapor92", b=[[19.2 - 19 * v, 5.0 - 5.2 * v + 13.6 * v * (1 - v), -130 + 125 * v, round(.10 + .9 * (1 - v), 2), .5] for v in [u * k / 14 for k in range(1, 14)]], clip=BOQ))
    chof(s, t, T_EXP, [.05, -.35, -4.7], 1.35, 2.4, 1.0, bg=1, clip=BOQ, n=30, leng=9); chof(s, t, T_EXP + .10, [-.50, .02, -2.95], .62, 1.25, .60, n=22)
    gotas(s, t, T_EXP + .06, [-.45, .35, -2.9], [-.4, 1.9, 3.1], 34, 11, 1.0, .05, 2.4); s.ob += vuelan(t, T_EXP + .06, [-.45, .30, -2.9], [-.3, 1.7, 2.6], 7, 12, .8, 2.0, agua(t) - .1, k="gota3", vida=.9)
    if visto(t, T_EXP, T_EXP + .12): s.fx.append(dict(t="flash", a=round(.28 * (1 - (t - T_EXP) / .12), 2)))
    sacude(s, t, T_EXP, 26, 34, .8); sacude(s, t, T_F2 + .02, 5, 5, .3)
    if t < 6.8:   # la bota que flota
        u = lin(1.5, 6.8, t); s.pos["bota_f"] = [.05 - 2.45 * u, agua(t) - .17 + .03 * math.sin(t * 3.1) + .12 * hop((t - T_EXP) / .5), -.62 + .25 * u]; s.rot["bota_f"] = [.12 * math.sin(t * 2.3), .5 + .5 * u, .38 + .16 * math.sin(t * 2.7 + 1)]
    ftrueda(t, s, "k_chulo" if visto(t, .46, T_EXP) or visto(t, T_EXP + .75, 2.55) or T0[1] <= t <= T_AHO + .3 else "k_sorpresa" if visto(t, T_EXP, T_EXP + .75) else "k_esfuerzo", mi=(-.5, .1) if visto(t, T_NOS, T_TU) else (.4, -.1) if t > .5 and t < T_EXP + .3 else None)
# ------------------------------------------------ 2 · el capitán: baja como un bombero, protesta, intenta cerrar y pesca la gorra
def bronca(t, s):
    if not visto(t, T_CAE1 - .42, T0[2] + .30): return
    w = agua(t); u = lin(T_CAE1 - .42, T_CAE1, t); y = 1.55 + (FB - 1.55) * u ** 1.7; z = -2.25 + 1.30 * ss(T_CAE1 - .16, T_CAE1 + .02, t); x = -2.56; HA = T_BAL - .22; HB_ = HA + .46
    K = act([(T_CAE1 - .4, (0, 0, -20, 0, 0, 0)), (T_CAE1, (2, 0, 20, 0, 4, 0)), (T_CAE1 + .10, (12, 20, 175, 0, 22, 8), "g"), (T_CAE1 + .34, (-6, -20, 10, 0, -6, -4), "d"), (T_CAE1 + .60, (6, 30, 40, 3, 4, 5)), (T0[1] + .9, (-7, -35, 20, -3, 0, -4)), (T0[1] + 1.4, (6, 34, 34, 4, 3, 4)), (T_NOS - .12, (-9, -40, 10, -5, -4, -6)), (T_NOS + .12, (13, 50, 46, 7, 6, 7), "o"), (T_TU - .24, (4, 10, 20, 2, 0, 2)), (T_TU - .10, (17, 40, 70, 6, 8, 4)), (T_TU + .18, (-13, -70, 66, -8, 8, -7), "g"), (T_AHO, (-12, -66, 60, -8, 6, -6)), (T_AHO + .22, (19, 70, 40, 9, 10, 9), "g"), (T_AHO + .5, (-8, -36, 16, -4, -4, -6), "o"), (HA - .08, (0, 0, 30, 0, 0, 0)), (HA + .12, (20, 60, 150, 8, 22, 10), "d"), (HB_, (-5, -14, -10, 0, -6, 0), "o"), (HB_ + .3, (2, 6, 44, 0, 14, 0)), (HB_ + .8, (-2, -8, 40, 0, 10, 0))], t)
    f = B(x, y, z); f[1] = y; RG = [-2.12, RUE[1] + .28, RUE[2] + .05]; an = ss(T_TU - .22, T_TU - .10, t) * (1 - ss(T_AHO + .10, T_AHO + .20, t)); gi = ss(T_TU - .16, T_TU + .20, t) - 1.3 * ss(T_AHO, T_AHO + .18, t); PR = [RUE[0] + .62 * math.cos(2.62 + .5 * gi), RUE[1] + .62 * math.sin(2.62 + .5 * gi), RG[2]]
    es = 1 - ss(T_CAE1 - .05, T_CAE1 + .06, t); L = F(150, -380); R = F(160, -390); v = act([(T_CAE1, (200, -330, 200, -340)), (T_CAE1 + .30, (150, 60, 170, 30), "d"), (T0[1] + .55, (130, -190, 90, -20)), (T0[1] + .95, (70, 40, 160, -230)), (T0[1] + 1.4, (170, -240, 170, -250)), (T_NOS - .10, (120, 60, 120, 60)), (T_NOS + .12, (70, 90, 250, -120), "o"), (T_NOS + .5, (90, 60, 230, -90)), (T_AHO + .2, (120, -60, 260, -60)), (T_AHO + .5, (190, -290, 180, -270), "o"), (HA - .05, (150, -120, 150, -60)), (HB_ + .15, (110, 120, 60, -330)), (HB_ + .5, (60, 190, 60, 190))], t)
    L = mz(F(v[0], v[1], front=1), L, es); R = mz(F(v[2], v[3], front=1), R, es)
    if an > 0: L = mz(L, MP("cq", f, B(PR[0] - .06, PR[1] - .22, PR[2]), "L", K[0], front=1), an); R = mz(R, MP("cq", f, B(*PR), "R", K[0], front=1), an)
    GF = [-2.02, w + .035, -.62]; pk = ss(HA - .06, HA + .08, t) * (1 - ss(HB_ - .02, HB_ + .16, t)); up = ss(HA + .14, HB_, t); MH = mix([GF[0], GF[1] + .06, GF[2]], [f[0] + .02, f[1] + 1.76, f[2] + .1], up)
    if pk > 0: R = mz(R, MP("cq", f, MH, "R", K[0], front=1), pk)
    if t < T_CAE1 + .03 or t > HB_: sin = None
    else: sin = 1
    if visto(t, T_CAE1 + .03, HB_):
        q = lin(T_CAE1 + .03, T_CAE1 + .62, t); G = mix([-2.56, FB + 1.70, -.95], GF, q); G[1] = G[1] + 1.0 * 4 * q * (1 - q) * .55 if q < 1 else w + .035 + .025 * math.sin(t * 3.4); G = mix(G, [MH[0], MH[1] - .02, MH[2]], ss(HA + .08, HA + .14, t)); s.pos["gorra_f"] = G; s.rot["gorra_f"] = [.05 + 5 * q * (1 - q), .3 + 2 * q, .10 * math.sin(t * 2.6) + 6.28 * q if q < 1 else .10 * math.sin(t * 2.6)]; s.sc["gorra_f"] = [1.15] * 3
        chof(s, t, T_CAE1 + .60, [GF[0], w, GF[2]], .22, .8, .35)
    face = "k_sorpresa" if t < T_CAE1 + .1 else "k_rabia" if t < T_TU - .2 else "k_esfuerzo" if t < T_AHO + .05 else "k_sorpresa" if t < T_AHO + .45 else "k_rabia" if t < HB_ + .02 else "k_triste"
    s.ch.append(PH("cq", f, face, L, R, 1, (.7, .05) if t < HB_ else (0, .5), agua=round(w, 3), sinhat=sin, noShadow=1, talk=habla(t, T_NOS, ult(1)) if t < HB_ else None, noCast=1, legIK=dict(hip=[0, 0], L=[-40, -60], R=[40, -90], rotL=0, rotR=0, kneeOut=.3) if t < T_CAE1 - .02 else None, **cu(K)))
    chof(s, t, T_CAE1 - .06, [-2.52, w, -.90], .85, 1.35, .62, n=24); gotas(s, t, T_CAE1 - .04, [-2.5, w + .1, -.8], [0, 3.2, 1.0], 22, 21, .9, .045, 2.6); sacude(s, t, T_CAE1, 6, 11, .35)
    chof(s, t, HA + .10, [GF[0], w, GF[2]], .26, 1.0, .35)
    if visto(t, HB_ - .02, HB_ + .75):   # la gorra venía llena
        y = t - HB_; n = 26; s.fx.append(dict(AGUA_, b=[[round(f[0] + (H(j, 3) - .5) * .62 * (1 + .3 * y), 3), round(f[1] + 1.55 - 4.9 * q * q - .2 * q, 3), round(f[2] + .15, 3), round(.045 * (.6 + H(j, 5)), 3), 0, -3] for j in range(n) for q in [y - .45 * H(j, 7)] if 0 < q < .55]))
GOLPES += [dict(quien="ft_1", t=T_EXP + .02, tipo="casco", fuerza=1.0), dict(quien="cq_1", t=T_BAL + .26, tipo="casco", fuerza=.5)]
# ------------------------------------------------ 3 · la raya y el toque a la lámpara
def brochazo(t, s):
    if not visto(t, T0[2] - .62, T0[3] + .38): return
    P0, P1 = T_PIN + .14, T_PIN + 1.05; KX = [(T0[2] - .48, -2.40), (T_PIN - .04, -1.20), (P1 + .10, -1.20), (T_LAM1 - .30, .68)]; x = go(KX, t); y = FS; q = lin(T0[2] - .55, T0[2] - .20, t); y = FS - .75 * (1 - eo(q)) + .30 * hop(q); z = -2.42 + .30 * hop((t - P1 - .1) / (T_LAM1 - P1 - .4)) + .05 * ss(P1, T_LAM1, t); u = RAY(t)
    sa = hop((t - P0 + .10) / .46) if t < P0 + .36 else 0; y += .34 * sa
    K = act([(T0[2] - .5, (8, 0, 0, 0, 0, 0)), (T_PIN - .12, (6, 10, 60, 0, 6, 0)), (P0 - .06, (2, 0, 135, 0, 14, 0)), (P0 + .10, (6, 10, -20, 2, -12, -6), "d"), (P0 + .45, (9, 40, 40, 3, 0, 4)), (P1, (14, 60, 165, 5, 14, 10), "g"), (P1 + .16, (-8, -46, 0, -5, -5, -6), "d"), (P1 + .34, (6, 20, 24, 0, 0, 0)), (T_LAM1 - .32, (8, 24, 20, 0, 0, 3)), (T_LAM1 - .14, (9, 46, 34, 4, 0, 6)), (T_LAM1 + .02, (-9, -50, 26, -5, 2, -5), "g"), (T_LAM1 + .3, (3, 14, 10, 0, -2, 4), "o"), (T_TOQ + .1, (-4, -20, 0, -2, -7, -5), "d"), (T_TOQ + .45, (3, 16, 26, 2, 4, 5)), (T_DISP - .16, (-6, -30, -12, -3, -6, -6)), (T_DISP + .10, (10, 46, 64, 6, 10, 7), "g"), (T_DISP + .42, (0, 0, 10, 0, 0, 0), "o")], t)
    lg, br = and_(t, KX, "ft"); f = B(x, y, z); hp = [XR - .12, YR - 1.62 * u - .16, -2.9]
    R = mz(F(120, -120, front=1), MP("ft", f, B(*hp), "R", K[0], front=1), ss(P0 - .10, P0 + .02, t)); R = mz(R, F(110, -60, front=1), ss(P1 + .02, P1 + .2, t)); lp = LP(); L = F(80, 60 - 60 * br)
    pu = ss(T_LAM1 - .30, T_LAM1 - .12, t) * (1 - ss(T_LAM1 + .06, T_LAM1 + .26, t)); L = mz(L, MP("ft", f, B(lp[0] + .24 + .14 * (1 - ss(T_LAM1 - .10, T_LAM1, t)), lp[1] + .06, lp[2] + .05), "L", K[0], front=1), pu); L = mz(L, F(70, 150), ss(T_LAM1 + .3, T_LAM1 + .5, t))
    ar = ss(T_DISP - .42, T_DISP - .14, t) * (1 - ss(T_DISP - .02, T_DISP + .10, t)); R = mz(R, F(120, -430, front=1), ar); R = mz(R, F(230, 60, front=1), ss(T_DISP - .02, T_DISP + .10, t) * (1 - ss(T_DISP + .3, T_DISP + .6, t)))
    r = 40 - 30 * hop((t - P0) / .9) * 0 + act([(P1, (0,)), (P1 + .25, (-34,)), (T_DISP - .15, (-30,)), (T_DISP + .1, (45,), "g"), (T_DISP + .5, (0,))], t)[0]
    s.ch.append(PH("ft", f, "k_esfuerzo" if P0 - .1 < t < P1 else "k_contento", L, R, 2, (.5, .5) if t < P1 else (-.6, .15), legIK=lg, oR=dict(k="brocha100", s=.95, r=round(r, 1)), talk=habla(t, T_PARE + .3, ult(2)), pend=round(ES, 3), esc=round(ES, 2), noShadow=1, air=round(.34 * sa, 3) if sa > .02 else None, **cu(K)))
    if P0 < t < P1 + .5: gotas(s, t, P0 + .25, B(XR, YR - 1.0, -2.9), [0, .3, .5], 9, 31, .8, .028, .9, FS + .02); [e.update(col="#f2f6fa") for e in s.fx if e.get("t") == "agua"]
    # el capitán sube detrás, se acerca a oler la pintura… y la lámpara le da en la nariz
    a = P1 - .02
    if t > a:
        KC = [(a, -2.42), (a + .62, -1.34), (T_LAM1 - .1, -1.22), (T_TOQ - .03, -1.14), (T_TOQ + .32, -1.36), (T_DISP + .4, -1.30)]; x = go(KC, t); q = lin(a, a + .34, t); y = FS - .75 * (1 - eo(q)) + .22 * hop(q); lg, br = and_(t, KC, "cq", 0); f = B(x, y, -2.50)
        K = act([(a, (10, 0, 0, 0, 0, 0)), (a + .6, (4, 10, 30, 0, 0, 0)), (a + .9, (12, 40, 50, 8, 6, 8)), (T_TOQ - .10, (15, 52, 58, 10, 4, 10)), (T_TOQ + .06, (-20, -70, 10, -14, -10, -16), "g"), (T_TOQ + .34, (-6, -24, 44, -4, 4, 4), "o"), (T_TOQ + .7, (3, 14, 20, 2, 3, -4)), (T_DISP + .4, (-3, -14, 26, 0, 0, 3))], t); ho = ss(T_TOQ + .10, T_TOQ + .28, t)
        L = mz(F(60, 120 - 60 * br), F(120, -60), ss(a + .7, a + .9, t)); R = mz(F(70, 110 + 60 * br), F(170, 40), ss(a + .7, a + .9, t)); fl = hop((t - T_TOQ) / .3); L = mz(L, F(200, -260), fl); R = mz(R, F(200, -260), fl); L = mz(L, M("cq", -.05, 1.20, "L", K[0], front=1), ho); R = mz(R, M("cq", .10, 1.18, "R", K[0], front=1), ho)
        s.ch.append(PH("cq", f, "k_preocupado" if t < T_TOQ - .02 else "k_triste" if t > T_TOQ + .3 else "k_sorpresa", L, R, 2, (.8, .1), legIK=lg, pend=round(ES, 3), esc=round(ES, 2), noShadow=1, **cu(K)))
    if visto(t, T_TOQ, T_TOQ + .22): lp = B(*LP()); s.fx.append(dict(t="flare", p=r3([lp[0] - .20, lp[1] + .1, lp[2] + .5]), r=round(80 * (1 - (t - T_TOQ) / .22), 1), rot=.4, l=5)); sacude(s, t, T_TOQ, 7, 4, .25)
GOLPES += [dict(quien="cq_2", t=round(T_TOQ + .01, 3), tipo="golpe", fuerza=.7, lado=-1)]
# ------------------------------------------------ 4 · la chimenea vuela; ¡plof!
def fogon(s, t, a, r=1.5, du=.20):   # nuestro cañón dispara
    y = t - a
    if not 0 <= y < 1.6: return
    m = B(1.95 + 3.30, 3.95 + .76 + .76, -2.12); d = [math.cos(math.radians(ES + 13)), math.sin(math.radians(ES + 13))]
    if y < du: s.fx.append(dict(t="boca", p=r3([m[0] + .3 * d[0], m[1] + .3 * d[1], m[2]]), r=round(r * (1.05 - .32 * y / du), 2), ang=round(-math.radians(ES + 13), 3))); s.ex.update(fp=r3([m[0] + .5, m[1] + .5, m[2] + 1.2]), flash=round(26 * (1 - y / du), 1), flashD=15)
    humo(s, t, a + .03, [m[0] + .4, m[1] + .2, m[2]], [2.6 * d[0], 2.6 * d[1], .3], 9, 71, 1.5, .5 * r, 1.5 * r, .85, .8)
FMG, FMK = -1.12, -.16
def chimenea(t, s):
    if not visto(t, T0[3] - .55, T0[4] - .20): return
    y = t - T_ARR; IM = [-2.25, 5.7, -2.2]
    if visto(t, T_ARR - .34, T_ARR): u = lin(T_ARR - .34, T_ARR, t); s.pos["proyectil"] = r3(mix([15, 9.5, -26], IM, u)); s.rot["proyectil"] = giroY([-.6, -.13, .8]); s.sc["proyectil"] = [1.2] * 3; s.fx.append(dict(t="vapor92", b=[[*r3(mix([15, 9.5, -26], IM, u * k / 12)), .22, .5] for k in range(1, 12)]))
    if y >= 0 and y < 1.7:
        p = cae([-2.25, 4.05, -2.35], [-2.3, 6.2, .3], y); s.pos["chimenea"] = p; s.rot["chimenea"] = [.5 * y, 0, 4.6 * y]
        if y < .28: s.ob.append(dict(k="chispa8", p=r3(B(-2.25, 4.75, -1.6)), s=round(2.6 * (1 - 1.8 * y), 2), o=1)); s.ex.update(fp=[-2.6, 5.4, -1.0], flash=round(14 * (1 - y / .28), 1), flashD=7)
        s.ob += vuelan(t, T_ARR, B(-2.25, 4.5, -2.0), [-.6, 4.2, 1.6], 14, 41, .9, 3.2, 3.95, k="astilla3", vida=1.3, bota=.25); humo(s, t, T_ARR, B(-2.25, 4.5, -2.1), [-.3, 1.6, .5], 10, 44, 1.6, .7, 1.7, .85, .9)
        for k in range(8):
            q = y - .06 * k
            if q > 0: p2 = B(*cae([-2.25, 5.2, -2.35], [-2.3, 6.2, .3], q)); s.ob.append(dict(k="humo3", p=r3(p2), s=round(.5 + .9 * (y - q) * 2, 2), o=round(.6 * (1 - k / 8) * (1 - lin(1.2, 1.7, y)), 2), spin=k))
    if y > .4: e = (t * .7) % 1; humo(s, t, t - .7, B(-2.25, 4.2, -2.35), [0, 1.8, 0], 4, 46, 1.4, .5, 1.0, .6, .4)
    sacude(s, t, T_ARR, 22, 26, .7); fogon(s, t, T_RESP + .04, 1.0); sacude(s, t, T_RESP + .04, 9, 8, .35)
    A, Z = T_RESP + .06, T_PLOF; PL_ = [28.5, 0, -62]
    if visto(t, A, Z): u = lin(A, Z, t); m = B(5.3, 5.5, -2.12); p = [m[0] + (PL_[0] - m[0]) * u, m[1] * (1 - u) + 4 * 8.5 * u * (1 - u), m[2] + (PL_[2] - m[2]) * u]; s.pos["proyectil"] = p; s.rot["proyectil"] = giroY([.27, .5 - 1.1 * u, -.9], t * 9); s.sc["proyectil"] = [1 + 3.0 * u] * 3; s.bg.append(dict(t="vapor92", b=[[m[0] + (PL_[0] - m[0]) * v, m[1] * (1 - v) + 34 * v * (1 - v), m[2] + (PL_[2] - m[2]) * v, round(.15 + .5 * v, 2), .55] for v in [max(0, u - .02 * k) for k in range(1, 12)]]))
    chof(s, t, T_PLOF, PL_, 3.4, 1.6, 1.0, bg=1, n=16)
    if visto(t, T_PLOF + .5, T_PLOF + 1.8): s.bg.append(dict(t="aroG", p=PL_, r=round(2 + 3.5 * (t - T_PLOF - .5), 2), col="#eefafa", a=round(.8 * (1 - (t - T_PLOF - .5) / 1.3), 2)))
    # los dos marineros: se agachan (cada uno a su tiempo), se dan la vuelta para seguir la bala, y vuelven con cara de «pues no»
    for who, x0, z0, dl, sg in (("mg", FMG, -.55, 0, 1), ("mk", FMK, -.80, .09, -1)):
        T1 = T_NUE + .02 + dl; T2 = T_NOLL - .02 + dl; bak = T1 + .15 <= t < T2 + .15; md = media(t, T1) if t < T2 - .1 else media(t, T2, .30, 0); a = T_ARR + dl
        K = act([(T0[3] - .5, (3, 10, 20, 0, 0, 3)), (T0[3] + .05 + dl, (-4 * sg, -26, 26, -2, 0, -4)), (T_CAN + .12 + dl, (6, 26, 10, 4, -6, 5), "o"), (a - .16, (7, 30, 20, 5, -8, 7)), (a + .02, (-10, -40, 190, -4, 22, -7), "g"), (a + .30, (-12, -50, 205, -5, 24, -9)), (a + .62, (-4, -10, 30, 0, -8, -4), "o"), (T1, (0, 0, 20, 0, 0, 0)), (T_RESP + .06, (0, 0, 26, 0, 0, 0)), (T_RESP + .16, (-9, -30, 60, -4, 8, -5), "g"), (T_RESP + .42, (7, 24, 0, 4, -10, 5), "o"), (T_PLOF, (9, 34, 6, 6, -8, 7)), (T_PLOF + .18, (-3, -14, 66, 0, 14, 0), "g"), (T2, (-2, 0, 40, 0, 8, 0)), (T2 + .34, (5 * sg, 20 * sg, 14, 6 * sg, 0, 8 * sg), "o"), (T0[4] - .1, (-4 * sg, -18, 34, 0, 6, -6))], t); f = B(x0, FC, z0)
        pr = ss(a - .06, a + .06, t) * (1 - ss(a + .45, a + .7, t)); L = mz(F(60, 90), F(40, -330, front=1), pr); R = mz(F(70, 70), F(40, -340, front=1), pr); vi = ss(T_CAN, T_CAN + .2, t) * (1 - pr) * (1 - ss(T1 - .2, T1, t)); R = mz(R, F(230, -330, front=1), vi)
        pu = ss(T_RESP + .16, T_RESP + .40, t) * (1 - ss(T_PLOF + .1, T_PLOF + .32, t)); (L, R) = (mz(L, F(120, -420), pu), mz(R, F(170, -300), pu)); en = hop((t - T2 - .12) / .62); L = mz(L, F(190, -40, front=1), en); R = mz(R, F(190, -40, front=1), en)
        face = ("k_preocupado" if t < T_ARR - .1 else "k_miedo" if t < T_ARR + .8 else "k_sorpresa" if t < T_NOLL else "k_preocupado"); mi = (.7, .3) if t < T_ARR else (-.8, .7) if t < T_NUE else (.9 * sg, 0) if t > T2 + .1 else (.2, .1)
        s.ch.append(PH(who, f, face, L, R, 1, mi, pend=round(ES, 3), esc=round(ES, 2), noShadow=1, **md, **cu(K)))
# ------------------------------------------------ 5 · todos a la barandilla: cada uno que llega, un escalón
def barandilla(t, s):
    if not visto(t, T0[4] - .20, T0[5] + .42): return
    w0 = max(math.exp(-((t - a - .33) / .12) ** 2) for a in (E1, E2, E3)); seg = lambda a: hop((t - a - .02) / .40)
    # el fontanero: llega, silba con dos dedos y señala; en cada escalón ni se mueve: solo dobla las rodillas
    KX = [(T0[4] - .45, 2.15), (T_SUYO - .10, .74)]; x = go(KX, t); lg, br = and_(t, KX, "ft"); f = B(x, FC, -.95); si = ss(T_SUYO - .06, T_SUYO + .10, t) * (1 - ss(T_MAN - .12, T_MAN + .04, t)); pt = ss(T_MAN - .10, T_MAN + .06, t) * (1 - ss(E3 + .1, E3 + .4, t)); wv = max(hop((t - a) / .30) for a in (T_MAN + .30, E1 + .25, E2 + .10, T_COC + .1))
    K = act([(T0[4] - .4, (-9, 0, 0, 0, 0, 0)), (T_SUYO - .1, (4, 14, 40, 0, 4, 0)), (T_SUYO + .10, (-5, -20, 10, -2, -8, -3), "o"), (T_MAN - .14, (-6, -20, 0, -2, -8, -4)), (T_MAN + .06, (-13, -60, 40, -7, 4, -8), "g"), (E1, (-8, -30, 24, -4, 0, -4)), (E1 + .25, (-3, -10, 62, 0, 8, 0), "g"), (E2 - .1, (-9, -40, 20, -5, 0, -5)), (E2 + .25, (-2, 0, 70, 0, 9, 0), "g"), (E3 - .1, (-5, -26, 20, -3, -3, -4)), (E3 + .26, (4, 20, 84, 2, 10, 3), "g"), (E3 + .7, (-2, -10, 16, 0, 0, -3), "o"), (T0[5], (2, 10, 30, 0, 2, 3))], t)
    L = mz(F(80, 60 - 80 * br), M("ft", -.07, 1.20, "L", K[0], front=1), si); R = mz(F(80, 60 + 80 * br), F(70, 130), si); L = mz(L, F(290 + 40 * wv, -130 - 60 * wv, front=1), pt); ok_ = ss(E3 + .35, E3 + .55, t); R = mz(R, F(170, -170, front=1), ok_)
    s.ch.append(PH("ft", f, "k_chulo" if t < T_MAN or t > E3 + .2 else "k_contento", L, R, 3, (-.7, .05), legIK=lg, pend=round(ES, 3), esc=round(ES, 2), noShadow=1, **cu(K)))
    if visto(t, T_SUYO + .06, T_MAN - .1):
        for j in range(3): u = ((t - T_SUYO) * 3 + j / 3) % 1; s.fx.append(dict(t="aroG", p=r3([f[0] - .25 - .5 * u, f[1] + 1.30 + .1 * u, f[2] + .2]), r=round(.04 + .16 * u, 3), col="#fff8e0", a=round(.9 * (1 - u), 2)))
    # el flaco, el gordo y el cocinero
    for who, x0, x1, z0, z1, a, b, sg in (("mk", FMK, -3.08, -.80, -2.05, T_MAN + .10, E1, 1), ("mg", FMG, -2.14, -.55, -1.10, T_MAN + .42, E2, 1)):
        KX = [(a, x0), (b, x1)]; q = lin(a, b, t); x = x0 + (x1 - x0) * (q * q * (3 - 2 * q) * .5 + q * .5); m = 0 < q < 1; f = B(x, FC + (.14 * abs(math.sin(q * pi * 3)) if m else 0), mix([z0], [z1], ss(0, .6, q))[0]); lg = br = None
        if m: lg, br = andar(x, 1.05, HH[who])
        br = br or 0; g = b
        K = act([(T0[4] - .2, (3, 14, 20, 0, 0, 3)), (T_SUYO + .12, (0, 0, -30, 0, -10, 0), "o"), (a - .14, (4, 20, 26, 2, 0, 3)), (a, (10, 40, 80, 4, 8, 5)), (a + .14, (-15, 0, 0, -5, -4, -6), "g"), (g - .05, (-14, 0, 0, -5, 0, -6)), (g + .07, (-19, -60, 150, -10, 20, -10), "g"), (g + .32, (-3, -8, 20, 2, -10, 6), "d"), (g + .60, (-8, -26, 40, -3, 2, -4), "o"), (T_COC - .62, (-7, -22, 30, -2, 0, -3)), (T_COC - .30, (3, 12, 6, 3, -10, 5), "o"), (E3 - .30, (4, 16, 24, 4, -4, 5)), (E3 + .05, (-8, -26, 40, -3, 2, -4)), (E3 + .28, (-15, -50, 130, -7, 16, -9), "g"), (E3 + .75, (-6, -20, 20, 0, -4, 0), "o"), (T0[5] + .2, (-9, -30, 34, -4, 4, -6))], t)
        ra = B(-3.62, 3.95 + .84, f[2]); ag = ss(g - .06, g + .05, t); L = mz(F(120 - 40 * br, (-160 if m else 60) - 90 * br, front=1), MP(who, f, [ra[0] + .02, ra[1], ra[2] + .12], "L", K[0], front=1), ag if who == "mk" else 0); R = mz(F(120 - 40 * br, (-160 if m else 60) + 90 * br, front=1), F(120, -40, front=1), ag)
        if who == "mg": R = mz(R, F(70, 90, front=1), ag); L = mz(L, F(170, 0, front=1), ag)
        s.ch.append(PH(who, f, "k_sorpresa" if t < g + .5 else "k_preocupado", L, R, 1, (.7, .1) if t < a else (-.7, .1) if t < g + .4 else (.6, -.1), legIK=lg, pend=round(ES, 3), esc=round(ES, 2), noShadow=1, **cu(K)))
    a, b = T_COC - .62, E3; q = lin(a, b, t)
    if t > a:
        x = 2.2 + (-1.16 - 2.2) * (q * .6 + .4 * q * q * (3 - 2 * q)); m = q < 1; lg, br = andar(x * 1.1, .8, HH["cc"]) if m else (None, 0); f = B(x, FC, -.62); K = act([(a, (9, 0, 40, 0, 0, 3)), (b - .06, (10, 10, 50, 2, 4, 3)), (b + .08, (-16, -56, 160, -10, 22, -10), "g"), (b + .34, (6, 26, 40, 4, -16, 6), "d"), (b + .55, (8, 20, 90, 2, 10, 4), "o"), (b + .95, (0, 0, 40, 0, 0, -3)), (T0[5] + .3, (4, 14, 56, 2, 4, 4))], t)
        hy = .30 + .02 * br - .10 * hop((t - b) / .3) + .06 * hop((t - b - .24) / .3); incl = -.10 * math.sin(x * 5) * m + .34 * hop((t - b - .02) / .4); fb = Bi(f); s.pos["olla"] = [fb[0] - .02, fb[1] + hy, fb[2] + .34]; s.rot["olla"] = [0, 0, incl]; s.sc["olla"] = [.82] * 3
        L = MP("cc", f, B(fb[0] - .43, fb[1] + hy + .40 - .42 * incl, fb[2] + .36), "L", K[0], front=1); R = MP("cc", f, B(fb[0] + .39, fb[1] + hy + .40 + .42 * incl, fb[2] + .36), "R", K[0], front=1)
        s.ch.append(PH("cc", f, "k_esfuerzo" if t < b + .1 else "k_miedo" if t < b + .62 else "k_contento", L, R, 1, (-.4, -.2) if t < b else (0, .9) if t < b + .5 else (0, -.6), legIK=lg, pend=round(ES, 3), esc=round(ES, 2), noShadow=1, **cu(K)))
        u = (t - b - .06) / .62      # la sopa entera salta de la olla… y vuelve a caer dentro
        if 0 < u < 1:
            c = B(fb[0] - .06 - .52 * hop(u), fb[1] + hy + .52 + 1.0 * 4 * u * (1 - u), fb[2] + .34); b_ = [[c[0] + .20 * math.cos(j * 1.05 + 4 * u), c[1] + .10 * math.sin(j * 1.05 + 4 * u) + .05 * math.sin(j * 2.3 + 9 * u), c[2], .13 + .03 * math.sin(j * 3)] for j in range(6)] + [[c[0], c[1], c[2], .20]] + [[c[0] + .34 * (H(j, 5) - .5) * 2, c[1] - .25 * u + .22 * (H(j, 6) - .3), c[2], .035] for j in range(7)]
            s.fx.append(dict(t="masa", b=[r3(v) for v in b_], col="#e08a3c", som="#b9642a", ink=1, ic="#5a2a14"))
    for a, r in ((E1, .8), (E2, 1.15), (E3, 1.5)): chof(s, t, a + .20, B(-3.95, .2, -.2), r, 1.6, .7, n=20); sacude(s, t, a + .26, 5 * r, 15 * r, .5)
GOLPES += [dict(quien="mk_1", t=round(E2 + .20, 3), tipo="temblor", fuerza=.8), dict(quien="mg_1", t=round(E3 + .24, 3), tipo="temblor", fuerza=.9)]
# ------------------------------------------------ 6 · la burla: cabeza abajo por la escotilla, y el cubo
def burla(t, s):
    if not visto(t, T0[5] - .58, T0[6] + .35): return
    w = agua(t); a = T_ENT; so = a + .16; si = E4 + .10
    f = B(-1.80, FB, -1.0); K = act([(T0[5] - .5, (4, 16, 20, 0, 0, 0)), (T_FON - .1, (-3, -14, 34, 0, 0, -4)), (T_FON2 + .1, (4, 20, 18, 3, 0, 4), "o"), (a, (0, 0, 24, 0, 0, 0)), (so + .10, (-1, 0, 70, 0, 14, 0), "g"), (so + .45, (0, 0, 40, 0, 6, 0)), (E4 + .1, (0, 0, 20, 0, 0, 0)), (E4 + .32, (-9, -40, 76, -5, 6, -6), "g"), (E4 + .7, (5, 26, 20, 4, 0, 5), "o"), (T0[6] + .3, (3, 10, 26, 0, 0, 0))], t)
    rg = B(RUE[0] + .50, RUE[1] + .36, RUE[2] + .08); mo = hop((t - so - .42) / .40); L = mz(F(70, 90, front=1), M("ft", -.10, .98, "L", K[0], front=1), mo); R = MP("ft", f, rg, "R", K[0], front=1)
    s.ch.append(PH("ft", f, "k_chulo", L, R, 4, (-.7, .5) if t < T_FON2 else (.5, .2) if t < so + .3 else (0, 0) if t < E4 else (.8, -.4), agua=round(w, 3), noShadow=1, noCast=1, pend=round(ES, 3), **cu(K)))
    ba = lin(T0[5] - .30, T0[5] - .02, t); FY = 2.20 + 1.0 * (1 - eo(ba)) + .06 * abs(math.sin((t - T0[5]) * 7)) * visto(t, T0[5], E4); wb = 7 * math.sin((t - T0[5]) * 5.2) + 5 * tiron(t, E4, 1, 2, 7); f = B(-2.52, FY, -2.30); ri = math.sin(t * 15); q = act([(T0[5], (0, 90, 60, 60, 0)), (T_FON - .12, (-4, 120, -60, 120, -4)), (T_FON + .1, (6, 250, -80, 160, 8), "o"), (T_FON2 + .3, (-5, 90, -120, 190, -6)), (a, (4, 150, -200, 150, 5)), (E4 + .1, (-3, 120, -90, 120, 0)), (E4 + .3, (9, 220, -300, 230, 12), "g")], t)
    s.ch.append(PH("mk", f, "k_carcajada" if t < E4 + .05 else "k_sorpresa", F(q[1], q[2]), F(q[3], q[2] - 40), 2, (.3, -.4), rot=172 + wb, noShadow=1, noCast=1, head=[q[4], 5 * ri, 1.5 * ri], lean=q[0], talk=habla(t, T0[5], T_FON2 + .3), peso=0, cuerpo=.5))
    # el gordo: viene con el cubo, se lo vacía encima… y al crujir resbala y se hunde
    KX = [(T_FON2 - .62, .70), (T_FON2 + .1, -.64), (a - .1, -.78)]; x = go(KX, t) - .12 * ss(si, si + .3, t); hu = lin(si, si + .42, t) ** 1.6; lg, br = and_(t, KX, "mg", 0); f = B(x, FB, -1.22); f[1] -= 1.12 * hu; hh = B(-1.80, FB, -1.0); up = ss(a - .26, a + .02, t); vu = ss(a + .02, so + .02, t) * (1 - ss(so + .5, so + .75, t)); ba = ss(so + .55, so + .85, t)
    K = act([(T0[5] - .4, (6, 20, 40, 0, 0, 0)), (T_FON2 + .1, (8, 24, 40, 0, 3, 3)), (a - .30, (11, 34, 100, 4, 10, 5)), (a, (-7, -26, -10, -5, -4, -7), "d"), (so + .05, (-12, -44, 14, -8, 0, -9)), (so + .5, (-8, -30, 20, -5, -6, -6)), (so + .8, (8, 24, 20, 3, -10, 4), "o"), (si, (8, 24, 20, 3, -4, 4)), (si + .14, (-17, -70, 20, -10, -10, -12), "g"), (si + .45, (0, 0, 0, 0, 0, 0))], t)
    CB_ = mix([f[0] - .34, f[1] + .74, f[2] + .1], [hh[0] + .30, hh[1] + 1.92, hh[2] - .05], up); CB_ = mix(CB_, [f[0] - .40, f[1] + .60, f[2]], ba); L = MP("mg", f, CB_, "L", K[0], front=1); R = mz(F(90, 40), F(190, -190, front=1), up * (1 - ba)); R = mz(R, F(120, -20, front=1), ba); ar = ss(si, si + .16, t); L = mz(L, F(150, -400, front=1), ar); R = mz(R, F(170, -400, front=1), ar)
    s.ch.append(PH("mg", f, "k_carcajada" if t < si else "k_sorpresa", L, R, 2, (-.6, .1) if t < si else (0, .8), agua=round(w, 3), noShadow=1, noCast=1, legIK=lg, pend=round(ES, 3), oL=dict(k="cubo100", s=.86, r=round(-118 * vu, 1), agua=1 if t < so else 0) if t < si + .02 else None, talk=habla(t, T_FON2 - .02, ult(5)), hondo=.9 if hu > .1 else None, **cu(K)))
    if visto(t, so - .04, so + .42): y = lin(so - .04, so + .10, t); z = lin(so + .28, so + .42, t); m = [CB_[0] - .26, CB_[1] - .30, CB_[2] + .06]; e = [hh[0], hh[1] + 1.55, hh[2] + .1]; A_, B_ = mix(m, e, z), mix(m, e, y); s.fx.append(dict(t="chorro", pts=[r3(A_), r3(mix(A_, B_, .5)), r3(B_)], r0=.07, r1=.15, s=round(t, 3), got=12, w=6, esp=1 if y == 1 else 0))
    chof(s, t, so + .08, [hh[0], hh[1] + 1.50, hh[2] + .15], .50, .8, .5, n=18); gotas(s, t, so + .10, [hh[0], hh[1] + 1.5, hh[2] + .1], [0, 1.4, .6], 22, 51, .8, .04, 2.6)
    chof(s, t, si + .26, [f[0], w, f[2] + .2], .62, 1.2, .6, n=20); sacude(s, t, E4 + .26, 10, 20, .5)
    if t > si + .4: s.fx.append(dict(AGUA_, b=[[round(f[0] + .3 * (H(j, 4) - .5), 3), round(w + .03 + .05 * abs(math.sin(t * 9 + j)), 3), f[2] + .2, .035, 0, 0] for j in range(6)]))
# ------------------------------------------------ 7 · se va todo: taza, sillas, olla, cama… y el piano
def piano_x(t): u = lin(T_PIA - .62, T_PIA + .16, t); return 2.45 - 5.35 * u ** 1.9
def resbala(t, s):
    if not visto(t, T0[6] - .64, T0[7] + .75):
        if t > T0[7]: s.pos.update(taza1=[-60, 0, 0], silla1=[-3.0, FS, -2.6], silla2=[-60, 0, 0], cama=[-60, 0, 0], olla=[-60, 0, 0]) if t < T0[13] - 2 else None
        return
    ME_ = [-1.55, -1.25]; e = E5 + .10
    # las tazas: una se va de la mesa y se rompe; la otra se va… y vuelve sola con el rebote
    y = t - e
    x1 = desl(t, e, .42, -1.35, -2.16); s.pos["taza1"] = [x1, FS + .735, -1.05] if y < .42 else cae([-2.16, FS + .735, -1.05], [-2.0, .3, .2], y - .42); s.rot["taza1"] = [0, 0, 0] if y < .42 else [0, 0, 9 * (y - .42)]
    RB = T_PIA + .20; x2 = desl(t, E6 + .06, .40, 1.35, .10); x2 = desl(t, E5 + .25, .55, 1.70, -.35) if t < RB else act([(RB, (-.35,)), (RB + .45, (.62,), "d"), (RB + .62, (.62,))], t)[0]; s.pos["taza2"] = [x2, FS + .01, -.42]; s.rot["taza2"] = [0, (x2) * 7, .10 * math.sin(x2 * 16)]
    for n, x0, x1, z, a, d in (("silla1", .30, -2.80, -2.35, E5 + .12, .72), ("silla2", 1.15, -2.55, -.55, E5 + .30, .80)):
        x = desl(t, a, d, x0, x1, .05); s.pos[n] = [x, FS + .05 * abs(math.sin(x * 9)) * lin(a, a + .1, t) * (t < a + d), z]; s.rot[n] = [0, .5 + 1.2 * lin(a, a + d, t), .10 * math.sin(x * 9) + .16 * hop((t - a - d) / .3)]
    # la olla y el cocinero detrás
    a = E5 + .62; x = desl(t, a, .85, 3.0, -1.98, .04)
    if t > a - .05:
        s.pos["olla"] = [x, FS, -1.75]; s.rot["olla"] = [0, x * 1.4, .07 * math.sin(x * 7)]; s.sc["olla"] = [.82] * 3; xc = desl(t, a + .10, .92, 3.7, -1.22); v = t < a + 1.0; f = B(xc, FS, -1.95); lg, br = andar(xc, 1.0, HH["cc"]) if v else (None, 0); al = ss(a + .95, a + 1.1, t); K = act([(a, (-16, 0, 0, -6, 0, -6)), (a + .95, (-18, 0, 20, -7, 0, -7)), (a + 1.10, (-24, -50, 130, -9, 14, -9), "g"), (a + 1.45, (4, 16, 50, 3, 0, 4), "o"), (T_PIA + .1, (-4, -16, 30, 0, 0, -4)), (T_PIA + .35, (14, 56, 80, 7, 12, 9), "g"), (T_PIA + .8, (-6, -20, 40, 0, 0, -4), "o")], t)
        L = mz(F(270, -40 - 60 * br, front=1), MP("cc", f, B(x + .10, FS + .62, -1.55), "L", K[0], front=1), al); R = mz(F(120, -180 + 60 * br, front=1), MP("cc", f, B(x + .42, FS + .50, -1.50), "R", K[0], front=1), al); s.ch.append(PH("cc", f, "k_miedo", L, R, 2, (-.8, -.2) if t < T_PIA - .3 else (.8, 0), legIK=lg, pend=round(ES, 3), esc=round(ES, 2), noShadow=1, **cu(K)))
    # la cama se lleva al capitán
    a = E6 + .06; xb = desl(t, a, .72, 2.55, -2.05, .05); s.pos["cama"] = [xb, FS, -.80]; s.rot["cama"] = [0, 0, .035 * math.sin(xb * 8)]
    MO = a + .36; xq = -.05 + .16 * tiron(t, E5, 1, 2, 7) - .25 * ss(E5 + .1, E6, t)
    BJ = RB + .14; KX = [(BJ, -1.95), (BJ + .75, .36)]; y = FS; z = -.95; lg = None; br = 0; su = 0
    if t > MO: xq = xb - .10; y = FS + .53 * eo((t - MO) / .12) + .16 * hop((t - MO) / .34); su = 1
    if t > BJ: q = lin(BJ, BJ + .75, t); xq = -1.95 + 2.31 * q; y = FS + .53 * (1 - ss(0, .2, q)) + .24 * hop(q / .5) + .10 * hop((q - .5) / .5); z = -.95 - 1.45 * ss(0, .8, q); lg, br = andar(xq, 1.0, HH["cq"]) if q < 1 else (None, 0); su = 0
    if t < MO and t > E5: lg, br = andar(t * 2.2 if t < E5 + 1.1 else t * 2.2, .55, HH["cq"])      # corre en el sitio cuesta arriba
    K = act([(T0[6] - .6, (2, 10, 20, 0, 0, 0)), (E5, (2, 10, 20, 0, 0, 0)), (E5 + .16, (-15, -50, 50, -8, 8, -10), "g"), (E5 + .5, (15, 40, 30, 6, 0, 8), "o"), (a, (13, 30, 40, 5, 0, 6)), (MO, (12, 30, 40, 5, -8, 6)), (MO + .12, (24, 60, 120, 10, 16, 12), "g"), (MO + .36, (-14, -44, 60, -7, 0, -8), "o"), (a + .74, (-20, -70, 90, -9, 14, -12), "g"), (a + 1.0, (8, 30, 50, 4, -4, 5), "o"), (T_PIA + .10, (6, 24, 60, 4, 0, 5)), (T_PIA + .26, (16, 60, 120, 8, 18, 10), "g"), (BJ, (10, 40, 90, 6, 6, 6)), (BJ + .3, (12, 20, 10, 5, 0, 5)), (BJ + .8, (-7, -26, 50, -4, 6, -5), "o"), (T_LAM2 + .35, (-9, -30, 34, -6, -2, -7)), (T_ACE, (-14, -46, 44, -9, 2, -10)), (T_ACE + .55, (-4, -12, 26, -2, 4, -2)), (T0[7] - .15, (-16, -54, 60, -10, 4, -11)), (T0[7] + .5, (-12, -40, 40, -8, 2, -8))], t)
    f = B(xq, y, z); va = 60 * math.sin(t * 13); L = F(190 + va * .3, -260 + va, front=1); R = F(190 - va * .3, -270 - va, front=1); tr = ss(BJ + .62, BJ + .86, t); lm = ss(T_LAM2 + .05, T_LAM2 + .3, t); L = mz(L, F(55, 60), tr); R = mz(R, F(130, -20), tr); L = mz(L, F(70, 210), lm); R = mz(R, M("cq", .20, 1.30, "R", K[0], front=1), lm)
    s.ch.append(PH("cq", f, "k_sorpresa" if t < BJ + .3 else "k_miedo", L, R, 3, (-.6, .1) if t < MO else (.8, .1) if t < T_PIA else (-.7, 0) if t < BJ + .6 else (-.7, -.35), legIK=lg, pend=round(ES if not su or t > BJ else ES, 3), esc=round(ES, 2) if not su else None, noShadow=1, noContacto=1 if su else None, **cu(K)))
    # el piano
    x = piano_x(t); y = t - T_PIA - .16
    if y < 0: s.pos["piano"] = [x, FS + .03 * abs(math.sin(x * 11)) * (x < 2.3), -2.05 - .6 * ss(1.2, 2.45, x)]; s.rot["piano"] = [0, 0, .05 * math.sin(x * 7) * (x < 2.3)]
    else: p = cae([-2.90, FS + .1, -2.05], [-4.6, 1.6, .5], min(y, 1.4)); s.pos["piano"] = p; s.rot["piano"] = [.3 * y, .3 * y, 2.6 * min(y, 1.4)]
    if visto(t, T_PIA - .5, T_PIA + .9):      # notas sueltas que se le caen
        b = []
        for j in range(7):
            q = t - (T_PIA - .5 + .11 * j)
            if 0 < q < .8: P = B(piano_x(T_PIA - .5 + .11 * j) + .3, FS + 1.35 + .9 * eo(q / .8), -1.7); s.ch.append(dict(id=f"nota_{j}", who="ft", svgx=dict(k="obj", o=dict(k="nota100", s=round(.62 + .3 * H(j, 3), 2), r=round(-18 + 36 * H(j, 4) + 20 * math.sin(q * 7), 1))), foot=r3(P), pivot=[0, 0], noShadow=1, noCast=1, op=round(1 - lin(.55, .8, q), 2), zBias=2))
    if y > 0: s.ob += vuelan(t, T_PIA + .16, B(-3.45, 2.5, -1.7), [-2.6, 2.6, 1.6], 24, 61, 1.0, 4.2, -.1, k="astilla3", vida=1.3); s.ob += vuelan(t, T_PIA + .16, B(-3.45, 2.5, -1.7), [-2.2, 2.4, 1.2], 6, 62, .35, 3.2, -.1, k="tabla3", vida=1.3, s1=.2); polvo(s, t, T_PIA + .16, B(-3.3, 2.2, -1.4), 16, .22, 63, 1.8, PIEDRA)
    chof(s, t, T_PIA + .16 + .80, B(-6.2, .6, -1.6), 1.8, 1.8, .8); sacude(s, t, E5 + .26, 9, 20, .5); sacude(s, t, E6 + .26, 10, 22, .5); sacude(s, t, T_PIA + .16, 26, 20, .6); sacude(s, t, E6 + .80, 8, 5, .3)
# ------------------------------------------------ 8 · el enemigo: guarda los prismáticos, para los motores y pide la merienda
FEE = (4.55, 5, 3.0); FKW = (6.62, 5, 2.55)
def enemigo(t, s):
    if not visto(t, T0[7] - .3, C1): return
    f = EN(*FEE); g = T_GUA; ri = visto(t, T_HUN - .3, T_PARM - .05); j = math.sin(t * 15) * ri; gu = ss(g + .10, g + .42, t); pr = ss(T0[7] - .3, T0[7], t); CH = T_MER - .34
    K = act([(T0[7], (6, 24, 20, 4, 0, 5)), (T0[7] + .5, (9, 34, 30, 6, 2, 7)), (T0[7] + .95, (4, 14, 20, 3, 0, 3)), (g - .06, (7, 30, 26, 5, 0, 6)), (g + .12, (-8, -34, -6, -4, -6, -6), "o"), (g + .45, (2, 10, 30, 0, 0, 2)), (T_HUN - .16, (8, 30, 70, 4, 12, 5)), (T_HUN + .06, (-14, -60, -10, -8, -14, -9), "g"), (T_HUN + .36, (-9, -40, 30, -5, -6, -6)), (T_SOL, (9, 34, 80, 5, 10, 6)), (T_SOL + .22, (-12, -54, 10, -7, -12, -8), "g"), (T_PARM - .10, (0, 0, 40, 0, 4, 0)), (T_PARM + .12, (-5, -22, -10, -3, -8, -4), "d"), (T_MOT - .06, (-4, -18, -6, -3, -6, -3)), (T_MOT + .08, (6, 24, 60, 3, 8, 4), "g"), (T_MOT + .42, (-2, -8, 20, 0, 0, -2), "o"), (CH - .12, (-5, -20, 0, -3, -4, -4)), (CH + .06, (7, 30, 50, 4, 6, 5), "g"), (CH + .34, (-4, -16, 60, 0, 10, -3), "o"), (CH + .8, (6, 24, 30, 5, 0, 6))], t)
    L = M("ee", -.14, 1.0 - .10 * pr, "L", K[0], front=1); L = mz(L, M("ee", -.34, .62, "L", K[0], front=1), gu); L = mz(L, F(90, -30, front=1), ss(g + .5, g + .7, t)); bar_ = ri; L = mz(L, M("ee", -.16, .84 + .02 * j, "L", K[0], front=1), ss(T_HUN - .2, T_HUN, t) * (1 - ss(T_PARM - .1, T_PARM + .1, t)))
    R = mz(M("ee", .10, .96 - .10 * pr, "R", K[0], front=1), F(90, 40, front=1), ss(g, g + .3, t)); sen = ss(T_HUN - .14, T_HUN + .06, t) * (1 - ss(T_SOL + .3, T_SOL + .5, t)); R = mz(R, M("ee", .42 + .04 * j, 1.10 + .03 * j, "R", K[0], front=1), sen); pu = ss(T_PARM - .06, T_PARM + .14, t) * (1 - ss(T_MOT + .5, T_MOT + .7, t)); R = mz(R, M("ee", .44, 1.62 - .42 * ss(T_MOT - .06, T_MOT + .08, t), "R", K[0], front=1), pu); ch = ss(CH - .24, CH - .06, t) * (1 - ss(CH + .16, CH + .36, t)); R = mz(R, M("ee", .40, 1.50, "R", K[0], front=1), ch); fr = ss(CH + .4, CH + .6, t); fq = .04 * math.sin(t * 17); L = mz(L, M("ee", -.03 + fq, .98, "L", K[0], front=1), fr); R = mz(R, M("ee", .07 - fq, 1.0, "R", K[0], front=1), fr)
    face = "k_contento" if t < g else "k_orgullo" if t < T_HUN - .15 else "k_contento" if t < T_PARM - .05 else "k_chulo" if t < CH else "k_contento"
    s.ch.append(PH("ee", f, face, L, R, 1, (0, 0) if t < g else (0, .1) if t < CH - .2 else (.7, -.2), oL=dict(k="prism100", s=.72, r=round(180 + 12 * math.sin(t * 2) - 30 * gu, 1)) if t < g + .48 else None, talk=habla(t, T_HUN, T_PARM - .12), **{**cu(K), "head": [K[3], K[4] + 7 * j, K[5] + 2 * j]}))
    y = t - CH - .04
    if y > 0:      # chasquea y la merienda cae de golpe, con su sombrilla
        u = lin(0, .20, y); al = 3.2 * (1 - u * u); q = golpe(y, .20, 7, 24); [s.offs.__setitem__(k, r3([0, al, 0])) for k in ("mesa_en", "te_en", "sombrilla")]; s.sc["mesa_en"] = [1 + .10 * q, 1 - .16 * q, 1 + .10 * q]; s.sc["te_en"] = [1, 1 + .22 * q, 1]; s.sc["sombrilla"] = [1 + .14 * q, 1 - .16 * q, 1 + .14 * q]; sacude(s, t, CH + .24, 6, 13, .35); polvo(s, t, CH + .24, EN(5.5, 5.02, 3.1), 12, .10, 81, 1.4, PIEDRA)
    a = CH - .10; KX = [(a, 8.7), (a + .62, FKW[0])]
    if t > a: x = go(KX, t); lg, br = and_(t, KX, "kw"); f = EN(x, 5, FKW[2]); K = act([(a, (-10, 0, 0, 0, 0, 0)), (a + .58, (-8, 0, 20, 0, 0, 0)), (a + .72, (12, 40, 90, 5, 12, 7), "g"), (a + 1.0, (-5, -20, 10, -2, -4, -4), "o"), (a + 1.3, (10, 30, 40, 5, 12, 8))], t); s.ch.append(PH("kw", f, "k_orgullo", F(40, 120), M("kw", .32, 1.20 + .02 * br, "R", K[0], front=1), 1, (-.7, -.1), legIK=lg, oR=dict(k="bandeja100", s=1.0, r=round(4 * br, 1)), **cu(K)))
# ------------------------------------------------ 9 · «Verás»: la pistola de agua y el vecino
def tiro_agua(p0, an, v, n=7, hasta=0.03):   # parábola de verdad: sale de la boca con el ángulo de la pistola y cae
    vx, vy = v * math.cos(an), v * math.sin(an); T = (vy + math.sqrt(vy * vy + 2 * 9.8 * max(.01, p0[1] - hasta))) / 9.8; return T, vx, vy
J2 = T_LEV + .50; CLAR = J2 + .09      # último tirón de la pistola: aquí el arco ya pasa la valla
def jr(t): return 64 * ss(T_COR - .10, T_COR + .14, t) * (1 - ss(T_LEV - .30, T_LEV - .12, t)) + 4 - 17 * ss(T_LEV - .06, T_LEV + .06, t) - 16 * ss(T_LEV + .20, T_LEV + .32, t) - 17 * ss(J2, J2 + .13, t)      # giro de la pistola: recta, colgando, y arriba a tres tirones
def jv(t):   # fuerza del chorro
    v = 2.5 + .25 * math.sin(t * 11); v += 1.3 * ss(J_B, J_B + .12, t) - 1.5 * ss(J_C - .05, J_C + .10, t) + 2.1 * ss(T_REC, T_REC + .14, t); v = v * (1 - ss(T_COR - .30, T_COR + .10, t)) + .75 * ss(T_COR - .30, T_COR + .10, t); return v + (5.35 - v) * ss(T_LEV - .16, T_LEV + .10, t)
J_B, J_C = C1 + .68, C1 + 1.38      # aprieta más · se moja los pies
def jardin(t, s):
    npx, npz = X2 - .88, 1.15; r = jr(t); st = ss(T_LEV - .30, T_LEV - .12, t); q = lin(4, -46, r) if r < 4 else 0; col = lin(4, 68, r); es = ss(T_MOJ + .34, T_MOJ + .52, t); pa = ss(J_C - .02, J_C + .10, t) * (1 - ss(T_REC - .16, T_REC + .02, t))
    K = act([(C1, (4, 14, 44, 2, 4, 3)), (C1 + .35, (6, 20, 24, 3, 0, 4)), (J_B - .14, (-7, -26, 0, -4, -4, -5)), (J_B + .06, (12, 42, 70, 5, 8, 6), "g"), (J_B + .4, (8, 28, 40, 4, 2, 5)), (J_C - .02, (6, 20, 50, 4, 6, 5)), (J_C + .12, (-13, -46, -50, -6, -12, -7), "d"), (J_C + .36, (4, 10, 90, 3, 18, 5), "g"), (T_REC - .14, (-8, -30, 6, -4, -4, -6)), (T_REC + .06, (13, 46, 74, 6, 8, 7), "g"), (T_REC + .5, (9, 32, 40, 4, 2, 5)), (T_COR - .15, (7, 24, 46, 4, 6, 5)), (T_COR + .12, (3, 6, 96, 3, 22, 5), "g"), (T_COR + .5, (1, 0, 70, 1, 18, 2)), (T_LEV - .22, (4, 12, 60, 2, -8, 3)), (T_LEV - .06, (5, 14, 110, 2, 8, 2)), (T_LEV + .07, (-4, -14, 40, -2, -2, -3), "g"), (T_LEV + .20, (-3, -10, 70, -1, 2, -2)), (T_LEV + .33, (-8, -28, 34, -4, -5, -6), "g"), (J2, (-7, -24, 66, -3, 0, -5)), (J2 + .14, (-13, -46, 26, -7, -10, -9), "g"), (T_MOJ + .05, (-10, -36, 30, -6, -8, -8)), (T_MOJ + .30, (-3, 0, -20, 0, -6, -3), "o"), (T_MOJ + .62, (-9, -40, 80, -4, 8, -6)), (C2, (-6, -26, 60, -4, 4, -8))], t)
    f = [npx, .13 * hop((t - J_C) / .26), npz]; g = mix([.36, .60], [.30, .84], q); g = mix(g, [.17, .44], col); g = mix(g, [-.06, .46], es); emp = .014 * math.sin(t * 34) * (1 - es) * (1 - col)
    R = M("np", g[0] + emp, g[1], "R", K[0], front=1, s=1); L = mz(F(60, 80), M("np", g[0] - .11, g[1] - .05, "L", K[0], front=1), ss(J_B - .16, J_B - .02, t) * (1 - pa) * (1 - ss(T_COR - .1, T_COR + .1, t))); L = mz(L, F(200, -230, front=1), hop((t - J_C) / .55)); L = mz(L, F(120, -60, front=1), hop((t - T_COR - .05) / .6)); L = mz(L, F(150, -200), hop((t - T_MOJ) / .5)); L = mz(L, F(75, 110), ss(T_MOJ + .45, T_MOJ + .7, t))
    face = "k_malvado" if t < J_C - .02 else "k_sorpresa" if t < J_C + .30 else "k_malvado" if t < T_COR - .05 else "k_preocupado" if t < T_LEV - .02 else "k_malvado" if t < J2 + .14 else "k_contento" if t < T_MOJ + .2 else "k_sorpresa" if t < T_MOJ + .5 else "k_preocupado"
    sac = max(hop((t - a) / .22) for a in (J_C + .34, J_C + .56, T_COR + .30)); lg = dict(hip=[0, 0], L=[-8, 0], R=[round(16 + 46 * sac, 1), round(-120 * sac, 1)], rotL=0, rotR=round(-22 * sac, 1), kneeOut=.35) if sac > .01 else None      # se sacude el zapato mojado
    mi = (.6, -.1) if t < J_C - .04 else (.35, -.95) if t < T_REC - .18 else (.7, 0) if t < T_COR else (.3, -.95) if t < T_LEV - .34 else (.7, .5) if t < T_MOJ + .4 else (-.6, .6)
    s.ch.append(PH("np", f, face, L, R, 1, mi, oR=dict(k="pistola100", s=1.15, r=round(r + 120 * es, 1)), legIK=lg, **cu(K)))
    # el chorro: nace SIEMPRE en la boca de la pistola (mueve100.js lo pega a la mano de verdad) y acaba donde choca: valla, zapatos o vecino
    a = -math.radians(r); BOC = (.213, .043); tip = [f[0] + g[0] + BOC[0] * math.cos(a) - BOC[1] * math.sin(a), f[1] + g[1] + BOC[0] * math.sin(a) + BOC[1] * math.cos(a), npz + .02]; v = jv(t); T, vx, vy = tiro_agua(tip, a, v); of = lin(T_MOJ + .30, T_MOJ + .55, t); VZ = [X2 + .92, 1.52]; VAL = X2 + .11; yv = 9; choca = 0
    tv = (VAL - tip[0]) / max(.05, vx); yv = tip[1] + vy * tv - 4.9 * tv * tv
    if t < CLAR and tv < T: TT = tv; choca = 1
    else: TT = min(T, (VZ[0] - .10 - tip[0]) / max(.1, vx)); TT = min(TT, max(.05, tv + t - CLAR)) if CLAR <= t < T_MOJ else TT
    gr = .75 + .10 * v
    ch_ = .10 + .16 * ss(C1, J_B, t) + .20 * ss(J_B, J_C, t) + .12 * ss(T_REC, T_REC + .8, t) + .14 * ss(T_COR, T_LEV, t); s.bg.append(dict(t="charco", p=[round(X2 + .02 - .62 * ch_, 3), .012, npz + .05], rx=round(.10 + .72 * ch_, 3), rz=round(.09 + .42 * ch_, 3), s=round(t, 3)))      # charco: crece con cada fallo
    if of < 1:
        pts = []
        for k in range(8): w = TT * (of + (1 - of) * k / 7); pts.append(r3([tip[0] + vx * w, max(.03, tip[1] + vy * w - 4.9 * w * w), npz + .02 - (.45 * lin(.5, 2.4, vx * w) if not choca else 0)]))
        fin = pts[-1]; c = dict(t="chorro", pts=pts, r0=round(.024 * gr, 4), r1=round(.040 * gr + .030 * q, 3), s=round(t, 3), got=12, w=5, esp=1)
        if of == 0: c["pist"] = dict(id="np_1", d=BOC, r=round(r, 2))
        s.fx.append(c); n0 = int((t - C1) / .11)
        if t < T_MOJ:
            for k in range(max(0, n0 - 7), n0 + 1):      # salpicaduras vivas: rebotan hacia él desde la valla, o saltan de sus zapatos
                b = C1 + .11 * k - .05
                if b < T_COR - .05: fu = 1 + .5 * (J_B < b < J_C) + .8 * (b > T_REC); gotas(s, t, b, [VAL - .02, .50 + .10 * (b > T_REC), npz + .04], [-1.15 * fu, 1.0 * fu, .55], int(5 + 3 * fu), 200 + k, .62, .024, 1.1, .02)
                elif b < T_LEV - .2: gotas(s, t, b, [X2 - .60, .04, npz + .05], [-.15, 1.25, .35], 7, 200 + k, .45, .024, 1.3, .02)
                elif b < CLAR - .1 and b > T_LEV: gotas(s, t, b, [VAL - .02, .92 if b < T_LEV + .24 else 1.14, npz + .04], [-.9, 1.5, .5], 8, 200 + k, .7, .026, 1.3, .02)
    chof(s, t, J_C - .02, [X2 - .66, .02, npz + .10], .20, 1.2, .34, n=10); chof(s, t, T_REC + .10, [VAL - .06, .55, npz + .05], .17, 1.0, .30, n=9); chof(s, t, J_B + .08, [VAL - .06, .42, npz + .05], .13, 1.0, .30, n=8)
    # el vecino: lee, pasa la hoja, y le cae el agua: el periódico se le deshace en las manos
    f = [X2 + .93, 0, -.10]; me = T_MOJ + .02; ho = hop((t - C1 - 1.2) / .5) + hop((t - T_COR - .2) / .5); c = act([(C1, (0, 0, 20, 0, 0, 0)), (C1 + 1.3, (-4, -20, 34, 0, 3, 4)), (T_COR + .3, (3, 16, 20, 0, 5, -4)), (me, (0, 0, 30, 0, 4, 0)), (me + .10, (9, 34, 90, 6, 18, 8), "g"), (me + .32, (-6, -20, -20, -4, -10, -6), "d"), (me + .62, (4, 14, 40, 2, 10, 3), "o"), (me + .95, (-8, -34, 50, -6, 4, -7)), (C2, (-10, -40, 40, -7, 0, -8))], t)
    le = 1 - ss(me + .02, me + .14, t); L = mz(F(150, -200 + 30 * math.sin(t * 8), front=1), M("vz", -.30, .84, "L", c[0], front=1), le); R = mz(F(150, -220, front=1), M("vz", .30, .84 + .06 * ho, "R", c[0], front=1), le); qj = ss(me + .55, me + .8, t); L = mz(L, M("vz", -.20, .92, "L", c[0], front=1), qj); R = mz(R, M("vz", .16, .90, "R", c[0], front=1), qj); L = mz(L, F(270, -60, front=1), ss(me + .85, me + 1.05, t))
    s.ch.append(PH("vz", f, "k_contento" if t < me else "k_sorpresa" if t < me + .85 else "k_rabia", L, R, 1, (0, -.6) if t < me else (0, .6) if t < me + .3 else (0, -.8) if t < me + .8 else (-.8, -.2), oR=dict(k="diario100", s=.80, r=0) if t < me + .08 else None, tint="rgba(90,170,190,.30)" if t > me + .1 else None, **cu(c)))
    if t > me + .04:
        P = [f[0], 1.02, f[2] + .30]; s.ob += vuelan(t, me + .04, P, [0, .9, .5], 13, 91, 1.0, 1.7, .03, k="papel100", vida=2.2, g=4.5, bota=.05, s1=.5)
    chof(s, t, me, [VZ[0], 1.62, .15], .52, 1.0, .55, n=22); gotas(s, t, me + .02, [VZ[0], 1.6, .15], [.1, 1.5, .8], 26, 92, .9, .035, 2.6)
    if me + .3 < t: s.fx.append(dict(AGUA_, b=[[round(f[0] + .34 * (H(j, 4) - .5) * 1.6, 3), round(1.05 - .9 * u_, 3), f[2] + .25, .016, 0, -2] for j in range(8) for u_ in [((t * 1.7 + H(j, 8)) % 1) ** 2]]))
ENC, ENR = [74, 0, -58], -.35      # solo en este plano: el acorazado, al fondo y en la línea del cañón
# ------------------------------------------------ 10 · el cañón ya no sube más: sube el barco
def canones(t, s):
    if not visto(t, C2, T0[10] + .35): return
    s.pos["enemigo"] = ENC; s.rot["enemigo"] = [0, ENR, 0]
    a = E7; f = B(-.32, FC, -.02); K = act([(C2, (4, 14, 20, 0, 0, 4)), (T_TOP1 - .1, (7, 26, 26, 4, -4, 5)), (T_TOP1 + .12, (-7, -26, 50, -3, 9, -5), "g"), (T_TOP1 + .42, (4, 14, 20, 2, 0, 4), "o"), (T_TOP2 - .04, (6, 24, 22, 4, -4, 5)), (T_TOP2 + .14, (-7, -28, 54, -4, 10, -6), "g"), (T_TOP2 + .45, (0, 0, 20, 0, 3, -8)), (T_ASI + .1, (3, 10, 20, 0, 4, 8)), (a - .36, (0, 0, 24, 0, 0, 0)), (a - .12, (-9, -46, -36, -5, -10, -6), "d"), (a, (8, 30, 100, 4, 18, 6), "g"), (a + .30, (-10, -40, 40, -6, 0, -8), "o"), (a + .62, (4, 18, 24, 3, -4, 5), "o"), (T0[10], (-3, -10, 34, 0, 0, -4))], t)
    al = hop((t - a + .34) / .34) if t < a else 0; lg = dict(hip=[0, 0], L=[-10, 0], R=[40 * al, -190 * al], rotL=0, rotR=-14 * al, kneeOut=.4) if al > .01 else None; ca = B(1.45, 3.95 + 1.18, -1.0)
    R = mz(F(120, -60, front=1), F(190, -150, front=1), ss(C2 + .2, C2 + .5, t)); tp = hop((t - T_TOP2 - .62) / .24) + hop((t - T_TOP2 - .88) / .22); R = mz(R, F(230, -160 + 50 * tp, front=1), ss(T_TOP2 + .4, T_TOP2 + .6, t)); R = mz(R, F(160, -300, front=1), ss(a - .34, a - .1, t)); R = mz(R, F(240, -190, front=1), ss(a + .05, a + .3, t)); L = mz(F(70, 90, front=1), F(170, -120), hop((t - a + .3) / .9)); L = mz(L, F(60, 120, front=1), ss(a + .6, a + .9, t))
    s.ch.append(PH("ft", f, "k_chulo" if t < T_TOP1 + .1 or t > a - .4 else "k_preocupado", L, R, 5, (.7, .5) if t < a + 1.0 else (.4, .2), legIK=lg, pend=round(ES, 3), esc=round(ES, 2), noShadow=1, **cu(K)))
    # el flaco empuja el cañón hacia arriba con el hombro; en cada tope rebota, y con el taconazo se va rodando
    q = lin(a + .10, a + .85, t); x = .92 - .05 * hop((t - T_TOP1) / .3) - .08 * hop((t - T_TOP2) / .3) - 3.2 * q ** 1.7; f = B(x, FC, -.95); em = 1 - ss(a, a + .12, t); lg = andar(x, .9, HH["mk"])[0] if 0 < q else None
    K = act([(C2, (10, 30, 100, 3, 6, 5)), (T_TOP1 - .05, (14, 46, 30, 5, -4, 6)), (T_TOP1 + .12, (4, 0, 120, 0, 16, -3), "g"), (T_TOP2 - .30, (12, 36, 120, 4, 6, 6)), (T_TOP2, (15, 50, 26, 5, -5, 7)), (T_TOP2 + .14, (2, 0, 130, 0, 18, -5), "g"), (T_TOP2 + .6, (8, 24, 90, 3, 10, 5)), (a, (9, 26, 80, 3, 4, 5)), (a + .22, (-18, -60, 40, -9, 6, -12), "g"), (a + .8, (-15, -30, 20, -8, 0, -10))], t)
    z_ = canon(t) - 13; P = B(1.62, 3.95 + .52 + .010 * z_, -.98); va = 70 * math.sin(t * 14); L = mz(F(200, -250 + va, front=1), MP("mk", f, [P[0], P[1] + .10, P[2]], "L", K[0], front=1), em); R = mz(F(200, -250 - va, front=1), MP("mk", f, P, "R", K[0], front=1), em)
    s.ch.append(PH("mk", f, "k_esfuerzo" if t < a + .05 else "k_sorpresa", L, R, 3, (.6, .2) if t < a else (-.6, .1), legIK=lg, pend=round(ES, 3), esc=round(ES, 2), noShadow=1, **cu(K)))
    for q in (T_TOP1 + .10, T_TOP2 + .03): flare(s, t, q, B(2.35, 3.95 + 1.62, -.95), 120, .22); sacude(s, t, q, 6, 7, .3); s.ob += vuelan(t, q, B(2.35, 5.55, -1.0), [-.3, 1.6, 1.2], 6, int(q * 10), .22, 2.0, -9, k="chispa8", vida=.35)
    sacude(s, t, a, 5, 12, .3); sacude(s, t, a + .26, 12, 26, .6); polvo(s, t, a, B(-.20, 3.97, -.4), 10, .09, 101, 1.0); chof(s, t, a + .22, B(-3.95, .3, -.2), 1.6, 1.8, .7)
# ------------------------------------------------ 11 · un dedo… medio dedo… toca
def dedo(t, s):
    if not visto(t, T0[10] - .55, T_BUM + .7): return
    lp = LP(); bi = lp[0] - .245; hu = max(0, bi - (XR + .067)); a = E8 + .24; sa = ss(a, a + .10, t); rt = 0; pa = ss(T_TOCA + .10, T_TOCA + .44, t); f = B(.0 + .10 * rt, FS - .54 * (1 - pa) + .30 * rt + .10 * hop(pa), -2.50 + 1.35 * pa)
    K = act([(T0[10] - .5, (0, 0, 20, 0, 0, 0)), (T_UN, (-4, -14, 20, -3, 0, -4)), (T_DEDO + .2, (-6, -20, 26, -4, 4, -6)), (a, (-5, -16, 24, -4, 2, -5)), (a + .10, (0, 0, 60, 0, 14, 4), "g"), (a + .36, (-3, -8, 30, -2, 6, 0), "o"), (T_YLA, (-3, -12, 28, -3, 2, -4)), (T_TOCA - .16, (-7, -24, 10, -5, -4, -7)), (T_TOCA + .02, (-7, -24, 8, -5, -6, -7)), (T_TOCA + .20, (2, 4, 44, 0, 14, 2), "g"), (T_BUM, (1, 4, 40, 0, 12, 1))], t)
    ti = B((bi + XR + .067) / 2 + .004, lp[1] + .035, lp[2] + .10); en = ss(T_UN - .30, T_UN + .04, t); m = .012 * math.sin(t * 21) * visto(t, T_UN, a); dl = 150 * 1.38 / 1700; base_ = [ti[0] + m * .3, ti[1] - dl - .03 - .30 * (1 - en), ti[2]]; vo = ss(a + .10, a + .26, t); base_ = mix(base_, B(-.16, 2.02, -2.1), vo); W1 = ss(T_TOCA + .1, T_TOCA + .3, t)
    L = MP("cq", f, base_, "L", K[0], front=1); R = mz(F(60, 120), F(110, -250, front=1), W1); L = mz(L, F(110, -240, front=1), W1); sq = 1 - .5 * sa * (1 - vo); sac = 3 * math.sin(t * 40) * vo * (1 - ss(a + .3, a + .7, t))
    s.ch.append(PH("cq", f, "k_preocupado" if t < a else "k_triste" if t < a + .55 else "k_miedo", L, R, 4, (-.45, .85), oL=dict(k="dedo100", s=1.0, l=150, r=round(-4 + 24 * vo + sac, 1), an=round(sq, 3), rojo=1 if t > a else 0) if not W1 else None, noShadow=1, noCast=1, talk=None, peso=0, zBias=.6, **cu(K)))
    if visto(t, a, a + .3): flare(s, t, a, ti, 90, .24)
    y = t - T_TOCA
    if 0 <= y < .5: P = B(XR + .06, lp[1] + .03, lp[2] + .15); s.fx.append(dict(t="flare", p=r3(P), r=round(150 * (1 - y / .5) ** 1.5, 1), rot=.4, l=5))
    sacude(s, t, a - .02, 5, 9, .3)
# ------------------------------------------------ 12 · ¡BUM!
def disparo(t, s):
    if not visto(t, T_TOCA + .30, T_BUM + 2.2): return
    y = t - T_BUM; fogon(s, t, T_BUM, 2.0, .30); sacude(s, t, T_BUM, 46, 40, .9)
    if visto(t, T_BUM, T_BUM + .10): s.fx.append(dict(t="flash", a=round(.45 * (1 - y / .10), 2)))
    if y > 0: s.ex["ondaM"] = [6.5, -4.0, round(1 + 62 * eo(y / 1.9, 1.7), 2), round(1 - lin(1.0, 2.1, y), 3)]
    if y < 0 and y > -.8: s.fx.append(dict(t="sombra", y=2400, a=round(.0, 2)))
    # el fontanero, en cubierta: brazo arriba… y abajo
    f = B(.52, FC, -.30); K = act([(T_TOCA + .3, (0, 0, 10, 0, -4, 0)), (T_BUM - .24, (-5, -20, -14, -3, -8, -5)), (T_BUM - .02, (9, 36, 60, 5, 8, 7), "g"), (T_BUM + .12, (-16, -60, 70, -8, 10, -10), "g"), (T_BUM + .5, (4, 14, 20, 3, -6, 4), "o")], t); q = ss(T_BUM - .10, T_BUM - .01, t); R = mz(F(110, -440, front=1), F(250, -20, front=1), q); L = mz(F(60, 90), F(190, -160), hop((t - T_BUM) / .5))
    s.ch.append(PH("ft", f, "k_chulo", L, R, 6, (.7, .3), pend=round(ES, 3), esc=round(ES, 2), noShadow=1, **cu(K)))
    for who, x, z, d in (("mg", -3.2, -1.3, .02), ("cc", -2.6, -.7, .07)):
        a = T_BUM + d; K = act([(T_TOCA + .3, (3, 10, 30, 0, 0, 3)), (T_BUM - .2, (-4, -14, 44, 0, 4, -4)), (a, (-4, -14, 50, 0, 6, -4)), (a + .14, (-15, -60, 170, -8, 20, -10), "g"), (a + .55, (4, 10, 30, 0, -6, 4), "o")], t); q = ss(T_BUM - .35, T_BUM - .15, t); s.ch.append(PH(who, B(x, FC, z), "k_miedo", mz(F(90, 40), F(30, -330, front=1), q), mz(F(90, 40), F(30, -330, front=1), q), 4, (.7, .1), pend=round(ES, 3), esc=round(ES, 2), noShadow=1, **cu(K)))
GOLPES += []
# ------------------------------------------------ 13 · montados en la bala
def vuelo(t, s):
    if not visto(t, T_BUM + .02, T_CAE): return
    q = bq(t); P = bp(q); d = bd(q); w = lin(T_AP - .35, T_AP + .05, t) * (1 - lin(T_AP + .30, T_AP + .6, t)); s.pos["proyectil"] = P; s.rot["proyectil"] = giroY(d, 7 * (t - T_BUM) * (1 - .0 * w)); s.ex["curv"] = round(.0009 * ss(T_BUM + .5, T_BUM + 1.4, t) * (1 - ss(T_AP + .4, T_DEJA - .3, t)), 6)
    if t < T_DEJA - .05:
        CP_ = CAM[:3]; fw = [CAM[3 + i] - CAM[i] for i in range(3)]; n = math.sqrt(sum(v * v for v in fw)); fw = [v / n for v in fw]; v = (bq(t + .02) - bq(t - .02)) / .04 * 160
        # estela
        if t < T_BUM + .5: s.bg.append(dict(t="vapor92", b=[[*r3([bp(max(0, q - .0035 * k))[i] - d[i] * .7 for i in range(3)]), round(.10 + .035 * k, 3), round(.5 * (1 - k / 9), 2)] for k in range(1, 9)], col="255,240,214"))
        # la nube: se acerca, nos la comemos y queda atrás
        NB = bp(.300); b = []; dd = sum((NB[i] - CP_[i]) * fw[i] for i in range(3))
        for k in range(26): b.append([NB[0] + (H(k, 201) - .5) * 15, NB[1] + (H(k, 202) - .5) * 9, NB[2] + (H(k, 203) - .5) * 16, 2.0 + 1.8 * H(k, 204), .62])
        if dd > -9: s.bg.append(dict(t="vapor92", b=[r3(v_) for v_ in b]))
        bl = math.exp(-(dd / 3.2) ** 2)
        if bl > .03 and t < T_AP: s.fx.append(dict(t="flash", a=round(.92 * bl, 3), col="255,252,246"))
        # nubes sueltas que pasan (dan la velocidad)
        for k in range(16):
            C = bp(.34 + .60 * k / 16); r = [d[2], 0, -d[0]]; o = (3.2 + 5 * H(k, 211)) * (1 if k % 2 else -1); c = [C[0] + r[0] * o, C[1] + (H(k, 212) - .6) * 7, C[2] + r[2] * o]; z = sum((c[i] - CP_[i]) * fw[i] for i in range(3))
            qc, qp = pyr(CAM, c), pyr(CAM, P); vv = lin(260, 520, math.hypot(qc[0] - qp[0], qc[1] - qp[1])) if z > 2.5 else 1
            if 1.5 < z < 60 and vv > .02: s.bg.append(dict(t="vapor92", b=[r3([c[0] + (H(k * 9 + m, 213) - .5) * 4, c[1] + (H(k * 9 + m, 214) - .5) * 1.4, c[2] + (H(k * 9 + m, 215) - .5) * 4, 1.0 + 1.0 * H(k * 9 + m, 216), round(.5 * vv * lin(1.5, 6, z), 2)]) for m in range(6)]))
        if v > 60: s.fx.append(dict(t="velocidad", a=round(.55 * lin(60, 260, v) * (1 - w), 2), i=s.i))
        if v > 40: s.fx.append(dict(t="zoomb", k=round(.16 * lin(40, 300, v), 3), x=540, y=900))
# ------------------------------------------------ 14 · deja de masticar · cae en la merienda · mira dentro · ¡BUM!
def merienda(t, s):
    if not visto(t, T_DEJA - .62, T_BUM2 + .10): return
    f = EN(*FEE) if t < T_CAE else EN(FEE[0] - .06 * eo((t - T_CAE) / .15), 5, FEE[2]); ma = math.sin(t * 17) * (t < T_DEJA + .10); M1 = T_MERI + .28; SB = ss(T_DEJA + .16, T_CAE - .02, t); i1 = T_CAE
    K = act([(T_DEJA - .6, (3, 12, 20, 2, 0, 3)), (T_DEJA - .1, (-2, -8, 20, 0, 0, -2)), (T_DEJA + .12, (-2, -8, 16, 0, -4, -1)), (T_DEJA + .50, (-6, -20, 6, -3, -12, -5)), (i1 - .02, (-8, -30, 0, -4, -16, -6)), (i1 + .08, (-15, -40, 130, -7, 16, -12), "g"), (i1 + .34, (-6, -26, 10, -3, -8, -4), "d"), (i1 + .7, (-4, -16, 26, -2, 2, -3)), (T_MERI - .1, (-2, -10, 24, 0, 3, -1)), (M1, (4, 16, 20, 3, 6, 5)), (M1 + .42, (17, 66, 104, 9, 24, 14)), (T_BUM2 - .06, (19, 72, 112, 10, 28, 15)), (T_BUM2 + .04, (-10, -40, -60, -8, -20, -10), "g")], t)
    mo = ss(T_DEJA - .5, T_DEJA - .3, t); L = M("ee", -.26, .95, "L", K[0], front=1); L = mz(L, F(210, -260, front=1), hop((t - i1) / .5)); L = mz(L, F(120, 60, front=1), ss(i1 + .3, i1 + .6, t)); R = M("ee", .34, 1.02 - .02 * abs(ma), "R", K[0], front=1); R = mz(R, F(170, -120, front=1), hop((t - i1) / .5)); L = mz(L, M("ee", -.02, .60, "L", K[0], front=1), ss(M1 + .1, M1 + .4, t))
    face = "k_contento" if t < T_DEJA + .08 else "k_sorpresa" if t < M1 + .1 else "k_miedo"
    s.ch.append(PH("ee", f, face, L, R, 2, (.3, -.2) if t < T_DEJA + .12 else (.25, .95) if t < i1 else (.6, -.6) if t < i1 + .5 else (.9, 0) if t < T_MERI - .1 else (.75, -.95), oR=dict(k="tazaE100", s=1.0, r=round(6 * hop((t - i1) / .3), 1)), tint=f"rgba(24,20,50,{.05 + .36 * SB * (t < i1):.3f})", **{**cu(K), "head": [K[3] + 3 * ma, K[4] + 9 * abs(ma), K[5] + 1.5 * ma]}))
    if t < i1 and t > T_DEJA + .1:      # la sombra redonda crece en el mantel y la cubierta
        s.fx.append(dict(t="sombra", y=round(2300 - 1200 * SB), a=round(.35 * SB, 2), inv=1))
    f = EN(FKW[0] - .10 + .14 * eo((t - i1) / .15) * (t > i1), 5, FKW[2]); K = act([(T_DEJA - .6, (2, 8, 20, 0, 0, 2)), (T_DEJA + .4, (-3, -10, 20, 0, -8, 4)), (i1, (-3, -10, 20, 0, -10, 4)), (i1 + .10, (20, 76, 140, 9, 16, 14), "g"), (i1 + .40, (5, 20, 10, 3, -8, 4), "d"), (T_MERI, (3, 10, 26, 0, 2, 2)), (M1 + .16, (-4, -16, 20, -3, 4, -5)), (M1 + .55, (-15, -58, 90, -9, 22, -13)), (T_BUM2 - .05, (-17, -64, 100, -9, 26, -14)), (T_BUM2 + .04, (8, 30, -60, 6, -20, 8), "g")], t)
    s.ch.append(PH("kw", f, "k_orgullo" if t < T_DEJA + .3 else "k_miedo", mz(F(40, 120), F(160, -260, front=1), max(hop((t - i1) / .6), 0)), M("kw", .30, 1.20, "R", K[0], front=1), 2, (-.7, -.1) if t < T_DEJA + .3 else (-.4, .9) if t < i1 else (-.7, -.7) if t < i1 + .5 else (-.9, .1) if t < T_MERI + .1 else (-.7, -.95), oR=dict(k="bandeja100", s=1.0), **cu(K)))
    H0 = EN(5.5, 5.05, 2.75); y = t - i1
    if y >= 0:
        s.ob += vuelan(t, i1, [H0[0], 5.7, H0[2] + .2], [0, 4.6, 1.6], 11, 121, .8, 3.4, 5.03, k="astilla3", vida=1.0, bota=.2); humo(s, t, i1, [H0[0], 5.2, H0[2] + .2], [0, 1.0, .4], 7, 122, 1.0, .3, .9, .6, 1.2, "polvo3")
        for j in range(12):      # pasteles y porcelana por los aires
            u = y - .02 * j / 12
            if 0 < u < 1.0: p = cae([H0[0] + (H(j, 1) - .5) * .5, 5.95, H0[2] + .2], [(H(j, 2) - .5) * 4.4, 3.4 + 2.4 * H(j, 3), .6 + 1.2 * H(j, 4)], u)
            else: continue
            if p[1] > 5.05: s.ch.append(dict(id=f"pas_{j}", who="ee", svgx=dict(k="obj", o=dict(k="pastel100" if j % 2 else "tazaE100", s=.55 if j % 2 else .75, r=round(u * 500 * (1 if j % 2 else -1)) % 360)), foot=r3(p), pivot=[0, 0], noShadow=1, noCast=1, zBias=2))
        if y < .10: s.fx.append(dict(t="flash", a=round(.5 * (1 - y / .10), 2)))
    sacude(s, t, i1, 34, 44, .7)
    if t > T_BUM2 - .02: s.fx.append(dict(t="flash", a=round(.9 * lin(T_BUM2 - .02, T_BUM2 + .06, t), 2), col="255,226,170"))
# ------------------------------------------------ 15 · el que se hunde es él
def hundido(t, s):
    if not visto(t, T_BUM2, T0[13] + .55): return
    y = t - T_BUM2; C = EN(7.2, 5, .5); s.fx.append(dict(t="flash", a=round(.9 * (1 - lin(.05, .32, y)), 2), col="255,226,170")) if y < .32 else None
    if y < 1.5:
        if y < .4: s.bg.append(dict(t="boca", p=r3([C[0], 6.5, C[2]]), r=round(7.5 * (1 - .5 * y), 2), ang=-pi / 2))
        s.ob += vuelan(t, T_BUM2, C, [-1.5, 13, 9], 22, 131, 3.0, 11, -.2, k="tabla3", vida=1.7, s1=2.0); humo(s, t, T_BUM2 + .03, [C[0], 5.5, C[2] + 1], [0, 9, 1], 14, 132, 1.8, 3.0, 8.0, .85, 5)
    humo(s, t, T_BUM2 + .5, [C[0], 6, C[2]], [1, 12, 0], 10, 133, 3.6, 3, 8, .55, 4) if y > .5 else None
    sacude(s, t, T_BUM2, 40, 46, .9); w = .05 * math.sin(t * 2.4); LA = T_BUM2 + 1.02; OX = 9.0
    chof(s, t, LA, [41.15 + OX, 0, -97.6], 1.1, 1.5, .7, n=26); chof(s, t, LA + .26, [43.1 + OX, 0, -99.6], .8, 1.3, .6, n=20)
    q = lin(T_BUM2 + .34, LA, t); f = [41.15 + OX, -.96 + w, -98.0]; f = mix([51.9, 4.0, -102.4], f, q) if q < 1 else f; f[1] += 6.5 * q * (1 - q) if q < 1 else -.42 * hop((t - LA) / .5); K = act([(LA, (-8, 0, 0, 0, 0, 0)), (LA + .2, (8, 0, 60, 4, 16, 5), "g"), (LA + .6, (-4, 0, 0, -3, -4, -4), "o"), (T_HUND, (4, 0, 10, 2, 4, 6)), (T_EL - .1, (-5, 0, 0, -3, 0, -5)), (T_EL + .3, (3, 0, 14, 2, 10, 4)), (T_V + 1, (-3, 0, 0, 0, 6, -3))], t); gi = -7 + 6 * math.sin(t * 1.9)
    dn = q >= 1; pon = s.ch.append if y > .40 else (lambda c: None); pon(PH("ee", f, "k_sorpresa" if t < LA + .5 else "k_triste", M("ee", -.02, 1.02, "L", K[0], front=1), M("ee", .40, 1.02, "R", K[0], front=1), 3, (.2, .6) if t < LA + .6 else (.6, .3) if t < T_EL else (0, -.1), oR=dict(k="sombrilla100", s=1.5, r=round(gi, 1)), agua=.06 if dn else None, hondo=.25 if dn else None, aguaCol="60,132,142" if dn else None, noShadow=1, noCast=1, peso=0, legIK=patas(math.sin(t * 11), 1.2) if not dn else None, **cu(K)))
    q = lin(T_BUM2 + .36, LA + .26, t); dn = q >= 1; f = [43.15 + OX, -1.02 - .8 * w, -100.2]; f = mix([53.1, 3.5, -101.4], f, q) if q < 1 else f; f[1] += 8.5 * q * (1 - q) if q < 1 else -.40 * hop((t - LA - .26) / .5); pon(PH("kw", f, "k_miedo" if t < LA + .8 else "k_orgullo", F(140, -120 + 40 * math.sin(t * 5), front=1), M("kw", .28, 1.30, "R", 0, front=1), 3, (-.7, .1), oR=dict(k="bandeja100", s=1.0, r=round(5 * math.sin(t * 2.2), 1)), agua=.06 if dn else None, hondo=.25 if dn else None, aguaCol="60,132,142" if dn else None, noShadow=1, noCast=1, peso=0, lean=round(4 * math.sin(t * 2.1), 2), legIK=patas(math.sin(t * 12 + 1), 1.2) if not dn else None))
# ------------------------------------------------ 16 · agarrado a la puerta: «Ahora… ponlo recto»
def remate(t, s):
    if t < T_V - .1 + .25: return
    pu = 70 + 5 * math.sin(t * 2.3) + 5 * tiron(t, T_PUE, 1, 2, 7); s.ex["puerta"] = round(pu, 2); s.pos["piano"] = [-60, 0, 0]; a = math.radians(pu); po = [1.0 + .72 * math.cos(a) + .10 * math.sin(a) * 0, 2.42 + .10, -3.08 + .72 * math.sin(a) + .06]; k = B(*po)
    pat = math.sin(t * 7.5) * (.45 + .55 * hop((t - T_PUE + .3) / .9)); ro = 57 + 5 * math.sin(t * 2.9) + 7 * tiron(t, T_PUE + .1, 1, 2, 8) - 5 * hop((t - T_MUY) / .5) + 16 * tiron(t, T_FIN + .60, 1, 1.6, 9) + 5 * ss(T_FIN + .55, T_FIN + .85, t); r = math.radians(ro); D = 1.88; f = [k[0] - math.sin(r) * D, k[1] - math.cos(r) * D, k[2] + .12]; g = act([(T_MUY - .1, (0, 0, 0)), (T_MUY + .12, (0, 8, -5), "o"), (T_MUY + .5, (2, -2, 3)), (T_AHORA - .1, (0, 0, 0)), (T_AHORA + .12, (0, 10, -6), "o"), (T_PON, (0, 0, 2)), (T_PON + .16, (0, 12, -7), "g"), (T_FIN, (0, 2, 0)), (T_FIN + .5, (-2, 8, 5))], t)
    s.ch.append(PH("cq", f, "k_miedo" if t < T_PUE + .1 else "k_preocupado", M("cq", -.07, D + .02, "L", 0, front=1), M("cq", .07, D - .04, "R", 0, front=1), 5, (-.4, -.6) if t < T_FIN + .20 else (0, 0), rot=ro, noShadow=1, noCast=1, head=[g[0], g[1], -22 + g[2]], legIK=dict(hip=[0, 0], L=[round(-26 - 60 * pat, 1), round(-50 - 60 * max(0, pat), 1)], R=[round(30 - 60 * pat, 1), round(-50 - 60 * max(0, -pat), 1)], rotL=round(24 - 12 * pat, 1), rotR=round(24 + 12 * pat, 1), kneeOut=.3), talk=habla(t, T_MUY, T_FIN), libre=[[*r3(k), .22]], peso=0, cuerpo=.4, zBias=.5, tras=1, tumba=.8))
    en = T_PON + .10; q = ss(T_AHORA - .30, T_AHORA + .10, t); SUE = T_FIN + .66; ce = T_FIN + .55; re = ss(ce + .06, ce + .62, t); f = B(-1.12 - .46 * re, FS, -.55); br_ = math.sin((t - ce) * 21) * visto(t, ce, TOT + 1) * (1 - ss(ce + .6, ce + .8, t)); lgf = dict(hip=[0, 0], L=[round(-34 * re + 26 * br_, 1), round(-34 * max(0, br_), 1)], R=[round(30 * re + 26 * br_, 1), round(-34 * max(0, -br_), 1)], rotL=0, rotR=0, kneeOut=.4) if t > ce else None; K = act([(T_V, (4, 16, 24, 2, 0, 3)), (T_PUE, (-3, -12, 30, 0, 0, -3)), (T_MUY + .1, (5, 20, 20, 4, -4, 6), "o"), (T_MUY + .7, (-3, -12, 36, -2, 2, -3)), (T_AHORA - .3, (4, 14, 60, 3, 8, 4)), (T_AHORA + .10, (-6, -24, -6, -4, -6, -5), "o"), (T_PON, (-3, -10, 20, -2, 0, -4)), (en + .16, (4, 14, 30, 6, 10, 12), "o"), (T_FIN + .12, (4, 14, 34, 6, 12, 13)), (T_FIN + .30, (-2, -8, 24, 0, -3, 0), "o"), (ce + .02, (-1, -4, 30, 0, 2, 2)), (ce + .20, (15, 56, 70, 8, 10, 10), "g"), (ce + .42, (-12, -40, 40, -6, -6, -8), "o"), (ce + .66, (4, 14, 60, 2, 8, 3), "o"), (TOT, (0, 0, 40, 0, 3, 0))], t)
    R = mz(F(95, 30), M("ft", .56, .74 + .03 * hop((t - en) / .3), "R", K[0], front=1), q); L = mz(F(60, 100), F(230, -200 + 60 * br_, front=1), ss(ce + .04, ce + .20, t) * (1 - ss(ce + .62, ce + .80, t))); R = mz(R, F(230, -200 - 60 * br_, front=1), ss(SUE, SUE + .14, t) * (1 - ss(ce + .62, ce + .80, t))); s.ch.append(PH("ft", f, "k_chulo" if t < T_AHORA - .1 or t > T_FIN + .85 + .55 else "k_preocupado" if t < ce else "k_sorpresa", L, R, 7, (.8, .3) if t < T_PON else (.7, -.4) if t < T_FIN + .14 else (0, 0), oR=dict(k="volante101", s=round(.5 + 1.0 * ss(T_AHORA - .16, T_AHORA + .06, t), 3), r=round(12 - 22 * q + 14 * golpe(t, T_AHORA + .10, 4, 13) + 18 * hop((t - en) / .5), 1), q=1 if t > en else 0) if T_AHORA - .16 < t < SUE else None, legIK=lgf, pend=round(ES, 3), esc=round(ES, 2), noShadow=1, **cu(K)))
    for n, a, z, x0 in (("silla2", T0[13] + .92, .30, 1.6), ("taza2", T_MUY + .22, -1.2, 1.7)):      # aún quedaba algo por resbalar
        x = desl(t, a, .95, x0, -3.4); s.pos[n] = [x, FS + (.04 * abs(math.sin(x * 9)) if n == "silla2" else .01), z] if a < t < a + .95 else [-60, 0, 0]; s.sc[n] = [.85] * 3 if n == "silla2" else [1] * 3; s.rot[n] = [0, .5 - x * .5, .12 * math.sin(x * 8)] if n == "silla2" else [0, x * 7, 0]
    sacude(s, t, T_PUE + .02, 4, 8, .3); sacude(s, t, T_FIN + .58, 12, 24, .6); sacude(s, t, T_AHORA + .02, 6, 8, .2)
    remate2(t, s, f, en, SUE)
def remate2(t, s, f, en, SUE):   # el trozo que se le cae al sacarla… y la rueda, que se escapa rodando y acaba girando donde empezó el vídeo
    y = t - en - .02; W0 = [f[0] + .74, f[1] + 1.06, f[2] + .12]
    if y > 0:
        g = 9.8; h = W0[1] - B(0, FS, 0)[1] + .30; t1 = (1.6 + math.sqrt(1.6 ** 2 + 2 * g * h)) / g
        if y < t1: P = [W0[0] + .35 * y, W0[1] + 1.6 * y - g / 2 * y * y, W0[2]]; a = 300 * y
        else: z = y - t1; b = hop(z / .26) * .16 + hop((z - .26) / .18) * .05; x = f[0] + .74 + .35 * t1 - 1.5 * max(0, z) ** 1.35; P = [x, B(Bi([x, 0, 0])[0], FS, 0)[1] + .10 + b, W0[2] + .10]; a = 300 * t1 + 420 * z
        if t < T_FIN + 1.1: s.ch.append(dict(id="trozo_1", who="ft", svgx=dict(k="obj", o=dict(k="trozo101", s=1.5, r=round(-a, 1))), foot=r3(P), pivot=[0, 0], noShadow=1, noCast=1, peso=0, zBias=.8))
    u = (t - SUE) / (TOT - SUE)
    if u > 0:
        cam = list(CAM); k = ss(0, 1, u); kx = u ** 1.7; ky = min(1, u * 1.15) ** .8; A = [f[0] + .56 + .46 * 0, f[1] + .74 + .33, f[2] + .10]; Z = W(cam, 330, 2.45, 0); q0 = pyr(cam, A); Zf = 2.85; d0 = base(cam)[4] / q0[2]; z = d0 + (Zf - d0) * k ** .8; X = q0[0] + (350 - q0[0]) * kx; Yp = q0[1] + (1580 - q0[1]) * ky - 150 * hop(min(1, u * 2.4)) - 70 * hop(lin(.62, .92, u)); p, F_, R_, U_, K_ = base(cam); P = [p[i] + F_[i] * z + R_[i] * (X - 540) * z / K_ - U_[i] * (Yp - 960) * z / K_ for i in range(3)]
        s.ch.append(dict(id="rueda_1", who="ft", svgx=dict(k="obj", o=dict(k="volante101", c=1, q=1, s=1.5, r=round(-12 - 640 * u ** 1.15, 1))), foot=r3(P), pivot=[0, 0], noShadow=1, noCast=1, peso=0, zBias=1.2))
