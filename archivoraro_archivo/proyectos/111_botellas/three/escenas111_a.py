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
def EN_a(p, P, px, py, f, r=0):      # cámara en p que deja el punto P en el píxel (px, py)
    a = math.atan2(P[0] - p[0], -(P[2] - p[2])); e = math.atan2(P[1] - p[1], math.hypot(P[0] - p[0], P[2] - p[2])); k = 960 / math.tan(rad(f) / 2)
    for _ in range(24): x, y = pr(VA_a(p, math.degrees(a), math.degrees(e), f, r), P)[:2]; b = rad(r); x, y = (x - px) / k, (y - py) / k; a += .8 * (x * math.cos(b) - y * math.sin(b)); e -= .8 * (x * math.sin(b) + y * math.cos(b))
    return VA_a(p, math.degrees(a), math.degrees(e), f, r)
def CC_a(p, px, py, f, r=0, y=.62): return EN_a(av(*p), av(.07, y, -2.84), px, py, f, r)      # la cara del capitán (en la bodega) en ese píxel
# ================= TRAMO 1: CÁMARA =================
C0_a = V8(av(.55, -6.15, -2.0), av(.02, -4.15, .25), 74, -7)      # F0
C1_a = V8(av(-16.5, -24.5, -22.5), av(-3.5, -7.4, 1.6), 60, 24)      # F1
C2_a = V8((6, 118, -60), (3.2, 30, -103), 56, 9)      # F2
C3_a = V8(av(-.15, -.62, .25), av(.10, -.38, -4.3), 62, 12)      # F3, 30 cm más adelante
PAV_a = av(0, -1.5, 0)
def CL_a(k, roll=0, d=(0, 0, 0), f=0):      # F1 más cerca o más lejos sobre la misma recta: el avión se va haciendo pequeño sin salirse de la luna
    p = [PAV_a[i] + (C1_a[i] - PAV_a[i]) * k for i in range(3)]; return V8(p, [p[i] + C1_a[3 + i] - C1_a[i] + d[i] for i in range(3)], C1_a[6] + f, C1_a[7] + roll)
T1B_a, T1C_a, T2A_a, T2B_a = 1.34, 1.78, CER_a + .20, VAC_a + .42      # avión entero · se vuelca hacia abajo · LA botella, de frente contra la cámara · sale disparada
TSU_a = CAP_a      # el capitán, GRANDE
BJ0_a, BJ1_a, BJ2_a, BJ3_a = NOS_a - .10, HUN_a + .30, BAR_a + .46, TUU_a + .12      # se agacha · llega · empieza a volver · otra vez el capitán
MB_a = [av(-.05, -2.55, -.9), av(.25, -2.75, -1.6)]      # los dos sitios de la cámara debajo de la panza
OF_a = [MB_a[0][0] + .3, MB_a[0][1] - 7.9, MB_a[0][2] - 7.4]      # cuánto se sube el mar con sus barcos (la escena se compuso con el mar en y = 0)
BA0_a, BA1_a = 194, 239      # en fotogramas, para el sonido (audio111.py)
MAR0_a, MAR1_a = T2B_a + .62, V3_a - .02      # entre estos dos momentos, debajo del avión hay mar abierto
BD0_a, BD1_a = T2B_a + .44, T2B_a + .62      # en la subida, la cámara se frena aquí: el basurero entero, grande, con otra caja
# CÁMARA EN CALMA (02-01, «la cámara se mueve demasiado rápido»): nada de ir y volver cientos de metros. La botella cae justo debajo del avión, los giros duran más de medio segundo y no hay balanceo mientras alguien habla.
AB_a = av(.3, -15, 7)      # desde aquí se mira caer a la protagonista: unos metros por debajo del hueco
CAM1_a = KA_a([(0, C0_a), (.34, mv_a(C0_a, (-.05, -.12, -.07), (0, -.04, 0), 0, 1)), (.62, mv_a(C0_a, (-.12, -.30, -.22), (-.02, -.09, -.03), 0, 3)), (T1B_a, CL_a(.60, -6, (0, -1.0, 0))), (T1C_a, CL_a(.74, -4, (.1, -1.5, 0))),
    (T2A_a, VA_a(AB_a, 52, -58, 57, 0)), (VAC_a, VA_a(mv_a(V8(AB_a, AB_a, 0, 0), (0, .5, -.3))[:3], 30, -60, 56, 0)), (T2B_a, VA_a(mv_a(V8(AB_a, AB_a, 0, 0), (-.1, 1.0, -.8))[:3], 16, -54, 57, 0)),
    (T2B_a + .24, VA_a(av(-.20, -9.5, 4.4), 8, -12, 62, 0)), (BD0_a, VA_a(av(-.34, -1.0, 2.75), 7, 14, 65, 0)), (BD1_a, VA_a(av(-.44, -.25, 2.15), 9, 5, 65, -1)), (BD1_a + .17, VA_a(av(-.74, .04, .10), 7, 4, 64, -1)), (TSU_a + .16, EN_a(av(-.05, .14, -2.20), av(0, .85, -4.72), 530, 692, 64, -1)),
    (SUE_a + .04, EN_a(av(.04, .20, -2.26), av(0, .85, -4.72), 545, 692, 62, 0)), (SUE_a + .46, VA_a(av(-.12, -.02, -1.35), 4, 3, 61, 3)), (BJ0_a, VA_a(av(-.10, .02, -1.02), 3, 1, 61, 2)), (BJ1_a, VA_a(MB_a[0], 0, -11.5, 62, 0)), (BJ2_a, VA_a(MB_a[1], -1, -10.5, 60, 1)), (BJ3_a, CC_a((.02, .34, -.66), 560, 620, 61, 0)),
    (BAS_a + .08, CC_a((.30, .40, -.90), 560, 650, 59, 0)), (F2_a - .04, CC_a((.52, .42, -.98), 600, 655, 59, 0)),
    (F2_a + .30, VA_a(av(.56, .36, -.92), -84, -7, 61, 0)), (EL_a + .15, MI_a((.44, .24, -.72), (.30, .18), 58, 0)), (UNI_a + .02, MI_a((-.10, -.12, -1.22), (.18, .04), 60, -1)), (BOM_a + .34, MI_a((-.22, .08, -1.30), (.20, .10), 59, 0)), (SOP_a + .22, MI_a((-.02, .34, -1.16), (.24, .30), 55, 0)), (EST_a + .12, MI_a((.12, .44, -1.10), (.32, .36), 54, 0)), (CAE_a, MI_a((.16, .46, -1.02), (.32, .40), 56, 0))])
TLL_a = T_2 + .44      # cuándo acaba de aterrizar: ya dentro del tramo 2 (escenas111_b.py usa esta cámara hasta aquí)
def CAI_a(t):      # la caída del avión a la hamaca, detrás de la botella: la vuelta se reparte por todo el viaje
    b = _ang(kl(TLL_a, KC_b) if "KC_b" in globals() else VISTA_2); a = _ang(CAM1_a(CAE_a)); b[3] = a[3] + (b[3] - a[3] + pi) % (2 * pi) - pi; d = t - CAE_a; D = TLL_a - CAE_a
    if d < .36: y = kl(d, [(0, a[1]), (.20, AV[1] - .9), (.36, 288)])
    else: y = math.exp(kl(d, [(.20, math.log(AV[1] - .9)), (.36, math.log(288)), (.52, math.log(130)), (.66, math.log(38)), (T_2 - CAE_a, math.log(13)), (D - .22, math.log(3.6)), (D, math.log(b[1]))]))
    x = kl(d, [(0, a[0]), (.5, .3), (D, b[0])]); z = kl(d, [(0, a[2]), (.20, AV[2] - .75), (.5, 24), (.66, 19), (T_2 - CAE_a, 13.5), (D - .22, 9.2), (D, b[2])]); ya = a[3] + (b[3] - a[3]) * kl(d, [(0, 0), (.20, .10), (.60, .72), (T_2 - CAE_a, .97), (D, 1)])
    e = kl(d, [(0, a[4]), (.26, rad(-62)), (.50, rad(-62)), (T_2 - CAE_a, rad(-38)), (D - .2, rad(-11)), (D, b[4])]); f = kl(d, [(0, a[5]), (.4, 68), (.75, 62), (D, b[5])]); r = lerp(a[6], b[6], ss(0, D, d))
    return V8([x, y, z], [x + math.sin(ya) * math.cos(e) * 5, y + math.sin(e) * 5, z - math.cos(ya) * math.cos(e) * 5], f, r)
# ================= «¡NOS HUNDEN LOS BARCOS!»: la cámara se agacha por el hueco (dos metros) y ahí delante, con el avión volando bajo, están los barcos. Sin viaje. =================
PLA1.append((0, 0, lambda t: CAM1_a(t) if t < CAE_a else CAI_a(t), {}))
for _w, _b in (("mr1", "ay"), ("mr2", "bo"), ("mr3", "ay")): MD[_w] = (1.46,) + tuple(MD[_b][1:]); LX[_w] = LX[_b]; TORSO[_w] = TORSO[_b]
HIT_a = 216 / 30      # la botella le da en el gorro al que achica
def eul_a(r, q):      # giro YXZ (rumbo, cabeceo, escora), como barco111.js
    a, b, c = r; x, y, z = q; x, y = x * math.cos(c) - y * math.sin(c), x * math.sin(c) + y * math.cos(c); y, z = y * math.cos(a) - z * math.sin(a), y * math.sin(a) + z * math.cos(a); return [x * math.cos(b) + z * math.sin(b), y, -x * math.sin(b) + z * math.cos(b)]
def nave_a(W, rumbo, cab, esc, zw): r = [rad(cab), rad(rumbo), rad(esc)]; o = eul_a(r, (0, 0, zw)); return [W[i] - o[i] for i in range(3)], r      # zw: qué punto de la quilla está a flor de agua (baja = se hunde)
def barcos_a(t):
    k = lin(203 / 30, 231 / 30, t); w = math.sin(t * 9)
    return nave_a((2.4, -.75, -15.5), 33, 46 + 12 * k, 9 + 1.5 * w, 2.6 - 4.4 * k), nave_a((-9.5, -.75, -44), 38, 74 + 8 * k, 4, -4.6 - 1.8 * k)
def gorroM_a(t): p, r = barcos_a(t)[0]; o = eul_a(r, (-.1, 1.72, -11.75)); return [p[i] + o[i] for i in range(3)]      # los pies del que achica: en la punta de la popa
def mar_a(t, s):
    f = t * 30
    if not BJ0_a - .02 <= t <= BJ3_a + .02: return
    pass
    N1, N2 = barcos_a(t); L = []; E = []; pie = gorroM_a(t); hun = lambda N, zl, y=1.6, x=0: [N[0][i] + eul_a(N[1], (x, y, zl))[i] for i in range(3)]
    def col(o, n, h, a0, w0, w1, sem, ve=.9, dx=1.6, op=.95):      # columna de humo: bolas que suben, crecen y se van con el viento
        for j in range(n): u = (H(j, sem) + t * ve / (1 + .4 * H(j, sem + 1))) % 1; L.append((u, ['h%d' % (j % 3), o[0] + dx * u * u * h * .35 + (H(j, sem + 2) - .5) * (1 + 3 * u), o[1] + a0 + h * u, o[2] - .8 - 2.5 * u + (H(j, sem + 3) - .5), w0 + (w1 - w0) * u, w0 + (w1 - w0) * u, op * min(1, u * 8) * (1 - ss(.72, 1, u)), H(j, sem + 4) * 6 + .8 * u]))
    c1, c2 = hun(N1, -2.5, 4.2), hun(N1, 1.2, 3.0); m2 = hun(N2, -6.5, 1.2)
    col(c1, 16, 15, .2, 1.8, 6.5, 201); col(c2, 12, 12, 0, 1.6, 5.0, 211, 1.1, 2.0); col(m2, 12, 20, -.5, 3.0, 9.0, 221, .8, 2.2)
    L.sort(key=lambda q: -q[0]); L = [q[1] for q in L]
    for o, n, w, h, sem in ((hun(N1, -3.0, 2.9, .5), 4, 1.2, 2.5, 231), (hun(N1, .2, 3.6, -.4), 4, 1.2, 2.4, 241), (hun(N1, -5.6, 2.2, -.9), 2, .8, 1.6, 251), (hun(N2, -6.8, 1.2), 4, 2.6, 5.0, 261)):
        L.append(['g', o[0], o[1] + .8, o[2] + .5, w * 4, w * 4, .32 + .1 * math.sin(t * 31 + sem), 0])
        for j in range(n): q = .78 + .30 * math.sin(t * (23 + 5 * H(j, sem)) + 6 * H(j, sem + 1)); L.append(['f%d' % ((j + int(t * 15)) % 3), o[0] + (j - (n - 1) / 2) * w * .46, o[1] - .25, o[2] + .35 + .1 * (j % 2), w * (.8 + .4 * H(j, sem + 2)), h * q * (.7 + .5 * H(j, sem + 3)), 1, .12 * math.sin(t * 17 + j)])
    for W, rx, rz_, n, sem, e in (((2.4, -15.5), 3.2, 3.0, 24, 271, 1), ((-9.5, -44), 3.6, 3.0, 12, 281, 1.5)):      # el agua hierve alrededor del casco
        for j in range(n): a = j * 6.283 / n; u = (H(j, sem) + t * 2.2) % 1; x, z = W[0] + math.cos(a) * rx * (.85 + .5 * u), W[1] + math.sin(a) * rz_ * (.85 + .5 * u); w = e * (1.0 + 1.3 * u) * (.7 + .6 * H(j, sem + 1)); L.append(['e%d' % (j % 3), x, -.75 + w * .22 + .5 * math.sin(pi * u) * H(j, sem + 2), z, w * 1.3, w, (1 - u) * .95 * min(1, u * 6), H(j, sem + 3) * 6])
        for j in range(4): u = (H(j, sem + 4) + t * 1.7) % 1; a = 1.57 + (j - 1.5) * .75; L.append(['c', W[0] + math.cos(a) * rx * .9, -.9, W[1] + math.sin(a) * rz_ * .9, e * (1.0 + .6 * u), e * 2.2 * math.sin(pi * min(1, u * 1.15)) + .05, .9 * (1 - ss(.6, 1, u)), (j - 1.5) * -.16])
        for j in range(3): u = (j / 3 + t * .9) % 1; E.append([W[0], W[1], 2 * rx * (1.1 + 1.5 * u), 2 * rz_ * (1.1 + 1.5 * u), j * 2 + .6 * t, .95 * (1 - u)])
    # los de abajo: dos en un bote, remando a la desesperada, y uno en un salvavidas
    yb = -.62 + .16 * math.sin(t * 7); bo_ = (-3.5 - .4 * lin(203 / 30, 231 / 30, t), yb, -10.8); fl = (-.9, -.62 + .12 * math.sin(t * 6 + 1), -4.0); E.append([bo_[0], bo_[2], 3.2, 5.2, 1.2, .5]); E.append([fl[0], fl[2], 2.4, 2.0, t, .7])
    amb(s, marA=1, selva=1, base=0, dof=0, marI=1.15, hemiI=1.25, solI=1.15, entI=1, niebla=3, luzD=[-.45, .55, .70], luna=[-.185, .315, -1, 1.1], nubes=.75, barcos=[dict(p=r3(N1[0]), r=[round(v, 4) for v in N1[1]], h=round(t * 7, 3)), dict(p=r3(N2[0]), r=[round(v, 4) for v in N2[1]], h=round(t * 5, 3))], bote=dict(p=r3(bo_), r=[.07 * math.sin(t * 7 + 1), 1.15, .08 * math.sin(t * 6)], s=1.25), flota=[[round(v, 3) for v in fl] + [round(.15 * math.sin(t * 5), 3), round(.12 * math.sin(t * 6), 3), 1.35]], fxB=[[q[0]] + [round(v, 3) for v in q[1:]] for q in L], espuma=[[round(v, 3) for v in q] for q in E],
        focos=[[r3(hun(N1, -2.6, 4.6, 1.6)), '#ff8a30', 26, 14], [r3(hun(N1, 1.0, 4.6, -1.8)), '#ff8a30', 11, 12], [r3(hun(N2, -7, 3)), '#ff8a30', 90, 22]])
    
    GE = 1.95; y = t - HIT_a; g = 0 if y < -.01 else max(0, math.exp(-y * 5) * math.cos(y * 24)); saca = lambda u: u - int(u); u = saca(t / .36)      # achica con un cubo: carga (abajo) y tira (arriba y afuera)
    R_ = [(0, (.5, .8))] + [(a * .18, ((.34, .50) if a % 2 else (.78, 1.32))) for a in range(36, 44)]; L_ = [(0, (-.5, .8))] + [(a * .18, ((-.02, .56) if a % 2 else (.34, 1.20))) for a in range(36, 44)]
    c = pj(s, 'mr1', 'mr1', pie, dict(rap=1.7, c=[(0, "k_panico"), (HIT_a, "k_susto"), (HIT_a + .22, "k_panico")], L=L_, R=R_, lk=[(0, (.3, -.6)), (HIT_a, (0, 1)), (HIT_a + .22, (.3, -.5))], ti=[(0, 6), (HIT_a, -12), (HIT_a + .2, 7)], le=[(a * .18, 7 if a % 2 else -6) for a in range(36, 44)], sq=[(0, 1), (HIT_a - .01, .86), (HIT_a + .12, 1.05), (HIT_a + .25, 1)]), noContacto=1, zBias=1.2, sinParp=1, oR=O('cubo', 1.9, kl(t, [(a * .18, -8 if a % 2 else 105) for a in range(36, 44)]), agua=1), oL=NADA); c["H"] *= GE
    if g > .01: c.setdefault("n2", {})["gor"] = round(g, 3)
    for j in range(7):      # el agua que tira
        v = (t - .36 * math.floor(t / .36)) - .03 * (j % 3)
        if 0 < v < .33: L_w = [pie[0] + 1.8 + (2.2 + .8 * H(j, 291)) * v, pie[1] + 2.75 + (1.8 + 1.2 * H(j, 292)) * v - 6 * v * v, pie[2] + .2]; s.ex["fxB"].append(['e%d' % (j % 3)] + [round(a, 3) for a in L_w] + [round(.45 + .7 * v, 3)] * 2 + [round(.95 * (1 - v / .36), 3), j])
    for w, id_, dx, dz, K in (("mr2", "mr2", -.62, .30, dict(c=[(0, "k_panico")], L=[(a * .15, (-.56, 1.0 if a % 2 else .62)) for a in range(44, 54)], R=[(a * .15, (.56, 1.0 if a % 2 else .62)) for a in range(44, 54)], le=[(a * .15, 9 if a % 2 else -7) for a in range(44, 54)])), ("mr3", "mr3", .86, -.35, dict(c=[(0, "k_susto")], L=[(a * .14, (-.34, 1.72 if a % 2 else 1.5)) for a in range(47, 57)], R=[(a * .14, (.34, 1.5 if a % 2 else 1.72)) for a in range(47, 57)], lk=[(0, (.9, .5))], le=[(a * .28, 5 if a % 2 else -5) for a in range(23, 29)]))):
        q = pj(s, w, id_, [bo_[0] + dx, bo_[1] - .30, bo_[2] + dz], dict(rap=1.6, **K), noContacto=1, zBias=.05, sinParp=1, oL=NADA, oR=NADA); q["H"] *= 1.35; q["corteP"] = [[round(bo_[0] + dx + e, 3), round(bo_[1] + .22, 3), round(bo_[2] + dz, 3)] for e in (-1, 1)]      # por debajo de la borda no se dibuja: las botas no asoman
    q = pj(s, 'mr3', 'mr4', [fl[0], fl[1] - 1.42, fl[2] - .05], dict(rap=1.6, c=[(0, "k_histerico")], L=[(a * .13, (-.44, 1.55 if a % 2 else 1.25)) for a in range(50, 62)], R=[(a * .13, (.44, 1.25 if a % 2 else 1.55)) for a in range(50, 62)], lk=[(0, (.3, .7))], le=[(a * .26, 6 if a % 2 else -6) for a in range(25, 31)]), noContacto=1, zBias=.42, sinParp=1, oL=NADA, oR=NADA); q["H"] *= 1.35
_mar0 = mar_a
def mar_a(t, s):      # la escena del mar, subida hasta debajo del avión, y con la luz entrando y saliendo poco a poco
    n = len(s.ch); ant = {k: s.ex.get(k) for k in ("marI", "hemiI", "solI", "entI", "niebla", "luzD", "luna", "nubes")}; _mar0(t, s)
    if not s.ex.get("barcos"): return
    w = ss(BJ0_a, BJ0_a + .30, t) * (1 - ss(BJ3_a - .30, BJ3_a, t)); e = s.ex; su = lambda p: [round(p[i] + OF_a[i], 3) for i in range(3)]
    for k, a in ant.items():
        if a is not None: e[k] = [round(x + (y - x) * w, 4) for x, y in zip(a, e[k])] if isinstance(a, (list, tuple)) else round(a + (e[k] - a) * w, 4)
    if w < .5: e.pop("dof", 0)
    for q in e["barcos"] + [e["bote"]]: q["p"] = su(q["p"])
    e["flota"] = [su(q[:3]) + q[3:] for q in e["flota"]]; e["fxB"] = [[q[0]] + su(q[1:4]) + q[4:] for q in e["fxB"]]; e["espuma"] = [[round(q[0] + OF_a[0], 3), round(q[1] + OF_a[2], 3)] + q[2:] for q in e["espuma"]]; e["focos"] = [[su(q[0])] + q[1:] for q in e["focos"]]
    for c in s.ch[n:]:
        c["foot"] = su(c["foot"])
        if "corteP" in c: c["corteP"] = [su(q) for q in c["corteP"]]
def bajaB_a(t):      # la botella que seguimos: por el hueco, abajo, y al gorro
    f = t * 30
    if not 200 <= f < 230: return None
    pie = gorroM_a(HIT_a); G_ = [pie[0] + OF_a[0], pie[1] + 3.62 + OF_a[1], pie[2] + .5 + OF_a[2]]; C_ = CAM
    if t >= HIT_a: y = t - HIT_a; return [G_[0] - 5.6 * y, G_[1] + 5.4 * y - 13 * y * y, G_[2] + 1.5 * y], giroM_a(C_, 96 + 900 * y, 10, 200 * y), 2.5
    x, yy, z = pr(C_, G_)[:3] if f > 208 else (540, 700, 30); k = ss(206.5, 215.6, f) ** 1.5
    a = kl(f, [(200, [640, 2500, 1.5]), (201, [610, 1650, 1.5]), (202, [580, 1120, 1.7]), (203, [560, 900, 1.9]), (206, [545, 820, 2.4]), (209, [560, 400, 3.4]), (211, [570, 130, 4.4]), (213, [560, -60, 5]), (216, [540, 0, 6])]); d = math.exp(lerp(math.log(a[2]), math.log(max(.5, z)), k)); return un(C_, lerp(a[0], x, k), lerp(a[1], yy, k), d), giroM_a(C_, 96 - 1500 * (HIT_a - t), 20 * math.sin(t * 9), 300 * t), lerp(1, 2.5, k)
# ================= TRAMO 1: LA BOMBA Y EL BASURERO =================
BAC_a = [V3_a + .10, SEN_a + .02, UNI_a + .12, BOM_a + .30, OTR_a + .30, EST_a + .14]; FUB_a = UNI_a + .12      # baches: la bomba bota y él con ella
def bache_a(t, L, h=.05): return sum((2.6 if b == FUB_a else 1) * (h * hop((t - b) / .24) + h * .35 * hop((t - b - .24) / .16)) for b in L if 0 <= t - b < .42)      # el de «única», el fuerte
def bal_a(t): y = t - FUB_a; return 0 if y < 0 else .24 * math.exp(-y * 1.5) * math.sin(y * 7.6)      # la bomba se balancea en sus cadenas
def bomba1_a(t):
    y = kl(t, [(0, -4.62), (.78, -4.62), (1.45, -2.95), (T1C_a, -2.90), (T2B_a, -.70), (99, -.70)]); z = kl(t, [(0, 0), (T1C_a, 0), (T2B_a, -.20), (TSU_a + .1, -.20), (SUE_a, 1.28), (99, 1.28)]); x = kl(t, [(0, 0), (T1C_a, 0), (T2B_a, .20), (TSU_a + .1, .20), (SUE_a, .27), (99, .27)]); ry = pi + kl(t, [(0, .85), (T1C_a, .85), (T2B_a, 1.15), (TSU_a + .1, 1.15), (SUE_a, .98), (99, .98)])
    b = bal_a(t); return [x + .55 * b, y + bache_a(t, BAC_a), z], [.08 + .035 * math.sin(t * 2.7) + .30 * b, ry + .03 * math.sin(t * 1.9) + .25 * b, .03 * math.sin(t * 2.3 + 1) - 1.1 * b]
CJA_a, CJB_a = manoP_a(C0_a, 'bo', av(0, -5.06, .05), un(C0_a, 612, 905, 2.6), 'L'), manoP_a(C0_a, 'bo', av(0, -5.06, .05), un(C0_a, 888, 805, 2.6), 'R')
LAB_a, OIDO_a = (.0, 1.165), (-.47, 1.38)      # la mano con la botella: la boca justo debajo de los labios · pegada a la oreja
def basurero1_a(t, s):
    if T1C_a + .1 < t < T2B_a + .12 or TSU_a < t < F2_a - .1 or t > CAE_a + .30: return
    p, r = bomba1_a(t); salta = bache_a(t - .05, BAC_a, .12); f = av(p[0], p[1] - .44 + salta, p[2] + (.05 if t < 3 else -.02)); le = dict(MONTA); le["L"] = [-150 - 90 * salta * 5, -60 - salta * 520]; le["R"] = [150 + 90 * salta * 5, -60 - salta * 420]
    if t < 3:      # vuelca la caja a sacudidas, la tira cuando está vacía y coge OTRA (el avión sigue cerca: se le ve pequeño, pero claro)
        sac = .10 * math.sin(t * 24) * (1 if t < .95 else 1.15 if t > 1.30 else 0); dx = lambda q, a, b: (q[0] + a, q[1] + b + sac); K2 = (CJA_a[0] - .02, CJA_a[1] + .10)
        L_ = [(0, dx(CJA_a, 0, 0)), (.95, (-.74, 1.50)), (1.06, (-.66, .96)), (1.20, (-.50, 1.66)), (1.32, dx(K2, 0, 0))]; R_ = [(0, dx(CJB_a, 0, 0)), (.95, (.34, .9)), (1.08, (.20, 1.0)), (1.20, (.30, 1.66)), (1.32, dx(CJB_a, 0, .10))]
        n = max(0, 5 - int(t / .17)) if t < 1.08 else max(0, 5 - int(max(0, t - 1.34) / .17)); cj = O('caja', 1.12, -20 - 9 * math.sin(t * 24), n=n, inv=1) if t < .95 else NADA if t < 1.08 else O('caja', 1.12, kl(t, [(1.08, -80), (1.20, -70), (1.34, -20)]) - 9 * math.sin(t * 24) * (t > 1.32), n=n, inv=1)
        pj(s, 'bo', 'bo', f, dict(rap=1.5, c=[(0, "k_burla"), (.66, "k_carcajada"), (T1C_a - .1, "k_burla")], L=L_, R=R_, lk=[(0, (.5, .7)), (.5, (.4, -.2))], ti=[(0, -9), (.30, 6), (.62, -8), (.95, 5), (1.32, -8), (1.62, 6), (1.92, -8)], le=[(0, 0), (.30, -4), (.62, 4), (.95, 0), (1.32, -5), (1.62, 5), (1.92, -4)]), legs=le, plano=1, noContacto=1, oL=cj, oR=NADA)
        return
    if t < 5:      # en la subida: ENTERO, mirando a cámara, con otra caja llena; la levanta al vernos
        k = ss(BD0_a + .02, BD0_a + .16, t); pj(s, 'bo', 'bo', f, dict(rap=1.5, c=[(0, "k_sorpresa"), (BD0_a + .05, "k_carcajada")], L=[(0, (-.34, .80)), (BD0_a + .02, (-.34, 1.02))], R=[(0, (.28, .78)), (BD0_a + .02, (.28, 1.00))], lk=[(0, (0, .1))], ti=[(0, 7), (BD0_a + .03, -9)], le=[(0, 4), (BD0_a + .03, -4)], imp=[(BD0_a + .02, .6)]), legs=le, plano=1, noContacto=1, zBias=.75, oL=O('caja', 1.12, 2 + 4 * math.sin(t * 15), n=5), oR=NADA)
        return
    L_ = [(0, (-.52, 1.02)), (EL_a, (-.56, 1.30)), (SEN_a + .1, (-.40, .84)), (SEN_a + .30, (-.56, 1.36)), (UNI_a - .05, (-.50, 1.02)), (SOP_a - .14, (-.26, .84)), (SOP_a + .03, LAB_a), (OTR_a - .08, (LAB_a[0] - .05, LAB_a[1] - .12)), (OTR_a + .04, LAB_a), (OTR_a + .36, (-.46, 1.06)), (OTR_a + .50, OIDO_a), (EST_a + .05, (-.42, 1.14)), (LAN_a - .20, (-.34, .92)), (LAN_a - .03, (-.40, 1.72)), (LAN_a + .18, (-.46, 1.10))]
    R_ = [(0, (.55, 1.20)), (EL_a + .05, (.60, 1.58)), (SEN_a - .04, (.62, 1.05)), (SEN_a + .07, (.50, .54)), (SEN_a + .28, (.66, 1.02)), (SEN_a + .50, (.56, .80)), (UNI_a + .02, (.40, .86)), (BOM_a - .06, (.66, 1.10)), (BOM_a + .05, (.60, .56)), (BOM_a + .20, (.64, .82)), (BOM_a + .31, (.60, .56)), (SOP_a - .12, (.42, .80)), (SOP_a + .04, (.26, .70)), (OTR_a + .07, (.28, .74)), (OTR_a + .40, (.44, .88)), (EST_a + .03, (.50, 1.22)), (LAN_a - .05, (.44, .84))]
    so = SOP_a + .02 <= t < OTR_a - .08 or OTR_a + .04 <= t < OTR_a + .32
    pj(s, 'bo', 'bo', f, dict(rap=1.25, c=[(0, "k_contento"), (UNI_a, "k_pillo"), (SOP_a - .04, "k_beso"), (OTR_a + .32, "k_sospecha"), (EST_a - .02, "k_asco"), (LAN_a + .05, "k_deadpan")], L=L_, R=R_, lk=[(0, (0, 0)), (EL_a, (.1, .3)), (SEN_a, (.3, -.5)), (UNI_a, (0, .1)), (SOP_a, (0, 0)), (OTR_a + .32, (-.9, .3)), (EST_a + .05, (0, 0))], ti=[(0, -6), (EL_a - .05, 8), (SEN_a, -5), (SEN_a + .28, 9), (UNI_a, -3), (BOM_a + .1, -6), (SOP_a, 3), (OTR_a, -7), (OTR_a + .34, -13), (EST_a + .05, 9), (EST_a + .2, -7), (LAN_a, 8)], le=[(0, 0), (EL_a, -4), (SEN_a + .1, 4), (UNI_a + .1, -3), (SOP_a - .12, 5), (SOP_a + .08, -4), (OTR_a - .06, 6), (OTR_a + .08, -7), (OTR_a + .34, 0), (LAN_a - .18, 7), (LAN_a - .02, -9)], sq=[(0, 1), (SOP_a - .12, 1.04), (SOP_a + .08, .96), (OTR_a - .05, 1.05), (OTR_a + .08, .94), (OTR_a + .34, 1)], b=[(EST_a, ult(3))]), legs=le, noContacto=1, zBias=.75, n2=dict(ex=dict(o='uu', c=[[-40, -6], [-40, -6]], b='infla' if int((t - SOP_a) * 30) % 6 < 3 else 'infla2')) if so else dict(ex=dict(o='DS', c=[[16, 14], [-34, 10]])) if EST_a <= t < LAN_a + .05 else None, sinParp=1 if SOP_a - .1 < t < EST_a + .3 else None, oL=O('botella', 1.0, kl(t, [(0, -14), (SOP_a - .05, -8), (SOP_a + .1, 0), (OTR_a + .30, 0), (OTR_a + .5, 14), (EST_a + .1, 6), (LAN_a - .05, -40)])) if t < LAN_a else NADA, oR=NADA)
# ================= TRAMO 1: BOTELLAS =================
CH0_a = [(720, 1010, 2.5, 200, 0), (815, 985, 2.45, 160, 10), (900, 1030, 2.4, 232, -10), (680, 1100, 2.25, 130, 10), (785, 1110, 2.1, 190, 20), (985, 1110, 2.2, 60, 0), (725, 1270, 1.7, 235, 10), (880, 1290, 1.55, 160, 25), (1020, 1330, 1.7, 205, 0), (640, 1480, 1.35, 105, 10), (815, 1530, 1.15, 198, 30), (1000, 1560, 1.15, 130, 10), (590, 1790, .85, 168, 35), (925, 1830, .78, 222, 25), (250, 1620, .74, 207, 38)]
# las que pasan ROZANDO la cámara: (t, x, y, z, ang, inc, vuelta). Las cuatro primeras, tres de ellas ya en el fotograma 0
ROZ_a = [
    [(0, 250, 1620, .74, 207, 38, 0), (.16, 150, 1500, .46, 250, 30, 30), (.30, -60, 1560, .33, 300, 10, 60), (.44, -900, 2000, .32, 350, 0, 90)],
    [(0, 815, 1530, 1.15, 198, 30, 0), (.20, 800, 1420, .62, 150, 34, -30), (.36, 760, 1330, .345, 96, 20, -50), (.47, 900, 1500, .31, 60, 6, -70), (.60, 1700, 2500, .31, 20, 0, -90)],
    [(.10, 800, 1000, 2.4, 190, 10, 0), (.36, 640, 1210, 1.0, 320, 30, 40), (.54, 470, 1300, .42, 430, 34, 80), (.66, 330, 1380, .31, 490, 20, 110), (.80, -300, 2700, .31, 540, 0, 140)],
    [(.38, 800, 1120, 2.6, 160, 0, 0), (.64, 900, 1400, 1.1, 60, 20, 60), (.82, 930, 1500, .46, -20, 30, 90), (.94, 1010, 1640, .33, -70, 14, 110), (1.06, 1900, 2300, .31, -110, 0, 130)],
    [(.66, 460, 900, 4.0, 200, 20, 0), (.96, 420, 1300, 1.3, 330, 30, 60), (1.14, 330, 1560, .46, 420, 24, 100), (1.26, 200, 1840, .33, 470, 10, 120), (1.38, -200, 3000, .33, 510, 0, 130)],
    # la lluvia: una enorme cada tercio de segundo, cada una por un sitio y a su manera
    [(1.18, 1250, 2500, .7, 20, -20, 0), (1.34, 800, 1600, .46, -40, 0, 20), (1.48, 600, 1420, .38, -74, 20, 0), (1.62, 720, 1560, .37, -112, 30, -20), (1.78, 1700, 2600, .40, -170, 30, -60)],
    [(1.44, 420, 900, 6.0, 190, 0, 0), (1.72, 300, 1330, 1.5, 300, 20, 60), (1.90, 210, 1540, .50, 390, 34, 110), (2.02, 110, 1690, .35, 440, 20, 130), (2.16, -500, 2400, .33, 490, 0, 150)],
    [(1.76, 620, 980, 7.0, 170, 10, 0), (2.02, 800, 1240, 1.5, 40, 30, -50), (2.17, 800, 1330, .64, -40, 50, -20), (2.29, 690, 1470, .48, -14, 66, 10), (2.44, 820, 3000, .42, 20, 50, 40)],
    # con la protagonista, sobre la selva
    [(2.62, 60, 2300, 1.5, 200, 0, 0), (2.86, 0, 1640, 1.15, 160, 10, 60), (3.00, -25, 1230, 1.27, 100, 16, 95), (3.10, 0, 900, 1.35, 60, 20, 120), (3.40, -80, -100, 1.3, -40, 10, 180)],
    [(3.02, 1130, -500, 1.2, 190, 20, 0), (3.30, 1030, 260, 1.35, 260, 10, 60), (3.56, 1110, 1000, 1.5, 330, 0, 120), (3.86, 1200, 1900, 1.4, 420, -10, 180)],
    [(3.66, -200, 500, 1.6, 90, 0, 0), (3.92, 110, 900, 1.5, 170, 20, 90), (4.16, 90, 1700, 1.3, 260, 20, 150), (4.34, 0, 2600, 1.2, 320, 20, 180)],
    [(3.02, 1500, -1300, .75, 150, 10, 0), (3.14, 1130, -150, .56, 172, 14, 40), (3.26, 1075, 820, .47, 196, 10, 80), (3.38, 1090, 1900, .44, 222, 6, 120), (3.50, 1400, 3300, .44, 250, 0, 150)],      # baja rozándonos por el borde derecho mientras ella gira: no la tapa
    # la subida: bajan y nos rozan
    [(4.10, 860, 250, 5.0, 185, -40, 0), (4.22, 900, 560, 1.3, 215, -40, 40), (4.30, 960, 900, .42, 240, -20, 60), (4.38, 1300, 2600, .32, 270, 0, 80)],
    [(4.18, 300, 300, 6.0, 170, -40, 0), (4.29, 130, 600, 1.3, 150, -40, -40), (4.36, -60, 1250, .44, 140, -20, -60), (4.44, -700, 2600, .32, 110, 0, -80)]]
_h3 = lambda j, k: H(j, k) - .5
_dl = [C1_a[i] - PAV_a[i] for i in range(3)]; _nl = math.sqrt(sum(v * v for v in _dl)); EJ_a = [v / _nl for v in _dl]; _, _F1, RJ_a, UJ_a = ejes(C1_a)[:4]      # la recta avión → cámara y los ejes de la pantalla de F1
LL_a = []      # la lluvia: seiscientas, cada una con su hora, su velocidad, su abertura, su giro y su tamaño; salen a cajas (apretones y claros), no en filas
_cj = [(.44, 120), (.60, 90), (.80, 60), (.95, 80), (1.16, 46), (1.34, 72), (1.60, 36), (1.74, 60), (2.00, 36)]
for _c, (_t, _n_) in enumerate(_cj):
    _a, _b = 1.0 * _h3(_c, 51), .46 + .40 * H(_c, 52)
    for _k in range(_n_):
        j = len(LL_a); g = lambda q: (H(j, q) + H(j, q + 1) + H(j, q + 2) - 1.5) / 1.5
        LL_a.append(dict(t=_t + .20 * H(j, 61) ** 2, v=26 + 34 * H(j, 62), a=.55 * _a + .62 * g(63), b=max(.16, _b + .46 * g(66)), o=[.9 * _h3(j, 69), (bomba1_a(_t)[0][1] + .7 - .5 * H(j, 70)) if j % 3 else -1.2 - .5 * H(j, 70), (.9 if j % 3 else 3.4) * _h3(j, 71)], r=[H(j, 72) * 6.3, H(j, 73) * 6.3, H(j, 74) * 6.3], w=[16 * _h3(j, 75), 7 * _h3(j, 76), 16 * _h3(j, 77)], s=.62 + .75 * H(j, 78) ** 1.6, q=H(j, 79) * 6.3))
def lluvia_a(t, B):
    for L in LL_a:
        y = t - L["t"]
        if y <= 0: continue
        d = L["v"] * y * (1 - .35 * math.exp(-y * 3)); ab = d * (.55 + .45 * min(1, d / 14)); w = 1.1 * math.sin(y * 3.1 + L["q"]) * min(1, d / 14); x0 = av(*L["o"])
        p = [x0[i] + EJ_a[i] * d + RJ_a[i] * (L["a"] * ab + w) - UJ_a[i] * (L["b"] * ab - .6 * w) for i in range(3)]; z = pr(CAM, p)[2]
        if z < 1.6: continue
        B.append(r3(p) + [round(L["r"][i] + L["w"][i] * y, 3) for i in range(3)] + [round(L["s"] * (1 + 2.4 * min(1, d / 11)) * min(1, .25 + y * 5), 3)])
def hueco_a(t, B):      # alrededor de su cara no pasa ninguna por delante hasta que la cámara se aleja: las aparta a los lados
    w = ss(.04, .22, t) * (1 - ss(1.05, 1.40, t)); q = bomba1_a(t)[0]; a = pr(CAM, av(q[0], q[1] - .44, q[2] + .05)); _, _, r_, u_ = ejes(CAM)[:4]
    if w <= 0: return
    g = math.radians(CAM[7]); hx, hy = a[0] + math.sin(g) * 1.62 * a[3], a[1] - math.cos(g) * 1.62 * a[3]; c = pr(CAM, av(q[0], q[1] + 1.2, q[2]))
    for b in B:
        x, y, z = pr(CAM, b[:3])[:3]
        if z > c[2] + .25 or z < .05: continue
        k = a[3] * a[2] / z; R = .46 * a[3] + .15 * k; d = max(1, math.hypot(x - hx, y - hy))
        if d < 2.6 * R: n = (d ** 4 + R ** 4) ** .25 - d; n *= w / k; dx, dy = (x - hx) / d * n, (y - hy) / d * n; c_, s_ = math.cos(g), math.sin(g); b[:3] = r3([b[i] + r_[i] * dx - u_[i] * dy for i in range(3)])
def separa_a(B, fijo=None, zm=3.6):      # las que pasan cerca no se atraviesan: se empujan lo justo
    f = ejes(CAM)[1]; C = [b for b in B if .1 < sum((b[i] - CAM[i]) * f[i] for i in range(3)) < zm]; L = [list(b[:3]) for b in C]; e = [b[6] for b in C]
    if fijo: L.append(list(fijo[0])); e.append(fijo[1])
    for _ in range(4):
        for i in range(len(C)):
            for j in range(i + 1, len(L)):
                v = [L[i][k] - L[j][k] for k in range(3)]; m = .19 * (e[i] + e[j])
                if abs(v[0]) > m or abs(v[1]) > m or abs(v[2]) > m: continue
                d = math.sqrt(v[0] ** 2 + v[1] ** 2 + v[2] ** 2)
                if d >= m: continue
                u = (m - d) / max(d, .02); q = j < len(C); a = .5 if q else 1
                for k in range(3):
                    L[i][k] += v[k] * u * a
                    if q: L[j][k] -= v[k] * u * a
    for b, l in zip(C, L): b[:3] = r3(l)
GOL_a = CAP_a + .07; REB_a = round(GOL_a * 30) / 30      # una botella suelta le rebota en la gorra (REB_a: el fotograma del toque)
def aplasta_a(t): y = (t - REB_a) * 30; return 0 if y <= -.5 else kl(y, [(-.5, .55), (0, .75), (1, 1), (2, .45), (3, -.22), (4.5, .08), (6, 0), (99, 0)])      # cuánto se hunde la copa de la gorra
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
    if T2B_a < t < T2B_a + .34:      # la cámara sube atravesando la lluvia
        k = min(1, (t - T2B_a) / .07) * (1 - ss(T2B_a + .24, T2B_a + .34, t))
        for j in range(46):
            d = ((H(j, 21) - t * 2.5) % 1) * 34 + .7; a = H(j, 22) * 6.283; ra = .95 + 5.5 * H(j, 23) ** 1.3; B.append(r3([CAM[i] + ejes(CAM)[1][i] * d + ejes(CAM)[2][i] * math.cos(a) * ra + ejes(CAM)[3][i] * math.sin(a) * ra for i in range(3)]) + [round(v, 4) for v in giroM_a(CAM, 180 + 160 * _h3(j, 24), -50 + 50 * H(j, 25), 300 * H(j, 26))] + [round(k * min(1, (34.7 - d) / 6) * (1 + .5 * H(j, 27)), 3)])
    # las que se salen de las cajas por el hueco, por los dos lados y a tandas
    for c, (t0, x0, n) in enumerate(((SUE_a + .40, -.62, 12), (HUN_a + .05, .62, 7), (TUU_a - .05, -.62, 7), (TIR_a + .12, .62, 20))):
        for j in range(n):
            y = t - t0 - .045 * j - .03 * H(j, 30 + c)
            if 0 <= y < .9: sg = 1 if x0 < 0 else -1; w = av(x0 * (1 - .25 * H(j, 31 + c)) + sg * y * (.3 + .9 * H(j, 32 + c)), -.72 + (.9 + .9 * H(j, 37 + c)) * y - 4.9 * y * y, -2.35 + .2 * H(j, 33 + c) + 1.7 * y * (.35 + H(j, 34 + c))); B.append(r3(w) + [round(H(j, 35 + c) * 6 + y * 9 * _h3(j, 38 + c) * 2, 3), round(H(j, 36 + c) * 6, 3), round(y * 8 * (H(j, 39 + c) + .3), 3), 1])
    if BJ0_a - .06 < t < BJ3_a + .06: B[:] = [b for b in B if math.dist(b[:3], CAM[:3]) > .85]      # al agacharse por el hueco ninguna atraviesa la cámara (salía cortada)
    for K in ROZ2_a: pasa_a(B, t, K)
    if F2_a - .05 < t < SEN_a + .2:      # el bandazo: botellas rodando por el aire dentro de la bodega mientras la cámara gira
        for j in range(16):
            y = t - F2_a - .25; w = av(-1.02 + 1.5 * H(j, 41) ** 1.6 + .5 * y * (H(j, 42)), -.75 + 1.5 * H(j, 43) + (1.3 + H(j, 44)) * y - 4.2 * y * abs(y), -1.7 + 2.7 * H(j, 45) + .9 * y)
            if abs(w[1] - AV[1]) < 2.2 and pr(CAM, w)[2] > .3: B.append(r3(w) + [round(H(j, 46) * 6 + 13 * _h3(j, 47) * t, 3), round(H(j, 48) * 6, 3), round(H(j, 49) * 6 + 13 * _h3(j, 50) * t, 3), 1])
    if t > CAE_a:      # y abajo van cayendo otras con ella: pocas, cada una en su sitio
        u = lin(CAE_a, T_2, t); e = ss(.03, .12, u) * (1 - ss(.66, .86, u))
        for j, (x, y, z) in enumerate([(170, 330, 3.4), (905, 250, 5.0), (980, 1120, 3.0), (110, 1130, 4.6), (330, 1690, 3.2), (820, 1740, 4.2), (560, 180, 9), (250, 760, 11), (860, 700, 12), (640, 1560, 13), (420, 420, 17), (740, 1250, 18)]):
            y += 190 * (u - .5) * (1 if j % 2 else -1.2); x += 26 * math.sin(t * 5 + j)
            if e > .02: B.append(r3(un(CAM, x, y + 1500 * (1 - ss(.03, .22, u)) - 2600 * ss(.64, .86, u), z)) + [round(v, 4) for v in giroM_a(CAM, 360 * H(j, 104) + 420 * _h3(j, 105) * t, 50 * math.sin(t * 4 + j), 300 * _h3(j, 106) * t)] + [1])
    if REB_a - .24 < t < REB_a + .34:      # la que le rebota en la gorra: dibujada, como las de la mano, para que pase SIEMPRE por delante. Toca el borde de arriba, lo hunde un fotograma y sale despedida
        y = t - REB_a; v = max(0, y - .05); c = [.02 + (1.1 * y if y < 0 else 1.15 * v), 1.556 - 3.7 * y - 3.0 * y * y if y < 0 else 1.673 - .156 * aplasta_a(t) if y < .05 else 1.517 + 4.3 * v - 4.8 * v * v]; an = 96 + (560 * y if y < 0 else -430 * v)
        p = av(c[0] - .073 * math.sin(rad(an)), c[1] - .073 * math.cos(rad(an)), -4.60); suelto(s, 'rebote', 'botella', [CAM[i] + .84 * (p[i] - CAM[i]) for i in range(3)], an, .84, plano=1, zBias=.9)      # más cerca y más pequeña: se ve igual y se pinta siempre encima de él
    hueco_a(t, B); prota_a(t, s); q = s.ex.get("botella"); separa_a(B, (q["p"], .6 * q.get("s", 1)) if q else None)
    amb(s, botellas=B[:700])
# pasadas grandes: una en la caída; dentro del avión, al volcarse las cajas, tres vienen a la cámara; y dos en el latigazo hacia él
ROZ2_a = [[(CAE_a + .22, -100, -400, 2.2, 160, -20, 0), (CAE_a + .36, 10, 560, 1.1, 30, 10, 70), (CAE_a + .48, 40, 1500, .7, 0, 20, 120), (CAE_a + .58, -300, 2900, .5, -50, 20, 150)],
    [(SUE_a + .46, 120, 1330, 1.5, 120, 0, 0), (SUE_a + .66, 260, 1230, .70, 210, 30, 50), (SUE_a + .82, 200, 1450, .40, 280, 30, 80), (SUE_a + .98, -400, 2500, .33, 340, 10, 100)],
    [(TIR_a + .14, 960, 1300, 1.7, 240, 0, 0), (TIR_a + .34, 860, 1250, .85, 130, 30, 60), (TIR_a + .52, 800, 1480, .46, 30, 34, 110), (TIR_a + .68, 760, 2700, .33, -40, 20, 140)],
    [(BAS_a + .02, 180, 1900, 1.1, 30, 0, 0), (BAS_a + .18, 230, 1690, .62, -60, 20, 60), (BAS_a + .32, 130, 1880, .46, -110, 20, 90), (BAS_a + .46, -500, 2500, .36, -170, 0, 110)],
    [(F2_a + .03, -500, 1500, .8, 60, 10, 0), (F2_a + .15, 120, 1180, .62, 120, 20, 50), (F2_a + .28, 640, 1230, .56, 190, 30, 100), (F2_a + .42, 1500, 1700, .5, 270, 20, 150)],
    [(F2_a + .16, -400, 500, 1.1, 200, 0, 0), (F2_a + .30, 260, 560, .95, 270, 20, 60), (F2_a + .42, 820, 820, .9, 330, 20, 110), (F2_a + .56, 1700, 1500, .8, 400, 10, 160)]]
# ================= LA PROTAGONISTA (vacía desde que aparece): en «cerveza» viene DE FRENTE contra la cámara, de boca, hasta llenar la pantalla; rebota, enseña la etiqueta; en «vacías» se da la vuelta, silencio, una sacudida y cae UNA gota =================
GIR_a = VAC_a - .12      # empieza a darse la vuelta
SA1_a, SA2_a = VAC_a + .17, VAC_a + .27      # la sacudida: dos golpes seguidos
GOT_a = VAC_a + .33      # se desprende la única gota
KB_a = 4.6      # todo ×4,6 y 4,6 veces más lejos: se ve igual y no la corta el plano de la cámara
PK_a = [(T1C_a - .02, 980, 2300, 5.0), (T1C_a + .14, 800, 1300, 1.9), (CER_a - .05, 556, 930, .42), (CER_a + .03, 540, 950, .268), (CER_a + .10, 541, 940, .266), (CER_a + .18, 545, 860, .36), (CER_a + .34, 560, 780, .58), (CER_a + .55, 552, 760, .66), (GIR_a, 540, 740, .76), (VAC_a + .08, 560, 660, .84), (T2B_a - .10, 552, 590, .86), (T2B_a - .02, 556, 610, .86), (T2B_a + .06, 600, 1500, .80), (T2B_a + .13, 700, 4200, .80)]
AK_a = [(T1C_a - .02, [-230, 10, -60]), (T1C_a + .14, [-70, 52, -30]), (CER_a - .05, [-8, 84, -6]), (CER_a + .03, [0, 91, -2]), (CER_a + .10, [3, 91, 0]), (CER_a + .28, [14, 24, -14]), (CER_a + .38, [11, 14, 12]), (CER_a + .50, [1, 9, 62]), (CER_a + .66, [-12, 7, 136]), (GIR_a, [-16, 8, 184]), (VAC_a + .07, [187, 12, 184]), (VAC_a + .15, [179, 12, 180]), (SA1_a, [180, 12, 180]), (T2B_a, [183, 14, 185]), (T2B_a + .13, [215, 30, 190])]      # antes de darse la vuelta gira sobre sí misma (la etiqueta está a los dos lados)
def prota_a(t, s):
    q_ = bajaB_a(t)
    if q_: amb(s, botella=dict(p=r3(q_[0]), r=[round(v, 4) for v in q_[1]], s=round(q_[2], 3)))
    if PK_a[0][0] < t < PK_a[-1][0]:
        an, inc, sp = kl(t, AK_a); tr = sum(h * math.sin(pi * lin(a, a + .11, t)) for a, h in ((SA1_a, 80), (SA2_a, 120)))      # cada golpe: sube y baja de golpe
        B_ = enC_a(CAM, PK_a, t); q = pr(CAM, B_); B_ = un(CAM, q[0], q[1] - tr, q[2] * KB_a); amb(s, botella=dict(p=r3(B_), r=[round(v, 4) for v in giroM_a(CAM, an, inc, sp)], s=KB_a))
        _, F_, R_, U_ = ejes(CAM)[:4]; b = rad(inc); aa = rad(an); d = [math.cos(b) * (R_[i] * math.sin(aa) + U_[i] * math.cos(aa)) - F_[i] * math.sin(b) for i in range(3)]; bo = [B_[i] + d[i] * .212 * KB_a for i in range(3)]; gi = lambda a=0: [round(v, 4) for v in giroM_a(CAM, a)]
        if SA1_a + .02 <= t < T2B_a + .10:      # la única: asoma en la boca, se descuelga, se estira, se suelta y cae hacia la cámara, por debajo de la botella
            y = t - GOT_a
            if y < 0: k = lin(SA1_a + .02, GOT_a, t); z0 = .012 + .030 * k; e = 1 + .75 * k * k; w = [bo[i] - U_[i] * KB_a * (.004 + z0 * e * .42) for i in range(3)]; g = [r3(w) + [round(z0 * KB_a, 4), gi(3 * math.sin(t * 30)), round(e, 3)]]
            else:
                a = GOT_a; F_g = [(a, [556, 1075, .86], .042, 1.75), (a + .05, [556, 1150, .76], .047, 1.30), (a + .10, [555, 1240, .66], .050, .95), (a + .13, [554, 1315, .57], .053, 1.05), (a + .163, [552, 1445, .46], .056, 1.08), (a + .196, [550, 1680, .38], .060, 1.05), (a + .23, [548, 2060, .32], .064, 1.02), (a + .263, [546, 2700, .28], .066, 1.0), (T2B_a + .10, [546, 4200, .27], .066, 1.0)]      # se suelta ya y cae más deprisa que crece: el hueco con la boca se abre en cada fotograma
                x, yy, z = kl(t, [(q_[0], q_[1]) for q_ in F_g])
                g = [r3(un(CAM, x, yy, z * KB_a)) + [round(kl(t, [(q_[0], q_[2]) for q_ in F_g]) * KB_a, 4), gi(4 * math.sin(t * 22)), round(kl(t, [(q_[0], q_[3]) for q_ in F_g]), 3)]]
            amb(s, gotas=g)
    elif LAN_a <= t < T_2:
        y = t - LAN_a; h = av(.27 + .42, .66, 1.18); w = [h[0] - .5 * y, h[1] + 2.4 * y - 6 * y * y, h[2] - 3.4 * y]; u = lin(CAE_a, T_2, t); k = ss(LAN_a + .05, LAN_a + .15, t); q = un(CAM, 560 + 130 * math.sin(u * 7), kl(t, [(LAN_a, 90), (CAE_a + .02, 105), (CAE_a + .05, 330), (CAE_a + .085, 560), (CAE_a + .14, 660), (T_2, 900)]) + 2600 * lin(.80, 1, u) ** 2, kl(u, [(0, 1.5), (.35, 1.25), (.62, .95), (1, 1.0)])); amb(s, botella=dict(p=r3(mix(w, q, k)), r=[round(v, 4) for v in giroM_a(CAM, -35 + 800 * y, 24 * math.sin(y * 9), 120 * y)]))
# ================= TRAMO 1: EL CAPITÁN =================
VOL_a = av(.0, -.02, -4.45)
def gvol_a(t): y = t - SUE_a; return 11 * math.sin(t * 9) * (1 - ss(SUE_a - .05, SUE_a, t)) + (0 if y < 0 else 900 * (1 - math.exp(-y * 1.1)) + 30 * math.sin(y * 3))
M3_a = un(C3_a, 92, 500, 2.9)
def capitan1_a(t, s):
    if not T2B_a + .24 < t < V3_a + .22: return
    g = rad(gvol_a(t)); wl = lambda d: [VOL_a[0] + d * .165 * math.cos(g), VOL_a[1] - d * .165 * math.sin(g), VOL_a[2]]; R0 = SUE_a + .16
    f, lg, w, v = va('ca', t, [(R0, 0, -4.72), (R0 + .16, .28, -4.72), (R0 + .30, .27, -4.25), (NOS_a - .10, .12, -2.92), (YTU_a, .16, -2.92), (YTU_a + .22, .04, -2.84), (F2_a, .07, -2.84), (F2_a + .2, .04, -2.80)], 190, 130)
    y = -.86 - .24 * ss(-4.66, -4.50, f[1]) + .20 * hop((t - SUE_a + .02) / .22) + .09 * hop((t - BAS_a) / .16) + .07 * hop((t - BAS_a - .24) / .15); fo = av(f[0], y, f[1]); bl, br = (-.56, 1.42 + .26 * w), (.56, 1.42 - .26 * w)      # corre con los brazos abiertos, haciendo equilibrio
    # una mano por gesto y gestos largos: agarrado a la cuaderna con la izquierda, la derecha cuenta; en «barcos», las dos a la gorra; en «tú», el dedo; en «basura», los dos puños abajo
    L_ = [(0, anca(wl(-1))), (SUE_a, (-.56, 1.62)), (R0 + .10, bl), (NOS_a - .23, (-.74, 1.46)), (NOS_a - .16, anca(M3_a)), (BAR_a - .06, (-.56, 1.36)), (BAR_a + .04, (-.36, 1.80)), (YTU_a - .06, (-.52, 1.20)), (TIR_a - .02, (-.46, .98)), (BAS_a - .10, (-.56, 1.36)), (BAS_a + .07, (-.60, .72)), (BAS_a + .34, (-.50, 1.10))]
    R_ = [(0, anca(wl(1))), (SUE_a, (.56, 1.66)), (R0 + .10, br), (NOS_a - .10, (.62, 1.36)), (NOS_a - .02, (.62, 1.16)), (NOS_a + .045, (.40, .34)), (HUN_a + .04, (.40, .32)), (BAR_a - .08, (.60, 1.34)), (BAR_a + .03, (.36, 1.82)), (YTU_a - .02, (.64, 1.34)), (TUU_a + .02, (.72, 1.04)), (TIR_a + .10, (.60, .70)), (TIR_a + .30, (.66, .92)), (BAS_a - .08, (.62, 1.30)), (BAS_a + .07, (.58, .80)), (BAS_a + .32, (.56, 1.26)), (BAS_a + .42, (.34, 1.70))]
    c = pj(s, 'ca', 'ca', fo, dict(rap=1.15, c=[(0, "k_preocupado"), (GOL_a, "k_sorpresa"), (SUE_a - .03, "k_susto"), (NOS_a - .1, "k_histerico"), (BAR_a, "k_panico"), (YTU_a - .06, "k_rabia")], L=L_, R=R_, lk=[(0, (-.3, -.3)), (GOL_a + .02, (.5, 1)), (GOL_a + .30, (-.6, .2)), (SUE_a, (0, .2)), (HUN_a, (.2, -.7)), (BAR_a, (0, .1)), (YTU_a, (.3, -.2)), (TIR_a, (.2, -.9)), (BAS_a, (0, .1))], ti=[(0, -6), (GOL_a, 11), (GOL_a + .12, -3), (GOL_a + .30, -9), (SUE_a, -8), (NOS_a, 6), (NOS_a + .07, -9), (BAR_a, 8), (YTU_a, -8), (TIR_a + .1, 7), (BAS_a + .05, -7), (F2_a, 5)], le=[(0, 3), (GOL_a, 7), (GOL_a + .14, -3), (GOL_a + .28, -6), (SUE_a, -7), (R0 + .06, 9), (NOS_a - .1, -5), (HUN_a + .1, 6), (BAR_a, -6), (YTU_a + .02, 7), (TIR_a + .12, 4), (BAS_a + .05, -6), (F2_a, 3)], sq=[(0, 1), (REB_a - .02, .94), (REB_a + .10, 1.04), (REB_a + .24, 1)], imp=[(SUE_a + .22, .5), (HUN_a + .12, .5), (BAS_a + .16, .7), (BAS_a + .40, .5)], b=[(NOS_a, tw(2, "barcos", 0, True))]), sinParp=1, legs=lg or dict(hip=[0, 10], L=[-60, 0], R=[90, 0], rotL=0, rotR=0, kneeOut=.3), noContacto=1, buf=round(.75 + .25 * math.sin(t * 6), 2), oL=NADA, oR=NADA, libre=[[*M3_a, .25]] if NOS_a - .1 < t < BAR_a + .1 else None)
    if YTU_a <= t < F2_a + .30:      # la bronca: cejas de rabia y dientes; en «basura», además, los ojos fuera de las órbitas
        gr = t >= BAS_a - .04; c["n2"] = dict(ex=dict(o='oo' if gr else 'DD', c=[[26, 30], [26, 30]] if gr else [[24, 28], [24, 28]], b=('alarido', 'grito', 'dientes')[int((t - YTU_a) / .11) % 3] if t < F2_a - .05 else 'dientes'))
    if abs(aplasta_a(t)) > .01: c.setdefault("n2", {})["gor"] = round(aplasta_a(t), 3)
    a, b = pr(CAM, VOL_a), pr(CAM, av(0, -.86, -4.70)); e = a[3] * 1.46 / 1700; l = math.hypot(b[0] - a[0], b[1] - a[1]) / e      # la columna llega SIEMPRE a su pie, atornillado a la tarima (el escalón está en z −4,62)
    suelto(s, 'columna', 'columna', VOL_a, math.degrees(math.atan2(-(b[0] - a[0]), b[1] - a[1])), 1, dict(l=round(l, 1)), plano=1, zBias=0); suelto(s, 'volante', 'volante', [VOL_a[0], VOL_a[1], VOL_a[2] + .03], gvol_a(t), 1, plano=1, zBias=.1)
def cajas1_a(t):      # con el avión ladeado, las cajas resbalan y se asoman al hueco
    k = ss(SUE_a + .15, SUE_a + .55, t) + .06 * golpe(t, SUE_a + .55, 7, 20); v = ss(TIR_a - .15, TIR_a + .18, t); w = .03 * math.sin(t * 5); b = bache_a(t, [F2_a + .14, V3_a + .10], .10)
    return [dict(p=[.90, -1.10, -3.60], r=[0, -.12, 0]), dict(p=[.88 - .04 * k, -.73, -3.64], r=[0, .15 + .2 * k, 0]), dict(p=[-.86 + .05 * k, -1.10, -3.9], r=[0, .2, 0]), dict(p=[-.84 + .10 * k, -1.10 + .20 * k, -3.0 + .65 * k], r=[.35 * k, .2 + .3 * k, .42 * k + w * k]), dict(p=[.86 - .04 * k, -1.10 + .08 * k + .12 * v, -2.75 + .55 * k], r=[-.45 * k + .55 * v, -.35 * k, -.30 * k - .4 * v]),
            dict(p=[-.72, -1.02, 2.95], r=[0, .3, 0], v=1), dict(p=[.80, -1.02, 3.2], r=[0, -.3, 0]), dict(p=[.78, -.65, 3.22], r=[0, .1, 0], v=1), dict(p=[-.10, -1.02, 3.7], r=[0, .15, 0]),
            dict(p=[-1.0, -.90 + b, -.95], r=[0, pi / 2 + .06, .05]), dict(p=[-1.0, -.90 + .7 * b, .05], r=[0, pi / 2 - .10, .04]), dict(p=[-.98, -.53 + 1.6 * b, -.55], r=[2 * b, pi / 2 + .16, .05 + b]), dict(p=[-1.0, -.90 + b, -1.86], r=[0, pi / 2 + .03, .05]), dict(p=[-.99, -.53 + 1.4 * b, -1.50], r=[b, pi / 2 - .08, .05 + b])]      # estas cinco, estibadas contra la pared izquierda: lo que se ve en el latigazo
L0_a, L1_a, L3_a = lunaEn(C0_a, 1010, 590, 1.35), lunaEn(C1_a, 640, 470, 3.6), lunaEn(C3_a, 600, 660, 1.5)
NU0_a = [un(C0_a, x, y, z) + [w, o, k, c] for x, y, z, w, o, k, c in [(250, 1600, 230, 200, .9, 0, '#4f74c4'), (880, 1690, 210, 210, .9, 1, '#5a80cc'), (560, 1850, 170, 210, .95, 2, '#7296de'), (60, 1880, 140, 130, .95, 3, '#84a8ea'), (1040, 1890, 130, 120, .95, 0, '#84a8ea')]]
_c25 = CAM1_a(T1C_a + .52); NU2_a = [un(_c25, x, y, z) + [w, o, k, c] for x, y, z, w, o, k, c in [(100, 1050, 150, 130, 1, 0, '#7f9fe0'), (980, 900, 170, 150, 1, 1, '#8fb0f0'), (560, 1180, 120, 110, 1, 2, '#7296de'), (1200, 1280, 110, 110, 1, 3, '#8fb0f0'), (-60, 1420, 90, 90, .95, 1, '#9cbcf6'), (640, 1560, 80, 70, .9, 0, '#8fb0f0'), (300, 760, 190, 150, 1, 3, '#6f93dc'), (420, 1830, 100, 110, 1, 0, '#6f93dc'), (1060, 1760, 120, 110, 1, 2, '#7f9fe0')]]      # banco de nubes que se atraviesa al volcarse hacia abajo
_c25b = CAM1_a(T1C_a + .34); NU2_a += [un(_c25b, x, y, z) + [w, 1, k, c] for x, y, z, w, k, c in [(150, 1500, 210, 190, 2, '#7296de'), (900, 1620, 200, 190, 0, '#6f93dc'), (520, 1250, 260, 200, 1, '#5f86d8'), (1000, 900, 280, 190, 3, '#5579cf'), (60, 800, 300, 190, 0, '#5579cf')]]      # y otro más abajo: tapa el borde del mundo al volcarse
_c26 = CAM1_a(T2B_a + .20); NU6_a = [un(_c26, x, y, z) + [w, .95, k, c] for x, y, z, w, k, c in [(60, 300, 150, 120, 0, '#7f9fe0'), (1040, 520, 170, 130, 1, '#8fb0f0'), (80, 1500, 140, 120, 2, '#7f9fe0'), (1000, 1700, 150, 120, 3, '#8fb0f0'), (560, 20, 200, 130, 1, '#6f93dc')]]
_c27 = CAM1_a(T2B_a + .06); NU6_a += [[round(_c27[0] + 560 * math.sin(rad(a - 3)), 1), round(_c27[1] - 34 + 16 * (i % 2), 1), round(_c27[2] - 560 * math.cos(rad(a - 3)), 1), 290, 1, i % 4, c] for i, (a, c) in enumerate([(-40, '#31529f'), (-21, '#3b61b4'), (-4, '#2c4a94'), (14, '#3b61b4'), (32, '#31529f')])]      # banco de nubes en el horizonte: no se ve la raya donde acaba el mar
def NU1_a(t):      # jirones que la cámara va dejando atrás mientras cae: suben por los lados
    L_ = []
    for j, (k0, x, y, z, w, c) in enumerate([(1.25, -500, 1500, 34, 26, '#8fb0f0'), (1.55, 1500, 1350, 40, 30, '#7f9fe0'), (1.95, -300, 1750, 30, 26, '#9cbcf6'), (2.35, 1300, 1700, 34, 30, '#8fb0f0'), (2.6, 200, 2000, 36, 34, '#9cbcf6')]): L_.append(r3(un(CL_a(k0), x, y, z)) + [w, .62, j % 4, c])
    return L_
NU3_a = [un(C3_a, x, y, 90) + [90, .9, i, '#6f93dc'] for i, (x, y) in enumerate([(200, 1750), (620, 1850), (1000, 1760)])]
V4M_a = V8(av(-.06, .34, -1.6), av(-.05, .15, 2.8), 53); NU4_a = [un(V4M_a, x, y, 80) + [w, .95, i, c] for i, (x, y, w, c) in enumerate([(150, 1700, 70, "#5f86d8"), (900, 1720, 76, "#4f74c4"), (520, 1840, 80, "#7296de"), (1000, 1900, 60, "#84a8ea"), (60, 1910, 60, "#84a8ea")])]
NU5_a = [[-9, 300, 6, 20, .8, 2, '#8fb0f0'], [12, 288, 16, 26, .85, 0, '#7f9fe0'], [-16, 276, 22, 30, .8, 3, '#8fb0f0'], [14, 250, 30, 30, .8, 1, '#9cbcf6'], [-34, 262, -6, 60, .75, 0, '#7f9fe0'], [40, 236, 2, 70, .8, 1, '#8fb0f0'], [-16, 196, -26, 44, .7, 2, '#9cbcf6'], [30, 160, -14, 46, .7, 3, '#8fb0f0'], [-30, 128, -8, 40, .6, 1, '#9cbcf6'], [20, 100, -22, 30, .5, 0, '#9cbcf6']]      # las de la caída a la base
_c39 = CAI_a(CAE_a + .30); NU5_a = [q for q in NU5_a if q[1] > 205] + [un(_c39, x, y, z * .42) + [w * .42, o, k, c] for x, y, z, w, o, k, c in [(260, 820, 150, 150, 1, 0, '#7f9fe0'), (860, 900, 140, 140, 1, 1, '#8fb0f0'), (560, 1080, 120, 110, .95, 2, '#9cbcf6'), (520, 430, 190, 210, 1, 3, '#7f9fe0'), (980, 560, 180, 190, 1, 1, '#8fb0f0')]]
def mezC_a(a, b, u): A, B = [[int(c[i:i + 2], 16) for i in (1, 3, 5)] for c in (a, b)]; return "#" + "".join("%02x" % round(x + (y - x) * u) for x, y in zip(A, B))
def de_b_a(t, s, F_):      # lo que hay en la base lo ponen los de B, también mientras la cámara llega o se va
    for f in F_: f(t, s)
def mundo1_a(t, s):
    TB0 = T_2 - .40
    if t > TB0: de_b_a(t, s, FB2)
    e = s.ex; G = lambda K: kl(t, K); A_ = T1B_a; B_ = T2A_a; C_ = TSU_a; D_ = V3_a + .2; E_ = CAE_a + .1; Z = T_2
    lz = G([(0, [.55, .42, -.72]), (.6, [.55, .42, -.72]), (A_, [-.35, .30, -.80]), (T1C_a, [-.35, .30, -.80]), (B_, [-.45, .62, -.35]), (T2B_a, [-.45, .62, -.35]), (C_ - .1, [-.35, .35, -.85]), (F2_a, [-.35, .35, -.85]), (D_, [.35, .5, .6]), (E_, [.35, .5, .6]), (Z, [-.55, .62, .50])])
    lu = G([(0, L0_a), (.6, L0_a), (A_ - .08, L1_a), (T1C_a, L1_a), (B_, [-.10, .34, -.94, 1.6]), (T2B_a, [-.10, .34, -.94, 1.6]), (T2B_a + .24, [-.10, math.tan(rad(28)), -.99, 1.6]), (C_, L3_a), (Z - .4, L3_a), (Z, [-.30, .62, -1, .9])])
    if T2B_a < t < T2B_a + .24:      # en la subida la luna baja por la pantalla a paso igual (unos 12° por fotograma), sin saltar
        e_ = math.degrees(_ang(CAM)[4]) + kl((t - T2B_a) * 30, [(0, 48), (1, 37), (2, 25.5), (3, 14), (4, 2.5), (5, -9), (6, -19.5), (7, -27), (8, -27)]); lu = [-.10 * math.cos(rad(e_)), math.sin(rad(e_)), -math.cos(rad(e_)), 1.6]
    p, r = bomba1_a(t); b = dict(lampC=[.82, -.32, 0], avion=dict(p=AV, r=[0, 0, 0]), bomba=dict(p=r3(p), r=r3(r), cuelga=1.3), luzD=r3(lz), far=5000)
    y_ = CAM[1]; ho = ss(T1C_a - .02, T1C_a + .16, t) * (1 - ss(T2B_a + .22, T2B_a + .40, t)) if t < 6 else 1; ba = ss(Z - .245, Z + .005, t) if t > CAE_a else 0      # ho: la cámara mira a la selva, negra y azul; ba: ya está debajo de las hojas
    num = dict(hemiI=[(0, 1.35), (.5, 1.35), (A_, 1.3), (T1C_a, 1.3), (B_, .42), (T2B_a, .42), (T2B_a + .22, .42), (T2B_a + .42, 1.2), (C_, 1.1), (E_, 1.1), (E_ + .12, .34), (TB0, .34), (Z, e.get("hemiI", 1))], entI=[(0, .8), (A_, .9), (T1C_a, .9), (B_, .75), (T2B_a, .75), (T2B_a + .22, .75), (T2B_a + .42, .9), (C_, 1), (D_, .8), (E_, .8), (E_ + .12, .5), (TB0, .5), (Z, e.get("entI", 1))], solI=[(0, 1), (T1C_a, 1), (B_, .62), (T2B_a, .62), (T2B_a + .22, .62), (T2B_a + .42, 1), (C_, 1), (E_, 1), (E_ + .12, .6), (TB0, .6), (Z, e.get("solI", 1))], azul=[(0, .12), (.5, .12), (A_, 1), (T2B_a, 1), (C_, .75), (D_, .55), (Z, .5)], lamp=[(0, 1.9), (.5, 1.9), (A_, 1), (C_, 1), (D_, 1.35), (Z, 1)], niebla=[(0, 6), (T1C_a, 6), (B_, 4), (T2B_a, 4), (C_, 6), (E_, 6), (Z - .15, 2.5), (Z, e.get("niebla", 1))], marI=[(0, 1), (T1C_a, 1), (T1C_a + .12, .50), (T2B_a, .50), (C_, 1), (CAE_a, 1), (E_, .34), (TB0, .34), (Z, 1)])
    b.update({k: round(G(K), 4) for k, K in num.items()}); b["luna"] = [round(v, 4) for v in lu] if t < TB0 else e.get("luna", lu)
    if 2.24 < t < T2B_a + .36 or t > CAE_a: b["selva"] = 1; b["base"] = 1 if t > CAE_a else 0
    if 1.9 < t < T2B_a + .44 or CAE_a < t < T_2 - .30: b["marY"] = 168 if t < 6 else round(150 * (1 - ss(CAE_a + .30, T_2 - .32, t)), 3)      # la selva, subida: desde tan alto las copas no se distinguían
    if MAR0_a < t < MAR1_a: b["selva"] = 1; b["marA"] = 1; b["marY"] = round(OF_a[1], 3); b["base"] = 0
    if B_ - .3 < t < T2B_a + .25: b["somR"] = 120
    if T1B_a - .2 < t < T2A_a or T2B_a < t < C_ - .2 or CAE_a < t < Z - .30: b["dof"] = 0
    if T2A_a <= t <= T2B_a: b["foco"] = [6, 60, 1.6]
    b["nubesP"] = NU0_a if t < 1.0 else NU1_a(t) + (NU2_a if t > 1.95 else []) if t < T2A_a + .75 else NU6_a if T2B_a < t <= T2B_a + .36 else NU3_a if T2B_a + .36 < t < V3_a else NU4_a if V3_a <= t < CAE_a - .02 else NU5_a if t >= CAE_a else []
    if T2A_a < t < T2A_a + .75: b["nubesP"] = [q[:4] + [round(q[4] * (1 - ss(T2A_a + .05, T2A_a + .72, t)), 3)] + q[5:] for q in b["nubesP"]]      # el banco de nubes se deshace poco a poco
    if CAE_a <= t < Z: b["nubesP"] = [q[:4] + [round(q[4] * ss(10, 120, CAM[1] - q[1]), 3)] + q[5:] for q in b["nubesP"] if CAM[1] - q[1] > 11]      # al atravesarlas se abren
    if t > T2B_a: b["cajas"] = cajas1_a(t)
    if t > Z - .25: b.pop("cajas", 0); b.pop("bomba", 0)
    if t < 6 or t > CAE_a: b["selvaO"] = round((.72 if t < 6 else .92) * ho * (1 - ba), 3); hc = ss(CAE_a, CAE_a + .09, t) if t > 6 else ss(T1C_a - .02, T1C_a + .16, t) * (1 - ss(T2B_a + .22, T2B_a + .42, t)); b["nubes"] = round(1 - .9 * hc * (1 - ba), 3); b["cielo"] = {k: mezC_a(v, w, hc * (1 - ba)) for k, v, w in (("top", "#060d3c", "#03061a"), ("mid", "#113a8c", "#071236"), ("hor", "#2a86ae", "#01113f"), ("fog", "#1d6696", "#01113f"))}
    if t > TB0: b["antorchas"] = round(e.get("antorchas", 1) * ba, 3); b["lampP"] = round(e.get("lampP", 1) * ba, 3)
    if b.get("base") and y_ > 30: b["base"] = 0
    if t > CAE_a and y_ > 13: b["matas"] = [[q[0], q[1] - 7 * ss(30, 14, y_)] + q[2:] for q in MA5_a2]      # copas encima del claro: desde arriba no se adivina la base
    amb(s, **b)
    if t > TB0 and y_ > 14: s.ch[:] = [c for c in s.ch if c.get("id") in ("bo", "ca")]      # desde arriba, todo negro: ni luces ni gente hasta estar debajo de las hojas
FA1 += [mundo1_a, mar_a, bots1_a, basurero1_a, capitan1_a]
