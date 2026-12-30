# escenas108_a.py — (lo carga escenas108.py con exec) MITAD A, frases 1-9, de 0 s a T_C1, UNA sola toma. Rellena FA y PLA. Todo nombre propio acaba en _a.
# Cómo se salta el tiempo sin cortar: 1) la cámara se acerca al cajero hasta que llena el cuadro y, al abrir, ya está en su pared · 2) el camión pasa por delante y se lo lleva / lo trae
#   3) la cámara va y vuelve por la calle, siempre girando hacia el mismo lado. Las cosas solo cambian de sitio cuando no se ven.
# ================= MOMENTOS =================
V1_a, SIE_a, LO1_a, DEV_a, F1_a = ini(1), tw(1, "siempre"), tw(1, "lo"), tw(1, "devolvió"), ult(1)
V2_a, PUE_a, EST_a, ESU_a, SIN_a, COM_a, ANT_a, CAD_a, PAR_a, DES_a, F2_a = ini(2), tw(2, "puerta"), tw(2, "estadio"), tw(2, "es"), tw(2, "sin"), tw(2, "comisión"), tw(2, "antes"), tw(2, "cada"), tw(2, "partido"), tw(2, "desaparece"), ult(2)
V3_a, ACA_a, VUE_a, CON_a, TRE_a, EUR_a, DEN_a, F3_a = ini(3), tw(3, "acabar"), tw(3, "vuelve"), tw(3, "con"), tw(3, "treinta"), tw(3, "euros"), tw(3, "dentro"), ult(3)
V4_a, DSP_a, PER_a, VIG_a, NOV_a, PRO_a, F4_a = ini(4), tw(4, "desesperado"), tw(4, "pero"), tw(4, "vigilante"), tw(4, "no"), tw(4, "problema"), ult(4)
V5_a, DIN_a, NO2_a, FAL_a, CAJ_a, DON_a, ROB_a, F5_a = ini(5), tw(5, "dinero"), tw(5, "no", 1), tw(5, "falta", 1), tw(5, "cajero"), tw(5, "dónde"), tw(5, "robo"), ult(5)
V6_a, ENC_a, FAR_a, YUN_a, CAM_a, SEL_a, LLE_a, DOS_a, COS_a, F6_a = ini(6), tw(6, "encadena"), tw(6, "farola"), tw(6, "y"), tw(6, "camión"), tw(6, "se"), tw(6, "lleva"), tw(6, "dos"), tw(6, "cosas"), ult(6)
V7_a, FA7_a, VU7_a, BOM_a, NUE_a, F7_a = ini(7), tw(7, "farola"), tw(7, "vuelve"), tw(7, "bombilla"), tw(7, "nueva"), ult(7)
V8_a, ESC_a, LOC_a, LOS_a, SIG_a, GAR_a, YCU_a, LLG_a, EL8_a, YA_a, VTO_a, F8_a = ini(8), tw(8, "esconde"), tw(8, "localizador"), tw(8, "lo"), tw(8, "sigue"), tw(8, "garaje"), tw(8, "y"), tw(8, "llega"), tw(8, "el"), tw(8, "ya"), tw(8, "vuelto"), ult(8)
V9_a, LO9_a, CAR_a, F9_a = ini(9), tw(9, "localizador"), tw(9, "cargado"), ult(9)
T_SW_a = 3.17      # el cajero llena el cuadro: de la acera de enfrente a su pared
T_CLK_a = LO1_a + .02      # clonc: cae en su marca
T_P1_a = 8.95      # el camión lo tapa y se lo lleva
T_P2_a = 11.08     # vuelve marcha atrás y lo deja
T_TIR_a = 24.05    # la farola sale de cuajo
T_CAE_a = VU7_a + .06      # la farola cae en su hoyo
T_LUZ_a = BOM_a + .05
T_MET_a = 28.20    # el localizador, dentro
T_VA8_a = 29.46    # el cajero pasa del camión al garaje (fuera de cuadro los dos)
T_PER_a = 30.36    # la persiana, abajo
T_SUB_a = 30.98    # el jefe la levanta
T_V8_a = 32.02     # el cajero, del camión a la pared (fuera de cuadro los dos)
# ================= FRASE 1: la carretilla =================
def px_a(t): return -2.55 - 1.04 * t      # la carretilla, a paso de paseo
ZC_a = 11.45      # 0,55 m más cerca que en el boceto: así no atraviesa la boca de riego (x −3,3)
def inc_a(t): return 22 * (1 - ss(2.78, 3.12, t)) + .5 * math.sin(t * 8.4) * (1 - ss(2.6, 2.8, t))
def cen_a(p, inc, z): a = rad(inc); return [p + .50 - .57 * math.cos(a) + 1.15 * math.sin(a), .20 + 1.15 * math.cos(a) + .57 * math.sin(a), z]      # centro de la cara del cajero subido a la carretilla
CW_a = cen_a(.07, 0, .42)
def D_a(t): c = cen_a(px_a(t), inc_a(t), ZC_a); return [c[i] - CW_a[i] for i in range(3)]
def f1_ella_a(t, s):
    if t > 6.4: return
    if t < T_SW_a:
        P = [px_a(t), 0, ZC_a]; inc = inc_a(t); s.ex["carretilla"] = dict(p=r3(P), ry=-pi / 2, incl=round(inc, 3), rueda=round(.7 + 1.04 * t / .20, 3)); s.ex["cajero"] = dict(en="carretilla", ry=1.57); a, b = carro(P, -pi / 2, inc)
        f = [round(P[0] + 1.69, 4), ZC_a + .10]; lg, w, bo, k = anda("la", 1.04 * t + .055, 1.04, -1.04, 205, 95)
        pj(s, "la", "la", f, dict(c=[(0, "k_contento"), (1.35, "k_chulo")], L=[(0, anca(a))], R=[(0, anca(b))], le=[(0, -7), (.9, -5), (1.6, -8)], lk=[(0, (-.5, 0)), (.75, (0, 0)), (1.5, (-.6, .1))], ti=[(0, -3), (.7, 4), (1.35, -4)], be=[(0, 0), (1.0, 8)]), legs=lg, oL=NADA, oR=NADA, cad=round(-18 * math.cos(t * 8.4), 1)); return
    # ya en la pared: baja la pala, suelta y lo presenta; luego se va tirando de la carretilla
    X = kl(t, [(T_SW_a, .07), (T_CLK_a, .07), (T_CLK_a + .50, 1.02), (V2_a + .05, 1.06), (6.3, 3.9)]); inc = kl(t, [(T_SW_a, 0), (T_CLK_a, 0), (T_CLK_a + .45, 17), (V2_a + .2, 30), (6.3, 32)]); P = [X, 0, .42]; a, b = carro(P, -pi / 2, inc); en = t < T_CLK_a - .06
    s.ex["carretilla"] = dict(p=r3(P), ry=-pi / 2, incl=round(inc, 2), rueda=round(-X / .20, 3)); s.ex["cajero"] = dict(en="carretilla", ry=1.57) if en else dict(p=[0, round(max(0, .07 * (1 - lin(T_CLK_a - .06, T_CLK_a, t) ** 2)), 4), .42], sq=round(.30 * golpe(t, T_CLK_a, 9, 26), 3))
    K = [(0, 1.42, .62), (T_CLK_a, 1.42, .62), (T_CLK_a + .50, 2.12, .66), (V2_a + .05, 2.16, .66), (6.4, 5.2, .72)]; f, lg, w, k = va("la", t, K, 190, 90)
    pj(s, "la", "la", f, dict(rap=1.2, c=[(0, "k_chulo"), (T_CLK_a, "k_contento"), (F1_a + .05, "k_guinio"), (V2_a + .15, "k_chulo")], L=[(0, anca(a)), (DEV_a + .10, (-.62, 1.30)), (F1_a + .10, (-.50, 1.52)), (V2_a + .06, anca(a))], R=[(0, anca(b))],
        le=[(0, -4), (T_CLK_a, 7), (DEV_a + .2, -4), (V2_a + .1, 8)], lk=[(0, (-.6, -.1)), (DEV_a + .1, (0, 0)), (V2_a + .1, (.7, .1))], ti=[(0, -4), (DEV_a + .1, 7), (V2_a + .1, -4)], be=[(0, 6), (T_CLK_a, -8), (V2_a + .1, 8)], imp=[(T_CLK_a + .03, -.05)]), legs=lg, oL=NADA, oR=NADA, cad=round(14 * w, 1))
    polvo(s, T_CLK_a, [0, 0, .85], .34, 7, 5, .7, "#e8dcc4", .5); sacude(s, T_CLK_a, 0, 7, .3)
# ================= FRASE 2: la puerta del estadio, el único sin comisión, desaparece =================
def gr_a(s, id, foot, G, t, **k): e = ejes(CAM)[5]; s.ch.append(dict(who="grupo", id=id, foot=r3(foot), t=round(t, 3), eje=r3([e[0], e[2]]), zBias=.3, mTono=.22, gente=[dict(who=w, p=[a, 0, b]) for w, a, b in G], **k))
def f2_gente_a(t, s):
    if visto(t, 4.35, 6.35):      # los que entran por la puerta, de espaldas
        gr_a(s, "en0_a", [-5.1 - .10 * (t - 4.4), 0, 4.0 - 1.05 * (t - 4.4)], [("h17", -.95, 0), ("h11", -.10, .35), ("h08", .80, .05)], t, modo="anda", nuca=1)
        gr_a(s, "en1_a", [-6.9 + .15 * (t - 4.4), 0, 2.4 - 1.05 * (t - 4.4)], [("h31", -.55, 0), ("h02", .35, .25)], t, modo="anda", nuca=1)
    if not visto(t, 4.7, T_P2_a): return
    ida = T_P1_a + .02      # al destaparse el hueco, siguen ahí con cara de no entender
    # el del afro: saca el billete, tan contento; luego la tarjeta señala el aire
    K = [(4.6, -3.5, 1.5), (6.10, -.93, 1.16), (V3_a - .12, -.93, 1.16), (V3_a + 1.0, -2.9, 1.7)]; f, lg, w, k = va("af", t, K, 200, 100); L, R = bra(w, .28, .84); ran = anca([-.13, 1.05, .93]); bil = t > SIN_a - .20 and t < ida
    pj(s, "af", "af", f, dict(rap=1.25, c=[(0, "k_chulo"), (6.15, "k_contento"), (SIN_a + .05, "k_carcajada"), (ANT_a, "k_contento"), (PAR_a - .2, "k_sorpresa"), (ida, "k_susto"), (DES_a + .42, "k_duda"), (V3_a - .10, "k_triste")],
        L=[(0, L), (6.12, (-.30, .92)), (SIN_a, (-.44, 1.34)), (ANT_a, (-.30, 1.00)), (ida, (-.40, 1.30)), (DES_a + .42, (-.20, 1.42)), (V3_a - .1, L)], R=[(0, R), (6.05, ran), (SIN_a + .06, (.30, 1.62)), (COM_a + .15, (.34, 1.34)), (ANT_a + .15, (.24, 1.05)), (ida, anca([-.02, 1.25, .75])), (DES_a + .30, anca([.10, .90, .70])), (DES_a + .62, (.34, 1.02)), (V3_a - .1, R)],
        le=[(0, 5), (6.1, 7), (SIN_a, -6), (ANT_a, 3), (ida, 10), (DES_a + .4, -5), (V3_a, -4)], lk=[(0, (.7, 0)), (6.1, (.8, -.4)), (SIN_a + .05, (.4, .7)), (COM_a, (0, .1)), (PAR_a - .25, (-.8, .1)), (ida, (.8, -.1)), (DES_a + .3, (.6, -.6)), (DES_a + .65, (.8, 0)), (V3_a, (-.6, -.3))], ti=[(0, 3), (6.1, -4), (SIN_a, 7), (COM_a + .2, -5), (PAR_a - .2, 4), (ida, -7), (DES_a + .42, 8), (V3_a, 5)], be=[(0, 0), (6.1, 14), (SIN_a, -10), (ida, 16)], imp=[(SIN_a + .05, .06), (ida, .06)]), legs=lg, buf=round(-.25 * w, 2), oR=O("billete", .85, 10 + round(12 * math.sin(t * 9), 1)) if bil else None)
    # la abuela del chándal: espera su turno con la tarjeta; se queda buscando el teclado
    K = [(4.6, 3.6, 1.35), (6.35, 1.02, 1.30), (V3_a - .05, 1.02, 1.30), (V3_a + 1.0, 3.1, 1.6)]; f, lg, w, k = va("ab", t, K, 150, 80); L, R = bra(w, .28, .80)
    pj(s, "ab", "ab", f, dict(rap=1.2, c=[(0, "k_chulo"), (6.3, "k_contento"), (COM_a, "k_orgullo"), (ANT_a + .2, "k_chulo"), (PAR_a - .1, "k_sospecha"), (ida + .06, "k_duda"), (DES_a + .35, "k_rabia"), (V3_a, "k_aburrido")],
        L=[(0, L), (6.35, (-.36, 1.02)), (COM_a, (-.50, 1.42)), (ANT_a + .1, (-.34, .92)), (ida + .05, anca([.30, 1.02, .80])), (DES_a + .22, anca([.16, 1.22, .70])), (DES_a + .48, (-.36, .72)), (V3_a, L)], R=[(0, R), (6.4, (.34, 1.10)), (COM_a + .1, (.40, .92)), (ANT_a, (.36, 1.16)), (ida, (.44, .96)), (DES_a + .40, (.46, 1.36)), (V3_a + .05, R)],
        le=[(0, -4), (6.4, -7), (COM_a, 4), (ANT_a, -3), (ida, -9), (DES_a + .4, 4)], lk=[(0, (-.7, 0)), (SIN_a + .1, (-.6, .4)), (COM_a + .2, (0, 0)), (PAR_a - .2, (-.8, .1)), (ida, (-.8, -.2)), (DES_a + .35, (0, .1)), (V3_a, (.7, -.2))], ti=[(0, 4), (6.4, -6), (COM_a, 6), (PAR_a, -4), (ida, 8), (DES_a + .38, -7)], be=[(0, 10), (COM_a, -6), (ida, 18), (DES_a + .4, -8)], imp=[(DES_a + .40, -.05)]), legs=lg, oL=O("tarjeta", .85, -8 + round(6 * math.sin(t * 5), 1)))
# ================= EL CAMIÓN: todas sus pasadas =================
def cam_a(t):      # → (x, z, ry, cola, faros) o None
    if t < T_SW_a: return -2.02, 7.2, 0, 0, 0
    if visto(t, 7.9, 10.0): return .30 + 6.6 * (t - T_P1_a) + .9 * max(0, t - T_P1_a - .4) ** 2, 5.2, 0, 0, 0
    if visto(t, 10.1, 12.9): return .15 - 6.6 * (t - T_P2_a), 5.2, 0, 0, 0
    if visto(t, 22.6, 25.9):
        x = kl(t, [(22.5, -9.0), (23.35, 2.6), (23.80, 5.92), (T_TIR_a, 6.02), (24.40, 8.1), (24.80, 11.6), (25.25, 17.5), (25.9, 29)]); co = 12 * ss(23.72, 23.86, t) * (1 - ss(24.35, 24.75, t)) + 1.6 * math.sin(t * 52) * ss(23.80, 23.9, t) * (1 - ss(T_TIR_a, T_TIR_a + .15, t)); return x, 6.7 - .5 * ss(24.1, 24.8, t), 0, max(0, co), 0
    if visto(t, 28.55, T_VA8_a): return kl(t, [(28.5, 3.0), (28.95, 11.0), (29.25, 18.5), (29.5, 29), (29.8, 42)]), 6.7, 0, 0, 0
    if visto(t, 30.9, 32.9): return kl(t, [(30.8, 41.0), (31.36, 27.0), (31.65, 14.5), (32.0, -3.5), (32.4, -17), (32.9, -34)]), 8.45 - .7 * ss(31.4, 31.7, t) + 1.9 * ss(31.72, 32.0, t), pi, 0, 0
def camion_a(t, s):
    c = cam_a(t)
    if not c: return
    x, z, ry, co, fa = c; pat = 14 * max(0, min(t, T_TIR_a + .3) - 23.72) if visto(t, 22.6, 25.9) else 0; r = x / .42 * (1 if ry == 0 else -1)
    s.ex["camion"] = dict(p=[round(x, 4), -.14, round(z, 4)], ry=ry, tapa=1, rueda=round(r, 3), ruedaA=round(r + pat * 2.2, 3), cola=round(co, 3), bota=round(.018 * abs(math.sin(t * 23)) if t > T_SW_a and not (23.7 < t < 24.0) else 0, 4), faros=fa, porton=0)
    if t < T_SW_a: return
    d = 1 if ry == 0 else -1; lift = .06 * co / 12; atras = visto(t, 10.1, 12.9)      # ella, al volante
    m = lambda y, zz: anca([x + d * 1.80, y + lift + .02 * math.sin(t * 9 + zz * 8), z + d * zz])
    pj(s, "la", "la_v_a", [x + d * 1.12, -.06 + lift, z + d * .30], dict(rap=1.3, c=[(0, "k_chulo"), (T_P1_a + .1, "k_contento"), (10.2, "k_pillo"), (T_P2_a + .1, "k_contento"), (22.5, "k_chulo"), (23.85, "k_deadpan"), (T_TIR_a + .02, "k_contento"), (28, "k_chulo"), (31.2, "k_guinio"), (31.6, "k_contento")],
        L=[(0, m(1.38, .16))], R=[(0, m(1.44, .48))], le=[(0, 2), (10, -6 if atras else 2), (23.78, 7), (T_TIR_a, -8), (24.5, 2)], lk=[(0, (.5 * d, 0)), (10, (-.8, 0)), (22, (.5, 0)), (23.55, (0, 0)), (23.85, (-.7, .1)), (T_TIR_a + .1, (.5, 0)), (31, (0, 0)), (31.6, (-.6, 0))], ti=[(0, 3), (10, -6), (23.5, 5), (23.85, -5), (T_TIR_a, 7), (31.2, 6)]), sinP=1, zBias=0, somP=0, noContacto=1, oL=NADA, oR=NADA, cad=round(10 * math.sin(t * 7), 1))
    # polvo de las ruedas de atrás
    if visto(t, 23.74, T_TIR_a + .5):
        for j in range(5): polvo(s, 23.76 + .13 * j, [x - 1.75, -.12, z + 1.0 - .3 * (j % 2)], .5, 6, 30 + j, .6, "#d8d0c8", .55)
# ================= FRASES 3-5: vuelve con todo; el jefe desesperado y el vigilante que no lo ve =================
def f3_ella_a(t, s):      # se va de espaldas con la carretilla vacía
    if not visto(t, T_P2_a + .62, 14.6): return
    x = -4.30 - 1.05 * (t - 11.7); P = [x - 1.85, 0, 1.05]; ry = -pi / 2 - .098; a, b = carro(P, ry, 44); s.ex["carretilla"] = dict(p=r3(P), ry=round(ry, 4), incl=44, rueda=round(-x / .20, 3)); lg, w, bo, k = anda("la", 1.05 * (t - 11), 1.05, -1.05, 170, 90, .35)
    pj(s, "la", "la_n_a", [x, 1.23], dict(c="k_contento", L=[(0, dict(anca(a), f=(-.24, .9, 0)))], R=[(0, dict(anca(b), f=(.24, .9, 0)))], le=[(0, 0), (12.6, 3), (13.2, -3)], ti=[(0, 3), (12.4, -4), (13.1, 4)]), legs=lg, nuca=1, oL=NADA, oR=NADA, cad=round(10 * w, 1))
def pue_a(t):      # la puerta del cajero, 0..1
    return max(kl(t, [(11.95, 0), (12.30, .92), (12.45, .80), (13.80, .80), (13.98, 0)]), kl(t, [(17.42, 0), (17.74, .88), (17.86, .80), (18.30, .80), (18.46, 0)]), kl(t, [(27.62, 0), (27.88, .72), (28.34, .72), (28.48, 0)]))
def jefe1_a(t, s):
    if not visto(t, T_P2_a + .02, 23.9): return
    asa = lambda: giraC([0, 0, .42], .28 * pue_a(t) / .8 * (1 if t < 14.2 else 0), 0, [-.42 + .78 * math.cos(1.95 * pue_a(t)) + .02, .62, .46 + .78 * math.sin(1.95 * pue_a(t))]); q = math.sin(t * 34); tira = ss(DSP_a - .02, DSP_a + .12, t) * (1 - ss(PER_a - .2, PER_a, t))
    K = [(11, -1.12, 1.24), (14.0, -1.05, 1.22), (14.30, -1.16, 1.00), (17.3, -1.14, .98), (17.6, -1.18, .96), (20.50, -1.16, .98), (21.02, -.02, 1.62), (21.62, 1.62, 2.72), (22.80, 1.62, 2.72), (23.8, -.9, 2.2)]; f, lg, w, k = va("je", t, K, 150, 80); L, R = bra(w, .44, .78); mat = lambda e, d=0: (e * (.52 + d), 1.66 + .03 * q * e)
    pal = [22.32, 22.52]; far_ = lambda y, e: anca([2.2 - .16 * e, y, 3.42]); lb = lambda y: anca([1.98 + .05 * math.sin(t * 20), y, 3.40])
    if visto(t, 14.9, 15.32) and lg is None: u = hop(lin(14.96, 15.26, t)); lg = dict(hip=[0, 10 - 40 * u], L=[-20, 0], R=[20, -130 * u], rotL=0, rotR=12 * u, kneeOut=.4)      # patada al suelo
    pj(s, "je", "je", f, dict(rap=1.12, c=[(0, "k_sospecha"), (11.95, "k_esfuerzo"), (12.30, "k_susto"), (EUR_a, "k_ido"), (V4_a, "k_rabia"), (DSP_a - .05, "k_llanto"), (14.92, "k_rabia"), (PRO_a - .3, "k_sospecha"), (17.45, "k_duda"), (DIN_a, "k_ido"), (FAL_a + .12, "k_susto"), (CAJ_a + .25, "k_rabia"), (DON_a + .25, "k_ido"), (20.50, "k_pillo"), (21.6, "k_esfuerzo"), (22.34, "k_orgullo"), (22.85, "k_contento")],
        L=[(0, (-.44, .96)), (12.30, (-.56, 1.30)), (TRE_a + .1, (-.50, .98)), (EUR_a - .1, (-.52, 1.12)), (DEN_a - .06, (-.20, 1.60)), (13.46, (-.36, 1.30)), (V4_a - .1, (-.50, .92)), (14.26, (-.54, 1.28)), (DSP_a - .02, mat(-1)), (14.72, mat(-1, .16)), (14.92, (-.54, 1.05)), (15.30, (-.52, .80)), (PER_a + .3, anca([-.50, 1.22, .92])), (16.18, (-.46, 1.36)), (16.62, (-.40, 1.02)), (17.4, (-.46, 1.02)), (DIN_a + .1, (-.30, 1.36)), (FAL_a + .1, (-.56, 1.42)), (CAJ_a + .3, (-.52, .92)), (DON_a + .3, (-.16, 1.62)), (20.45, L), (21.70, far_(1.18, 1)), (21.95, far_(.98, 1)), (22.40, (-.54, 1.10)), (22.62, (-.18, 1.04)), (22.74, (-.10, 1.12)), (22.85, L)],
        R=[(0, (.46, 1.02)), (11.85, anca(asa())), (12.42, (.50, 1.10)), (TRE_a, anca([-.30, .72, 1.0])), (TRE_a + .22, anca([-.10, .56, 1.0])), (EUR_a, (.54, 1.30)), (13.42, (.50, .82)), (13.62, anca(asa())), (13.99, (.56, .84)), (14.22, (.54, 1.28)), (DSP_a, mat(1)), (14.72, mat(1, .16)), (14.92, (.54, 1.10)), (15.30, (.52, .82)), (PER_a + .25, anca([-.47, .92, 1.0])), (17.3, (.50, .98)), (DIN_a + .14, (.34, 1.30)), (FAL_a + .12, (.56, 1.40)), (CAJ_a + .32, (.52, .90)), (DON_a + .34, (.18, 1.62)), (20.45, R), (21.60, far_(1.10, -1)), (21.86, far_(1.22, -1)), (pal[0] - .12, lb(1.02)), (22.42, lb(.90)), (22.54, lb(1.0)), (22.64, (.30, 1.04)), (22.76, (.10, 1.12)), (22.85, R)],
        le=[(0, 5), (11.9, 8), (12.28, -8), (TRE_a, 9), (EUR_a, -5), (13.62, 6), (V4_a + .12, -6), (DSP_a - .04, 8 + 3 * q * tira), (14.92, -7), (15.24, 7), (PER_a + .35, 5), (17.4, -4), (DIN_a + .1, 6), (FAL_a + .1, -9), (DON_a + .3, 8), (20.5, 5), (21.7, 8), (22.40, -9), (22.52, 6), (22.66, -4)],
        lk=[(0, (.8, -.4)), (12.30, (1, -.55)), (TRE_a, (.9, -.7)), (EUR_a, (0, 0)), (13.6, (.8, -.3)), (DSP_a, (0, .5)), (14.95, (.2, -.6)), (PER_a + .3, (.9, -.1)), (VIG_a + .2, (.8, .2)), (DIN_a, (.7, -.6)), (FAL_a + .1, (.8, .4)), (DON_a, (.9, .1)), (DON_a + .4, (0, -.4)), (20.5, (.9, 0)), (21.7, (.7, -.4)), (22.38, (0, 0)), (22.62, (.6, .1)), (22.9, (-.7, 0))], ti=[(0, 4), (12.30, 7), (TRE_a + .1, -4), (EUR_a, 6), (DSP_a, -8 + 5 * q * tira), (14.95, 5), (PER_a + .3, 5), (17.5, -6), (DIN_a + .1, 4), (FAL_a + .1, -8), (CAJ_a + .3, 5), (DON_a + .35, -6), (21.0, 4), (21.75, -5), (22.4, 7), (22.9, -5)], be=[(0, 0), (11.9, 14), (12.3, -16), (TRE_a, 20), (V4_a, -8), (DSP_a, 16), (14.95, -10), (DIN_a + .1, 14), (FAL_a + .1, -14), (DON_a + .3, 22), (21.7, 18), (22.4, -12)],
        imp=[(12.30, .08), (13.98, -.05), (DSP_a, .06), (15.24, -.07), (FAL_a + .12, .08), (22.34, -.05), (22.66, .04)]), legs=lg)
    polvo(s, 15.24, [f[0] + .1, 0, f[1] + .1], .3, 6, 9, .5, "#e8dcc4", .5); sacude(s, 13.98, 5, 3, .3); sacude(s, 15.24, 0, 7, .3)
def vig1_a(t, s):
    if not visto(t, 14.6, 21.7): return
    K = [(14.6, 3.3, 1.75), (15.85, 1.06, 1.45), (17.25, 1.06, 1.45), (17.55, .95, 1.36), (18.50, .93, 1.36), (18.85, .97, 1.38), (19.7, .97, 1.38), (20.1, 1.08, 1.45), (20.80, 1.08, 1.45), (21.7, 4.3, 2.2)]; f, lg, w, k = va("vi", t, K, 170, 90); L, R = bra(w, .32, .84); pu = pue_a(t)
    asa = lambda: [-.42 + .78 * math.cos(1.95 * pu), .66, .92 + .78 * math.sin(1.95 * pu)]; mor = 1 if t > 16.42 else 0; mor = 2 if t > 19.62 else mor; mas = .03 * math.sin(t * 19) if visto(t, 16.45, 17.2) else 0; boca = (.12, 1.50)
    techo = lambda d=0: anca([.34, 1.88 + d, .62])
    if lg is None and visto(t, 15.95, 16.35): u = hop(lin(15.95, 16.35, t)); lg = dict(hip=[-30 * u, 10 + 50 * u], L=[-30 * u, 0], R=[30 * u, 0], kneeOut=.35, rotL=0, rotR=0)
    pj(s, "vi", "vi", f, dict(rap=1.2, c=[(0, "k_chulo"), (15.9, "k_deadpan"), (16.30, "k_contento"), (16.55, "k_deadpan"), (DIN_a + .1, "k_chulo"), (NO2_a, "k_deadpan"), (CAJ_a, "k_orgullo"), (19.52, "k_aburrido"), (DON_a, "k_duda"), (ROB_a + .05, "k_deadpan"), (F5_a + .1, "k_chulo")],
        L=[(0, L), (15.85, (-.42, 1.10)), (16.32, (-.30, .84)), (17.18, (-.52, .92)), (17.36, anca([.36, .66, .94]) if pu < .03 else anca(asa())), (DIN_a - .02, anca([-.02, .74, 1.02])), (DIN_a + .20, anca([.06, .52, 1.02])), (18.20, anca(asa())), (18.46, (-.34, 1.10)), (FAL_a, (-.50, 1.62)), (FAL_a + .08, techo(.10)), (FAL_a + .16, techo()), (FAL_a + .30, techo(.14)), (CAJ_a + .02, techo()), (CAJ_a + .20, techo(.12)), (CAJ_a + .34, techo()), (19.55, (-.30, .92)), (DON_a - .04, (-.30, .78)), (DON_a + .10, (-.52, 1.44)), (ROB_a - .02, (-.44, 1.22)), (ROB_a + .10, (-.55, 1.50)), (F5_a + .12, L)],
        R=[(0, (.32, 1.06)), (15.85, (.38, 1.18)), (16.28, boca), (16.55, (.30, 1.16)), (17.2, (.36, 1.02)), (DIN_a, (.40, 1.20)), (NO2_a + .1, (.36, 1.0)), (CAJ_a, (.42, 1.22)), (19.46, boca), (19.74, (.32, 1.02)), (DON_a + .10, (.42, 1.44)), (ROB_a, (.36, 1.24)), (ROB_a + .10, (.46, 1.48)), (F5_a + .12, (.32, 1.06))],
        le=[(0, -4), (15.9, -9), (16.35, 3), (17.3, -7), (DIN_a, -10), (18.2, -6), (18.52, 3), (FAL_a + .1, -6), (CAJ_a + .4, 2), (DON_a + .1, 5), (ROB_a + .08, -5), (F5_a + .12, 7)], lk=[(0, (-.7, 0)), (15.9, (-.8, -.4)), (16.3, (0, -.3)), (16.6, (-.5, .2)), (PRO_a, (0, 0)), (17.3, (-.6, -.5)), (DIN_a + .25, (-.9, 0)), (FAL_a, (-.7, .4)), (CAJ_a + .2, (-.8, 0)), (19.5, (0, -.2)), (DON_a, (0, 0)), (ROB_a + .05, (-.6, 0)), (F5_a + .1, (.8, 0))],
        ti=[(0, 4), (15.9, -8), (16.3, 5), (16.6, -4 + 60 * mas), (17.3, -7), (DIN_a + .1, 6), (NO2_a, -5), (CAJ_a, 6), (19.5, -4), (DON_a + .08, -12), (ROB_a + .06, 10), (F5_a + .1, -3)], be=[(0, 6), (15.9, 24), (16.35, 0), (DIN_a, 22), (18.5, 0), (DON_a + .1, -10), (ROB_a + .1, 8)], imp=[(16.34, .05), (FAL_a + .18, -.05), (CAJ_a + .04, -.05), (DON_a + .1, .08), (ROB_a + .1, .06)], b=[(V5_a, tw(5, "dinero", 0, True)), (NO2_a, tw(5, "no", 1, True)), (FAL_a, 19.38), (DON_a, F5_a - .04)]), legs=lg, oR=O("bocadillo", .8, 8, mord=mor))
    if visto(t, 16.40, 17.0) or visto(t, 19.60, 20.1):      # migas
        t0 = 16.42 if t < 18 else 19.62; vuelan(s, t0, [f[0] + .10, 1.52, f[1] + .25], [.1, .5, .3], 4, 77, .22, .7, .55, piso=0)
# ================= FRASE 6: la cadena, la farola y el camión =================
def reb_a(t): return t - T_TIR_a
def cosas6_a(t, s):
    if not visto(t, 21.06, 25.10): return
    F = dict(p=[2.2, 0, 3.3]); C = dict(p=[0, 0, .42]); cx = cam_a(t); y = reb_a(t); tr = []
    mano_ = [kl(t, [(21.02, .35), (21.62, 1.95), (99, 1.95)]), 1.0, kl(t, [(21.02, 1.50), (21.62, 3.2), (99, 3.2)])]
    if y >= 0:      # las dos cosas, detrás del camión
        k = ss(.0, .30, y); X = cx[0]; fx = lerp(2.2, X - 5.2, k); F = dict(p=r3([fx, 0, lerp(3.3, 3.75, k)]), rz=round(-.42 - .10 * golpe(t, T_TIR_a, 4, 12), 4), cuajo=round(.80 * ss(0, .12, y) + .10 * abs(math.sin(y * 9)) * ss(.2, .3, y), 4), hoyo=1)
        k = ss(.05, .42, y); C = dict(p=r3([lerp(0, X - 3.8, k), .10 + .55 * hop(lin(.05, .45, y)) + .14 * abs(math.sin(y * 8.5)) * ss(.4, .5, y), lerp(.42, 4.75, k)]), ry=round(.30 * k + .25 * math.sin(y * 7) * k, 4), rz=round(-.26 * k + .12 * math.sin(y * 9) * k, 4))
    else:
        ten = ss(23.70, 23.86, t); F.update(rz=round(-.10 * ten - .035 * math.sin(t * 44) * ss(23.8, 23.9, t) - .20 * ss(23.92, T_TIR_a, t), 4), cuajo=round(.10 * ss(23.90, T_TIR_a, t), 4))
        if visto(t, 22.40, 22.75): C["p"][0] += .012 * math.sin(t * 60); F["rz"] = round(F["rz"] + .008 * math.sin(t * 60), 4)      # el tirón de prueba
    q = (C["p"], C.get("ry", 0), C.get("rz", 0)); AN = lambda y_, w=1: [giraC(*q, (x * w, y_, z)) for x, z in ((-.50, .46), (.50, .46), (.50, -.38), (-.50, -.38))]; vu = lambda y_: [[AN(y_)[i], AN(y_)[(i + 1) % 4], .02] for i in range(4)]
    tr = vu(.72) + vu(.58); at = t > 21.72
    if y < 0: tr.append([AN(.65)[1], "farola" if at else r3(mano_), .34 if not visto(t, 22.36, 22.7) else round(.34 - .24 * hop(lin(22.36, 22.70, t)), 3)])
    else: tr.append(["farola", AN(.65)[0], .10])
    if visto(t, 23.40, T_TIR_a): tr.append(["farola", "camion", round(lerp(.55, .01, ss(23.5, 23.82, t)), 3)])
    elif y >= 0: tr.append([AN(.65)[1], "camion", round(lerp(.25, .02, ss(.2, .45, y)), 3)]); tr.append(["farola", "camion", .06])
    s.ex["farola"] = F; s.ex["cajero"] = C; s.ex["cadena"] = dict(caj=0, far=1 if at else 0, candado=0, tramos=tr)
    if at and y < 0: u_ = ss(21.72, 21.98, t); s.ch.append(suelto("cand_a", "candado", [lerp(1.86, 2.02, u_), lerp(1.02, .88, u_) + .02 * golpe(t, 22.32, 5, 24), 3.46], 1.5, round(16 * golpe(t, 22.44, 4, 16), 2), abierto=1 if t < 22.32 else 0))
    if y >= 0:
        for j in range(9): vuelan(s, T_TIR_a + .02 * (j % 3), [2.2, .1, 3.3], [2.0, 3.4, .8], 2, 50 + 3 * j, 1.6, 2.6, .95, k="adoquin")
        polvo(s, T_TIR_a, [2.2, 0, 3.4], .8, 9, 41, .9, "#dccdb4", .6); sacude(s, T_TIR_a, 12, 16, .5)
        for j in range(4): polvo(s, T_TIR_a + .35 + .14 * j, [C["p"][0], -.1, C["p"][2] + .4], .45, 6, 61 + j, .6, "#d8d0c8", .5)
def vig2_a(t, s):      # en la calzada, con la mano de goma: para el tráfico para que salga el camión
    if not visto(t, 22.95, 25.35): return
    K = [(22.9, 7.1, 8.65), (23.65, 6.62, 8.72), (T_TIR_a, 6.55, 8.75), (24.42, 6.30, 8.95), (25.4, 6.24, 8.95)]; f, lg, w, k = va("vi", t, K, 160, 90); sal = 9 * math.sin((t - 24.55) * 15) * ss(24.5, 24.6, t)
    pj(s, "vi", "vi2_a", [f[0], -.14, f[1]], dict(rap=1.3, c=[(0, "k_chulo"), (23.5, "k_contento"), (T_TIR_a + .02, "k_sorpresa"), (24.36, "k_deadpan"), (COS_a + .1, "k_contento")], L=[(0, (-.40, 1.10)), (23.42, (-.46, 1.52)), (23.70, (-.58, 1.34)), (23.92, (-.44, 1.55)), (T_TIR_a + .03, (-.60, 1.20)), (24.34, (-.50, 1.42)), (COS_a + .06, (-.40, 1.62)), (COS_a + .24, (-.60, 1.50)), (COS_a + .40, (-.42, 1.62))], R=[(0, (.34, 1.0)), (23.5, (.38, 1.14)), (T_TIR_a, (.46, 1.36)), (24.36, (.36, 1.02)), (COS_a + .1, (.40, 1.16))],
        le=[(0, -5), (23.5, 4), (T_TIR_a, 10), (24.34, -3), (COS_a, 5)], lk=[(0, (-.6, 0)), (23.5, (.7, .1)), (23.85, (-.6, .2)), (T_TIR_a + .05, (.2, .6)), (24.36, (-.7, 0)), (COS_a, (.8, .1))], ti=[(0, -3), (23.5, 6), (T_TIR_a, -9), (24.34, -4), (COS_a, 7)], be=[(0, 0), (T_TIR_a, -20), (24.34, 0)], imp=[(T_TIR_a + .02, .09)]), legs=lg, oL=O("manaza", 1.0, round(-6 + sal, 1), v=1), oR=O("bocadillo", .8, 8, mord=2))
# ================= FRASE 7: la farola vuelve =================
def f7_a(t, s):
    if t < 25.10 or t > 29.2: return
    if t < T_CAE_a: y = 7.5 * (1 - lin(T_CAE_a - .42, T_CAE_a, t) ** 1.8); F = dict(p=[2.2, round(y, 4), 3.3], rz=round(.10 * lin(T_CAE_a, T_CAE_a - .42, t), 4), trozo=1, hoyo=1, ver=1 if t > T_CAE_a - .42 else 0)
    else: F = dict(p=[2.2, round(.10 * hop(lin(T_CAE_a, T_CAE_a + .20, t)), 4), 3.3], rz=round(.06 * golpe(t, T_CAE_a, 4.5, 15), 4), trozo=1, hoyo=0)
    F["luz"] = round((1.15 * ss(T_LUZ_a, T_LUZ_a + .10, t) + .5 * golpe(t, T_LUZ_a + .05, 6, 40) if t > T_LUZ_a else (.9 if visto(t, T_LUZ_a - .20, T_LUZ_a - .14) or visto(t, T_LUZ_a - .08, T_LUZ_a - .04) else 0)) * (1 - ss(F7_a + .35, F7_a + .9, t)), 3); s.ex["farola"] = F
    if t > T_LUZ_a: u = t - T_LUZ_a; s.ob.append(dict(k="brillo", p=[2.2, 3.87, 3.3], s=round((1.3 + 1.6 * math.exp(-u * 6)) * F["luz"] / 1.15 + .01, 3), o=round((.22 + .4 * math.exp(-u * 6)) * min(1, F["luz"] / 1.15), 3), c="#ffe2a0"))
    polvo(s, T_CAE_a, [2.2, 0, 3.45], .8, 10, 44, .8, "#dccdb4", .6); sacude(s, T_CAE_a, 5, 16, .45); vuelan(s, T_CAE_a, [2.2, .1, 3.45], [0, 2.6, .8], 8, 71, 1.2, 2.6, .9, k="adoquin")
def jefe2_a(t, s):
    if not visto(t, 25.05, 29.55): return
    K = [(24.9, .95, 3.15), (25.62, 1.42, 3.35), (T_CAE_a, 1.42, 3.35), (T_CAE_a + .26, 1.14, 3.40), (26.85, 1.14, 3.40), (27.60, 1.00, 1.34), (28.44, 1.00, 1.34), (28.64, 1.95, 2.35), (28.84, 4.4, 5.8), (29.18, 7.5, 6.45), (29.55, 10.6, 6.2)]; f, lg, w, k = va("je", t, K, 150, 80); L, R = bra(w, .44, .78); sus = T_CAE_a; pu = pue_a(t); nu = visto(t, 26.98, 27.42) or t > 28.70
    asa = lambda: [-.42 + .78 * math.cos(1.95 * pu), .66, .92 + .78 * math.sin(1.95 * pu)]
    if t > 28.5 and lg: lg = anda("je", camino(t, K)[1], 1, 1, 190, 120)[0]
    loc = visto(t, 27.40, T_MET_a); mov = t > 28.56; con = visto(t, T_LUZ_a, 27.0)
    pj(s, "je", "je2_a", f, dict(rap=1.35, c=[(0, "k_triste"), (FA7_a, "k_pucheros"), (T_CAE_a - .24, "k_miedo"), (T_CAE_a, "k_susto"), (T_CAE_a + .45, "k_duda"), (T_LUZ_a + .02, "k_mareo"), (NUE_a + .1, "k_esfuerzo"), (27.3, "k_pillo"), (LOC_a, "k_pillo"), (28.38, "k_orgullo"), (28.75, "k_contento"), (29.0, "k_rabia")],
        L=[(0, (-.50, .82)), (25.42, (-.46, 1.58)), (T_CAE_a - .2, (-.52, 1.40)), (T_CAE_a, (-.60, 1.20)), (T_CAE_a + .4, (-.50, .90)), (T_LUZ_a + .05, (-.20, 1.66)), (26.86, (-.42, 1.15)), (27.0, L), (27.52, anca([.30, .66, .96]) if pu < .03 else anca(asa())), (27.92, (-.44, 1.12)), (28.32, anca(asa())), (28.56, (-.46, .88)), (28.95, L)],
        R=[(0, (.50, .82)), (25.46, (.46, 1.58)), (T_CAE_a - .18, (.50, 1.52)), (T_CAE_a, (.62, 1.36)), (T_CAE_a + .4, (.50, .92)), (T_LUZ_a + .08, (.28, 1.60)), (26.86, (.46, 1.12)), (27.0, R), (27.30, (.12, .92)), (27.48, (.44, 1.30)), (LOC_a + .02, (.42, 1.44)), (28.0, (.10, 1.16)), (T_MET_a - .12, anca([.16, .82, .98])), (T_MET_a + .06, (.40, 1.10)), (28.50, (.12, .92)), (28.66, (.46, 1.30)), (29.0, (.48, 1.24))],
        le=[(0, 7), (25.42, 9), (T_CAE_a - .2, -5), (T_CAE_a, -11), (T_CAE_a + .4, 4), (T_LUZ_a + .05, -7), (27.0, 4), (27.45, -4), (LOC_a, 3), (T_MET_a - .12, -10), (28.4, 4), (28.95, 9)], lk=[(0, (.6, -.7)), (T_CAE_a - .30, (.5, .9)), (T_CAE_a, (.9, .2)), (T_CAE_a + .35, (.7, .8)), (T_LUZ_a + .3, (.4, .4)), (27.3, (.5, -.1)), (LOC_a + .05, (0, 0)), (T_MET_a - .1, (-.8, -.5)), (28.42, (0, 0)), (28.70, (.8, .1)), (29.0, (.7, 0))], ti=[(0, 5), (25.42, -6), (T_CAE_a, 9), (T_CAE_a + .4, -5), (T_LUZ_a + .06, -9), (27.45, 5), (LOC_a + .05, -6), (T_MET_a - .1, 5), (28.42, -5), (28.72, 6)], be=[(0, 16), (T_CAE_a, -20), (T_LUZ_a + .05, -12), (T_MET_a - .1, 18), (28.4, -6), (29.0, 12)],
        imp=[(T_CAE_a + .02, .10), (T_LUZ_a + .05, -.06), (LOC_a + .04, .05), (28.52, -.05)]), legs=lg, nuca=1 if nu else None, oR=O("localizador", .7, 6, luz=1 if (t * 5) % 1 < .55 else .15) if loc else O("movil", .9, 6, on=1, px=round(kl(t, [(28.6, -.5), (29.5, .7)]), 3), py=.1, ruta=1) if mov else None)
    if visto(t, T_MET_a, 28.49): s.ch.append(suelto("loc_a", "localizador", [.16, .70, .92], 1.7, 0, (0, 118), zb=.10, c=1, luz=1 if (t * 5) % 1 < .55 else .15))
def vig3_a(t, s):
    if not visto(t, 25.35, 27.9): return
    K = [(25.2, 5.2, 3.6), (26.10, 3.22, 3.45), (26.95, 3.22, 3.45), (27.9, 5.4, 3.7)]; f, lg, w, k = va("vi", t, K, 170, 90); L, R = bra(w, .32, .84)
    pj(s, "vi", "vi3_a", f, dict(rap=1.2, c=[(0, "k_chulo"), (T_CAE_a, "k_sorpresa"), (T_CAE_a + .4, "k_contento"), (T_LUZ_a + .04, "k_esfuerzo"), (NUE_a, "k_carcajada"), (F7_a, "k_contento")], L=[(0, L), (T_CAE_a + .1, (-.50, 1.10)), (T_LUZ_a - .1, (-.40, 1.02)), (T_LUZ_a + .06, (-.26, 1.70)), (NUE_a + .02, (-.52, 1.66)), (27.0, L)], R=[(0, (.32, 1.06)), (T_CAE_a, (.44, 1.24)), (T_LUZ_a + .05, (.36, 1.04)), (NUE_a, (.44, 1.26))],
        le=[(0, -4), (T_CAE_a, 7), (T_LUZ_a - .1, -3), (T_LUZ_a + .06, 8), (NUE_a, -3), (27.0, 6)], lk=[(0, (-.6, .1)), (T_CAE_a + .1, (-.7, .8)), (T_LUZ_a + .1, (-.4, .5)), (NUE_a + .05, (-.7, .8)), (27.0, (.6, 0))], ti=[(0, 4), (T_CAE_a, -7), (T_LUZ_a + .05, 8), (NUE_a, -7)], imp=[(T_CAE_a + .03, .07), (NUE_a, .05)]), legs=lg, oR=O("bocadillo", .8, 8, mord=2))
# ================= FRASE 8: el garaje =================
def garaje_a(t, s):
    if not visto(t, 29.0, 32.6): return
    g = kl(t, [(29.0, .60), (T_PER_a - .16, .62), (T_PER_a, 0), (T_SUB_a, 0), (T_SUB_a + .26, .70), (T_SUB_a + .36, .66), (99, .66)]); s.ex["puertaG"] = round(max(0, g + (.03 * golpe(t, T_PER_a, 8, 30) if t < T_SUB_a else 0)), 4); s.ex["garLuz"] = 1; s.ex["cargador"] = 1
    if t < T_PER_a + .03:
        u = (t * 2.6) % 1; q = .5 - .5 * math.cos(u * 2 * pi); c0 = T_PER_a - .42
        pj(s, "la", "la_g_a", [26.65, 0, 16.78], dict(rap=1.2, c=[(0, "k_chulo"), (GAR_a + .05, "k_contento"), (c0, "k_guinio")], L=[(0, (-.15 - .02 * q, .84 + .03 * q))], R=[(0, (.15 + .02 * q, .84 + .03 * (1 - q)))], le=[(0, 0), (GAR_a, -3), (c0, 4)], lk=[(0, (.2, -.7)), (GAR_a, (0, 0)), (c0, (-.5, .1))], ti=[(0, 5), (GAR_a, -6), (c0, 5)], be=[(0, 14), (GAR_a, 0)]), legs=sent("la", .52, 14), oL=dict(k="punto108", s=1.15, x=150, y=-40, l=260, a=round(q, 3)), oR=NADA, cad=round(8 * math.sin(t * 6), 1), noContacto=1)
        s.ch.append(suelto("locg_a", "localizador", [27.70, 1.11, 19.3], 2.7, 0, (0, 118), c=1, luz=1 if (t * 4) % 1 < .55 else .2))
def jefe3_a(t, s):
    if not visto(t, 30.30, 32.0): return
    K = [(30.30, 22.9, 12.1), (30.88, 26.62, 12.35), (31.60, 26.62, 12.35), (32.0, 25.2, 12.2)]; f, lg, w, k = va("je", t, K, 200, 120); L, R = bra(w, .44, .84); gg = s.ex.get("puertaG", 0); yb = .10 + 2.75 * gg; ag = 150 * ss(30.84, T_SUB_a - .04, t) * (1 - ss(T_SUB_a + .02, T_SUB_a + .22, t)); nu = t > 30.80; vac = T_SUB_a + .36
    if ag > 4 and k < .15: lg = ago(ag, sep=30)
    elif ag > 4: lg = hunde(lg, ag)
    ho = lambda e: dict(anca([26.62 - e * .42, max(.36, min(yb, 1.95)), 13.05]), f=(e * .42, 1.2))      # el fondo del garaje es +z: la derecha de la pantalla es −x
    pj(s, "je", "je3_a", f, dict(rap=1.5, c=[(0, "k_rabia"), (30.6, "k_esfuerzo")], L=[(0, L), (30.84, ho(-1)), (vac, (-.62, 1.30)), (vac + .24, (-.50, .72))], R=[(0, (.48, 1.24)), (30.84, ho(1)), (vac + .02, (.62, 1.36)), (vac + .26, (.50, .72))], le=[(0, 9), (30.84, 3), (T_SUB_a, -4), (vac, -7), (vac + .24, 5)], lk=[(0, (.8, 0))], ti=[(0, 3), (vac, 8), (vac + .24, -6)], be=[(0, 10), (30.86, 24), (T_SUB_a + .1, -14)], imp=[(vac, .10), (vac + .26, -.07)]), legs=lg, nuca=1 if nu else None, oR=O("movil", .9, 6, on=1, px=.7, py=0) if t < 30.80 else None)
# ================= FRASE 9: de vuelta y cargado =================
def f9_a(t, s):
    if t < T_V8_a: return
    ll = 32.98; y = golpe(t, V9_a + .30, 6, 22); bri = .5 + .5 * math.sin(t * 11)
    s.ch.append(suelto("lazo_a", "localizador", [-.02, 1.86, .52], round(3.8 * (1 + .05 * max(0, golpe(t, CAR_a, 6, 24))), 3), round(5 * golpe(t, CAR_a, 5, 20), 2), (0, 118), c=1, lazo=1, bat=1, luz=round(.9 * bri, 2) if t > CAR_a else 0))
    if t < 32.15: return
    K = [(32.1, 4.0, 2.3), (ll, 1.10, 1.32), (99, 1.06, 1.30)]; f, lg, w, k = va("je", t, K, 200, 120); L, R = bra(w, .44, .80); a = LO9_a - .02
    if lg is None and t > ll: u = ss(a, a + .16, t); v = hop(lin(CAR_a + .12, CAR_a + .42, t)); lg = dict(hip=[round(10 * u + 14 * v, 1), round(12 + 16 * u + 26 * ss(CAR_a + .1, CAR_a + .35, t), 1)], L=[round(-40 * u, 1), 0], R=[round(60 * u, 1), round(-90 * v, 1)], rotL=0, rotR=0, kneeOut=round(.2 + .3 * u, 2));
    jad = math.sin(t * 17) * (1 - ss(33.1, 33.4, t))
    pj(s, "je", "je4_a", f, dict(rap=1.3, c=[(0, "k_esfuerzo"), (ll - .05, "k_alivio"), (V9_a + .06, "k_duda"), (a, "k_susto"), (CAR_a - .02, "k_ido"), (F9_a - .12, "k_triste")], L=[(0, L), (ll, (-.40, .56)), (V9_a + .10, (-.46, .92)), (a, (-.56, 1.34)), (LO9_a + .34, anca([-.02 + .42, 1.96, .80])), (CAR_a + .14, (-.52, 1.22)), (CAR_a + .28, (-.40, .78)), (F9_a, (-.30, .62))], R=[(0, (.48, 1.16)), (ll, (.44, .86)), (V9_a + .1, (.50, 1.20)), (a, (.58, 1.34)), (CAR_a, (.50, 1.24)), (F9_a - .05, (.50, 1.02))],
        le=[(0, -8), (ll, 9 + 2 * jad), (V9_a + .06, 0), (a, 8), (LO9_a + .30, -6), (CAR_a + .1, 3), (F9_a - .1, 7)], lk=[(0, (-.7, 0)), (V9_a, (-.6, .2)), (V9_a + .12, (-.9, .7)), (LO9_a + .32, (-1, .6)), (CAR_a, (.8, .1)), (CAR_a + .28, (0, 0))], ti=[(0, -4), (ll, 6 + 3 * jad), (V9_a + .1, -7), (a, 9), (LO9_a + .3, -6), (CAR_a + .1, 6), (F9_a - .1, -8)], be=[(0, -10), (ll, 26 + 5 * jad), (V9_a + .1, 0), (a, -18), (CAR_a + .15, 16)], imp=[(ll, -.05), (a + .02, .09), (CAR_a + .12, -.07)]), legs=lg, oR=O("movil", .95, 6, on=1, **(dict(modo="bat") if t > CAR_a - .04 else {})))
# ================= EL CAJERO, LOS PALOTES Y LA LUZ =================
def mundo_a(t, s):
    pu = pue_a(t)
    if t < 6.4 and "cajero" in s.ex: pass
    elif visto(t, 21.06, 25.0): pass
    elif visto(t, T_P1_a, T_P2_a): s.ex["cajero"] = dict(en="camion") if t < 9.95 or t > 10.15 else 0
    elif visto(t, 28.80, T_VA8_a): s.ex["cajero"] = dict(en="camion", ry=-1.35)
    elif visto(t, T_VA8_a, T_PER_a + .04): s.ex["cajero"] = dict(en="garaje")
    elif visto(t, T_PER_a + .04, T_V8_a): s.ex["cajero"] = dict(en="camion", ry=-.75) if t > 30.9 else 0
    else: s.ex["cajero"] = dict(puerta=round(pu, 4), ry=round(.28 * min(1, pu / .8), 4) if 11.5 < t < 14.4 else 0, sq=round(.10 * (golpe(t, 13.98, 9, 26) + golpe(t, 18.46, 9, 26) + golpe(t, 28.48, 9, 26) + .8 * golpe(t, FAL_a + .18, 9, 26) + .8 * golpe(t, CAJ_a + .04, 9, 26)), 3))
    s.ex["palotes"] = round(kl(t, [(V3_a - .15, 0), (V3_a + .1, 1.2), (VUE_a + .25, 16), (VUE_a + .7, 17)]) + ss(T_CAE_a + .20, T_CAE_a + .40, t) + ss(V9_a + .02, V9_a + .24, t), 3)
    h = kl(t, [(V3_a - .22, 17.5), (V3_a + .02, 20.6), (VUE_a - .35, 28.6), (VUE_a + .02, 34.5), (VUE_a + .45, 41.5)])      # se hace de noche con los focos encendidos y vuelve a amanecer
    h += kl(t, [(24.95, 0), (25.75, 2.35), (F7_a + .05, 2.35), (F7_a + .75, 0)]); s.ex["hora"] = round(h % 24, 3)
    s.ex["solE"] = round(ss(29.0, 29.75, t) * (1 - ss(31.45, 32.0, t)), 3)
    if t < T_SW_a: s.ex["enf"] = 0
    if t < T_SW_a or visto(t, 23.0, 25.6): s.ex["hide"] = ["cajeroRojo"]
FA += [f1_ella_a, f2_gente_a, camion_a, f3_ella_a, jefe1_a, vig1_a, cosas6_a, vig2_a, f7_a, jefe2_a, vig3_a, garaje_a, jefe3_a, f9_a, mundo_a]
# ================= CÁMARA: una sola lista de llaves (sitio, giro, altura de la mirada, fov). El giro siempre crece: 0 = estadio, 90 = calle a la derecha, 180 = garaje, 270 = calle a la izquierda, 360 = estadio =================
def kY_a(t, p, l, fov): d = [l[i] - p[i] for i in range(3)]; return t, list(p) + [math.degrees(math.atan2(d[0], -d[2])), math.degrees(math.atan2(d[1], math.hypot(d[0], d[2]))), fov]
_d0 = D_a(0)
KC_a = [kY_a(0, [.35 - _d0[0], 1.45 - _d0[1], 16.15 - _d0[2]], [-1.80 - _d0[0], 1.60 - _d0[1], 11.15 - _d0[2]], 52),
    kY_a(1.30, (2.02, 1.34, 4.55), (.34, 1.42, .4), 52), kY_a(2.15, (1.42, 1.35, 3.55), (.52, 1.41, .5), 52), kY_a(2.95, (.04, 1.33, 2.00), (.0, 1.33, .4), 52), kY_a(3.25, (.06, 1.29, 2.08), (.0, 1.30, .4), 52),
    kY_a(3.80, (.80, 1.38, 4.45), (.76, 1.40, .4), 54), kY_a(4.30, (1.16, 1.42, 6.10), (1.04, 1.42, .4), 55), kY_a(5.60, (3.75, 1.44, 9.60), (-4.55, 2.70, 0), 62), kY_a(6.75, (.42, 1.40, 5.75), (.06, 1.40, .8), 56), kY_a(7.45, (.34, 1.38, 5.45), (.04, 1.42, .8), 55),
    kY_a(8.50, (.52, 1.00, 7.75), (.44, 1.44, .5), 60), kY_a(9.55, (.66, .99, 7.45), (.56, 1.48, .5), 60), kY_a(10.45, (.84, 1.00, 7.00), (.52, 1.44, .5), 60), kY_a(11.30, (1.05, 1.02, 7.20), (.50, 1.44, .5), 60), kY_a(12.45, (3.02, 1.56, 2.42), (-.86, .86, .94), 60), kY_a(13.65, (2.36, 1.44, 2.20), (-.86, .74, .98), 58),
    kY_a(14.15, (1.62, 1.46, 3.30), (-.72, 1.42, .95), 58), kY_a(14.85, (-.05, 1.38, 5.60), (-.38, 1.48, .9), 57), kY_a(15.80, (.24, 1.34, 6.55), (-.02, 1.52, .9), 57), kY_a(17.3, (-.04, 1.38, 6.10), (-.03, 1.50, .95), 57), kY_a(19.1, (-.02, 1.43, 5.85), (-.04, 1.50, 1.0), 58), kY_a(20.35, (.72, 1.46, 5.10), (.62, 1.52, 1.2), 56),
    kY_a(21.60, (1.35, 1.44, 7.10), (1.20, 1.42, 2.4), 58), kY_a(22.45, (1.60, 1.42, 6.95), (1.38, 1.40, 2.6), 57), kY_a(23.50, (9.10, 1.48, 11.30), (4.90, 1.72, 5.2), 59), kY_a(24.02, (9.00, 1.46, 11.60), (4.80, 1.80, 5.2), 59), kY_a(24.70, (7.02, 1.27, 13.20), (7.00, 1.93, 5), 59),
    kY_a(25.58, (2.60, 1.32, 9.35), (2.16, 1.95, 3.3), 58), kY_a(26.75, (2.46, 1.34, 9.05), (2.15, 2.22, 3.3), 58), kY_a(27.75, (.92, 1.44, 5.05), (.48, 1.18, .9), 55), kY_a(28.36, (.98, 1.42, 4.95), (.56, 1.24, .9), 55),
    kY_a(28.98, (1.9, 1.55, 7.3), (12, 1.25, 6.3), 58), kY_a(29.40, (14.0, 1.60, 7.9), (24, 1.3, 9.2), 57), kY_a(29.84, (26.8, 1.38, 11.6), (27.27, 1.25, 18), 49), kY_a(30.10, (26.96, 1.36, 11.80), (27.32, 1.25, 18), 48),
    kY_a(30.70, (26.55, 1.36, 6.0), (26.42, 1.26, 12.8), 42), kY_a(31.32, (26.4, 1.38, 5.4), (26.40, 1.28, 12.8), 43), kY_a(31.70, (21.5, 1.60, 7.2), (10, 1.3, 7.2), 58), kY_a(32.05, (7.4, 1.60, 7.2), (-4, 1.35, 3.0), 58), kY_a(32.50, (.90, 1.50, 5.95), (.60, 1.50, .8), 54), kY_a(33.10, (.72, 1.50, 5.70), (.54, 1.51, .8), 53), kY_a(T_C1, (.68, 1.52, 5.30), (.65, 1.55, .8), 52)]
for _k in KC_a:
    if _k[0] > 30 and _k[1][3] < 90: _k[1][3] += 360      # siempre hacia el mismo lado
def vista_a(t):
    k = kl(t, KC_a); y, q = rad(k[3]), rad(k[4]); p = k[:3]
    if t < T_SW_a: d = D_a(t); p = [p[i] + d[i] for i in range(3)]
    return p + [p[0] + math.sin(y) * math.cos(q) * 5, p[1] + math.sin(q) * 5, p[2] - math.cos(y) * math.cos(q) * 5] + [k[5], 0]
PLA += [(0, 0, vista_a, {})]
