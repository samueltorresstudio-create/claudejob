# escenas111_b.py — (lo carga escenas111.py con exec) LA BASE, frases 4-7, de T_2 a T_3, UNA sola toma: hamaca → silbido → avalancha → montón en la puerta y clinc → el general y su botella → tres vueltas. Todo nombre propio acaba en _b.
# ================= MOMENTOS (audio111.py usa estos nombres: no cambiarlos) =================
SEL_b, GE4_b, ENE_b, MEC_b, HAM_b, AQ_b, ENC_b, NAD_b, F4_b = tw(4, "selva"), tw(4, "general"), tw(4, "enemigo"), tw(4, "mece"), tw(4, "hamaca"), tw(4, "aquí"), tw(4, "encuentra"), tw(4, "nadie"), ult(4)
V5_b, SIL_b, BOM_b, TRE_b, SOL_b, COR_b, BUN_b, CLI_b = ini(5), tw(5, "silba"), tw(5, "bomba"), tw(5, "trescientos"), tw(5, "soldados"), tw(5, "corren"), tw(5, "búnker"), tw(5, "clinc")
V6_b, GEN_b, RIE_b, TIR_b, CIE_b, AQ6_b, ENC6_b, NAD6_b, F6_b = ini(6), tw(6, "general"), tw(6, "ríe"), tw(6, "tiran"), tw(6, "ciegas"), tw(6, "aquí"), tw(6, "encuentra"), tw(6, "nadie"), ult(6); RI0_b, RI1_b = RISAS[0]
S1_b, BOT_b, BO7_b, COR7_b, SIE_b, F7_b = tw(7, "silba"), tw(7, "botella"), tw(7, "bomba"), tw(7, "corren"), tw(7, "siempre"), ult(7)
C1_b = tw(7, "como") + .04; S2_b = tw(7, "saben") + .24; C2_b = BOT_b + .20; S3_b = BO7_b + .0; C3_b = F7_b - 1.19; C4_b = F7_b - .10      # silbidos y clincs de las tres vueltas; el cuarto ya no asusta a nadie
VUE_b = [(S1_b + .24, S1_b + .74, C1_b + .16, C1_b + .52), (S2_b + .05, S2_b + .38, C2_b + .07, S3_b + .01), (S3_b + .05, S3_b + .32, C3_b + .30, COR7_b + .02), (COR7_b - .08, COR7_b + .36, 99, 100)]      # (echa a correr, portazo, sale, está fuera)
SAL_b = BOM_b + .10; ATE_b = SAL_b + .46      # el general salta de la hamaca y cae detrás
T0_b = TRE_b - .06      # brota el primero
PIL_b = BUN_b + .22; GIR_b = PIL_b - .05      # el general se vuelve justo cuando s14 le cruza por delante y lo tapa      # todos apretados
COGE_b = RIE_b + .10      # coge la botella
CAE4_b = ENC_b + .44      # la botella que cae lejos, a su espalda («no nos encuentra nadie»)
CC0_b = HAM_b - .34; CC1_b = HAM_b + .02; CC2_b = AQ_b - .10      # un coco se suelta de la palmera, rebota en la visera del ayudante (ni pestañea) y el general lo caza al vuelo
SU_b = CLI_b + .66      # suspiro: el montón se deshace
CE2_b = V8((.03, .95, 1.35), (0, 1.66, -6), 54)
# ================= AYUDAS =================
def gira_b(t, L):      # media vuelta: un solo paso estrecho (nunca fino como un papel) y siempre con salto, polvo o alguien delante
    n, sx = 0, 1
    for a, v in L:
        if t >= a - 1e-6: n = v
        if abs(t - a) < .02: sx = .80
    return n, sx
def mezP_b(A, B, u): u = ss(0, 1, u); return {k: ([round(x + (y - x) * u, 1) for x, y in zip(A[k], B[k])] if isinstance(A[k], (list, tuple)) else round(A[k] + (B[k] - A[k]) * u, 3)) for k in A}
VUELO_b = dict(hip=[0, -10], L=[-95, -120], R=[110, -170], rotL=22, rotR=-26, kneeOut=.5); PARA_b = dict(hip=[0, 12], L=[0, 0], R=[0, 0], rotL=0, rotR=0, kneeOut=.2); AGA_b = dict(hip=[0, 120], L=[-50, 0], R=[50, 0], rotL=-6, rotR=6, kneeOut=.6)
def sua_b(K):      # si la mano tiene que ir muy lejos, pasa por la mitad un momento antes (sin latigazo)
    K = sorted(K, key=lambda q: q[0]); r = [K[0]]
    for (a, u), (b, v) in zip(K, K[1:]):
        if isinstance(u, tuple) and isinstance(v, tuple) and math.dist(u, v) > .58 and b - a > .09: r.append((b - .06, (round(lerp(u[0], v[0], .45), 2), round(lerp(u[1], v[1], .45), 2))))
        r.append((b, v))
    return r
def limpia_b(L):      # horas siempre crecientes
    r = []
    for q in sorted(L, key=lambda v: v[0]):
        if r and q[0] <= r[-1][0] + .004: q = (r[-1][0] + .01,) + tuple(q[1:])
        r.append(tuple(q))
    return r
def enc_b(p, P, px, py, f, r=0):      # cámara en p que deja el punto P en el píxel (px, py); la mira cae siempre en z −6 para que las llaves se mezclen bien
    a = math.atan2(P[0] - p[0], -(P[2] - p[2])); e = math.atan2(P[1] - p[1], math.hypot(P[0] - p[0], P[2] - p[2])); k = 960 / math.tan(rad(f) / 2)
    for _ in range(14): d = [math.sin(a) * math.cos(e), math.sin(e), -math.cos(a) * math.cos(e)]; x, y = pr(list(p) + [p[i] + d[i] for i in range(3)] + [f, 0], P)[:2]; a += math.atan((x - px) / k); e -= math.atan((y - py) / k)
    d = [math.sin(a) * math.cos(e), math.sin(e), -math.cos(a) * math.cos(e)]; m = (-6 - p[2]) / d[2]; return V8(p, [p[i] + d[i] * m for i in range(3)], f, r)
def z6_b(V): m = (-6 - V[2]) / (V[5] - V[2]); return V8(V[:3], [V[i] + (V[3 + i] - V[i]) * m for i in range(3)], V[6], V[7])
def hojas_b(s, t0, x, z, n=7, sd=1, y0=.9, e=1):      # hojas que saltan de la mata de la que sale alguien
    y = s.t - t0
    if not 0 <= y < .95: return []
    r = []
    for j in range(n): vx, vy, vz = (H(j, sd) - .5) * 3.2 * e, (2.6 + 2.4 * H(j, sd + 1)) * e, .3 + 1.2 * H(j, sd + 2); r.append(r3([x + vx * y, max(.03, y0 + vy * y - 4.2 * y * y), z + vz * y, (.16 + .12 * H(j, sd + 3)) * e * min(1, (.95 - y) / .2), H(j, sd + 4) * 6 + y * 5, H(j, sd + 5) * 6 + y * 4, y * 3]) + [3])
    return r
# ================= LA HAMACA: péndulo de verdad, colgada de sus dos puntas =================
PIV_b = (0, 2.20, 2.90); SE_b = (.12, .30, 2.92); TUM_b = dict(hip=[0, 0], L=[420, -810], R=[590, -900], rotL=78, rotR=70, kneeOut=.15)      # como TUMBA, sin cruzar las piernas
def hama_b(t):      # → (giro hacia la cámara, giro de lado, corrimiento, altura); SE MECE: empujón del ayudante en «mece», vuelta de campana cuando el general salta
    A = kl(t, [(0, .62), (SEL_b, .75), (MEC_b, .55), (MEC_b + .45, 1.45), (AQ_b, 1.05), (F4_b, .62), (SIL_b, .40), (SAL_b, .3), (SAL_b + .9, .9), (99, .2)]); w = 2 * pi * (t - T_2) / 2.15 + .5
    vu = -2 * pi * ss(SAL_b + .02, SAL_b + .58, t) + .55 * golpe(t, SAL_b + .56, 2.6, 9) * (t > SAL_b + .56)
    return .25 * A * math.sin(w) + vu, .050 * A * math.sin(w + .7), .085 * A * math.sin(w + .35), -.13 * golpe(t, SAL_b - .06, 6, 15) * (t < SAL_b + .5) + .05 * golpe(t, T_2 + .02, 5, 14) - 1.62 * ss(SAL_b + .50, SAL_b + .80, t)
def enh_b(t, P, h=None):      # un punto de la hamaca quieta → dónde está con el vaivén
    a, c, dx, dy = h or hama_b(t); q = giro([P[i] - PIV_b[i] for i in range(3)], (a, 0, c)); return [PIV_b[0] + q[0] + dx, PIV_b[1] + q[1] + dy, PIV_b[2] + q[2]]
CAB_b = [-.17, 1.85, 2.93]      # la cabeza del general tumbado
# ================= CÁMARA: una sola curva =================
GEP_b = (.60, -3.02)      # donde se planta el general con su botella
CG_b = [GEP_b[0], 1.78, GEP_b[1]]
V1C_b, V2C_b, V3C_b = V8((.05, 1.12, 1.95), (0, 1.92, -6), 55), V8((-.34, .84, 1.20), (-.02, 2.02, -6), 56), V8((.30, .60, .74), (.02, 2.02, -6), 56)
KC_b = [(T_2, z6_b(VISTA_2)), (SEL_b + .15, enc_b((-.72, 1.36, 7.24), CAB_b, 470, 850, 46)), (MEC_b, enc_b((-1.12, 1.04, 6.86), CAB_b, 500, 800, 46.5)), (CC1_b, enc_b((-.80, 1.16, 7.30), CAB_b, 455, 985, 47)), (CC2_b + .04, enc_b((-.70, 1.36, 5.98), CAB_b, 520, 880, 46)), (ENC_b - .02, enc_b((-.58, 1.28, 6.72), CAB_b, 485, 950, 47)), (NAD_b + .22, enc_b((-.48, 1.32, 6.42), CAB_b, 480, 940, 47)), (V5_b + .22, enc_b((-.12, 1.62, 5.34), CAB_b, 610, 900, 46)),
    (SIL_b + .46, enc_b((.0, 1.30, 6.60), CAB_b, 500, 1060, 51)), (SAL_b + .30, V8((.0, 1.52, 6.15), (.0, 2.35, -6), 55)), (TRE_b + .30, V8((.0, 1.74, 5.05), (.0, 1.92, -6), 58)), (COR_b + .05, V8((.02, 1.66, 3.55), (.01, 1.80, -6), 57.5)), (PIL_b, V8((.03, 1.00, 1.66), (0, 1.66, -6), 54.5)), (CLI_b - .05, CE2_b), (V6_b - .05, V8((.02, 1.02, 1.12), (.02, 1.58, -6), 53)),
    (RI0_b, enc_b((-.02, 1.34, .62), CG_b, 700, 800, 50)), (CIE_b + .25, enc_b((.16, 1.50, .02), CG_b, 655, 850, 49)), (AQ6_b + .10, enc_b((-.05, 1.44, .10), CG_b, 725, 800, 50)), (NAD6_b + .15, enc_b((-.20, 1.04, .05), CG_b, 655, 830, 51)), (F6_b + .15, enc_b((-.14, 1.06, .16), CG_b, 650, 820, 51)),
    (VUE_b[0][1] + .02, V1C_b), (S2_b - .1, V8((-.10, 1.02, 1.55), (-.01, 1.85, -6), 54.6)), (C2_b, V2C_b), (C3_b - .05, V3C_b), (COR7_b + .02, V8((.24, .86, .62), (.02, 1.62, -6), 53.4)), (SIE_b + .15, V8((.02, 1.22, .95), (.0, 1.48, -6), 51.6)), (T_3 - .07, z6_b(VISTA_3)), (T_3 + 1, z6_b(VISTA_3))]
B2_b = suelo(CE2_b, 540, 1800); BF_b = (.10, -2.72)      # primer bote · donde acaba rodando, contra la bota del general
# ================= QUIÉN Y DÓNDE =================
PILA_b = dict(ge=(.01, 0, -4.44), s03=(-.66, 0, -4.50), s06=(.69, 0, -4.50), s08=(-1.36, 0, -4.90), s04=(1.40, 0, -4.90), s02=(-1.02, .62, -5.02), ay=(-.35, .68, -5.04), s07=(.35, .62, -5.02), s12=(1.04, .66, -5.02), s01=(-1.22, 1.12, -5.17), s18=(-.66, 1.16, -5.19), s11=(.0, 1.14, -5.17), s15=(.64, 1.12, -5.19), s13=(1.17, 1.12, -5.17), s14=(-.94, 1.58, -5.25), s17=(-.33, 1.60, -5.25), s10=(.33, 1.60, -5.25), s05=(.94, 1.56, -5.25))      # boceto E2
FIN_b = dict(ge=(.34, 0, -4.44), ay=(-.37, 0, -4.30), s03=(-1.06, 0, -4.52), s06=(1.02, 0, -4.52), s08=(1.66, 0, -4.92), s04=(-1.66, 0, -4.92), s02=(-.72, .62, -5.02), s07=(.0, .66, -5.03), s12=(.70, .62, -5.02), s01=(-.36, 1.16, -5.18), s18=(.36, 1.18, -5.20))      # el último montón
SUBE_b = {w: PIL_b - .22 + .035 * i for i, w in enumerate(("ay", "s02", "s12", "s07", "s18", "s13", "s11", "s01", "s15", "s17", "s10", "s05", "s14"))}
CARAP_b = dict(s03="k_miedo", ge="k_susto", s06="k_panico", s08="k_susto", s04="k_susto", s02="k_panico", ay="k_deadpan", s07="k_miedo", s12="k_panico", s01="k_miedo", s18="k_susto", s11="k_miedo", s15="k_panico", s13="k_miedo", s14="k_susto", s17="k_miedo", s10="k_susto", s05="k_sorpresa")
E3_b = dict(s03=(150, 5.15, 0), s08=(400, 6.15, 0), s01=(292, 6.9, .40), s07=(520, 7.2, .56))      # boceto E3: (columna, metros, altura)
def e3_b(w): x, z, y = E3_b[w]; q = pie3(VISTA_3, x, z, y); return (q[0], y, q[2])
LAT_b = dict(s08=(-4.5, -4.75, -.72, .0), s03=(-4.0, -4.3, -.64, .05), s06=(4.0, -4.3, -.60, .07), s04=(4.5, -4.75, -.68, .02))      # los cuatro de delante entran de lado, sin darse nunca la vuelta
def FUERA_b(w): x = PILA_b[w][0]; return (1 if x > 0 else -1) if abs(x) > .1 else 1      # por qué lado del pasillo se pierde cada uno
def recorrido_b(w):      # del montón de la puerta al final: todos de cara SIEMPRE (salen de lado, vuelven de lado o reculan): nadie tiene que girarse
    x, y, z = PILA_b[w]; i = list(PILA_b).index(w); d = .018 * ((i * 5) % 7); ta = SU_b + .05 + .02 * i; (a1, b1, c1, f1), (a2, b2, c2, f2), (a3, b3, c3, f3), (a4, b4, _, _) = VUE_b
    if w in LAT_b: x0, z0, dt, dd = LAT_b[w]; K = [(PIL_b + dt, x0, z0), (PIL_b - .14 + dd, x * 1.10, z + .02), (PIL_b + .02 + dd, x, z)]; Y = [(0, 0)]
    else: a = SUBE_b.get(w, 0); K = [(a, x * .8, z), (a + .2, x, z)]; Y = [(a - .03, y - .92), (a + .15, y + .08), (a + .25, y)]
    if w in E3_b: q = e3_b(w); K += [(ta, x, z), (ta + .80, q[0], q[2])]; Y += [(ta, y), (ta + .55, q[1])]; x, y, z = q
    else: g = FUERA_b(w); K += [(ta, x, z), (ta + .28, x * .9, z - .35), (ta + .80, x * .5 + .45 * g, -7.5), (ta + 1.35, 2.5 * g, -8.6)]; Y += [(ta, y), (ta + .30, 0)]; y = 0; x = {"s06": 3.5, "s04": 3.9}.get(w, 2.3 * g); z = {"s06": -4.2, "s04": -4.7}.get(w, -8.6); K += [(a1 - .30, x, z)]
    if w not in FIN_b: return K, Y
    px, py, pz = PILA_b[w]; fx, fy, fz = FIN_b[w]
    # vuelta 1: al montón · salen a tomar el aire
    K += [(a1 - .14 + d, x, z), (b1 + d * .6, px, pz)]; Y += [(a1 - .10 + d, y), (b1 - .10 + d * .6, py + (.10 if py else 0)), (b1 + .04 + d * .6, py)]
    sx, sz = dict(s03=(-1.25, -4.4), s06=(1.28, -4.35), s08=(-1.95, -4.6), s04=(2.0, -4.6), s02=(-.78, -5.5), s07=(.74, -5.6), ay=(-.34, -5.15), s12=(.30, -6.2), s01=(-.30, -6.3), s18=(.0, -7.0))[w]
    K += [(c1 + d, px, pz), (f1 + d * .5, sx, sz)]; Y += [(c1 - .02 + d, py), (c1 + .28 + d, 0)]
    # vuelta 2: todos DENTRO (los de delante se cruzan) y portazo · se abre de golpe y asoman
    ix, iz = dict(s03=(.36, -6.42), s06=(-.36, -6.48), s08=(-.72, -6.6), s04=(.72, -6.6), s02=(-.34, -6.75), s07=(.36, -6.75), ay=(.05, -6.55), s12=(.8, -6.9), s01=(-.8, -6.9), s18=(.0, -7.0))[w]
    K += [(a2 - .14 + d * .3, sx, sz)] + ([(b2 - .22, math.copysign(1.15, sx), -5.2)] if w in ("s08", "s04") else []) + [(b2 - .03 + d * .3, ix, iz)]
    ax, ay_, az = dict(s03=(.66, 0, -5.25), s06=(-.66, 0, -5.25), s08=(-1.1, 0, -5.6), s04=(1.1, 0, -5.6), s02=(-.36, .55, -5.75), s07=(.38, .55, -5.75), ay=(-.34, 0, -4.80), s12=(1.0, .5, -5.9), s01=(-1.0, .5, -5.9), s18=(.02, .66, -5.95))[w]
    K += [(c2 - .0 + d * .3, ix, iz), (c2 + .27 + d * .4, ax, az)]; Y += [(c2 - .0, 0), (c2 + .28 + d * .4, ay_)]
    # vuelta 3: portazo, y el ayudante se queda FUERA escribiendo · vuelta 4: todos otra vez, los de los lados cruzan por delante
    if w == "ay": K += [(c2 + .36, ax, az), (b4 - .22, ax, az), (b4 - .05, fx, fz)]
    elif w in ("s08", "s04"): g = math.copysign(1, ax); K += [(c2 + .29, ax, az), (c2 + .44, g * 1.3, -4.9), (b3 + .03, g * 2.7, -4.5), (a4 - .10, g * 2.35, -4.2), (b4 + .06, fx * .97, fz + .2), (b4 + .16, fx, fz)]; Y += [(c2 + .3, 0)]
    else: K += [(a3 + d * .3, ax, az), (b3 - .03 + d * .2, ix, iz), (c3 - .01 + d * .4, ix, iz), (b4 - .02 + d, fx, fz)]; Y += [(a3, ay_), (b3 - .04, 0), (c3 + .0 + d * .4, 0), (b4 - .08 + d, fy + (.06 if fy else 0)), (b4 + .02 + d, fy)]
    return K, Y
def general_r_b():
    (a1, b1, c1, f1), (a2, b2, c2, f2), (a3, b3, c3, f3), (a4, b4, _, _) = VUE_b; px, _, pz = PILA_b["ge"]; gx, gz = GEP_b
    K = [(ATE_b, .05, .9), (ATE_b + .05, .05, .66), (ATE_b + .42, .04, -2.1), (T0_b + .74, .04, -3.3), (T0_b + 1.15, .05, -3.5), (PIL_b - .30, .02, -3.95), (PIL_b - .12, px, pz + .22), (PIL_b + .02, px, pz), (V6_b + .0, px, pz), (RIE_b - .12, gx, gz), (a1 - .02, gx, gz), (b1, px, pz), (c1, px, pz), (f1, .05, -3.80), (a2 - .05, .05, -3.80), (b2 - .01, .05, -6.32), (c2 + .0, .05, -6.32), (c2 + .24, .02, -4.95), (a3 - .01, .02, -4.95), (b3 - .03, .05, -6.32), (c3 - .01, .05, -6.32), (b4 - .02, FIN_b["ge"][0], FIN_b["ge"][2])]
    return K, [(0, 0)]
RUTA_b = {w: tuple(limpia_b(v) for v in (general_r_b() if w == "ge" else recorrido_b(w))) for w in PILA_b}
# ================= LA AVALANCHA (frase 5): (id, quién, camino [(t, x, z)…], medias vueltas, cómo sale, cara, objeto) =================
# sale: "mata" brota de una mata, de cara, y se vuelve al caer · "bidon" · "lado" cruza de cara · "espalda" entra por el borde, ya de espaldas · "rueda" tropieza y rueda hasta dentro
def al_b(a, x, z, br, dx=0, v=5.4):      # camino de uno que brota en (x, z) a la hora a y corre a la puerta
    t1 = a + br; d1 = math.hypot(x - dx * .9, z + 4.6); t2 = t1 + .10 + d1 / v; return [(a, x, z), (t1, x, z), (t1 + .07, x, z - .03), (t2, dx * .9, -4.6), (t2 + .42, dx * .7, -7.0), (t2 + .75, dx * .6, -9.0)]
def la_b(a, g, z, dx, w=3.3, v=5.6): t1 = a + (w - abs(dx)) / v; return [(a, g * w, z), (t1, dx * 1.25, -4.1 if z > -4 else z - .3), (t1 + .34, dx * .8, -6.4), (t1 + .68, dx * .6, -9)]      # entra de lado, de cara, y se mete en la puerta
def cru_b(a, g, z, w, v=5.2): return [(a, -g * w, z), (a + w / v, 0, z - .35), (a + 2 * w / v, g * w, z - .7)]      # cruza por delante de la cámara
AVA_b = [
    ("s10v", "s10", al_b(T0_b - .15, -1.45, -.55, .44, -.5), "mata", "k_susto", dict(oR=O("reloj", 1, 10))),
    ("s14v", "s14", al_b(T0_b - .07, 1.55, -.85, .44, .6), "mata", "k_panico", {}),
    ("s17v", "s17", al_b(T0_b + .06, -.62, -2.55, .46, .0, 4.6), "bidon", "k_susto", {}),
    ("s13v", "s13", al_b(T0_b + .12, -2.1, -2.3, .42, -.7), "mata", "k_miedo", {}),
    ("s05v", "s05", al_b(T0_b + .20, 2.15, -2.2, .42, .8), "mata", "k_sorpresa", dict(oR=O("cepillo", 1, 12))),
    ("s04v", "s04", cru_b(T0_b - .27, 1, 1.9, 2.3), "lado", "k_susto", {}), ("s15v", "s15", cru_b(T0_b + .15, -1, 1.45, 2.3), "lado", "k_panico", {}), ("s12w", "s12", cru_b(T0_b + .57, 1, .55, 2.3), "lado", "k_panico", {}), ("s10w", "s10", cru_b(T0_b + .98, -1, .05, 2.3), "lado", "k_sorpresa", {}), ("s14w", "s14", cru_b(GIR_b - 2.3 / 6.2, 1, -.75, 2.3, 6.2), "lado", "k_susto", {}),
    ("s09v", "s09", la_b(T0_b + .20, 1, -3.4, .5, 3.9), "lado", "k_rabia", {}), ("s07v", "s07", la_b(T0_b + .28, -1, -2.9, -.4, 3.8), "lado", "k_miedo", {}), ("s16v", "s16", la_b(T0_b + .44, 1, -2.6, .3, 3.6), "lado", "k_sorpresa", {}), ("s18v", "s18", la_b(T0_b + .52, -1, -3.5, -.6, 3.9), "lado", "k_susto", {}),
    ("s17w", "s17", la_b(T0_b + .74, 1, -3.3, .7, 3.7), "lado", "k_miedo", {}), ("s13w", "s13", la_b(T0_b + .92, 1, -2.0, .1, 3.3), "lado", "k_miedo", {}),
    ("s16w", "s16", la_b(T0_b + 1.06, -1, -3.5, -.3, 3.7), "lado", "k_sorpresa", {}), ("s09w", "s09", la_b(T0_b + 1.10, 1, -3.0, .6, 3.5), "lado", "k_rabia", {}),
    ("s08v", "s08", [(T0_b + .50, -1.75, 1.5), (T0_b + .80, -1.05, .1), (T0_b + 1.48, -.35, -4.4), (T0_b + 1.78, -.3, -7.2), (T0_b + 1.9, -.3, -9)], "espalda", "k_panico", {}),
    ("s01v", "s01", [(T0_b + .70, 1.7, 1.2), (T0_b + .98, 1.1, -.1), (T0_b + 1.56, .5, -4.4), (T0_b + 1.94, .4, -7.0), (T0_b + 2.15, .4, -9)], "espalda", "k_miedo", {}),
    ("s02v", "s02", [(T0_b + .56, 3.6, -1.7), (T0_b + .98, 1.55, -1.9), (T0_b + 1.56, .1, -5.0), (T0_b + 1.90, .0, -7.0), (T0_b + 2.12, .0, -9)], "rueda", "k_panico", {})]
MATA_b = [q for q in AVA_b if q[3] == "mata"]; BID_b = next(q for q in AVA_b if q[3] == "bidon"); TRO_b = T0_b + .98      # el que tropieza
def sube_b(u, h=.46, d=.24):      # brota: sale disparado de detrás, se pasa y cae
    if u < d: return -1.05 + 1.05 * u / d
    u = (u - d) / .22; return h * 4 * u * (1 - u) if u < 1 else 0
def barre_b(t): return pr(CAM, [-2.3 + 6.2 * (t - GIR_b + 2.3 / 6.2), 1, -.75])[0] - 40 if t > GIR_b - .25 else -9e3      # columna por la que va s14 (el barbudo que cruza por delante): lo que deja atrás ya se ha metido dentro
def avalancha_b(t, s):
    for n, (id, w, K, mo, fc, x) in enumerate(AVA_b):
        if not K[0][0] <= t < K[-1][0]: continue
        q = t - K[0][0]; f, lg, wb, k = va(w, t, K, 240, 160, .8)
        if id != "s14w" and pr(CAM, [f[0], 1, f[1]])[0] < barre_b(t): continue
        h = abs(wb); s_ = 1 if f[0] < 0 else -1; y = 0; nu, sx = 0, 1; rot = None; leg = lg; X = dict(x); X['cal'] = 0      # cara blanca: sin la luz naranja de lado
        LL, RR = bra(wb, .34, 1.02, .34) if n % 3 else ((-.56, 1.72 + .10 * math.sin(t * 17 + n)), (.54, 1.66 - .10 * math.sin(t * 17 + n)))      # unos corren con los codos, otros con los brazos en alto
        le = (9 if (K[1][1] > K[0][1]) else -9) if mo == "lado" else -4 * s_; ti = 7 * s_; lk = (.2 * s_, .8) if q < .3 else (0, .25)
        if mo in ("mata", "bidon"):
            tc = K[1][0]; nu, sx = gira_b(t, [(0, 0), (tc + .035, 1)]); y = sube_b(q, .62 if mo == "bidon" else .46, .22)
            if t < tc: LL, RR = ((-.54, 1.80), (.54, 1.70)) if q < .30 else ((-.50, 1.30), (.50, 1.20)); leg = mezP_b(PARA_b, VUELO_b, min(1, max(0, y) / .3)); le = 0
            vu_ = mezP_b(PARA_b, VUELO_b, min(1, max(0, sube_b(min(q, tc - K[0][0] - .13), .62 if mo == 'bidon' else .46, .22)) / .3))      # la caída y la levantada, repartidas en 6–7 fotogramas cada una
            if t > tc - .13: leg = mezP_b(vu_, AGA_b, (t - tc + .13) / .22) if t < tc + .09 else mezP_b(AGA_b, lg, (t - tc - .09) / .24)
            if mo == "bidon" and q < .22: f = [f[0], f[1] - .04]
        elif mo == "espalda": nu = 1
        elif mo == "rueda" and t > TRO_b - .10:      # tropieza, da dos vueltas de campana y entra rodando
            u = lin(TRO_b - .10, TRO_b + .76, t); u = .7 * u + .3 * ss(0, 1, u); rot = -360 * u; c = .60 * (1 - .25 * hop(u * 1.2)) + .18 * hop((t - TRO_b + .10) / .40); k_ = ss(0, .25, u) * (1 - ss(.85, 1, u)); leg = dict(hip=[0, 60], L=[-60, -160], R=[80, -230], rotL=20, rotR=-20, kneeOut=.8); LL, RR = (-.50, 1.25), (.50, 1.2)
            a = rad(rot); f = [f[0] - c * math.sin(a) * k_, f[1]]; y = c - c * math.cos(a); X.update(noContacto=1, rot=round(rot, 1)); nu = 0; fc = "k_mareo" if u > .35 else "k_susto"
        pj(s, w, id, [f[0], f[1]], dict(rap=1.5, c=[(0, fc)], lk=[(0, lk)], ti=[(0, ti)], le=[(0, le)], L=[(0, LL)], R=[(0, RR)], imp=[(K[0][0] + .01, .14), (K[1][0], -.13)] if mo in ("mata", "bidon") else [(K[0][0] + .2, .05)]), legs=leg, air=round(y, 3), nuca=1 if nu else None, sx=sx if sx < .999 else None, oL=NADA, **dict(dict(oR=NADA), **X))
        if mo in ("mata", "bidon"): polvo(s, K[1][0], [K[1][1], 0, K[1][2] + .15], .42, 6, n, .55, "#e6c49a", .8)
    for w, (x0, z0, dt, dd) in LAT_b.items(): polvo(s, PIL_b - .12 + dd, [PILA_b[w][0] * 1.15, 0, PILA_b[w][2] + .3], .45, 6, len(w) + int(x0), .55, "#e6c49a", .8)      # frenazo
    for j in range(16): polvo(s, T0_b + .42 + .085 * j, [(-.9, 1.1, -.3, 1.5, .3, -1.3, .7, -.1)[j % 8], .42, .1 - .27 * j], .85, 6, j, .85, ("#e6c49a", "#d9ab7c")[j % 2], .85)
    polvo(s, TRO_b + .04, [1.3, 0, -1.9], .6, 8, 5, .6, "#e6c49a", .85); polvo(s, TRO_b + .36, [.6, 0, -3.9], .6, 8, 6, .6, "#e6c49a", .85)
PEL_b = []      # el bulto de los trescientos: grupos pintados de seis, que llegan por los lados y se cuelan por la puerta
for j in range(26):
    g = 1 if j % 2 else -1; a = T0_b - .22 + .060 * j; x0, z0 = 2.5 + .9 * H(j, 2), -2.9 - .45 * (j * 5 % 4); d = .62 + .12 * H(j, 3); PEL_b.append((a, g, [(a, g * (x0 + 1.1), z0), (a + d * .55, g * (1.75 + .5 * H(j, 4)), z0 - .5), (a + d + .12, g * (.25 + .5 * H(j, 5)), -5.0), (a + d + .45, g * .35, -7.2), (a + d + .62, g * .3, -9)]))
def peloton_b(t, s):
    for j, (a, g, K) in enumerate(PEL_b):
        if a <= t < K[-1][0] and t < GIR_b + .3:
            x, z = kl(t, [(q[0], [q[1], q[2]]) for q in K])
            if pr(CAM, [x, 1, z])[0] < barre_b(t): continue
            suelto(s, f"pel{j}_b", "peloton", [x, 0, z], 0, 1.16, dict(n=3, f=2, sd=j, w=round(t * 17 + j, 2), m=-g if z > -4.6 else 0), zBias=.05)
# ================= HACIA DÓNDE MIRAN =================
def sigue_b(w, t, P, px=None):      # los ojos siguen la botella de verdad, fotograma a fotograma
    f = RUTA_b[w]; x, z = kl(t, [(a, [b, c]) for a, b, c in f[0]]); y = kl(t, f[1]) if len(f[1]) > 1 else 0; a = pr(CAM, [x, y + 1.62, z]); b = pr(CAM, P); return (round(max(-.95, min(.95, (b[0] - a[0]) / 480)), 2), round(max(-.95, min(.95, (a[1] - b[1]) / 480)), 2))
def cl_b(w):      # caras, miradas y respingos de un soldado desde el montón hasta el final
    i = list(PILA_b).index(w); px = PILA_b[w][0]; d = .03 * ((i * 3) % 5); e = SU_b + d; s_ = 1 if px < 0 else -1; fc = CARAP_b[w]; can = dict(s03="k_aburrido", s08="k_triste", s01="k_preocupado", s07="k_aburrido").get(w, "k_aburrido"); pare = AQ6_b - .07 + .3 * d
    c = [(0, fc), (CLI_b + .02, "k_sorpresa"), (e, "k_alivio"), (e + .5, can), (TIR_b + .42 + d, "k_contento"), (pare, "k_deadpan"), (ENC6_b + .1 + d, can), (NAD6_b + .25 + d, "k_preocupado")]
    lk = [(0, (round(-.3 * px, 2), .9)), (e, (.4 * s_, -.3)), (e + .55, (.6, .1)), (RI0_b + .1 + d, (-.4 * s_, .1)), (TIR_b + .1 + d, (.8, .25)), (CIE_b + .32 + d, (-.5 * s_, 0)), (pare, (0, .05)), (ENC6_b + d, (.7, .1)), (ENC6_b + .28 + d, (-.6, .3)), (NAD6_b + .2 + d, (.1, .95))]
    ti = [(0, round(-5 * px + (3 if i % 2 else -3), 1)), (CLI_b + .02, 7 * s_), (CLI_b + .34, -4 * s_), (e, 6 * s_), (RI0_b + .1 + d, -7 * s_), (TIR_b + .15 + d, 6 * s_), (CIE_b + .15 + d, -5 * s_), (pare, 0), (ENC6_b + .1 + d, -6 * s_), (NAD6_b + .2 + d, 5 * s_)]
    imp = [(PIL_b - .02 + .02 * (i % 4), -.09), (PIL_b + .12, .05), (CLI_b + .02, .10), (CLI_b + .36, .05), (e, -.08)] + [(TIR_b + .46 + .14 * k + d, .040) for k in range(6) if TIR_b + .46 + .14 * k + d < pare] + [(pare + .02, .07)]
    le = [(0, 0), (CLI_b + .02, -5 * s_), (CLI_b + .30, 2 * s_), (e, 4 * s_), (CIE_b + .1 + d, -5), (pare, 0), (ENC6_b + .2 + d, 4)]
    cans = (can, "k_triste", "k_ido")
    for n, (a, b, c0, f) in enumerate(VUE_b):
        q = [S1_b, S2_b, S3_b, a][n]; cd = (fc, "k_panico", "k_miedo", "k_ido")[n]; c += [(q + .04 + d * .5, "k_susto"), (b + .05, cd)]; lk += [(q + .04 + d * .5, (0, .9)), (b - .05, (round(-.3 * px, 2), .8))]; ti += [(q + .05, 8 * s_), (b, round(-5 * px, 1))]; imp += [(q + .04 + d, .08), (b + .01, -.10), (b + .12, .05)]; le += [(a + d * .4, 8 * s_ * (1 if n % 2 == 0 else -1)), (b, 0)]
        if n < 3: cc = [C1_b, C2_b, C3_b][n]; lk += [(cc + .30, (.3 * s_, -.3))]; imp += [(cc + .01, .07)]; c += [(cc + .10 + d * .5, ("k_alivio", "k_ido", "k_ido")[n])]; ti += [(cc + .04, -8 * s_)]
    c += [(SIE_b + .06 + d, {"s03": "k_tranquila", "s08": "k_ido", "s06": "k_triste", "s02": "k_triste", "s18": "k_ido"}.get(w, "k_aburrido"))]; lk += [(SIE_b + .1 + d, (.3 * s_, -.5)), (C4_b + .06, (-.3 * s_, -.7))]; ti += [(SIE_b + .15 + d, -9 * s_ if w != "s03" else 17), (C4_b + .05, 6 * s_ if w != "s03" else 21)]; imp += [(SIE_b + .08 + d, -.11)]; le += [(SIE_b + .12 + d, 5 * s_ if w != "s03" else 9)]
    return [sorted(x, key=lambda v: v[0]) for x in (c, lk, ti, imp, le)]
CL_b = {w: cl_b(w) for w in PILA_b}
def ojeras_b(t): return dict(ex=OJ, oj=round(kl(t, [(SU_b, 0), (S1_b, .15), (C1_b, .25), (C1_b + .3, .6), (C2_b, .7), (C2_b + .2, 1.0), (COR7_b, 1.1), (SIE_b + .1, 1.5), (99, 1.5)]), 2)) if t > CLI_b + .7 else None
def sitio_b(t, w):
    K, Y = RUTA_b[w]; f, lg, wb, k = va(w, t, K, 235 if w != "ge" else 225, 150, .8); y = kl(t, Y) if len(Y) > 1 else 0; return f, y, lg, wb, k
def mira_b(w, t):      # en los silencios y en los clincs, todos los ojos van a la botella
    if PIL_b + .1 < t < CLI_b + .62: return sigue_b(w, t, [B2_b[0], 7.5 - 1.2 * (t - PIL_b), B2_b[2]] if t < CLI_b - .36 else bote1_b(t)["p"])
    for n, c in enumerate((C1_b, C2_b, C3_b)):
        if c - .30 < t < c + .28: q = bote_b(t, *CAE_b[n][:4], 1.5, 8.5); return sigue_b(w, t, q["p"]) if q else None
    if SIE_b + .15 < t and w != "s03" and C4_b - .15 < t < C4_b + .2: q = bote_b(t, *CAE_b[3][:4], 1.5, 8.5); return sigue_b(w, t, q["p"]) if q else None
ALM_b = dict(s03=dict(oL=O("almohada", 1.15, -12)), s08=dict(oR=O("oso", 1, 6)))
def cerrada_b(t, z): return z < -6.05 and (VUE_b[1][1] + .012 < t < VUE_b[1][2] + .012 or VUE_b[2][1] + .012 < t < VUE_b[2][2] + .025)      # detrás de la puerta cerrada no se pinta a nadie
def dentro_b(t, w):      # ¿se pinta? (los que están detrás del gentío pintado o fuera de cuadro, no)
    if w in LAT_b: a = PIL_b + LAT_b[w][2]
    else: a = SUBE_b.get(w, 0)
    if t < a: return False
    if w in E3_b: return True
    if SU_b + 1.38 + .02 * list(PILA_b).index(w) < t < VUE_b[0][0] - .2: return False      # ya se ha perdido de vista por el lado del pasillo
    return w in FIN_b or t < SU_b + 1.8
def soldados_b(t, s):
    for i, w in enumerate(PILA_b):
        if w in ("ge", "ay") or not dentro_b(t, w): continue
        f, y, lg, wb, k = sitio_b(t, w)
        if cerrada_b(t, f[1]): continue
        c, lk, ti, imp, le = CL_b[w]; m = mira_b(w, t); cor = k > .3; alto = y > .25 and t >= PIL_b - .4; h = abs(wb); vz = PIL_b - .1 < t < CLI_b + .66; d = .03 * ((i * 3) % 5)
        LL, RR = bra(wb, .30, .96, .30) if cor else ((-.22, .74), (.22, .74)); ap = any(b - .08 < t < c0 for _, b, c0, _ in VUE_b[:1] + VUE_b[3:])
        if vz or ap: LL, RR = ((-.20, .98), (.20, .90)) if i % 2 else ((-.24, .74), (.22, 1.04))
        elif cor and i % 2 and t > S1_b: LL, RR = (-.46, 1.24 + .10 * math.sin(t * 19 + i)), (.46, 1.28 - .10 * math.sin(t * 19 + i))
        elif not cor and SU_b + .6 < t < S1_b:      # los de detrás: se rascan, bostezan, se ríen sin ganas tapándose la boca, se cuadran cuando los mira
            m3 = i % 3; LL, RR = st(t, [(0, ((-.26, .80), (.26, .78))), (RI0_b + .05 * i, ((-.24, .96), (.34, .84))), (TIR_b + .10 + .04 * i, ((-.30, .78), (.10, 1.36 if m3 != 1 else .92))), (CIE_b + .12 + .03 * i, ((-.16, 1.04), (.18, .98))), (AQ6_b - .07, ((-.25, .66), (.25, .66))), (ENC6_b + .15 + .05 * i, ((-.30, .90), (.14, 1.36 if m3 == 1 else .80))), (NAD6_b + .22 + .04 * i, ((-.34, 1.16), (.30, .76)))])
        if t > SIE_b + .05: LL, RR = ((-.30, .74), (.26, .70)) if i % 2 else ((-.22, .68), (.34, .84))
        if w == "s03" and t > SIE_b: LL, RR = (.16, 1.12), (.30, 1.04)      # se duerme abrazado a la almohada
        x = dict(oL=NADA, oR=NADA, n2=ojeras_b(t), cal=0); x.update(ALM_b.get(w, {}) if t > CLI_b + .7 or w == "s03" else {})
        if w == "s03" and t > SIE_b + .08: x["blink"] = 1      # dormido de pie
        if alto: x.update(noContacto=1, corteP=[[-1, y + .42, f[1]], [1, y + .42, f[1]]])
        if y < 0: x.update(noContacto=1)
        tem = .008 * math.sin(t * 61 + i * 2) if PIL_b + .08 < t < CLI_b - .02 or any(b < t < b + .16 for _, b, _, _ in VUE_b) else 0      # tiritan
        pj(s, w, w, [f[0] + tem, f[1]], dict(rap=1.3, c=c, lk=[(0, m)] if m else lk, ti=ti, imp=imp, le=le if not cor else [(0, 8 if (kl(t + .03, [(a, b) for a, b, _ in RUTA_b[w][0]]) > f[0]) else -8)], L=[(0, LL)], R=[(0, RR)], be=[(0, 0), (SIE_b + .1, 20 if w == "s03" else 7 - 14 * (i % 2))]), legs=lg if y < .05 else None, air=round(y, 3), **x)
# ================= EL GENERAL =================
def general_b(t, s):
    a, c_, dx, dy = hama_b(t); K, Y = RUTA_b["ge"]; f, y, lg, wb, k = sitio_b(t, "ge")
    if t < ATE_b:
        u = lin(SAL_b, ATE_b, t); h0 = hama_b(min(t, SAL_b)); f = enh_b(t, SE_b, h0); f[2] -= .11 * ss(.03, .16, abs(h0[0])) + .30 * ss(.13, .30, -h0[0]); rot = -math.degrees(h0[1]) * 1.4 + 5 * math.sin(2 * pi * (t - T_2) / 2.15 + 1.3) * kl(t, [(0, .5), (MEC_b + .1, .4), (MEC_b + .5, 1.1), (AQ_b, .6), (SIL_b, .1)]); lg = dict(TUM_b); g = math.sin(2 * pi * (t - T_2) / 2.15 - .4); lg["L"] = [420 + 26 * g, -810 - 40 * max(0, g)]; lg["R"] = [590 - 20 * g, -900 - 30 * max(0, -g)]
        if u > 0: f = [lerp(f[0], .05, u), lerp(f[1], 0, u) + 1.15 * 4 * u * (1 - u), lerp(f[2], .9, u)]; lg = mezP_b(TUM_b, VUELO_b, u / .35) if u < .7 else mezP_b(VUELO_b, PARA_b, (u - .7) / .3); rot *= 1 - u
        nu, sx = (1 if t >= SAL_b + .17 else 0), 1      # la hamaca le tapa entero en ese momento
        KK = dict(rap=1.1,
            c=[(0, "k_tranquila"), (T_2 + .42, "k_contento"), (SEL_b - .18, "k_tranquila"), (SEL_b + .36, "k_contento"), (GE4_b + .02, "k_orgullo"), (MEC_b + .02, "k_sorpresa"), (MEC_b + .24, "k_carcajada"), (HAM_b + .05, "k_contento"), (CC1_b + .14, "k_burla"), (AQ_b - .02, "k_orgullo"), (NAD_b - .05, "k_carcajada"), (F4_b + .16, "k_tranquila"), (SIL_b + .04, "k_sorpresa"), (BOM_b - .10, "k_panico")],
            # mano izquierda: el coco. derecha: se estira, se atusa el bigote, se da en la barriga, se agarra, se pone la mano en la nuca, señala el suelo, barre la selva
            L=sua_b([(0, (-.72, 1.20)), (T_2 + .35, (-.78, 1.34)), (SEL_b - .26, (-.12, 1.12)), (SEL_b + .32, (-.64, .92)), (ENE_b, (-.66, .92)), (MEC_b + .06, (-.80, 1.10)), (MEC_b + .5, (-.68, .90)), (AQ_b - .05, (-.62, .98)), (ENC_b, (-.68, .88)), (NAD_b - .24, (-.65, 1.00)), (NAD_b - .14, (-.62, 1.10)), (NAD_b - .02, (-.55, 1.26)), (NAD_b + .10, (-.47, 1.56)), (F4_b - .16, (-.60, 1.00)), (V5_b + .02, (-.14, 1.13)), (SIL_b + .10, (-.44, 1.04)), (SIL_b + .34, (-.56, 1.16)), (BOM_b - .02, (-.76, 1.75)), (SAL_b + .2, (-.55, 1.5))]),
            R=sua_b([(0, (.60, 1.20)), (T_2 + .30, (.92, 1.66)), (SEL_b - .30, (.42, .98)), (GE4_b - .06, (.62, 1.46)), (GE4_b + .16, (.72, 1.68)), (ENE_b - .06, (.48, 1.02)), (ENE_b + .10, (.34, .86)), (ENE_b + .24, (.50, 1.04)), (ENE_b + .36, (.34, .86)), (MEC_b + .04, (.76, 1.60)), (MEC_b + .5, (.70, 1.20)), (CC1_b + .12, (.84, 1.66)), (CC2_b - .03, (.80, 1.76)), (CC2_b + .05, (.82, 1.44)), (AQ_b + .06, (.52, .90)), (AQ_b + .36, (.56, 1.04)), (ENC_b - .08, (.50, .86)), (ENC_b + .08, (.56, 1.06)), (ENC_b + .34, (.50, .90)), (NAD_b + .04, (.52, .98)), (V5_b, (.44, 1.02)), (SIL_b + .16, (.70, 1.34)), (BOM_b - .02, (.74, 1.80)), (SAL_b + .2, (.55, 1.55))]),
            le=[(0, -24), (T_2 + .30, -29), (SEL_b - .25, -18), (GE4_b, -25), (ENE_b, -20), (MEC_b + .04, -32), (MEC_b + .4, -19), (HAM_b + .1, -28), (AQ_b, -20), (ENC_b, -26), (NAD_b, -18), (F4_b, -26), (V5_b, -22), (SIL_b + .06, -14), (SAL_b, -8), (SAL_b + .15, 0)], ti=[(0, 14), (T_2 + .30, 4), (SEL_b - .2, 7), (GE4_b, 17), (ENE_b, 9), (MEC_b + .04, -2), (MEC_b + .3, 16), (HAM_b + .1, 6), (AQ_b, 15), (ENC_b, 21), (NAD_b, 7), (F4_b, 16), (V5_b, 8), (SIL_b + .05, 2), (SIL_b + .3, 10), (BOM_b, -6)],
            lk=sorted([(0, (.2, .1)), (T_2 + .35, (0, .6)), (SEL_b - .25, (-.5, -.4)), (GE4_b, (.5, .2)), (MEC_b + .05, (.7, -.2)), (MEC_b + .5, (-.3, .3)), (AQ_b, (.1, -.3)), (ENC_b, (.2, .6)), (NAD_b, (-.4, .8)), (V5_b, (-.5, -.3)), (SIL_b + .05, (.5, .3)), (SIL_b + .22, (.45, .95)), (BOM_b, (.2, .95)), (CC1_b + .06, (.5, .2)), (CC2_b + .05, (.55, .1)), (CC2_b + .30, (-.1, -.2))]), be=[(0, 0), (T_2 + .35, -14), (SEL_b, 9), (GE4_b, -6), (MEC_b + .05, 12), (HAM_b, -10), (ENC_b, 8), (NAD_b, -14), (V5_b, 6), (SIL_b, -4)],
            imp=[(CC2_b, -.07), (CC2_b + .14, .05), (T_2 + .02, -.07), (T_2 + .38, .07), (SEL_b - .10, .03), (SEL_b + .12, .03), (ENE_b + .12, -.06), (ENE_b + .38, -.06), (MEC_b + .02, .07), (HAM_b + .1, -.04), (NAD_b, .07), (NAD_b + .2, .04), (SIL_b + .05, .09), (BOM_b, .05), (SAL_b - .10, -.14), (SAL_b + .02, .14)], b=[(AQ_b, tw(4, "encuentra", 0, True)), (NAD_b, F4_b)])
        pj(s, "ge", "ge", f, KK, cal=0, zBias=.18 if 573.5 < t * 30 < 582.5 else None,      # ahí la tela pasa rozándole: que lo tape entero
             legs=lg, rot=round(rot, 2), noContacto=1, nuca=1 if nu else None, sx=sx if sx < .999 else None, oL=O("coco", 1.05, round(-4 - 1.2 * rot + (kl(t, [(0, 0), (SEL_b - .2, 0), (SEL_b, 14), (SEL_b + .35, 0), (NAD_b - .05, 0), (NAD_b + .12, -16), (F4_b, 0), (SIL_b + .1, 0), (BOM_b, 46)])), 1)) if t < BOM_b else NADA, oR=O("cocoE", 1.0, round(-20 + 40 * ss(CC2_b, CC2_b + .3, t) + 16 * math.sin(t * 5) * (t > AQ_b), 1)) if CC2_b <= t < BOM_b else NADA); return
    if cerrada_b(t, f[1]): return
    nu, sx = (1 if t < GIR_b else 0), 1; cor = k > .25; bot2 = visto(t, COGE_b + .04, S1_b + .22); c, lk, ti, imp, le = [list(x) for x in CL_b["ge"]]; m = mira_b("ge", t); px = PILA_b["ge"][0]
    ag = kl(t, [(0, 0), (COGE_b - .28, 0), (COGE_b, 1), (COGE_b + .08, 1), (COGE_b + .32, 0), (99, 0)]); pb = cuello_b(min(t, COGE_b))
    if cor and not ag: LL, RR = bra(wb, .34, .98, .34) if t < CLI_b else bra(wb, .44, .80, .08) if t < S1_b else ((-.54, 1.40 + .14 * math.sin(t * 21)), (.54, 1.38 - .14 * math.sin(t * 21)))
    else:
        LL = st(t, sua_b([(0, (-.26, .96)), (CLI_b + .02, (-.40, 1.20)), (CLI_b + .36, (-.26, .96)), (SU_b, (-.32, .70)), (COGE_b - .22, anca([pb[0], pb[1] + .02, pb[2]])), (COGE_b + .04, (-.47, .86)), (COGE_b + .12, (-.44, 1.34)), (RI0_b + .02, (-.64, 1.06)), (RI0_b + .30, (-.50, .84)), (TIR_b - .10, (-.40, 1.00)), (TIR_b + .02, (-.80, 1.48)), (TIR_b + .20, (-.74, 1.34)), (CIE_b - .06, (-.60, 1.60)), (CIE_b + .10, (-.47, 1.84)), (AQ6_b - .12, (-.52, 1.20)), (AQ6_b + .14, (-.56, .96)), (ENC6_b + .1, (-.68, 1.12)), (NAD6_b - .14, (-.56, .96)), (NAD6_b - .05, (-.56, 1.40)), (NAD6_b + .05, (-.46, 2.10)), (F6_b - .06, (-.54, 1.50)), (F6_b + .14, (-.56, 1.10)), (S1_b + .05, (-.60, 1.30)), (S1_b + .17, (-.50, 1.84)), (VUE_b[0][1], (-.26, .96)), (C1_b + .25, (-.34, .72)), (S2_b + .02, (-.46, 1.25)), (VUE_b[1][1], (-.24, .98)), (C2_b + .15, (-.40, .80)), (S3_b + .02, (-.52, 1.6)), (VUE_b[3][1], (-.26, .96)), (SIE_b + .1, (-.34, .66))]))
        RR = st(t, sua_b([(0, (.26, .98)), (CLI_b + .02, (.40, 1.22)), (CLI_b + .36, (.26, .98)), (SU_b, (.34, .72)), (COGE_b - .22, (.52, .96)), (COGE_b + .12, (.40, .90)), (RI0_b - .02, (.12, .86)), (RI0_b + .26, (.46, .62)), (RI0_b + .36, (.44, .78)), (RI0_b + .46, (.46, .60)), (TIR_b - .05, (.44, .96)), (TIR_b + .06, (.52, 1.16)), (CIE_b - .02, (.52, 1.02)), (CIE_b + .20, (.48, .84)), (AQ6_b - .10, (.58, 1.24)), (AQ6_b + .06, (.58, .58)), (AQ6_b + .24, (.56, .84)), (AQ6_b + .34, (.58, .58)), (ENC6_b - .10, (.16, 1.24)), (ENC6_b + .06, (.86, 1.58)), (ENC6_b + .30, (.92, 1.34)), (NAD6_b, (.44, .90)), (NAD6_b + .30, (.14, .86)), (F6_b + .10, (.50, 1.00)), (S1_b + .05, (.56, 1.40)), (S1_b + .17, (.58, 1.76)), (VUE_b[0][1], (.26, .98)), (C1_b + .22, (.20, .88)), (S2_b + .02, (.50, 1.3)), (VUE_b[1][1], (.24, .98)), (C2_b + .18, (.44, .76)), (S3_b + .02, (.54, 1.56)), (VUE_b[3][1], (.26, .98)), (SIE_b + .14, (.34, .68))]))
    if t < SU_b + .2 or t > S1_b + .3: pass
    f6 = [(SU_b, "k_alivio"), (V6_b + .12, "k_pillo"), (COGE_b + .20, "k_burla"), (RI0_b - .03, "k_carcajada"), (TIR_b - .03, "k_pillo"), (CIE_b - .02, "k_duda"), (AQ6_b - .10, "k_sospecha"), (AQ6_b + .10, "k_orgullo"), (NAD6_b - .02, "k_carcajada"), (F6_b + .04, "k_orgullo"), (S1_b + .05, "k_sorpresa"), (S1_b + .18, "k_panico")]
    c = [q for q in c if q[0] < CLI_b + .5] + f6 + [q for q in c if q[0] > S1_b + .3]
    lk = [q for q in lk if q[0] < CLI_b + .5] + [(V6_b - .1, (-.35, -.7)), (COGE_b + .08, (-.45, -.2)), (RI0_b, (.1, .5)), (TIR_b - .08, (-.9, .1)), (CIE_b, (-.5, .7)), (AQ6_b - .12, (-.95, .05)), (AQ6_b + .22, (.1, -.2)), (ENC6_b, (.6, .3)), (NAD6_b - .05, (-.35, .95)), (F6_b + .05, (.1, .1)), (S1_b + .06, (.2, .5)), (S1_b + .16, (0, .95))] + [q for q in lk if q[0] > S1_b + .2]
    ti = [q for q in ti if q[0] < CLI_b + .5] + [(V6_b, -5), (COGE_b - .2, -10), (COGE_b + .12, 9), (RI0_b, 14), (RI0_b + .25, -4), (RI1_b - .1, 8), (TIR_b, -11), (CIE_b, 4), (CIE_b + .15, -8), (AQ6_b - .12, -13), (AQ6_b + .12, 5), (ENC6_b, 10), (NAD6_b, -6), (NAD6_b + .25, 12), (F6_b + .08, 3), (S1_b + .05, -7)] + [q for q in ti if q[0] > S1_b + .1]
    le = [q for q in le if q[0] < CLI_b + .5] + [(V6_b, 4), (COGE_b - .26, 20), (COGE_b + .08, 3), (RI0_b - .02, -12), (RI0_b + .24, 11), (RI1_b - .08, -4), (TIR_b - .02, -9), (CIE_b + .08, -7), (AQ6_b - .10, -6), (AQ6_b + .08, 6), (ENC6_b - .1, -5), (ENC6_b + .1, 6), (NAD6_b, -10), (F6_b, 2), (S1_b + .05, -6)] + [q for q in le if q[0] > S1_b + .1]
    imp = [q for q in imp if q[0] < CLI_b + .5 or q[0] > S1_b] + [(SU_b, -.06), (COGE_b + .12, .06)] + [(RI0_b + .115 * j, .060) for j in range(5)] + [(TIR_b + .02, .05), (CIE_b + .12, .05), (AQ6_b + .08, -.07), (AQ6_b + .36, -.05), (ENC6_b + .08, .05), (NAD6_b - .08, -.06), (NAD6_b + .05, .10), (NAD6_b + .25, .04), (NAD6_b + .38, .04)]
    be = [(0, 0), (RI0_b, -16), (RI0_b + .26, 14), (TIR_b, -10), (CIE_b + .1, 9), (AQ6_b, -6), (ENC6_b, 8), (NAD6_b, -16), (F6_b, 4), (SIE_b + .1, 14)]
    if ag > .01: lg = dict(hip=[round(-40 * ag, 1), round(14 + 250 * ag, 1)], L=[round(-50 * ag, 1), 0], R=[round(60 * ag, 1), 0], rotL=0, rotR=0, kneeOut=.55)
    elif visto(t, AQ6_b + .02, AQ6_b + .40): q = hop((t - AQ6_b - .02) / .26); lg = dict(hip=[-20 * q, 12], L=[0, 0], R=[30 * q, -150 * q], rotL=0, rotR=-8 * q, kneeOut=.3)      # pisotón: «¡aquí!»
    air = .16 * hop((t - PIL_b + .16) / .18) if t < CLI_b else .14 * hop((t - S1_b - .14) / .18)
    ro = kl(t, [(0, ANG_b), (COGE_b + .05, ANG_b), (COGE_b + .20, 12), (COGE_b + .30, -14), (RI0_b, 24), (RI0_b + .3, -20), (TIR_b, 16), (TIR_b + .15, -18), (TIR_b + .30, 10), (CIE_b + .10, 128), (AQ6_b - .15, 128), (AQ6_b + .10, 8), (ENC6_b + .2, -10), (NAD6_b - .05, 6), (NAD6_b + .1, -6), (F6_b, 14), (S1_b + .2, 14)])
    pj(s, "ge", "ge", f, cal=0, K=dict(rap=1.15, c=c, lk=[(0, m)] if m else lk, ti=ti, imp=imp, le=[(0, 7)] if cor and nu else le, be=be, L=LL if isinstance(LL, dict) else [(0, LL)], R=[(0, RR)], b=[(RI0_b, RI1_b), (TIR_b, tw(6, "ciegas", 0, True)), (AQ6_b, F6_b)]), legs=lg, air=round(air, 3), nuca=1 if nu else None, sx=sx if sx < .999 else None, oL=O("botella", round(lerp(1.48, 1.2, ss(COGE_b + .08, COGE_b + .50, t)), 3), round(ro, 1), **(dict(ag="cuello") if not CIE_b - .02 < t < AQ6_b - .03 else {})) if bot2 else NADA, oR=NADA, n2=ojeras_b(t) if t > C1_b else dict(ex=dict(o="OD", c=[[-62, -4], [14, 12]])) if CIE_b - .02 <= t < AQ6_b - .10 else None)
# ================= EL AYUDANTE, EL DEL ABANICO Y EL DEL CEPILLO =================
PUE_b = PIL_b - .10      # el ayudante ya está dentro
KAY_b = limpia_b([(0, 1.02, 1.75), (SAL_b + .30, 1.02, 1.75), (SAL_b + .42, .99, 1.50), (T0_b + .44, .80, -1.9), (T0_b + .86, .55, -3.5), (PUE_b - .40, .10, -4.4), (PUE_b - .12, -.1, -6.8), (PUE_b + .02, -.1, -9.0)])
def ayudante_b(t, s):
    huida = t < PUE_b; rs = [(.26, 1.02), (.12, 1.10), (.20, 1.04), (.10, 1.12), (.22, 1.08)]; n = int((t - T_2) / .27); esc = rs[n % 5]
    if huida: f, lg, wb, k = va("ay", t, KAY_b, 225, 150, .8); y = 0; nu, sx = (1 if t >= SAL_b + .435 else 0), 1
    else:
        if not dentro_b(t, "ay"): return
        f, y, lg, wb, k = sitio_b(t, "ay"); nu, sx = 0, 1
        if cerrada_b(t, f[1]): return
    c, lk, ti, imp, le = [list(x) for x in CL_b["ay"]]; c = [(0, "k_deadpan"), (BOM_b - .05, "k_sorpresa"), (BOM_b + .30, "k_deadpan")]; cor = k > .3; pc = CAE4_b
    LL, RR = (-.20, 1.16), esc
    if huida:
        em = visto(t, MEC_b - .10, MEC_b + .26)
        LL = st(t, [(0, (-.20, 1.16)), (MEC_b - .34, (-.16, 1.06)), (MEC_b - .10, (-.66, .96)), (MEC_b + .26, (-.20, 1.16)), (pc + .30, (-.22, 1.22))])      # empuja la hamaca con la mano de la libreta
        RR = st(t, [(0, esc), (SEL_b + .2, (.10, 1.54)), (SEL_b + .55, esc), (MEC_b - .3, (.30, .96)), (MEC_b + .45, esc), (HAM_b + .2, (.34, 1.30)), (HAM_b + .5, esc), (pc - .12, (.26, .98)), (pc + .32, esc), (SIL_b + .1, (.32, 1.02)), (BOM_b, (.44, 1.24))]) if not (MEC_b - .3 <= t < MEC_b + .45 and False) else esc
        if cor: LL, RR = (-.16, 1.12), bra(wb, .24, .98, .26)[1]
        lk = [(0, (-.6, .1)), (T_2 + .5, (-.2, -.7)), (SEL_b + .1, (-.7, .1)), (ENE_b, (-.2, -.6)), (MEC_b - .2, (-.8, -.2)), (MEC_b + .4, (-.3, -.7)), (HAM_b + .15, (-.7, .2)), (AQ_b, (-.2, -.7)), (pc - .20, (-.9, .8)), (pc - .08, (-.4, .9)), (pc + .06, (.1, .95)), (pc + .20, (.6, .9)), (pc + .36, (.95, .7)), (pc + .66, (-.5, .1)), (V5_b + .1, (-.6, .2)), (SIL_b + .12, (.1, .9)), (BOM_b + .02, (-.5, .9)), (SAL_b + .15, (-.1, -.6))]
        ti = sorted([(0, -5), (T_2 + .5, 4), (SEL_b + .1, -7), (ENE_b, 3), (MEC_b - .15, -10), (MEC_b + .4, 5), (HAM_b + .15, -6), (AQ_b, 4), (CC1_b - .01, 9), (CC1_b + .12, 1), (pc - .20, -9), (pc + .06, 1), (pc + .22, 11), (pc + .66, -4), (V5_b + .1, -7), (SIL_b + .1, 6), (BOM_b, -6)])
        le = [(0, 0), (MEC_b - .30, 7), (MEC_b - .08, -14), (MEC_b + .30, 0), (pc - .15, 4), (pc + .3, -2), (SIL_b + .1, 3), (SAL_b, 0)]; imp = [(MEC_b - .04, .05), (CC1_b, -.16), (pc - .18, .07), (SAL_b + .38, -.10)]; be = [(0, 0), (T_2 + .5, 8), (SEL_b + .1, -5), (ENE_b, 7), (MEC_b - .05, -9), (AQ_b, 8), (pc - .1, -7), (pc + .3, 9), (SIL_b, -5)]
    else:
        RR = ((.12, 1.04), (.24, 1.10), (.10, 1.14), (.20, 1.02))[n % 4]; LL = (-.22, 1.10); fu = C2_b + .25 < t < COR7_b + .1; be = [(0, 0), (S3_b, 8), (SIE_b + .1, 12)]
        if visto(t, C3_b + .02, C3_b + .20): RR = (.34, 1.00)
        lk = [(0, (0, -.6)), (CLI_b + .05, (.3, -.8)), (CLI_b + .5, (0, -.6)), (C2_b + .18, (-.2, -.6)), (C3_b + .02, (.7, -.7)), (C3_b + .24, (-.1, -.7)), (COR7_b + .1, (.5, .1)), (SIE_b + .1, (0, -.5))]; ti = [(0, 3), (CLI_b + .03, -5), (C1_b, 5), (C2_b, -5), (C2_b + .2, 5), (C3_b + .02, 11), (C3_b + .24, -4), (COR7_b + .1, 7), (SIE_b + .1, -6)]
    x = dict(nuca=1 if nu else None, sx=sx if sx < .999 else None)
    if CC1_b - .3 < t < CAE4_b + .7: x['sinParp'] = 1      # ni pestañea
    if y > .25 and not huida: x.update(noContacto=1, corteP=[[-1, y + .42, f[1]], [1, y + .42, f[1]]])
    pj(s, "ay", "ay", f, cal=0, K=dict(rap=1.2, c=c, lk=lk, ti=ti, imp=imp, le=le, L=[(0, LL)], R=[(0, RR)], be=be), legs=lg, air=round(y, 3), oL=O("libreta", .95, -6), oR=NADA, n2=ojeras_b(t) if t > C1_b else dict(ex=dict(o="OO", c=[[-40, 0], [-40, 0]])) if CAE4_b - .22 < t < CAE4_b + .58 else None, **x)
AB0_b = GE4_b - .30
KAB_b = limpia_b([(AB0_b, -2.7, 1.15), (AB0_b + .85, -.78, 1.05), (SAL_b + .18, -.78, 1.05), (SAL_b + .30, -.84, .90), (T0_b + .30, -.95, -1.9), (T0_b + .70, -.80, -3.5), (PIL_b - .55, -.55, -4.3), (PIL_b - .22, -.4, -6.9), (PIL_b - .05, -.4, -9)])
def corte_b(t, s):      # la vida de la base: uno abanica al general, otro pasa al fondo lavándose los dientes
    if AB0_b <= t < PIL_b - .05:
        f, lg, wb, k = va("s11", t, KAB_b, 200, 130, .8); nu, sx = (1 if t >= SAL_b + .18 else 0), 1; bo = BOM_b + .02
        gol = [AB0_b + .95 + d for d in (0, .36, .68, 1.10, 1.40, 1.86, 2.22)]; n = sum(1 for g in gol if t >= g)      # abanicazos: cada uno con su fuerza; al caer la botella se le olvida abanicar
        an = (34 if n % 2 == 0 else -24) + 10 * (H(n, 3) - .5) if t < CAE4_b - .1 else kl(t, [(0, 20), (CAE4_b + .5, 82), (99, 82)]); LA = (.34 + (-.04 if n % 2 else .04), 1.84 + .10 * H(n, 5))      # el abanico siempre por encima de su cara, hacia el general
        if k > .3: LL, RR = bra(wb, .30, .96, .25); RR = (.40, 1.5) if t < SAL_b else RR
        else: LL, RR = (-.26, .82), LA
        if t > CAE4_b - .1: RR = (.52, 1.34)
        if t > bo: LL, RR = ((-.40, 1.22), (.46, 1.40)) if t < bo + .07 else ((-.5, 1.64), (.5, 1.62)) if k < .3 else bra(wb, .34, 1.0, .34)
        pj(s, "s11", "s11v", f, cal=0, K=dict(rap=1.3, c=[(0, "k_aburrido"), (MEC_b + .1, "k_preocupado"), (HAM_b, "k_aburrido"), (CAE4_b - .16, "k_sorpresa"), (CAE4_b + .45, "k_duda"), (SIL_b + .14, "k_susto")], lk=[(0, (.5, .1)), (MEC_b, (.6, -.2)), (CC0_b + .12, (.9, .8)), (CC1_b + .1, (.9, .5)), (AQ_b, (.3, .3)), (CAE4_b - .24, (.0, .95)), (CAE4_b, (.8, .9)), (CAE4_b + .25, (.95, .7)), (F4_b, (.6, .0)), (SIL_b + .12, (.3, .95))], ti=[(0, 5), (MEC_b, -7), (AQ_b, 6), (CAE4_b - .15, -8), (F4_b, 8), (SIL_b + .1, -5)], le=[(0, 0 if k > .3 else 3 * (-1) ** n)], imp=[(CAE4_b, .06), (SIL_b + .14, .09), (SAL_b + .20, -.10)], L=[(0, LL)], R=[(0, RR)]), legs=lg, oL=NADA, oR=O("abanico", 1.25, round(an, 1)) if t < bo else NADA, nuca=1 if nu else None, sx=sx if sx < .999 else None)
    if t < 18.5:
        K = [(T_2 - .5, -3.9, -2.9), (T_2 + 1.5, -1.9, -2.8), (ENE_b, -.9, -2.75), (MEC_b + .1, .55, -2.7), (AQ_b + .3, 3.2, -2.7)]; f, lg, wb, k = va("s05", t, K, 130, 70, .8); n = int(t / .17)
        pj(s, "s05", "s05f", f, cal=0, K=dict(c=[(0, "k_aburrido"), (MEC_b, "k_contento")], lk=[(0, (.6, 0)), (ENE_b, (.1, .1)), (MEC_b, (.7, .1))], ti=[(0, 5), (ENE_b, -6), (MEC_b + .2, 6)], L=[(0, (-.24 - .10 * wb, .82))], R=[(0, ((.10, 1.26), (.17, 1.33), (.08, 1.30))[n % 3])]), legs=lg, oL=NADA, oR=O("cepillo", 1, -52))
# ================= LAS BOTELLAS =================
def bote_b(t, t0, P, V, T=(.34, .24, .15), s=1.9, desde=9., an=112, F=None, alt=(.84, .36, .12)):      # cae del cielo, bota tres veces y se tumba · P = primer golpe, V = cuánto avanza en cada bote, F = hasta dónde rueda
    if t < t0 - .36: return None
    x, z = P; y0 = .09 * s; a = an; cx, cz = P
    if t < t0: u = (t0 - t) / .36; y = y0 + desde * u * (.55 + .45 * u); a = an - 420 * u
    else:
        r = t - t0; y = y0
        for j, d in enumerate(T):
            g = min(1, r / d); x += V[0] * g; z += V[1] * g; h = alt[j]
            if r < d: y = y0 + h * 4 * g * (1 - g); a = an + (360 * g if j == 0 else 40 * math.sin(g * pi) * (1 - 2 * (j % 2))); break
            r -= d
        else:
            w = ss(0, .55, r)
            if F: x, z = lerp(x, F[0], w), lerp(z, F[1], w)
            else: x += V[0] * .5 * w
            y = y0 * (1 - .14 * w)
    return dict(p=r3([x, y, z]), r=giroB(CE2_b, a, 12), s=s)
def nor_b(v): n = math.sqrt(sum(x * x for x in v)) or 1; return [x / n for x in v]
def eje_b(a, sub=0):      # hacia dónde apunta el cuello de una botella tumbada en el suelo que en pantalla llevaba el ángulo a (sub = lo que se empina encima de otra)
    x = math.sin(rad(a)); x += .5 if x >= 0 else -.5; d = nor_b((x, 0, -math.cos(rad(a)))); return [d[0] * math.cos(sub), math.sin(sub), d[2] * math.cos(sub)]
def sube_bot_b(Y, s): return s * (.21 * abs(Y[1]) + .061 * math.sqrt(max(0, 1 - Y[1] ** 2)))      # a qué altura va el centro para que solo roce el suelo
def tumba_b(t, b, t0, T, a, y=None, sub=0):      # después del primer bote se va tumbando y acaba acostada en el suelo (o encima de otra), con la etiqueta hacia la cámara
    w = ss(t0 + T[0], t0 + sum(T) + .05, t)
    if not b or w <= 0 or t * 30 > 1031.5: return b      # (desde el fotograma 1032 la tapan las hojas)
    s = b["s"]; Y0, Z0, Y1 = giro((0, 1, 0), b["r"]), giro((0, 0, 1), b["r"]), eje_b(a, sub); Z1 = [0, .5, .87]; k = sum(u * v for u, v in zip(Z1, Y1)); Z1 = nor_b([u - k * v for u, v in zip(Z1, Y1)])
    if sum(u * v for u, v in zip(Z0, Z1)) < 0: Z1 = [-v for v in Z1]
    Y = nor_b(mix(Y0, Y1, w)); Z = mix(Z0, Z1, w); k = sum(u * v for u, v in zip(Z, Y)); Z = nor_b([u - k * v for u, v in zip(Z, Y)]); Xx = Y[1] * Z[2] - Y[2] * Z[1]
    p = b["p"]; y0 = .09 * b.get("s0", s); y1 = (y if y is not None else .061 * s) + max(0, sube_bot_b(Y, s) - sube_bot_b(Y1, s)); h = max(0, p[1] - y0)
    return dict(b, p=r3([p[0], lerp(y0, y1, w) + h, p[2]]), r=[round(v, 4) for v in (math.atan2(-Z[1], Z[2]), math.asin(max(-1, min(1, Z[0]))), math.atan2(-Y[0], Xx))])
T1B_b = (.34, .20, .13)
def bote1_b(t):      # en el primer bote, por el aire, se queda del tamaño de la que luego lleva el general en la mano
    b = botA_b(t)
    if t > CLI_b: b = dict(b, s0=1.9, s=round(lerp(1.9, 1.38, ss(CLI_b, CLI_b + .34, t)), 3)); b = tumba_b(t, b, CLI_b, T1B_b, 112); b.pop("s0")
    return b
def cuello_b(t): b = bote1_b(t); d = giro((0, 1, 0), b["r"]); return [b["p"][i] + d[i] * .134 * b["s"] for i in range(3)]
def botA_b(t): return bote_b(t, CLI_b, (B2_b[0] + .04, B2_b[2]), (-.04, -.05), T1B_b, 1.9, an=112, F=BF_b, alt=(.98, .17, .06)) or dict(p=[0, -9, 0], r=[0, 0, 0], s=1)
CAE_b = [(C1_b, (-.34, -2.55), (-.05, -.05), (.18, .13, .09)), (C2_b, (.30, -2.60), (.05, -.04), (.18, .12, .08)), (C3_b, (.34, -3.30), (.05, -.02), (.16, .11, .08)), (C4_b, (-.52, -2.30), (-.04, -.05), (.20, .13, .09))]      # las que se oyen, siempre en primer término
MAS_b = [(C2_b + .05, (-.78, -2.95), 40), (C2_b + .11, (.86, -3.05), 250), (C3_b + .05, (-.98, -3.35), 300), (C3_b + .09, (.92, -2.45), 70), (C3_b + .15, (-.18, -2.15), 200), (C3_b + .21, (1.06, -3.60), 110)] + [(C3_b + .32 + .055 * j, [(-.66, -2.62), (.10, -2.90), (.62, -2.75), (-1.12, -2.85), (-.36, -3.15), (1.12, -2.95), (.44, -2.22), (-.86, -2.20), (.02, -2.45), (.80, -3.30), (-.52, -2.88)][j], 37 * j % 360) for j in range(11)]      # las demás: cada vuelta caen más y se amontonan
def caidas_b(t, n):      # la botella n del montón a la hora t, tal como cae
    if n < 4: a, P, V, T = CAE_b[n]; an = (112, 70, 250, 100)[n]; return bote_b(t, a, P, V, T, 1.5, 8.5, an, alt=(.62, .24, .07)), a, T, an, 1.5
    a, P, an = MAS_b[n - 4]; T = (.15, .10, .06); return bote_b(t, a, P, (.05 - .1 * (n % 2), -.03), T, 1.35, 8.5, an, alt=(.42, .16, .05)), a, T, an, 1.35
def monton_b():      # cómo queda cada una: en el suelo, o apoyada en las que ya estaban
    R = {}; gr = lambda u, s: s * (.061 if u < .03 * s else .026 if u > .10 * s else .045)
    for n in sorted(range(4 + len(MAS_b)), key=lambda n: caidas_b(0, n)[1]):
        b, a, T, an, s = caidas_b(99, n); x, _, z = b["p"]; d = eje_b(an); L = .20 * s; c, m = .061 * s, 0; K = []
        for X, Z, D, C, M, S in R.values():
            best = min(((math.hypot(x + d[0] * u - X - D[0] * v, z + d[2] * u - Z - D[2] * v), u, v) for u in [L * (i / 8 - 1) for i in range(17)] for v in [.20 * S * (i / 8 - 1) for i in range(17)]), key=lambda q: q[0]); q, u, v = best; rr = gr(u, s) + gr(v, S)
            if q < rr: K.append((C + M * v + math.sqrt(rr * rr - q * q), u))
        for H_, u in sorted(K, reverse=True):
            f = H_ - c - m * u
            if f <= .004: continue
            if m == 0 and u >= 0: m = min(.6, (H_ - .061 * s) / (u + L)); c = .061 * s + m * L
            elif m == 0: m = -min(.6, (H_ - .030 * s) / (L - u)); c = .030 * s - m * L
            c += max(0, H_ - c - m * u)
        R[n] = (x, z, d, c, m, s)
    return R
MON_b = monton_b()
_q = lambda P: pr(kl(COGE_b, KC_b), P); _a, _c = _q(bote1_b(COGE_b)["p"]), _q(cuello_b(COGE_b)); ANG_b = round(math.degrees(math.atan2(_c[0] - _a[0], _a[1] - _c[1])), 1)      # con qué ángulo se la ve tumbada al cogerla
def botellas_b(t, s):
    L = []
    if t < COGE_b + .04:
        b = bote1_b(t)
        if b["p"][1] > -1: amb(s, botella=b)
    for n in range(4 + len(MAS_b)):
        b, a, T, an, _ = caidas_b(t, n)
        if not b: continue
        if t * 30 > 1031.5: b["p"][1] += .11 * (n >= 10 and (n - 4) % 3 == 0) * ss(a, a + .1, t)
        b = tumba_b(t, b, a, T, an, MON_b[n][3], math.atan(MON_b[n][4])); L.append(b["p"] + b["r"] + [b["s"]])
    y = t - S1_b - .20
    if 0 <= y:      # la que suelta el general: voltereta, cae y se queda
        q0 = [GEP_b[0] - .46, 1.95, GEP_b[1] + .15]; tv = .90; u = min(y, tv); q = [q0[0] + 1.20 * ss(0, .55, u), max(.11, q0[1] + 2.6 * u - 5.3 * u * u), q0[2] + .30 * u]; b = tumba_b(t, dict(p=r3(q), r=giroB(CE2_b, 20 + 620 * u, 12), s=1.35), S1_b + .20 + tv, (0, .13), 218); L.append(b["p"] + b["r"] + [1.35])
    y = t - CAE4_b      # la que cruza por detrás del general («no nos encuentra nadie»): entra por arriba a la izquierda, pega en una copa (hojas) y sale dando tumbos por la derecha
    if -.50 <= y < .52:
        v = (y + .50) / .50
        px, py = (lerp(-60, 690, v), lerp(60, 330, v ** 1.7)) if y < 0 else (690 + 900 * y, 330 - 620 * y + 1150 * y * y); L.append(bot(CAM, px, py, 7.5, 60 + 300 * (y + .5) if y < 0 else 210 + 620 * y, 18, 2.7))
    y = t - SIL_b - .16      # «silba una bomba»: se la ve venir, primero un punto y luego encima
    if 0 <= y < BOM_b - SIL_b + .34: u = y / (BOM_b - SIL_b + .34); d = lerp(16, 4.6, u ** .8); L.append(bot(CAM, lerp(880, 600, u) , lerp(330, 300, ss(0, .6, u)) - 760 * ss(.50, 1, u) ** 1.6, d, 200 + 760 * y, 25, round(lerp(1.5, 2.7, u), 2)))
    for k, (a, b, x0, x1) in enumerate(((S1_b, C1_b - .36, 860, 700), (S2_b - .02, C2_b - .34, 880, 760), (S3_b - .06, C3_b - .33, 200, 330))):      # el silbido de cada vuelta también se ve: la botella que viene por el cielo
        if a <= t < b: u = (t - a) / (b - a); d = lerp(15, 7, u); L.append(bot(CAM, lerp(x0, x1, u), lerp(200, 60, ss(0, .6, u)) - 260 * ss(.6, 1, u), d, 90 + 900 * (t - a), 25, round(lerp(1.5, 2.3, u), 2)))
    if L: amb(s, botellas=L)
    for k, (a, T) in enumerate([(CLI_b, T1B_b)] + [(q[0], q[3]) for q in CAE_b]):
        t0 = a
        for j in range(len(T)):
            if visto(t, t0 - .001, t0 + .15 - .03 * j) and (k == 0 or j == 0):
                P = (B2_b[0] + .04 - .04 * j, .10, B2_b[2] - .05 * j) if k == 0 else (CAE_b[k - 1][1][0], .10, CAE_b[k - 1][1][1]); u = (t - t0) / .15
                s.fx.append(dict(t="clinc111", r=round((1.3 if k == 0 else .85 if k < 4 else .6) * (1, .68, .45)[j], 2), a=round(.45 + .55 * eo(u + .3), 2), c=[round(v) for v in pr(CAM, P)[:2]]))
            t0 += T[j]
    polvo(s, CLI_b, [B2_b[0], 0, B2_b[2]], .40, 8, 3, .55, "#e6c49a", .85); polvo(s, CLI_b + T1B_b[0], [B2_b[0] - .04, 0, B2_b[2] - .05], .28, 6, 4, .5, "#e6c49a", .8)
    for q in CAE_b: polvo(s, q[0], [q[1][0], 0, q[1][1]], .26, 5, 5, .4, "#e6c49a", .8)
    for q in MAS_b: polvo(s, q[0], [q[1][0], 0, q[1][1]], .20, 4, 6, .35, "#b98052", .4)
    if CLI_b <= t < CLI_b + .3: sacude(s, CLI_b, 6, 12, .3)
    if BOM_b + .55 < t < COGE_b + .10: amb(s, somB=somb_b(t))
    if C1_b <= t and t * 30 < 1031.5:      # la primera que cae en las vueltas
        b = tumba_b(t, caidas_b(t, 0)[0], C1_b, CAE_b[0][3], 112, MON_b[0][3], math.atan(MON_b[0][4])); d = giro((0, 1, 0), b["r"]); h = min(1, max(0, b["p"][1] - .13)); amb(s, somB=[round(v, 4) for v in (b["p"][0], b["p"][2] + .03, .73 * max(.45, math.hypot(d[0], d[2])), .34, math.atan2(-d[0], -d[2]), .80 * (1 - .6 * h) * ss(0, .10, t - C1_b + .01))])
def somb_b(t):      # la sombra de la botella (3D, pegada al suelo: la botella la tapa): ancha y floja arriba, girando, se encoge y oscurece hasta el golpe; luego va debajo de ella en cada bote
    b = bote1_b(max(t, CLI_b)); d = giro((0, 1, 0), b["r"]); g = math.atan2(-d[0], -d[2]); n = max(.45, math.hypot(d[0], d[2])); h = max(0, b["p"][1] - .17)
    if t < CLI_b: u = lin(BOM_b + .55, CLI_b, t); k = lerp(2.0, 1.0, u ** .8); return [round(v, 4) for v in (b["p"][0], b["p"][2] + .03, .92 * k * n, .42 * k, g + 9.5 * (1 - u) ** 1.5, .88 * ss(0, .25, u) * lerp(.55, 1, u ** 1.3))]
    q = b["s"] / 1.9; return [round(v, 4) for v in (b["p"][0], b["p"][2] + .03, .92 * q * n * (1 + .25 * h), .42 * q * (1 + .25 * h), g, .80 * (1 - .45 * min(1, h)) * (1 - ss(COGE_b - .04, COGE_b + .08, t)))]
# ================= LO DEMÁS: COCO, HOJAS, PUERTA, LUNA, BIDÓN =================
LEJ_b = un(kl(CAE4_b, KC_b), 690, 350, 7.3)
def mundo_b(t, s):
    a, c, dx, dy = hama_b(t); M = [[-1.9, 0, 3.6, .9, 0, .3, 0, 1], [1.95, 0, 3.4, .9, 0, 1.2, 0, 1], [-1.45, 0, -.30, .95, 0, .7, 0, 1], [1.55, 0, -.60, .95, 0, 2.1, 0, 1], [-2.1, 0, -2.05, .7, 0, .4, 0, 1], [2.15, 0, -1.95, .7, 0, 2, 0, 1]]
    for n, q in enumerate(MATA_b):      # las matas tiemblan un momento antes de que brote alguien, y se abren
        a0, x, z = q[2][0]; i = 2 + n
        if i < 6: g = .10 * math.sin(t * 46) * ss(a0 - .22, a0, t) * (t < a0) + .34 * golpe(t, a0, 5, 17); M[i][4] = round(g, 3); M[i][6] = round(.5 * g, 3)
        M += hojas_b(s, a0 + .03, x, z + .25, 8, 5 + n)
    M += hojas_b(s, CAE4_b, LEJ_b[0], LEJ_b[2] + .2, 11, 3, LEJ_b[1], 1.3) + hojas_b(s, CC0_b + .08, COP_b[0], COP_b[2], 6, 21, COP_b[1] - .9, .9)
    q = t - T_2      # hojas que ha arrancado la botella al entrar
    if -.2 <= q < 2.4:
        for j in range(5): M.append(r3([(-.5 + .28 * j) + .18 * math.sin(q * 3 + j), 3.1 - .75 * (q + .2) - .15 * j, 1.0 - .2 * j, .15 + .03 * j, q * 2 + j, q * 1.3 + j * 2, q * 1.7]) + [3]) if 3.1 - .75 * (q + .2) - .15 * j > .03 else None
    q = t - PIL_b - .05      # una sola hoja que baja en el silencio
    if 0 <= q < 1.1: M.append(r3([-.50 + .22 * math.sin(q * 4.2), 2.75 - 1.15 * q, -3.6, .15, .5 + math.sin(q * 4), q * 2, .5 * math.sin(q * 4.2)]) + [3])
    (_, b1, c1, _), (_, b2, c2, _), (_, b3, c3, _), (_, b4, _, _) = VUE_b; ab = T0_b + .62
    pu = kl(t, [(0, 0), (ab, 0), (ab + .13, 2.14), (ab + .24, 1.88), (ab + .36, 1.95), (RIE_b + .3, 1.75), (b2 - .05, 1.90), (b2 + .05, 0), (c2 - .01, 0), (c2 + .08, 2.05), (c2 + .16, 1.92), (b3 - .04, 1.92), (b3 + .05, 0), (c3 - .0, 0), (c3 + .09, 2.10), (c3 + .2, 1.86), (T_3, 1.75), (99, 1.75)]) - .10 * golpe(t, b1, 9, 26) - .08 * golpe(t, b4, 9, 26) + .09 * abs(golpe(t, b2 + .05, 9, 30)) + .09 * abs(golpe(t, b3 + .05, 9, 30))
    if t < S1_b - .3: lu = r3([kl(t, [(T_2, -.30), (SAL_b, -.28), (PIL_b, .55)]), kl(t, [(T_2, .62), (PIL_b, .8)]), -1, .9])
    else: lu = lunaEn(CAM, *kl(t, [(S1_b - .3, [-420, 480]), (S1_b + .5, [70, 330]), (C1_b, [125, 250]), (S2_b - .05, [165, 215]), (S2_b + .30, [330, 125]), (C2_b + .12, [385, 115]), (S3_b + .02, [800, 120]), (C3_b + .25, [885, 150]), (SIE_b, [1010, 190]), (T_3 + .4, [1500, 420])]), .74)      # la luna cruza el cielo: abajo a la izquierda, arriba en el centro, a la derecha
    ld = kl(t, [(T_2, [-.55, .62, .50]), (S1_b, [-.75, .55, .50]), (C1_b, [-.55, .62, .55]), (C2_b, [.0, .72, .60]), (C3_b, [.50, .62, .55]), (SIE_b, [.72, .52, .50]), (T_3, [.55, .58, .52]), (T_3 + .4, [-.1, .60, .5])])
    h = giro([-v for v in PIV_b], (a, 0, c)); amb(s, matas=M, gramo=[.66, 0, 4.25, .72], luna=lu, luzD=r3(ld), puerta=round(max(0, pu), 3), rot=dict(hamaca=[round(a, 4), 0, round(c, 4)]), pos=dict(hamaca=r3([PIV_b[0] + h[0] + dx, PIV_b[1] + h[1] + dy, PIV_b[2] + h[2]])))
    # el bidón: dentro hay uno durmiendo la siesta. Sale disparado y el bidón se vuelca y rueda fuera
    bx, bz = BID_b[2][0][1:]; tb = BID_b[2][0][0]; y = t - tb - .10
    if t < tb + 1.3:
        u = max(0, y); r_ = -96 * ss(0, .30, u) - 420 * max(0, u - .22); x = bx - 3.1 * max(0, u - .10) ** 1.15; tb_ = .03 * math.sin(t * 55) * ss(tb - .25, tb, t) * (t < tb + .1)
        for k_, dz in (("bidonT", -.10), ("bidonF", .16)):
            if u > .06 and k_ == "bidonT": continue
            suelto(s, k_ + "_b", k_, [x + tb_, .30 * ss(.05, .3, u), bz + dz], r_, .62, {}, zBias=.1)
        if u > 0: polvo(s, tb + .34, [bx - .3, 0, bz + .1], .4, 6, 9, .5, "#e6c49a", .8)
    if CC0_b <= t < CC2_b:      # el coco de la palmera: cae, rebota en la visera del ayudante y va a la mano del general
        if t < CC1_b: u = lin(CC0_b, CC1_b, t); q = [lerp(COP_b[0], VIS_b[0], u), lerp(COP_b[1], VIS_b[1], u * u), lerp(COP_b[2], VIS_b[2], u)]; ro = 60 * u
        else: u = lin(CC1_b, CC2_b, t); q = [lerp(VIS_b[j], MAN_b[j], u) for j in range(3)]; q[1] += .80 * 4 * u * (1 - u); ro = 60 - 430 * u
        suelto(s, "cocoE_b", "cocoE", q, ro, 1.02, zBias=.5)
    if visto(t, CC1_b - .001, CC1_b + .14): u = (t - CC1_b) / .15; s.fx.append(dict(t="clinc111", r=.62, a=round(.45 + .55 * eo(u + .3), 2), c=[round(v) for v in pr(CAM, [VIS_b[0], VIS_b[1] - .10, VIS_b[2]])[:2]]))
    y = t - BOM_b
    if 0 <= y < 1.3: suelto(s, "cocoE2_b", "cocoE", [COE_b[0] + .5 * min(y, .8), max(.12, COE_b[1] + 1.2 * y - 4.9 * y * y), COE_b[2] + .3 * min(y, .8)], 40 + 200 * min(y, .8), 1.02)      # «¡bomba!»: se le cae también este
    if T_2 - .5 <= t < PIL_b - .3:
        for n, (x, y, g, e) in enumerate(((330, 1555, -78, .85), (150, 1700, 0, .9))): suelto(s, f"coco{n}_b", "coco", suelo(VISTA_2, x, y), 0, e, dict(so=1, **(dict(gi=g) if g else {})))
        y = t - BOM_b
        if y >= 0:      # el coco que se le cae: bota y rueda
            A = COCA_b; tc = .46; x = A[0] + .34 * min(y, 1.1); h = A[1] - .5 * 10.5 * y * y if y < tc else .30 * 4 * max(0, (y - tc) / .34) * (1 - (y - tc) / .34) if y < tc + .34 else 0
            suelto(s, "cae_b", "coco", [x, max(0, h), A[2] + .75 * min(y, 1.1)], -150 * min(1, y / .8), .95, dict(so=1) if h < .05 else {})
            if y < .6: gotas(s, BOM_b + .02, A, [.3, 1.4, .6], 9, 7, "#f4efe0", .022, .55, 9.8, 1.0, "#3a2414")
    G4 = enh_b(t, SE_b); gotas(s, NAD_b + .10, [G4[0] - .74, G4[1] + 1.95, G4[2] + .1], [-.2, 1.7, .5], 11, 3, "#f4efe0", .024, .6, 9.8, 1.0, "#3a2414"); gotas(s, MEC_b + .12, [G4[0] - .78, G4[1] + 1.8, G4[2] + .1], [-.9, 1.6, .2], 7, 5, "#f4efe0", .022, .6, 9.8, .8, "#3a2414"); gotas(s, SIL_b + .06, [G4[0] - .07, G4[1] + 1.36, G4[2] + .25], [-.55, -.5, .25], 12, 8, "#f4efe0", .020, .5, 9.8, .7, "#3a2414")      # brinda · el empujón · escupe el sorbo
    y = t - BOM_b - .02      # el abanico que se le cae al otro
    if 0 <= y < 1.2: suelto(s, "aba_b", "abanico", [-.30 - .35 * min(y, .5), max(.05, 1.20 + .5 * y - 3.4 * y * y), 1.3], 82 + 150 * min(y, .55), 1.25)
    polvo(s, ATE_b, [.05, 0, 1.0], .6, 8, 2, .6, "#e6c49a", .8)
    for b in (b1, b4): polvo(s, b - .05, [-.9, 0, -4.0], .55, 6, 4, .5, "#e6c49a", .8); polvo(s, b - .03, [.9, 0, -4.0], .55, 6, 6, .5, "#e6c49a", .8)
    for b in (b2 + .05, b3 + .05):      # portazo: la polvareda sale por las rendijas
        for j, (x, yy) in enumerate([(-1.35, .2), (1.35, .2), (0, .1), (-1.35, 1.5), (1.35, 1.5), (0, 2.5)]): polvo(s, b + .01 * j, [x, yy, -5.75], .42, 6, j, .42, "#c9a078", .55)
        sacude(s, b, 7, 10, .25) if b <= t < b + .25 else None
    for a1, x in ((VUE_b[0][0] + .1, .5), (VUE_b[1][0] + .08, -.8), (VUE_b[1][0] + .12, .9), (VUE_b[2][0] + .1, .2), (VUE_b[3][0] + .12, -1.4), (VUE_b[3][0] + .2, 1.2), (VUE_b[3][0] + .3, 0)): polvo(s, a1, [x, 0, -3.7], .55, 6, 8, .5, "#e6c49a", .8)
    if PIL_b - .05 <= t < PIL_b + .4: sacude(s, PIL_b - .05, 9, 14, .4)
    if b1 <= t < b1 + .3: sacude(s, b1, 6, 9, .3)
    if visto(t, AQ6_b + .28, AQ6_b + .8): polvo(s, AQ6_b + .28, [GEP_b[0] + .18, 0, GEP_b[1] + .1], .26, 5, 2, .45, "#e6c49a", .8)
VIS_b = [1.03, 2.05, 1.85]; COP_b = [1.10, 5.1, 1.6]; MAN_b = un(kl(CC2_b, KC_b), 897, 545, 2.95); COE_b = [.72, 2.1, 3.0]      # visera del ayudante · copa · mano del general al cazarlo y al soltarlo
COCA_b = un(kl(BOM_b, KC_b), 210, 1210, 3.5)
def telon_b(t, s):      # acaba el tramo: la cámara se va para arriba entre las palmas; las hojas bajan, tapan el cuadro ENTERO antes de que cambie el sitio y lo destapan ya en el cielo
    u = (t - TEL_b) * 30
    if not 0 <= u < 13.5: return
    M = []
    for j in range(84):
        c, r = j % 7, j // 7; d = .62 + .06 * (j % 9); y = -2800 + 200 * r + 90 * H(j, 2) + (510 * u if u < 5.4 else 2754 + 50 * (u - 5.4) if u < 8.4 else 2904 + 620 * (u - 8.4)); x = 540 + 235 * (c - 3) + 150 * (H(j, 3) - .5) + 50 * math.sin(u * .4 + j); g = pi if c > 3 else 0      # las de la derecha crecen hacia la izquierda: no queda hueco en los bordes
        if -900 < y < 2900: M.append([round(q, 3) for q in un(CAM, x + (-190 if not g else 190), y, d)] + [round(.44 + .14 * H(j, 4), 2), round(1.45 + .5 * (H(j, 5) - .5), 2), round(.5 * (H(j, 6) - .5), 2), round(g + (H(j, 7) - .5) * 1.5 + .04 * u, 2), 2 + j % 2])
    s.ex.setdefault("matas", []); amb(s, matas=list(s.ex["matas"]) + M)
TEL_b = T_3 - 6.2 / 30
PLB2 += [(T_2, 0, lambda t: CAI_a(t) if t < TLL_a else kl(t, KC_b), {})]      # la caída termina ya dentro de este tramo
FB2 += [mundo_b, corte_b, general_b, ayudante_b, avalancha_b, peloton_b, soldados_b, botellas_b, telon_b]
# (empalmes: el avión llama a las funciones de FB2 en los dos viajes, de_b_a en escenas111_a.py)
