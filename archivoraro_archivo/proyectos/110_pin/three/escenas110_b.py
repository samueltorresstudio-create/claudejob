# escenas110_b.py — (lo carga escenas110.py) PARTE B, frases 6 a 10, de T_AB (19,00) a T_BC (37,00). UN solo viaje de cámara, sin cortes. Todo nombre propio acaba en _b.
# Recorrido: trono del rico → jardín (piscina, barbacoa, banda) → el pintor y el vecino → la acera (la tarjeta y la langosta) → al otro lado de la calle (camión, champán) → fuegos.
# PARA LA PARTE C: el cielo sigue vivo después de T_BC con fuegos_b(t) (hasta T_BC + 2,5 s); basta s.ex["fuegos"] = fuegos_b(t) + los tuyos. En T_BC quedan: ri, v12, v11, v16, v06 (posiciones de G7).
# (con los niños n01 y n02 en la acera, x 1,72 y −1,18, z 21,4, de espaldas; siguen vivos con ninos_b(t, s) hasta que se vuelvan hacia él: llámala desde C)
# ================= MOMENTOS =================
JAR_b, PIS_b, BAR_b, HAS_b, BAN_b, F6_b = tw(6, "jardín"), tw(6, "piscina"), tw(6, "barbacoa"), tw(6, "hasta"), tw(6, "banda"), ult(6)
Q7_b, TI_b, IMP_b, FI_b, NAD_b, FN_b, PT_b, TON_b, F7_b = ini(7), tw(7, "ti"), tw(7, "importa"), tw(7, "importa", 0, True), tw(7, "para"), tw(7, "nada", 0, True), tw(7, "paga"), tw(7, "tonto"), ult(7)
Q8_b, RIC_b, COG_b, TAR_b, PID_b, LAN_b, TOD_b, F8_b = ini(8), tw(8, "rico"), tw(8, "coge"), tw(8, "tarjeta"), tw(8, "pide"), tw(8, "langosta"), tw(8, "todos"), ult(8)
Q9_b, SIG_b, CAM_T_b, CHA_b, F9_b = ini(9), tw(9, "siguiente"), tw(9, "camión"), tw(9, "champán"), ult(9)
Q10_b, CAS_b, FUE_b, ART_b, RI0_b, RI1_b, PAG_b, TO2_b = ini(10), tw(10, "castillo"), tw(10, "fuegos"), tw(10, "artificiales"), RISAS[1][0], RISAS[1][1], tw(10, "paga"), tw(10, "tonto")
T_PIS_b = PIS_b - .02      # la piscina se hincha
T_BARB_b = BAR_b + .10     # la barbacoa toca el suelo
T_SAL_b = HAS_b + .06      # la banda despega desde detrás del sofá
T_TRAY_b = PID_b - .06     # el rico agarra la bandeja del mayordomo
T_POP_b = LAN_b + .02      # salta la campana y sale la langosta
T_LID_b = T_POP_b + .62    # la campana cae en la cabeza del mayordomo
T_LAZ_b = TOD_b + .14      # lanza la langosta a los vecinos
T_CAT_b = T_LAZ_b + .62    # la cazan
T_FRE_b = CAM_T_b + .24    # el camión clava los frenos
T_TAP_b = CHA_b + .04      # salta el tapón
T_IDO_b = F9_b + .10       # el camión arranca y se va
T_SUST_b = CHA_b + .30     # detrás del camión se vacía el jardín
sy_b = lambda z: -.13 * ss(13.85, 14.25, z) * (1 - ss(20.72, 21.05, z))      # la calzada, con el bordillo repartido
P_b = lambda x, z, y=0: [round(x, 4), round(sy_b(z) + y, 4), round(z, 4)]
def va_b(who, t, K, A=170, B=105): f, lg, w, k = va(who, t, K, A, B); return P_b(*f), lg, w, k
def salto_b(t, a, b, h, y0=0, y1=0): u = lin(a, b, t); return y0 + (y1 - y0) * u + 4 * h * u * (1 - u)
def alt_b(a, b, d, A, B, m=.03): n = max(1, int((b - a) / d)); return [(a + (b - a) * j / n, tuple(v + m * N(j * 1.7 + a, i + 1) for i, v in enumerate((A, B)[j % 2]))) for j in range(n)]      # va y viene con distinta fuerza cada vez
aire_b = lambda u, a=-60, b=60, h=0: dict(hip=[0, h], L=[a, round(-150 * u, 1)], R=[b, round(-90 * u, 1)], rotL=round(26 * u, 1), rotR=round(-18 * u, 1), kneeOut=.5)
# ================= CÁMARA =================
KC_b = [(T_AB, VISTA_AB), (19.60, V8((9.8, 2.5, 15.4), (4.4, 1.6, 6.8), 51)), (19.92, V8((3.3, 2.75, 13.2), (-.6, 1.5, 6.6), 55)), (PIS_b - .04, V8((-.75, 2.75, 12.95), (-2.2, 1.30, 6.6), 57)), (PIS_b + .52, V8((-1.55, 2.55, 12.75), (-2.5, 1.35, 6.6), 56)), (BAR_b + .14, V8((1.55, 2.5, 12.95), (2.25, 1.75, 7.0), 57)), (HAS_b, V8((1.95, 2.4, 12.8), (1.95, 1.65, 6.6), 56)),
    (BAN_b + .02, V8((.25, 2.25, 12.95), (-.05, 1.60, 5.5), 55)), (Q7_b, V8((-.30, 1.96, 13.05), (-.20, 1.66, 8.0), 56)), (NAD_b, V8((-.22, 1.88, 12.92), (-.20, 1.63, 8.0), 55)), (F7_b - .1, V8((-.42, 1.80, 12.45), (-.40, 1.62, 8.0), 52)), (Q8_b + .06, V8((.7, 2.32, 14.1), (.6, 1.75, 9.5), 54)),
    (COG_b, V8((1.45, 2.05, 18.0), (1.05, 1.9, 9.0), 52)), (T_TRAY_b + .2, V8((.85, 1.92, 19.1), (.6, 2.3, 8.5), 52)), (TOD_b + .1, V8((.45, 1.95, 19.8), (.45, 2.72, 8.0), 52)), (CAM_T_b - .12, V8((.24, 2.10, 28.7), (.22, 3.20, 14.0), 57)), (F9_b + .05, V8((.32, 2.15, 29.0), (.32, 3.40, 14.0), 57)),
    (CAS_b + .35, V8((.25, 1.62, 27.5), (.28, 4.75, 10.0), 62)), (RI0_b - .10, V8((.38, 1.46, 25.75), (.40, 4.05, 10.0), 61)), (PAG_b + .42, V8((.42, 1.54, 25.35), (.40, 4.05, 9.6), 61)), (T_BC, VISTA_BC)]
def vista_b(t): return kl(t, KC_b)
PLB = [(T_AB, 0, vista_b, {})]
# ================= HORA, LUZ Y MUNDO =================
def hora_b(t): return kl(t, [(T_AB, 12.5), (F8_b + .10, 12.5), (SIG_b - .05, 23.0), (SIG_b + .42, 36.2), (F9_b + .15, 36.6), (CAS_b + .15, 45.4), (FUE_b, 46.0), (99, 46.0)])
nor_b = lambda t: ss(Q10_b + .1, CAS_b + .2, t)      # 0 = de día · 1 = noche de fuegos
PORCHE_b = 21.0      # el porche y la reja vuelven cuando ya no están en cuadro
def camion_b():      # recorrido entero: entra lanzado, cruza la cola, frena; luego se endereza y se va. → {fotograma: (x, z, giro, cabeceo)}
    o = {}; x = z = None; h = 0.
    for i in range(int((CAM_T_b - .6) * FPS), int((T_BC + .1) * FPS)):
        t = i / FPS
        if t < T_IDO_b: x = kl(t, [(CAM_T_b - .45, 17.5), (CAM_T_b + .02, 3.4), (T_FRE_b, .10), (T_FRE_b + .14, -.10), (99, -.10)]); z = 16.2 + 1.0 * ss(CAM_T_b - .15, T_FRE_b, t); h = kl(t, [(CAM_T_b - .16, 0), (T_FRE_b - .02, .97), (T_FRE_b + .22, .86), (99, .86)]); ca = -.050 * golpe(t, T_FRE_b - .02, 4.2, 15) - .035 * ss(CAM_T_b - .1, T_FRE_b - .04, t) * (1 - ss(T_FRE_b - .04, T_FRE_b + .1, t))
        else: v = 17 * ss(T_IDO_b, T_IDO_b + .85, t) ** 1.2; h = .86 * (1 - ss(T_IDO_b + .10, T_IDO_b + .85, t)); x -= math.cos(h) * v / FPS; z += math.sin(h) * v / FPS; ca = .022 * hop(lin(T_IDO_b, T_IDO_b + .5, t))
        o[i] = (x, z, h, ca)
    return o
TRU_b = camion_b()
def pt_tru_b(k, a, b): x, z, h, _ = k; r = pi + h; return x + a * math.cos(r) + b * math.sin(r), z - a * math.sin(r) + b * math.cos(r)      # punto del camión: a = a lo largo (morro +), b = a lo ancho
FU_b = [(FUE_b, .62, (1.0, 41, -44), 17, "#ffb020", "#fff6c8", "palma", 5), (FUE_b + .34, .40, (-13, 35, -42), 12.5, "#ff3f7f", "#ffe0f0", "bola", 3), (ART_b + .22, .42, (14.5, 33, -42), 12, "#38c8ff", "#e8fbff", "bola", 8), (ART_b + .58, .40, (-3.5, 47, -46), 11, "#b56bff", "#f4e6ff", "aro", 2), (RI0_b - .02, .42, (-15, 27, -40), 9, "#5dff8a", "#f0ffe0", "palma", 6), (RI0_b + .34, .40, (11, 44, -44), 13, "#ff7a30", "#fff0c0", "bola", 4),
    (PAG_b + .02, .45, (-7, 40, -42), 15, "#ff3f7f", "#ffe0f0", "bola", 9), (PAG_b + .28, .40, (15, 30, -42), 11.5, "#38c8ff", "#e8fbff", "palma", 7), (TO2_b + .02, .45, (3, 46, -46), 17, "#ffb020", "#fff6c8", "sauce", 1), (TO2_b + .24, .40, (-16.5, 33, -42), 11, "#5dff8a", "#f0ffe0", "bola", 10), (T_BC - .16, .42, (13.5, 38, -42), 12.5, "#b56bff", "#f4e6ff", "bola", 11), (T_BC + .22, .42, (-10, 42, -42), 13, "#ff3f7f", "#ffe0f0", "palma", 12), (T_BC + .70, .42, (4, 40, -44), 14, "#38c8ff", "#e8fbff", "bola", 13)]      # (estalla, tarda en subir, centro, radio, colores, tipo, semilla)
def fuegos_b(t):
    o = []
    for tb, su, p, r, c, c2, k, sd in FU_b:
        if tb - su <= t < tb + 1.75: o.append(dict(p=list(p), r=r, u=round(.18 * (t - tb + su) / su if t < tb else .181 + .819 * (t - tb) / 1.75, 4), c=c, c2=c2, k=k, s=sd, d=[round(p[0] * .55, 2), 0, -14]))
    return o
def mundo_b(t, s):
    e = s.ex; e["hora"] = round(hora_b(t), 3); e["sinCordel"] = 0; n = nor_b(t); e["hideS"] = 1
    e["hide"] = ["enf"] + (["porche", "reja", "farolas"] if t < PORCHE_b else [])
    e["fiesta"] = fiesta_b(t); e["trono"] = dict(p=[13.2, 0, 8.0], ry=.60)
    if t < COG_b + .03: e["tarjeta"] = dict(s=.80, r=[round(.05 * N(t * 2.1, 3), 3), 0, round(.05 * N(t * 2.6, 1), 3)])
    else: e["tarjeta"] = None
    if n > 0: e["nubes"] = round(1 - .6 * n, 3); e["luna"] = [.9, .4, .9, 1]; D = math.dist(CAM[:3], CAM[3:6]); e["foco"] = [round(max(17, D * 1.45), 2), round(max(90, D * 5.5), 2), round(4.6 * (1 - n) + .01, 3)]
    k = TRU_b.get(s.i)
    if k and CAM_T_b - .45 < t < T_IDO_b + 2.2 and k[0] > -30: e["camion"] = dict(p=[round(k[0], 3), -.13, round(k[1], 3)], ry=round(pi + k[2], 4), cab=round(k[3], 4), rueda=round(-k[0] / .5, 2) if t < CAM_T_b or t > T_IDO_b else round(-TRU_b[int(CAM_T_b * FPS)][0] / .5, 2)); e.setdefault("rot", {})["camion"] = [0, round(pi + k[2], 4), round(k[3], 4)]
    if t > FUE_b - .7: e["fuegos"] = fuegos_b(t)
    # humo de goma: las ruedas de atrás barren la calzada
    for j in range(7):
        a = CAM_T_b - .02 + .055 * j; q = TRU_b.get(int(a * FPS))
        if q:
            for b in (-1, 1): x, z = pt_tru_b(q, -2.35, b); polvo(s, a, [x, -.10, z], .75 + .08 * j, 5, 31 + j + b, .85, "#e6e2ea", .55)
    for j in range(4):      # y al arrancar
        a = T_IDO_b + .05 + .10 * j; q = TRU_b.get(int(a * FPS)); x, z = pt_tru_b(q, -2.35, 1); polvo(s, a, [x, -.10, z], .6, 5, 61 + j, .7, "#cfcbe0", .4)
    sacude(s, T_BARB_b, 2, 9, .35); sacude(s, T_FRE_b, 7, 6, .4)
    for tb, *_ in FU_b:
        if tb < T_BC and _[2] > 14: sacude(s, tb, 3, 5, .3)
FB.append(mundo_b)
# ================= LA FIESTA: cada cosa, al nombrarla =================
def fiesta_b(t):      # piscina: 0…1 se hincha · barbacoa: cae del cielo, toca el suelo en .7 y bota (escenario110.js)
    return dict(pisc=round(lin(T_PIS_b, T_PIS_b + .42, t), 4), barb=round(.7 * lin(T_BARB_b - .44, T_BARB_b, t) + .3 * lin(T_BARB_b, T_BARB_b + .75, t), 4), sofa=1, luces=round(lin(JAR_b, JAR_b + .55, t), 4))
def efectos_b(t, s):
    for a, x in ((T_CH1_b, -3.25), (T_CH2_b, -2.15)):      # dos zambombazos en el agua: corona de gotas que sube y cae dentro
        y = t - a
        if 0 <= y < .95: s.fx.append(dict(t="agua", col="#a9e4f4", tin="#2f7f9c", b=[[round(x + math.cos(j * 2.4) * (.62 + (.5 + 1.0 * H(j, 3)) * y), 3), round(max(.42, .50 + (2.6 + 2.6 * H(j, 4)) * y - 4.9 * y * y), 3), round(7.0 + .5 * math.sin(j * 2.4) * (.3 + y), 3), round((.020 + .026 * H(j, 5)) * min(1, (.95 - y) / .2), 4), round(math.cos(j * 2.4), 2), round(3.5 - 9.8 * y, 2)] for j in range(34)]))
    b = T_BARB_b; polvo(s, b, [2.9, 0, 7.5], .8, 9, 3, .7, "#dfe6c0", .6); vuelan(s, b, [2.9, 1.05, 7.2], (0, 3.4, 1.0), 9, 7, .55, 2.0, .8, 10, 0, "chispa")
    y = t - b      # la llamarada del golpe y, después, las brasas
    if 0 <= y < 26:
        k = .75 * math.exp(-y * 4) + .16 + .06 * N(t * 9, 3)
        if t < T_SUST_b: 
            for j in range(3): s.ob.append(dict(k="brillo", p=r3([2.9 + .16 * (j - 1) + .05 * N(t * 7, j), 1.12 + .30 * k * (1 + .5 * (j == 1)), 7.25]), s=round(.45 + .8 * k, 3), o=round(min(.7, .20 + .5 * k), 3), c=("#ff7a1a", "#ffc23a", "#ff5a10")[j]))
            for j in range(2): u = (y * .7 + j * .5) % 1; s.ob.append(dict(k="humo", p=r3([2.9 + .25 * u * (1 + j), 1.3 + 1.5 * u, 7.0]), s=round(.35 + .9 * u, 3), o=round(.32 * min(1, u * 5) * (1 - u), 3)))
    # la hamburguesa que voltea el del delantal
    for a in (BAR_b + .62, Q7_b + .5, IMP_b + .5):
        u = lin(a, a + .55, t)
        if 0 < u < 1: s.ob.append(dict(k="terronC", p=r3([2.62 + .1 * u, 1.12 + 4 * .75 * u * (1 - u), 7.35]), s=1.7, r=[round(u * 12.5, 2), .3, 0]))
FB.append(efectos_b)
# ================= LOS DE LA PISCINA: vienen corriendo, saltan… y la piscina aparece debajo =================
T_CH1_b, T_CH2_b = PIS_b + .26, PIS_b + .44
def bano_b(t, s, who, K, t0, tl, X, Z, sd, HL, HR, c):
    if t > T_SUST_b: return
    f, lg, w, k = va_b(who, t, K, 230, 130); L, R = bra(w, .30, 1.0); en = t >= tl; ag = None
    if visto(t, t0, tl): u = lin(t0, tl, t); f = [lerp(K[-1][1], X, u), salto_b(t, t0, tl, 1.35, 0, -.55), lerp(K[-1][2], Z, u)]; lg = aire_b(hop(u) * .6 + .4 * ss(0, .3, u), -110, 110, 60); ag = .50 if u > .86 else None
    if en: y = -.36 - .22 * math.exp(-(t - tl) * 5) * math.cos((t - tl) * 11) + .035 * N(t * 2.3, sd); f = [X + .10 * N(t * .9, sd + 2), y, Z + .05 * N(t * 1.1, sd)]; lg = dict(hip=[0, 30], L=[-30, 0], R=[30, 0], rotL=0, rotR=0, kneeOut=.4); ag = .50
    up = visto(t, t0 - .02, tl + .12)
    pj(s, who, who, f, dict(rap=1.15, c=[(0, c), (tl - .04, "k_sorpresa"), (tl + .24, "k_carcajada"), (Q7_b, "k_contento"), (T_POP_b, "k_sorpresa"), (T_POP_b + .5, "k_carcajada")], L=[(0, L), (t0 - .03, (-.62, 1.86)), (tl + .06, (-.72, 1.30))] + HL, R=[(0, R), (t0 - .03, (.62, 1.90)), (tl + .06, (.72, 1.26))] + HR,
        le=[(0, 8 if K[-1][1] > K[0][1] else -8), (t0, -5), (tl, 6), (tl + .4, -4), (BAR_b, 6), (BAN_b, -6), (Q7_b, 4), (NAD_b, -5), (T_POP_b, 6)], ti=[(0, 5), (t0, -8), (tl, 9), (tl + .4, -7), (BAR_b, 8), (BAN_b, -8), (IMP_b, 7), (FN_b, -7), (LAN_b, 6)], lk=[(0, (.3, -.4)), (t0, (0, .6)), (tl + .2, (0, 0)), (BAR_b - .05, (.9, .5)), (BAR_b + .4, (.7, 0)), (BAN_b, (.8, 0)), (Q7_b, (.1, 0)), (RIC_b, (.8, -.2))], imp=[(tl, -.14), (tl + .5, .05), (BAN_b, .04)]),
        legs=lg, air=max(0, f[1]) if up and not en else 0, agua=ag, hondo=None, oL=NADA, oR=NADA)
def piscina_b(t, s):
    ch = lambda a, l: [(a, (l * .80, 1.05)), (a + .16, (l * .46, 1.62)), (a + .5, (l * .74, 1.14))]
    bano_b(t, s, "v13", [(19.35, -5.9, 3.4), (T_CH1_b - .56, -4.35, 4.4)], T_CH1_b - .56, T_CH1_b, -3.35, 7.05, 3, ch(T_CH1_b + .45, -1) + [(BAN_b, (-.62, 1.70)), (Q7_b + .4, (-.80, 1.10))] + alt_b(NAD_b, 32, .62, (-.82, 1.05), (-.58, 1.40)), ch(T_CH1_b + .62, 1) + [(BAN_b + .1, (.62, 1.72)), (TI_b, (.78, 1.12))] + alt_b(NAD_b + .3, 32, .71, (.60, 1.44), (.80, 1.06)), "k_carcajada")
    bano_b(t, s, "v02", [(19.45, .3, 3.9), (T_CH2_b - .56, -1.15, 4.75)], T_CH2_b - .56, T_CH2_b, -2.10, 7.15, 8, ch(T_CH2_b + .30, -1) + [(BAN_b + .1, (-.40, 1.74))] + alt_b(Q7_b, 32, .66, (-.52, 1.30), (-.74, 1.08)), ch(T_CH2_b + .52, 1) + [(BAN_b + .2, (.44, 1.70))] + alt_b(Q7_b + .2, 32, .58, (.76, 1.06), (.50, 1.36)), "k_carcajada")
FB.append(piscina_b)
# ================= LOS DE LA BARBACOA: esperan mirando al cielo y les cae encendida =================
def parrilla_b(t, s):
    if t > T_SUST_b: return
    b = T_BARB_b; x1 = 2.02 - .22 * ss(b - .10, b + .08, t) + .20 * ss(b + .5, b + .8, t); hop1 = .20 * hop(lin(b, b + .24, t))
    f, lg, w, k = va_b("v01", t, [(19, 2.02, 6.85), (99, 2.02, 6.85)]); f = [x1, hop1, 6.85]
    pj(s, "v01", "v01", f, dict(rap=1.1, c=[(0, "k_contento"), (b - .30, "k_sorpresa"), (b + .40, "k_carcajada"), (Q7_b, "k_orgullo"), (T_POP_b, "k_sorpresa"), (T_POP_b + .5, "k_carcajada")],
        L=[(0, (-.50, .92)), (20.6, (-.62, 1.30)), (b - .34, (-.66, 1.62)), (b, (-.70, 1.80)), (b + .45, (-.52, 1.0)), (BAN_b, (-.60, 1.34)), (Q7_b, (-.50, .92)), (IMP_b + .4, (-.60, 1.22)), (LAN_b, (-.66, 1.74)), (T_CAT_b, (-.52, 1.1))], R=[(0, (.52, 1.22)), (20.6, (.62, 1.62)), (b - .30, (.60, 1.74)), (b, (.74, 1.62)), (b + .44, (.66, 1.02)), (BAR_b + .60, (.64, 1.46)), (BAR_b + .80, (.62, 1.16)), (BAR_b + 1.16, (.66, 1.0)), (BAN_b, (.62, 1.52)), (Q7_b + .2, (.66, .98)), (Q7_b + .5, (.64, 1.44)), (IMP_b, (.64, 1.10)), (IMP_b + .30, (.66, .98)), (IMP_b + .50, (.62, 1.48)), (FN_b, (.62, 1.12)), (LAN_b, (.62, 1.70))],
        le=[(0, 3), (b - .34, -6), (b, -11), (b + .42, 7), (BAN_b, -5), (Q7_b, 6), (IMP_b + .5, -4), (LAN_b, 5)], ti=[(0, -5), (20.7, 7), (b, -10), (b + .5, 6), (BAN_b, -8), (Q7_b + .4, 7), (NAD_b, -5), (LAN_b, 8)], lk=[(0, (.2, 0)), (20.62, (.4, .9)), (b - .05, (.7, .4)), (b + .1, (.8, -.4)), (BAN_b - .2, (-.7, 0)), (Q7_b, (.6, -.5)), (LAN_b, (-.6, .3))], imp=[(b, .10), (b + .26, -.10), (BAR_b + .62, .05), (Q7_b + .52, .04)]), legs=aire_b(hop1 / .2 * .5) if hop1 > .01 else None, air=hop1)
    h2 = .26 * hop(lin(b + .03, b + .31, t))
    pj(s, "v15", "v15", [3.82, h2, 6.75], dict(rap=1.05, c=[(0, "k_orgullo"), (b - .24, "k_sorpresa"), (b + .55, "k_contento"), (T_POP_b, "k_carcajada")], L=[(0, (-.40, .84)), (b - .3, (-.52, 1.40)), (b, (-.64, 1.70)), (b + .5, (-.50, 1.02)), (BAN_b + .1, (-.46, 1.5)), (Q7_b, (-.42, .90)), (IMP_b, (-.56, 1.30)), (FN_b, (-.44, .92)), (Q8_b + .45, (-.62, 1.40)), (COG_b + .25, (-.46, 1.02)), (LAN_b, (-.60, 1.62))], R=[(0, (.42, 1.12)), (b, (.62, 1.66)), (b + .55, (.44, 1.20)), (BAN_b, (.52, 1.56)), (Q7_b + .3, (.44, 1.16)), (LAN_b + .1, (.56, 1.66))], le=[(0, -4), (b, 10), (b + .5, -6), (BAN_b, 5), (Q7_b, -4), (NAD_b, 5), (Q8_b + .45, -6), (TAR_b, 4)], ti=[(0, 5), (b, 9), (b + .5, -6), (BAN_b, 7), (Q7_b, -5), (LAN_b, 7)], lk=[(0, (-.4, 0)), (20.7, (-.5, .9)), (b + .1, (-.8, -.4)), (BAN_b, (-.8, 0)), (Q7_b, (-.6, -.3)), (LAN_b, (-.8, .2))], imp=[(b + .03, .09), (b + .32, -.09)]), legs=aire_b(h2 / .26 * .5) if h2 > .01 else None, air=h2)
FB.append(parrilla_b)
# ================= LA BANDA: asoman detrás del sofá, lo saltan y caen tocando =================
BAN3_b = [("v21", -1.62, .02), ("v22", -.12, -.04), ("v23", 1.36, .10)]
PUL_b = .335      # pulso de la banda
def banda_b(t, s):
    if t > T_SUST_b or t < 20.0: return
    for j, (w, x, d) in enumerate(BAN3_b):
        a = T_SAL_b + d - .02; b = a + .53; u = lin(a, b, t); x0 = (-1.0, -.05, .95)[j]; pr_ = ss(a - .16, a - .02, t) * (1 - u)
        f = [lerp(x0, x, u), salto_b(t, a, b, 1.75, -1.02 + .44 * ss(T_BARB_b + .12 + .09 * j, T_BARB_b + .40 + .09 * j, t) - .20 * pr_ * (u == 0), 0), lerp(2.05, 4.95 + (.15 if j == 1 else 0), u)]; n = max(0, int((t - b) / PUL_b)); en = t >= b
        bo = .07 * hop(((t - b) / PUL_b) % 1) * (1 if n % 4 != 3 else .3) if en else 0      # marcan el paso con las rodillas
        lg = aire_b(ss(0, .15, u) * (1 - ss(.85, 1, u)), -120, 120, 40) if 0 < u < 1 else dict(hip=[round(26 * N(n * 1.9, j), 1), round(16 + 34 * (bo / .07), 1)], L=[-20, 0], R=[20, 0], rotL=-4, rotR=4, kneeOut=.4) if en else ago(120)
        im = [(b, -.13)] + [(b + .5 + PUL_b * q * 2, .025 * (1 + .5 * N(q, j))) for q in range(12)]
        g = lambda q: b + .06 + PUL_b * q
        if w == "v21": K = dict(L=[(0, (-.22, 1.30)), (b, (-.10, 1.40))] + [(g(q), (-.10 + .03 * N(q, 1), (1.36, 1.50, 1.40, 1.58)[q % 4])) for q in range(1, 28)], R=[(0, (.36, 1.30)), (b, (.24, 1.38))] + [(g(q), (.24 + .03 * N(q, 2), (1.34, 1.48, 1.38, 1.56)[q % 4])) for q in range(1, 28)], be=[(0, 0), (b, -16)] + [(g(q), (-26, 8, -14, 14)[q % 4]) for q in range(1, 28)], c=[(0, "k_sorpresa"), (b, "k_esfuerzo")])
        elif w == "v22": K = dict(L=[(0, (-.54, 1.1))] + [(g(q), (-.52, 1.02 + .10 * (q % 2))) for q in range(0, 28)], R=[(0, (.64, 1.6)), (a, (.74, 1.9))] + [q2 for q in range(0, 28) for q2 in ((g(q) - .04, (.40, .96)), (g(q) + .13, (.70 + .04 * N(q, 3), 1.34 + .20 * (q % 3 == 1))))], be=[(0, 0)] + [(g(q), 7 * (-1) ** q) for q in range(28)], c=[(0, "k_sorpresa"), (b, "k_carcajada")])
        else: K = dict(L=[(0, (-.36, 1.24)), (b, (-.30, 1.18))] + [(g(q), (-.30 - .05 * (q % 3), 1.18 + .05 * (q % 2))) for q in range(1, 28, 2)], R=[(0, (.30, .92))] + [(b + PUL_b / 2 * q, (.20 + .03 * N(q, 2), (.98, .76)[q % 2])) for q in range(0, 56)], be=[(0, 0)] + [(g(q), (12, -10, 16, -6)[q % 4]) for q in range(28)], c=[(0, "k_sorpresa"), (b, "k_carcajada")])
        pj(s, w, w, f, dict(K, rap=1.25, le=[(0, 0), (a, -7 + 5 * j), (b, 5 - 3 * j)] + [(g(q), (5, -4, 7, -6)[(q + j) % 4]) for q in range(1, 28, 2)], ti=[(0, 5), (a, -8), (b, 8)] + [(g(q), (-7, 6, -4, 8)[(q + j) % 4]) for q in range(1, 28, 2)], lk=[(0, (0, .1)), (b, (0, 0)), (Q7_b, (.3 - .3 * j, 0)), (RIC_b, (.5, 0)), (LAN_b, (.3, .4))], imp=im), legs=lg, air=max(0, f[1]) if 0 < u < 1 else 0)
        polvo(s, b, [f[0], 0, 5.2], .42, 6, 40 + j, .55, "#dfe6c0", .5)
FB.append(banda_b)
# ================= VECINOS DEL FONDO =================
def fondo_b(t, s):
    if t > T_SUST_b: return
    G = [("v18", -2.9, 2.5, .3), ("v24", -3.9, 3.1, .9), ("v12", 2.55, 2.1, .1), ("v14", 3.7, 2.4, .6)]; o = []
    for i, (w, x, z, q) in enumerate(G):
        if i > 1: x = kl(t, [(T_AB + .02 + .2 * (i - 2), -6.6), (20.45 + .15 * i, x), (99, x)])      # estos dos llegan corriendo por delante de la fachada
        o.append((w, x, z, dict(modo="anda" if i > 1 and t < 20.40 + .15 * i else "anima" if t > BAN_b - .1 or i % 2 == 0 else "cola", t=round(t * (1.6 if i > 1 and t < 20.40 + .15 * i else .62 + .07 * i) + q, 3))))
    for w, x, z, k in o: gente(s, "fon_b_" + w, [round(x, 3), 0, z], [(w, 0, 0, k)], t)      # cada uno en su sitio: en un solo grupo plantado en la pared se les borraba la cabeza
FB.append(fondo_b)
# ================= EL PINTOR Y EL VECINO DE LA BOCA LLENA =================
KPI_b = [(HAS_b + .25, -3.3, 9.35), (Q7_b - .10, -.74, 8.95), (Q8_b - .12, -.74, 8.95), (RIC_b + .25, -1.12, 9.25), (99, -1.12, 9.25)]
KV5_b = [(HAS_b + .20, 4.3, 8.95), (Q7_b - .02, .52, 8.80), (Q8_b - .05, .52, 8.80), (RIC_b + .35, 1.92, 9.25), (T_CAT_b - .30, 1.92, 9.25), (T_CAT_b - .02, 2.12, 9.15), (99, 2.12, 9.15)]
def pintor_b(t, s):
    if t < HAS_b + .20 or t > T_SUST_b: return
    f, lg, w, k = va_b("pi", t, KPI_b, 150, 90); L, R = bra(w, .34, .95); pa = visto(t, Q7_b - .20, Q8_b - .10); sip = NAD_b - .52
    if lg is None and pa: lg = dict(hip=[round(-26 + 10 * N(t * 1.3, 2), 1), round(16 + 5 * N(t * 1.9, 5), 1)], L=[-40, 0], R=[50, 0], rotL=-6, rotR=10, kneeOut=.3)
    pj(s, "pi", "pi", f, dict(rap=.95, c=[(0, "k_deadpan"), (sip - .05, "k_orgullo"), (NAD_b - .06, "k_deadpan"), (TON_b + .22, "k_pillo"), (Q8_b + .5, "k_deadpan"), (T_POP_b + .2, "k_pillo")],
        L=[(0, (-.50, .98)), (Q7_b - .28, (-.52, .84)), (Q7_b - .10, (-.52, .80)), (Q8_b - .05, (-.50, .98)), (RIC_b + .3, (-.52, .82))], R=[(0, (.36, 1.20)), (Q7_b, (.36, 1.12)), (TI_b, (.40, 1.20)), (sip - .06, (.12, 1.36)), (sip + .34, (.14, 1.34)), (NAD_b - .08, (.38, 1.14)), (NAD_b + .30, (.50, 1.04)), (FN_b, (.38, 1.16)), (PT_b, (.44, 1.24)), (TON_b, (.50, 1.36)), (F7_b, (.38, 1.18)), (COG_b + .30, (.14, 1.36)), (TAR_b + .30, (.42, 1.14)), (LAN_b + .1, (.42, 1.46)), (TOD_b - .5, (.36, 1.16)), (TOD_b - .1, (.46, 1.40)), (T_CAT_b, (.40, 1.2))],
        le=[(0, 5), (Q7_b - .15, -5), (sip, -8), (NAD_b, -3), (NAD_b + .3, -6), (PT_b, 2), (TON_b, 6), (Q8_b, -5), (RIC_b + .3, 3), (COG_b + .30, -7), (TAR_b + .30, 4), (LAN_b, -5), (TOD_b - .4, 4)], ti=[(0, 4), (Q7_b, -3), (TI_b + .2, 4), (sip, -7), (NAD_b, 3), (NAD_b + .25, -5), (PT_b, 2), (TON_b + .06, 9), (Q8_b, -4), (COG_b, 6), (TAR_b + .3, -5), (LAN_b, -7), (TOD_b - .4, 6)], lk=[(0, (.5, 0)), (Q7_b + .1, (.35, 0)), (TI_b + .1, (.75, 0)), (sip - .1, (0, .5)), (NAD_b - .05, (0, 0)), (PT_b, (.2, 0)), (TON_b - .02, (1, .15)), (F7_b + .15, (0, 0)), (Q8_b + .4, (.7, -.1)), (LAN_b, (.6, .3))], be=[(0, 0), (sip, -12), (NAD_b, 0), (TON_b, 8)], imp=[(sip, -.03), (NAD_b + .02, .03), (NAD_b + .27, -.03), (TON_b, .035)], b=[(NAD_b, FN_b - .04), (PT_b, F7_b - .06)]),
        legs=lg, oL=O("brocha", .98, 2 if pa or t > RIC_b + .5 else 12, cha=0), oR=O("vasoP", 1.05, round(8 - 24 * ss(sip - .16, sip, t) * (1 - ss(sip + .30, sip + .46, t)), 1)))
def boca_b(t, s):
    if t < HAS_b + .16 or t > T_SUST_b: return
    f, lg, w, k = va_b("v05", t, KV5_b, 165, 95); L, R = bra(w, .40, .95); mo = Q7_b - .30; esc = IMP_b + .12; an = 14 * math.sin((t - mo) * 15) * visto(t, mo, Q7_b) * .3
    pj(s, "v05", "v05", f, dict(rap=1.15, c=[(0, "k_carcajada"), (mo - .05, "k_come"), (mo + .22, "k_lleno"), (NAD_b + .10, "k_lleno"), (FN_b + .10, "k_sorpresa"), (TON_b + .25, "k_lleno"), (Q8_b + .4, "k_sorpresa"), (T_POP_b + .4, "k_carcajada")],
        L=[(0, (-.60, 1.10)), (mo - .06, (-.24, 1.40)), (mo + .22, (-.62, 1.20)), (TI_b - .06, (-.72, 1.34)), (IMP_b - .04, (-.58, 1.12)), (esc, (-.70, 1.30)), (FI_b + .1, (-.60, 1.08)), (FN_b, (-.64, 1.24)), (TON_b, (-.58, 1.08)), (Q8_b + .4, (-.60, 1.02)), (LAN_b, (-.62, 1.60)), (T_CAT_b - .36, (-.52, 1.92)), (T_CAT_b + .06, (-.46, 1.74))], R=[(0, R), (mo, (.52, .94)), (Q7_b + .06, (.62, 1.30)), (TI_b, (.80, 1.16)), (IMP_b, (.70, 1.42)), (FI_b, (.62, 1.0)), (NAD_b + .3, (.56, 1.24)), (FN_b + .1, (.66, 1.52)), (TON_b, (.54, .96)), (Q8_b + .3, (.72, 1.26)), (COG_b + .16, (.56, .98)), (TAR_b + .10, (.66, 1.48)), (PID_b - .1, (.54, 1.0)), (LAN_b + .05, (.62, 1.66)), (T_CAT_b - .36, (.44, 1.96)), (T_CAT_b + .06, (.46, 1.76))],
        le=[(0, -6), (mo, 5), (Q7_b, -7), (TI_b, -11), (IMP_b, -5), (esc, -12), (FI_b + .1, 3), (NAD_b + .2, -6), (FN_b + .1, 7), (TON_b, -4), (Q8_b + .3, 5), (COG_b + .16, -5), (TAR_b + .1, 6), (PID_b, -3), (LAN_b, -6), (T_CAT_b, 6)], ti=[(0, -5), (Q7_b, 6), (TI_b, -8), (IMP_b, 7), (esc, -7), (FI_b + .1, 5), (FN_b, -9), (TON_b, 6), (Q8_b + .3, -7), (LAN_b, 8), (T_CAT_b, -6)], lk=[(0, (-.6, 0)), (mo, (-.3, -.4)), (Q7_b, (-.8, .05)), (FN_b + .1, (0, 0)), (TON_b, (-.8, 0)), (Q8_b + .3, (.7, 0)), (COG_b, (-.4, -.1)), (LAN_b, (-.5, .5)), (T_CAT_b - .3, (0, .9))], be=[(0, 0), (Q7_b, -10), (TI_b, 8), (esc, -14), (FN_b, 6), (LAN_b, -8)], imp=[(mo, -.04), (Q7_b + .04, .04), (TI_b, .05), (esc, .06), (FN_b + .08, .06), (LAN_b + .04, .07), (T_CAT_b, -.12)], b=[(Q7_b, IMP_b + .02), (IMP_b + .12, FI_b - .04)]),
        legs=lg, oL=O("brocheta", 1.15, -16) if t < T_CAT_b - .30 else NADA, oR=NADA)
    y = t - esc      # el trocito que se le escapa
    if 0 <= y < .75: s.fx.append(dict(t="lasca110", col="#b4642e", col2="#e0a05a", tin="#3a1a0c", b=[[round(.40 - (1.5 + .5 * H(j, 3)) * y, 3), round(1.52 + (1.0 + .9 * H(j, 4)) * y - 4.9 * y * y, 3), 9.05 + .5 * y, round((.050, .034, .028, .022)[j] * min(1, (.75 - y) / .1), 4), round(y * 12 + j, 2), j + 2] for j in range(4)]))
FB += [pintor_b, boca_b]
# ================= MÁS VECINOS: acuden a ver al rico =================
def mirones_b(t, s):
    if not visto(t, Q8_b + .02, T_SUST_b): return
    for w, K, d in (("v16", [(Q8_b, -5.4, 9.3), (COG_b + .05, -2.02, 9.35), (99, -2.02, 9.35)], 0), ("v06", [(Q8_b + .05, 5.6, 9.45), (COG_b + .15, 2.98, 9.55), (T_CAT_b - .3, 2.98, 9.55), (T_CAT_b, 2.72, 9.45), (99, 2.72, 9.45)], .05)):
        f, lg, wa, k = va_b(w, t, K, 200, 110); L, R = bra(wa, .38, .95); l = 1 if w == "v16" else -1; h = .26 * hop(lin(LAN_b + .10 + d, LAN_b + .42 + d, t)) + .20 * hop(lin(TOD_b - .10 + d, TOD_b + .20 + d, t)) + (.24 * hop(lin(T_CAT_b - .26, T_CAT_b + .06, t)) if w == "v06" else 0); f[1] += h; ca = T_CAT_b - .34
        ag_ = [(ca, (-.46, 1.94)), (T_CAT_b + .06, (-.40, 1.72))] if w == "v06" else [(ca, (-.52, 1.72)), (T_CAT_b + .1, (-.60, 1.40))]; ag2 = [(ca, (.46, 1.92)), (T_CAT_b + .06, (.44, 1.70))] if w == "v06" else [(ca + .05, (.56, 1.76)), (T_CAT_b + .1, (.58, 1.50))]
        pj(s, w, w, f, dict(rap=1.1, c=[(0, "k_contento"), (COG_b + .1, "k_sorpresa"), (LAN_b + .04, "k_pasmo"), (LAN_b + .52, "k_carcajada")], L=[(0, L), (COG_b + .1, (-.46, 1.24)), (TAR_b + .3, (-.42, .88)), (LAN_b + .06 + d, (-.56, 1.70)), (TOD_b - .3, (-.46, 1.4)), (TOD_b - .08, (-.52, 1.78))] + ag_, R=[(0, R), (COG_b + .14, (.50, 1.36)), (TAR_b + .3, (.44, .90)), (LAN_b + .04 + d, (.58, 1.74)), (TOD_b - .3, (.48, 1.38)), (TOD_b - .08, (.54, 1.80))] + ag2,
            le=[(0, 9 * l), (COG_b + .1, -5 * l), (TAR_b + .3, 4), (LAN_b, -7 * l), (TOD_b - .1, 5), (T_CAT_b, -5)], ti=[(0, 5), (COG_b + .1, -7 * l), (TAR_b + .3, 6), (LAN_b, 8), (TOD_b - .1, -8), (T_CAT_b, 7)], lk=[(0, (.7 * l, 0)), (LAN_b, (.6 * l, .5)), (ca, (.2 * l, .9))], imp=[(LAN_b + .08 + d, .07), (LAN_b + .43 + d, -.10), (TOD_b + .2 + d, -.10)]), legs=aire_b(min(1, h / .15)) if h > .02 else lg, air=h, oR=NADA, oL=NADA)
FB.append(mirones_b)
# ================= EL RICO =================
RT_b = [13.55, .20, 8.55]; HR0_b = (.80, 1.92)
KRI_b = [(Q8_b - .35, 4.75, 13.75), (COG_b, 1.24, 13.75), (TAR_b + .12, .42, 13.75), (F8_b - .05, .40, 13.75), (CAM_T_b - .16, .42, 22.35), (Q10_b + .02, .42, 22.35), (CAS_b + .02, .50, 21.15), (99, .50, 21.15)]
CARD_b = [.5, 1.20, 13.56]
def tray_b(t): return [KMA_b[1][1] - .50, 1.36, 13.99]
def rico_b(t, s):
    if t < 20.05:      # se queda en el trono, bebiendo, mientras la cámara se va
        pj(s, "ri", "ri", RT_b, dict(c=[(0, "k_carcajada")], L=[(0, (-.74, 1.92)), (T_AB + .22, (-.42, 1.62)), (T_AB + .62, (-.60, 1.78))], R=[(0, (.82, .98)), (T_AB + .3, (.70, 1.22)), (T_AB + .6, (.82, .98))], le=[(0, -7), (T_AB + .22, -3), (T_AB + .62, -9)], lk=[(0, (-.6, .3)), (T_AB + .25, (-.8, 0))], ti=[(0, -10), (T_AB + .25, -3), (T_AB + .62, -11)], b=[]), legs=dict(hip=[0, 210], L=[-190, -30], R=[190, -40], rotL=-26, rotR=26, kneeOut=.8), oL=O("copa", 1.25, -14), oR=NADA); return
    if t < Q8_b - .32: return
    f, lg, w, k = va_b("ri", t, KRI_b, 175, 125); L, R = bra(w, .46, .95); lz = T_LAZ_b; gr = Q10_b
    ta = 1.4 - .30 * ss(COG_b + .05, TAR_b, t); has = t >= COG_b + .03
    R0 = (.60 + .1 * abs(w), 1.24 + .14 * abs(w))
    if visto(t, F8_b - .1, CAM_T_b): L, R = (-.62, 1.24 + .10 * w), (.60, 1.0 - .16 * w)
    esp = ss(T_TAP_b + .30, F9_b, t)      # la copa se llena de espuma
    cop = CAM_T_b + .10; sal = cop + .20      # saca la copa de debajo de la capa
    oR = NADA
    if visto(t, T_TRAY_b + .02, T_POP_b): oR = O("bandeja", round(1.42 + .43 * ss(T_TRAY_b, T_POP_b - .04, t), 3), round(3 + 3 * math.sin((t - T_TRAY_b) * 24) * ss(PID_b + .1, LAN_b, t), 1))
    elif visto(t, T_POP_b, lz): y = t - T_POP_b; u = back(lin(0, .26, y), 2.4); oR = O("langosta", round(1.42 + .10 * golpe(t, T_POP_b + .24, 6, 20), 3), round(4 + 4 * math.sin(y * 9), 1), u=round(max(.05, u), 3), ab=round(ss(.16, .40, y) + .10 * golpe(t, T_POP_b + .42, 6, 24), 3), ci=round(.5 + .5 * math.cos((y - .42) * 21) if y > .30 else .9, 3), an=round(60 * math.sin(y * 13), 1)); oR["k"] = "langosta110b"
    elif t >= sal: oR = O("copa", 1.1, round(8 + 5 * math.sin(t * 5) * (t > PAG_b), 1))
    cl = [(RI0_b - .02 + .115 * j, j % 2) for j in range(6)]      # la risa de la voz
    pj(s, "ri", "ri", f, dict(rap=1.05, c=[(0, "k_orgullo"), (T_POP_b + .10, "k_contento"), (T_POP_b + .50, "k_carcajada"), (lz + .75, "k_contento"), (SIG_b, "k_orgullo"), (T_FRE_b + .05, "k_chulo"), (T_TAP_b, "k_carcajada"), (gr + .35, "k_contento"), (CAS_b + .1, "k_sorpresa"), (FUE_b + .45, "k_contento"), (RI0_b - .06, "k_carcajada")],
        L=[(0, L), (COG_b - .24, (-.62, 1.10)), (COG_b - .10, anca(CARD_b)), (COG_b + .06, (-.66, 1.34)), (TAR_b - .10, (-.60, 1.62)), (TAR_b + .28, (-.74, 1.06)), (PID_b, (-.66, .92)), (LAN_b, (-.74, 1.08)), (TOD_b - .12, (-.60, .86)), (lz + .02, (-.80, 1.40)), (F8_b - .08, L), (CAM_T_b - .10, (-.70, 1.02)), (T_FRE_b, (-.80, 1.24)), (CHA_b - .05, (-.66, .94)), (T_TAP_b + .10, (-.78, 1.44)), (gr + .1, (-.62, 1.0)), (CAS_b, (-.58, 1.16)), (FUE_b + .06, (-.78, 1.56)), (ART_b + .1, (-.62, 1.30)), (ART_b + .5, (-.70, 1.50))] + [(a, (-.62 - .08 * q, 1.26 + .16 * q)) for a, q in cl] + [(PAG_b - .02, (-.70, 1.36)), (TO2_b - .04, (-.76, 1.72)), (T_BC - .30, (-.70, 1.62))],
        R=[(0, R0), (COG_b + .05, (.56, .92)), (TAR_b + .05, (.62, 1.50)), (T_TRAY_b - .24, (.66, 1.20)), (T_TRAY_b - .08, anca(tray_b(t))), (T_TRAY_b + .10, (.66, 1.14)), (T_POP_b - .10, (.80, 1.92)), (T_POP_b + .06, (.78, 1.78)), (T_POP_b + .24, HR0_b), (TOD_b - .16, HR0_b), (lz - .20, (.92, 1.42)), (lz - .04, (.60, 2.16)), (lz + .14, (.30, 1.90)), (F8_b - .06, R), (cop - .06, (.50, .86, 0)), (cop + .06, (.26, .98, 0)), (sal + .04, (.70, 1.18)), (CHA_b - .04, (.74, 1.44)), (T_TAP_b + .22, (.84, 1.60)), (T_TAP_b + .44, (.78, 1.50)), (gr + .1, (.66, 1.22)), (CAS_b, (.60, 1.12)), (FUE_b + .05, (.74, 1.66)), (ART_b, (.62, 1.34)), (ART_b + .42, (.30, 1.46)), (RI0_b - .16, (.62, 1.26))] + [(a + .03, (.66 + .06 * q, 1.40 - .16 * q)) for a, q in cl] + [(PAG_b - .16, (.60, 1.16)), (PAG_b + .02, (.76, 1.80)), (TO2_b - .12, (.66, 1.46)), (TO2_b + .04, (.80, 1.94)), (T_BC - .24, (.74, 1.80))],
        le=[(0, -8), (COG_b - .12, -11), (TAR_b + .1, 4), (T_TRAY_b - .1, 7), (LAN_b - .1, -4), (T_POP_b + .1, 4), (TOD_b - .15, 9), (lz, -10), (F8_b, 4), (CAM_T_b - .08, 0), (T_FRE_b, 7), (T_FRE_b + .25, -2), (T_TAP_b, -8), (gr + .1, -4), (CAS_b, -7), (FUE_b, 5), (ART_b + .3, -3)] + [(a, (-7, 5)[q]) for a, q in cl] + [(PAG_b, 3), (TO2_b, -6), (T_BC - .3, 4)],
        ti=[(0, 6), (COG_b, 8), (TAR_b + .1, -5), (T_TRAY_b, 6), (T_POP_b, -5), (T_POP_b + .4, 6), (TOD_b - .1, 8), (lz, -9), (F8_b, 5), (T_FRE_b, -8), (T_FRE_b + .3, 5), (T_TAP_b + .1, -8), (gr + .1, 5), (CAS_b, -8), (FUE_b + .05, 7), (ART_b + .3, -6)] + [(a, (-9, 7)[q]) for a, q in cl] + [(PAG_b, 6), (TO2_b, -7), (T_BC - .3, 6)],
        lk=[(0, (-.5, .1)), (COG_b - .5, (0, .1)), (TAR_b, (-.5, 0)), (TAR_b + .3, (0, 0)), (T_TRAY_b - .2, (.7, 0)), (LAN_b - .1, (0, 0)), (T_POP_b + .1, (.6, .5)), (T_POP_b + .6, (0, 0)), (TOD_b - .1, (.5, .3)), (lz + .1, (-.3, 0)), (CAM_T_b - .1, (0, 0)), (T_FRE_b + .05, (-.8, .1)), (CHA_b - .05, (.8, 0)), (T_TAP_b + .1, (.6, .6)), (gr + .1, (0, .4)), (CAS_b, (-.3, .9)), (FUE_b + .3, (.4, .9)), (ART_b + .4, (0, 0)), (PAG_b + .1, (.3, .2)), (T_BC - .3, (.1, .4))],
        be=[(0, -10), (COG_b, 10), (T_TRAY_b, 10), (T_POP_b, -10), (lz - .2, 14), (lz, -14), (CAM_T_b, 0), (T_FRE_b, 10), (T_TAP_b, -10), (CAS_b, -14), (FUE_b, 6), (RI0_b, -12), (RI0_b + .35, 8), (PAG_b, -6), (TO2_b, -12), (T_BC - .3, 0)],
        imp=[(COG_b + .02, .04), (T_TRAY_b, -.04), (T_POP_b, -.07), (T_POP_b + .20, .06), (lz - .18, -.06), (lz, .06), (T_FRE_b + .02, .05), (T_TAP_b, -.07), (FUE_b + .02, -.06), (PAG_b, .05), (TO2_b, .06)], b=[(PAG_b, T_BC - .14)]),
        legs=lg, oL=O("tarjeta", round(ta if t < Q10_b else 1.10 - .15 * ss(Q10_b, FUE_b, t), 3), round(-8 - 14 * hop(lin(COG_b, TAR_b, t)), 1)) if has else NADA, oR=oR)
    s.ri_b = f
    if lz <= t < T_SUST_b:      # la langosta vuela por encima de la valla hasta los brazos de los vecinos
        a = [KRI_b[2][1] + .62, 2.12, 13.6]; q = [2.42, 1.86, 9.3]; u = lin(lz, T_CAT_b, t); p = arco(t, lz, T_CAT_b, a, q, 1.25); y = t - T_CAT_b
        if y > 0: p[1] += -.12 * golpe(t, T_CAT_b, 5, 14) + .12 - .12 * ss(0, .3, y)
        g = 4 + 366 * u if u < 1 else 10 + 8 * math.sin(y * 9) * math.exp(-y * 2)
        c = ob("lan_b", "langosta", p, 1.5 * 1.42, rot=g, pivot=(0, -430 if u < 1 else round(-430 * (1 - ss(0, .12, y)))), u=1, ab=1, ci=round(.5 + .5 * math.cos(t * 22), 2), an=round(60 * math.sin(t * 13), 1)); c["ob2"]["k"] = "langosta110b"
        if u >= 1 or 1: p2 = pr(CAM, p); esc_ = p2[3] * 1.5 * 1.42 / 1700; c["foot"] = r3([p[0], p[1] + 430 * 1.5 * 1.42 / 1700 * (1 - ss(0, .12, y) if y > 0 else 1), p[2]])
        s.ch.append(c)
    if T_TAP_b + .02 <= t: chorro_b(t, s)
# ================= EL MAYORDOMO Y LA CAMPANA =================
KMA_b = [(PID_b - .85, 4.6, 13.95), (PID_b - .14, 1.78, 13.95), (T_LID_b + .3, 1.86, 13.95), (SIG_b + .25, 5.6, 14.0), (99, 5.6, 14.0)]
def mayor_b(t, s):
    if not visto(t, PID_b - .85, SIG_b + .5): return
    f, lg, w, k = va_b("v25", t, KMA_b, 170, 100); L, R = bra(w, .30, .84); tr = T_TRAY_b + .02; lid = T_LID_b
    pj(s, "v25", "v25", f, dict(rap=1.1, c=[(0, "k_deadpan"), (T_POP_b + .04, "k_sorpresa"), (lid + .02, "k_deadpan")], L=[(0, (-.50, 1.36)), (tr + .02, (-.44, 1.16)), (T_POP_b + .04, (-.52, 1.44)), (lid - .1, (-.40, .90)), (lid + .3, (-.34, .84))], R=[(0, (.30, .80)), (T_POP_b + .04, (.50, 1.30)), (lid, (.36, .80)), (lid + .32, (.30, .82))], le=[(0, -5), (PID_b - .1, 3), (tr, -5), (T_POP_b + .05, 8), (lid, 0), (lid + .4, 6)], ti=[(0, 0), (PID_b, 4), (T_POP_b + .05, 7), (lid, -3), (lid + .3, 3)], lk=[(0, (-.6, 0)), (T_POP_b + .04, (-.3, .9)), (lid - .15, (0, .9)), (lid + .04, (0, 0)), (lid + .5, (.6, 0))], imp=[(T_POP_b + .04, .05), (lid, -.15), (lid + .2, .05)]), legs=lg, oL=O("bandeja", 1.42, round(4 * w, 1)) if t < tr else NADA, oR=NADA)
    if t >= T_POP_b:      # la campana: sale por los aires, da dos vueltas y cae de sombrero
        a = [KRI_b[2][1] + .80, 2.02, 13.78]; hd = [f[0], 1.86, f[2] + .02]; y = t - lid; u = lin(T_POP_b, lid, t)
        if y < 0: p = [lerp(a[0], hd[0], u), lerp(a[1], hd[1], u) + 4 * 1.25 * u * (1 - u), lerp(a[2], hd[2], u)]; g = 720 * u
        else: p = [hd[0] + .02 * math.sin(t * 7), hd[1] - .07 * golpe(t, lid, 7, 20) - .04, hd[2]]; g = 9 * golpe(t, lid, 4, 17) + 5
        c = ob("cam_b", "campana", p, 1.5 * 1.35, rot=round(g, 1), pivot=(0, -110 if y < 0 else 0)); c["ob2"]["k"] = "campana110b"; c["zBias"] = .5
        if y < 0: c["foot"] = r3([p[0], p[1] + .13, p[2]])
        s.ch.append(c)
# ================= EL DEL CHAMPÁN =================
KCH_b = [(CAM_T_b - .04, 4.3, 21.9), (CHA_b - .04, 1.92, 22.25), (F9_b + .10, 1.92, 22.25), (CAS_b - .05, 5.6, 22.4), (99, 5.6, 22.4)]
def botella_b(t): f = kl(t, [(a, [b, c]) for a, b, c in KCH_b]); return f
def champan_b(t, s):
    if not visto(t, CAM_T_b - .04, CAS_b - .02): return
    f, lg, w, k = va_b("v17", t, KCH_b, 220, 130); L, R = bra(w, .32, .96); tp = T_TAP_b; ag = 24 * math.sin(t * 40) * ss(CHA_b - .16, CHA_b - .06, t) * (1 - ss(tp - .02, tp, t))
    pj(s, "v17", "v17", f, dict(rap=1.2, c=[(0, "k_carcajada"), (CHA_b - .12, "k_esfuerzo"), (tp + .02, "k_sorpresa"), (tp + .26, "k_carcajada")], L=[(0, (-.42, 1.24)), (CHA_b - .14, (-.40, 1.10)), (tp - .02, (-.46, 1.46)), (tp + .14, (-.56, 1.36)), (tp + .34, (-.50, 1.52)), (F9_b, (-.46, 1.30))], R=[(0, R), (CHA_b - .14, (-.16, 1.44)), (tp, (.30, 1.70)), (tp + .2, (.62, 1.62)), (F9_b, (.44, 1.1))], le=[(0, -10), (CHA_b - .1, 6), (tp, 11), (tp + .3, 4), (F9_b + .1, 9)], ti=[(0, -5), (CHA_b - .1, 7), (tp, 10), (tp + .3, -6), (F9_b, 6)], lk=[(0, (-.6, 0)), (CHA_b - .1, (-.5, .2)), (tp, (-.6, .8)), (tp + .4, (-.7, 0)), (F9_b + .1, (.7, 0))], imp=[(CHA_b, -.05), (tp, .08), (tp + .2, -.07)]),
        legs=lg, oL=O("botella", 1.15, round(-12 + ag * .35 - 14 * ss(tp - .04, tp + .06, t), 1), esp=round(min(1, .25 + 1.2 * hop(lin(tp - .02, tp + .70, t))) if tp <= t < F9_b + .1 else .22 if t >= tp else 0, 3)), oR=NADA)
    s.bot_b = f
def chorro_b(t, s):      # la espuma: sale a presión, sube, y cae en la copa del rico y en la calzada
    f = botella_b(t); x, z = f[0] - .72, f[1] + .10; y0 = 2.06
    B = []
    for j in range(150):      # sale a presión y va perdiendo fuerza; cada gota blanca con su sitio
        y = t - T_TAP_b - .02 - .0042 * j
        if 0 <= y < .95: vx = -1.15 - .75 * H(j, 2) + .25 * (H(j, 6) - .5); vy = 6.0 - .012 * j - .9 * H(j, 3); B.append([round(x + vx * y, 3), round(y0 + vy * y - 4.9 * y * y, 3), round(z + .25 * (H(j, 4) - .3) * y, 3), round((.016 + .034 * H(j, 5) ** 2 + .03 * min(y, .4)) * min(1, (.95 - y) / .2), 4), round(vx, 2), round(vy - 9.8 * y, 2)])
    if B: s.fx.append(dict(t="agua", col="#fffef6", tin="#d9a843", b=B))
    y = t - T_TAP_b      # el tapón
    if 0 <= y < 1.0: c = ob("tap_b", "corcho", [x - 1.1 * y, y0 + .1 + 9.0 * y - 4.9 * y * y, z + 1.6 * y], 1.5 * 2.6, rot=round(y * 500, 1), pivot=(0, -15)); c["ob2"]["k"] = "corcho110b"; s.ch.append(c)
FB += [mayor_b, rico_b, champan_b]
# ================= LOS QUE MIRAN LOS FUEGOS (de espaldas, posiciones de G7) =================
MIR_b = [("v12", -1.80, 19.8, -5.6, 22.3, .00, (-.40, .8), (.46, 1.6), "vasoP"), ("v11", 1.95, 19.6, 5.9, 21.9, .10, (-.5, 1.5), (.52, 1.5), None), ("v16", -.80, 18.6, -6.0, 19.2, .16, (-.46, 1.5), (.46, 1.5), None), ("v06", 2.75, 18.4, 6.4, 19.0, .06, (-.4, .8), (.42, 1.5), "taza")]
def mirafuegos_b(t, s):
    if t < T_IDO_b + .72: return
    for j, (w, x, z, x0, z0, d, HL, HR, o) in enumerate(MIR_b):
        a = T_IDO_b + .78 + d; f, lg, wa, k = va_b(w, t, [(a, x0, z0), (a + .85, x, z), (99, x, z)], 210, 120); L, R = bra(wa, .36, .96); h = 0; im = []; HLs, HRs, ti, le = [(0, L), (a + .80, HL)], [(0, R), (a + .80, HR)], [(0, 4)], [(0, 9 if x0 < x else -9), (a + .8, 0)]
        for q, (tb, _su, *_r) in enumerate(FU_b):      # a cada estallido, un respingo distinto
            if tb < a + .7 or tb > T_BC + .5: continue
            e = tb + .05 + .03 * j; m = (.5 + .5 * H(q, j + 3)); sl = (q + j) % 3 == 0
            if sl: h = max(h, .24 * m * hop(lin(e, e + .30, t)))
            im += [(e, .06 * m), (e + .30, -.06 * m)]; u = .30 * m * (-1) ** (q + j); HLs += [(e, (HL[0] - .08 * m, HL[1] + .22 * m)), (e + .24, (HL[0] + .03 * N(q, j), HL[1] - .06 * m))]; HRs += [(e + .02, (HR[0] + .08 * m, HR[1] + .24 * m)), (e + .28, HR)]; ti += [(e, 9 * u / .3 * m)]; le += [(e, -6 * u)]
        f[1] += h; pj(s, w, w, f, dict(rap=1.05, c=[(0, "k_carcajada")], L=HLs, R=HRs, le=le, ti=ti, lk=[(0, (0, .8))], imp=im), legs=aire_b(min(1, h / .12)) if h > .02 else lg, air=h, nuca=1, oL=NADA, oR=O(o, 1.0, 6) if o else NADA)
FB.append(mirafuegos_b)
# ================= LOS NIÑOS (n01 gorra, n02 coletas): corretean, bailan con la banda, miran la langosta y los fuegos. Siempre lejos de la barbacoa, las botellas y el camión =================
NIN_b = [("n01", 1, [(19.55, 4.9, 9.45), (T_CH1_b - .02, -.55, 9.40), (T_BARB_b + .42, -.62, 9.40), (HAS_b + .52, -.42, 6.85), (Q8_b + .05, -.42, 6.85), (RIC_b + .12, .30, 10.1), (COG_b + .22, 1.42, 10.75), (F8_b + .15, 1.42, 10.75), (SIG_b + .10, .3, 9.9), (SIG_b + .50, .2, 7.6), (99, .2, 7.6)], [(T_IDO_b + 1.10, 5.2, 21.9), (T_IDO_b + 1.98, 1.72, 21.35), (99, 1.72, 21.35)]),
    ("n02", -1, [(19.78, 5.4, 9.25), (T_CH2_b + .10, .22, 9.30), (T_BARB_b + .50, .16, 9.30), (HAS_b + .66, .22, 6.60), (Q8_b + .16, .22, 6.60), (COG_b + .22, -.62, 10.60), (F8_b + .20, -.62, 10.60), (SIG_b + .50, -.4, 7.4), (99, -.4, 7.4)], [(T_IDO_b + 1.25, -5.0, 21.9), (T_IDO_b + 2.12, -1.18, 21.40), (99, -1.18, 21.40)])]
def ninos_b(t, s):
    for j, (w, l, K1, K2) in enumerate(NIN_b):
        if w not in MD: continue
        de = t >= K2[0][0]; K = K2 if de else K1
        if t < K1[0][0] or (t > T_SUST_b and not de): continue
        f, lg, wa, k = va_b(w, t, K, 190, 125); hh = MD[w][0] / 1.46; g = lambda x, y, fr=1: (x * hh, y * hh, fr); L, R = [g(*q) for q in bra(wa, .32, .95)]; h = 0; im = []; ec = [(T_CH1_b + .10 + .16 * j, .26), (T_BARB_b + .05 + .05 * j, .20), (T_POP_b + .16 + .08 * j, .26), (T_LAZ_b + .10, .22)]
        ec += [] if de else [(COG_b + .42 + .05 * j, .16), (TAR_b + .32 + .08 * j, .10), (TOD_b - .30 + .1 * j, .14)]
        ec += [(BAN_b + .26 + .36 * q + .11 * j, .10 + .13 * H(q, j + 5)) for q in range(9)] if not de else [(tb + .08 + .10 * j, .12 + .16 * H(q, j + 9)) for q, (tb, *_r) in enumerate(FU_b) if K2[1][0] < tb < T_BC + .6] + [(T_BC + .55 + .62 * q + .13 * j, .10 + .15 * H(q, j + 21)) for q in range(9)]
        for a, b in sorted(ec): h = max(h, b * hop(lin(a, a + .30, t))); im += [(a + .30, -.35 * b)]
        f[1] += h; im.sort(); br = [(a, g(-.46 - .1 * (q % 2), 1.40 + .22 * (q % 3) / 2)) for q, (a, b) in enumerate(sorted(ec))]; bd = [(a + .06, g(.48 + .08 * (q % 2), 1.30 + .24 * ((q + 1) % 3) / 2)) for q, (a, b) in enumerate(sorted(ec))]
        if not de: br = sorted(br + [(COG_b - .5, L), (LAN_b + .30, g(-.40, 1.02)), (F8_b + .1, L)], key=lambda v: v[0]); bd = sorted(bd + [(COG_b - .5, R), (LAN_b + .34, g(.42, 1.06)), (F8_b + .1, R)], key=lambda v: v[0])
        pj(s, w, w, f, dict(rap=1.2, c=[(0, "k_carcajada"), (T_BARB_b - .1, "k_sorpresa"), (T_BARB_b + .5, "k_carcajada"), (T_POP_b - .02, "k_sorpresa"), (T_LAZ_b + .30, "k_carcajada")], L=[(0, L)] + br, R=[(0, R)] + bd,
            le=[(0, -9 if not de else -9 * l), (K[1][0], 4 * l), (T_BARB_b, -8 * l), (T_BARB_b + .5, 5), (BAN_b, -5 * l), (Q7_b + .6, 6 * l), (NAD_b, -6 * l), (Q8_b, 6 * l), (LAN_b, -8 * l), (T_LAZ_b, 5 * l)] if not de else [(0, -9 * l), (K[1][0], 3), (RI0_b, -4 * l), (PAG_b, 5 * l)], ti=[(0, 6 * l), (T_BARB_b, 9), (BAN_b, -8 * l), (Q7_b + .5, 8 * l), (NAD_b, -7), (COG_b, 6 * l), (TAR_b + .1, -7 * l), (LAN_b, -9 * l), (T_LAZ_b, 8), (FUE_b, -7 * l), (RI0_b, 8 * l), (PAG_b, -6)],
            lk=[(0, (-.6, 0)), (T_CH1_b, (-.8, 0)), (T_BARB_b - .1, (.8, .3)), (HAS_b + .3, (.2, .3)), (BAN_b, (.3 * l, 0)), (RIC_b, (-.5 * l, .3)), (T_POP_b, (-.4 * l, .95)), (T_LAZ_b + .2, (.7, .9)), (CAS_b, (0, .9))], imp=im), legs=aire_b(min(1, h / .12)) if h > .02 else lg, air=h, nuca=1 if de else None)
FB.append(ninos_b)
