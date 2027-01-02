# escenas111_a.py — (lo carga escenas111.py con exec) PARTE A, EL AVIÓN: tramo 1 (frases 1-3, 0 → T_2), EL GANCHO. Todo nombre propio acaba en _a. Los tramos 3 y 5 están en escenas111_a2.py
# ================= MOMENTOS =================
SEI_a, BOT_a, CER_a, VAC_a = tw(1, "seiscientas"), tw(1, "botellas"), tw(1, "cerveza"), tw(1, "vacías")
V2_a, CAP_a, SUE_a, NOS_a, HUN_a, BAR_a, YTU_a, TUU_a, TIR_a, BAS_a, F2_a = ini(2), tw(2, "capitán"), tw(2, "suelta"), tw(2, "nos"), tw(2, "hunden"), tw(2, "barcos"), tw(2, "y"), tw(2, "tú"), tw(2, "tirando"), tw(2, "basura"), ult(2)
V3_a, EL_a, SEN_a, UNI_a, BOM_a, SOP_a, OTR_a, EST_a, DES_a = ini(3), tw(3, "él"), tw(3, "sentado"), tw(3, "única"), tw(3, "bomba"), tw(3, "sopla"), tw(3, "otra"), tw(3, "esta"), tw(3, "desafina")
LAN_a = DES_a + .02      # suelta la botella por encima del hombro
CAE_a = LAN_a + .14      # la cámara se va detrás
# ================= AYUDAS =================
def _ang(v): p, y, q, f, r = ang(v); return list(p) + [y, q, f, r]
def KA_a(K):      # cámara por llaves (t, V8[, vueltas]): sitio, rumbo y cabeceo con velocidad continua
    L_ = []
    for a, v, *vu in K:
        q = _ang(v)
        if L_: y0 = L_[-1][1][3]; q[3] = y0 + (q[3] - y0 + pi) % (2 * pi) - pi
        if vu: q[3] += vu[0] * 2 * pi
        L_.append((a, q))
    def f(t): q = kl(t, L_); y, e = q[3], q[4]; return V8(q[:3], [q[0] + math.sin(y) * math.cos(e) * 5, q[1] + math.sin(e) * 5, q[2] - math.cos(y) * math.cos(e) * 5], q[5], q[6])
    return f
def VA_a(p, yaw, pit, fov, roll=0): y, e = rad(yaw), rad(pit); return V8(p, [p[0] + math.sin(y) * math.cos(e) * 5, p[1] + math.sin(e) * 5, p[2] - math.cos(y) * math.cos(e) * 5], fov, roll)
def mv_a(v, d, l=None, f=0, r=0): l = d if l is None else l; return V8([v[i] + d[i] for i in range(3)], [v[3 + i] + l[i] for i in range(3)], v[6] + f, v[7] + r)
def MI_a(p, q, f, r=0): return V8(av(*p), av(q[0], q[1], 1.28), f, r)      # mirando al basurero: q = (x, y) del punto al que mira
def manoP_a(C, who, foot, q, lado):      # como mano(), pero para personajes con plano=1 → (dx, dy) en metros desde los pies
    H_, h, pi_ = MD[who]; a = pr(C, foot); S = a[3] * H_ / 1700; t = pr(C, q); _, _, r, u, _, _ = ejes(C); g = rad(math.degrees(math.atan2(r[1], u[1]))); dx, dy = t[0] - a[0], t[1] - a[1]; c, s = math.cos(-g), math.sin(-g); return ((dx * c - dy * s) / S * H_ / 1700, -(dx * s + dy * c) / S * H_ / 1700)
def giroM_a(C, ang, inc=0, spin=0):      # giro completo de una botella en pantalla: ang 0 boca arriba, 90 a la derecha, 180 abajo · inc + = el cuello viene a la cámara · spin = vuelta sobre su eje (0 = la etiqueta de cara)
    _, f, r, u = ejes(C)[:4]; a, b, c = rad(ang), rad(inc), rad(spin); Y = [math.cos(b) * (r[i] * math.sin(a) + u[i] * math.cos(a)) - f[i] * math.sin(b) for i in range(3)]; Z = [-f[i] * math.cos(b) - (r[i] * math.sin(a) + u[i] * math.cos(a)) * math.sin(b) for i in range(3)]
    X = [Y[1] * Z[2] - Y[2] * Z[1], Y[2] * Z[0] - Y[0] * Z[2], Y[0] * Z[1] - Y[1] * Z[0]]; Z = [Z[i] * math.cos(c) + X[i] * math.sin(c) for i in range(3)]; X = [Y[1] * Z[2] - Y[2] * Z[1], Y[2] * Z[0] - Y[0] * Z[2], Y[0] * Z[1] - Y[1] * Z[0]]
    y = math.asin(max(-1, min(1, Z[0])))
    return [math.atan2(-Z[1], Z[2]), y, math.atan2(-Y[0], X[0])] if abs(Z[0]) < .99999 else [math.atan2(Y[2], Y[1]), y, 0]
def enC_a(C, K, t):      # camino en medidas de la cámara: K = [(t, x px, y px, z m)…] → punto del mundo (por el camino recto: crece como crece de verdad al acercarse)
    X, Y, z = kl(t, [(a, [(x - 540) * d, (y - 960) * d, d]) for a, x, y, d in K]); return un(C, 540 + X / z, 960 + Y / z, z)
def pasa_a(B, t, K, sc=1):      # una botella que pasa rozando la cámara: K = [(t, x, y, z, ang, inc, spin)…]
    if K[0][0] <= t < K[-1][0]: B.append(r3(enC_a(CAM, [k[:4] for k in K], t)) + [round(v, 4) for v in giroM_a(CAM, *kl(t, [(k[0], list(k[4:7])) for k in K]))] + [sc])
# ================= TRAMO 1: CÁMARA =================
C0_a = V8(av(.55, -6.15, -2.0), av(.02, -4.15, .25), 74, -7)      # F0
C1_a = V8(av(-16.5, -24.5, -22.5), av(-3.5, -7.4, 1.6), 60, 24)      # F1
C2_a = V8((6, 118, -60), (3.2, 30, -103), 56, 9)      # F2
C3_a = V8(av(-.15, -.62, .25), av(.10, -.38, -4.3), 62, 12)      # F3, 30 cm más adelante
PAV_a = av(0, -1.5, 0)
def CL_a(k, roll=0, d=(0, 0, 0), f=0):      # F1 más cerca o más lejos sobre la misma recta: el avión se va haciendo pequeño sin salirse de la luna
    p = [PAV_a[i] + (C1_a[i] - PAV_a[i]) * k for i in range(3)]; return V8(p, [p[i] + C1_a[3 + i] - C1_a[i] + d[i] for i in range(3)], C1_a[6] + f, C1_a[7] + roll)
T1B_a, T1C_a, T2A_a, T2B_a = 1.10, BOT_a + .17, CER_a + .06, VAC_a + .72      # avión entero · se vuelca hacia abajo · pegados a la botella · sale disparada
TSU_a = CAP_a - .01      # el capitán, GRANDE
CAM1_a = KA_a([(0, C0_a), (.30, mv_a(C0_a, (-.06, -.14, -.08), (0, -.04, 0), 0, 2)), (.62, mv_a(C0_a, (-.55, -1.15, -.95), (-.12, -.30, -.15), 0, 8)), (T1B_a, CL_a(.80, -4)), (1.58, CL_a(1.16, 3, (.6, -1.2, 0))), (2.02, CL_a(1.72, 9, (-.8, -1.6, .5), -1)), (T1C_a, CL_a(2.5, 15, (0, -4.5, 0), -2)),
    (T2A_a, mv_a(C2_a, (-.3, 22, 6), (0, 17, 3), 3, -22)), (3.20, mv_a(C2_a, (0, 8, 2), None, 1, -4)), (VAC_a, mv_a(C2_a, (.2, -1, -.5), None, -1, 2)), (T2B_a - .06, mv_a(C2_a, (.4, -11, -3), None, -4, 9)),
    (T2B_a + .07, VA_a((2.5, 205, -22), -4, 46, 72, 8)), (T2B_a + .17, VA_a((.6, 288, 4.2), -3, 77, 72, 2)), (T2B_a + .29, VA_a(av(-.20, -4.6, 1.15), -2, 74, 70, -6)), (T2B_a + .39, VA_a(av(-.16, -.95, -.05), -1, 36, 68, -9)), (TSU_a, VA_a(av(-.05, .12, -2.30), 1, 5, 57, -4)),
    (SUE_a - .04, VA_a(av(.10, .22, -2.52), 3, 4, 55, 4)), (SUE_a + .10, VA_a(av(.06, .22, -2.30), 3, 8, 58, 6)), (SUE_a + .42, VA_a(av(-.25, -.28, -1.35), 7, 6, 62, 15)), (NOS_a - .06, C3_a), (HUN_a + .08, VA_a(av(-.10, .10, -1.10), 7, 7, 60, 3)),
    (BAR_a + .12, VA_a(av(.46, -.55, -.95), -8, 19, 64, -10)), (TUU_a + .02, VA_a(av(-.30, .62, -.85), 12, -14, 62, -3)), (TIR_a + .22, VA_a(av(-.42, .30, -.58), 13, -9, 64, 10)), (BAS_a + .08, VA_a(av(.06, .46, -1.38), -3, -2, 57, 3)), (F2_a + .02, VA_a(av(.10, .52, -1.56), -5, -1, 56, -5)),
    (F2_a + .15, VA_a(av(.42, .30, -1.25), -50, -13, 62, -8)), (V3_a + .03, VA_a(av(.60, .16, -.72), -122, -12, 62, 6)), (EL_a - .02, MI_a((.34, .30, -.60), (.30, .20), 57, 3)), (SEN_a + .05, MI_a((-.15, -.05, -1.10), (.22, .06), 60, -3)), (UNI_a + .10, MI_a((-.62, -.50, -1.28), (.10, .03), 60, -7)), (BOM_a + .30, MI_a((-.50, .10, -1.40), (.16, .12), 56, -3)), (SOP_a + .22, MI_a((.00, .40, -1.10), (.24, .33), 52, 2)), (OTR_a + .40, MI_a((.20, .50, -.86), (.22, .42), 50, 4)), (EST_a + .12, MI_a((.30, .54, -.60), (.25, .42), 49, 0)), (LAN_a - .06, MI_a((.34, .52, -1.02), (.36, .48), 55, -3)), (CAE_a, MI_a((.16, .42, -1.00), (.30, .44), 58, -6))])
def CAI_a(t):      # la caída del avión a la hamaca, detrás de la botella
    u = lin(CAE_a, T_2, t); A = CAM1_a(CAE_a); a, b = _ang(A), _ang(VISTA_2); b[3] = a[3] + (b[3] - a[3] + pi) % (2 * pi) - pi
    y = kl(u, [(0, a[1]), (.14, AV[1] - 1.9), (.25, 262)]) if u < .25 else math.exp(kl(u, [(.14, math.log(AV[1] - 1.9)), (.25, math.log(262)), (.44, math.log(112)), (.66, math.log(36)), (.86, math.log(5.2)), (1, math.log(b[1]))]))
    x = kl(u, [(0, a[0]), (.4, .3), (1, b[0])]); z = kl(u, [(0, a[2]), (.18, AV[2] - .55), (.45, 26), (.66, 20), (.85, 8.6), (1, b[2])]); ya = kl(u, [(0, a[3]), (.07, a[3]), (.34, b[3]), (1, b[3])]); e = kl(u, [(0, a[4]), (.11, rad(-74)), (.24, rad(-70)), (.42, rad(-46)), (.66, rad(-52)), (.88, rad(-9)), (1, b[4])])
    f = kl(u, [(0, a[5]), (.4, 72), (.75, 66), (1, b[5])]); r = kl(u, [(0, a[6]), (.35, -14), (.72, 10), (1, b[6])]); return V8([x, y, z], [x + math.sin(ya) * math.cos(e) * 5, y + math.sin(e) * 5, z - math.cos(ya) * math.cos(e) * 5], f, r)
PLA1.append((0, 0, lambda t: CAM1_a(t) if t < CAE_a else CAI_a(t), {}))
# ================= TRAMO 1: LA BOMBA Y EL BASURERO =================
BAC_a = [V3_a + .10, SEN_a + .02, UNI_a + .12, BOM_a + .30, OTR_a + .30, EST_a + .14]      # baches: la bomba bota y él con ella
def bache_a(t, L, h=.05): return sum(h * hop((t - b) / .24) + h * .35 * hop((t - b - .24) / .16) for b in L if 0 <= t - b < .42)
def bomba1_a(t):
    y = kl(t, [(0, -4.62), (.62, -4.62), (1.40, -2.35), (T1C_a, -2.30), (T2B_a, -.70), (99, -.70)]); z = kl(t, [(0, 0), (T1C_a, 0), (T2B_a, 1.28), (99, 1.28)]); x = kl(t, [(0, 0), (T1C_a, 0), (T2B_a, .27), (99, .27)]); ry = pi + kl(t, [(0, .85), (T1C_a, .85), (T2B_a, .98), (99, .98)])
    return [x, y + bache_a(t, BAC_a), z], [.08 + .035 * math.sin(t * 2.7), ry + .03 * math.sin(t * 1.9), .03 * math.sin(t * 2.3 + 1)]
CJA_a, CJB_a = manoP_a(C0_a, 'bo', av(0, -5.06, .05), un(C0_a, 612, 905, 2.6), 'L'), manoP_a(C0_a, 'bo', av(0, -5.06, .05), un(C0_a, 888, 805, 2.6), 'R')
def basurero1_a(t, s):
    if T1C_a + .1 < t < T2B_a + .10 or TSU_a < t < F2_a - .1 or t > CAE_a + .30: return
    p, r = bomba1_a(t); salta = bache_a(t - .05, BAC_a, .12); f = av(p[0], p[1] - .44 + salta, p[2] + (.05 if t < 3 else -.02)); le = dict(MONTA); le["L"] = [-150 - 90 * salta * 5, -60 - salta * 520]; le["R"] = [150 + 90 * salta * 5, -60 - salta * 420]
    if t < 3:      # vuelca la caja a sacudidas y la tira cuando está vacía
        sac = .10 * math.sin(t * 24) * (t < .95); dx = lambda q, a, b: (q[0] + a, q[1] + b + sac)
        L_ = [(0, dx(CJA_a, 0, 0)), (.92, (-.70, 1.55)), (1.34, (-.62, 1.25)), (1.70, (-.50, 1.62)), (2.05, (-.66, 1.20))]; R_ = [(0, dx(CJB_a, 0, 0)), (.92, (.30, .9)), (1.34, (.62, 1.25)), (1.70, (.66, 1.02)), (2.05, (.50, 1.66))]
        n = max(0, 5 - int(t / .13)); pj(s, 'bo', 'bo', f, dict(rap=1.5, c=[(0, "k_burla"), (.55, "k_carcajada"), (T1C_a - .1, "k_burla")], L=L_, R=R_, lk=[(0, (.5, .7)), (.5, (.4, -.2))], ti=[(0, -9), (.30, 6), (.62, -8), (.95, 5)], le=[(0, 0), (.30, -4), (.62, 4), (.95, 0)]), legs=le, plano=1, noContacto=1, oL=O('caja', 1.12, -20 - 9 * math.sin(t * 24), n=n, inv=1) if t < .95 else NADA, oR=NADA)
        return
    L_ = [(0, (-.52, 1.02)), (EL_a, (-.56, 1.30)), (SEN_a + .1, (-.40, .84)), (UNI_a - .05, (-.50, 1.02)), (SOP_a - .12, (-.24, .98)), (SOP_a + .06, (.01, 1.235)), (OTR_a - .05, (-.06, 1.12)), (OTR_a + .07, (.01, 1.245)), (OTR_a + .36, (-.44, 1.30)), (OTR_a + .52, (-.45, 1.52)), (EST_a + .05, (-.40, 1.22)), (LAN_a - .20, (-.34, .92)), (LAN_a - .03, (-.40, 1.72)), (LAN_a + .18, (-.46, 1.10))]
    R_ = [(0, (.55, 1.20)), (EL_a + .05, (.60, 1.58)), (SEN_a - .04, (.62, 1.05)), (SEN_a + .07, (.50, .54)), (SEN_a + .40, (.52, .70)), (BOM_a - .03, (.60, .98)), (BOM_a + .08, (.50, .50)), (BOM_a + .24, (.56, .68)), (BOM_a + .36, (.50, .50)), (SOP_a + .04, (.44, .88)), (OTR_a + .07, (.52, 1.12)), (OTR_a + .40, (.40, .90)), (EST_a + .03, (.50, 1.22)), (LAN_a - .05, (.44, .84))]
    pj(s, 'bo', 'bo', f, dict(rap=1.25, c=[(0, "k_contento"), (UNI_a, "k_pillo"), (SOP_a - .04, "k_beso"), (OTR_a + .30, "k_sospecha"), (EST_a - .02, "k_asco"), (LAN_a + .05, "k_deadpan")], L=L_, R=R_, lk=[(0, (0, 0)), (EL_a, (.1, .3)), (SEN_a, (.3, -.5)), (UNI_a, (0, .1)), (SOP_a, (0, 0)), (OTR_a + .32, (-.9, .3)), (EST_a + .05, (0, 0))], ti=[(0, -6), (EL_a - .05, 8), (SEN_a, -5), (UNI_a, 5), (BOM_a + .1, -6), (SOP_a, 3), (OTR_a, -7), (OTR_a + .34, -13), (EST_a + .05, 9), (EST_a + .2, -7), (LAN_a, 8)], le=[(0, 0), (EL_a, -4), (SEN_a + .1, 4), (UNI_a + .1, -3), (SOP_a - .12, 5), (SOP_a + .08, -4), (OTR_a - .06, 6), (OTR_a + .08, -7), (OTR_a + .34, 0), (LAN_a - .18, 7), (LAN_a - .02, -9)], sq=[(0, 1), (SOP_a - .12, 1.04), (SOP_a + .08, .96), (OTR_a - .05, 1.05), (OTR_a + .08, .94), (OTR_a + .34, 1)], b=[(EST_a, ult(3))]), legs=le, noContacto=1, zBias=.75, plano=1 if t < 5 else None, oL=O('botella', 1.0, kl(t, [(0, -14), (SOP_a - .05, -8), (SOP_a + .1, 0), (OTR_a + .30, 0), (OTR_a + .5, 26), (EST_a + .1, 8), (LAN_a - .05, -40)])) if t < LAN_a else NADA, oR=NADA)
# ================= TRAMO 1: BOTELLAS =================
CH0_a = [(720, 1010, 2.5, 200, 0), (815, 985, 2.45, 160, 10), (900, 1030, 2.4, 232, -10), (680, 1100, 2.25, 130, 10), (785, 1110, 2.1, 190, 20), (985, 1110, 2.2, 60, 0), (725, 1270, 1.7, 235, 10), (880, 1290, 1.55, 160, 25), (1020, 1330, 1.7, 205, 0), (640, 1480, 1.35, 105, 10), (815, 1530, 1.15, 198, 30), (1000, 1560, 1.15, 130, 10), (590, 1790, .85, 168, 35), (925, 1830, .78, 222, 25), (250, 1620, .74, 207, 38)]
# las que pasan ROZANDO la cámara: (t, x, y, z, ang, inc, vuelta). Las cuatro primeras, tres de ellas ya en el fotograma 0
ROZ_a = [
    [(0, 250, 1620, .74, 207, 38, 0), (.16, 150, 1500, .46, 250, 30, 30), (.30, -60, 1560, .33, 300, 10, 60), (.44, -900, 2000, .32, 350, 0, 90)],
    [(0, 815, 1530, 1.15, 198, 30, 0), (.20, 800, 1420, .62, 150, 34, -30), (.36, 760, 1330, .345, 96, 20, -50), (.47, 900, 1500, .31, 60, 6, -70), (.60, 1700, 2500, .31, 20, 0, -90)],
    [(.10, 800, 1000, 2.4, 190, 10, 0), (.36, 640, 1210, 1.0, 320, 30, 40), (.54, 470, 1300, .42, 430, 34, 80), (.66, 330, 1380, .31, 490, 20, 110), (.80, -300, 2700, .31, 540, 0, 140)],
    [(.34, 760, 1000, 2.7, 160, 0, 0), (.62, 820, 1150, 1.1, 60, 20, 60), (.80, 880, 1080, .46, -20, 30, 90), (.92, 980, 1000, .32, -70, 14, 110), (1.04, 1900, 700, .31, -110, 0, 130)],
    [(.66, 460, 900, 4.0, 200, 20, 0), (.96, 420, 1300, 1.3, 330, 30, 60), (1.14, 330, 1560, .46, 420, 24, 100), (1.26, 200, 1840, .33, 470, 10, 120), (1.38, -200, 3000, .33, 510, 0, 130)],
    # la lluvia: una enorme cada tercio de segundo, cada una por un sitio y a su manera
    [(1.18, 1250, 2500, .7, 20, -20, 0), (1.34, 800, 1600, .46, -40, 0, 20), (1.48, 600, 1420, .38, -74, 20, 0), (1.62, 720, 1560, .37, -112, 30, -20), (1.78, 1700, 2600, .40, -170, 30, -60)],
    [(1.44, 420, 900, 6.0, 190, 0, 0), (1.72, 300, 1330, 1.5, 300, 20, 60), (1.90, 210, 1540, .50, 390, 34, 110), (2.02, 110, 1690, .35, 440, 20, 130), (2.16, -500, 2400, .33, 490, 0, 150)],
    [(1.76, 620, 980, 7.0, 170, 10, 0), (2.02, 800, 1240, 1.5, 40, 30, -50), (2.17, 800, 1330, .64, -40, 50, -20), (2.29, 690, 1470, .48, -14, 66, 10), (2.44, 820, 3000, .42, 20, 50, 40)],
    # con la protagonista, sobre la selva
    [(2.62, 60, 2300, 1.5, 200, 0, 0), (2.86, 130, 1560, 1.15, 130, 10, 60), (3.10, 120, 900, 1.25, 50, 20, 120), (3.40, -60, -100, 1.3, -40, 10, 180)],
    [(3.02, 1130, -500, 1.2, 190, 20, 0), (3.30, 1000, 300, 1.35, 260, 10, 60), (3.56, 1010, 900, 1.5, 330, 0, 120), (3.86, 1120, 1900, 1.4, 420, -10, 180)],
    [(3.66, -200, 500, 1.6, 90, 0, 0), (3.92, 110, 900, 1.5, 170, 20, 90), (4.16, 90, 1700, 1.3, 260, 20, 150), (4.34, 0, 2600, 1.2, 320, 20, 180)],
    # la subida: bajan y nos rozan
    [(4.28, 760, 300, 5.0, 185, -40, 0), (4.40, 850, 560, 1.3, 215, -40, 40), (4.48, 900, 900, .42, 240, -20, 60), (4.56, 1250, 2600, .32, 270, 0, 80)],
    [(4.36, 380, 420, 6.0, 170, -40, 0), (4.47, 270, 640, 1.3, 140, -40, -40), (4.54, 180, 980, .44, 110, -20, -60), (4.62, -500, 2400, .32, 90, 0, -80)]]
_h3 = lambda j, k: H(j, k) - .5
_dl = [C1_a[i] - PAV_a[i] for i in range(3)]; _nl = math.sqrt(sum(v * v for v in _dl)); EJ_a = [v / _nl for v in _dl]; _, _F1, RJ_a, UJ_a = ejes(C1_a)[:4]      # la recta avión → cámara y los ejes de la pantalla de F1
LL_a = []      # la lluvia: seiscientas, cada una con su hora, su velocidad, su abertura, su giro y su tamaño; salen a cajas (apretones y claros), no en filas
_cj = [(.44, 120), (.60, 90), (.80, 60), (.95, 80), (1.16, 46), (1.34, 72), (1.60, 36), (1.74, 60), (2.00, 36)]
for _c, (_t, _n_) in enumerate(_cj):
    _a, _b = 1.0 * _h3(_c, 51), .46 + .40 * H(_c, 52)
    for _k in range(_n_):
        j = len(LL_a); g = lambda q: (H(j, q) + H(j, q + 1) + H(j, q + 2) - 1.5) / 1.5
        LL_a.append(dict(t=_t + .20 * H(j, 61) ** 2, v=26 + 34 * H(j, 62), a=.55 * _a + .62 * g(63), b=max(.16, _b + .46 * g(66)), o=[1.0 * _h3(j, 69), -1.2 - .5 * H(j, 70), 3.4 * _h3(j, 71)], r=[H(j, 72) * 6.3, H(j, 73) * 6.3, H(j, 74) * 6.3], w=[16 * _h3(j, 75), 7 * _h3(j, 76), 16 * _h3(j, 77)], s=.62 + .75 * H(j, 78) ** 1.6, q=H(j, 79) * 6.3))
def lluvia_a(t, B):
    for L in LL_a:
        y = t - L["t"]
        if y <= 0: continue
        d = L["v"] * y * (1 - .35 * math.exp(-y * 3)); ab = d * (.55 + .45 * min(1, d / 14)); w = 1.1 * math.sin(y * 3.1 + L["q"]) * min(1, d / 14); x0 = av(*L["o"])
        p = [x0[i] + EJ_a[i] * d + RJ_a[i] * (L["a"] * ab + w) - UJ_a[i] * (L["b"] * ab - .6 * w) for i in range(3)]; z = pr(CAM, p)[2]
        if z < 1.6: continue
        B.append(r3(p) + [round(L["r"][i] + L["w"][i] * y, 3) for i in range(3)] + [round(L["s"] * (1 + 2.4 * min(1, d / 11)) * min(1, .25 + y * 5), 3)])
def bots1_a(t, s):
    B = []
    for K in ROZ_a: pasa_a(B, t, K)
    if t < 1.15:      # lo que sale de la caja: las del fotograma 0 y las que va soltando; se abren y pasan por los lados de la cámara
        _, F_, R_, U_ = ejes(C0_a)[:4]
        for j in range(15 + 40):
            if j in (10, 14): continue      # estas dos son de las que rozan
            if j < 15: q = CH0_a[j]; t0 = 0; w = un(C0_a, *q[:3]); an, inc = q[3], q[4]
            else: t0 = .03 + (j - 15) * .019; w = un(C0_a, 690 + 210 * H(j, 1), 960 + 50 * H(j, 2), 2.5); an, inc = 180 + 200 * _h3(j, 3), 50 * _h3(j, 4)
            y = t - t0
            if y < 0: continue
            la = (1 if H(j, 5) > .42 else -1) * (.34 + .9 * H(j, 7)); ba = -.10 - .9 * H(j, 8); v = [(C0_a[i] + R_[i] * la + U_[i] * ba - w[i]) * (.95 + .8 * H(j, 6)) for i in range(3)]; w = [w[0] + v[0] * y, w[1] + v[1] * y - 3.0 * y * y, w[2] + v[2] * y]
            if pr(CAM, w)[2] > .26: B.append(r3(w) + [round(v, 4) for v in giroM_a(C0_a, an + 620 * _h3(j, 11) * y, inc + 200 * y * _h3(j, 12), 400 * _h3(j, 13) * y)] + [1])
    if .44 < t < T2A_a + .1: lluvia_a(t, B)
    if 1.0 < t < T2A_a + .2:      # capa de en medio: caen CON la cámara, a 3–9 m, cada una dando tumbos a su aire
        en = ss(1.0, 1.45, t); sa = ss(T1C_a - .05, T2A_a + .1, t)
        for j in range(17):
            z = 3.0 + 7.5 * H(j, 81) ** 1.3; ve = 130 + 330 * H(j, 82); x = -60 + 1200 * H(j, 83) + 60 * math.sin(t * 1.7 + j) + 90 * _h3(j, 84) * (t - 1.5) * 2; y = 1130 + ((H(j, 85) * 1150 + t * ve) % 1150) + 1000 * (1 - en) - 2600 * sa
            B.append(r3(un(CAM, x, y, z)) + [round(v, 4) for v in giroM_a(CAM, 360 * H(j, 86) + 520 * _h3(j, 87) * t, 70 * math.sin(t * 2.2 * (1 + H(j, 88)) + j), 260 * _h3(j, 89) * t)] + [1.25])
    if T1C_a + .1 < t < T2B_a + .3:      # las que siguen cayendo alrededor de la protagonista, hacia la selva: cerca, lejos y puntitos
        e = -2300 * (1 - ss(T1C_a + .1, T2A_a + .12, t)) + 3600 * ss(T2B_a - .06, T2B_a + .22, t) ** 1.4
        for j in range(40):
            z = 2.6 + 30 * H(j, 91) ** 1.5; x = 1240 * H(j, 92) - 80; y = (2150 * H(j, 93) - 150 * (t - 3) * (1.3 if j % 3 else -.5)) % 2150 - 115
            if z < 9 and 230 < x < 850: x += 420 if x > 540 else -420
            B.append(r3(un(CAM, x + 30 * math.sin(t * 2 + j), y + e * (1.15 - .02 * z), z)) + [round(v, 4) for v in giroM_a(CAM, 360 * H(j, 94) + 420 * _h3(j, 95) * t, 50 * math.sin(t * 2.6 + 2 * j), 200 * _h3(j, 96) * t)] + [1])
    if T2B_a < t < T2B_a + .46:      # la cámara sube atravesando la lluvia
        k = min(1, (t - T2B_a) / .07) * (1 - ss(T2B_a + .38, T2B_a + .46, t))
        for j in range(74):
            d = ((H(j, 21) - t * 2.5) % 1) * 34 + .7; a = H(j, 22) * 6.283; ra = .34 + 5.5 * H(j, 23) ** 1.5; B.append(r3([CAM[i] + ejes(CAM)[1][i] * d + ejes(CAM)[2][i] * math.cos(a) * ra + ejes(CAM)[3][i] * math.sin(a) * ra for i in range(3)]) + [round(v, 4) for v in giroM_a(CAM, 180 + 160 * _h3(j, 24), -50 + 50 * H(j, 25), 300 * H(j, 26))] + [round(k * min(1, (34.7 - d) / 6) * (1 + .5 * H(j, 27)), 3)])
    # las que se salen de las cajas por el hueco, por los dos lados y a tandas
    for c, (t0, x0, n) in enumerate(((SUE_a + .40, -.62, 12), (HUN_a + .05, .62, 7), (TUU_a - .05, -.62, 7), (TIR_a + .12, .62, 20))):
        for j in range(n):
            y = t - t0 - .045 * j - .03 * H(j, 30 + c)
            if 0 <= y < .9: sg = 1 if x0 < 0 else -1; w = av(x0 * (1 - .25 * H(j, 31 + c)) + sg * y * (.3 + .9 * H(j, 32 + c)), -.72 + (.9 + .9 * H(j, 37 + c)) * y - 4.9 * y * y, -2.35 + .2 * H(j, 33 + c) + 1.7 * y * (.35 + H(j, 34 + c))); B.append(r3(w) + [round(H(j, 35 + c) * 6 + y * 9 * _h3(j, 38 + c) * 2, 3), round(H(j, 36 + c) * 6, 3), round(y * 8 * (H(j, 39 + c) + .3), 3), 1])
    for K in ROZ2_a: pasa_a(B, t, K)
    if F2_a - .05 < t < SEN_a + .2:      # el bandazo: botellas rodando por el aire dentro de la bodega mientras la cámara gira
        for j in range(16):
            y = t - F2_a - .25; w = av(-1.02 + 1.5 * H(j, 41) ** 1.6 + .5 * y * (H(j, 42)), -.75 + 1.5 * H(j, 43) + (1.3 + H(j, 44)) * y - 4.2 * y * abs(y), -1.7 + 2.7 * H(j, 45) + .9 * y)
            if abs(w[1] - AV[1]) < 2.2 and pr(CAM, w)[2] > .3: B.append(r3(w) + [round(H(j, 46) * 6 + 13 * _h3(j, 47) * t, 3), round(H(j, 48) * 6, 3), round(H(j, 49) * 6 + 13 * _h3(j, 50) * t, 3), 1])
    if t > CAE_a:      # y abajo van cayendo otras con ella
        u = lin(CAE_a, T_2, t); e = ss(.03, .12, u) * (1 - ss(.74, .92, u))
        for j in range(26):
            z = 2.4 + 16 * H(j, 101) ** 1.4; x = 1300 * H(j, 102) - 110; y = 2100 * H(j, 103) - 90 + 260 * (u - .5) * (1 if j % 2 else -1.4); x += (260 if x > 540 else -260) * (z < 5)
            if e > .02: B.append(r3(un(CAM, x, y + 1500 * (1 - ss(.03, .22, u)) - 2600 * ss(.72, .92, u), z)) + [round(v, 4) for v in giroM_a(CAM, 360 * H(j, 104) + 500 * _h3(j, 105) * t, 60 * math.sin(t * 4 + j), 300 * _h3(j, 106) * t)] + [1])
    amb(s, botellas=B[:700])
    prota_a(t, s)
# pasadas dentro del avión: al volcarse las cajas, tres vienen a la cámara; y dos en el latigazo hacia él
ROZ2_a = [[(CAE_a + .05, 900, -300, 1.6, 200, -20, 0), (CAE_a + .14, 930, 700, .75, 260, 0, 60), (CAE_a + .24, 900, 1500, .50, 330, 20, 110), (CAE_a + .34, 1300, 2900, .4, 390, 20, 150)],
    [(CAE_a + .22, -100, -400, 2.2, 160, -20, 0), (CAE_a + .36, 130, 600, 1.1, 80, 10, 70), (CAE_a + .48, 120, 1500, .7, 10, 20, 120), (CAE_a + .58, -300, 2900, .5, -50, 20, 150)],
    [(SUE_a + .46, 120, 1330, 1.5, 120, 0, 0), (SUE_a + .66, 260, 1230, .70, 210, 30, 50), (SUE_a + .82, 200, 1450, .40, 280, 30, 80), (SUE_a + .98, -400, 2500, .33, 340, 10, 100)],
    [(TIR_a + .14, 960, 1300, 1.7, 240, 0, 0), (TIR_a + .34, 860, 1250, .85, 130, 30, 60), (TIR_a + .52, 800, 1480, .46, 30, 34, 110), (TIR_a + .68, 760, 2700, .33, -40, 20, 140)],
    [(BAS_a + .02, 180, 1900, 1.1, 30, 0, 0), (BAS_a + .18, 230, 1690, .62, -60, 20, 60), (BAS_a + .32, 130, 1880, .46, -110, 20, 90), (BAS_a + .46, -500, 2500, .36, -170, 0, 110)],
    [(F2_a + .03, -500, 1500, .8, 60, 10, 0), (F2_a + .15, 120, 1180, .62, 120, 20, 50), (F2_a + .28, 640, 1230, .56, 190, 30, 100), (F2_a + .42, 1500, 1700, .5, 270, 20, 150)],
    [(F2_a + .16, -400, 500, 1.1, 200, 0, 0), (F2_a + .30, 260, 560, .95, 270, 20, 60), (F2_a + .42, 820, 820, .9, 330, 20, 110), (F2_a + .56, 1700, 1500, .8, 400, 10, 160)]]
# ================= LA PROTAGONISTA: entra rozando, enseña la etiqueta en «cerveza», se da la vuelta en «vacías», dos sacudidas y la última gota =================
GIR_a = VAC_a - .03      # empieza a darse la vuelta
SA1_a, SA2_a = VAC_a + .20, VAC_a + .33      # las dos sacudidas
GOT_a = VAC_a + .40      # se desprende la última gota
PK_a = [(T1C_a - .10, 1500, 2700, 1.0), (T1C_a + .12, 900, 1300, .50), (CER_a - .04, 575, 800, .345), (CER_a + .18, 545, 780, .41), (CER_a + .46, 560, 800, .66), (VAC_a - .08, 545, 800, .72), (VAC_a + .16, 560, 735, .75), (T2B_a - .10, 560, 730, .74), (T2B_a + .02, 600, 1100, .72), (T2B_a + .16, 760, 4200, .72)]
AK_a = [(T1C_a - .10, [-250, -20, -60]), (T1C_a + .12, [-95, 20, -30]), (CER_a - .04, [-16, 10, -4]), (CER_a + .18, [-2, 4, 4]), (CER_a + .40, [15, 6, 60]), (CER_a + .68, [-9, 10, 176]), (GIR_a - .05, [-24, 6, 184]), (VAC_a + .11, [190, 12, 176]), (SA1_a, [184, 14, 180]), (T2B_a, [187, 16, 184]), (T2B_a + .16, [215, 30, 190])]
def prota_a(t, s):
    if PK_a[0][0] < t < PK_a[-1][0]:
        an, inc, sp = kl(t, AK_a); tr = sum(h * math.sin(pi * lin(a, a + .13, t)) for a, h in ((SA1_a, 95), (SA2_a, 120)))      # cada sacudida: sube y baja de golpe
        B_ = enC_a(CAM, PK_a, t); q = pr(CAM, B_); B_ = un(CAM, q[0], q[1] - tr, q[2]); G_ = giroM_a(CAM, an, inc, sp)
        a = rad(an + 16 * math.sin((t - CER_a) * 9) * math.exp(-max(0, t - CER_a - .1) * 1.5) * (t < GIR_a)); yl = kl(t, [(T1C_a - .10, -.172), (GIR_a, -.172), (VAC_a + .06, -.06), (VAC_a + .11, .10), (VAC_a + .24, .215), (99, .215)]); liq = [round(-math.sin(a), 4), round(math.cos(a), 4), 0, round((math.cos(a) if t > GIR_a else abs(math.cos(a))) * yl - .050 * abs(math.sin(a)), 4)]
        amb(s, botella=dict(p=r3(B_), r=[round(v, 4) for v in G_], liq=liq if t < VAC_a + .24 else None))
        _, F_, R_, U_ = ejes(CAM)[:4]; b = rad(inc); aa = rad(an); d = [math.cos(b) * (R_[i] * math.sin(aa) + U_[i] * math.cos(aa)) - F_[i] * math.sin(b) for i in range(3)]; bo = [B_[i] + d[i] * .212 for i in range(3)]; g = []; gi = lambda a=0: [round(v, 4) for v in giroM_a(CAM, a)]
        for j in range(9):      # el chorrito: lo poco que quedaba sale de golpe
            y = t - VAC_a - .12 - .016 * j
            if 0 <= y < .5: w = [bo[i] + d[i] * (.25 + .5 * H(j, 7)) * y - U_[i] * 2.6 * y * y + R_[i] * .34 * _h3(j, 8) * y - F_[i] * .30 * H(j, 9) * y for i in range(3)]; g.append(r3(w) + [round(.024 + .022 * H(j, 10), 4), gi(24 * _h3(j, 8))])
        if t >= GOT_a - .16:      # la última: se hincha en la boca, se estira, cae y viene a la cámara
            y = t - GOT_a
            if y < 0: k = lin(GOT_a - .16, GOT_a, t); z0 = .030 * k + .008; w = [bo[i] - U_[i] * (.012 + .016 * k * k) for i in range(3)]; g.append(r3(w) + [round(z0, 4), gi(4 * math.sin(t * 30))])
            elif t < T2B_a + .12: m = pr(CAM, bo); g.append(r3(enC_a(CAM, [(GOT_a, m[0], m[1] + 60, m[2] - .02), (GOT_a + .09, 560, 1275, .58), (T2B_a - .08, 548, 1020, .33), (T2B_a - .01, 545, 980, .29), (T2B_a + .03, 555, 1120, .285), (T2B_a + .12, 700, 3600, .30)], t)) + [round(kl(t, [(GOT_a, .038), (GOT_a + .09, .055), (T2B_a - .08, .145), (T2B_a, .18), (T2B_a + .12, .175)]), 4), gi(5 * math.sin(t * 22))])
        amb(s, gotas=g)
    elif LAN_a <= t < T_2:
        y = t - LAN_a; h = av(.27 + .42, .66, 1.18); w = [h[0] - .5 * y, h[1] + 2.4 * y - 6 * y * y, h[2] - 3.4 * y]; u = lin(CAE_a, T_2, t); k = ss(LAN_a + .10, LAN_a + .27, t); q = un(CAM, 560 + 130 * math.sin(u * 7), lerp(620, 900, u) + 2600 * lin(.80, 1, u) ** 2, kl(u, [(0, 1.5), (.35, 1.25), (.62, .95), (1, 1.0)])); amb(s, botella=dict(p=r3(mix(w, q, k)), r=[round(v, 4) for v in giroM_a(CAM, 20 + 800 * y, 24 * math.sin(y * 9), 120 * y)]))
# ================= TRAMO 1: EL CAPITÁN =================
VOL_a = av(.0, -.02, -4.45)
def gvol_a(t): y = t - SUE_a; return 11 * math.sin(t * 9) * (1 - ss(SUE_a - .05, SUE_a, t)) + (0 if y < 0 else 900 * (1 - math.exp(-y * 1.1)) + 30 * math.sin(y * 3))
M3_a = un(C3_a, 92, 500, 2.9)
def capitan1_a(t, s):
    if not T2B_a + .34 < t < V3_a + .22: return
    g = rad(gvol_a(t)); wl = lambda d: [VOL_a[0] + d * .165 * math.cos(g), VOL_a[1] - d * .165 * math.sin(g), VOL_a[2]]; R0 = SUE_a + .16
    f, lg, w, v = va('ca', t, [(R0, 0, -4.72), (R0 + .16, .36, -4.72), (R0 + .30, .44, -4.25), (NOS_a - .10, .16, -2.92), (YTU_a, .16, -2.92), (YTU_a + .22, .04, -2.84), (F2_a, .07, -2.84), (F2_a + .2, .04, -2.80)], 190, 130)
    y = -.86 - .24 * ss(-4.66, -4.50, f[1]) + .20 * hop((t - SUE_a + .02) / .22) + .09 * hop((t - BAS_a) / .16) + .07 * hop((t - BAS_a - .24) / .15); fo = av(f[0], y, f[1]); bl, br = (-.56, 1.42 + .26 * w), (.56, 1.42 - .26 * w)      # corre con los brazos abiertos, haciendo equilibrio
    # una mano por gesto y gestos largos: agarrado a la cuaderna con la izquierda, la derecha cuenta; en «barcos», las dos a la gorra; en «tú», el dedo; en «basura», los dos puños abajo
    L_ = [(0, anca(wl(-1))), (SUE_a, (-.56, 1.62)), (R0 + .10, bl), (NOS_a - .16, anca(M3_a)), (BAR_a - .06, (-.56, 1.36)), (BAR_a + .04, (-.36, 1.80)), (YTU_a - .06, (-.52, 1.20)), (TIR_a - .02, (-.46, .98)), (BAS_a - .10, (-.56, 1.36)), (BAS_a + .07, (-.60, .72)), (BAS_a + .34, (-.50, 1.10))]
    R_ = [(0, anca(wl(1))), (SUE_a, (.56, 1.66)), (R0 + .10, br), (NOS_a - .10, (.62, 1.36)), (HUN_a + .04, (.66, .84)), (BAR_a - .08, (.60, 1.34)), (BAR_a + .03, (.36, 1.82)), (YTU_a - .02, (.64, 1.34)), (TUU_a + .02, (.72, 1.04)), (TIR_a + .10, (.60, .70)), (TIR_a + .30, (.66, .92)), (BAS_a - .08, (.62, 1.30)), (BAS_a + .07, (.58, .80)), (BAS_a + .32, (.56, 1.26)), (BAS_a + .42, (.34, 1.70))]
    pj(s, 'ca', 'ca', fo, dict(rap=1.15, c=[(0, "k_preocupado"), (SUE_a - .03, "k_susto"), (NOS_a - .1, "k_histerico"), (BAR_a, "k_panico"), (YTU_a - .03, "k_rabia"), (BAS_a - .02, "k_histerico"), (F2_a + .05, "k_rabia")], L=L_, R=R_, lk=[(0, (-.3, -.3)), (CAP_a + .12, (.3, .1)), (SUE_a, (0, .2)), (HUN_a, (.2, -.7)), (BAR_a, (0, .1)), (YTU_a, (.3, -.2)), (TIR_a, (.2, -.9)), (BAS_a, (0, .1))], ti=[(0, -6), (CAP_a + .10, 6), (SUE_a, -8), (NOS_a, 6), (HUN_a + .05, -5), (BAR_a, 8), (YTU_a, -8), (TIR_a + .1, 7), (BAS_a + .05, -7), (F2_a, 5)], le=[(0, 3), (CAP_a + .14, -4), (SUE_a, -7), (R0 + .06, 9), (NOS_a - .1, -5), (HUN_a + .1, 6), (BAR_a, -6), (YTU_a + .02, 7), (TIR_a + .12, 4), (BAS_a + .05, -6), (F2_a, 3)], imp=[(SUE_a + .22, .5), (HUN_a + .12, .5), (BAS_a + .16, .7), (BAS_a + .40, .5)], b=[(NOS_a, tw(2, "barcos", 0, True)), (YTU_a, ult(2))]), legs=lg or dict(hip=[0, 10], L=[-60, 0], R=[90, 0], rotL=0, rotR=0, kneeOut=.3), noContacto=1, buf=round(.75 + .25 * math.sin(t * 6), 2), oL=NADA, oR=NADA, libre=[[*M3_a, .25]] if NOS_a - .1 < t < BAR_a + .1 else None)
    suelto(s, 'columna', 'columna', VOL_a, 0, 1, plano=1, zBias=0); suelto(s, 'volante', 'volante', [VOL_a[0], VOL_a[1], VOL_a[2] + .03], gvol_a(t), 1, plano=1, zBias=.1)
def cajas1_a(t):      # con el avión ladeado, las cajas resbalan y se asoman al hueco
    k = ss(SUE_a + .15, SUE_a + .55, t) + .06 * golpe(t, SUE_a + .55, 7, 20); v = ss(TIR_a - .15, TIR_a + .18, t); w = .03 * math.sin(t * 5); b = bache_a(t, [F2_a + .14, V3_a + .10], .10)
    return [dict(p=[.84, -1.10, -3.55], r=[0, -.25, 0]), dict(p=[.80 - .1 * k, -.73, -3.60], r=[0, .15 + .2 * k, 0]), dict(p=[-.86 + .05 * k, -1.10, -3.9], r=[0, .2, 0]), dict(p=[-.80 + .18 * k, -1.10 + .20 * k, -3.0 + .65 * k], r=[.35 * k, .2 + .3 * k, .42 * k + w * k]), dict(p=[.78 - .12 * k, -1.10 + .08 * k + .12 * v, -2.75 + .55 * k], r=[-.45 * k + .55 * v, -.35 * k, -.30 * k - .4 * v]),
            dict(p=[-.72, -1.02, 2.95], r=[0, .3, 0], v=1), dict(p=[.80, -1.02, 3.2], r=[0, -.3, 0]), dict(p=[.78, -.65, 3.22], r=[0, .1, 0], v=1), dict(p=[-.10, -1.02, 3.7], r=[0, .15, 0]),
            dict(p=[-1.0, -.90 + b, -.95], r=[0, pi / 2 + .06, .05]), dict(p=[-1.0, -.90 + .7 * b, .05], r=[0, pi / 2 - .10, .04]), dict(p=[-.98, -.53 + 1.6 * b, -.55], r=[2 * b, pi / 2 + .16, .05 + b]), dict(p=[-1.0, -.90 + b, -1.86], r=[0, pi / 2 + .03, .05]), dict(p=[-.99, -.53 + 1.4 * b, -1.50], r=[b, pi / 2 - .08, .05 + b])]      # estas cinco, estibadas contra la pared izquierda: lo que se ve en el latigazo
L0_a, L1_a, L3_a = lunaEn(C0_a, 1010, 590, 1.35), lunaEn(C1_a, 640, 470, 3.6), lunaEn(C3_a, 600, 660, 1.5)
NU0_a = [un(C0_a, x, y, z) + [w, o, k, c] for x, y, z, w, o, k, c in [(250, 1600, 230, 200, .9, 0, '#4f74c4'), (880, 1690, 210, 210, .9, 1, '#5a80cc'), (560, 1850, 170, 210, .95, 2, '#7296de'), (60, 1880, 140, 130, .95, 3, '#84a8ea'), (1040, 1890, 130, 120, .95, 0, '#84a8ea')]]
_c25 = CAM1_a(T1C_a + .13); NU2_a = [un(_c25, x, y, z) + [w, o, k, c] for x, y, z, w, o, k, c in [(100, 1050, 150, 130, 1, 0, '#7f9fe0'), (980, 900, 170, 150, 1, 1, '#8fb0f0'), (560, 1180, 120, 110, 1, 2, '#7296de'), (1200, 1280, 110, 110, 1, 3, '#8fb0f0'), (-60, 1420, 90, 90, .95, 1, '#9cbcf6'), (640, 1560, 80, 70, .9, 0, '#8fb0f0'), (300, 760, 190, 150, 1, 3, '#6f93dc')]]      # banco de nubes que se atraviesa al volcarse hacia abajo
_c26 = CAM1_a(T2B_a + .20); NU6_a = [un(_c26, x, y, z) + [w, .95, k, c] for x, y, z, w, k, c in [(60, 300, 150, 120, 0, '#7f9fe0'), (1040, 520, 170, 130, 1, '#8fb0f0'), (80, 1500, 140, 120, 2, '#7f9fe0'), (1000, 1700, 150, 120, 3, '#8fb0f0'), (560, 20, 200, 130, 1, '#6f93dc')]]
def NU1_a(t):      # jirones que la cámara va dejando atrás mientras cae: suben por los lados
    L_ = []
    for j, (k0, x, y, z, w, c) in enumerate([(1.25, -500, 1500, 34, 26, '#8fb0f0'), (1.55, 1500, 1350, 40, 30, '#7f9fe0'), (1.95, -300, 1750, 30, 26, '#9cbcf6'), (2.35, 1300, 1700, 34, 30, '#8fb0f0'), (2.6, 200, 2000, 36, 34, '#9cbcf6')]): L_.append(r3(un(CL_a(k0), x, y, z)) + [w, .62, j % 4, c])
    return L_
NU3_a = [un(C3_a, x, y, 90) + [90, .9, i, '#6f93dc'] for i, (x, y) in enumerate([(200, 1750), (620, 1850), (1000, 1760)])]
V4M_a = V8(av(-.06, .34, -1.6), av(-.05, .15, 2.8), 53); NU4_a = [un(V4M_a, x, y, 80) + [w, .95, i, c] for i, (x, y, w, c) in enumerate([(150, 1700, 70, "#5f86d8"), (900, 1720, 76, "#4f74c4"), (520, 1840, 80, "#7296de"), (1000, 1900, 60, "#84a8ea"), (60, 1910, 60, "#84a8ea")])]
NU5_a = [[-9, 300, 6, 20, .8, 2, '#8fb0f0'], [12, 288, 16, 26, .85, 0, '#7f9fe0'], [-16, 276, 22, 30, .8, 3, '#8fb0f0'], [14, 250, 30, 30, .8, 1, '#9cbcf6'], [-34, 262, -6, 60, .75, 0, '#7f9fe0'], [40, 236, 2, 70, .8, 1, '#8fb0f0'], [-16, 196, -26, 44, .7, 2, '#9cbcf6'], [30, 160, -14, 46, .7, 3, '#8fb0f0'], [-30, 128, -8, 40, .6, 1, '#9cbcf6'], [20, 100, -22, 30, .5, 0, '#9cbcf6']]      # las de la caída a la base
_c39 = CAI_a(CAE_a + .05); NU5_a += [un(_c39, x, y, z) + [w, o, k, c] for x, y, z, w, o, k, c in [(260, 820, 150, 150, 1, 0, '#7f9fe0'), (860, 900, 140, 140, 1, 1, '#8fb0f0'), (560, 1080, 120, 110, .95, 2, '#9cbcf6'), (520, 430, 190, 210, 1, 3, '#7f9fe0'), (980, 560, 180, 190, 1, 1, '#8fb0f0')]]
def de_b_a(t, s, F_):      # lo que hay en la base lo ponen los de B, también mientras la cámara llega o se va
    for f in F_: f(t, s)
def mundo1_a(t, s):
    TB0 = T_2 - .40
    if t > TB0: de_b_a(t, s, FB2)
    e = s.ex; G = lambda K: kl(t, K); A_ = T1B_a; B_ = T2A_a; C_ = TSU_a; D_ = V3_a + .2; E_ = CAE_a + .1; Z = T_2
    lz = G([(0, [.55, .42, -.72]), (.6, [.55, .42, -.72]), (A_, [-.35, .30, -.80]), (T1C_a, [-.35, .30, -.80]), (B_, [-.45, .62, -.35]), (T2B_a, [-.45, .62, -.35]), (C_ - .1, [-.35, .35, -.85]), (F2_a, [-.35, .35, -.85]), (D_, [.35, .5, .6]), (E_, [.35, .5, .6]), (Z, [-.55, .62, .50])])
    lu = G([(0, L0_a), (.6, L0_a), (A_ - .08, L1_a), (T1C_a, L1_a), (B_, [-.72, .34, -.70, 1.6]), (T2B_a, [-.72, .34, -.70, 1.6]), (C_, L3_a), (Z - .4, L3_a), (Z, [-.30, .62, -1, .9])])
    p, r = bomba1_a(t); b = dict(avion=dict(p=AV, r=[0, 0, 0]), bomba=dict(p=r3(p), r=r3(r), cuelga=1.3), luzD=r3(lz), far=5000)
    num = dict(hemiI=[(0, 1.35), (.5, 1.35), (A_, 1.3), (T1C_a, 1.3), (B_, .55), (T2B_a, .55), (T2B_a + .12, 2.3), (T2B_a + .34, 2.0), (C_, 1.1), (E_, 1.1), (Z, e.get("hemiI", 1))], entI=[(0, .8), (A_, .9), (T1C_a, .9), (B_, 1), (T2B_a, 1), (T2B_a + .12, 3.2), (T2B_a + .32, 2.6), (C_, 1), (D_, .8), (E_, .8), (Z, e.get("entI", 1))], solI=[(0, 1), (T1C_a, 1), (B_, .75), (T2B_a, .75), (C_, 1), (E_, 1), (E_ + .15, 1.7), (TB0, 1.5), (Z, e.get("solI", 1))], azul=[(0, .12), (.5, .12), (A_, 1), (T2B_a, 1), (C_, .75), (D_, .55), (Z, .5)], lamp=[(0, 1.9), (.5, 1.9), (A_, 1), (C_, 1), (D_, 1.35), (Z, 1)], niebla=[(0, 6), (T1C_a, 6), (B_, 3.2), (T2B_a, 3.2), (C_, 6), (E_, 6), (Z - .15, 2.5), (Z, e.get("niebla", 1))], marI=[(0, 1), (T1C_a, 1), (B_, 1.1), (Z, 1)])
    b.update({k: round(G(K), 4) for k, K in num.items()}); b["luna"] = [round(v, 4) for v in lu] if t < TB0 else e.get("luna", lu)
    if 2.0 < t < T2B_a + .36 or t > CAE_a: b["selva"] = 1; b["base"] = 1 if t > CAE_a else 0
    if B_ - .3 < t < T2B_a + .25: b["somR"] = 120
    if T1B_a - .2 < t < T2A_a or T2B_a < t < C_ - .2 or CAE_a < t < Z - .30: b["dof"] = 0
    if T2A_a <= t <= T2B_a: b["foco"] = [6, 60, 1.6]
    b["nubesP"] = NU0_a if t < 1.0 else NU1_a(t) + (NU2_a if t > 2.2 else []) if t < T2A_a + .1 else NU6_a if T2B_a < t <= T2B_a + .36 else NU3_a if T2B_a + .36 < t < V3_a else NU4_a if V3_a <= t < CAE_a - .02 else NU5_a if t >= CAE_a else []
    if t > T2B_a: b["cajas"] = cajas1_a(t)
    if t > CAE_a + .12 and t < TB0: b["faroles"] = [[0, 1.5, 2.2 * ss(CAE_a + .12, CAE_a + .25, t) * (1 - ss(TB0 - .25, TB0, t)), 24], [-4.5, -3, 1.0 * (1 - ss(TB0 - .25, TB0, t)), 10], [4.8, -2, 1.0 * (1 - ss(TB0 - .25, TB0, t)), 10]]
    if t > Z - .25: b.pop("cajas", 0); b.pop("bomba", 0)
    amb(s, **b)
FA1 += [mundo1_a, bots1_a, basurero1_a, capitan1_a]
