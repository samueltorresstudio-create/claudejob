# escenas111_a.py — (lo carga escenas111.py con exec) PARTE A, EL AVIÓN: tramo 1 (frases 1-3), tramo 3 (frase 8), tramo 5 (frases 12-13). Todo nombre propio acaba en _a.
# ================= MOMENTOS =================
SEI_a, CER_a, VAC_a = tw(1, "seiscientas"), tw(1, "cerveza"), tw(1, "vacías")
V2_a, SUE_a, NOS_a, HUN_a, BAR_a, YTU_a, TIR_a, BAS_a, F2_a = ini(2), tw(2, "suelta"), tw(2, "nos"), tw(2, "hunden"), tw(2, "barcos"), tw(2, "y"), tw(2, "tirando"), tw(2, "basura"), ult(2)
V3_a, SEN_a, UNI_a, BOM_a, SOP_a, OTR_a, EST_a, DES_a = ini(3), tw(3, "sentado"), tw(3, "única"), tw(3, "bomba"), tw(3, "sopla"), tw(3, "otra"), tw(3, "esta"), tw(3, "desafina")
LAN_a = DES_a + .02      # suelta la botella por encima del hombro
CAE_a = LAN_a + .14      # la cámara se va detrás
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
def manoP_a(C, who, foot, q, lado):      # como mano(), pero para personajes con plano=1 → (dx, dy) en metros desde los pies
    H_, h, pi_ = MD[who]; a = pr(C, foot); S = a[3] * H_ / 1700; t = pr(C, q); _, _, r, u, _, _ = ejes(C); g = rad(math.degrees(math.atan2(r[1], u[1]))); dx, dy = t[0] - a[0], t[1] - a[1]; c, s = math.cos(-g), math.sin(-g); return ((dx * c - dy * s) / S * H_ / 1700, -(dx * s + dy * c) / S * H_ / 1700)
# ================= TRAMO 1: CÁMARA =================
C0_a = V8(av(.55, -6.15, -2.0), av(.02, -4.15, .25), 74, -7)      # F0
C1_a = V8(av(-16.5, -24.5, -22.5), av(-3.5, -7.4, 1.6), 60, 24)      # F1
C2_a = V8((6, 118, -60), (3.2, 30, -103), 56, 9)      # F2
C3_a = V8(av(-.15, -.62, .25), av(.10, -.38, -4.3), 62, 12)      # F3, 30 cm más adelante
T1B_a, T1C_a, T2A_a, T2B_a = SEI_a + .14, 2.42, CER_a + .48, VAC_a + .62      # llega a F1 · la deja · llega a F2 · la deja
TSU_a = V2_a + .56      # ya dentro de la cabina
def mv_a(v, d, l=None, f=0, r=0): l = d if l is None else l; return V8([v[i] + d[i] for i in range(3)], [v[3 + i] + l[i] for i in range(3)], v[6] + f, v[7] + r)
CAM1_a = KA_a([(0, C0_a), (.30, mv_a(C0_a, (-.10, -.22, -.12), (0, -.06, 0), 0, 2)), (.64, mv_a(C0_a, (-.55, -1.30, -.95), (-.12, -.35, -.15), 0, 7)), (T1B_a, C1_a), (T1C_a, mv_a(C1_a, (-.9, -3.6, -1.2), (.5, -1.5, .3), -2, -5)), (T2A_a, mv_a(C2_a, (-.3, 5, 2), None, 2, -3)), (T2B_a, mv_a(C2_a, (.3, -7, -1.5), None, -3, 5)),
    (T2B_a + .36, VA_a((1.2, 258, 7), -6, 80, 64, 0)), (TSU_a - .20, VA_a(av(-.12, -4.6, .75), -1, 70, 66, -5)), (TSU_a, VA_a(av(-.10, -.55, -1.15), 1, 8, 62, -3)), (SUE_a, VA_a(av(-.06, -.22, -1.55), 0, 1, 60, 2)), (NOS_a - .12, C3_a),
    (BAR_a + .1, mv_a(C3_a, (.10, .06, -.12), (.05, .12, 0), -2, -20)), (TIR_a + .1, mv_a(C3_a, (.02, .05, -.02), (.1, -.05, 0), 0, -6)), (F2_a + .02, mv_a(C3_a, (.12, .12, -.25), (.2, .1, 0), 1, -12)),
    (F2_a + .15, mv_a(C3_a, (.11, .16, -.45), (.5, .1, 0), 1, -13)), (V3_a + .24, VA_a(av(-.06, .22, -1.55), -181.6, -3, 58, -2)), (SEN_a + .1, VA_a(av(-.10, .34, -1.80), -180.8, -3.2, 54, 0)), (SOP_a + .05, VA_a(av(.05, .34, -1.50), -182, -1.5, 52, 2)), (EST_a + .1, VA_a(av(.08, .36, -1.22), -184, 1.5, 50, -2)), (CAE_a, VA_a(av(.05, .30, -1.24), -183, 0, 52, 0))])
def CAI_a(t):      # la caída del avión a la hamaca, detrás de la botella
    u = lin(CAE_a, T_2, t); A = CAM1_a(CAE_a); a, b = _ang(A), _ang(VISTA_2); b[3] = a[3] + (b[3] - a[3] + pi) % (2 * pi) - pi
    y = kl(u, [(0, a[1]), (.16, AV[1] - 1.9), (.30, 292)]) if u < .30 else math.exp(kl(u, [(.16, math.log(AV[1] - 1.9)), (.30, math.log(292)), (.62, math.log(60)), (.86, math.log(5.2)), (1, math.log(b[1]))]))
    x = kl(u, [(0, a[0]), (.4, .3), (1, b[0])]); z = kl(u, [(0, a[2]), (.18, AV[2] - .55), (.6, 4.5), (.85, 8.2), (1, b[2])]); ya = kl(u, [(0, a[3]), (.28, a[3]), (.84, b[3]), (1, b[3])]); e = kl(u, [(0, a[4]), (.13, rad(-66)), (.30, rad(-78)), (.66, rad(-66)), (.88, rad(-9)), (1, b[4])])
    f = kl(u, [(0, a[5]), (.4, 70), (.75, 66), (1, b[5])]); r = kl(u, [(0, a[6]), (.4, -14), (.75, 10), (1, b[6])]); return V8([x, y, z], [x + math.sin(ya) * math.cos(e) * 5, y + math.sin(e) * 5, z - math.cos(ya) * math.cos(e) * 5], f, r)
PLA1.append((0, 0, lambda t: CAM1_a(t) if t < CAE_a else CAI_a(t), {}))
# ================= TRAMO 1: LA BOMBA Y EL BASURERO =================
BAC_a = [V3_a + .22, SEN_a + .02, UNI_a + .12, BOM_a + .30, OTR_a + .30, EST_a + .14]      # baches: la bomba bota y él con ella
def bache_a(t, L, h=.05): return sum(h * hop((t - b) / .24) + h * .35 * hop((t - b - .24) / .16) for b in L if 0 <= t - b < .42)
def bomba1_a(t):
    y = kl(t, [(0, -4.62), (.62, -4.62), (T1B_a, -2.35), (T1C_a, -2.30), (T2B_a, -.70), (99, -.70)]); z = kl(t, [(0, 0), (T1C_a, 0), (T2B_a, 1.28), (99, 1.28)]); x = kl(t, [(0, 0), (T1C_a, 0), (T2B_a, .27), (99, .27)]); ry = pi + kl(t, [(0, .85), (T1C_a, .85), (T2B_a, .98), (99, .98)])
    return [x, y + bache_a(t, BAC_a), z], [.08 + .035 * math.sin(t * 2.7), ry + .03 * math.sin(t * 1.9), .03 * math.sin(t * 2.3 + 1)]
CJA_a, CJB_a = manoP_a(C0_a, 'bo', av(0, -5.06, .05), un(C0_a, 612, 905, 2.6), 'L'), manoP_a(C0_a, 'bo', av(0, -5.06, .05), un(C0_a, 888, 805, 2.6), 'R')
def basurero1_a(t, s):
    if T1C_a + .55 < t < F2_a - .1 or t > CAE_a + .30: return
    p, r = bomba1_a(t); salta = bache_a(t - .05, BAC_a, .12); f = av(p[0], p[1] - .44 + salta, p[2] + (.05 if t < 3 else -.02)); k = math.sin(t * 15); le = dict(MONTA); le["L"] = [-150 - 90 * salta * 5, -60 - salta * 520]; le["R"] = [150 + 90 * salta * 5, -60 - salta * 420]
    if t < 3:      # vuelca la caja a sacudidas y la tira cuando está vacía
        sac = .10 * math.sin(t * 24) * (t < .95); dx = lambda q, a, b: (q[0] + a, q[1] + b + sac)
        L_ = [(0, dx(CJA_a, 0, 0)), (.92, (-.70, 1.55)), (1.34, (-.62, 1.25)), (1.70, (-.50, 1.62)), (2.05, (-.66, 1.20))]; R_ = [(0, dx(CJB_a, 0, 0)), (.92, (.30, .9)), (1.34, (.62, 1.25)), (1.70, (.66, 1.02)), (2.05, (.50, 1.66))]
        n = max(0, 5 - int(t / .13)); c = pj(s, 'bo', 'bo', f, dict(rap=1.5, c=[(0, "k_burla"), (.55, "k_carcajada"), (T1C_a - .1, "k_burla")], L=L_, R=R_, lk=[(0, (.5, .7)), (.5, (.4, -.2))], ti=[(0, -9), (.30, 6), (.62, -8), (.95, 5)], le=[(0, 0), (.30, -4), (.62, 4), (.95, 0)]), legs=le, plano=1, noContacto=1, oL=O('caja', 1.12, -20 - 9 * math.sin(t * 24), n=n, inv=1) if t < .95 else NADA, oR=NADA)
        return
    L_ = [(0, (-.52, 1.02)), (SEN_a + .1, (-.40, .80)), (UNI_a - .05, (-.55, 1.20)), (BOM_a + .05, (-.42, .92)), (SOP_a - .08, (-.20, .98)), (SOP_a + .06, (.01, 1.235)), (OTR_a - .05, (-.06, 1.12)), (OTR_a + .07, (.01, 1.245)), (OTR_a + .36, (-.44, 1.30)), (OTR_a + .52, (-.45, 1.52)), (EST_a + .05, (-.40, 1.22)), (LAN_a - .20, (-.30, .86)), (LAN_a - .03, (-.50, 1.95)), (LAN_a + .18, (-.44, 1.10))]
    R_ = [(0, (.55, 1.20)), (SEN_a + .06, (.50, .52)), (SEN_a + .28, (.56, .90)), (UNI_a + .10, (.62, 1.45)), (BOM_a - .03, (.62, 1.25)), (BOM_a + .08, (.50, .50)), (BOM_a + .24, (.58, .74)), (BOM_a + .36, (.50, .50)), (SOP_a + .04, (.44, .93)), (OTR_a + .07, (.52, 1.16)), (OTR_a + .40, (.40, .90)), (EST_a + .03, (.52, 1.32)), (LAN_a - .05, (.44, .84))]
    pj(s, 'bo', 'bo', f, dict(rap=1.35, c=[(0, "k_contento"), (UNI_a, "k_pillo"), (SOP_a - .04, "k_beso"), (OTR_a + .30, "k_sospecha"), (EST_a - .02, "k_asco"), (LAN_a + .05, "k_deadpan")], L=L_, R=R_, lk=[(0, (0, 0)), (SEN_a, (.3, -.5)), (UNI_a, (0, .1)), (SOP_a, (0, 0)), (OTR_a + .32, (-.9, .3)), (EST_a + .05, (0, 0))], ti=[(0, -6), (SEN_a, 7), (UNI_a, -6), (BOM_a + .1, 6), (SOP_a, 3), (OTR_a, -7), (OTR_a + .34, -13), (EST_a + .05, 9), (EST_a + .2, -7), (LAN_a, 8)], le=[(0, 0), (SOP_a - .12, 5), (SOP_a + .08, -4), (OTR_a - .06, 6), (OTR_a + .08, -7), (OTR_a + .34, 0), (LAN_a - .18, 7), (LAN_a - .02, -9)], sq=[(0, 1), (SOP_a - .12, 1.04), (SOP_a + .08, .96), (OTR_a - .05, 1.05), (OTR_a + .08, .94), (OTR_a + .34, 1)], b=[(EST_a, ult(3))]), legs=le, noContacto=1, zBias=.75, oL=O('botella', 1.0, kl(t, [(0, -14), (SOP_a - .05, -8), (SOP_a + .1, 0), (OTR_a + .30, 0), (OTR_a + .5, 26), (EST_a + .1, 8), (LAN_a - .05, -40)])) if t < LAN_a else NADA, oR=NADA)
# ================= TRAMO 1: BOTELLAS =================
_r = random.Random(3); CH0_a = [(720, 1010, 2.5, 200, 0), (815, 985, 2.45, 160, 10), (900, 1030, 2.4, 232, -10), (680, 1100, 2.25, 130, 10), (785, 1110, 2.1, 190, 20), (985, 1110, 2.2, 60, 0), (725, 1270, 1.7, 235, 10), (880, 1290, 1.55, 160, 25), (1020, 1330, 1.7, 205, 0), (640, 1480, 1.35, 105, 10), (815, 1530, 1.15, 198, 30), (1000, 1560, 1.15, 130, 10), (590, 1790, .85, 168, 35), (925, 1830, .78, 222, 25)]
FI_a = []      # siete hileras, del vientre del avión a la cámara
for _c in range(7): FI_a.append((av((_c - 3) * .26, -1.9, -1.2 + .7 * (_c % 2)), un(C1_a, 540 + (_c - 3) * 62, 1010, 25), un(C1_a, 540 + (_c - 3) * 150, 1420, 11), un(C1_a, 540 + (_c - 3) * 235, 2250, 2.1 + .25 * abs(_c - 3))))
def bots1_a(t, s):
    B = []
    if t < 1.25:      # lo que sale de la caja: las 14 del fotograma 0 y las que va soltando
        for j in range(14 + 36):
            if j < 14: q = CH0_a[j]; t0 = 0; w = un(C0_a, *q[:3]); an, inc = q[3], q[4]
            else:
                t0 = .03 + (j - 14) * .020; w = un(C0_a, 690 + 210 * H(j, 1), 960 + 50 * H(j, 2), 2.5); an, inc = 180 + 120 * (H(j, 3) - .5), 20 * H(j, 4)
            y = t - t0
            if y < 0: continue
            v = [(C0_a[i] - w[i]) * (.9 + .5 * H(j, 6)) + (H(j, 7 + i) - .5) * 1.1 for i in range(3)]; w = [w[0] + v[0] * y - 2.2 * y * y, w[1] + min(0, v[1]) * y - 5.5 * y * y, w[2] + v[2] * y - 2.6 * y * y]
            if math.dist(w, CAM[:3]) > .42: B.append(r3(w) + [round(v, 4) for v in giroB(C0_a, an + (H(j, 11) - .5) * 560 * y, inc + 90 * y * (H(j, 12) - .3))] + [1])
    if .50 < t < 3.3:
        fr = lin(.50, T1B_a + .05, t); CF = C1_a if t <= T1B_a else CAM1_a(min(t, T1C_a))
        for c in range(7):
            a = FI_a[c][0]; m1, m2, fin = un(CF, 540 + (c - 3) * 62, 1010, 25), un(CF, 540 + (c - 3) * 150, 1420, 11), un(CF, 540 + (c - 3) * 235, 2300, 1.9 + .25 * abs(c - 3)); n = 36
            for i in range(n):
                u = ((i + .5 * (c % 2) + t * 7.5) % n) / n; u = u ** .92
                if u > fr * 1.05: continue
                w = [(1 - u) ** 3 * a[k] + 3 * u * (1 - u) ** 2 * m1[k] + 3 * u * u * (1 - u) * m2[k] + u ** 3 * fin[k] for k in range(3)]
                if math.dist(w, CAM[:3]) < .8: continue
                x, y, _, _ = pr(C1_a, w); q = pr(C1_a, av(0, -1.9, 0)); g = H(i * 7 + c, 5)
                B.append([round(v, 3) for v in w] + [round(v, 3) for v in giroB(C1_a, 184 - (c - 3) * 3 * u + 12 * math.sin(t * 5 + g * 6), 5 + 17 * g)] + [round(2.5 - 1.5 * u ** .8, 2)])
    if T1C_a < t < T2B_a + .5:      # las que caen a la vez que la cámara
        e = (1 - ss(T1C_a + .05, T2A_a + .05, t)) * -2300 + (t - 3.7) * 90 + 3600 * ss(T2B_a - .02, T2B_a + .34, t) ** 1.4
        for j, q in enumerate([(930, 330, 3.6, 205), (170, 1240, 4.2, 160), (890, 1330, 5.5, 215), (240, 300, 6.5, 190), (730, 1560, 8, 170), (980, 900, 9, 200), (100, 760, 10, 185), (560, 1640, 12, 195), (650, 210, 11, 180)]): B.append(bot(CAM, q[0] + 26 * math.sin(t * 2.2 + j), q[1] + e * (1.1 - .04 * q[2]) + 40 * math.sin(t * 1.7 + 2 * j), q[2], q[3] + 200 * (t - 3.7) * (H(j, 3) - .5) * 1.6, 12 * math.sin(t * 3 + j)))
    if T2B_a - .1 < t < V3_a + .2:      # la cámara sube entre las que siguen cayendo
        if T2B_a + .06 < t < TSU_a - .14:
            for j in range(46): d = ((H(j, 21) - t * 1.9) % 1) * 30 + 1.2; B.append(bot(CAM, 540 + 900 * (H(j, 22) - .5) * (1 + 2.4 / d), 960 + 1500 * (H(j, 23) - .5) * (1 + 2.4 / d), d, 185 + 50 * (H(j, 24) - .5), -60 + 40 * H(j, 25), min(1, (31.2 - d) / 5)))
        for t0, x0, n in ((SUE_a + .42, -.62, 9), (BAS_a - .42, .62, 14)):      # las que se salen de las cajas por el hueco
            for j in range(n):
                y = t - t0 - .05 * j
                if 0 <= y < .8: w = av(x0 * (1 - .25 * H(j, 31)) + (.5 if x0 < 0 else -.5) * y * (.6 + H(j, 32)), -.72 + .8 * y - 4.9 * y * y, -2.35 + .2 * H(j, 33) + 1.5 * y * (.5 + H(j, 34))); B.append(r3(w) + [round(H(j, 35) * 6 + y * 7, 3), round(H(j, 36) * 6, 3), round(y * 6, 3), 1])
    amb(s, botellas=B)
    # la protagonista
    if t < .5: k = t / .5; amb(s, botella=dict(p=r3(un(CAM, 250 - 900 * k * k, 1620 + 1500 * k * (.6 + k), .74)), r=giroB(CAM, 207 + 120 * k, 38)))
    elif T1C_a - .06 < t < T2B_a + .30:
        u = eo((t - T1C_a + .06) / .86, 3); x = lerp(860, 560, u) + 12 * math.sin(t * 2.3); y = lerp(-620, 770, u) + 14 * math.sin(t * 3.1) + 3200 * lin(T2B_a, T2B_a + .30, t) ** 2; an = 192 + 560 * (1 - eo((t - T1C_a - .05) / 1.15, 3)) + 7 * math.sin(t * 3.4) + sum(9 * golpe(t, VAC_a + d, 9, 30) for d in (.02, .30)); B_ = un(CAM, x, y, .74)
        amb(s, botella=dict(p=r3(B_), r=giroB(CAM, an, 14)))
        g = []; a = rad(an); mx, my = x + math.sin(a) * 520 * 1.02, y - math.cos(a) * 520 * 1.02; g0 = VAC_a - .22; g1 = VAC_a + .10
        if g0 < t: q = ss(g0, g1, t); y = max(0, t - g1); g.append(r3(un(CAM, mx - 18 * q - 40 * y, my + 40 * q + 900 * y + 2600 * y * y, .70)) + [round(.008 + .036 * q, 4), giroB(CAM, 8)])
        if g1 + .07 < t: y = t - g1 - .07; g.append(r3(un(CAM, mx - 20 * y, my + 14 + 500 * y + 2600 * y * y, .70)) + [.014, giroB(CAM, 8)])
        if my < 1600 and t < T2B_a + .1: amb(s, gotas=g)
    elif LAN_a <= t < T_2:
        y = t - LAN_a; h = av(.27 + .55, .62, 1.22); w = [h[0] - .35 * y, h[1] + 2.6 * y - 5.2 * y * y, h[2] + 1.9 * y]; u = lin(CAE_a, T_2, t); k = ss(LAN_a + .10, LAN_a + .42, t); q = un(CAM, 560 + 130 * math.sin(u * 7), lerp(620, 900, u) + 2600 * lin(.80, 1, u) ** 2, lerp(2.4, 1.15, u)); amb(s, botella=dict(p=r3(mix(w, q, k)), r=giroB(CAM, 20 + 900 * y, 20 * math.sin(y * 9))))
# ================= TRAMO 1: EL CAPITÁN =================
VOL_a = av(.0, -.02, -4.45); SU_a = av(0, 0, 0)[1]
def gvol_a(t): y = t - SUE_a; return 11 * math.sin(t * 9) * (1 - ss(SUE_a - .05, SUE_a, t)) + (0 if y < 0 else 900 * (1 - math.exp(-y * 1.1)) + 30 * math.sin(y * 3))
M3_a = un(C3_a, 92, 500, 2.9)
def capitan1_a(t, s):
    if not V2_a - .05 < t < V3_a + .22: return
    g = rad(gvol_a(t)); wl = lambda d: [VOL_a[0] + d * .165 * math.cos(g), VOL_a[1] - d * .165 * math.sin(g), VOL_a[2]]; R0 = SUE_a + .16
    f, lg, w, v = va('ca', t, [(R0, 0, -4.72), (R0 + .16, .36, -4.72), (R0 + .30, .44, -4.25), (NOS_a - .10, .16, -2.92), (YTU_a, .16, -2.92), (YTU_a + .22, .02, -2.85), (F2_a, .05, -2.85), (F2_a + .2, .02, -2.80)], 190, 130)
    y = -.86 - .24 * ss(-4.66, -4.50, f[1]) + .20 * hop((t - SUE_a + .02) / .22) + .09 * hop((t - BAS_a) / .16) + .07 * hop((t - BAS_a - .24) / .15); fo = av(f[0], y, f[1]); bl, br = bra(w * .8, .30, 1.2, .2)
    L_ = [(0, anca(wl(-1))), (SUE_a, (-.66, 1.90)), (R0 + .06, bl), (NOS_a - .16, anca(M3_a)), (HUN_a + .02, (-.50, 1.60)), (HUN_a + .16, (-.60, .62)), (BAR_a + .02, (-.42, 1.92)), (BAR_a + .34, (-.50, 1.66)), (YTU_a + .02, (-.34, .84)), (TIR_a - .03, (-.60, 1.50)), (TIR_a + .12, (-.66, .58)), (BAS_a - .06, (-.60, 1.40)), (BAS_a + .07, (-.70, .50)), (BAS_a + .28, (-.52, 1.56)), (F2_a + .02, (-.40, 1.90))]
    R_ = [(0, anca(wl(1))), (SUE_a, (.66, 1.95)), (R0 + .06, br), (NOS_a - .16, (.70, 1.30)), (HUN_a - .03, (.52, 1.62)), (HUN_a + .13, (.60, .60)), (BAR_a + .05, (.42, 1.90)), (BAR_a + .30, (.48, 1.72)), (YTU_a + .02, (.78, 1.10)), (TIR_a, (.72, 1.45)), (TIR_a + .16, (.62, .95)), (BAS_a - .04, (.66, 1.62)), (BAS_a + .07, (.60, .62)), (BAS_a + .30, (.66, 1.30)), (F2_a + .02, (.40, 1.92))]
    pj(s, 'ca', 'ca', fo, dict(rap=1.45, c=[(0, "k_preocupado"), (SUE_a - .03, "k_susto"), (NOS_a - .1, "k_histerico"), (BAR_a, "k_panico"), (YTU_a - .03, "k_rabia"), (BAS_a - .02, "k_histerico"), (F2_a + .05, "k_rabia")], L=L_, R=R_, lk=[(0, (-.3, -.3)), (SUE_a, (0, .2)), (HUN_a, (0, -.6)), (BAR_a, (0, .1)), (YTU_a, (.5, -.1)), (TIR_a, (-.2, -.7)), (BAS_a + .2, (.1, 0))], ti=[(0, -5), (V2_a + .35, 5), (SUE_a, -8), (NOS_a, 6), (HUN_a + .1, -6), (BAR_a, 7), (YTU_a, -8), (TIR_a + .1, 7), (BAS_a + .05, -7), (F2_a, 5)], le=[(0, 0), (V2_a + .3, 5), (SUE_a, -7), (R0 + .06, 9), (NOS_a - .1, -5), (HUN_a + .1, 6), (BAR_a, -6), (YTU_a + .02, 7), (TIR_a + .12, 4), (BAS_a + .05, -6), (F2_a, 3)], imp=[(SUE_a + .22, .5), (HUN_a + .12, .5), (BAS_a + .16, .7), (BAS_a + .40, .5)], b=[(NOS_a, ult(2))] if 0 else [(NOS_a, tw(2, "barcos", 0, True)), (YTU_a, ult(2))]), legs=lg or dict(hip=[0, 10], L=[-60, 0], R=[90, 0], rotL=0, rotR=0, kneeOut=.3), noContacto=1, buf=round(.75 + .25 * math.sin(t * 6), 2), oL=NADA, oR=NADA, libre=[[*M3_a, .25]] if NOS_a - .1 < t < HUN_a + .1 else None)
    suelto(s, 'columna', 'columna', VOL_a, 0, 1, plano=1, zBias=0); suelto(s, 'volante', 'volante', [VOL_a[0], VOL_a[1], VOL_a[2] + .03], gvol_a(t), 1, plano=1, zBias=.1 if t < SUE_a else .1)
def cajas1_a(t):      # con el avión ladeado, las cajas resbalan y se asoman al hueco
    k = ss(SUE_a + .15, SUE_a + .55, t) + .06 * golpe(t, SUE_a + .55, 7, 20); v = ss(BAS_a - .55, BAS_a - .25, t); w = .03 * math.sin(t * 5)
    return [dict(p=[.84, -1.10, -3.55], r=[0, -.25, 0]), dict(p=[.80 - .1 * k, -.73, -3.60], r=[0, .15 + .2 * k, 0]), dict(p=[-.86 + .05 * k, -1.10, -3.9], r=[0, .2, 0]), dict(p=[-.80 + .18 * k, -1.10 + .20 * k, -3.0 + .65 * k], r=[.35 * k, .2 + .3 * k, .42 * k + w * k]), dict(p=[.78 - .12 * k, -1.10 + .08 * k + .12 * v, -2.75 + .55 * k], r=[-.45 * k + .55 * v, -.35 * k, -.30 * k - .4 * v]),
            dict(p=[-.72, -1.02, 2.95], r=[0, .3, 0], v=1), dict(p=[.80, -1.02, 3.2], r=[0, -.3, 0]), dict(p=[.78, -.65, 3.22], r=[0, .1, 0], v=1), dict(p=[-.10, -1.02, 3.7], r=[0, .15, 0])]
L0_a, L1_a, L3_a = lunaEn(C0_a, 1010, 590, 1.35), lunaEn(C1_a, 640, 470, 3.6), lunaEn(C3_a, 600, 660, 1.5)
NU0_a = [un(C0_a, x, y, z) + [w, o, k, c] for x, y, z, w, o, k, c in [(250, 1600, 230, 200, .9, 0, '#4f74c4'), (880, 1690, 210, 210, .9, 1, '#5a80cc'), (560, 1850, 170, 210, .95, 2, '#7296de'), (60, 1880, 140, 130, .95, 3, '#84a8ea'), (1040, 1890, 130, 120, .95, 0, '#84a8ea')]]
NU3_a = [un(C3_a, x, y, 90) + [90, .9, i, '#6f93dc'] for i, (x, y) in enumerate([(200, 1750), (620, 1850), (1000, 1760)])]
V4M_a = V8(av(-.06, .34, -1.6), av(-.05, .15, 2.8), 53); NU4_a = [un(V4M_a, x, y, 80) + [w, .95, i, c] for i, (x, y, w, c) in enumerate([(150, 1700, 70, "#5f86d8"), (900, 1720, 76, "#4f74c4"), (520, 1840, 80, "#7296de"), (1000, 1900, 60, "#84a8ea"), (60, 1910, 60, "#84a8ea")])]
def de_b_a(t, s, F_):      # lo que hay en la base lo ponen los de B, también mientras la cámara llega o se va
    for f in F_:
        f(t, s)
def mundo1_a(t, s):
    TB0 = T_2 - .40
    if t > TB0: de_b_a(t, s, FB2)
    e = s.ex; G = lambda K: kl(t, K); A_ = T1B_a; B_ = T2A_a; C_ = TSU_a; D_ = V3_a + .2; E_ = CAE_a + .1; Z = T_2
    lz = G([(0, [.55, .42, -.72]), (.7, [.55, .42, -.72]), (A_, [-.35, .30, -.80]), (T1C_a, [-.35, .30, -.80]), (B_, [-.45, .62, -.35]), (T2B_a, [-.45, .62, -.35]), (C_, [-.35, .35, -.85]), (F2_a, [-.35, .35, -.85]), (D_, [.35, .5, .6]), (E_, [.35, .5, .6]), (Z, [-.55, .62, .50])])
    lu = G([(0, L0_a), (.6, L0_a), (A_ - .1, L1_a), (T1C_a, L1_a), (B_, [-.72, .34, -.70, 1.6]), (T2B_a, [-.72, .34, -.70, 1.6]), (C_, L3_a), (Z - .4, L3_a), (Z, [-.30, .62, -1, .9])])
    p, r = bomba1_a(t); b = dict(avion=dict(p=AV, r=[0, 0, 0]), bomba=dict(p=r3(p), r=r3(r), cuelga=1.3), luzD=r3(lz), far=5000)
    num = dict(hemiI=[(0, 1.35), (.5, 1.35), (A_, 1.3), (T1C_a, 1.3), (B_, .42), (T2B_a, .42), (C_, 1.1), (E_, 1.1), (Z, e.get("hemiI", 1))], entI=[(0, .8), (A_, .9), (T1C_a, .9), (B_, 1), (T2B_a, 1), (C_, 1), (D_, .8), (E_, .8), (Z, e.get("entI", 1))], solI=[(0, 1), (T1C_a, 1), (B_, .62), (T2B_a, .62), (C_, 1), (Z, e.get("solI", 1))], azul=[(0, .12), (.5, .12), (A_, 1), (T2B_a, 1), (C_, .75), (D_, .55), (Z, .5)], lamp=[(0, 1.9), (.5, 1.9), (A_, 1), (C_, 1), (D_, 1.35), (Z, 1)], niebla=[(0, 6), (T1C_a, 6), (B_, 3.2), (T2B_a, 3.2), (C_, 6), (E_, 6), (Z - .15, 2.5), (Z, e.get("niebla", 1))], marI=[(0, 1), (T1C_a, 1), (B_, .95), (Z, 1)])
    b.update({k: round(G(K), 4) for k, K in num.items()}); b["luna"] = [round(v, 4) for v in lu] if t < TB0 else e.get("luna", lu)
    if t > T1B_a + .5: b["selva"] = 1; b["base"] = 1 if t > CAE_a else 0
    if B_ - .5 < t < T2B_a + .25: b["somR"] = 120
    if T1B_a - .2 < t < C_ - .2 or CAE_a < t < Z - .30: b["dof"] = 0
    if T2A_a - .2 < t < T2B_a + .05: b.pop("dof", 0); b["foco"] = [6, 60, 1.8]
    b["nubesP"] = NU0_a if t < 2.2 else NU3_a if C_ - .1 < t < V3_a else NU4_a if V3_a <= t < CAE_a - .02 else []
    if t > T2B_a: b["cajas"] = cajas1_a(t)
    if t > Z - .25: b.pop("cajas", 0); b.pop("bomba", 0)
    amb(s, **b)
FA1 += [mundo1_a, bots1_a, basurero1_a, capitan1_a]
# ================= TRAMO 3: «¿LOS QUIERES DEJAR SIN DORMIR?» =================
V8_a, QUI_a, DEJ_a, SIN_a, DOR_a, ESO_a, TAM_a, F8_a = ini(8), tw(8, "quieres"), tw(8, "dejar"), tw(8, "sin"), tw(8, "dormir"), tw(8, "eso"), tw(8, "también"), ult(8)
LL8_a = T_3 + .66
def SUB_a(t):
    u = lin(T_3, LL8_a, t); a, b = _ang(VISTA_3), _ang(VISTA_4); y = math.exp(kl(u, [(0, math.log(a[1])), (.18, math.log(2.6)), (.42, math.log(28)), (.70, math.log(270)), (.84, math.log(AV[1] - 1.6)), (1, math.log(b[1]))]))
    x = kl(u, [(0, a[0]), (.5, .25), (1, b[0])]); z = kl(u, [(0, a[2]), (.45, 2.6), (.80, 1.55), (1, b[2])]); ya = kl(u, [(0, a[3]), (1, b[3])]); e = kl(u, [(0, a[4]), (.24, rad(62)), (.58, rad(83)), (.80, rad(46)), (1, b[4])]); f = kl(u, [(0, a[5]), (.45, 70), (1, b[5])]); r = kl(u, [(0, a[6]), (.5, -14), (1, b[6])])
    if t > LL8_a: k = lin(LL8_a, T_4, t); q = mv_a(VISTA_4, (-.03 * hop(k), 0, -.16 * hop(k)), (.02 * hop(k), .05 * hop(k), 0), 0, -2.5 * hop(k)); return q
    return V8([x, y, z], [x + math.sin(ya) * math.cos(e) * 5, y + math.sin(e) * 5, z - math.cos(ya) * math.cos(e) * 5], f, r)
PLA3.append((T_3, 0, SUB_a, {}))
BA3_a = [LL8_a - .1, DEJ_a + .28, DOR_a + .30, TAM_a + .16]
def mundo3_a(t, s):
    k = ss(T_3, LL8_a, t)
    if t < T_3 + .42: de_b_a(t, s, FB2)
    e = s.ex; G = lambda a, b: round(lerp(e.get(a, 1), b, k), 4); b = dict(avion=dict(p=AV), selva=1, base=1 if t < LL8_a else 0, far=5000, niebla=round(lerp(e.get("niebla", 1), 6, ss(T_3, T_3 + .3, t)), 3), hemiI=G("hemiI", 1.1), entI=G("entI", .8), luzD=r3(mix(e.get("luzD", [-.55, .6, .5]), [-.35, .5, -.6], k)), luna=[-.3, .25, -.9, 1.2],
        bomba=dict(p=r3([-.27, -.70 + bache_a(t, BA3_a), -1.28]), r=r3([.06 + .03 * math.sin(t * 2.6), .98 + .03 * math.sin(t * 1.9), .03 * math.sin(t * 2.2)]), cuelga=1.3), cajas=[dict(p=[-.78, -1.10, -3.0], r=[0, .25, 0]), dict(p=[-.74, -.73, -3.05], r=[0, .05, 0], v=1), dict(p=[-.05, -1.10, -3.6], r=[0, -.15, 0])])
    if T_3 + .10 < t < LL8_a: b["dof"] = 0
    u = lin(T_3, LL8_a, t)
    if .04 < u < .50:      # entre las hojas de las palmeras
        b["matas"] = (e.get("matas") or []) + [un(CAM, 540 + (1 if j % 2 else -1) * (620 - 150 * H(j, 3)) * (1 + .35 / d), 960 + 1700 * (H(j, 2) - .5), d) + [.42, round(H(j, 4) * 6, 2), round(H(j, 5) * 6, 2), round(H(j, 6) * 6, 2), [2, 3][j % 2]] for j in range(14) for d in [((H(j, 1) - u * 4.5) % 1) * 2.2 + .55]]
    if .40 < u < .84: b["botellas"] = [bot(CAM, 540 + 900 * (H(j, 22) - .5) * (1 + 2.4 / d), 960 + 1500 * (H(j, 23) - .5) * (1 + 2.4 / d), d, 185 + 50 * (H(j, 24) - .5), -60 + 40 * H(j, 25), min(1, (31.2 - d) / 5)) for j in range(20) for d in [((H(j, 21) - t * 1.9) % 1) * 30 + 1.2]]
    amb(s, **b)
def gente3_a(t, s):
    if t < T_3 + .30: return
    sa = bache_a(t - .05, BA3_a, .11); f = av(-.27, -1.14 + sa, -1.26); le = dict(MONTA); le["L"] = [-150 - 450 * sa, -60 - sa * 520]; le["R"] = [150 + 450 * sa, -60 - sa * 420]; so = .5 + .5 * math.sin(t * 9)
    pj(s, 'bo', 'bo', f, dict(rap=1.3, c=[(0, "k_beso"), (ESO_a - .03, "k_pillo"), (F8_a - .02, "k_beso")], L=[(0, (.01, 1.235)), (QUI_a, (.02, 1.25)), (DOR_a, (.01, 1.225)), (ESO_a - .06, (-.10, 1.10)), (TAM_a + .08, (-.18, 1.06)), (F8_a - .06, (.01, 1.235))], R=[(0, (.42, .93)), (DEJ_a, (.50, 1.12)), (SIN_a + .08, (.44, .86)), (DOR_a + .22, (.52, 1.06)), (ESO_a, (.58, 1.28)), (TAM_a + .05, (.50, .80)), (F8_a, (.46, 1.00))], lk=[(0, (0, 0)), (ESO_a - .05, (.8, .1)), (TAM_a + .1, (0, -.9)), (F8_a + .1, (-.1, -.9))], ti=[(0, 3), (QUI_a, -5), (SIN_a, 5), (DOR_a + .1, -4), (ESO_a, 9), (TAM_a + .05, -6), (F8_a, 5)], le=[(0, 0), (QUI_a, -3), (SIN_a, 3), (DOR_a + .1, -3), (ESO_a, 4), (F8_a - .08, 4), (F8_a + .05, -4)], sq=[(0, .97), (QUI_a, 1.03), (DEJ_a + .1, .96), (DOR_a, 1.03), (DOR_a + .2, .96), (ESO_a, 1), (F8_a, 1.04), (F8_a + .14, .96)], b=[(ESO_a, F8_a)]), legs=le, noContacto=1, zBias=.75, oL=O('botella', 1.0, round(3 * math.sin(t * 5), 1)), oR=NADA)
    co = av(1.12, .42, -2.3); c = av(.73 - .06 * ss(QUI_a - .1, QUI_a + .2, t), -1.10, -2.40)
    pj(s, 'ca', 'ca', c, dict(rap=1.3, c=[(0, "k_duda"), (DEJ_a, "k_preocupado"), (DOR_a - .02, "k_sospecha"), (ESO_a + .22, "k_sorpresa"), (F8_a - .05, "k_deadpan")], L=[(0, (-.38, 1.12)), (QUI_a + .02, (-.56, 1.34)), (DEJ_a + .05, (-.50, .78)), (SIN_a, (-.30, 1.20)), (DOR_a, (.02, 1.16)), (ESO_a - .1, (-.34, .86)), (ESO_a + .26, (-.44, 1.30)), (F8_a - .04, (-.14, 1.66))], R=[(0, anca(co)), (DOR_a - .06, (.26, 1.20)), (ESO_a - .08, anca(co))], lk=[(0, (-.7, -.1)), (DOR_a, (-.3, .3)), (ESO_a - .1, (-.8, -.1)), (F8_a, (0, .05))], ti=[(0, -7), (DEJ_a, 5), (DOR_a, 15), (ESO_a - .1, -6), (ESO_a + .24, 6), (F8_a, -5)], le=[(0, -6), (QUI_a, -10), (SIN_a, -4), (DOR_a, 4), (ESO_a - .05, -8), (ESO_a + .24, 5), (F8_a, 0)], b=[(V8_a, tw(8, "dormir", 0, True))]), buf=round(.5 + .3 * math.sin(t * 5), 2), oL=NADA, oR=NADA, libre=[[*co, .22]])
FA3 += [mundo3_a, gente3_a]
# ================= TRAMO 5: DESDE ARRIBA, TODO NEGRO… =================
V12_a, ARR_a, TOD_a, NEG_a, HAS_a, TRE_a, FAR_a, COR_a, MIS_a, SIT_a, F12_a = ini(12), tw(12, "arriba"), tw(12, "todo"), tw(12, "negro"), tw(12, "hasta"), tw(12, "trescientos"), tw(12, "faroles"), tw(12, "corrieron"), tw(12, "mismo"), tw(12, "sitio"), ult(12)
V13_a, ENC_a, ESC_a, LOS_a, MAN_a, AES_a, F13_a = ini(13), tw(13, "encontraba"), tw(13, "escondite"), tw(13, "los"), tw(13, "mandó"), tw(13, "esconderse"), ult(13)
YB_a = lambda t: kl(t, [(T_C1, -3.55), (F12_a - .1, -3.30), (V13_a + .55, -1.04), (99, -1.04)]); ZB_a = lambda t: kl(t, [(T_C1, 0), (F12_a - .1, 0), (V13_a + .55, -1.28), (99, -1.28)]); XB_a = lambda t: kl(t, [(T_C1, .22), (F12_a - .1, .22), (V13_a + .55, -.27), (99, -.27)]); RB_a = lambda t: kl(t, [(T_C1, pi + .98), (F12_a - .1, pi + .98), (V13_a + .55, pi + 1.15), (99, pi + 1.15)])
V5A_a = V8(a1(-.74, -1.66, 3.2), a1(-.20, -4.50, -3), 57); V5B_a = V8(a1(-.72, -1.70, 3.30), a1(-.20, -4.95, -3), 55, -3); V5C_a = V8(a1(-.66, -1.72, 3.1), a1(-.16, -5.15, -3), 54, 2); V5D_a = V8(a1(.10, .34, 1.85), a1(.05, .10, -2.6), 54)
PAT_a = MAN_a + .10      # la patadita
CAM5_a = KA_a([(T_C1, V5A_a), (HAS_a, V5B_a), (F12_a - .18, V5C_a), (F12_a + .12, VA_a(a1(-.35, -2.0, 2.0), 4, -4, 58, -4)), (V13_a + .38, V5D_a), (LOS_a - .05, mv_a(V5D_a, (-.04, .02, -.28), (0, -.05, 0), -1, 2)), (PAT_a + .14, mv_a(V5D_a, (.0, .06, -.34), (0, -.42, 0), 1, -2)), (T_C2 + .1, mv_a(V5D_a, (.10, .02, -.62), (.14, .05, 0), -4, 1))])
PLA5.append((T_C1, 0, CAM5_a, {}))
def faroles_a(t):      # trescientos faroles por once caminos que se curvan hasta la puerta; se encienden a la vez que se nombran
    if t < HAS_a - .02: return []
    r = random.Random(4); L = []; K = 11; n = 299; u0 = kl(t, [(TRE_a - .1, 0), (FAR_a, .10), (COR_a + .1, .42), (MIS_a + .1, .80), (SIT_a + .22, 1), (99, 1)])
    for i in range(n):
        k = i % K; a = k / K * 2 * pi + .25 * math.sin(k * 2.3); u = ((i // K) + r.random() * .8) / (n / K); R = 3 + (1 - u0) * (104 if math.sin(a) > -.2 else 88) * u ** 1.25; b = a + .75 * math.sin(k * 1.7 + 1) * (R / 100) + .16 * math.sin(R * .13 + k); dx, dz, fu = r.uniform(-.7, .7), r.uniform(-.7, .7), .62 + .25 * r.random(); t0 = HAS_a + .02 + (.95 * H(i, 5) if i else 0); e = ss(t0, t0 + .12, t) * (1 + .5 * golpe(t, t0 + .1, 6, 14))
        if e > .01: L.append([round(R * math.cos(b) + dx, 2), round(-3 + R * math.sin(b) + dz, 2), round(fu * e * (1.9 if i == 0 else 1.0), 3), 6.5])
    g = ss(MIS_a - .1, F12_a, t); return L + ([[0, -3, round(1.9 * g, 2), 24]] if g > .01 else [])
def mundo5_a(t, s):
    k = ss(F12_a - .1, V13_a + .4, t); y = t - PAT_a; b = dict(avion=dict(p=A1), selva=1, base=0, antorchas=0, lampP=0, faroles=faroles_a(t) if t < V13_a + .25 or t > PAT_a + .66 else [], luna=[-.18, .16, -.95, 1.5], luzD=r3(mix([-.3, .5, -.7], [-.35, .5, -.6], k)), hemiI=round(lerp(.09, .95, k), 3), solI=round(lerp(.05, .7, k), 3), entI=round(lerp(.30, .75, k), 3), marI=.24, niebla=6, far=5000, cielo=dict(top='#03061a', mid='#071236', hor='#12295f'), focos=[[a1(.2, -1.2, .8), '#ffb468', round(12 * (1 - k), 2), 7], [a1(-1.4, -2.6, 1.6), '#7fb0ff', round(7 * (1 - k), 2), 6]],
        cajas=[dict(p=[-.82, -1.10, -3.3], r=[0, .25, 0], v=1), dict(p=[-.80, -.73, -3.35], r=[0, .05, 0], v=1), dict(p=[.88, -1.10, -3.7], r=[0, -.15, 0], v=1)])
    if k < .05: b["dof"] = 0
    P = [XB_a(t), YB_a(t) + bache_a(t, [ENC_a + .02]), ZB_a(t)]; R_ = [.04 + .03 * math.sin(t * 2.4), RB_a(t) + .03 * math.sin(t * 1.7), .03 * math.sin(t * 2.1)]; g = golpe(t, PAT_a - .02, 9, 26)
    if y < .02: b["bomba"] = dict(p=r3(P), r=r3(R_), cuelga=1.3)
    elif y < 2.2: b["bomba"] = dict(p=r3(a1(P[0], P[1] - .5 * y - 4.9 * y * y, P[2] + .15 * y)), r=r3([R_[0] + .5 * y, R_[1] + .2 * y, R_[2]]), mundo=1)
    amb(s, **b)
BAJ_a = ESC_a - .02      # se baja de la bomba
def gente5_a(t, s):
    p = [XB_a(t), YB_a(t) + bache_a(t, [ENC_a + .02]), ZB_a(t)]; k = ss(BAJ_a, BAJ_a + .36, t); sa = bache_a(t - .05, [ENC_a + .02], .11); D = [-.36, -1.10, -2.46]; q = mix([p[0], p[1] - .44 + sa, p[2] + .02], D, k); q[1] += .42 * hop((t - BAJ_a) / .36)
    le = dict(MONTA); le["L"] = [-150, -60 - sa * 520]; le["R"] = [150, -60 - sa * 420]; pa = t - PAT_a
    if k > 0: le = dict(hip=[0, round(70 * hop((t - BAJ_a - .30) / .22), 1)], L=[lerp(-150, -30, k), -60 * (1 - k) - 260 * hop(k)], R=[lerp(150, 40, k), -60 * (1 - k) - 340 * hop(k)], rotL=round(24 * (1 - k), 1), rotR=round(-24 * (1 - k), 1), kneeOut=.5)
    if -.22 < pa < .45: z = kl(pa, [(-.22, [40, 0, 0]), (-.07, [130, -430, 30]), (.02, [-80, -120, -30]), (.15, [-96, -50, -34]), (.42, [40, 0, 0])]); le = dict(hip=[0, 14], L=[-30, 0], R=[z[0], z[1]], rotL=0, rotR=z[2], kneeOut=.5)
    bt = t < AES_a + .12
    pj(s, 'bo', 'bo', a1(*q), dict(rap=1.3, c=[(0, "k_duda"), (TOD_a, "k_aburrido"), (HAS_a, "k_sorpresa"), (COR_a, "k_sospecha"), (MIS_a, "k_pillo"), (V13_a, "k_duda"), (BAJ_a, "k_contento"), (MAN_a - .1, "k_pillo"), (AES_a + .2, "k_contento")],
        L=[(0, (-.76, 1.34)), (ARR_a, (-.66, 1.02)), (NEG_a, (-.60, 1.30)), (HAS_a + .04, (-.72, 1.56)), (FAR_a, (-.62, 1.00)), (COR_a + .05, (-.50, .80)), (V13_a + .1, (-.52, 1.10)), (ENC_a + .1, (-.44, .82)), (BAJ_a - .10, (-.40, .70)), (BAJ_a + .08, (-.60, 1.62)), (BAJ_a + .42, (-.46, .96)), (PAT_a - .16, (-.56, 1.30)), (PAT_a + .04, (-.62, 1.02)), (AES_a + .2, (-.46, .80)), (AES_a + .42, (-.52, 1.32))],
        R=[(0, (.46, .98)), (ARR_a - .05, (.24, 1.62)), (TOD_a + .15, (.60, 1.20)), (NEG_a + .1, (.56, .80)), (HAS_a + .06, (.64, 1.50)), (TRE_a + .2, (.50, 1.10)), (COR_a, (.30, 1.00)), (MIS_a - .04, (-.30, 1.28)), (MIS_a + .14, (.10, .70)), (SIT_a + .02, (.12, 1.28)), (SIT_a + .18, (-.34, .72)), (V13_a + .1, (.50, 1.20)), (ENC_a + .15, (.20, 1.66)), (BAJ_a - .10, (.50, .62)), (BAJ_a + .08, (.62, 1.56)), (BAJ_a + .42, (.46, .92)), (PAT_a - .16, (.52, .80)), (PAT_a + .04, (.56, 1.42)), (AES_a - .02, (.58, 1.16)), (AES_a + .24, (.44, .82)), (AES_a + .42, (.56, 1.30))],
        lk=[(0, (-.9, -.9)), (TOD_a, (-.4, -.9)), (HAS_a, (-.9, -.8)), (V13_a, (.4, -.3)), (BAJ_a, (0, -.5)), (MAN_a - .2, (-.2, -.9)), (AES_a, (.8, .1)), (AES_a + .4, (.2, 0))], ti=[(0, -9), (ARR_a, -3), (TOD_a + .1, 7), (HAS_a, -10), (TRE_a + .2, -4), (COR_a, -11), (MIS_a + .1, -5), (V13_a + .1, 7), (ENC_a + .2, -7), (BAJ_a + .1, 5), (MAN_a - .12, -8), (PAT_a + .05, 8), (AES_a, 4), (AES_a + .3, -5)], le=[(0, -5), (ARR_a, -9), (TOD_a + .1, 2), (HAS_a + .02, -10), (FAR_a, -5), (MIS_a, -9), (V13_a, 2), (BAJ_a - .12, -6), (BAJ_a + .1, 5), (MAN_a - .12, 7), (PAT_a + .02, -8), (AES_a, 5), (AES_a + .3, 0)]),
        legs=le, noContacto=1 if k < 1 else None, zBias=.95 if k < .5 else .4, oL=NADA if not t < BAJ_a + .2 else O('botella', 1.0, 8, ag='cuello'), oR=O('botella', 1.0, 6, ag='cuello') if BAJ_a + .2 <= t and bt else NADA)
    if t > F12_a - .1:
        c = a1(.73 - .10 * ss(AES_a - .15, AES_a + .1, t), -1.10, -2.42); co = a1(1.12, .42, -2.3)
        pj(s, 'ca', 'ca', c, dict(rap=1.35, c=[(0, "k_duda"), (BAJ_a + .1, "k_sorpresa"), (PAT_a + .02, "k_susto"), (AES_a + .34, "k_beso")], L=[(0, (-.40, 1.10)), (V13_a + .1, (-.56, 1.24)), (ENC_a + .05, (-.50, .84)), (BAJ_a + .12, (-.34, 1.20)), (LOS_a, (-.42, .90)), (PAT_a + .06, (-.50, 1.52)), (AES_a - .06, (-.62, 1.16)), (AES_a + .14, (-.50, 1.18)), (AES_a + .30, (.0, 1.20))], R=[(0, anca(co)), (V13_a + .12, (.50, 1.26)), (ENC_a + .05, (.46, .84)), (ENC_a + .32, (.26, 1.84)), (BAJ_a + .14, (.50, 1.10)), (PAT_a + .04, (.52, 1.66)), (AES_a, (.46, 1.00)), (AES_a + .34, (.50, 1.30))], lk=[(0, (-.6, -.6)), (ENC_a, (-.2, -.8)), (BAJ_a, (-.8, 0)), (PAT_a, (-.6, -.9)), (AES_a, (-.8, 0)), (AES_a + .3, (0, 0))], ti=[(0, -5), (V13_a + .1, 6), (ENC_a + .1, -6), (BAJ_a + .1, 5), (PAT_a + .03, -9), (AES_a, 5), (AES_a + .3, -3)], le=[(0, -3), (ENC_a, 4), (BAJ_a + .1, -5), (PAT_a + .03, 7), (AES_a - .04, -8), (AES_a + .28, 2)], sq=[(0, 1), (PAT_a + .02, 1.06), (PAT_a + .22, 1), (AES_a + .28, 1.04), (AES_a + .42, .95)]), buf=round(.5 + .4 * math.sin(t * 6), 2), oL=NADA if bt else O('botella', 1.0, 0), oR=NADA, libre=[[*co, .22]] if t < V13_a + .2 else None)
FA5 += [mundo5_a, gente5_a]
