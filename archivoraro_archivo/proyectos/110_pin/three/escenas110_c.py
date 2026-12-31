# escenas110_c.py — (lo carga escenas110.py) PARTE C, frases 11 a 18, de T_BC (37,00) al final. Dos cortes: T_C1 y T_C2. Todo nombre propio acaba en _c.
# Recorrido: el rico teclea sin mirar → traca, móvil, saldo cero, APAGÓN → la calle levanta el vaso → ¡Paga el tonto! → su tarjeta · CORTE · la mansión blanca se pinta, no cobra → la mansión se abre → la nevera · CORTE · el manteo → el cielo → amanece → la cartera vacía → otro bote → empalma con el fotograma 0 (usa pintor_a y vista_a de la parte A con tiempo negativo).
# ================= MOMENTOS =================
PIN_c, NI_c, MIR_c, QUE_c, CAS_c, ESE_c, MIS_c, SUY_c, F11_c = tw(11, "PIN"), tw(11, "ni"), tw(11, "mira"), tw(11, "qué"), tw(11, "casualidad"), tw(11, "es"), tw(11, "mismo"), tw(11, "suyo"), ult(11)
V12_c, PLE_c, TRA_c, VIB_c, MOV_c, SAL_c, CER_c, F12_c = ini(12), tw(12, "plena"), tw(12, "traca"), tw(12, "vibra"), tw(12, "móvil"), tw(12, "saldo"), tw(12, "cero"), ult(12)
V13_c, LEV_c, VAS_c, HAC_c, PAG_c, TON_c, F13_c = ini(13), tw(13, "levanta"), tw(13, "vaso"), tw(13, "hacia"), tw(13, "paga"), tw(13, "tonto"), ult(13)
V14_c, TAR_c, ESS_c, SUA_c, F14_c = ini(14), tw(14, "tarjeta"), tw(14, "es"), tw(14, "suya"), ult(14)
V15_c, BRO_c, PIT_c, MAN_c, YNO_c, COB_c, F15_c = ini(15), tw(15, "brocha"), tw(15, "pintado"), tw(15, "mansión"), tw(15, "y"), tw(15, "cobró"), ult(15)
V16_c, NEV_c, CON_c, TJS_c, NIL_c, ECH_c, F16_c = ini(16), tw(16, "nevera"), tw(16, "con"), tw(16, "tarjetas"), tw(16, "ni"), tw(16, "echó"), ult(16)
V17_c, PGB_c, HIZ_c, INV_c, TOD_c, F17_c = ini(17), tw(17, "pagaba"), tw(17, "hizo"), tw(17, "invitar"), tw(17, "toda"), ult(17)
V18_c, BAJ_c, PGR_c, ABR_c, CAR_c, VAC_c, YEL_c, AB2_c, OTR_c, BOT_c = ini(18), tw(18, "baja"), tw(18, "pagarle"), tw(18, "abre"), tw(18, "cartera"), tw(18, "vacía"), tw(18, "y"), tw(18, "abre", 1), tw(18, "otro"), tw(18, "bote")
T_APA_c = CER_c + .05      # el apagón
T_ENC_c = PAG_c - .04      # se enciende todo
T_VUE_c = ESS_c - .22      # la tarjeta empieza a darse la vuelta
def va_c(who, t, K, A=170, B=110, cru=1):
    f, d, v, vx = camino(t, K); lg, w, b, k = anda(who, d, v, vx, A, B, cru); return P3(f), (lg if k > .08 else None), w, k
def al_c(f, dx, dy, dz=0.):      # punto a dx metros a la derecha de la pantalla y dy de alto desde los pies f, dz metros hacia la cámara
    _, F_, _, _, _, r = ejes(CAM); n = math.hypot(F_[0], F_[2]) or 1; return [f[0] + dx * r[0] - dz * F_[0] / n, f[1] + dy, f[2] + dx * r[2] - dz * F_[2] / n]
def aire_c(u, i=0): return dict(hip=[0, 0], L=[round((-60, -100, -30)[i % 3] * u), round((-120, -60, -170)[i % 3] * u)], R=[round((60, 40, 110)[i % 3] * u), round((-60, -140, -70)[i % 3] * u)], rotL=20 * u, rotR=-14 * u, kneeOut=.4)
def sal_c(t, *J): return max([0] + [h * hop(lin(a, a + d, t)) for a, d, h in J])      # saltos (hora, dura, alto)
def vis_c(p): a = pr(CAM, p); return a[2] > .3 and -60 < a[0] < 1140 and -80 < a[1] < 2000
def ho_c(o, id, k, foot, s_, rot=0, who="ri", **x): o.ch.append(ob(id, k, foot, MD[who][0] * s_, rot=rot, **x))
# ================= CÁMARA =================
def vk_c(t, K):      # K = [(hora, sitio, mira, lente)…]: sitio, giro e inclinación en una sola curva
    Q = []
    for a, p, l, f in K: d = [l[i] - p[i] for i in range(3)]; Q.append((a, list(p) + [math.degrees(math.atan2(d[0], -d[2])), math.degrees(math.atan2(d[1], math.hypot(d[0], d[2]))), f]))
    G = [math.exp(-(j / 2.4) ** 2) for j in range(-5, 6)]; L = [kl(t + .034 * j, Q) for j in range(-5, 6)]; k = [sum(g * q[i] for g, q in zip(G, L)) / sum(G) for i in range(6)]; y, q = rad(k[3]), rad(k[4]); p = k[:3]
    return p + [p[0] + math.sin(y) * math.cos(q) * 5, p[1] + math.sin(q) * 5, p[2] - math.cos(y) * math.cos(q) * 5] + [k[5], 0]
R0_c = [.50, 0., 21.15]
_b = VISTA_BC
K1_c = [(T_BC - .5, _b[:3], _b[3:6], 63), (T_BC, _b[:3], _b[3:6], 63), (MIR_c + .10, (.92, 2.70, 30.2), (.98, 1.95, 14), 36.5), (MIS_c, (.72, 2.62, 30.0), (.86, 1.90, 14), 35.5), (PLE_c, (-.35, 2.2, 28.4), (.45, 2.3, 14), 43), (VIB_c + .15, (-1.35, 1.80, 25.2), (.42, 1.55, 20), 50), (SAL_c + .25, (-1.05, 1.72, 23.95), (.52, 1.33, 21.15), 50), (T_APA_c + .10, (-1.0, 1.70, 23.80), (.53, 1.33, 21.15), 50),
    (V13_c + .05, (-.90, 1.74, 24.1), (.53, 1.40, 21.15), 51), (VAS_c, (-.35, 2.35, 25.5), (.50, 1.95, 19), 58), (PAG_c, (.10, 2.88, 26.25), (.36, 3.10, 10), 66), (TON_c + .25, (.30, 2.90, 26.35), (.34, 3.16, 10), 67), (TAR_c + .05, (.40, 2.25, 24.9), (.42, 1.95, 18), 58), (SUA_c, (.44, 1.66, 23.62), (.38, 1.22, 21.15), 50), (T_C1 + .3, (.45, 1.62, 23.40), (.36, 1.18, 21.15), 50)]
def cam1_c(t):
    v = vk_c(t, K1_c); y = t - T_ENC_c
    if 0 <= y < 1: v[6] += 3.2 * math.exp(-5 * y) * math.sin(min(1, y * 9) * pi / 2)
    return v
# ================= LOS FUEGOS =================
COL_c = [("#ff3f7f", "#ffe0f0"), ("#ffb020", "#fff6c8"), ("#38c8ff", "#e8fbff"), ("#5dff8a", "#f0ffe0"), ("#b56bff", "#f4e6ff"), ("#ff5a3a", "#ffe4c8")]
FU_c = [(T_BC + 1.15, -9, 27, 13, 1, "sauce"), (T_BC + 1.65, 9, 31, 12, 3, "bola"), (CAS_c + .15, -4, 35, 14, 0, "bola"), (ESE_c, 12, 26, 12, 2, "palma"), (MIS_c + .12, -12, 32, 14, 4, "bola"), (SUY_c + .18, 5, 27, 15, 1, "bola")]      # (estalla, grados a la derecha, grados de alto, radio, color, tipo)
_n = 0
for _j in range(17): FU_c.append((PLE_c + .02 + .155 * _j, (-14, 6, 24, -4, 14, 34, 2, 28, -10, 40, 18, 9, 30, 48, 20, 38, 12)[_j], (22, 33, 24, 27, 19, 30, 36, 21, 31, 25, 29, 17, 32, 22, 26, 19, 24)[_j], (9, 14, 10, 12, 8, 13, 11)[_j % 7], _j % 6, ("bola", "palma", "bola", "aro", "bola", "sauce", "bola")[_j % 7]))
FU2_c = [(T_ENC_c + d, az, el, r, c, k) for d, az, el, r, c, k in ((0, 0, 32, 19, 1, "sauce"), (.02, -12, 25, 15, 0, "bola"), (.03, 13, 26, 15, 2, "bola"), (.10, -5, 20, 9, 3, "bola"), (.12, 7, 19, 9, 4, "bola"), (.16, -16, 34, 13, 5, "palma"), (.20, 16, 35, 13, 1, "palma"), (.42, 3, 36, 14, 0, "bola"), (.55, -9, 30, 13, 2, "palma"), (.72, 10, 31, 14, 4, "bola"), (.98, -2, 26, 13, 1, "bola"), (1.22, -13, 28, 12, 3, "bola"), (1.45, 12, 27, 13, 0, "sauce"), (1.8, 2, 31, 14, 2, "bola"))]
def cie_c(az, el, O=(.3, 2.8, 27.), D=72): c = D * math.cos(rad(el)); return [round(O[0] + c * math.sin(rad(az)), 2), round(O[1] + D * math.sin(rad(el)), 2), round(O[2] - c * math.cos(rad(az)), 2)]
def fue_c(t, L, su=.40, vi=1.6):
    o = []
    for j, (tb, az, el, r, c, k) in enumerate(L):
        if tb - su <= t < tb + vi: p = cie_c(az, el); o.append(dict(p=p, r=r, u=round(.18 * (t - tb + su) / su if t < tb else .181 + .819 * (t - tb) / vi, 4), c=COL_c[c][0], c2=COL_c[c][1], k=k, s=j + 3, d=[round(p[0] * .6, 2), 0, round(p[2] * .5, 2)]))
    return o
apa_c = lambda t: 0 if t < T_APA_c or t >= T_ENC_c + .10 else round(min(1, (t - T_APA_c + .034) / .07) * (.955 - .20 * ss(V13_c + .1, HAC_c, t) - .07 * ss(HAC_c, T_ENC_c, t)) * (1 if t < T_ENC_c else 1 - (t - T_ENC_c + .034) / .10), 3)
def mundo1_c(t, s):
    if t >= T_C1: return
    e = s.ex; os = T_APA_c <= t < T_ENC_c; e.update(hora=46.0, sinCordel=0, hideS=1, hide=["enf"] + (["farolas"] if t > T_APA_c + .1 else []), fiesta=dict(pisc=1, barb=1, sofa=1, luces=1), tarjeta=None, nubes=.4, luna=[.9, .4, .9, 1])
    D = math.dist(CAM[:3], CAM[3:6]); e["foco"] = [40, 400, .01]
    F = fuegos_b(t) + fue_c(t, FU_c) if t < T_APA_c else fue_c(t, FU2_c)
    e["fuegos"] = [f for f in F if not (os and f["u"] >= .18)]
    if os: e["fiesta"]["luces"] = .35      # se apagan las bombillas
    a = apa_c(t)
    if a > .01: s.fx.append(dict(t="apagonC", a=a, p=R0_c, k=round(1 - .10 * ss(T_APA_c, V13_c, t) + .10 * ss(HAC_c, T_ENC_c, t), 3), luz=1))
    if os:
        b = []
        for w, x, z, tv, *_ in CAL_c:
            u = ss(tv + .02, tv + .30, t)
            if u > 0: h = al_c([x, suelo(x, z), z], .52 if x < .4 else -.52, 2.12, .05); b.append(r3(h) + [round(.75 * u * (.86 + .14 * math.sin(t * 9 + x * 5)), 3)])
        if b: s.fx.append(dict(t="vasosC", b=b, r=.62))
    y = t - T_ENC_c
    if 0 <= y < .5: s.fx.append(dict(t="fogonC", a=round(.62 * math.exp(-9 * y), 3), y=560))
    sacude(s, T_ENC_c, 9, 16, .5); sacude(s, T_APA_c, 0, 5, .25)
    e["luces"] = [dict(p=r3(al_c(R0_c, .5, 2.6, 1.4)), c="#ffe2b0", i=9, d=6)]
    # serpentinas y confeti de oro que caen al encenderse
    if y > 0:
        for col, sd in (("#ffc93a", 1), ("#ff5a9a", 2), ("#38c8ff", 3), ("#ffffff", 4)):
            b = []
            for j in range(15):
                q = y - .10 * H(j, sd); x0, z0 = -3.4 + 7.6 * H(j, sd + 7), 13.5 + 6.5 * H(j, sd + 9); v = 7.2 + 3.4 * H(j, sd + 3); k = 1.6
                if q > 0: yy = .9 + (v + 2.2) / k * (1 - math.exp(-k * q)) - 1.5 * q; b.append([round(x0 + .8 * (H(j, sd + 5) - .5) * eo(q) + .12 * math.sin(q * 5 + j), 3), round(yy, 3), round(z0, 3), .055, round(q * 7 + j, 2), j + 1])
            if b: s.fx.append(dict(t="lasca110", b=b, col=col, col2="#fff1c8", tin="#2a1a3a"))
# ================= EL RICO (de T_BC al corte 1) =================
T_COP_c = PIN_c + .22      # tira la copa por encima del hombro
TEC_c = [NI_c + .04, NI_c + .22, MIR_c - .06, MIR_c + .13]      # 2 · 5 · 8 · 0
T_SLT_c, T_CAZ_c = VIB_c + .06, MOV_c + .10      # el móvil le salta del bolsillo · lo caza
DAT_c = (1.30, 1.17)      # el datáfono: x del mundo y alto
def mov_c(t):      # el móvil en el aire: sale del bolsillo, se le escurre y lo caza → (dx, dy, giro)
    a, b = T_SLT_c, T_CAZ_c; m = a + (b - a) * .52
    if t < m: u = lin(a, m, t); return .34 + .26 * u, .92 + 1.02 * u + .42 * 4 * u * (1 - u), 200 * u
    u = lin(m, b, t); return .60 - .10 * u, 1.94 - .46 * u + .30 * 4 * u * (1 - u), 200 + 152 * u
def rico1_c(t, s):
    if t >= T_C1: return
    f = list(R0_c); vib = visto(t, VIB_c - .10, T_SLT_c) or visto(t, T_CAZ_c, T_CAZ_c + .30); zu = .012 * (1 if s.i % 2 else -1) if vib else 0; f[0] += zu
    J = [(PLE_c + .02, .30, .20), (PLE_c + .34, .28, .13), (T_ENC_c + .03, .36, .30)]; h = sal_c(t, *J); f[1] += h
    tec = [(a - .07, anca(al_c(R0_c, DAT_c[0] - .5, DAT_c[1] + .16, .3))) if q == 0 else (a, anca(al_c(R0_c, DAT_c[0] - .5 + (.0, .05, -.04, .02)[i], DAT_c[1] + .02, .3))) for i, a in enumerate(TEC_c) for q in (0, 1)]
    L = [(0, (-.70, 1.62)), (PIN_c, (-.62, 1.34)), (NI_c - .1, (-.72, 1.22)), (QUE_c, (-.66, 1.40)), (CAS_c + .3, (-.74, 1.12)), (MIS_c - .14, (-.50, .92)), (MIS_c + .02, (-.82, 1.42)), (SUY_c + .25, (-.62, 1.10)), (V12_c, (-.56, 1.20)), (PLE_c, (-.74, 1.96)), (PLE_c + .34, (-.60, 1.70)), (TRA_c, (-.80, 1.98)), (VIB_c + .02, (-.66, 1.30)), (T_SLT_c + .12, (-.52, 1.52)), (T_CAZ_c, (-.62, 1.06)), (SAL_c, (-.56, .98)), (T_APA_c, (-.50, .92)), (V13_c + .1, (-.42, .84)), (LEV_c + .1, (-.36, .96)), (VAS_c + .1, (-.30, 1.02)), (HAC_c + .15, (-.40, .88)), (T_ENC_c + .02, (-.72, 1.56)), (TON_c + .10, (-.52, 1.24)), (F13_c, (-.60, 1.00)), (TAR_c - .10, (-.52, .86)), (TAR_c + .10, (-.34, .86)), (SUA_c + .16, (-.30, .84))]
    R = [(0, (.74, 1.80)), (T_BC + .08, (.20, 1.42)), (T_COP_c - .10, (.44, 1.30)), (T_COP_c, (.72, 2.02)), (T_COP_c + .12, (.66, 1.40))] + tec + [(MIR_c + .32, (.66, 1.30)), (CAS_c, (.40, .98)), (CAS_c + .35, (.62, 1.06)), (MIS_c - .14, (.46, .92)), (MIS_c + .02, (.82, 1.44)), (SUY_c + .25, (.60, 1.08)), (PLE_c, (.72, 1.98)), (PLE_c + .34, (.58, 1.66)), (TRA_c, (.78, 1.94)), (VIB_c + .02, (.50, 1.00)), (T_SLT_c + .10, (.62, 1.44)), (T_SLT_c + .24, (.80, 1.80)), (T_CAZ_c - .02, (.50, 1.44)), (T_CAZ_c + .08, (.46, 1.30)), (T_CAZ_c + .28, (.50, 1.42)), (SAL_c + .05, (.50, 1.22)), (V13_c + .2, (.46, 1.16)), (VAS_c, (.38, 1.10)), (T_ENC_c + .02, (.70, 1.60)), (TON_c + .12, (.50, 1.20)), (F13_c, (.56, .90)), (T_VUE_c + .2, (.62, .74)), (SUA_c + .1, (.52, .92))]
    kl_ = visto(t, T_CAZ_c, T_VUE_c + .22); ag = 46 * ss(T_APA_c + .4, HAC_c, t) * (1 - ss(T_ENC_c - .06, T_ENC_c + .04, t))
    lg = aire_c(min(1, h / .12)) if h > .02 else dict(quieta("ri", t, 3), **(dict(hip=[0, round(14 + ag, 1)], L=[-20 - ag * .5, 0], R=[20 + ag * .5, 0], kneeOut=.4) if ag > 1 else {}))
    g = 180 * ss(0, 1, lin(T_VUE_c, T_VUE_c + .26, t)); sT = kl(t, [(T_BC, .95), (NI_c, 1.0), (TAR_c - .1, 1.05), (SUA_c, 1.42), (99, 1.42)])
    pj(s, "ri", "ri", f, dict(rap=1.12, c=[(0, "k_carcajada"), (QUE_c - .05, "k_pillo"), (CAS_c + .35, "k_chulo"), (MIS_c - .02, "k_orgullo"), (F11_c + .05, "k_carcajada"), (VIB_c + .02, "k_sorpresa"), (T_CAZ_c + .04, "k_carcajada"), (SAL_c + .05, "k_chulo"), (SAL_c + .42, "k_sorpresa"), (T_APA_c, "k_hundido"), (V13_c + .1, "k_miedo"), (HAC_c, "k_preocupado"), (T_ENC_c, "k_susto"), (TON_c + .15, "k_miedo"), (V14_c, "k_sospecha"), (T_VUE_c + .24, "k_sorpresa"), (SUA_c + .06, "k_hundido")],
        L=L, R=R, le=[(0, 4), (T_BC + .08, -9), (T_COP_c, 8), (NI_c - .06, 9), (MIR_c + .3, -5), (CAS_c, 6), (MIS_c, -7), (V12_c, 5), (PLE_c, -10), (PLE_c + .34, 6), (TRA_c, -9), (VIB_c, 4), (T_SLT_c + .1, -8), (T_CAZ_c, 9), (SAL_c, 5), (T_APA_c, 0), (V13_c + .1, -5), (LEV_c, 6), (VAS_c, -3), (T_ENC_c, -11), (TON_c + .1, 6), (F13_c, -3), (TAR_c, 5), (SUA_c, -5)],
        lk=[(0, (.1, .4)), (T_BC + .08, (.2, .5)), (T_COP_c, (-.2, 0)), (NI_c - .1, (-.85, .05)), (MIR_c + .28, (-.4, 0)), (QUE_c + .1, (.8, .1)), (CAS_c + .3, (0, 0)), (MIS_c, (-.3, .1)), (V12_c, (-.3, .8)), (TRA_c, (.5, .8)), (VIB_c, (.5, -.7)), (T_SLT_c + .08, (.6, .6)), (T_CAZ_c - .02, (.5, 0)), (SAL_c - .10, (.65, -.45)), (T_APA_c + .02, (0, 0)), (V13_c + .02, (-.9, .1)), (LEV_c + .05, (.9, .1)), (VAS_c + .02, (-.7, .35)), (HAC_c + .05, (.5, .3)), (T_ENC_c + .02, (0, .2)), (TON_c, (-.8, .3)), (F13_c - .1, (.8, .2)), (V14_c, (-.4, -.75)), (SUA_c + .12, (0, -.05))],
        ti=[(0, 6), (T_BC + .08, -8), (T_COP_c, 7), (NI_c - .06, -9), (MIR_c + .3, 5), (CAS_c, -7), (MIS_c, 11), (V12_c, -5), (PLE_c, 9), (PLE_c + .34, -9), (TRA_c, 7), (VIB_c + .1, -5), (T_CAZ_c, 8), (SAL_c, 5), (T_APA_c, 0), (V13_c, -7), (LEV_c, 7), (VAS_c, -5), (HAC_c, 4), (T_ENC_c, -10), (TON_c, 7), (F13_c - .1, -7), (V14_c, 6), (T_VUE_c + .2, -5), (SUA_c, 4)],
        be=[(0, 0), (T_BC + .08, -16), (T_COP_c, 8), (NI_c, 12), (CAS_c, -8), (MIS_c, -6), (PLE_c, -18), (PLE_c + .34, 10), (TRA_c, -18), (VIB_c, 10), (T_CAZ_c, 10), (T_APA_c, 0), (V13_c, 12), (HAC_c, 18), (T_ENC_c, -18), (TON_c, 8), (SUA_c, 14)],
        imp=[(T_COP_c, -.06)] + [(a, .03) for a in TEC_c] + [(MIS_c, .06), (PLE_c + .32, .07), (PLE_c + .62, .06), (T_SLT_c, -.07), (T_CAZ_c, .06), (T_APA_c, -.05), (T_ENC_c + .04, -.08), (T_ENC_c + .40, .08), (T_VUE_c + .24, .05), (SUA_c + .06, -.07)]),
        legs=lg, air=h, oL=dict(k="tarjC110", s=round(sT, 3), r=round(kl(t, [(T_BC, -10), (MIS_c, -16), (V12_c, -6), (PLE_c, 8), (VIB_c, -12), (TAR_c, -8), (SUA_c, -3), (99, -3)]), 1), g=round(g, 1)), oR=O("copa", 1.1, 8 if t < T_BC + .06 else -34 if t < T_COP_c - .08 else 30) if t < T_COP_c else dict(k="dedo110", s=1, r=168) if visto(t, NI_c - .12, MIR_c + .26) else dict(k="palma110", s=1, r=-14, m=1) if visto(t, MIS_c - .04, SUY_c + .24) else O("movC", 1.85, round(kl(t, [(T_CAZ_c, -30), (T_CAZ_c + .2, 6), (SAL_c, -4), (99, -4)]), 1), e=0 if t < SAL_c else 1 if t < CER_c else 2, p=int((t - SAL_c) / .16) % 3) if kl_ else NADA)
    # la copa vuela por detrás del hombro, cae en la calzada y rebota
    y = t - T_COP_c
    if 0 <= y < 1.5:
        p0 = al_c(R0_c, .74, 1.95); tf = .86; u = min(y, tf); vy = (4.9 * tf * tf - (p0[1] - .1)) / tf; w = max(0, y - tf); p = [p0[0] + 1.45 * u + .4 * eo(w / .5), p0[1] + (vy + .0) * u - 4.9 * u * u if y < tf else -.05 + .30 * abs(math.sin(min(w, .56) / .28 * pi)) * math.exp(-w * 4), p0[2] - 2.6 * u - .3 * eo(w / .5)]
        ho_c(s, "copa_c", "copa", p, 1.1, rot=min(y, tf + .28) * 560 % 360 if y < tf + .3 else 96, op=round(min(1, (1.5 - y) / .25), 2)); gotas(s, T_COP_c, p0, [1.6, 2.2, -1.5], 9, 5, "#fff0a8", .028, .7, tin="#8a5a10")
    # el móvil, suelto
    if T_SLT_c <= t < T_CAZ_c: dx, dy, r = mov_c(t); ho_c(s, "movil_c", "movC", al_c(R0_c, dx, dy, .25), 1.85, rot=r)
    if vib and t < T_SLT_c: s.fx.append(dict(t="zumbaC", p=r3(al_c(R0_c, .30, .80, .3)), r=.10, u=round(t, 3)))
    if visto(t, T_CAZ_c, T_CAZ_c + .34): s.fx.append(dict(t="zumbaC", p=r3(al_c(R0_c, .48, 1.62, .4)), r=.20, u=round(t, 3)))
    # el móvil se le cae al leer su nombre
    y = t - T_VUE_c - .22
    if y >= 0: p = al_c(R0_c, .62, .98 - 4.9 * y * y, .3); ho_c(s, "movil2_c", "movC", [p[0], max(.10, p[1]), p[2]], 1.85, rot=-4 - 210 * min(y, .42), e=2)
FC += [mundo1_c, rico1_c]
# ================= EL VECINO DEL DATÁFONO (v05, el de la pregunta) =================
def cobra_c(t, s):
    if t > TRA_c + .2: return
    K = [(T_BC - .1, 4.0, 21.45), (T_BC + .62, 1.94, 21.40), (V12_c - .25, 1.94, 21.40), (TRA_c + .1, 4.6, 21.8), (99, 4.6, 21.8)]; f, lg, w, k = va_c("v05", t, K, 215, 120); l, r = bra(w, .36, .95); q = (-.64, DAT_c[1])
    pj(s, "v05", "v05", f, dict(rap=1.1, c=[(0, "k_contento"), (MIR_c + .16, "k_pillo"), (QUE_c + .05, "k_sorpresa"), (ESE_c - .1, "k_duda"), (MIS_c, "k_carcajada")],
        L=[(0, (-.44, 1.02)), (T_BC + .46, (-.60, 1.36)), (NI_c - .10, q)] + [(a + .02, (q[0] + .01, q[1] - .05)) if b == 0 else (a + .09, q) for a in TEC_c for b in (0, 1)] + [(MIR_c + .30, (-.44, 1.36)), (ESE_c, (-.56, 1.10)), (SUY_c, (-.46, 1.24)), (V12_c - .2, l)],
        R=[(0, r), (T_BC + .55, (.46, .86)), (MIR_c + .28, (.36, 1.24)), (QUE_c + .02, (.60, 1.72)), (CAS_c + .30, (.40, 1.86)), (ESE_c, (.52, 1.30)), (MIS_c + .05, (.20, 1.52)), (SUY_c + .1, (.48, 1.80)), (V12_c - .2, r)],
        le=[(0, -8), (T_BC + .55, 5), (NI_c, -3), (MIR_c + .3, 7), (QUE_c + .05, -8), (ESE_c, 5), (MIS_c, -7), (V12_c - .2, 9)], lk=[(0, (-.6, 0)), (NI_c - .05, (-.5, -.6)), (MIR_c + .3, (-.4, .1)), (QUE_c + .02, (-.8, .85)), (CAS_c + .42, (-.5, -.2)), (ESE_c - .1, (-.8, .85)), (MIS_c, (0, 0)), (V12_c - .2, (.8, .2))],
        ti=[(0, 5), (NI_c, -5), (MIR_c + .3, 6), (QUE_c + .03, -11), (CAS_c + .42, 6), (ESE_c - .1, -9), (MIS_c, 8), (V12_c - .2, -5)], be=[(0, -10), (NI_c, 6), (QUE_c, -16), (MIS_c, -10), (V12_c, 10)], imp=[(T_BC + .62, .05), (QUE_c + .04, -.07), (MIS_c + .02, .05), (MIS_c + .22, .05)]),
        legs=lg, oL=O("datafono", 1.25, round(-6 + 5 * golpe(t, TEC_c[-1], 6, 30), 1), ok=1 if t > MIR_c + .20 else 0, pu=sum(1 for a in TEC_c if t >= a), **dict([("te", (1, 4, 7, 10)[i]) for i, a in enumerate(TEC_c) if a - .02 <= t < a + .09])), oR=dict(k="dedo110", s=1, r=-52, m=-1) if visto(t, QUE_c, ESE_c + .1) else NADA)
FC.append(cobra_c)
# ================= LA CALLE =================
# (quién, x, z, cuándo levanta el vaso, objeto, 1 = ya estaba, de espaldas, en G7). La ola va de atrás adelante. Los niños, delante y con su zumo
CAL_c = [("v12", -1.98, 18.95, VAS_c + .12, "vasoP", 1), ("v11", 1.98, 18.9, VAS_c + .08, "vasoP", 1), ("v06", 3.02, 18.2, VAS_c + .02, "taza", 1), ("v16", -.30, 17.0, VAS_c - .12, "vasoP", 1), ("v18", 1.12, 16.7, LEV_c + .24, "vasoP", 0), ("v04", -2.62, 16.8, LEV_c + .20, "vasoP", 0), ("v14", 2.55, 16.3, LEV_c + .16, "vasoP", 0), ("v09", -1.50, 14.5, LEV_c + .02, "vasoP", 0), ("v20", .42, 14.4, LEV_c - .06, "vasoP", 0), ("v03", 1.95, 14.3, LEV_c - .02, "taza", 0), ("v08", -3.25, 14.6, LEV_c + .06, "vasoP", 0), ("v19", 3.45, 14.4, LEV_c + .04, "vasoP", 0)]
if "n01" in MD: CAL_c += [("n01", 1.52, 20.25, VAS_c + .28, "zumoC", 0), ("n02", -1.86, 20.15, VAS_c + .34, "zumoC", 0)]
G7_c = dict(v12=(-1.80, 19.8, (-.40, .8), (.46, 1.6), "vasoP"), v11=(1.95, 19.6, (-.5, 1.5), (.52, 1.5), None), v16=(-.80, 18.6, (-.46, 1.5), (.46, 1.5), None), v06=(2.75, 18.4, (-.4, .8), (.42, 1.5), "taza"))
def calle_c(t, s):
    if t >= T_C1: return
    T_GIR = T_APA_c + .20      # con todo a oscuras, se vuelven hacia él
    for j, (w, x, z, tv, o, es) in enumerate(CAL_c):
        if t < T_GIR:
            if not es: continue
            x, z, HL, HR, o = G7_c[w]; h = 0; im = []; HLs, HRs, ti = [(0, HL)], [(0, HR)], [(0, 4)]
            for q, e in enumerate([T_BC + .27, T_BC + .75, T_BC + 1.2, T_BC + 1.7, CAS_c + .2, ESE_c + .05, MIS_c + .17, SUY_c + .23] + [PLE_c + .07 + .31 * i for i in range(8)]):
                e += .03 * j; m = .5 + .5 * H(q, j + 3); h = max(h, (.24 * m if (q + j) % 3 == 0 else 0) * hop(lin(e, e + .30, t))); im += [(e, .05 * m), (e + .30, -.05 * m)]; HLs += [(e, (HL[0] - .08 * m, HL[1] + .22 * m)), (e + .22, HL)]; HRs += [(e + .02, (HR[0] + .08 * m, HR[1] + .24 * m)), (e + .26, HR)]; ti += [(e, 9 * m * (-1) ** (q + j))]
            f = P3([x, z]); f[1] += h; pj(s, w, w, f, dict(rap=1.05, c=[(0, "k_carcajada")], L=HLs, R=HRs, ti=ti, lk=[(0, (0, .8))], imp=im), legs=aire_c(min(1, h / .12), j) if h > .02 else None, air=h, nuca=1, oL=NADA, oR=O(o, 1.0, 6) if o else NADA); continue
        nin = w[0] == "n"; e_ = .74 if nin else 1; l = 1 if x < .4 else -1; d = .035 * ((j * 5) % 7); a0, a1 = T_ENC_c + d, TON_c + .02 + d
        h = sal_c(t, (a0, .40, .34 + .16 * H(j, 2)), (a1, .36, .24 + .12 * H(j, 4)), (a1 + .42, .32, .16 + .1 * H(j, 6)), (a1 + 1.02 + d, .30, .16)); f = P3([x, z]); f[1] += h
        E_ = lambda Q: [(a, (p[0] * e_, p[1] * e_)) for a, p in Q]
        up = (.52, 2.10); dn = (.42, .92); VA = E_([(0, dn), (tv - .10, (.40, .84)), (tv + .04, (.54, 2.16)), (tv + .26, up), (a0 - .10, (.50, 1.86)), (a0 + .05, (.56, 2.30)), (a0 + .34, (.54, 1.96)), (a1 + .04, (.50, 2.28)), (a1 + .34, (.60, 1.90)), (a1 + .60, (.46, 2.24)), (a1 + 1.0, (.58, 1.94)), (a1 + 1.3, (.50, 2.22))])
        LI = E_([(0, (-.40, .84)), (tv, (-.46, .90)), (a0, (-.60, 1.50)), (a0 + .36, (-.50, 1.10)), (a1, (-.62, 1.74)), (a1 + .5, (-.46, 1.20)), (a1 + 1.0, (-.58, 1.40))]); m = lambda Q: [(a, (-p[0], p[1])) for a, p in Q]
        va = O(o, dict(vasoP=1.45, taza=1.25, zumoC=1.5)[o], 6 * l)
        pj(s, w, w, f, dict(rap=1.12, c=[(0, "k_sorpresa" if nin else ("k_deadpan", "k_chulo", "k_deadpan", "k_pillo")[j % 4]), (tv - .02, "k_contento" if nin else "k_pillo"), (HAC_c + .02 * j, "k_contento"), (a0, "k_carcajada")], L=LI if l > 0 else m(VA), R=VA if l > 0 else m(LI), le=[(0, 0), (tv - .1, 4 * l), (tv + .06, -6 * l), (a0, 5 * l), (a1, -7 * l), (a1 + .5, 6 * l), (a1 + 1.0, -5 * l)], lk=[(0, (.35 * l, 0)), (tv, (.45 * l, .1)), (a1 + .5, (.2 * l, -.1)), (a1 + 1.0, (.5 * l, .05))], ti=[(0, 2 * l), (tv, -6 * l), (HAC_c, 4 * l), (a0, 8 * l), (a1, -8 * l), (a1 + .45, 7 * l), (a1 + .95, -6 * l)], be=[(0, 0), (tv, -8), (a0, -16), (a0 + .3, 6), (a1, -14), (a1 + .5, 4)], imp=[(tv, -.04), (a0 + .40, .08), (a1 + .36, .08), (a1 + .76, .06)], b=[(PAG_c + .03, F13_c)]),
            legs=aire_c(min(1, h / .12), j) if h > .02 else None, air=h, **(dict(oR=va, oL=NADA) if l > 0 else dict(oL=va, oR=NADA)))
    if t < T_GIR: return
    # el pintor, el único que no salta: brinda despacio y le guiña un ojo
    f = P3([-.98, 19.75]); tv = VAS_c + .24
    pj(s, "pi", "pi", f, dict(c=[(0, "k_deadpan"), (tv, "k_pillo"), (T_ENC_c + .05, "k_contento"), (TAR_c - .05, "k_guinio")], L=[(0, (-.50, .92)), (T_ENC_c, (-.54, 1.02)), (V14_c, (-.48, .90))], R=[(0, (.40, .96)), (tv, (.52, 1.90)), (T_ENC_c + .02, (.56, 2.06)), (T_ENC_c + .3, (.52, 1.84)), (TON_c + .05, (.58, 2.04)), (TON_c + .35, (.52, 1.82)), (TAR_c, (.30, 1.52)), (TAR_c + .4, (.44, 1.80))], le=[(0, 0), (tv, -4), (T_ENC_c, 4), (TON_c, -5), (TAR_c, 6)], lk=[(0, (.7, 0)), (T_ENC_c + .1, (.4, .1)), (TAR_c - .1, (.7, 0))], ti=[(0, 0), (tv, 5), (T_ENC_c, -6), (TON_c, 7), (TAR_c, -8), (TAR_c + .3, 6)], imp=[(T_ENC_c + .05, .05), (TON_c + .05, .05)]), oL=O("brocha", .72, 12), oR=O("vasoP", 1.45, 10))
    va = dict(oR=O("vasoP", 1.2, 6)); gente(s, "g1_c", [0, 12.4], [("v01", -3.4, .1), ("v02", -2.3, -.2, va), ("v07", -1.2, .1), ("v15", -.2, -.1, va), ("v13", .9, .1), ("v23", 2.0, -.2, va), ("v24", 3.1, .1), ("v10", 4.2, -.1, va)], t if t > T_ENC_c else 2.0, modo="anima" if t > T_ENC_c else "cola")
FC.append(calle_c)
PLC.append((T_BC, 0, cam1_c, {}))
