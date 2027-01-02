# escenas111_b.py — (lo carga escenas111.py con exec) LA BASE, frases 4-7, de T_2 a T_3, UNA sola toma: hamaca → estampida → montón en la puerta y clinc → el general y su botella → tres vueltas. Todo nombre propio acaba en _b.
# ================= MOMENTOS =================
MEC_b, AQ_b, ENC_b, NAD_b, F4_b = tw(4, "mece"), tw(4, "aquí"), tw(4, "encuentra"), tw(4, "nadie"), ult(4)
V5_b, SIL_b, BOM_b, TRE_b, SOL_b, COR_b, BUN_b, CLI_b = ini(5), tw(5, "silba"), tw(5, "bomba"), tw(5, "trescientos"), tw(5, "soldados"), tw(5, "corren"), tw(5, "búnker"), tw(5, "clinc")
V6_b, GEN_b, RIE_b, TIR_b, CIE_b, AQ6_b, ENC6_b, NAD6_b, F6_b = ini(6), tw(6, "general"), tw(6, "ríe"), tw(6, "tiran"), tw(6, "ciegas"), tw(6, "aquí"), tw(6, "encuentra"), tw(6, "nadie"), ult(6); RI0_b, RI1_b = RISAS[0]
S1_b, BOT_b, BO7_b, COR7_b, SIE_b, F7_b = tw(7, "silba"), tw(7, "botella"), tw(7, "bomba"), tw(7, "corren"), tw(7, "siempre"), ult(7)
C1_b = tw(7, "como") + .04; S2_b = tw(7, "saben") + .24; C2_b = BOT_b + .20; S3_b = BO7_b + .0; C3_b = F7_b - 1.14 + .02; C4_b = F7_b - .10      # silbidos y clincs de las tres vueltas; el cuarto ya no asusta a nadie
VUE_b = [(S1_b + .24, S1_b + .74, C1_b + .16, C1_b + .52), (S2_b + .05, S2_b + .38, C2_b + .08, C2_b + .30), (S3_b + .05, S3_b + .32, C3_b + .05, COR7_b - .02), (COR7_b + .01, COR7_b + .32, 99, 100)]      # (echa a correr, llega, sale, está fuera)
SAL_b = BOM_b + .10; ATE_b = SAL_b + .46      # el general salta de la hamaca y cae detrás
PIL_b = BUN_b + .22      # todos apretados
COGE_b = RIE_b + .10      # coge la botella
CE2_b = V8((.03, .95, 1.35), (0, 1.66, -6), 54)
# ================= AYUDAS =================
def gira_b(t, L, d=.075):      # media vuelta: se estrecha, cambia de cara a espalda y se abre
    n, sx = 0, 1
    for a, v in L:
        if t >= a: n = v
        if abs(t - a) < d: sx = max(.14, math.sin(abs(t - a) / d * pi / 2))
    return n, round(sx, 3)
def mezP_b(A, B, u): u = ss(0, 1, u); return {k: ([round(x + (y - x) * u, 1) for x, y in zip(A[k], B[k])] if isinstance(A[k], (list, tuple)) else round(A[k] + (B[k] - A[k]) * u, 3)) for k in A}
VUELO_b = dict(hip=[0, -10], L=[-95, -120], R=[110, -170], rotL=22, rotR=-26, kneeOut=.5); PARA_b = dict(hip=[0, 12], L=[0, 0], R=[0, 0], rotL=0, rotR=0, kneeOut=.2)
def sube_b(t, t0):      # brota de detrás de una mata: sale disparado, se pasa y cae
    u = t - t0
    if u < 0: return None
    if u < .18: return -2.0 + 2.0 * u / .18
    u = (t - t0 - .18) / .28; return .42 * 4 * u * (1 - u) if 0 < u < 1 else 0
def vaiv_b(t):      # la hamaca: mecida floja, empujón del ayudante en «mece», salto del general (se queda columpiándose sola)
    A = kl(t, [(0, .55), (MEC_b, .55), (MEC_b + .5, 1.25), (AQ_b, 1.0), (F4_b, .8), (SIL_b, .35), (SAL_b, .3), (SAL_b + .25, 1.8), (SAL_b + 1.6, .7), (99, .3)]); w = 2 * pi * (t - T_2) / 2.3 + .4; return [round(.055 * A * math.sin(w), 4), round(.03 * A * math.cos(2 * w) - .10 * golpe(t, SAL_b - .02, 5, 16), 4), round(.16 * A * math.sin(w), 4)], A * math.sin(w)
def hojas_b(s, t0, x, z, n=7, sd=1):      # hojas que saltan de la mata de la que sale alguien
    y = s.t - t0
    if not 0 <= y < .95: return []
    r = []
    for j in range(n): vx, vy, vz = (H(j, sd) - .5) * 3.2, 2.6 + 2.4 * H(j, sd + 1), .3 + 1.2 * H(j, sd + 2); r.append(r3([x + vx * y, max(.03, .9 + vy * y - 4.2 * y * y), z + vz * y, (.16 + .12 * H(j, sd + 3)) * min(1, (.95 - y) / .2), H(j, sd + 4) * 6 + y * 5, H(j, sd + 5) * 6 + y * 4, y * 3]) + [3])
    return r
# ================= EL MONTÓN DE LA PUERTA (boceto E2) =================
PILA_b = dict(ge=(.01, 0, -4.44), s03=(-.66, 0, -4.50), s06=(.69, 0, -4.50), s08=(-1.34, 0, -4.90), s04=(1.38, 0, -4.90), s02=(-1.02, .62, -5.02), ay=(-.35, .68, -5.04), s07=(.35, .62, -5.02), s12=(1.04, .66, -5.02), s01=(-.66, 1.18, -5.18), s18=(.36, 1.20, -5.20))
# quién, de dónde sale en «trescientos soldados» (x, z), hora, brota de una mata o entra corriendo por un lado, hora de llegada
SALE_b = dict(s03=(-1.35, -.9, TRE_b + .02, 1, .00), s06=(1.45, -1.2, TRE_b + .16, 1, .04), s08=(-.62, 1.5, TRE_b + .34, 1, .10), s07=(.72, -2.3, TRE_b + .48, 1, .08), s04=(3.1, -.2, TRE_b + .38, 0, .12), s02=(-3.3, -1.6, TRE_b + .50, 0, .10), s12=(3.3, -2.3, TRE_b + .72, 0, .16), s01=(-3.2, -2.9, TRE_b + .84, 0, .20), s18=(3.0, -3.3, TRE_b + .90, 0, .24))
E3_b = dict(s03=(150, 5.15, 0), s08=(400, 6.15, 0), s01=(292, 6.9, .40), s07=(520, 7.2, .56))      # boceto E3: (columna, metros, altura)
def e3_b(w): x, z, y = E3_b[w]; q = pie3(VISTA_3, x, z, y); return (q[0], y, q[2])
GE3_b = pie3(VISTA_3, 752, 3.95)
PATIO_b = dict(ge=(.10, -2.95), s03=(-.95, -3.15), s06=(.98, -3.2), s08=(-1.55, -3.6), s04=(1.60, -3.7), s07=(.50, -3.75), s02=(-.55, -3.8), ay=(-.20, -4.0))      # adónde llegan a salir en las vueltas de la frase 7
CARAP_b = dict(s03="k_miedo", ge="k_susto", s06="k_panico", s08="k_susto", s04="k_susto", s02="k_panico", ay="k_deadpan", s07="k_miedo", s12="k_panico", s01="k_miedo", s18="k_susto")
VUELTA_b = ("ge", "s03", "s06", "s08", "s04", "s07", "s02", "ay")
def ruta_b(w):      # → recorrido (t, x, z), alturas (t, y) y medias vueltas de cada uno en todo el tramo
    px, py, pz = PILA_b[w]; i = list(PILA_b).index(w)
    if w == "ge": K = [(ATE_b, .05, .9), (ATE_b + .08, .05, .8), (PIL_b - .42, px, -4.1), (PIL_b - .16, px, pz)]; Y = [(0, 0)]; G = [(SAL_b + .24, 1), (PIL_b - .14, 0)]
    elif w == "ay": a = SAL_b + .30; K = [(0, 1.02, 1.75), (a, 1.02, 1.75), (PIL_b - .40, -.2, -4.2), (PIL_b - .06, px, pz)]; Y = [(0, 0), (PIL_b - .36, 0), (PIL_b - .02, py)]; G = [(a, 1), (PIL_b - .06, 0)]
    else:
        x, z, a, br, ll = SALE_b[w]; a1_ = a + (.42 if br else 0); K = [(a, x, z), (a1_, x, z), (PIL_b - .36 + ll, px * .9, pz + .35), (PIL_b - .14 + ll, px, pz)]; Y = [(0, 0), (PIL_b - .34 + ll, 0), (PIL_b - .08 + ll, py)] if py else [(0, 0)]; G = [(0, 0 if br else 1), (a1_ + .02, 1), (PIL_b - .10 + ll, 0)]
    e = CLI_b + .80
    if w in E3_b:
        q = e3_b(w); K += [(e + .05 * i, px, pz), (e + .75 + .05 * i, q[0], q[2])]; Y += [(e, py), (e + .6, q[1])]; px, py, pz = q
    elif w == "ge": K += [(V6_b + .02, px, pz), (RIE_b - .05, GE3_b[0], GE3_b[2])]; px, pz = GE3_b[0], GE3_b[2]
    elif w in ("s06", "s04", "s02", "ay"):      # los demás se meten dentro, agotados, y vuelven a salir corriendo en la frase 7
        K += [(e + .03 * i, px, pz), (e + 1.0, px * .75 + .25, -7.3)]; Y += [(e, py), (e + .35, 0)]; G += [(e + .05 + .03 * i, 1)]; px, py, pz = {"s06": (2.9, 0, -3.6), "s04": (3.2, 0, -4.3), "s02": (-2.9, 0, -3.5), "ay": (-3.1, 0, -4.2)}[w]
    else: K += [(e + .03 * i, px, pz), (e + 1.0, px * .7, -7.3)]; Y += [(e, py), (e + .35, 0)]; G += [(e + .05 + .03 * i, 1)]; return K, Y, G
    if w not in VUELTA_b: return K, Y, G
    fin = PILA_b[w]; fy = fin[1]; d = .012 * ((i * 5) % 7)
    for n, (a, b, c, f) in enumerate(VUE_b):
        q = PATIO_b[w]; h = (1, .92, .86, 1)[n]
        if n == 0 and w in ("s06", "s04", "s02", "ay"): K += [(a - .06 + d, px, pz + .001)]; G += [(a - .06, 1)]
        else: K += [(a + d, px, pz)]; G += [(a + d + .03, 1)]
        K += [(b + d, fin[0], fin[2])]; Y += [(a + d, py), (b - .16 + d, 0), (b + d, fy)] if fy else [(a + d, py), (b - .1 + d, 0)]; G += [(b + d - .01, 0)]
        if c < 90: K += [(c + d, fin[0], fin[2]), (f + d * .5, q[0] * h, q[1])]; px, pz = q[0] * h, q[1]; Y += [(c + d, fy), (c + d + .14, 0)]; py = 0
    return K, Y, G
RUTA_b = {w: ruta_b(w) for w in PILA_b}
def limpia_b(L):      # horas siempre crecientes
    r = []
    for q in L:
        if r and q[0] <= r[-1][0] + .004: q = (r[-1][0] + .01,) + tuple(q[1:])
        r.append(tuple(q))
    return r
RUTA_b = {w: (limpia_b(K), limpia_b(Y), G) for w, (K, Y, G) in RUTA_b.items()}
CLINCS_b = [CLI_b, C1_b, C2_b, C3_b]
SIL_b_ = [S1_b, S2_b, S3_b]
def cl_b(w, i):      # caras, miradas y respingos de un soldado en todo el tramo
    px = PILA_b[w][0]; d = .03 * ((i * 3) % 5); ar = (round(-.3 * px, 2), .85); e = CLI_b + .62 + d; s_ = 1 if px < 0 else -1; ay = w == "ay"; fc = CARAP_b[w]
    c = [(0, "k_susto"), (PIL_b - .2, fc), (CLI_b + .02, "k_sorpresa"), (CLI_b + .14, fc), (e, "k_alivio")]; lk = [(0, (0, .5)), (PIL_b - .05, ar), (CLI_b - .30 - d, (round(-.3 * px, 2), .95)), (CLI_b - .02, (round(-.5 * px, 2), -.7)), (e, (.4 * s_, -.3))]
    ti = [(0, 5 * s_), (PIL_b, round(-5 * px + (3 if i % 2 else -3), 1)), (CLI_b + .02, 7 * s_), (CLI_b + .30, -4 * s_), (e, 6 * s_)]; imp = [(PIL_b - .08 + .02 * (i % 4), -.09), (PIL_b + .10, .06), (CLI_b + .02, .10), (CLI_b + .27, .05), (e, -.06)]; le = [(0, 0), (PIL_b - .05, 3 * s_), (CLI_b + .02, -5 * s_), (CLI_b + .28, 2 * s_), (e, 4 * s_)]
    can = dict(s03="k_aburrido", s08="k_triste", s01="k_preocupado", s07="k_aburrido").get(w, "k_aburrido")
    c += [(e + .5, can), (RI0_b + .12 + d, "k_contento"), (RI1_b + .25 + d, can), (CIE_b + .10 + d, "k_deadpan"), (AQ6_b - .1 + d, can), (NAD6_b + .12 + d, "k_contento"), (F6_b + .08 + d, can)]
    lk += [(GEN_b + .2, (.5, -.2)), (RI0_b + .1 + d, (-.5 * s_, 0)), (TIR_b + .1 + d, (.5, .2)), (CIE_b + .2 + d, (-.6, .5)), (AQ6_b + d, (.5, 0)), (ENC6_b + d, (-.3, -.4)), (NAD6_b + .1, (.5, .1)), (F6_b + d, (0, -.4))]
    ti += [(RI0_b + .1 + d, -7 * s_), (TIR_b + .2 + d, 6 * s_), (CIE_b + .3 + d, -4 * s_), (AQ6_b + .1 + d, 8 * s_), (ENC6_b + .1 + d, -6 * s_), (NAD6_b + .1, 5 * s_)]; imp += [(RI0_b + .15 + .14 * k + d, .03) for k in range(4)] + [(NAD6_b + .15 + .15 * k + d, .03) for k in range(3)]
    for n, (a, b, c0, f) in enumerate(VUE_b):
        q = [S1_b, S2_b, S3_b, COR7_b][n]; fin = n == 3; cd = (fc, "k_panico", "k_miedo", "k_ido")[n]
        c += [(q + .05 + d * .5, "k_susto")] * (not fin) + [(b - .04, cd)]; lk += [(q + .05 + d * .5, (0, .9)), (b, ar)]; ti += [(q + .06, 7 * s_), (b, round(-5 * px, 1))]; imp += [(q + .05 + d, .07), (b, -.09), (b + .1, .05)]
        if not fin: cc = CLINCS_b[n + 1]; lk += [(cc - .03, (round(-.5 * px, 2), -.7))]; imp += [(cc + .01, .09)]; c += [(cc + .09 + d * .5, ("k_alivio", "k_aburrido", "k_ido")[n])]; ti += [(cc + .02, -7 * s_)]
    c += [(SIE_b + .08 + d, {"s03": "k_deadpan", "s08": "k_ido", "s06": "k_triste"}.get(w, "k_aburrido"))]; lk += [(SIE_b + .1 + d, (.3 * s_, -.5)), (C4_b + .06, (-.3 * s_, -.7))]; ti += [(SIE_b + .15 + d, -9 * s_ if w != "s03" else 15), (C4_b + .02, 5 * s_ if w != "s03" else 17)]
    if ay: c = [(0, "k_deadpan")]
    le += [(SIE_b + .12 + d, 5 * s_)]
    return [sorted(x, key=lambda v: v[0]) for x in (c, lk, ti, imp, le)]
CL_b = {w: cl_b(w, i) for i, w in enumerate(PILA_b)}
def sitio_b(t, w):
    K, Y, G = RUTA_b[w]; f, lg, wb, k = va(w, t, K, 235 if w != "ge" else 225, 150, .8); y = kl(t, Y) if len(Y) > 1 else 0; n, sx = gira_b(t, G); return f, y, lg, wb, k, n, sx
ALM_b = dict(s03=dict(oL=O("almohada", 1.15, -12)), s08=dict(oR=O("oso", 1, 6)))
def soldados_b(t, s):
    for i, w in enumerate(PILA_b):
        if w in ("ge", "ay"): continue
        x0, z0, a, br, ll = SALE_b[w]; e = CLI_b + .80
        if t < a or (w not in E3_b and e + 1.0 <= t < VUE_b[0][0] - .06): continue
        if t >= VUE_b[0][0] - .1 and w not in VUELTA_b and w not in E3_b: continue
        if w == "s01" and t > VUE_b[0][1]: continue
        f, y, lg, wb, k, nu, sx = sitio_b(t, w); air = 0
        if br and t < a + .5: y = sube_b(t, a); y = -2.0 if y is None else y
        c, lk, ti, imp, le = CL_b[w]; alto = t >= PIL_b - .4 and y > .25; cor = k > .3; h = abs(wb)
        LL, RR = bra(wb, .30, .96, .30) if cor else ((-.22, .74), (.22, .74)); q = t - a
        if br and q < .5: LL, RR = (-.52, 1.75), (.52, 1.62)
        elif PIL_b - .1 < t < CLI_b + .6: LL, RR = ((-.20, .98), (.20, .90)) if i % 2 else ((-.24, .74), (.22, 1.04))
        elif not cor and e + .8 < t < S1_b:      # los de detrás: se rascan, bostezan, se apoyan
            m = i % 3; LL, RR = st(t, [(0, ((-.26, .80), (.26, .78))), (RI0_b + .1 + .05 * i, ((-.24, .96), (.30, .80))), (TIR_b + .3 + .08 * i, ((-.28, .76), (.12, 1.28 if m != 1 else .86))), (AQ6_b + .15 + .07 * i, ((-.30, .88), (.28, .74))), (NAD6_b + .1 + .05 * i, ((-.20, 1.0), (.24, .98))), (F6_b + .05, ((-.27, .72), (.27, .72)))])
        dor = w == "s03" and t > SIE_b + .22
        x = dict(nuca=1 if nu else None, sx=sx if sx < .999 else None, dormido=1 if dor else None, n2=dict(ex=OJ) if t > CLI_b + .7 else None, oL=NADA, oR=NADA); x.update(ALM_b.get(w, {}) if t > CLI_b + .7 or w == "s03" else {})
        if alto: x.update(noContacto=1, corteP=[[-1, y + .42, f[1]], [1, y + .42, f[1]]])
        legs = lg if y < .05 else mezP_b(PARA_b, VUELO_b, min(1, y / .3)) if br and q < .6 or cor else None
        pj(s, w, w, [f[0], f[1]], dict(rap=1.3, c=c, lk=lk, ti=ti, imp=imp + [(a + .01, .14), (a + .47, -.12)] * br, le=[(0, 0)] + le if not cor else [(0, 7 if f[0] < 0 else -7)], L=[(0, LL)], R=[(0, RR)], be=[(0, 0), (SIE_b + .2, 16 if w == "s03" else 6 - 12 * (i % 2))]), legs=legs, air=y, **x)
        if br: polvo(s, a + .46, [x0, 0, z0 + .1], .35, 5, i, .5, "#a8744c", .45)
# ================= EL GENERAL =================
SE_b = [.12, .30, 2.92]
def general_b(t, s):
    v, a = vaiv_b(t); R = RUTA_b["ge"]; c, lk, ti, imp, le = [list(x) for x in CL_b["ge"]]
    if t < ATE_b:
        u = lin(SAL_b, ATE_b, t); f = [SE_b[0] + v[0], SE_b[1] + v[1], SE_b[2] + v[2]]; lg = TUMBA; rot = 2.2 * a
        if u > 0: f = [lerp(SE_b[0], .05, u), lerp(SE_b[1], 0, u) + 1.25 * 4 * u * (1 - u), lerp(SE_b[2], .9, u)]; lg = mezP_b(TUMBA, VUELO_b, u / .35) if u < .7 else mezP_b(VUELO_b, PARA_b, (u - .7) / .3); rot = 2.2 * a * (1 - u)
        nu, sx = gira_b(t, R[2]); K = dict(rap=1.1,
            c=[(0, "k_tranquila"), (T_2 + .55, "k_contento"), (15.15, "k_tranquila"), (15.95, "k_orgullo"), (MEC_b + .1, "k_contento"), (AQ_b - .1, "k_orgullo"), (NAD_b - .05, "k_carcajada"), (F4_b + .22, "k_contento"), (SIL_b + .02, "k_sorpresa"), (BOM_b - .04, "k_panico")],
            L=[(0, (-.72, 1.20)), (14.95, (-.16, 1.34)), (15.75, (-.70, 1.12)), (MEC_b + .15, (-.76, 1.30)), (AQ_b - .05, (-.70, 1.42)), (ENC_b, (-.74, 1.16)), (NAD_b - .16, (-.62, 1.05)), (NAD_b + .02, (-.70, 1.86)), (F4_b + .1, (-.66, 1.40)), (V5_b + .05, (-.30, 1.34)), (SIL_b + .03, (-.58, 1.26)), (BOM_b - .02, (-.76, 1.75)), (SAL_b + .2, (-.55, 1.5))],
            R=[(0, (.60, 1.20)), (T_2 + .5, (.66, 1.36)), (15.3, (.50, 1.0)), (16.0, (.52, 1.72)), (MEC_b + .2, (.66, 1.36)), (AQ_b, (.72, 1.20)), (ENC_b, (.74, 1.72)), (NAD_b, (.66, 1.36)), (V5_b, (.56, 1.05)), (SIL_b + .04, (.70, 1.30)), (BOM_b - .02, (.74, 1.80)), (SAL_b + .2, (.55, 1.55))],
            le=[(0, -24), (15.0, -19), (15.8, -25), (MEC_b + .2, -27), (AQ_b, -22), (ENC_b, -26), (NAD_b, -21), (F4_b + .2, -25), (SIL_b, -19), (SAL_b, -8), (SAL_b + .15, 0)], ti=[(0, 14), (15.0, 5), (15.85, 17), (MEC_b + .2, 9), (AQ_b, 16), (ENC_b, 7), (NAD_b, 20), (V5_b, 11), (SIL_b + .03, 4), (BOM_b, -6)],
            lk=[(0, (.2, .1)), (14.95, (-.5, -.3)), (15.8, (.5, .2)), (MEC_b, (.7, 0)), (AQ_b, (.1, .2)), (ENC_b, (.3, .8)), (NAD_b, (-.3, .8)), (V5_b, (-.5, -.2)), (SIL_b + .05, (.2, .9)), (BOM_b, (0, .9))], be=[(0, 0), (15.0, 8), (15.8, -6), (NAD_b, -12), (V5_b, 4), (SIL_b, -6)],
            imp=[(T_2 + .02, -.07), (15.2, .03), (15.45, .03), (15.95, .05), (NAD_b, .07), (SIL_b + .03, .06), (BOM_b, .05), (SAL_b - .10, -.13), (SAL_b + .02, .13)], b=[(AQ_b, tw(4, "encuentra", 0, True)), (NAD_b, F4_b)])
        pj(s, "ge", "ge", f, K, legs=lg, rot=round(rot, 2), noContacto=1, nuca=1 if nu else None, sx=sx if sx < .999 else None, oL=O("coco", 1.05, -4) if t < BOM_b else NADA, oR=NADA); return
    f, y, lg, wb, k, nu, sx = sitio_b(t, "ge"); cor = k > .25; bot2 = visto(t, COGE_b + .04, S1_b + .22)
    ag = kl(t, [(0, 0), (COGE_b - .28, 0), (COGE_b, 1), (COGE_b + .10, 1), (COGE_b + .36, 0), (99, 0)]); pb = bote1_b(min(t, COGE_b))["p"]
    LL, RR = bra(wb, .34, .98, .34) if cor and not ag else ((-.30, .80), (.30, .80))
    if not cor or ag:
        LL = st(t, [(0, (-.26, .96)), (CLI_b + .02, (-.40, 1.20)), (CLI_b + .30, (-.26, .96)), (CLI_b + .6, (-.32, .70)), (COGE_b - .22, anca([pb[0], pb[1] + .10, pb[2]])), (COGE_b + .10, (-.62, 1.22)), (RI0_b + .25, (-.52, .98)), (TIR_b - .06, (-.60, 1.62)), (CIE_b - .02, (-.66, 1.10)), (CIE_b + .32, (-.50, 1.30)), (AQ6_b - .05, (-.60, .98)), (ENC6_b - .04, (-.80, 1.28)), (NAD6_b - .14, (-.56, .96)), (NAD6_b + .01, (-.58, 1.80)), (F6_b + .1, (-.58, 1.12)), (S1_b + .04, (-.54, 1.24)), (S1_b + .17, (-.50, 1.70)), (VUE_b[0][1], (-.26, .96)), (SIE_b + .1, (-.34, .70))])
        RR = st(t, [(0, (.26, .98)), (CLI_b + .02, (.40, 1.22)), (CLI_b + .30, (.26, .98)), (CLI_b + .6, (.34, .72)), (COGE_b - .22, (.52, .96)), (COGE_b + .14, (.42, .92)), (RI0_b - .02, (.10, .80)), (RI1_b + .02, (.44, .94)), (TIR_b, (.58, 1.90)), (CIE_b, (.06, 1.62)), (CIE_b + .36, (.12, 1.60)), (AQ6_b - .04, (.06, .98)), (ENC6_b - .04, (.66, 1.32)), (NAD6_b, (.42, .92)), (F6_b + .06, (.20, .84)), (S1_b + .05, (.50, 1.30)), (VUE_b[0][1], (.26, .98)), (SIE_b + .14, (.34, .68))])
    c = [q for q in c if q[0] < CLI_b + .5] + [(CLI_b + .62, "k_alivio"), (V6_b + .1, "k_pillo"), (COGE_b + .12, "k_carcajada"), (TIR_b - .03, "k_orgullo"), (CIE_b + .62, "k_carcajada"), (AQ6_b - .03, "k_orgullo"), (NAD6_b - .02, "k_carcajada"), (S1_b + .03, "k_sorpresa"), (S1_b + .18, "k_panico")] + [q for q in c if q[0] > S1_b + .3]
    lk = [q for q in lk if q[0] < CLI_b + .5] + [(V6_b, (-.3, -.7)), (COGE_b + .08, (-.5, .3)), (RI0_b, (.1, .5)), (RI1_b, (-.5, .1)), (TIR_b, (.3, .9)), (CIE_b, (0, 0)), (CIE_b + .6, (-.5, .1)), (AQ6_b, (.2, .1)), (ENC6_b, (.5, .2)), (NAD6_b, (-.4, .8)), (F6_b, (-.5, 0))] + [q for q in lk if q[0] > S1_b]
    ti = [q for q in ti if q[0] < CLI_b + .5] + [(V6_b, -5), (COGE_b - .2, -10), (COGE_b + .12, 8), (RI0_b, 15), (RI0_b + .25, 4), (RI1_b + .03, -7), (TIR_b, 9), (CIE_b, -9), (CIE_b + .3, 7), (AQ6_b, -6), (ENC6_b, 9), (NAD6_b, 16), (F6_b + .05, 5)] + [q for q in ti if q[0] > S1_b]
    le = [q for q in le if q[0] < CLI_b + .5] + [(V6_b, 4), (COGE_b - .26, 20), (COGE_b + .08, 4), (RI0_b, -9), (RI0_b + .28, 6), (RI1_b + .02, 4), (TIR_b, -6), (CIE_b, 7), (CIE_b + .32, -4), (AQ6_b, 5), (ENC6_b, -4), (NAD6_b, -9), (F6_b + .08, 5), (S1_b + .04, -4), (SIE_b + .1, 5)]
    imp = imp + [(COGE_b + .12, .06)] + [(RI0_b + .11 * j, .055) for j in range(6)] + [(TIR_b, .05), (CIE_b, -.05), (AQ6_b, .05), (ENC6_b, .05), (NAD6_b - .08, -.05), (NAD6_b + .02, .08), (NAD6_b + .25, .04), (NAD6_b + .38, .04)]
    be = [(0, 0), (RI0_b, -14), (RI0_b + .28, 8), (TIR_b, -8), (CIE_b, 10), (AQ6_b, -6), (ENC6_b, 6), (NAD6_b, -14), (F6_b, 4), (SIE_b + .1, 12)]
    if ag > .01: lg = dict(hip=[round(-40 * ag, 1), round(14 + 250 * ag, 1)], L=[round(-50 * ag, 1), 0], R=[round(60 * ag, 1), 0], rotL=0, rotR=0, kneeOut=.55)
    pj(s, "ge", "ge", f, dict(rap=1.3, c=c, lk=lk, ti=ti, imp=imp, le=[(0, 7)] if cor and nu else [(0, 0)] + le, be=be, L=LL if isinstance(LL, dict) else [(0, LL)], R=[(0, RR)], b=[(RI0_b, RI1_b), (TIR_b, tw(6, "ciegas", 0, True)), (AQ6_b, F6_b)]), legs=lg, nuca=1 if nu else None, sx=sx if sx < .999 else None, oL=O("botella", 1.2, 10, ag="cuello") if bot2 else NADA, oR=NADA, n2=dict(ex=OJ) if t > C1_b else None)
# ================= EL AYUDANTE: NUNCA LEVANTA LA VISTA DE LA LIBRETA =================
def ayudante_b(t, s):
    e = CLI_b + .80
    if e + 1.0 <= t < VUE_b[0][0] - .06: return
    f, y, lg, wb, k, nu, sx = sitio_b(t, "ay"); c, lk, ti, imp, le = [list(x) for x in CL_b["ay"]]; cor = k > .3; v, _ = vaiv_b(t); em = visto(t, MEC_b - .12, MEC_b + .30)
    rs = [(.26, 1.02), (.12, 1.10), (.20, 1.04), (.10, 1.12), (.22, 1.08)]; n = int((t - T_2) / .31)      # escribe: cada trazo cae en otro sitio de la hoja
    LL, RR = (-.20, 1.16), (rs[n % 5] if not (16.05 < t < MEC_b + .5 or AQ_b < t < ENC_b or SIL_b < t < SAL_b + .3) else (.30, .96))
    if visto(t, MEC_b - .30, MEC_b + .5): RR = (-.10, .92) if em else (.22, 1.0)
    if visto(t, AQ_b, ENC_b): RR = (.16, 1.52)      # se sube las gafas
    if cor: RR = bra(wb, .24, .94, .22)[1]
    if t > PIL_b: LL, RR = (-.22, 1.06), (.12, 1.04)
    lk = [(0, (-.6, .1)), (T_2 + .7, (-.2, -.7)), (15.7, (-.7, .1)), (16.5, (-.2, -.6)), (MEC_b - .2, (-.8, -.2)), (MEC_b + .4, (-.3, -.7)), (AQ_b + .1, (-.6, .1)), (ENC_b + .1, (0, .8)), (NAD_b + .05, (-.7, .3)), (F4_b + .1, (-.2, -.7)), (SIL_b + .12, (0, .9)), (BOM_b + .02, (-.6, .3)), (SAL_b + .15, (-.1, -.6)), (PIL_b, (0, -.6)), (CLI_b + .1, (.3, -.8)), (CLI_b + .5, (0, -.6)), (VUE_b[0][1], (0, -.6))]
    ti = [(0, -5), (T_2 + .7, 4), (15.7, -6), (16.5, 3), (MEC_b - .15, -9), (MEC_b + .4, 4), (AQ_b + .05, -6), (ENC_b + .1, 5), (NAD_b + .1, -7), (F4_b + .1, 4), (SIL_b + .1, -4), (BOM_b, 6), (PIL_b, 3), (CLI_b + .03, -5), (C1_b, 5), (C2_b, -5), (C3_b, 5)]
    x = dict(nuca=1 if nu else None, sx=sx if sx < .999 else None)
    if t >= PIL_b - .4 and y > .25: x.update(noContacto=1, corteP=[[-1, y + .42, f[1]], [1, y + .42, f[1]]])
    pj(s, "ay", "ay", f, dict(rap=1.2, c=c, lk=lk, ti=ti, imp=imp + [(MEC_b - .02, .05), (NAD_b + .2, -.04)], le=[(0, 0), (MEC_b - .28, 5), (MEC_b - .08, -11), (MEC_b + .32, 0), (SIL_b + .1, 3), (SAL_b, 0)] + [(PIL_b, 2), (CLI_b + .03, -4), (CLI_b + .5, 2)], L=[(0, LL)], R=[(0, RR)], be=[(0, 0), (T_2 + .7, 8), (15.7, -4), (16.5, 7), (MEC_b, -6), (ENC_b, -5), (F4_b, 8), (SIL_b, -5)]), legs=lg, air=y, oL=O("libreta", .95, -6), oR=NADA, **x)
# ================= LAS BOTELLAS =================
B2_b = suelo(CE2_b, 540, 1690)
def bote_b(t, t0, P, V, T=(.27, .19, .13), s=1.35, desde=9., an=112, rueda=0):      # cae del cielo, bota tres veces y se tumba · P = primer golpe, V = cuánto avanza en cada bote
    if t < t0 - .36: return None
    x, z = P; y0 = .09 * s; a = an
    if t < t0: u = (t0 - t) / .36; y = y0 + desde * u * (.55 + .45 * u); a = an - 420 * u
    else:
        r = t - t0; y = y0; n = 0
        for j, d in enumerate(T):
            g = min(1, r / d); x += V[0] * g; z += V[1] * g; h = (.62, .26, .08)[j]
            if r < d: y = y0 + h * 4 * g * (1 - g); a = an + (360 * g if j == 0 else 40 * math.sin(g * pi) * (1 - 2 * (j % 2))); break
            r -= d
        else: w = 1 - math.exp(-r * 4); x += rueda * w * .0 + V[0] * .5 * w; z += rueda * w
    return dict(p=r3([x, y, z]), r=giroB(CE2_b, a, 12), s=s)
def bote1_b(t): return bote_b(t, CLI_b, (B2_b[0] + .10, B2_b[2]), (-.06, -.17), rueda=-.62) or dict(p=[0, -9, 0], r=[0, 0, 0], s=1)
CAE_b = [(C1_b, (-.52, -2.50), (-.05, -.05), (.14, .10, .08)), (C2_b, (.56, -2.62), (.05, -.04), (.13, .09, .07)), (C3_b, (-.02, -2.45), (.04, -.05), (.12, .09, .07)), (C4_b, (-.98, -2.75), (-.04, -.05), (.16, .11, .08))]
def botellas_b(t, s):
    L = []
    if t < COGE_b + .04:
        b = bote1_b(t)
        if b["p"][1] > -1: amb(s, botella=b)
    for n, (a, P, V, T) in enumerate(CAE_b):
        b = bote_b(t, a, P, V, T, 1.25, 8.5, (112, 70, 250, 100)[n])
        if b: L.append(b["p"] + b["r"] + [b["s"]])
    y = t - S1_b - .22
    if 0 <= y < 1.1: q = [GE3_b[0] - .45 + 2.6 * y, 1.75 + 2.4 * y - 4.9 * y * y, GE3_b[2] + .2 + .8 * y]; L += [r3(q + [y * 9, 0, y * 7]) + [1.2]] if q[1] > .1 else []      # la que suelta el general
    if L: amb(s, botellas=L)
    for k, (a, T) in enumerate([(CLI_b, (.27, .19, .13)), (C1_b, (.14, .10)), (C2_b, (.13, .09)), (C3_b, (.12,)), (C4_b, (.16,))]):
        t0 = a
        for j in range(len(T)):
            if visto(t, t0 - .001, t0 + .15 - .03 * j):
                P = (B2_b[0] + .10 - .06 * j, .10, B2_b[2] - .17 * j) if k == 0 else (CAE_b[k - 1][1][0] + CAE_b[k - 1][2][0] * j, .10, CAE_b[k - 1][1][1] + CAE_b[k - 1][2][1] * j)
                u = (t - t0) / .15; s.fx.append(dict(t="clinc111", r=round((1.15 if k == 0 else .72 if k < 4 else .5) * (1, .68, .45)[j], 2), a=round(.45 + .55 * eo(u + .3), 2), c=[round(v) for v in pr(CAM, P)[:2]]))
            t0 += T[j]
    polvo(s, CLI_b, [B2_b[0] + .1, 0, B2_b[2]], .28, 6, 3, .5, "#b98052", .5); [polvo(s, q[0], [q[1][0], 0, q[1][1]], .2, 4, 5, .4, "#b98052", .4) for q in CAE_b]
    if CLI_b <= t < CLI_b + .3: sacude(s, CLI_b, 5, 9, .3)
# ================= LO DEMÁS: COCO, HOJAS, PUERTA, LUNA =================
COC_b = [.0, 0, 0]
def mundo_b(t, s):
    v, _ = vaiv_b(t); M = [[-1.9, 0, 3.6, .9, 0, .3, 0, 1], [1.95, 0, 3.4, .9, 0, 1.2, 0, 1], [-1.45, 0, -.55, .95, 0, .7, 0, 1], [1.55, 0, -.85, .95, 0, 2.1, 0, 1], [-2.1, 0, -2.3, .7, 0, .4, 0, 1], [2.15, 0, -2.2, .7, 0, 2, 0, 1]]
    for w, (x, z, a, br, ll) in SALE_b.items():
        if br: M += hojas_b(s, a, x, z + .25, 7, sum(map(ord, w)))
    q = t - T_2      # hojas que ha arrancado la botella al entrar
    if -.2 <= q < 2.4:
        for j in range(5): M.append(r3([(-.5 + .28 * j) + .18 * math.sin(q * 3 + j), 3.1 - .75 * (q + .2) - .15 * j, 4.4 - .1 * j, .10 + .02 * j, q * 2 + j, q * 1.3 + j * 2, q * 1.7]) + [3]) if 3.1 - .75 * (q + .2) - .15 * j > .03 else None
    pu = kl(t, [(0, 0), (PIL_b - .66, 0), (PIL_b - .46, 2.10), (PIL_b - .34, 1.86), (PIL_b - .2, 1.95), (CLI_b + .6, 1.95), (RIE_b + .3, 1.75), (99, 1.75)]) + sum(-.10 * golpe(t, b, 9, 26) for a, b, _, _ in VUE_b)
    lu = kl(t, [(T_2, [-.30, .62, .9]), (SAL_b, [-.28, .62, .9]), (PIL_b, [.55, .8, .9]), (S1_b - .5, [-.62, .62, 1.0]), (S1_b + .3, [-.50, .60, 1.0]), (S2_b, [-.10, .62, 1.0]), (S3_b, [.28, .62, 1.0]), (COR7_b, [.52, .58, 1.0]), (T_3, [.62, .5, 1.3])]); ld = kl(t, [(T_2, [-.55, .62, .50]), (S1_b, [-.55, .60, .50]), (S2_b, [-.25, .68, .55]), (S3_b, [-.05, .68, .55]), (COR7_b, [-.35, .62, .52]), (T_3, [-.55, .60, .50])])
    amb(s, matas=M, gramo=[.66, 0, 4.25, .72], luna=r3([lu[0], lu[1], -1, lu[2]]), luzD=r3(ld), puerta=round(pu, 3), hamaca=v)
    if T_2 <= t < PIL_b - .3:
        for n, (x, y, g, e) in enumerate(((330, 1555, -78, .85), (150, 1700, 0, .9))): suelto(s, f"coco{n}_b", "coco", suelo(VISTA_2, x, y), 0, e, dict(so=1, **(dict(gi=g) if g else {})))
        y = t - BOM_b
        if y >= 0:      # el coco que se le cae: bota y rueda
            A = un(VISTA_2, 118, 1120, 4.75); tc = .46; x = A[0] + .10 * min(y, 1.1); h = A[1] - .5 * 10.5 * y * y if y < tc else .30 * 4 * max(0, (y - tc) / .34) * (1 - (y - tc) / .34) if y < tc + .34 else 0
            suelto(s, "cae_b", "coco", [x, max(0, h), A[2] + .5 * min(y, 1.1)], -150 * min(1, y / .8), .95, dict(so=1) if h < .05 else {})
            if y < .6: gotas(s, BOM_b + .02, A, [.3, 1.4, .6], 9, 7, "#f4efe0", .022, .55, 9.8, 1.0, "#3a2414")
    gotas(s, NAD_b + .06, [v_ + d for v_, d in zip(un(CAM, 190, 800, 4.7), (0, 0, 0))], [-.1, 1.6, .3], 8, 3, "#f4efe0", .02, .6, 9.8, .9, "#3a2414")
    polvo(s, ATE_b, [.05, 0, 1.0], .5, 7, 2, .6, "#b98052", .5)
    for a, b, c, f in VUE_b[:3]: polvo(s, b - .05, [0, 0, -4.1], .6, 6, 4, .45, "#b98052", .4); polvo(s, a + .08, [0, 0, -3.3], .5, 5, 8, .4, "#b98052", .35)
    for j in range(7): polvo(s, COR_b - .5 + .13 * j, [(-.8, .9, -.3, 1.3, .2, -1.2, .6)[j], 0, -.2 - .55 * j], .36, 4, j, .5, "#b98052", .4)
    if PIL_b - .1 <= t < PIL_b + .4: sacude(s, PIL_b - .1, 9, 14, .4)
# ================= CÁMARA: una sola curva =================
KC_b = [(T_2, VISTA_2), (AQ_b, V8((.09, 1.50, 7.15), (.04, 1.83, 0), 45.6)), (SIL_b, V8((.07, 1.53, 6.80), (.05, 1.87, 0), 45.2)), (BOM_b + .25, V8((.05, 1.66, 6.62), (.05, 1.92, 0), 48.5)), (TRE_b + .55, V8((.02, 1.98, 5.35), (.02, 1.70, -2), 55)), (COR_b + .10, V8((.02, 1.86, 3.35), (.01, 1.66, -4), 57)), (PIL_b, V8((.03, 1.02, 1.62), (0, 1.66, -6), 54.6)), (CLI_b + .1, CE2_b), (V6_b - .1, V8((.03, .97, 1.28), (0, 1.62, -6), 53.6)), (RI0_b, V8((-.09, 1.37, .66), (-.02, 1.31, -6), 50.4)), (AQ6_b, V8((-.10, 1.41, .48), (.01, 1.33, -6), 49.4)), (F6_b, V8((-.09, 1.40, .56), (-.01, 1.33, -6), 50)), (VUE_b[0][1] + .1, V8((.0, 1.12, 1.55), (0, 1.86, -6), 55)), (S3_b, V8((.02, 1.14, 1.80), (0, 1.90, -6), 55.5)), (SIE_b + .05, V8((-.05, 1.27, 1.15), (-.01, 1.60, -6), 53)), (T_3 - .10, VISTA_3), (T_3 + 1, VISTA_3)]
PLB2 += [(T_2, 0, lambda t: kl(t, KC_b), {})]
FB2 += [mundo_b, general_b, ayudante_b, soldados_b, botellas_b]
# ---------- empalmes con el avión: la base sigue viva mientras la cámara entra (tramo 1) y sale (tramo 3)
def ve_b(t, s):
    if not (T_2 - 1.3 < t < T_2 or T_3 <= t < T_3 + .8) or CAM[1] > 90 or any(c["id"] in ("ge", "s03") for c in s.ch): return
    ex = dict(s.ex); mundo_b(t, s); general_b(t, s); ayudante_b(t, s)
    if t >= T_3: soldados_b(t, s); b = ex.get("botellas") or []; botellas_b(t, s); s.ex["botellas"] = list(b) + [q for q in s.ex.get("botellas", []) if q not in b]
    m = s.ex["matas"]; s.ex.update(ex); s.ex["matas"] = list(ex.get("matas") or []) + m
FA1.append(ve_b); FA3.append(ve_b)
