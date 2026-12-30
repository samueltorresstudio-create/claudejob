# escenas94.py — lo que pasa en cada sitio (lo carga video94.py). Cada función añade a s: ch, fx, bg, ob, hide, offs, rot, sc, pos, suelo.
UP = lambda a=0: (F(170 + 18 * a, -420 + 30 * a, front=1), F(175 - 18 * a, -430 - 30 * a, front=1))
def suelto(k, id_, P, r, sc=1.0, **q): return dict(who="fl", id=id_, svgx=dict(k="obj", o=dict(k=k, s=sc, r=0, **q)), foot=r3(P), rot=round(r, 1), pivot=[0, 0], H=1.34, noShadow=True, noCast=True, zBias=.25)
def zaran(t): return sum(sg * hop((t - a) / .27) for a, sg in ZAR)   # el sargento lo zarandea: tirón y empujón, con pausas distintas
ZAR = [(T_NO + .02, 1), (T_NO + .24, -1), (T_NO + .50, .7), (T_NO + .74, -.6), (T_RAS - .05, 1), (T_RAS + .17, -.9), (T_RAS + .42, .6), (T_TU + .10, 1), (T_TU + .32, -.8)]
# ------------------------------------------------ 1-3 · el parapeto, de día
def dia(t, s):
    if t > T_NOC + .7: return
    fuera = t > T_TI + .75
    # --- cañonazos enemigos ---
    fuego(s, t, -.05, 3); fuego(s, t, T_B1 + .55, 1, .8)
    for a, i in zip(T_FUE, IFU): fuego(s, t, a, i, 1.15); sacude(s, t, a, 7, 9, .35)
    for a, i in ((T_NO + .35, 2), (T_MU + .10, 4), (T_ES + .15, 0), (T_DEM + .25, 3)): fuego(s, t, a, i)
    VU = [(.12, T_B1, [GX[3], 6.7, -21.0], [.66, .05, 1.95], 1.1, .85), (T_FUE[0] + .05, T_FUE[0] + .85, [GX[1], 6.7, -21.0], [3.25, .1, -.35], 1.3, .8), (T_FUE[1] + .05, T_FUE[1] + 1.05, [GX[3], 6.7, -21.0], [-.28, 1.05, 6.6], 1.6, 0), (T_MU - .55, T_MU + .12, [GX[2], 6.7, -21.0], [-2.35, .1, -.9], 1.2, .9), (T_DEM + .30, T_DEM + .95, [GX[3], 6.7, -21.0], [2.75, 2.3, 6.5], 1.0, 0)]
    for a, b, A, B, h, k in VU:
        if a <= t < b: s.ob.append(bala(arco(t, a, b, A, B, h), [t * 7, 0, 0], 1.25))
        if k: estalla(s, t, b, B, k); sacude(s, t, b, 15 * k, 18 * k)
    # --- el flojo: vacía el barril; el sargento lo levanta y él sigue vaciando ---
    if t < T_TI + .8:
        cre = keys([(0, .80), (T_CIN, 1.02), (T_SUE, 1.10), (T_TI, 1.10)], t); s.sc["polvF"] = [round(cre, 3)] * 3; s.pos["polvF"] = PILA
        lv = eo((t - T_AG - .06) / .22) * (1 - ss(T_SUE, T_SUE + .14, t)); mv = ss(T_AG + .02, T_AG + .35, t); f = mix(FA, FB, mv); f[1] = .25 * lv; sh = 0
        for a in (T_NO + .02, T_NO + .42, T_RAS + .05, T_TU + .05, T_TU + .35): sh += hop((t - a) / .24)
        sv = zaran(t); f[0] += (.02 * sh + .17 * sv) * lv; cai = hop((t - T_SUE - .12) / .30); gol = [.30, .95, 1.55, 2.15, T_UN, T_CIN + .5, T_CIN + 1.1, T_NO + .3, T_RAS + .3, T_TU + .4]; q = max(hop((t - a) / .32) for a in gol); k = {}
        mirab = ss(T_UN - .05, T_UN + .15, t) * (1 - ss(T_UN + .55, T_UN + .75, t)); esq = hop((t - T_FUE[1] - .50) / .55); lean = 5 + 3 * q - 13 * lv - (2 * sh - 9 * sv) * lv + 4 * cai - 15 * esq - 5 * mirab; ang = 104 + 20 * q + 14 * lv - 62 * mirab + 34 * ss(T_UN + .60, T_UN + .85, t) * (1 - lv); b = mix(mix([.47 + .02 * q, .87 + .06 * q], [.42, 1.00], mirab), [.27, .50 + .04 * q], lv)
        R = M("fl", *b, "R", lean, front=1); t2 = math.radians(ang); L = M("fl", b[0] - .125 * math.sin(t2) - .015, b[1] - .125 * math.cos(t2) + .02 + .07 * q, "L", lean, front=1); L = mz(L, F(130, 60 + 40 * math.sin(t * 6), front=1), ss(T_AG - .04, T_AG + .36, t) * (1 - ss(T_SUE, T_SUE + .3, t)))
        chorro = .35 + .65 * (1 - ss(T_CIN, T_AG, t)); face = "k_chulo"; mi = (.45, .75); hd = [2 * q + 4 * mirab, 4 * q + 5 * mirab, 5 + 3 * q - 7 * lv - 9 * esq]; tk = None; oR = dict(k="barrilP", s=1.0, ang=round(ang, 1), l=round(max(60, (b[1] + f[1] - .40 * cre) * 1700 / HH['fl'] - 40)) if mirab < .25 else 0, w=round(chorro, 2))
        if lv > .05: k["legIK"] = patas(math.sin((t - T_AG) * 6.2) * lv, 1.5); k["air"] = f[1]
        if t > T_SUE + .10:   # suelta el barril, coge un puñado, lo mide y tira la mitad
            u = ss(T_SUE + .10, T_SUE + .42, t); g = ss(T_ES - .10, T_ES + .22, t); m = ss(T_DEM - .20, T_DEM + .15, t); w = hop((t - T_DEM - .18) / .30) + hop((t - T_DEM - .50) / .30); z = ss(T_DEM + .75, T_DEM + .95, t); lean = 5 + 7 * u * (1 - g) + 2 * w - 7 * z
            dx, dy = keys([(T_SUE + .1, .47), (T_SUE + .42, .44), (T_ES + .22, .44), (T_DEM + .15, .47), (T_DEM + .75, .47), (T_DEM + .95, .30)], t), keys([(T_SUE + .1, .87), (T_SUE + .42, .50), (T_ES - .10, .50), (T_ES + .22, .92), (T_DEM + .15, 1.02), (T_DEM + .75, 1.02), (T_DEM + .95, 1.42)], t) - .07 * w
            R = M("fl", dx, dy, "R", lean, front=1); L = mz(L, F(150 + 60 * w, 60 - 160 * w, front=1), u); hd = [4 * u, 3 + 5 * w, 8 - 4 * z]; tk = habla(t, T_ES, ult(2)); oR = dict(k="punado", s=.62, l=round(max(60, (dy - .36) * 1700 / HH["fl"] / .62 - 20))) if T_SUE + .42 < t < T_DEM + .85 else None
            s.ob += vuelan(t, T_DEM + .84, [f[0] + .25, 1.45, f[2]], [-1.5, 2.2, -.5], 16, 33, .9, 1.0, k="polvo94", s1=1.2)
            if T_SUE + .10 < t < T_TI + .7: v = t - T_SUE - .10; x = -.02 - 1.35 * eo(v / 1.1, 2); y = max(.10, .87 + 1.0 * v - 6.5 * v * v) if v < .55 else .10 + .13 * hop((v - .55) / .28); s.ch.append(suelto("barrilD", "barrilito", [x, y, .30], -88 - 420 * eo(v / 1.1, 2)))
        s.ch.append(PH("fl", f, face, L, R, 1, mi, lean=lean, head=hd, talk=tk, squash=.10 * cai, oR=oR, fijo=True, **k))
    # --- el sargento ---
    if T_SA - .1 < t < T_TI + .8:
        x = keys([(T_SA - .1, 3.3), (T_AG - .02, SB[0]), (T_SUE + .1, SB[0]), (T_SUE + .45, .80), (T_TI - .55, .80), (T_TI - .22, .62)], t); z = keys([(T_AG, SB[2]), (T_SUE + .1, SB[2]), (T_SUE + .45, .15), (T_TI - .55, .15), (T_TI - .2, -.05)], t); f = [x, 0, z]; k = {}; corre = t < T_AG - .04
        if corre: lg, br = anda(-x * .85, 1, 1.36); k["legIK"] = lg; f[1] = .05 * br * br; L = F(120 - 40 * br, -160 + 90 * br); R = F(120 - 40 * br, -160 - 90 * br); lean = -13; face = "k_rabia"; mi = (-.8, .1); hd = [-6, 0, -4]; tk = None
        elif t < T_SUE + .12:
            fl = s.ch[-1]; tira = eo((t - T_AG + .02) / .14); sv = zaran(t); lean = -10 + 5 * lv - 1.5 * sh + 2 * sv; f[0] += .05 * sv; cu = HP(fl["foot"], .03, 1.07, fl["lean"]); L = mz(F(150, -200, front=1), MP("sa", f, cu, "L", lean, front=1), tira); w = sum(hop((t - a) / .30) for a in (T_NO, T_NO + .45, T_RAS - .1))
            R = F(200 + 40 * w, -210 - 200 * w, front=1); u = ss(T_MU - .15, T_MU + .06, t); R = mz(R, M("sa", .36, 1.42 + .05 * hop((t - T_MU - .1) / .3), "R", lean, front=1), u); u2 = ss(T_TU - .08, T_TU + .12, t); p = hop((t - T_TU - .10) / .26) + hop((t - T_TU - .42) / .26); R = mz(R, M("sa", -.16, .60 - .08 * p, "R", lean, front=1), u2)
            face = "k_rabia"; mi = (-.7, -.05) if t < T_MU or t > T_TU else (.3, -.6); hd = [-4 * w, 6 * w - 3, -5 + 8 * u * (1 - u2)]; f[1] = .05 * hop((t - T_NO) / .25) + .07 * hop((t - T_MU - .14) / .28); tk = habla(t, T_NO, ult(1))
        elif t < T_TI - .60: u = ss(T_SUE + .1, T_SUE + .35, t); d = ss(T_DEM - .05, T_DEM + .15, t); n = hop((t - T_DEM - .2) / .4); v = ss(T_SUE + .10, T_SUE + .42, t); w = hop((t - T_SUE - .50) / .5) + hop((t - T_SUE - 1.05) / .5); L = mz(F(130, -120 - 150 * w, front=1), F(-150, -330, front=1), d); R = mz(F(170, -200 - 130 * w, front=1), F(140, 60, front=1), d); L = mz(M("sa", -.50, .98, "L", front=1), L, v); R = mz(M("sa", -.16, .60, "R", front=1), R, v); face = "k_sorpresa" if t < T_DEM - .05 else "k_dolor"; mi = (-.7, .3); hd = [0, 8 * d - 5 * n, -6 * d + 5 * math.sin(t * 5) * d]; lean = -5 + 8 * u - 5 * d - 4 * w * (1 - d); hd = [hd[0], hd[1] + 5 * w * (1 - d), hd[2] - 6 * w * (1 - d)]; tk = None
        else:   # «¡trae!»: le pega fuego él mismo
            u = ss(T_TI - .55, T_TI - .10, t); b = ss(T_TI, T_TI + .10, t); lean = 3 + 7 * u - 14 * b; R = mz(F(170, -250, front=1), MP("sa", f, [1.00, 1.10, -.50], "R", lean, front=1), u); L = mz(F(60, 0), F(-120, -260, front=1), u); face = "k_rabia" if t < T_TI + .1 else "k_sorpresa"; mi = (.7, .2); hd = [3 * u, 4 - 14 * b, 5 * u]; f[1] = .16 * hop((t - T_TI) / .34); tk = None; k["oR"] = dict(k="botafuego", s=.60, r=round(6 * u))
        s.ch.append(PH("sa", f, face, L, R, 1, mi, lean=lean, head=hd, talk=tk, fijo=bool(not corre and T_AG + .1 < t < T_SUE or t > T_TI - .4), **k)); polvo(s, t, T_AG - .06, [SB[0], .05, SB[2]], 10, .09, 62); polvo(s, t, T_SUE + .12, [FB[0], .05, FB[2]], 10, .09, 63)
    # --- el cañón y su disparo a tope ---
    y = t - T_TI; rec = .62 * min(1, max(0, y) * 28) * math.exp(-max(0, y) * 2.2) if y > 0 else 0; s.pos["canonF"] = [CAN[0], .10 * hop(y / .26), CAN[2] + rec]; s.rot["canonF"] = [-.10 * hop(y / .26), pi + .05, 0]; s.rot["canonF_ruI"] = s.rot["canonF_ruD"] = [-rec / .68, 0, 0]
    B = [CAN[0], 1.12, -3.0]
    if 0 <= y < .16: s.ob += [dict(k="chispa3", p=r3([B[0], B[1] + .02 * j, B[2] - .34 * j]), s=round((2.6 - .3 * j) * (1 - y / .2), 2), o=1) for j in range(5)]; s.flash = 12 * (1 - y / .16); s.fp = B
    humo(s, t, T_TI, B, [0, .2, -2.6], 12, 40, 1.7, .5, 2.0, .9, .9); sacude(s, t, T_TI, 22, 26); flare(s, t, T_TI, B, 210, .22, 6)
    if t > T_TI - .30 and t < T_TI: s.ob.append(dict(k="chispa3", p=[CAN[0], 1.44, CAN[2] + .42], s=round(.25 + .16 * math.sin(t * 40) ** 2, 2), o=1))
    if 0 <= y < T_H1 - T_TI: s.ob.append(bala(arco(t, T_TI, T_H1, B, [CLAV[1][0], CLAV[1][1], ZF + .1], 2.1), [y * 9, 0, 0], 1.15))
# ------------------------------------------------ 4 · el general desayuna; las balas se clavan debajo
def desayuno(t, s):
    if t < T_TI + .55: return
    for a, (x, y) in ((T_H1, CLAV[1]), (T_H2, CLAV[0])):
        sacude(s, t, a, 9, 14, .45); polvo(s, t, a, [x, y, ZF + .45], 14, .13, 71, 1.2, PIEDRA); s.ob += vuelan(t, a, [x, y, ZF + .35], [0, 2.4, 2.2], 15, 72, .55, 3.0, k="piedra94", s1=.9, vida=1.1)
    if visto(t, T_H2 - .42, T_H2): s.ob.append(bala(arco(t, T_H2 - .42, T_H2, [-9.0, 3.6, -14.5], [CLAV[0][0], CLAV[0][1], ZF + .1], .5), [t * 9, 0, 0]))
    if t > T_NOC + .55: return
    f = [-9.05, AY, -23.45]; h = hop((t - T_H1) / .26) * .06 + hop((t - T_H2) / .26) * .06; f[1] += h
    m = max(hop((t - a) / .62) for a in (T_TI + .70, T0[3] + 1.25, T_CADA - .25)); b = ss(T_H2 + .05, T_H2 + .30, t) * (1 - ss(T_AHI + .05, T_AHI + .30, t)); c = ss(T_AHI + .0, T_AHI + .30, t); y2 = hop((t - T_AHI - .45) / .7)
    R = mz(M("gv", .56, .95, "R", front=1), M("gv", .20, 1.16, "R", front=1), m); R = mz(R, F(230, -60 + 30 * math.sin(t * 5)), b); R = mz(R, F(170, 60), c); lean = 3 * math.sin(t * 2.1) + 7 * b - 4 * c
    L = mz(F(80, 40), F(70, -20, front=1), b); L = mz(L, M("gv", -.34 + .20 * y2, 1.32 - .10 * y2, "L", front=1), c); hd = [3 * math.sin(t * 2.1), 7 * m + 13 * b - 9 * y2, 4 * math.sin(t * 2.6) - 5 * b + 4 * y2]
    s.ch.append(PH("gv", f, "k_contento" if t < T_H2 + .15 or t > T_AHI + .1 else "k_chulo", L, R, 1, (-.05, .85) if b > .5 else (.2, .1), lean=lean, head=hd, squash=.04 * hop((t - T_H1 - .2) / .2) + .03 * m, oR=dict(k="pata", s=1.05, r=round(8 - 34 * m)), oL=dict(k="copon", s=.95, r=round(18 * y2)) if t > T_AHI - .12 else None, zBias=.1))
    y = hop((t - T_H1 - .03) / .38) + hop((t - T_H2 - .03) / .38); m = math.sin(t * 10) * (y > 0); n = ss(T_H1, T_H1 + .15, t); s.ch.append(PH("e3", [-7.85, AY + .34 * y, -24.25], "k_contento" if t < T_H1 else "k_miedo", mz(F(80, 40), mz(F(-30, -260, front=1), F(180, -380 + 40 * m), min(1, y * 1.5)), n), mz(F(80, 60), mz(F(-30, -260, front=1), F(180, -380 - 40 * m), min(1, y * 1.5)), n), 0, (-.3, .5), lean=6 * m - 5 * n * (y == 0) + 2 * math.sin(t * 5), head=[0, 6 * n, 4 * math.sin(t * 5)], air=.34 * y, zBias=.1))
    s.pos["mesaG"] = [-10.6, AY + .02 + .03 * hop((t - T_H1) / .2) + .03 * hop((t - T_H2) / .2), -24.0]
for a in (T_H1, T_H2): GOLPES.append(dict(quien="gv_1", t=round(a, 3), tipo="casco", fuerza=.45))
GOLPES += [dict(quien="sa_1", t=round(T_MU + .13, 3), tipo="casco", fuerza=.5), dict(quien="sa_1", t=round(T_TI + .02, 3), tipo="casco", fuerza=1.0)]
# ------------------------------------------------ 5 · de noche, cuesta arriba, tirando con una cuerda
def cuelga(a): return [.52 * math.sin(a), 1.0 - .52 * math.cos(a), -.92]
def noche(t, s):
    if not visto(t, T_NOC + .30, T_ESQ + .55): return
    a = drag(t); v = (drag(t + .04) - a) / .04; f = cuesta(a, -.22 + .10 * min(0, a)); res = hop((t - T_LLE - .42) / .62); quieto = ss(T_LLE + .82, T_LLE + .98, t) * (1 - ss(T_LLE + 1.32, T_LLE + 1.5, t)); pun = ss(T_LLE + 1.32, T_LLE + 1.5, t); br = math.sin(a * 7.5)
    c = cuesta(a - 2.15, -.66); s.sc["farolF"] = [1.35] * 3; s.suelo["canonF"] = [c[0], c[2], round(-.744 + .10 * math.sin(a * 2.4) + .10 * res, 3)]; s.rot["canonF_ruI"] = s.rot["canonF_ruD"] = [-a / .68, 0, 0]
    ph = .16 * math.sin(t * 4.6) + .42 * golpe(t, T_LLE + .45, 1.6, 7.5); s.pos["farolF"] = cuelga(ph); s.rot["farolF"] = [0, 0, ph]
    lean = 9 * math.sin(a * 3.7) * (1 - quieto) + 12 * res; f[1] += .045 * br * br * (1 - quieto); lg, _ = pasos(a * 1.25, 1.34)
    if res > .05: lg = dict(hip=[0, 40 * res], L=[-60 - 90 * res, 0], R=[60 + 190 * res, round(-30 * res)], rotL=0, rotR=round(24 * res), kneeOut=.4)
    if quieto > .3: lg = dict(hip=[0, 0], L=[0, 0], R=[round(80 * quieto), round(-150 * quieto)], rotL=0, rotR=round(-14 * quieto), kneeOut=.5)
    tir = .05 * br * br; h1 = [-.07, .775 - tir * .5]; h2 = [.06, .865 - tir * .5]; f[1] += -.05 * res
    face = "k_esfuerzo" if t < T_LLE + .80 else "k_preocupado" if t < T_LLE + 1.45 else "k_chulo"; hd = [5 * math.sin(a * 3.7), 9 - 6 * quieto + 6 * res, 6 * math.sin(a * 3.7) - 7 * quieto]
    s.ch.append(PH("fl", f, face, M("fl", *h1, "L", front=1), M("fl", *h2, "R", front=1), 2, (.8, .1) if quieto > .2 or pun > .5 and t < T_LLE + 2.0 else (0, .3), lean=lean, head=hd, legIK=lg, fijo=True, squash=.05 * res))
    # UNA sola cuerda: del travesaño del cañón, cruzada por el pecho, hasta el hombro; los dos puños la agarran (tensa al tirar, se afloja al resbalar)
    an = cuesta(a - .50, -.74, .27)
    s.fx.append(dict(t="cuerda94", de="fl_2", ctl=[r3(an), dict(c=[-.17, .76]), dict(m="L"), dict(m="R"), dict(c=[.15, 1.04])], baja=round(.03 + .09 * res + .05 * quieto, 3), w=.042, sag=[]))
    s.fx.append(dict(t="cuerda94", pts=curva([cuesta(a - .50 + .03, -.74 + dr_, .27 + dy) for dr_, dy in ((.07, .05), (-.07, .03), (-.08, -.04), (.06, -.05), (.08, .02), (-.02, .06))], 5), w=.036, sag=[]))      # el nudo, dos vueltas al travesaño
    F0 = cuesta(a - 2.6, -.45, .85); s.vela = [f[0] + .1 * RX, f[1] + 1.5, f[2] + .3]; s.vela = mix(F0, cuesta(a + 1.0, .2, 1.5), .62); s.velaI = 5
    polvo(s, t, T_LLE + .44, cuesta(a - .1, .1, .05), 12, .10, 81); s.ob += vuelan(t, T_LLE + .44, cuesta(a, .1, .06), [.4, 1.3, -.4], 12, 83, .6, 1.4, suelo=f[1] - .5)
    # centinela enemigo, dormido de pie: ronca, casi se despierta y sigue
    g = cuesta(.80, .58); r = (t - T_LLE) * 3.4; ron = math.sin(r) ; sus = hop((t - T_LLE - .72) / .55); s.pos["alabarda"] = [g[0] + RX * .25 - DX * .02, g[1], g[2] + RZ * .25]; s.sc["alabarda"] = [.62, .88, .62]; s.rot["alabarda"] = [0, -.8, -.05 - .02 * ron]
    s.ch.append(PH("e2", g, "k_orgullo", F(40, 170), M("e2", .30, .98, "R", front=1), 1, (0, .4), lean=7 + 2.5 * ron - 9 * sus, head=[7 + 2 * ron, 12 + 5 * ron - 18 * sus, 11 + 3 * ron - 14 * sus], squash=.03 * ron, talk=round(max(0, .5 * ron * (1 - sus)), 2)))
    for j, k in enumerate((1.12, 1.0, .9)):
        w = math.sin(t * 2.3 + j * 1.9); e = hop((t - T_LLE - .5 - .1 * j) / .5) * .10; s.sc[f"oveja{j+1}"] = [round(k * (1 - .01 * w), 3), round(k * (1 + .035 * w + e), 3), k]
# ------------------------------------------------ 6 · la esquina pelada · 7 · la burla
T_REL = T_AM + .45
def pesa(t):   # el pequeño sopesa la bala con una mano, a un lado: al llegar la trae a la altura de la cadera, la sube a la palma y la bota dos veces. Devuelve sitio de la bala e inclinación
    u = ss(T_MANO - .22, T_MANO + .18, t); b = .10 * hop((t - T_MANO - .30) / .42) + .16 * hop((t - T_MANO - .78) / .46); ti = ss(T_CLO - .46, T_CLO - .28, t); return [.40 + .05 * u + .08 * ti, .48 + .20 * u + b], -6 - 4 * u - 22 * b + 12 * ti
def esquina(t, s):
    if t < T_ESQ + .25: return
    if t < T_AM + .6:   # ---- noche
        rx = .95 * (1 - eo((t - T_ESQ - .35) / .75)) + .05 * golpe(t, T_ESQ + 1.05, 5, 16); s.pos["canonF"] = [KAN[0] + rx, KAN[1], KAN[2]]; s.rot["canonF"] = [0, -pi / 2, 0]; s.rot["canonF_ruI"] = s.rot["canonF_ruD"] = [-rx / .68, 0, 0]
        ph = .35 * golpe(t, T_ESQ + .30, 1.3, 6.5); s.pos["farolF"] = cuelga(ph); s.rot["farolF"] = [0, 0, ph]; s.vela = [20.4, 7.75, -21.8]; s.velaI = 4.5
        c = T_ESQ + 1.02; f = mix([FQ[0] + .30 * (1 - ss(T_ESQ + .3, c, t)), KY, FQ[2]], FG, ss(T_BU - .05, T_BU + .5, t)); k = {}
        if t < T_BU - .05:   # la frena, suelta la cuerda, se seca la frente, otea… y nada
            fr = 1 - ss(c - .1, c + .1, t); lean = -11 * fr; R = mz(F(150, 40), M("fl", .50, .72, "R", lean, front=1), fr); L = mz(F(60, 120), M("fl", .36, .66, "L", lean, front=1), fr)
            z = ss(c + .10, c + .28, t) * (1 - ss(T_NADA - .20, T_NADA, t)); o = ss(T_NADA - .10, T_NADA + .10, t) * (1 - ss(T_NADA + .85, T_NADA + 1.05, t)); q = ss(T_NADA + .90, T_NADA + 1.10, t)
            L = mz(L, F(-150 + 60 * math.sin((t - c) * 9) * z, -300, front=1), z); R = mz(R, F(-160, -290, front=1), o); L = mz(L, F(120, 60), o); L = mz(L, F(190, -170), q); R = mz(R, F(190, -170), q); hd = [6 * math.sin((t - T_NADA) * 3.0) * o, 6 * z - 4 * o, 5 * math.sin((t - T_NADA) * 3.0) * o - 7 * q]
            face = "k_esfuerzo" if t < c else "k_contento" if t > T_NADA + .9 else "k_chulo"; mi = (.3, .2) if t < T_NADA else (-.9, 0) if t < T_NADA + .62 else (.8, 0) if t < T_NADA + 1.24 else (0, 0); lean += 5 * o * math.sin((t - T_NADA) * 3.0)
            if t < c + .45:
                h = HP(f, .50, .72, lean, .05); ca = ss(c, c + .32, t); h = [h[0], h[1] - (h[1] - KY - .06) * ca ** 2, h[2]]; an = [KAN[0] + rx + 1.70, KAN[1] + .22, KAN[2] + .1]; s.fx.append(dict(t="cuerda94", pts=[r3(an), r3(h)], w=.04, sag=[round(.02 + .35 * ca, 3)]))
        else:   # ni caso: le saca brillo a la rueda
            a = t * 6.5; lean = 5 + 2 * math.sin(a * .5); R = M("fl", .40 + .07 * math.cos(a), .72 + .09 * math.sin(a), "R", lean, front=1); L = F(90, 90); hd = [2 * math.cos(a * .5), 5, 6]; face = "k_chulo"; mi = (.6, .5) if t < T_CLO - .1 else (.9, .1); lg, _ = anda(f[0] * 1.4, 1, 1.34); k = dict(legIK=lg) if t < T_BU + .45 else {}
            if t > T_CLO + .02: hd = [6, -3, 3]; R = F(90, 60)
        s.ch.append(PH("fl", f, face, L, R, 3, mi, lean=lean, head=hd, **k))
        polvo(s, t, c - .1, [KAN[0], KY + .05, KAN[2] + .8], 12, .11, 84)
        if t > T_BU:
            # el alto: «el flojo» (se deja caer como un trapo) · le cae la bala en el pie
            x = 2.0 * (1 - ss(T_BU + .05, T_BU + .55, t)); f = [MOF[0] + x, KY, MOF[2]]; lg, br = pasos(-x * 1.1, 1.56); k = dict(legIK=lg) if t < T_BU + .55 else {}; w = ss(T_FLOJ - .1, T_FLOJ + .12, t) * (1 - ss(T_MANO - .05, T_MANO + .2, t)); a = (t - T_FLOJ) * 7.5; ri = math.sin(t * 8.2) ** 2
            L = mz(F(110, -60 + 60 * br), F(200 + 50 * math.sin(a), 120 + 90 * math.cos(a)), w); R = mz(F(150, -190 - 40 * ri), F(200 - 50 * math.sin(a), 120 - 90 * math.cos(a)), w); lean = -4 + 11 * math.sin(a * .5) * w; hd = [6 * math.sin(a * .5) * w, 12 * w + 6 * ri, 14 * math.sin(a * .5 - .6) * w + 4]; face = "k_carcajada"; tk = habla(t, T_FLOJ, tw(5, "flojo»", 0, True)); sq = .10 * w * math.sin(a * .5) ** 2
            if t > T_CLO:   # ¡clonc!: salta a la pata coja
                y = t - T_CLO; j = math.sin(y * 9.5) ** 2; f[0] += .28 * eo(y / .8); f[1] += .20 * j; face = "k_dolor"; L = mz(L, F(60, 260, front=1), eo(y / .15)); R = mz(R, F(170, -380 + 60 * j), eo(y / .15)); k = dict(legIK=dict(hip=[0, 0], L=[-20, round(-300 - 40 * j)], R=[30, 0], rotL=-20, rotR=0, kneeOut=.6)); lean = -9 + 5 * math.sin(y * 9); hd = [-5, 10 * j, -9]; tk = None; sq = 0; w = 0; k["air"] = .2 * j
            s.ch.append(PH("mo", f, face, L, R, 1, (-.7, .25), lean=lean, head=hd, talk=tk, squash=sq, **k))
            # el pequeño: levanta la bala con las dos manos, se tambalea… y se le cae
            x = -2.3 * (1 - ss(T_BU + .10, T_BU + .62, t)); f = [GLF[0] + x, KY, GLF[2]]; lg, br = pasos(x * 1.1, 1.06); k = dict(legIK=lg) if t < T_BU + .62 else {}; g = ss(T_CLO - .36, T_CLO - .12, t); ri = math.sin(t * 9.0) ** 2
            P, lean = pesa(t); R = M("gl", P[0], P[1] - .15, "R", lean, front=1); L = F(120 + 30 * math.sin(t * 5.1), 20 - 150 * ss(T_MANO - .22, T_MANO + .12, t) - 30 * ri, front=1); L = mz(L, F(150, -200 + 60 * ri, front=1), g); R = mz(R, F(170, -140 - 60 * ri, front=1), g)
            v = ss(T_CLO + .04, T_CLO + .32, t); L = mz(L, F(-40, -190, front=1), v); R = mz(R, F(-60, -190, front=1), v)
            s.ch.append(PH("gl", f, "k_carcajada" if t < T_CLO + .02 else "k_sorpresa" if t < T_CLO + .6 else "k_contento", L, R, 1, ((-.5, -.1) if t < T_MANO + .1 else (.7, .25)) if t < T_CLO - .3 else (.8, .1), lean=lean, head=[3 * math.sin(t * 5), 6 * ri, 4 * math.sin(t * 5 + 1) - 4], talk=habla(t, tw(5, "«¿La"), ult(5)), fijo=bool(t < T_CLO - .34), **k))
            b0 = HP(f, *P, lean, .34, "gl"); pie = [MOF[0] - .10, KY + .30, MOF[2] + .15]; e = T_CLO - .28
            if t < e: s.ob.append(dict(bala(b0, [0, 0, .3 * math.sin(t * 4)]), en=dict(id="gl_1", lado="R", d=[0, .15, .34], u=1)))
            elif t < T_CLO: s.ob.append(bala(arco(t, e, T_CLO, HP([GLF[0], KY, GLF[2]], *pesa(e)[0], pesa(e)[1], .34, "gl"), pie, .22), [0, 0, -t * 5]))
            else: y = t - T_CLO; s.ob.append(bala([pie[0] + .10 * eo(y / .5) + .0, KY + .20 + .12 * hop(y / .26) + (.10 * (1 - eo(y / .2))), pie[2] + .45 * eo(y / .9)], [y * 2, 0, 0]))
            if t >= T_REL: s.ch = [c for c in s.ch if c["id"] not in ("fl_3", "mo_1", "gl_1")]      # relevo: a mitad del barrido entran los del plano siguiente, en el mismo sitio
            sacude(s, t, T_CLO, 8, 12, .4); polvo(s, t, T_CLO, [pie[0], KY + .08, pie[2] + .1], 10, .09, 85); flare(s, t, T_CLO, [pie[0], KY + .35, pie[2] + .15], 60, .18, 5)
# ------------------------------------------------ 8 · amanece: un cañón gira hacia él · solo tiene un tiro
RY1 = 1.55
def giro1(t): return keys([(T_GI - .05, 0), (T_GI + .30, .30), (T_GI + .42, .28), (T_GI + .72, .72), (T_GI + .84, .70), (T_HAC + .25, RY1)], t)
def alba(t, s):
    global CAM
    if t < T_AM + .35: return
    cam0 = CAM; CAM = V7(1.0, 7.62, -24.60, 12.5, 6.80, -24.65, 48) if t < T_SOL + .25 else CAM      # las manos se calculan con el plano ya colocado, no a mitad del viaje
    g = giro1(t); s.rot["ce1"] = [0, g, 0] if t < T_UNO else s.rot.get("ce1", [0, RY1, 0]); s.rot["ce1_ruI"] = [g * .8, 0, 0]; s.rot["ce1_ruD"] = [-g * .8, 0, 0]
    if t < T_SOL + .75:
        c = [GX[0], AY + .035, ZC]; e = (giro1(t + .05) - g) / .05; td = [-math.sin(g), -math.cos(g)]; pp = [math.cos(g), -math.sin(g)]; fin = ss(T_HAC + .22, T_HAC + .45, t); f = [c[0] + td[0] * 1.02 + pp[0] * .50, AY, c[2] + td[1] * 1.02 + pp[1] * .50]; ma = [c[0] + td[0] * 1.0, AY + .72, c[2] + td[1] * 1.0]
        em = min(1, abs(e) / 1.0); lean = 12 * em + 3; lg, br = anda(g * 2.2, .7, 1.34); L = MP("e1", f, [ma[0], ma[1], ma[2] - .06], "L", lean, front=1); R = MP("e1", f, [ma[0], ma[1] + .12, ma[2] + .06], "R", lean, front=1); L = mz(L, F(120, -40), fin); R = mz(R, F(150, -160), fin)
        s.ch.append(PH("e1", f, "k_esfuerzo" if t < T_HAC + .22 else "k_malvado", L, R, 1, (.5, .4) if fin < .5 else (.3, -.1), lean=lean, head=[3 * br, 5 * em, 5 * em - 3], legIK=lg if fin < .1 else None, fijo=bool(fin < .02), oR=dict(k="botafuego", s=.6, r=14) if fin > .4 else None))
        p = hop((t - T_GI + .25) / .5) + hop((t - T_GI - .45) / .5) + hop((t - T_HAC + .1) / .6); s.ch.append(PH("gv", [7.75, AY, -25.75], "k_malvado", F(110, -20 - 40 * p), M("gv", .62 + .14 * p, 1.22 + .10 * p, "R", front=1), 2, (.7, 0), lean=5 * p - 3, head=[4 * p, -3 * p, 5 * p], talk=habla(t, T_GI - .2, T_GI + .8)))
        polvo(s, t, T_GI + .28, [f[0], AY + .1, f[2]], 8, .07, 86); polvo(s, t, T_GI + .72, [f[0], AY + .1, f[2]], 8, .07, 87)
        # allá lejos: los otros dos salen pitando y él ni se mueve
        y = max(0, t - T_HAC - .05); j = math.sin(t * 11) ** 2; va = ss(T_REL, T_AM + 1.28, t); de = lambda A, B: mix(A, B, va)
        for w, z0, n in (("mo", -26.6, 2), ("gl", -23.4, 2)):
            if y < 1.1 and t >= T_REL: lg, br = anda(y * 5, 1, HH[w]); s.ch.append(PH(w, de(MOF if w == "mo" else GLF, [20.6 + 4.6 * y, KY + .10 * j, z0]), "k_sorpresa", *UP(math.sin(t * 9)), n, lean=8 * math.sin(t * 9), head=[0, 0, 6 * math.sin(t * 9)], legIK=lg if y > 0 else None, nuca=1 if y > .12 else None))
        if T_REL <= t < T_SOL + .15: s.ch.append(PH("fl", de(FG, [19.2, KY, -24.55]), "k_chulo", F(60, 160), F(100 + 20 * math.sin(t * 5), 40), 4, (-.1, .3), head=[3 * math.sin(t * 2.5), 0, 0]))
    CAM = cam0
# ------------------------------------------------ 9 · el único tiro, la mecha y… ¡pof! · la bala floja y el general
MU = [KAN[0] - 1.75, KAN[1] + 1.10, KAN[2]]; OIDO = [KAN[0] + .42, KAN[1] + 1.42, KAN[2]]
def pof(t, s):
    if not visto(t, T_AM + .35, C1): return
    y = t - T_POF; r = .05 * golpe(t, T_POF, 6, 18); s.pos["canonF"] = [KAN[0] + r, KAN[1], KAN[2]]; s.rot["canonF"] = [0, -pi / 2, 0]; s.rot["canonF_tubo"] = [-.05 * golpe(t, T_POF, 5, 16) + .10 * hop((t - T_POF - .02) / .35), 0, 0]
    if t > T_SOL + .10 and t < T_SIG + .75:
        fA = [18.45, KY, -24.70]; fB = [20.56, KY, -24.75]; fC = [18.72, KY, -24.60]; x = keys([(T_UNT + .12, fA[0]), (T_EN + .42, fB[0]), (T_ME + .10, fB[0]), (T_ME + .45, 20.38), (T_POF + .45, 20.38), (T_POF + 1.0, fC[0])], t); f = [x, KY, keys([(T_UNT, fA[2]), (T_EN + .4, fB[2]), (T_POF + .45, fB[2]), (T_POF + 1.0, fC[2])], t)]; anda_ = visto(t, T_UNT + .12, T_EN + .42) or visto(t, T_ME + .10, T_ME + .45) or visto(t, T_POF + .45, T_POF + 1.0); k = {}
        if anda_: lg, br = pasos(x * 1.0, 1.34); k["legIK"] = lg
        if t < T_EN + .10:   # enseña la única bala, le da un beso y la mete por la boca
            sh = ss(T_SOL + .25, T_SOL + .52, t); b = ss(T_SOL + .78, T_SOL + .92, t); m = ss(T_SOL + 1.08, T_UNT - .02, t); w = hop((t - T_SOL - .48) / .3); q = [.42 * (1 - sh) + .44 * sh, .80 + .62 * sh]; q = mix(q, [.22, 1.00], b); b *= 1 - m; lean = 5 * b - 11 * m * (1 - ss(T_UNT, T_UNT + .15, t)); P0 = HP(f, q[0] - .02, q[1] + .05 * w, lean, .12); BO = [MU[0] - .02, MU[1], MU[2] + .02]; P = mix(P0, BO, m); P[1] -= .16 * hop(m); P[2] += .55 * hop(m ** .55)
            dent = ss(T_UNT - .02, T_UNT + .16, t); P = [P[0] + .30 * dent, P[1], P[2]]
            if dent < .98: s.ob.append(bala(P, [0, 0, t * 2]))
            ma = [P[0] - .02 - .30 * dent, P[1] - .13 * (1 - m), P[2] + .14]; L = MP("fl", f, ma, "L", lean, front=1) if m > .02 else F(120, 60, front=1); R = MP("fl", f, [P[0] + .02, P[1] - .16, P[2] + .10], "R", lean, front=1); L = mz(F(120, 60, front=1), L, ss(.05, .65, m)); R = mz(R, F(140, -40, front=1), ss(.25, .7, m))
            face = "k_contento" if t < T_SOL + .95 else "k_chulo"; hd = [4 * sh + 3 * b, -5 * sh + 9 * b, 6 * sh + 3 * b - 10 * m]; mi = (.5, -.3) if m < .2 else (-.7, .1); fj = t < T_UNT + .12; tk = None; v = ss(T_UNT + .14, T_UNT + .40, t); L = mz(L, F(130, 0, front=1), v)
        elif t < T_POF + .02:   # prende la mecha, se tapa los oídos y encoge
            u = ss(T_EN + .15, T_ME - .30, t); o = ss(T_ME - .02, T_ME + .16, t); tem = math.sin((t - T_ME) * 8) * o; lean = 5 * u * (1 - o) + 8 * o + 1.5 * tem; L = mz(F(150, 60, front=1), MP("fl", f, [OIDO[0] + .52, OIDO[1] + .02, OIDO[2] + .1], "L", lean, front=1), u); L = mz(L, F(-20, -330, front=1), o); R = mz(F(90, 100), F(-20, -330, front=1), o); face = "k_chulo" if t < T_ME else "k_miedo"; hd = [-3 * u + 3 * tem, 3 * u + 9 * o, 4 * u + 6 * o]; mi = (-.7, .3); k["squash"] = .10 * o; fj = bool(.95 < u and o < .01); tk = None
            if t < T_ME + .06: k["oL"] = dict(k="botafuego", s=.62, r=round(-30 - 52 * u))
        else:   # silencio… abre un ojo, se acerca y mira la bala, que sale con pereza
            u = ss(T_POF + .40, T_POF + .95, t); L = mz(F(-20, -330, front=1), M("fl", -.36, .78, "L", front=1), u); R = mz(F(-20, -330, front=1), F(80, 60), u); lean = 8 - 17 * u + 2 * math.sin(t * 2); hd = [-6 * u, 9 - 5 * u, 10 - 19 * u]; face = "k_miedo" if t < T_POF + .42 else "k_preocupado"; mi = (-.8, .05); k["squash"] = .10 * (1 - u); fj = False; tk = None
        s.ch.append(PH("fl", f, face, L, R, 5, mi, lean=lean, head=hd, fijo=fj, talk=tk, **k))
    if visto(t, T_ME - .32, T_POF):
        w = math.sin(t * 33) ** 2; s.ob.append(dict(k="chispa3", p=r3([OIDO[0] + .06, OIDO[1] + .06 - .10 * lin(T_ME, T_POF, t), OIDO[2] + .06]), s=round(.26 + .20 * w, 2), o=1)); humo(s, t, T_ME - .3, OIDO, [.1, .5, 0], 4, 90, 1.2, .1, .35, .6, .1)
        s.ob += [dict(k="chispa3", p=r3([OIDO[0] + .06 + .22 * (H(j, s.i // 2) - .5), OIDO[1] + .10 + .20 * H(j, s.i // 2 + 9), OIDO[2] + .1]), s=.07, o=.9) for j in range(4)]
    if t >= T_POF:   # ¡pof!: un hilo de humo y la bala, a paso de paseo
        humo(s, t, T_POF, [MU[0] - .12, MU[1] + .05, MU[2]], [-.55, .12, 0], 7, 12, 1.25, .16, .62, .85, .16); humo(s, t, T_POF + .05, OIDO, [0, .35, 0], 3, 17, 1.0, .08, .28, .7, .1); humo(s, t, T_POF + .75, [MU[0] - .08, MU[1] + .10, MU[2]], [-.05, .45, 0], 3, 19, 1.4, .06, .24, .6, .06)
        s.ob += vuelan(t, T_POF, [MU[0] - .05, MU[1] - .08, MU[2] + .05], [-.45, .4, .1], 12, 21, .8, .5, k="polvo94", suelo=KY + .02, s1=.8, vida=1.0); b = bola_aire(t); s.ob.append(bala(b, [0, 0, (17.7 - b[0]) * .9])); 
        for j in range(3):
            q = bola_aire(max(T_POF, t - .10 - .11 * j))
            if t > T_SIG and b[0] < 16.5: s.ob.append(dict(k="humo3", p=r3([q[0] + .22 + .08 * j, q[1] + .03, q[2]]), s=round(.20 + .05 * j, 2), o=round(.30 - .08 * j, 2), spin=j))
    if t > T_SIG + .25:   # el general espera el cañonazo tapándose los oídos… y saluda
        f = [7.95, AY, -24.30]; b = bola_aire(t); q = max(-1, min(1, (b[0] - f[0]) / 1.5)); a = ss(T_GEN - .30, T_GEN - .05, t); h = ss(T_SAL - .46, T_SAL - .16, t); e = ss(T_SAL, T_SAL + .26, t); v = hop((t - T_SAL - .22) / .55) + hop((t - T_SAL - .80) / .55); fin = ss(T_SAL + 1.25, T_SAL + 1.6, t)
        lean = 6 * (1 - a) + 7 * q * a + 5 * v * (1 if q > 0 else -1) * .6; L = mz(F(-60, -300, front=1), F(110, 120), a); R = mz(F(-60, -300, front=1), F(100, 60), a); R = mz(R, M("gv", .46, 1.74, "R", lean, front=1), h); R = mz(R, M("gv", .74, 1.98 - .12 * v, "R", lean, front=1), e); face = "k_miedo" if t < T_GEN - .25 else "k_sorpresa" if t < T_SAL - .02 else "k_contento"
        s.ch.append(PH("gv", f, face, L, R, 3, (q, -.15 - .1 * (1 - abs(q))), lean=lean, head=[7 * q * a, 10 * (1 - a) - 3 + 6 * v, 7 * q * a + 3 * v], squash=.08 * (1 - a), fijo=bool(t > T_SAL - .45), sinhat=1 if t >= T_SAL else None))
        if t >= T_SAL: en_ = ss(T_SAL, T_SAL + .12, t); s.ch.append(dict(suelto("tricornio", "sombrero", HP(f, .10, 2.02, lean, .10, "gv"), lean + 2.4 + 7 * q * a + 24 * e * (1 - .6 * v), 1.69), en=dict(id="gv_3", lado="R", d=[-.24 - .06 * e, .29 - .04 * e, .10], u=round(en_, 3)), zBias=.32))      # el MISMO sombrero, del mismo tamaño: sale de la cabeza cogido por el ala
        f = [6.62, AY, -25.75]; w = math.sin(t * 7.5) ; s.ch.append(PH("e3", f, "k_sorpresa" if t < T_SAL + .2 else "k_contento", F(60, 100), mz(F(110, 40), F(150 + 45 * w, -380), ss(T_SAL + .2, T_SAL + .45, t)), 1, (q, -.2), lean=5 * q, head=[6 * q, -4, 6 * q]))
        f = [8.70, AY, -25.15]; s.ch.append(PH("e4", f, "k_sorpresa", F(70, 40), F(80, 30 - 60 * a), 1, (max(-1, min(1, (b[0] - f[0]) / 1.5)), -.2), lean=6 * max(-1, min(1, (b[0] - f[0]) / 1.5)), head=[0, -3, 5 * q]))
# ------------------------------------------------ 10 · «Verás»: la bolera
C12 = V7(X2 + .1, 1.46, 4.2, X2 + .1, 1.18, -5, 48); C13 = V7(X2 + .1, 1.55, 4.2, X2 + .06, .85, -6, 50); BOF = W(C12, 275, 4.9, .06); BO2 = W(C13, 885, 6.2, .02); ABF = W(C12, 890, 5.7, .02); AB2 = W(C13, 235, 4.35, .06)
SAL_B = [300.39, 1.26, -.33]      # donde está de verdad la bola al soltarla (medido en fV.json)
def bolera(t, s):
    sol = T_LAN + .34; f = list(BOF); u = ss(C1 + .15, T_LAN - .05, t); g = ss(T_LAN, sol, t); d = ss(sol + .1, sol + .5, t); k = {}
    if t < T_FLI + .55 or True:
        go = ss(T_VOL + .35, T_ROD - .2, t); w = math.sin(t * 4)
        a = -.35 + 0; ph = keys([(C1, .9), (C1 + .45, -.75), (C1 + .95, 1.05), (C1 + 1.45, -.85), (C1 + 1.90, .55), (T_LAN - .05, -1.9), (sol, 2.2), (sol + .5, 2.75), (T_VOL + .1, 1.2)], t); hx = .24 + (.40 - .13 * ss(T_LAN - .02, T_LAN + .14, t) if ph > 0 else .55) * math.sin(ph) + .34 * ss(T_LAN + .08, sol - .04, t); hy = .98 - .50 * math.cos(ph); lean = 4 + 9 * math.sin(ph) + 10 * hop((t - sol + .1) / .5)
        f = mix(BOF, BO2, go); f[0] += .30 * ss(T_LAN - .1, sol, t) * (1 - go) ; f[1] += .10 * hop((t - sol + .05) / .3); R = M("bo", hx, hy, "R", lean, front=1); L = F(150 + 40 * math.sin(ph), 10 - 160 * g); face = "k_malvado" if t < T_LAN - .3 else "k_esfuerzo" if t < sol + .12 else "k_sorpresa"; hd = [5 * math.sin(ph), 4 - 12 * d, 6 * math.sin(ph)]; mi = (.5, .1) if t < sol else (.6, -.7)
        if t > T_VOL + .05: q = hop((t - T_VOL - .05) / .4); R = mz(R, F(150, -330, front=1), ss(T_VOL, T_VOL + .22, t)); L = mz(L, F(150, -330, front=1), ss(T_VOL, T_VOL + .22, t)); f[1] += .10 * q; lean = -6; hd = [0, -6, -4]
        if go > .02: L = mz(L, F(120, 60, front=1), go); R = mz(R, F(140, -120 + 20 * w, front=1), go); lean = -6 + 9 * go; mi = (-.7, .4); lg, br = anda(go * 2.6, 1, 1.42); k = dict(legIK=lg) if go < .98 else {}
        if t > T_BOL + .05: j = math.sin((t - T_BOL) * 8) ** 2; L, R = F(150, -330 - 60 * j), F(150, -330 - 60 * (1 - j)); f[1] += .12 * j
        s.ch.append(PH("bo", f, face, L, R, 1, mi, lean=lean, head=hd, fijo=bool(t < sol + .1), **k))
    # la bola lanzada a lo bruto: sale volando, le pega a la lámpara y cae detrás
    LA = [X2 + .42, 2.62, -4.3]
    if t < sol: b = HP(f, hx, hy - .13, lean, .34, "bo"); s.ob.append(dict(k="boloM", p=r3(b), en=dict(id="bo_1", lado="R", d=[.02, -.13, .34], u=1)))
    elif t < T_VOL: s.ob.append(dict(k="boloM", p=r3(arco(t, sol, T_VOL, SAL_B, LA, .25))))
    else:
        y = t - T_VOL; p = [LA[0] + 1.9 * min(y, 1.05), LA[1] + .8 * y - 4.9 * y * y, LA[2] - 2.0 * min(y, 1.05)]
        if y > .83: z = y - .83; p[1] = .25 + max(0, 2.0 * z - 4.9 * z * z) if z < .42 else .25
        s.ob.append(dict(k="boloM", p=r3(p)))
    a = .62 * golpe(t, T_VOL, 1.5, 6.0); s.rot["lampB"] = [round(.35 * golpe(t, T_VOL + .08, 1.4, 5.2), 3), 0, round(-a, 3)]; sacude(s, t, T_VOL, 14, 14); flare(s, t, T_VOL, LA, 120, .2, 6); s.ob += vuelan(t, T_VOL, LA, [.3, 1.2, .5], 9, 91, .5, 2.2, k="astilla3", suelo=.07, s1=.5, bota=.35)
    sacude(s, t, T_VOL + .83, 8, 12, .4); polvo(s, t, T_VOL + .83, [LA[0] + 1.58, .1, LA[2] - 1.7], 9, .08, 92)
    # la abuela: se agacha del susto… y la echa a rodar flojita
    go = ss(T_VOL + .25, T_ROD - .42, t); f = mix(ABF, AB2, go); f[2] += .7 * hop(go); f[0] += .30 * ss(sol - .30, sol - .08, t) * (1 - ss(T_VOL - .20, T_VOL + .12, t)); aga = ss(sol + .1, sol + .3, t) * (1 - ss(T_VOL + .2, T_VOL + .4, t)); f[1] += .08 * hop((t - T_VOL - .02) / .28); lg, br = anda(-go * 2.4, 1, 1.10); k = dict(legIK=lg) if .02 < go < .98 else {}
    w = ss(T_ROD - .42, T_ROD - .16, t); su = ss(T_ROD - .02, T_ROD + .16, t); ce = ss(T_BOL, T_BOL + .2, t); b = bola_bol(t); no = math.sin((t - C1) * 7.5) * (1 - ss(sol - .3, sol, t)); lean = -5 + 17 * w * (1 - .5 * su) + 4 * aga + 4 * no; L = mz(F(150 + 40 * no, -120 + 30 * no), F(-10, -300, front=1), aga); R = mz(F(70, 20), F(-10, -300, front=1), aga); jj = math.sin((t - T_BOL) * 8) ** 2
    if go > .5: L = F(70, 110); q = [.34 + .16 * w + .05 * su, .52 - .22 * w + .22 * su]; R = M("ab", *q, "R", lean, front=1)
    if .3 < go and t < T_ROD:
        h = HP(f, q[0] + .02, q[1] - .10, lean, .10, "ab") if go > .5 else None; e = ss(T_ROD - .20, T_ROD, t)
        if h: s.ob.append(dict(k="boloM", p=r3(mix(h, [X2 + .02, .25, -.55], e)), s=round(ss(.5, .62, go), 3) or .01))
    elif t >= T_ROD: s.ob.append(dict(k="boloM", p=r3(b), r=[round((b[2] + .55) / .19, 2), 0, 0]))
    if ce > 0: L = mz(L, F(150, -300 - 60 * jj), ce); R = mz(R, F(150, -300 - 60 * (1 - jj)), ce)
    s.ch.append(PH("ab", f, "k_contento" if t < sol or t > T_VOL + .7 else "k_sorpresa" if t < T_VOL + .7 else "k_contento", L, R, 1, (-.6, .1) if t < sol else (-.2, -.7) if t < T_VOL + .3 else (.6, .5), lean=lean, head=[2 * br, 5 * w, 4 * w - 3], fijo=bool(w > .9 and su < .1), **k))
    for i, (x, z) in enumerate([[.30, -5.6], [-.10, -6.5], [.30, -7.4], [-.10, -8.3], [.30, -9.2]]):   # los bolos, uno detrás de otro
        y = t - T_BOL - .11 * i
        if y > 0: u = eo(y / .5, 2); sg = 1 if i % 2 else -1; s.pos[f"bolo{i+1}"] = [X2 - x + sg * .75 * u, .06 + .55 * hop(y / .42) + .12 * hop((y - .42) / .2) + .10 * u, z - .5 * u]; s.rot[f"bolo{i+1}"] = [-1.2 * u, .5 * u, -sg * (1.5 + 3.1 * (i % 2)) * u]
        sacude(s, t, T_BOL + .11 * i, 6, 7, .3); polvo(s, t, T_BOL + .11 * i, [X2 - x, .1, z], 7, .08, 93 + i, 1, HUMOB)
# ------------------------------------------------ 11 · el pasillo: cinco cañones en fila… y el momento especial
def rueda_suelta(y, P, V, g=7.0, rad=.68, giro=6.0, eje=0):   # rueda que salta, bota y rueda; devuelve pos, giro y si ha caído
    vx, vy, vz = V; Y = P[1] + vy * y - g / 2 * y * y; b = .1 + (rad - .1); nb = 0; yy = y; y0 = P[1]; v = vy
    while Y < b and nb < 3:
        tc = (v + math.sqrt(max(0, v * v + 2 * g * (y0 - b)))) / g; yy -= tc; v = .45 * (g * tc - v); y0 = b; Y = y0 + v * yy - g / 2 * yy * yy; nb += 1
        if v < .5: Y = b; break
    q = y if y < 1.1 else 1.1 + .55 * eo((y - 1.1) / 1.2); return [P[0] + vx * q, max(b, Y), P[2] + vz * q], giro * q
def tumba(y, t0, t1): return ss(t0, t1, y) ** 1.6
def caidas(t, s):
    y = t - HIT[0]                                  # 1 · pierde la rueda de fuera (viene hacia la cámara) y clava el morro
    if y >= 0:
        c = "ce1"; d = tumba(y, .05, .30); bo = golpe(y, .30, 6, 20); p, g = rueda_suelta(y, [.62, .68, 0], [.55, 3.5, 2.3], 7, .68, 7); s.pos[c + "_ruD"] = p; s.rot[c + "_ruD"] = [g, -.25 * lin(0, 1, y), .5 * lin(1.2, 1.9, y)]
        s.rot[c + "_cur"] = [.16 * d + .03 * bo, 0, -.40 * d + .05 * bo]; s.pos[c + "_cur"] = [.10 * d, .68 - .24 * d, 0]; s.rot[c + "_tubo"] = [.46 * d + .10 * bo, -.10 * d, -.35 * d]; s.pos[c + "_tubo"] = [.18 * d, 1.10 - .42 * d, .22 * d]; s.rot[c + "_ruI"] = [0, 0, -.30 * d]; s.pos[c + "_ruI"] = [-.52, .68, 0]; s.pos[c] = [GX[0] - .35 * eo(y / .4), AY + .035 + .16 * hop(y / .28), ZC]
    y = t - HIT[1]                                  # 2 · voltereta entera hacia atrás, por ENCIMA de la cámara (no cruza el cuadro): queda patas arriba con las ruedas girando
    if y >= 0:
        c = "ce2"; TV = 1.25; u = lin(0, TV, y); a = -pi * (1.0 * (u * u * (3 - 2 * u))) ; h = .72 + 2.15 * 4 * u * (1 - u) * .62 + (.60 - .72) * u; h += .16 * hop((y - TV) / .24); R = [0, .72 * math.cos(a), .72 * math.sin(a)]; w = golpe(y, TV, 5, 15) * .10; h += 3.4 * 4 * u * (1 - u); s.rot[c] = [a + w, .5 * u, .12 * u]; s.pos[c] = [GX[1] - 1.05 * u, AY + .035 + h - R[1], ZC - .10 * u + 1.05 * hop(u) - R[2]]
        q = 9 * (1 - math.exp(-y * 1.1)); s.rot[c + "_ruI"] = [q, 0, 0]; s.rot[c + "_ruD"] = [-q * .8, 0, 0]
    y = t - HIT[2]                                  # 3 · se abre de patas: las dos ruedas caen hacia los lados y él, de panza, con retraso
    if y >= 0:
        c = "ce3"; a = tumba(y, 0, .34); b = tumba(y, .20, .42); bo = golpe(y, .42, 7, 24); s.rot[c + "_ruI"] = [0, 0, 1.47 * a - .06 * golpe(y, .34, 6, 20)]; s.pos[c + "_ruI"] = [-.52 - .50 * a, .68 - .58 * a, 0]; s.rot[c + "_ruD"] = [0, 0, -1.47 * a + .06 * golpe(y, .34, 6, 20)]; s.pos[c + "_ruD"] = [.52 + .50 * a, .68 - .58 * a, .05]
        s.pos[c + "_cur"] = [0, .68 - .38 * b + .03 * bo, 0]; s.rot[c + "_cur"] = [.10 * b, 0, .03 * bo]; s.pos[c + "_tubo"] = [0, 1.10 - .50 * b + .05 * bo, .10 * b]; s.rot[c + "_tubo"] = [.05 * b + .05 * bo, 0, 0]; polvo(s, t, HIT[2] + .40, [GX[2], AY + .1, ZC], 14, .13, 101)
    y = t - HIT[3]                                  # 4 · gira como una peonza y se va por el hueco de la muralla
    if y >= 0:
        c = "ce4"; u = lin(0, .85, y); a = 2 * pi * 1.75 * eo(y / 1.05, 2); q = ss(.45, .95, y); ca = max(0, y - .95); s.rot[c] = [.12 * math.sin(a) * (1 - q) + .95 * ss(.80, 1.15, y), a, .10 * math.cos(a) * (1 - q)]; s.pos[c] = [GX[3] + .10 * math.sin(a), AY + .035 + .20 * hop(y / .30) + .55 * hop((y - .45) / .75) - 4.9 * ca * ca, ZC + 2.5 * q + .8 * ca]
        if ca > 1.0: s.hide.append(c)
        p, g = rueda_suelta(max(0, y - .12), [GX[3] + .3, .68 + .15, ZC - .6], [.9, 2.6, -.75], 7, .68, 5)
    y = t - HIT[4]                                  # 5 · el tubo sale disparado hacia arriba y se clava de pie, como un bolo; las ruedas echan a correr
    if y >= 0:
        c = "ce5"; T = 1.12; u = lin(0, T, y); a = pi / 2 + 2 * pi * 1.0 * (1 - u) * 1; h = 1.10 + (2.02 - 1.10) * u + 2.2 * 4 * u * (1 - u); w = golpe(y, T, 2.6, 17) * .16; s.rot[c + "_tubo"] = [(a if u < 1 else pi / 2) * ss(0, .12, y) + 0, 0, w]; s.pos[c + "_tubo"] = [-5.05 * u - w * 1.6, h, -2.05 * u]
        d = tumba(y, .05, .30); s.rot[c + "_cur"] = [0, 0, -.42 * d]; s.pos[c + "_cur"] = [.10, .68 - .32 * d, 0]; p, g = rueda_suelta(y, [-.60, .68, 0], [-1.9, 1.6, -.15], 7, .68, 0); s.pos[c + "_ruI"] = p; s.rot[c + "_ruI"] = [0, 1.45 * ss(0, .3, y), 0 if y < 1.0 else -1.35 * ss(1.0, 1.55, y)]; s.pos[c + "_ruI"][1] = p[1] - .56 * ss(1.0, 1.55, y)
        p, g = rueda_suelta(y, [.62, .68, 0], [.8, 3.0, .5], 7, .68, 6); s.pos[c + "_ruD"] = p; s.rot[c + "_ruD"] = [g, 0, .3 * lin(0, 1, y)]
        if visto(t, HIT[4] + T, HIT[4] + T + .5): sacude(s, t, HIT[4] + T, 9, 14, .4); polvo(s, t, HIT[4] + T, [GX[4] - 5.05, AY + .1, ZC - 2.0], 12, .11, 102)
    for i, h in enumerate(HIT):   # astillas, radios y polvo que saltan hacia la cámara
        x = GX[i]; P = [x + .5, AY + .55, ZC - .45]; s.ob += vuelan(t, h, P, [1.6, 3.3, -.55], 15, 110 + i, .55, 2.6, AY + .05, "astilla3", 1.7, 7.0, .35, .75) + vuelan(t, h, P, [1.3, 3.8, -.2], 4, 120 + i, .62, 2.2, AY + .05, "radio3", 1.7, 7.0, .4, .25)
        if i in (1, 3): s.ob += vuelan(t, h, P, [.8, 4.2, -.3], 1, 130 + i, .7, 1.0, AY + .1, "llanta3", 1.6, 7.0, .3, .1)
        polvo(s, t, h, [x + .45, AY + .30, ZC - .5], 16, .13, 140 + i, 1.3, HUMOB); sacude(s, t, h, 17, 21, .5); flare(s, t, h, [x + .55, AY + .35, ZC - .55], 120, .16, 6)
        if visto(t, h, h + .22): s.fx.append(dict(t="conc", p=r3([x + .5, AY + .4, ZC - .5]), r0=620, sd=s.i // 2, a=round(.55 * (1 - (t - h) / .22), 2)))
AR = [("e1", 4.72, -25.02), ("e2", 1.55, -25.85), ("e3", -1.15, -25.70), ("e4", -3.75, -25.95), ("e5", -6.55, -26.05)]
def artilleros(t, s):
    vuelta = t > T_VU + .1
    for i, (w, x, z) in enumerate(AR):
        h = HIT[i]; y = t - h; f = [x, AY, z]; k = {}; fj = False; mi = (-.5, .2); lean = 0; tk = None
        if vuelta: L, R = UP(math.sin(t * 6 + i)); s.ch.append(PH(w, [x, AY, z - (.8 if i == 0 else .3)], "k_miedo", F(-30, -330, front=1), F(-30, -330, front=1), 9, (0, 0), lean=5 * math.sin(t * 4 + i), head=[0, 6, 5 * math.sin(t * 4 + i)])); continue
        sal = hop((t - T_FI - .16 * i) / .34) ; pa = hop((t - (C2 + .55 + .42 * i)) / .9)    # se cuadran al pasar el general y saltan al contarlos
        if y < 0:
            q = math.sin(t * 3.1 + i * 1.7); v = ss(T_CAE - .05 + .08 * i, T_CAE + .25 + .08 * i, t); f[1] += .20 * sal; L = F(110 + 20 * q, 70, front=1); R = mz(F(130, 60 - 40 * q, front=1), F(-150, -300, front=1), pa); R = mz(R, F(170, -400), min(1, sal * 1.4)); L = mz(L, F(170, -400), min(1, sal * 1.4)); face = "k_contento" if t < T_CAE + .1 else "k_sorpresa"; hd = [2 * q, -4 * pa + 5 * v, 4 * q]; lean = 2 * q - 5 * v; k["air"] = .20 * sal
            L = mz(L, F(120, -40), v); R = mz(R, F(130, -60), v)
            if i == 0:   # el primero ya apunta al flojo: baja la mecha… y justo entonces
                T2, T3 = BOTES[2][0], BOTES[3][0]; ve = ss(T2 - .12, T2 + .14, t); mie = ss(T3 - .10, T3 + .12, t); u = ss(T_CAE - .35, T_CAE + .40, t) * (1 - ve); bo = hop((t - T2 + .02) / .30) + hop((t - T3 + .02) / .30); f[1] += .11 * bo; k["air"] = .20 * sal + .11 * bo
                lean = -3 - 6 * u + 3 * q * (1 - u) + 7 * mie; R = F(120 + 25 * q, 60 - 50 * pa, front=1); L = mz(F(150, -150 - 90 * pa - 25 * q, front=1), MP("e1", f, [4.95, AY + 1.22, -24.10], "L", lean, front=1), u); k["oL"] = dict(k="botafuego", s=.58, r=round(-10 - 26 * u))
                L = mz(L, F(175, -230, front=1), ve); R = mz(R, F(170, -120, front=1), ve); R = mz(R, F(-30, -300, front=1), mie); face = "k_malvado" if t < T2 - .02 else "k_sorpresa" if t < T3 + .02 else "k_miedo"
                bx = bola_pas(t)[0]; mi = (-.6, .3) if t < T_CAE + .10 else (round(-.75 + .35 * ss(8.4, 6.0, bx), 2), round(.75 + .25 * ss(8.4, 6.0, bx), 2)); fj = bool(u > .97); hd = [-4 * u + 3 * q - 5 * ve, 6 * u + 9 * ve + 4 * mie, -5 * u + 4 * q - 6 * ve]
            s.ch.append(PH(w, f, face, L, R, 5, mi, lean=lean, head=hd, fijo=fj, **k))
        else:
            D = [.95, 1.0, .9, .85, .95][i]; H_ = [1.15, 1.25, .85, .75, 1.10][i]; dz = [-1.60, -.75, -.85, -.65, -.55][i]; dx = [-.5, -.5, -.3, -.5, -.6][i]; u = lin(0, D, y); f = [x + dx * u, AY + H_ * 4 * u * (1 - u) + .10 * hop((y - D) / .22), z + dz * u]; a = math.sin(y * 9 + i); L, R = UP(a); rot = [0, 24 * hop(u), 0, 0, 0][i]; tr = ss(D, D + .15, y)
            if i == 3: L = mz(L, F(-20, -330, front=1), 1); R = mz(R, F(-20, -330, front=1), 1)
            L = mz(L, F(-30, -320, front=1), tr); R = mz(R, F(-30, -320, front=1), tr); s.ch.append(PH(w, f, "k_sorpresa" if y < D else "k_miedo", L, R, 5, (0, .1), lean=9 * a * (1 - tr), head=[0, -6 + 14 * tr, 7 * a * (1 - tr)], legIK=patas(a) if y < D else None, air=f[1] - AY, squash=.12 * hop((y - D) / .25) - .04 * hop(u), rot=rot if 0 < u < 1 and rot else None)); polvo(s, t, h + D, [f[0], AY + .05, f[2]], 8, .08, 150 + i)
for i, h in enumerate(HIT): GOLPES.append(dict(quien=f"{AR[i][0]}_5", t=round(h + .03, 3), tipo="casco", fuerza=1.5, lado=1 if i % 2 else -1)); GOLPES.append(dict(quien="gv_5", t=round(h + .06, 3), tipo="casco", fuerza=.8 + .15 * i, lado=1 if i % 2 else -1))
def pasillo(t, s):
    if not visto(t, C2, T_VU + .95): return
    if t < T_D + .8:   # la esquina, de espaldas: el flojo señala el pasillo
        s.pos["canonF"] = KAN; s.rot["canonF"] = [0, -pi / 2, 0]; u = ss(C2 + .30, C2 + .55, t); w = hop((t - C2 - .6) / .35)
        if t < T_PAS + .75: s.ch.append(PH("fl", [20.7, KY, -24.15], "k_chulo", F(50, 140), mz(F(90, 120), F(110 + 20 * w, -330 - 20 * w), u), 6, nuca=1, lean=-3 + 6 * u, head=[3 * u, -3 * u, 5 * u + 2 * math.sin(t * 3)])); humo(s, t, C2 - .3, [MU[0] - .1, MU[1] + .1, MU[2]], [-.1, .6, 0], 4, 160, 1.8, .10, .4, .5, .1)
    for j in range(5):   # se cuentan: cada cañón da un bote al pasar la cámara
        q = hop((t - T_FI - .16 * j) / .30)
        if q > .001 and t < T_D + .6: s.pos[f"ce{j+1}"] = [GX[j], AY + .035 + .26 * q, ZC]; s.rot[f"ce{j+1}_tubo"] = [-.22 * q, 0, 0]; polvo(s, t, T_FI + .16 * j + .28, [GX[j], AY + .08, ZC - .7], 8, .08, 170 + j)
    caidas(t, s); artilleros(t, s)
    x = bola_pas(t)
    if t > T_D - .02: s.ob.append(bala(x, [0, 0, (9 - x[0]) / .182])); [polvo(s, t, a, [bola_pas(a)[0], AY + .06, bola_pas(a)[2]], 10, .09, 180 + j, 1, HUMOB) for j, (a, _, h) in enumerate(BOTES[1:9])]; [sacude(s, t, a, 6, 10, .3) for a, _, h in BOTES[1:4]]; s.ob += vuelan(t, T_CAE, [8.35, AY + .1, -24.95], [.3, 2.4, 0], 12, 190, .4, 2.2, AY + .05, "astilla3", 1.0, 9, .3, .4)
    # el general vuelve a su desayuno; sustos; y la bala le toca la bota
    f = list(GVF); g = lin(C2 + .10, T_FI + .75, t); k = {}
    if t < T_FI + .80: x_ = 5.6 - (5.6 - GVF[0]) * (g * (2 - g) if g > .5 else 1.5 * g); f = [x_, AY, -25.30]; lg, br = anda(-x_ * 1.0, 1, 1.72); f[1] += .06 * br * br; w = ss(T_FI + .50, T_FI + .78, t); sal = hop((t - T_FI - .62) / .36); f[1] += .16 * sal; s.ch.append(PH("gv", f, "k_contento", mz(F(90 - 30 * br, 40 + 60 * br), F(140, 60), w), mz(F(90 + 30 * br, 40 - 60 * br), F(150, -40), w), 5, nuca=1, lean=4 * br * (1 - w), head=[2 * br * (1 - w), 0, 3 * br * (1 - w)], legIK=lg if w < .5 else None, air=.16 * sal, squash=-.05 * sal, oR=dict(k="pata", s=1.05, r=10)))
    elif t < T_VU + .8:
        n = sum(t >= h for h in HIT); y = max([hop((t - h - .04) / .34) for h in HIT]); m = hop((t - T_CAE + .1) / .7) * (n == 0); a = math.sin(t * 7); TR_ = HIT[4] + .30; TB_ = T_RO + .85; tra = hop((t - T_MIRA + .16) / .30)
        face = "k_contento" if n == 0 else "k_sorpresa" if t < TR_ else "k_preocupado" if t < TB_ else "k_sorpresa" if t < T_MIRA - .16 else "k_miedo"; f[1] += .22 * y; k["air"] = .22 * y; f[2] += 0; q = ss(T_BOTA - .35, T_BOTA - .1, t); mir = ss(T_MIRA - .05, T_MIRA + .35, t); to = golpe(t, T_BOTA, 6, 20)
        R = mz(M("gv", .52, .98, "R", front=1), M("gv", .18, 1.16, "R", front=1), m); L = F(140, 60, front=1)
        if n: e = ss(HIT[0], HIT[0] + .12, t); L = mz(L, F(200, -290 + 50 * a, front=1), e); R = mz(R, F(200, -260 - 50 * a, front=1), e); L = mz(L, M("gv", -.50, .78, "L", front=1), q); R = mz(R, M("gv", .50, .78, "R", front=1), q)
        lean = (5 * a if n and q < .5 else 2 * math.sin(t * 2)) * (1 - q) + 5 * mir + 2 * to; hd = [3 * a * (1 - q) - 4 * mir, -8 * y + 15 * mir + 3 * to, 5 * a * (1 - q) * (n > 0) - 6 * mir]; ro = ss(TR_ - .05, TR_ + .15, t) * (1 - ss(TB_ - .05, TB_ + .15, t)); hd = [hd[0] - 9 * ro, hd[1] + 3 * ro - 9 * tra, hd[2] - 7 * ro]; mi = (.1, .1) if t < TR_ - .28 else (-1.0, .15) if t < TB_ - .28 else (-.6, .85) if t < T_MIRA - .42 else (-.35, 1.0)
        ma = ss(TR_, TR_ + .22, t) * (1 - q); L = mz(L, M("gv", -.42, 1.42, "L", front=1), ma); R = mz(R, M("gv", .50, .95, "R", front=1), ma)      # mira los cañones rotos con la mano en la cabeza
        ren = ss(T_MUS + .42, T_MUS + .72, t); L = mz(L, F(190, -330 + 14 * math.sin(t * 9), front=1), ren); R = mz(R, F(190, -330 - 14 * math.sin(t * 9), front=1), ren); lean -= 4 * ren      # y se rinde ante la bala, manos arriba
        cae = T_MUS; s.ch.append(PH("gv", f, face, L, R, 5, mi, lean=lean, head=hd, oR=dict(k="pata", s=1.05, r=round(10 - 30 * m + 12 * a * (n > 0) * (1 - q))) if t < cae else None, squash=.05 * hop((t - T_BOTA) / .2) + .09 * tra, **k))
        if t >= cae: v = t - cae; P = HP(GVF, .50, .78, 5, .12, "gv"); yy = max(AY + .10, P[1] - 4.9 * v * v); tc = math.sqrt((P[1] - AY - .10) / 4.9); yy = yy if v < tc else AY + .10 + .10 * hop((v - tc) / .2); s.ch.append(suelto("pata", "patita", [P[0] + .05, yy, P[2] + .16 * min(1, v / tc)], 20 + 95 * min(1, v / tc), 1.05))
        polvo(s, t, T_BOTA, [BOT[0], AY + .05, BOT[2]], 6, .05, 199, .6, HUMOB)
    for j, (a, r0) in enumerate(((HIT[2] + .1, 1), (HIT[4] + .1, 2))):   # las gallinas salen volando de sus jaulas
        y = t - a
        if 0 <= y < 1.5: s.ob.append(dict(k="gallina3", p=r3([GX[2 + 2 * j] - .2 + .5 * y, AY + .9 + 2.6 * y - 2.4 * y * y, -26.75 + .35 * y]), r=[0, round(y * 3, 2), round(.35 * math.sin(y * 16), 2)], s=1.0)); s.ob += vuelan(t, a, [GX[2 + 2 * j], AY + 1.2, -26.7], [.4, 1.8, .4], 8, 200 + j, .8, 1.6, AY + .05, "pluma94", 1.5, 2.2, 0, .6)
# ------------------------------------------------ 12 · remate: el sargento ya es de los suyos
SF = W(C18, 760, 4.3, KY); FF = W(C18, 268, 4.7, KY)
def remate(t, s):
    if t < T_VU + .25: return
    s.pos["canonF"] = KAN; s.rot["canonF"] = [0, -pi / 2, 0]; a = T_PU; co = ss(T_VU + .55, a - .28, t); al = ss(a - .24, a - .02, t); lz = ss(a, a + .30, t); e = ss(T_YSI - .1, T_YSI + .12, t); w = math.sin((t - T_YSI) * 5.5) * e; gu = ss(T_MAS - .28, T_MAS - .05, t); fi = ss(T_MAS + .15, T_MAS + .4, t)
    f = list(SF); lean = 9 * co * (1 - al) - 6 * al * (1 - lz) - 6 * lz + 2.5 * w; hx = keys([(T_VU + .4, .34), (a - .28, -.30), (a - .02, -.34), (a + .30, -.46)], t); hy = keys([(T_VU + .4, .80), (a - .28, .46), (a - .02, 1.22), (a + .30, .94)], t) + .05 * w
    L = M("sa", hx, hy, "L", lean, front=1); R = mz(F(90, 90), F(170 + 30 * w, -170 - 50 * w), e); R = mz(R, F(80, 60), gu); lch = max(40, (hy - .30) * 1700 / HH["sa"] / .85) * (1 - ss(T_MAS - .1, T_MAS + .5, t) * .5)
    s.ch.append(PH("sa", f, "k_chulo" if t < T_YSI - .15 else "k_contento" if t < T_MAS - .30 else "k_guino", L, R, 2, (-.5, .5) if t < T_YSI - .2 else (-.6, 0) if t < T_MAS - .3 else (0, 0), lean=lean, head=[-4 * co * (1 - lz) + 3 * w, 6 * co * (1 - al) - 3 * gu, -5 * al + 5 * w + 7 * gu], talk=habla(t, T_YSI, T_MAS), oL=dict(k="punado", s=.85, l=round(lch)) if t > a - .30 else None, fijo=bool(t < T_YSI - .1)))
    s.pos["polvK"] = PK; s.sc["polvK"] = [round(.62 + .22 * ss(a + .1, a + .9, t), 3)] * 3; s.ob += vuelan(t, a + .02, [f[0] - .35, KY + 1.20, f[2] + .1], [-1.0, 1.4, .3], 18, 210, .9, 1.4, KY + .03, "polvo94", 1.2, 9.8, 0, 1.0); polvo(s, t, a + .30, [PK[0], KY + .15, PK[2]], 10, .08, 211, 1, dict(col="#5a5660", som="#3a3640", ink=0, ic="#222"))
    n = ss(T_YSI + .25, T_YSI + .55, t); q = hop((t - T_MAS + .1) / .35) + hop((t - T_MAS - .30) / .35); f = list(FF); s.ch.append(PH("fl", f, "k_chulo" if t < T_YSI + .45 else "k_orgullo" if t < T_MAS + .35 else "k_contento", mz(F(60, 150), F(140, -40), n), mz(F(80, 120), F(-60, 10, front=1), n), 7, (.7, .3) if t < T_YSI + .3 else (.4, 0), lean=4 - 7 * n + 3 * q + 2.5 * math.sin(t * 2.7), head=[4 * n + 3 * math.sin(t * 2.7 + 1), -5 * n + 9 * q + 5 * hop((t - a + .05) / .5), 5 + 3 * q - 6 * n + 3 * math.sin(t * 2.7)]))
# ------------------------------------------------ decorado que cambia
def fijos(t, s):
    if T_AM + .75 < t < T_SOL + .30: s.hide.append("ce2")
    noche_ = t > T_NOC + .6; h = ["polvF"] if noche_ else []; h += ["farolF"] if t < T_NOC + .5 or t > T_AM + .6 else []; h += [] if t > T_VU + .2 else ["polvK"]; h += ["alabarda", "oveja", "valla"] if t > T_AM + .3 or t < T_NOC + .1 else []; h += ["bandera"] if t > T_NOC + .7 else []; h += ["mechaC"] if t > T_POF else []
    vis = {3, 4, 6, 8, 11, 12}
    for i in (0, 1, 3, 4): s.pos[f"clav{i:02d}"] = [CLAV[i][0], CLAV[i][1], ZF + .05 + (AY - 5.635)]
    vis |= {1} if t >= T_H1 else set(); vis |= {0} if t >= T_H2 else set(); h += [f"clav{i:02d}" for i in range(14) if i not in vis]; s.hide += h
    if t > T_VU: caidas(t, s) if t > T_VU + .95 else None
