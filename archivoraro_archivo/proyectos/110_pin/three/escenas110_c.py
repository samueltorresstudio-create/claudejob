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
    (V13_c + .05, (-.90, 1.74, 24.1), (.53, 1.40, 21.15), 51), (VAS_c, (-.35, 2.12, 25.5), (.50, 1.58, 19), 58), (PAG_c, (.10, 2.42, 26.1), (.36, 2.72, 10), 66), (TON_c + .25, (.30, 2.42, 26.2), (.34, 2.76, 10), 67), (TAR_c + .05, (.40, 2.0, 24.9), (.42, 1.62, 18), 58), (SUA_c, (.44, 1.66, 23.62), (.38, 1.22, 21.15), 50), (T_C1 + .3, (.45, 1.62, 23.40), (.36, 1.18, 21.15), 50)]
def cam1_c(t):
    v = vk_c(t, K1_c); y = t - T_ENC_c
    if 0 <= y < 1: v[6] += 3.2 * math.exp(-5 * y) * math.sin(min(1, y * 9) * pi / 2)
    return v
# ================= LOS FUEGOS =================
COL_c = [("#ff3f7f", "#ffe0f0"), ("#ffb020", "#fff6c8"), ("#38c8ff", "#e8fbff"), ("#5dff8a", "#f0ffe0"), ("#b56bff", "#f4e6ff"), ("#ff5a3a", "#ffe4c8")]
FU_c = [(T_BC + 1.15, -9, 27, 13, 1, "sauce"), (T_BC + 1.65, 9, 31, 12, 3, "bola"), (CAS_c + .15, -4, 35, 14, 0, "bola"), (ESE_c, 12, 26, 12, 2, "palma"), (MIS_c + .12, -12, 32, 14, 4, "bola"), (SUY_c + .18, 5, 27, 15, 1, "bola")]      # (estalla, grados a la derecha, grados de alto, radio, color, tipo)
_np_c = 0
for _j in range(17): FU_c.append((PLE_c + .02 + .155 * _j, (-14, 6, 24, -4, 14, 34, 2, 28, -10, 40, 18, 9, 30, 48, 20, 38, 12)[_j], (22, 33, 24, 27, 19, 30, 36, 21, 31, 25, 29, 17, 32, 22, 26, 19, 24)[_j], (9, 14, 10, 12, 8, 13, 11)[_j % 7], _j % 6, ("bola", "palma", "bola", "aro", "bola", "sauce", "bola")[_j % 7]))
FU2_c = [(T_ENC_c + d, az, el, r, c, k) for d, az, el, r, c, k in ((0, 0, 32, 19, 1, "sauce"), (.02, -12, 25, 15, 0, "bola"), (.03, 13, 26, 15, 2, "bola"), (.10, -5, 20, 9, 3, "bola"), (.12, 7, 19, 9, 4, "bola"), (.16, -16, 34, 13, 5, "palma"), (.20, 16, 35, 13, 1, "palma"), (.42, 3, 36, 14, 0, "bola"), (.55, -9, 30, 13, 2, "palma"), (.72, 10, 31, 14, 4, "bola"), (.98, -2, 26, 13, 1, "bola"), (1.22, -13, 28, 12, 3, "bola"), (1.45, 12, 27, 13, 0, "sauce"), (1.8, 2, 31, 14, 2, "bola"))]
def cie_c(az, el, O=(.3, 2.8, 27.), D=72): c = D * math.cos(rad(el)); return [round(O[0] + c * math.sin(rad(az)), 2), round(O[1] + D * math.sin(rad(el)), 2), round(O[2] - c * math.cos(rad(az)), 2)]
def fue_c(t, L, su=.40, vi=1.6):
    o = []
    for j, (tb, az, el, r, c, k) in enumerate(L):
        if tb - su <= t < tb + vi: p = cie_c(az, el); o.append(dict(p=p, r=r, u=round(.18 * (t - tb + su) / su if t < tb else .181 + .819 * (t - tb) / vi, 4), c=COL_c[c][0], c2=COL_c[c][1], k=k, s=j + 3, d=[round(p[0] * .6, 2), 0, round(p[2] * .5, 2)]))
    return o
apa_c = lambda t: 0 if t < T_APA_c or t >= T_ENC_c + .10 else round(min(1, (t - T_APA_c + .034) / .07) * (1 - .245 * ss(V13_c + .1, HAC_c, t) - .07 * ss(HAC_c, T_ENC_c, t)) * (1 if t < T_ENC_c else 1 - (t - T_ENC_c + .034) / .10), 3)
def mundo1_c(t, s):
    if t >= T_C1: return
    e = s.ex; os = T_APA_c <= t < T_ENC_c; e.update(hora=46.0, sinCordel=0, hideS=1, hide=["enf"] + (["farolas"] if t > T_APA_c + .1 else []), fiesta=dict(pisc=1, barb=1, sofa=1, luces=1), tarjeta=None, nubes=.4, luna=[.9, .4, .9, 1])
    D = math.dist(CAM[:3], CAM[3:6]); e["foco"] = [40, 400, .01]
    F = fuegos_b(t) + fue_c(t, FU_c) if t < T_APA_c else fue_c(t, FU2_c)
    e["fuegos"] = [f for f in F if not (os and f["u"] >= .18)]
    if os: e["fiesta"]["luces"] = .35      # se apagan las bombillas
    a = apa_c(t)
    if a > .01: s.fx.append(dict(t="apagonC", a=a, p=R0_c, k=round(.86 + .10 * ss(V13_c, VAS_c, t), 3), luz=1))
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
    R = [(0, (.74, 1.80)), (T_BC + .08, (.20, 1.42)), (T_COP_c - .10, (.44, 1.30)), (T_COP_c, (.72, 2.02)), (T_COP_c + .12, (.66, 1.40))] + tec + [(MIR_c + .32, (.66, 1.30)), (CAS_c, (.40, .98)), (CAS_c + .35, (.62, 1.06)), (MIS_c - .14, (.46, .92)), (MIS_c + .02, (.82, 1.44)), (SUY_c + .25, (.60, 1.08)), (PLE_c, (.72, 1.98)), (PLE_c + .34, (.58, 1.66)), (TRA_c, (.78, 1.94)), (VIB_c + .02, (.50, 1.00)), (T_SLT_c - .10, (.54, 1.14)), (T_SLT_c + .16, (.64, 1.46)), (T_SLT_c + .28, (.70, 1.62)), (T_CAZ_c - .02, (.50, 1.44)), (T_CAZ_c + .08, (.46, 1.30)), (T_CAZ_c + .28, (.50, 1.42)), (SAL_c + .05, (.50, 1.22)), (V13_c + .2, (.46, 1.16)), (VAS_c, (.38, 1.10)), (T_ENC_c + .02, (.70, 1.60)), (TON_c + .12, (.50, 1.20)), (F13_c, (.56, .90)), (T_VUE_c + .2, (.62, .74)), (SUA_c + .1, (.52, .92))]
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
        pj(s, w, w, f, dict(rap=1.12, c=[(0, "k_sorpresa" if nin else ("k_deadpan", "k_chulo", "k_deadpan", "k_pillo")[j % 4]), (tv - .02, "k_contento" if nin else "k_pillo"), (HAC_c + .02 * j, "k_contento"), (a0, "k_carcajada")], L=LI if l > 0 else m(VA), R=VA if l > 0 else m(LI), le=[(0, 0), (tv - .1, 4 * l), (tv + .06, -6 * l), (a0, 5 * l), (a1, -7 * l), (a1 + .5, 6 * l), (a1 + 1.0, -5 * l)], lk=[(0, (.35 * l, 0)), (T_GIR + .42 + .03 * j, (.5 * l, .1)), (T_GIR + .85 + .02 * j, (.2 * l, -.1)), (tv, (.45 * l, .1)), (a1 + .5, (.2 * l, -.1)), (a1 + 1.0, (.5 * l, .05))], ti=[(0, 2 * l), (T_GIR + .30 + .03 * j, -5 * l), (T_GIR + .75 + .03 * j, 6 * l), (tv, -6 * l), (HAC_c, 4 * l), (a0, 8 * l), (a1, -8 * l), (a1 + .45, 7 * l), (a1 + .95, -6 * l)], be=[(0, 0), (tv, -8), (a0, -16), (a0 + .3, 6), (a1, -14), (a1 + .5, 4)], imp=[(tv, -.04), (a0 + .40, .08), (a1 + .36, .08), (a1 + .76, .06)], b=[(PAG_c + .03, F13_c)]),
            legs=aire_c(min(1, h / .12), j) if h > .02 else None, air=h, **(dict(oR=va, oL=NADA) if l > 0 else dict(oL=va, oR=NADA)))
    if t < T_GIR: return
    # el pintor, el único que no salta: brinda despacio y le guiña un ojo
    f = P3([-.98, 19.75]); tv = VAS_c + .24
    pj(s, "pi", "pi", f, dict(c=[(0, "k_deadpan"), (tv, "k_pillo"), (T_ENC_c + .05, "k_contento"), (TAR_c - .05, "k_guinio")], L=[(0, (-.50, .92)), (T_ENC_c, (-.54, 1.02)), (V14_c, (-.48, .90))], R=[(0, (.40, .96)), (tv, (.52, 1.90)), (T_ENC_c + .02, (.56, 2.06)), (T_ENC_c + .3, (.52, 1.84)), (TON_c + .05, (.58, 2.04)), (TON_c + .35, (.52, 1.82)), (TAR_c, (.30, 1.52)), (TAR_c + .4, (.44, 1.80))], le=[(0, 0), (tv, -4), (T_ENC_c, 4), (TON_c, -5), (TAR_c, 6)], lk=[(0, (.7, 0)), (T_ENC_c + .1, (.4, .1)), (TAR_c - .1, (.7, 0))], ti=[(0, 0), (tv, 5), (T_ENC_c, -6), (TON_c, 7), (TAR_c, -8), (TAR_c + .3, 6)], imp=[(T_ENC_c + .05, .05), (TON_c + .05, .05)]), oL=O("brocha", .72, 12), oR=O("vasoP", 1.45, 10))
    va = dict(oR=O("vasoP", 1.2, 6)); gente(s, "g1_c", [0, 12.4], [("v01", -3.4, .1), ("v02", -2.3, -.2, va), ("v07", -1.2, .1), ("v15", -.2, -.1, va), ("v13", .9, .1), ("v23", 2.0, -.2, va), ("v24", 3.1, .1), ("v10", 4.2, -.1, va)], t if t > T_ENC_c else 2.0, modo="anima" if t > T_ENC_c else "cola")
FC.append(calle_c)
PLC.append((T_BC, 0, cam1_c, {}))
# =====================================================================================================
# ================= FRASES 15 Y 16: meses antes. El pintor pinta la mansión, no cobra, y entramos en la cocina
# =====================================================================================================
PG_c, RG_c = [12.35, 0., 8.6], [14.05, 0., 8.45]
COC_c = (-44.5, .26, -9.75)      # de la cocina de E10 a su sitio dentro de la mansión
en_c = lambda x, y, z: (x + COC_c[0], y + COC_c[1], z + COC_c[2])
P1_c, P1f_c, P2_c, P2f_c = BRO_c - .42, BRO_c + .02, PIT_c - .30, PIT_c + .16      # los dos brochazos
T_ABF_c = COB_c + .16      # la mansión empieza a abrirse
T_TOM_c = TJS_c - .10      # quita la tarjeta azul de la nevera
K2_c = [(T_C1 - .4, (12.30, 1.62, 12.9), (12.35, 1.98, 5), 50), (T_C1, (12.36, 1.64, 13.0), (12.42, 2.02, 5), 50), (BRO_c, (12.85, 1.80, 14.9), (13.0, 2.55, 5), 55), (P2f_c + .1, (13.30, 1.90, 15.7), (13.32, 2.70, 5), 56.5), (MAN_c + .3, (13.32, 1.88, 14.9), (13.32, 2.5, 5), 56), (YNO_c, (13.30, 1.86, 14.0), (13.28, 2.2, 5), 56), (COB_c + .22, (13.24, 1.92, 13.1), (13.4, 2.3, 3), 57), (V16_c + .16, (13.42, 2.62, 7.9), (14.5, 2.65, -4), 60), (V16_c + .48, (14.86, 2.55, 1.9), (15.2, 2.35, -8), 57), (NEV_c + .02, (14.95, 2.15, -2.2), (15.28, 1.98, -9.75), 53), (CON_c + .1, (15.24, 2.0, -2.95), (15.26, 1.90, -9.75), 51), (F16_c + .4, (15.32, 1.96, -3.3), (15.30, 1.84, -9.75), 51)]
cam2_c = lambda t: vk_c(t, K2_c)
RB2_c = [(T_C1 - .2, 176), (T_C1 + .10, 150), (P1_c - .16, 112), (P1_c, 116), (P1f_c, 178), (P1f_c + .22, 196), (P2_c - .06, 168), (P2_c, 172), (P2f_c, 240), (P2f_c + .3, 250), (P2f_c + .62, 372), (99, 372)]
HB2_c = [(T_C1 - .2, (-.50, 1.42)), (T_C1 + .10, (-.58, 1.62)), (P1_c - .14, (-.66, 1.36)), (P1_c, (-.62, 1.50)), ((P1_c + P1f_c) / 2, (-.40, 1.86)), (P1f_c, (-.34, 2.06)), (P1f_c + .2, (-.42, 1.84)), (P2_c - .06, (-.44, 1.96)), (P2_c, (-.36, 2.10)), ((P2_c + P2f_c) / 2, (.20, 2.14)), (P2f_c, (.64, 1.74)), (P2f_c + .24, (.62, 1.40)), (P2f_c + .60, (-.52, 1.02)), (99, (-.52, .98))]
def tip_c(t): r, h = rad(kl(t, RB2_c)), kl(t, HB2_c); l = 770 * 1.28 * MD["pi"][0] / 1700; return al_c(PG_c, h[0] - math.sin(r) * l, h[1] - math.cos(r) * l)
def xw_c(t):      # hasta qué x de la fachada llega el brochazo: el punto de la pared que la brocha tapa en la pantalla
    global CAM; c0 = CAM; CAM = cam2_c(t); x = pr(CAM, tip_c(t))[0]; a, b = 5., 26.
    for _ in range(26): m = (a + b) / 2; a, b = (m, b) if pr(CAM, [m, 5., -3.18])[0] < x else (a, m)
    CAM = c0; return a
XW_c = {}
def blan_c(t):
    if not XW_c: XW_c["a"] = xw_c(P1f_c)
    if t < P1_c: return 1.
    if t < P1f_c: x = 9 + (xw_c(t) - 9) * ss(P1_c, P1_c + .10, t)
    elif t < P2_c: x = XW_c["a"]
    elif t < P2f_c: x = max(XW_c["a"], xw_c(t))
    else: x = lerp(max(XW_c["a"], xw_c(P2f_c)), 22.4, ss(P2f_c, P2f_c + .16, t))
    return round(max(0, min(1, 1 - (x - 9) / 13)), 4)
TS_c = .62      # tamaño de la tarjeta en la nevera
def mundo2_c(t, s):
    if not T_C1 <= t < T_C2: return
    e = s.ex; u = blan_c(t); mu = ss(T_ABF_c, T_ABF_c + .78, t); e.update(hora=12.5, sinCordel=1, hide=["reja", "trono", "coche", "porche"], obra=1, tarjetas=1, viento=.6)
    if u > 0: e["mansB"] = u
    if mu > 0: e["munecas"] = round(mu, 4)
    h = en_c(60.22, 1.27, -.27); w = .05 * math.sin((t - CON_c) * 17) * ss(CON_c, T_TOM_c, t); e["tarjeta"] = dict(p=r3([h[0], h[1] + .25, h[2] + .03]), r=[0, 0, round(w, 3)], s=TS_c, vuela=1) if t < T_TOM_c and t > V16_c else None
    for a, b in ((P1_c, P1f_c), (P2_c, P2f_c)):      # gotas que suelta la brocha al barrer
        for i in range(5):
            q = a + (b - a) * (i + .5) / 5
            if 0 <= t - q < .6: r, hh = rad(kl(q, RB2_c)), kl(q, HB2_c); gotas(s, q, al_c(PG_c, hh[0] - math.sin(r) * .82, hh[1] - math.cos(r) * .82), [1.6, 1.8, .2], 5, 40 + i * 7 + int(a * 3), "#8a2be8", .034, .6, tin="#2a0a5a")
    if visto(t, T_ABF_c, T_ABF_c + .5): sacude(s, T_ABF_c, 5, 7, .4)
def pin2_c(t, s):
    if not T_C1 <= t < T_C2: return
    if cam2_c(t)[2] - PG_c[2] > 1.0:      # al pasar la cámara entre los dos, quedan detrás de ella
        r = kl(t, RB2_c); s_ = kl(t, [(P2f_c + .2, 1.28), (P2f_c + .6, .80), (99, .80)])
        pj(s, "pi", "pi", PG_c, dict(rap=1.15, c=[(0, "k_orgullo"), (P1_c - .14, "k_esfuerzo"), (P1f_c + .04, "k_pillo"), (P2_c - .04, "k_esfuerzo"), (P2f_c + .06, "k_contento"), (MAN_c + .30, "k_pillo"), (YNO_c + .10, "k_deadpan"), (COB_c - .02, "k_rabia")],
            L=[(0, kl(t, HB2_c))], R=[(0, (.46, .92)), (T_C1 + .2, (.40, 1.30)), (P1_c - .1, (.56, .96)), (P1f_c, (.62, 1.16)), (P2_c, (.70, .90)), (P2f_c, (.50, .84)), (P2f_c + .30, (.52, 1.24)), (MAN_c + .16, (.40, .90)), (MAN_c + .34, (.70, 1.12)), (YNO_c - .06, (.74, 1.06)), (YNO_c + .14, (.72, 1.20)), (COB_c, (.80, 1.10)), (COB_c + .22, (.50, .98))],
            le=[(0, 4), (P1_c - .16, -13), (P1_c + .10, 2), (P1f_c, 9), (P2_c - .1, -7), (P2_c + .14, 4), (P2f_c, 13), (P2f_c + .3, -5), (MAN_c + .3, 7), (YNO_c, 4), (COB_c, 10), (COB_c + .25, -4)], lk=[(0, (0, 0)), (P1_c - .1, (-.6, .5)), (P1f_c - .1, (.1, .8)), (P2_c, (.3, .8)), (P2f_c, (.8, .3)), (P2f_c + .24, (.2, .5)), (MAN_c + .2, (.8, 0)), (YNO_c + .1, (.75, .1)), (COB_c + .1, (.8, 0))],
            ti=[(0, -6), (P1_c - .16, -9), (P1f_c, 7), (P2_c - .1, -5), (P2f_c, 10), (P2f_c + .3, -7), (MAN_c + .3, 6), (YNO_c + .1, -6), (COB_c, 8)], be=[(0, -6), (P1_c - .14, -16), (P1f_c, 8), (P2_c - .1, -12), (P2f_c, 18), (P2f_c + .3, -8), (COB_c, 14)], imp=[(P1_c, .05), (P1f_c, -.05), (P2_c, .05), (P2f_c, -.06), (COB_c, -.06), (COB_c + .2, .05)]),
            legs=dict(hip=[round(kl(t, [(P1_c - .16, -20), (P1f_c, 14), (P2_c - .1, -10), (P2f_c, 34), (P2f_c + .4, 0), (99, 0)]), 1), 18], L=[-34, 0], R=[34, round(-70 * hop(lin(COB_c + .02, COB_c + .20, t)), 1)], rotL=-6, rotR=8, kneeOut=.3), oL=O("brocha", round(s_, 3), round(r, 1), cha=0 if t < P2f_c + .3 else 1), oR=dict(k="palma110", s=1, r=0, m=1) if t > MAN_c + .20 and t < COB_c + .12 else NADA)
    # dentro, en la cocina: entra de puntillas hasta la nevera
    if t < T_ABF_c + .15: return
    X_ = en_c(58.86, .06, .80); f, lg, w, k = va_c("pi", t, [(V16_c - .05, X_[0] - 1.0, X_[2]), (NEV_c - .16, X_[0], X_[2]), (T_TOM_c, X_[0], X_[2]), (T_TOM_c + .3, X_[0] - .10, X_[2]), (99, X_[0] - .10, X_[2])], 120, 60); f[1] = X_[1]; T_RI = NIL_c - .22; H0 = en_c(60.12, 1.20, .30)
    pj(s, "pi", "pi_k", f, dict(rap=1.12, c=[(0, "k_sospecha"), (V16_c + .3, "k_maldad"), (NEV_c + .10, "k_pillo"), (T_TOM_c + .04, "k_contento"), (T_RI + .02, "k_susto"), (T_RI + .26, "k_tranquila"), (ECH_c + .46, "k_guinio")],
        L=[(0, (-.46, 1.30)), (V16_c + .30, (-.54, 1.12)), (NEV_c, (-.50, 1.00)), (T_RI + .04, (-.58, 1.30)), (T_RI + .3, (-.50, .94)), (ECH_c + .46, (-.56, 1.14))], R=[(0, (.40, 1.34)), (V16_c + .32, (.50, 1.16)), (NEV_c - .10, (.62, 1.66)), (CON_c, (.58, 1.50)), (T_TOM_c - .24, anca(H0)), (T_TOM_c, anca(H0)), (T_TOM_c + .02, (.92, 1.20)), (T_TOM_c + .16, (.70, 1.66)), (T_TOM_c + .42, (.60, 1.24)), (T_RI, (.66, 1.40)), (T_RI + .10, (.14, .90, 0)), (ECH_c + .44, (.66, 1.42)), (ECH_c + .66, (.58, 1.20))],
        le=[(0, -6), (NEV_c, 5), (T_TOM_c - .24, 11), (T_TOM_c + .02, -10), (T_TOM_c + .3, 4), (T_RI + .06, -6), (T_RI + .30, 0), (ECH_c + .46, 7)], lk=[(0, (.5, .3)), (NEV_c, (.7, .5)), (T_TOM_c - .2, (.8, -.1)), (T_TOM_c + .10, (0, 0)), (T_RI, (.9, .1)), (T_RI + .28, (-.5, .8)), (ECH_c + .2, (.8, .1)), (ECH_c + .5, (.1, 0))],
        ti=[(0, 5), (NEV_c, -7), (T_TOM_c - .2, 6), (T_TOM_c + .04, -8), (T_TOM_c + .3, 5), (T_RI + .04, -5), (T_RI + .3, 7), (ECH_c + .1, -5), (ECH_c + .46, -9)], be=[(0, 14), (NEV_c, -6), (T_TOM_c - .2, 16), (T_TOM_c + .04, -14), (T_RI, -12), (T_RI + .3, 4), (ECH_c + .46, 10)], imp=[(T_TOM_c + .02, .07), (T_RI + .02, .08), (T_RI + .22, -.05), (ECH_c + .46, .05)]),
        legs=lg or dict(hip=[round(10 * N(t * 1.1, 3), 1), round(24 - 16 * ss(T_RI, T_RI + .06, t), 1)], L=[-20, 0], R=[20, 0], rotL=-6, rotR=6, kneeOut=.3), oL=O("brocha", .72, 14), oR=O("tarjeta", 1.15, round(9 + 14 * golpe(t, T_TOM_c + .1, 5, 16), 1)) if t >= T_TOM_c and not visto(t, T_RI + .09, ECH_c + .44) else NADA)
def ric2_c(t, s):
    if not T_C1 <= t < T_C2: return
    a = PIT_c - .15
    if t < a: return
    if t < V16_c + .45:
        if cam2_c(t)[2] - 8.3 < .9: return
        T_GI = COB_c + .10      # se da la vuelta y se va: entero de espaldas
        K = [(a, 17.6, 8.3), (MAN_c + .14, RG_c[0], RG_c[2]), (T_GI, RG_c[0], RG_c[2]), (T_GI + .95, 17.4, 7.6), (99, 17.4, 7.6)]; f, lg, w, k = va_c("ri", t, K, 200, 110); l, r = bra(w, .34, .95); nu = t >= T_GI
        no = [(YNO_c + .02 + .12 * i, (-.60 - .10 * (i % 2), 1.44)) for i in range(4)]
        pj(s, "ri", "ri", f, dict(rap=1.1, c=[(0, "k_orgullo"), (MAN_c + .20, "k_contento"), (MAN_c + .50, "k_chulo"), (YNO_c + .02, "k_pillo"), (COB_c - .05, "k_orgullo")], L=[(0, l), (MAN_c + .10, (-.60, 1.60)), (MAN_c + .40, (-.44, .96))] + no + [(T_GI - .04, (-.50, .90)), (T_GI + .10, l)],
            R=[(0, (.62, 1.44)), (a + .22, (.54, 1.24)), (a + .44, (.66, 1.50)), (MAN_c + .12, (.58, 1.28)), (MAN_c + .32, (.70, 1.56)), (YNO_c - .05, (.62, 1.34)), (COB_c - .12, (.50, 1.10)), (COB_c + .03, (.10, .98)), (T_GI + .06, r)],
            le=[(0, -8), (MAN_c + .14, 5), (MAN_c + .4, -4), (YNO_c, 5), (COB_c - .1, -5), (T_GI, 0), (T_GI + .1, 6)], lk=[(0, (-.5, .8)), (MAN_c + .22, (-.2, .8)), (MAN_c + .46, (-.75, 0)), (YNO_c + .1, (-.6, 0)), (COB_c - .02, (0, .2))], ti=[(0, -5), (MAN_c + .16, 7), (MAN_c + .5, -6)] + [(YNO_c + .02 + .12 * i, 7 - 14 * (i % 2)) for i in range(4)] + [(COB_c, 5), (T_GI + .1, 0)], be=[(0, -10), (MAN_c + .14, -14), (YNO_c, 8), (COB_c, -8)], imp=[(MAN_c + .14, .05), (COB_c + .03, .04), (T_GI, .08), (T_GI + .16, -.05)]),
            legs=lg, nuca=1 if nu else None, oL=dict(k="dedo110", s=1, r=round(16 * math.sin((t - YNO_c) * 26))) if visto(t, YNO_c - .04, T_GI - .05) else NADA, oR=O("fajo", 1.35, round(6 + 10 * math.sin(t * 21) * (t < YNO_c), 1)) if t < COB_c + .06 else NADA)
        return
    a = NIL_c - .40; g = .32
    if t < a: return
    K = [(a, 17.9, -8.0), (ECH_c + .02, 16.12, -8.35), (ECH_c + .45, 16.12, -8.35), (F16_c + .5, 17.7, -8.0), (99, 17.7, -8.0)]; fo, lg, w, k = va_c("ri", t, K, 170, 100); f = [fo[0], g, fo[2]]; l, r = bra(w, .32, .95); bo = [ECH_c - .16, ECH_c + .26]
    pj(s, "ri", "ri_k", f, dict(rap=1.1, c=[(0, "k_contento"), (bo[0] + .04, "k_chulo"), (ECH_c + .16, "k_orgullo")], L=[(0, (-.46, 1.24)), (bo[0], (-.10, 1.40)), (bo[0] + .16, (-.52, 1.20)), (bo[1], (-.10, 1.42)), (bo[1] + .16, (-.56, 1.30))], R=[(0, r), (ECH_c, (.46, .92)), (ECH_c + .3, (.50, 1.12)), (ECH_c + .5, r)],
        le=[(0, -6), (ECH_c, 4), (ECH_c + .4, 6)], lk=[(0, (-.3, .1)), (ECH_c - .12, (-.7, .2)), (ECH_c + .16, (0, .1)), (ECH_c + .4, (.7, 0))], ti=[(0, 5), (bo[0], -6), (ECH_c + .1, 7), (bo[1], -6), (ECH_c + .5, 5)], be=[(0, -8), (bo[0], 8), (bo[1], 8)], imp=[(bo[0] + .05, -.04), (bo[1] + .05, -.04)]), legs=lg, oL=O("brocheta", 1.2, -16), oR=NADA)
FC += [mundo2_c, pin2_c, ric2_c]
PLC.append((T_C1, 0, cam2_c, {}))
# =====================================================================================================
# ================= FRASES 17 Y 18: el manteo, el cielo, amanece y otro bote
# =====================================================================================================
MT_c = [.30, 17.0]      # donde lo mantean
SAL3_c = [(T_C2 - .16, PGB_c + .26, 2.3), (PGB_c + .32, INV_c - .02, 3.8)]      # vuelos cortos: (sale, cae, alto)
T_LAN_c, T_CAE_c = INV_c + .12, BAJ_c + .22      # el lanzamiento largo: de la calle al jardín
CAE_c = [1.10, 0., 3.95]; QUI_c = [1.62, 0., 3.80]; PJ_c = [3.18, 0., 3.35]; BO_c = [2.46, 0., 4.35]
T_CLA_c = lerp(T_LAN_c, T_CAE_c, .50)      # el cielo llena la pantalla: aquí se recoge la fiesta y la pared vuelve a ser blanca
AL2_c = AB2_c + .10      # salta la tapa
MO2_c = OTR_c - .06      # moja la brocha
T_SUB_c = BOT_c - .02      # la cuerda tira de él hacia arriba
T_POL_c = VAC_c - .02      # sale la polilla
T_TAC_c = AL2_c + .40      # la tapa le cae al rico en la cabeza
T_PIN_c = BOT_c + .30      # la brocha toca la pared
def vuelo_c(t):      # centro del cuerpo del rico y giro
    for a, b, h in SAL3_c:
        if t < b: u = lin(a, b, t); return [MT_c[0] + .15 * math.sin(u * 5), 1.75 + h * 4 * u * (1 - u), MT_c[1]], u, h
    if t < T_LAN_c: u = lin(SAL3_c[-1][1], T_LAN_c, t); return [MT_c[0], 1.75 - .34 * hop(u), MT_c[1]], u, 0
    u = lin(T_LAN_c, T_CAE_c, t); return [lerp(MT_c[0], CAE_c[0], u), lerp(1.75, .78, u) + 13.4 * 4 * u * (1 - u), lerp(MT_c[1], CAE_c[2], u)], u, 13.4
GIR_c = [(T_C2 - .2, -78), (SAL3_c[0][1], 74), (SAL3_c[1][0], 78), (SAL3_c[1][1], 286), (T_LAN_c, 282), (lerp(T_LAN_c, T_CAE_c, .55), 520), (T_CAE_c - .12, 712), (T_CAE_c, 720), (99, 720)]
def rv_c(k): return vuelo_c(lerp(T_LAN_c, T_CAE_c, k))[0]
A0_c, A1_c, A2_c = vista_a(-.30), vista_a(0), vista_a(.40)
K3_c = [(T_C2 - .4, (-2.3, 8.4, 24.4), (.3, 1.05, 16.4), 56), (T_C2, (-2.1, 8.1, 24.3), (.3, 1.1, 16.4), 56), (PGB_c + .2, (-1.1, 7.2, 24.1), (.3, 1.8, 16.6), 56), (INV_c, (.25, 6.0, 23.9), (.32, 2.35, 16.8), 56), (lerp(T_LAN_c, T_CAE_c, .26), (.90, 6.0, 22.8), tuple(rv_c(.27)), 57), (T_CLA_c, (1.35, 6.4, 19.4), tuple(rv_c(.52)), 57), (lerp(T_LAN_c, T_CAE_c, .74), (1.75, 5.2, 15.0), tuple(rv_c(.80)), 57), (T_CAE_c, (2.05, 2.6, 10.6), (1.75, .75, 3.8), 57), (PGR_c + .35, (2.18, 1.95, 9.6), (2.24, .74, 3.5), 56), (CAR_c, (2.20, 1.86, 9.15), (2.24, .72, 3.5), 54), (VAC_c + .3, (2.24, 1.80, 8.9), (2.28, .72, 3.5), 53.5), (AB2_c, (2.36, 1.78, 8.7), (2.40, .72, 3.5), 53), (OTR_c + .16, (2.62, 1.76, 8.1), (2.70, .90, 3.2), 53), (T_PIN_c - .13, (3.30, 1.84, 6.3), (3.62, 2.30, 1), 53.5), (T_PIN_c, (3.72, 1.86, 5.3), (4.05, 2.72, 0), 53.5), (TOT - .30, tuple(A0_c[:3]), tuple(A0_c[3:6]), A0_c[6]), (TOT, tuple(A1_c[:3]), tuple(A1_c[3:6]), A1_c[6]), (TOT + .40, tuple(A2_c[:3]), tuple(A2_c[3:6]), A2_c[6])]
def cam3_c(t):
    v = vk_c(t, K3_c); w = ss(TOT - .20, TOT - .034, t)
    return mix(v, vista_a(t - TOT), w) if w > 0 else v      # los últimos fotogramas, clavados a la cámara del principio
def cer_c(t): return kl(t, [(T_PIN_c, 0), (TOT - .30, .16), (TOT, .27), (TOT + .46, .54)])
FU3_c = [(T_C2 + d, az, el, r, c, k) for d, az, el, r, c, k in ((-.25, -8, 21, 13, 0, "bola"), (.2, 10, 24, 12, 2, "palma"), (.75, -14, 27, 12, 1, "bola"), (1.2, 4, 26, 14, 4, "bola"), (1.7, 14, 30, 12, 3, "bola"), (2.1, -6, 32, 13, 5, "sauce"), (2.5, 8, 38, 13, 0, "bola"))]
def mundo3_c(t, s):
    if t < T_C2: return
    e = s.ex; no = t < T_CLA_c; e.update(viento=.6, sinCordel=1, tarjeta=None, hideS=1, hide=["farolas"] + (["enf"] if no else []))
    e["hora"] = round(kl(t, [(T_LAN_c + .42, 46.0), (T_CLA_c + .02, 52.6), (T_CLA_c + .42, 55.4), (T_CAE_c + .3, 58.6), (TOT, 60.5), (TOT + 1, 60.5)]), 3)
    if no: e.update(fiesta=1, luna=[.9, .4, .9, 1], nubes=round(.4 + .6 * ss(T_LAN_c + .42, T_CLA_c, t), 3), fuegos=fue_c(t, FU3_c), foco=[60, 400, .01], luces=[dict(p=r3([MT_c[0], 4.6, MT_c[1] + 1.5]), c="#ffe2b0", i=10, d=9)])
    elif t < T_PIN_c: e["pintado"] = 0
    else: e["cero"] = round(cer_c(t), 4)
    polvo(s, T_CAE_c, [CAE_c[0], 0, CAE_c[2] + .1], .75, 10, 5, .75, "#dfe8c8", .6); sacude(s, T_CAE_c, 5, 14, .4)
    if t > T_CLA_c: gotas(s, AL2_c, [BO_c[0], .44, BO_c[2]], [0, 3.6, .2], 14, 9, "#8a2be8", .040, .75, disp=1.5, tin="#2a0a5a"); gotas(s, MO2_c + .14, [BO_c[0], .5, BO_c[2]], [.6, 2.6, 0], 7, 31, "#8a2be8", .030, .6, disp=1.1, tin="#2a0a5a")
# ---------- la fiesta desde arriba: los que lo mantean, los niños con su zumo y el resto de la calle ----------
CAR3_c = [("v11", -.75, .85, 1), ("v18", .75, .95, 1), ("v16", -1.30, -.05, 0), ("v14", 1.35, .05, 0), ("v08", -.80, -.85, 0), ("v04", .05, -1.15, 0), ("v12", .90, -.90, 0)]
def fiesta3_c(t, s):
    if not T_C2 <= t < T_CLA_c: return
    TO = [SAL3_c[0][1], SAL3_c[1][1]]; LA = [SAL3_c[0][0], SAL3_c[1][0], T_LAN_c]
    for j, (w, dx, dz, nu) in enumerate(CAR3_c):
        f = P3([MT_c[0] + dx, MT_c[1] + dz]); k = -1 if dx > 0 else 1; q = .018 * j; ba = 0; H_ = []; im = []
        for a in LA: ba = max(ba, hop(lin(a - .20, a + .04, t))); H_ += [(a - .17 + q, 0), (a - .02 + q, 1), (a + .26 + q, 2)]; im += [(a + .02 + q, .08)]
        for a in TO: H_ += [(a - .24 + q, 3)]; im += [(a + .03, -.07)]
        H_.sort(); ALT = [(.44, 1.62), (.36, 2.16), (.52, 1.86), (.40, 2.02)]; mR = [(0, ALT[1])] + [(a, (ALT[i][0] + .06 * (j % 3 - 1), ALT[i][1] + .05 * (j % 2))) for a, i in H_]
        pj(s, w, w, f, dict(rap=1.2, c=[(0, "k_carcajada")], L=[(a, (-p[0], p[1])) for a, p in mR], R=mR, le=[(0, 4 * k)] + [(a, (5, -4, 3)[i % 3] * k) for i, a in enumerate(LA + TO)], lk=[(0, (.3 * k, .8))], ti=[(0, -5 * k)] + [(a + .1, (7, -6, 8)[i % 3] * k) for i, a in enumerate(LA + TO)], imp=im), legs=dict(hip=[0, round(16 + 90 * ba, 1)], L=[-46, 0], R=[46, 0], rotL=-8, rotR=8, kneeOut=.5), nuca=nu or None, oL=NADA, oR=NADA)
    for w, dx, dz, ph in (("n01", 1.95, .95, 0), ("n02", -1.95, 1.0, .28)):      # los niños no lo cargan: saltan con su zumo
        if w not in MD: continue
        J = [(T_C2 - .1 + ph + .52 * i, .36, .34 + .1 * (i % 2)) for i in range(7)]; h = sal_c(t, *J); f = P3([MT_c[0] + dx, MT_c[1] + dz]); f[1] += h; k = -1 if dx > 0 else 1
        pj(s, w, w, f, dict(rap=1.15, c=[(0, "k_carcajada")], L=[(0, (-.40, 1.0))] + [(a, (-.42 - .06 * (i % 2), 1.5 - .3 * (i % 3 == 1))) for i, (a, _, _) in enumerate(J)], R=[(0, (.40, 1.5))] + [(a, (.40, 1.62 - .12 * (i % 2))) for i, (a, _, _) in enumerate(J)], lk=[(0, (.4 * k, .7))], ti=[(a, 8 - 16 * (i % 2)) for i, (a, _, _) in enumerate(J)], imp=[(a + .36, .07) for a, _, _ in J]), legs=aire_c(min(1, h / .12), 0) if h > .02 else None, air=h, oL=NADA, oR=O("zumoC", 1.5, 6))
    va = lambda i: dict(oR=O(("vasoP", "taza", "brocheta")[i % 3], 1.2, 6), oL=NADA)
    gente(s, "g2_c", [.3, 14.2], [(w, x, z, va(i)) for i, (w, x, z) in enumerate([("v01", -3.6, .5), ("v02", -2.5, -.7), ("v07", -1.3, -.3), ("v20", -.1, -.9), ("v13", 1.1, -.4), ("v23", 2.3, -.8), ("v24", 3.4, .3)])], t, modo="anima")
    for i, (w, x, z) in enumerate([("v06", -2.9, 1.7), ("v09", 2.9, 1.9)]): gente(s, "g2_c_" + w, [.3 + x, 14.2 + z], [(w, 0, 0, va(7 + i))], t, modo="anima")      # los dos más adelantados, sueltos: dentro del grupo salían cortados
    pj(s, "pi", "pi", P3([MT_c[0] - 2.0, MT_c[1] - .55]), dict(c=[(0, "k_pillo"), (HIZ_c, "k_contento")], L=[(0, (-.5, .9)), (PGB_c, (-.56, 1.5)), (HIZ_c, (-.5, 1.0)), (INV_c, (-.58, 1.6))], R=[(0, (.52, 1.86)), (PGB_c, (.40, 1.52)), (HIZ_c, (.56, 2.0)), (INV_c + .2, (.46, 1.6)), (T_LAN_c + .2, (.56, 2.0))], le=[(0, 3), (PGB_c, -5), (HIZ_c, 5), (INV_c, -4)], lk=[(0, (.6, .8))], ti=[(0, 5), (PGB_c, -6), (HIZ_c, 7), (INV_c, -6)]), oL=O("brocha", .72, 12), oR=O("vasoP", 1.4, 8))
    # la cámara sube rozándolos: a quien le pasa pegado no se le ve, y dibujado salía gigante y negro un fotograma
    if t > T_LAN_c:
        C_, F_, *_ = ejes(s.cam); s.ch[:] = [c for c in s.ch if c.get("who") in ("ri", "pi") or sum((c["foot"][j] - C_[j]) * F_[j] for j in range(3)) > .35]
# ---------- el rico: volando y, después, en el jardín ----------
def rico3_c(t, s):
    if t < T_C2: return
    if t < T_CAE_c:
        q, u, h = vuelo_c(t); r = kl(t, GIR_c); a = t * 13; v = lambda x, y, k, p: (x + k * math.sin(a + p), y + k * math.cos(a * .83 + p))
        pj(s, "ri", "ri", q, dict(rap=1.3, c=[(0, "k_espanto"), (PGB_c + .3, "k_susto"), (HIZ_c + .3, "k_espanto"), (T_LAN_c, "k_susto"), (T_CLA_c + .2, "k_espanto")], L=[(0, v(-.66, 1.62, .20, 0))], R=[(0, v(.66, 1.56, .20, 2))], lk=[(0, (.3 * math.sin(a * .3), .3))], ti=[(0, 6 * math.sin(a * .5))], be=[(0, 12 * math.sin(a * .4))]),
            legs=dict(hip=[0, 0], L=[round(-70 + 60 * math.sin(a), 1), round(-90 + 60 * math.cos(a), 1)], R=[round(70 + 60 * math.sin(a + 2), 1), round(-90 + 60 * math.cos(a + 2), 1)], rotL=20, rotR=-20, kneeOut=.5), rot=round(((r + 180) % 360) - 180, 2), pivot=[595, 1240], oL=NADA, oR=NADA, zBias=.5)
        return
    y = t - T_CAE_c; K = [(T_CAE_c, CAE_c[0], CAE_c[2]), (T_CAE_c + .46, CAE_c[0], CAE_c[2]), (PGR_c + .36, QUI_c[0], QUI_c[2]), (99, QUI_c[0], QUI_c[2])]; f, lg, w, k = va_c("ri", t, K, 150, 90); l, r = bra(w, .36, .95)
    ag = 185 * ss(-.035, .17, y) * (1 - ss(.17, .52, y)); f[1] += .06 * hop(lin(T_CAE_c + .40, T_CAE_c + .56, t)); aire = f[1]
    ab = round(ss(CAR_c - .10, CAR_c + .16, t), 3); vu = 178 * ss(VAC_c + .22, VAC_c + .40, t) * (1 - ss(YEL_c - .1, YEL_c + .10, t)); sa = 9 * math.sin((t - VAC_c) * 31) * (visto(t, VAC_c + .36, YEL_c - .08))
    if ag > 3: lg = ago(ag, sep=60 + ag * .25)
    HC = (-.22, .84)
    pj(s, "ri", "ri", f, dict(rap=1.1, c=[(0, "k_mareo"), (PGR_c - .05, "k_preocupado"), (PGR_c + .34, "k_orgullo"), (CAR_c + .10, "k_chulo"), (CAR_c + .34, "k_sorpresa"), (T_POL_c, "k_susto"), (VAC_c + .34, "k_miedo"), (YEL_c, "k_llanto"), (T_TAC_c, "k_mareo")],
        L=[(0, (-.86, .80)), (T_CAE_c + .16, (-.80, 1.56)), (T_CAE_c + .40, (-.60, .96)), (PGR_c - .1, l), (PGR_c + .30, (-.44, .98)), (ABR_c + .02, (-.06, .92)), (ABR_c + .20, (-.42, 1.02)), (CAR_c - .06, HC), (CAR_c + .10, (-.34, .92)), (T_POL_c, (-.40, .78)), (VAC_c + .20, (-.44, 1.10)), (VAC_c + .42, (-.66, 1.34)), (YEL_c, (-.46, .80)), (AL2_c, (-.52, .90)), (T_TAC_c, (-.66, 1.10)), (T_TAC_c + .2, (-.50, .84))],
        R=[(0, (.86, .80)), (T_CAE_c + .16, (.80, 1.56)), (T_CAE_c + .40, (.60, .96)), (PGR_c - .1, r), (PGR_c + .22, (.56, 1.48)), (ABR_c + .05, (.46, 1.02)), (CAR_c - .08, (.14, 1.16)), (CAR_c + .12, (.40, 1.20)), (T_POL_c + .06, (.54, 1.62)), (VAC_c + .26, (.44, 1.12)), (YEL_c, (.48, .82)), (AL2_c + .1, (.40, 1.30)), (T_TAC_c, (.60, 1.20)), (T_TAC_c + .22, (.46, .86))],
        le=[(0, 0), (T_CAE_c + .2, -6), (T_CAE_c + .4, 5), (PGR_c + .3, -4), (ABR_c, 5), (CAR_c + .1, -5), (T_POL_c, -9), (VAC_c + .3, 6), (YEL_c, 9), (AL2_c, -5), (T_TAC_c, 7)], lk=[(0, (0, 0)), (T_CAE_c + .4, (.7, 0)), (PGR_c + .3, (.8, 0)), (ABR_c, (-.2, -.7)), (ABR_c + .2, (.7, 0)), (CAR_c + .1, (-.4, -.8)), (T_POL_c + .06, (.3, .7)), (VAC_c + .2, (.5, .3)), (VAC_c + .4, (-.5, -.4)), (YEL_c, (.3, -.8)), (AL2_c, (.8, -.2)), (AL2_c + .24, (.4, .9)), (T_TAC_c, (0, .2))],
        ti=[(0, 8), (T_CAE_c + .2, -10), (T_CAE_c + .44, 7), (PGR_c + .3, -7), (ABR_c + .1, 6), (CAR_c + .1, -6), (T_POL_c, 9), (VAC_c + .3, -7), (YEL_c, 9), (AL2_c, -6), (T_TAC_c, 11), (T_TAC_c + .2, -8)], be=[(0, 20), (T_CAE_c + .2, -14), (PGR_c + .3, -10), (CAR_c, 10), (T_POL_c, -16), (VAC_c + .3, 10), (YEL_c, 20), (T_TAC_c, 6)], imp=[(T_CAE_c, -.14), (T_CAE_c + .2, .09), (T_CAE_c + .38, -.06), (CAR_c, .04), (T_POL_c, .06), (T_TAC_c, -.12), (T_TAC_c + .16, .06)]),
        legs=lg, air=aire, oL=dict(k="carteraC110", s=1.7, r=round(-8 + vu + sa, 1), a=ab) if t > ABR_c + .06 else NADA, oR=NADA)
    # la polilla: sale de la cartera, da una vuelta, le pasa por delante al pintor y se va
    if T_POL_c <= t < T_POL_c + 1.7:
        o = al_c(QUI_c, -.30, 1.50, .2); p = kl(t, [(T_POL_c, o), (T_POL_c + .18, al_c(QUI_c, -.10, 1.95, .5)), (T_POL_c + .45, [2.35, 2.05, 4.3]), (T_POL_c + .78, [2.86, 1.62, 4.1]), (T_POL_c + 1.05, [2.66, 1.95, 4.2]), (T_POL_c + 1.7, [2.05, 3.9, 4.4])]); p = [p[0] + .05 * math.sin(t * 19), p[1] + .06 * math.sin(t * 14), p[2]]
        ho_c(s, "polilla_c", "polilla", p, lerp(.5, 1.15, eo(lin(T_POL_c, T_POL_c + .2, t))), rot=14 * math.sin(t * 8), al=round(math.sin(t * 46), 2)); polvo(s, T_POL_c, o, .22, 5, 3, .5, "#cbbfa4", .5)
# ---------- el pintor en el jardín, atado a su cuerda ----------
def tapa_c(t):      # la tapa: salta girando y le cae al rico en la cabeza
    u = lin(AL2_c, T_TAC_c, t); a = [BO_c[0], .46, BO_c[2]]; b = al_c(QUI_c, .02, 2.02, .25)
    if u < 1: return [lerp(a[0], b[0], u), lerp(a[1], b[1], u) + 1.0 * 4 * u * (1 - u), lerp(a[2], b[2], u)], 360 * u
    z = t - T_TAC_c; return [b[0], b[1] - .06 + .16 * hop(lin(0, .20, z)) + .05 * hop(lin(.20, .32, z)), b[2]], 10 * math.exp(-z * 6) * math.cos(z * 22)
def mano_c(t):      # la mano que lleva la brocha por la pared: la misma cuenta que manoB_a, con el arranque del 0
    q = punta_a(cer_c(t)); r = kl(t, [(T_SUB_c, 60), (T_PIN_c, 122), (TOT - .30, 108), (TOT, 100)]); z = .85; _, _, R_, U_, _, _ = ejes(CAM); l = LB_a * SB_a * MD["pi"][0] / 1700 * pr(CAM, q)[2] / pr(CAM, [q[0], 1.2, z])[2]; a = rad(r); h = [q[j] - l * (-math.sin(a) * R_[j] - math.cos(a) * U_[j]) for j in range(3)]; h[2] = z; return h, r
def pint3_c(t, s):
    if t < T_CLA_c: return
    if t < TOT - .5: ho_c(s, "bote_c", "boteC", BO_c, 1.55, who="pi", t=1 if t < AL2_c else 0)
    if AL2_c <= t < TOT - .4: p, r = tapa_c(t); ho_c(s, "tapa_c", "tapaC", p, 1.5, rot=r, who="pi")
    if t >= TOT - .30: pintor_a(t - TOT, s); return
    sub = t >= T_SUB_c; f = list(PJ_c); r0 = kl(t, [(PGR_c, 2), (YEL_c - .1, 2), (YEL_c + .14, -14), (AL2_c + .06, -20), (MO2_c - .12, 14), (MO2_c, 6), (MO2_c + .16, 6), (T_SUB_c, 60), (99, 60)]); L_ = R_ = None
    if sub:
        h, rb = mano_c(max(t, T_PIN_c)); of = OFF_a[0][1]; d = [h[0] + of[0], h[1] + of[1], .85]; u = lin(T_SUB_c, T_PIN_c, t); k = back(u, .5) if u < 1 else 1; f = [lerp(PJ_c[0], d[0], u) + .25 * hop(u), max(0, lerp(0, d[1], k)), lerp(PJ_c[2], d[2], ss(0, 1, u))]
        r0 = lerp(60, rb, ss(0, 1, u))
        if u > .6: a = rad(rb); L_ = anca(h, ss(.6, 1, u)); R_ = anca([h[0] + math.sin(a) * .30, h[1] + math.cos(a) * .30, h[2]], ss(.6, 1, u))
    bs = kl(t, [(MO2_c - .1, .95), (MO2_c + .1, 1.0), (T_PIN_c, SB_a), (99, SB_a)]); su = min(1, max(0, (t - T_SUB_c) * 6))
    pj(s, "pi", "pi", r3(f), dict(rap=1.2, c=[(0, "k_deadpan"), (T_CAE_c, "k_sorpresa"), (T_CAE_c + .4, "k_chulo"), (PGR_c + .3, "k_pillo"), (CAR_c + .3, "k_sospecha"), (T_POL_c + .1, "k_sorpresa"), (VAC_c + .5, "k_aburrido"), (YEL_c - .02, "k_pillo"), (AL2_c, "k_contento"), (T_SUB_c, "k_burla")],
        L=[(0, (-.50, .82)), (T_CAE_c + .02, (-.56, 1.04)), (T_CAE_c + .3, (-.50, .82)), (YEL_c + .02, (-.60, 1.36)), (AL2_c - .10, (-.52, 1.50)), (MO2_c - .10, (-.72, 1.34)), (MO2_c + .02, (-.72, .92)), (MO2_c + .20, (-.66, 1.40)), (T_SUB_c, (-.40, 1.50))] + ([(T_SUB_c + .01, L_)] if L_ else []),
        R=[(0, (.36, 1.18)), (T_CLA_c + .4, (.16, 1.38)), (T_CAE_c, (.52, 1.42)), (T_CAE_c + .3, (.40, 1.04)), (PGR_c + .25, (-.42, 1.10)), (T_POL_c - .1, (-.46, 1.14)), (T_POL_c + .3, (.30, 1.30)), (T_POL_c + .62, (.24, 1.70)), (T_POL_c + .80, (.46, 1.20)), (YEL_c + .08, (.44, 1.00)), (AL2_c - .12, (-.30, .84)), (AL2_c, (-.10, 1.44)), (AL2_c + .22, (.46, 1.30)), (T_SUB_c - .04, (.30, 1.90)), (T_SUB_c + .10, (.20, 1.60))] + ([(T_SUB_c + .11, R_)] if R_ else []),
        le=[(0, -4), (T_CAE_c, 7), (T_CAE_c + .3, -5), (PGR_c + .25, -8), (CAR_c + .2, 4), (T_POL_c + .15, 7), (VAC_c + .5, -4), (YEL_c + .1, -3), (AL2_c - .14, -14), (AL2_c + .06, 6), (MO2_c - .02, -11), (MO2_c + .2, 4), (T_SUB_c, -12)], lk=[(0, (-.2, .9)), (T_CLA_c + .5, (-.6, .8)), (T_CAE_c, (-.8, -.2)), (T_CAE_c + .4, (-.7, .1)), (ABR_c + .2, (-.8, -.2)), (T_POL_c + .06, (-.7, .5)), (T_POL_c + .40, (-.3, .5)), (T_POL_c + .72, (-.4, .1)), (T_POL_c + .98, (-.5, .7)), (YEL_c - .04, (0, 0)), (YEL_c + .18, (-.6, -.7)), (AL2_c + .06, (-.5, .8)), (MO2_c - .06, (-.7, -.6)), (T_SUB_c - .06, (0, .6)), (T_SUB_c + .12, (-.8, .1))],
        ti=[(0, 5), (T_CAE_c, -9), (T_CAE_c + .3, 6), (PGR_c + .25, -6), (CAR_c + .2, 7), (T_POL_c + .15, -7), (T_POL_c + .7, 6), (YEL_c, -9), (YEL_c + .24, 5), (AL2_c, -8), (MO2_c, 7), (T_SUB_c, -9)], be=[(0, -4), (T_CAE_c, -14), (PGR_c + .25, 8), (T_POL_c + .7, -12), (YEL_c + .1, 6), (AL2_c - .12, 20), (AL2_c + .06, -12), (MO2_c, 16), (T_SUB_c, -16)], imp=[(T_CAE_c, .07), (T_CAE_c + .2, -.05), (AL2_c, .06), (MO2_c + .02, -.05), (T_SUB_c + .02, .08)]),
        legs=dict(hip=[0, 0], L=[round(-90 * su - 50 * su * math.sin((t - T_SUB_c) * 7), 1), round(-120 * su, 1)], R=[round(80 * su, 1), round(-60 * su - 60 * hop((t - T_SUB_c) * 2), 1)], rotL=24 * su, rotR=-10 * su, kneeOut=.5) if sub else dict(hip=[round(-14 + 8 * N(t * 1.2, 5), 1), round(16 + 70 * hop(lin(AL2_c - .26, AL2_c + .06, t)) + 60 * hop(lin(MO2_c - .14, MO2_c + .2, t)), 1)], L=[-34, 0], R=[40, 0], rotL=-6, rotR=8, kneeOut=.35),
        air=round(f[1], 4), oL=O("brocha", round(bs, 3), round(r0, 1), cha=1 if visto(t, MO2_c + .06, T_SUB_c) else 0), oR=O("taza", 1.1, round(4 - 40 * hop(lin(T_CLA_c + .3, T_CAE_c - .05, t)), 1)) if t < PGR_c + .02 else dict(k="palma110", s=1, r=0, m=-1) if t < T_POL_c + .16 else NADA)
    c = [3.72, 9.5, 1.12]; s.bg.append(dict(t="cuerda94", pts=[c, r3([f[0] + .02, f[1] + 1.02, f[2]])], w=.055, sag=[round(.9 * (1 - ss(T_SUB_c - .10, T_SUB_c + .06, t)), 3)]))
    gotas(s, T_CAE_c + .02, al_c(PJ_c, .52, 1.55, .2), [.5, 2.4, .3], 9, 12, "#7a4526", .026, .6, tin="#2a1408")      # el café, del susto
FC += [mundo3_c, fiesta3_c, rico3_c, pint3_c]
PLC.append((T_C2, 0, cam3_c, {}))
