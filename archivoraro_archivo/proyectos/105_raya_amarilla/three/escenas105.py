# escenas105.py — (lo carga video105.py) qué pasa en cada momento. Todos los tiempos salen de las palabras (tw): con la voz de verdad se recolocan solos.
# Las cámaras, la luz, las sombras y el atrezo de cada plano se LEEN de boc105.py (B['01']…): si el decorador las mejora, el vídeo las coge solas.
import io, contextlib
# ================= BOCETOS =================
def _boc():
    src = open(os.path.join(AQUI, "boc105.py")).read(); ns = {"__name__": "boc"}; sys_ = sys.argv; sys.argv = ["boc105.py"]
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()): exec(compile(src, "boc105.py", "exec"), ns)
    sys.argv = sys_; return ns
_NS = _boc(); B = {s["name"].split("_")[0]: s for s in _NS["S"]}
def cb(n): s = B[n]; return V8(s["p"], s["l"], s["fov"], s.get("roll", 0))
def bch(n, who=None, ob=None):      # un personaje (o un objeto suelto) del boceto
    for c in B[n]["chars"]:
        if who and c.get("who") == who: return c
        if ob and c.get("ob2", {}).get("k") == ob + "105": return c
def bf(n, who): return [bch(n, who)["foot"][0], bch(n, who)["foot"][-1]]
def EN(C, X, D): p, f, r, u, k, _ = ejes(C); n = math.hypot(f[0], f[2]); q = (X - 540) / k * D; rr = _; return [round(p[0] + f[0] / n * D + rr[0] * q, 3), round(p[2] + f[2] / n * D + rr[2] * q, 3)]
def marco(P, ry): c, s = math.cos(ry), math.sin(ry); return lambda q: [round(P[0] + q[0] * c + (q[-1] - 1.75) * s, 4)] + ([q[1]] if len(q) == 3 else []) + [round(P[2] - q[0] * s + (q[-1] - 1.75) * c, 4)]      # del furgón aparcado en el banco a donde esté
def mcam(T, C): return T(C[:3]) + T(C[3:6]) + C[6:]
O = lambda k, s=1, r=0, **x: dict(k=k + "105", s=s, r=r, **x)
def ob(id, k, foot, H, rot=0, pivot=(0, 0), **o): ex = {q: o.pop(q) for q in ("zBias", "noCast", "libre", "op") if q in o}; return dict(ob2=dict(k=k + "105", **o), foot=r3(P3(foot)), H=round(H, 4), rot=round(rot, 2), pivot=list(pivot), somP=0, **dict(dict(id="o_" + id, zBias=.5, noCast=True), **ex))
# ================= MOMENTOS =================
T_RUN = tw(1, "alrededor") - .10; T_CIE = tw(1, "blindado", 0, True) - .10; T_LLA = tw(1, "llamó"); T_GRU = tw(1, "grúa")
T_V2 = ini(2) - .34; T_LLV = tw(2, "llaves") - .06; T_BOL = tw(2, "bolsillo"); T_DOS = tw(2, "dos") - .10
T_V3 = ini(3) - .36; T_PIS = tw(3, "pisa") + .10; T_NAR = tw(3, "ni") - .06; T_HAY = tw(3, "si"); T_MUL = tw(3, "multa") - .12
T_V4 = ini(4) - .30; T_PRE = tw(4, "pregunta"); T_BRO = tw(4, "el") - .16; T_MAN = tw(4, "levanta") - .05; T_DOB = ult(4) + .02
T_V5 = ini(5) - .42; T_TIR = tw(5, "lleva") + .02; T_OCH = tw(5, "ocho") - .10; T_GUA = tw(5, "y") - .10; T_REC = tw(5, "encuentran") + .05
T_V6 = ini(6) - .32; T_AQU = tw(6, "aquí") - .05; T_NOS = tw(6, "pues"); T_NOP = tw(6, "no")
T_V7 = ini(7) - .34; T_HEL = tw(7, "tres"); T_NAD = tw(7, "nadie") - .20; T_PRO = tw(7, "propio"); T_MAL = tw(7, "entre")
T_V8 = ini(8) - .46; T_TRE = tw(8, "tres") - .05; T_FAL = tw(8, "y") - .22; T_FOT = tw(8, "fotocopia")
T_V9 = ini(9) - .28; T_ENT = tw(9, "entra") - .10; T_FIJ = tw(9, "mira") - .04; T_PEG = tw(9, "pega"); T_BUS = tw(9, "busca"); T_ENF = tw(9, "en")
T_V10 = ini(10) - .40; T_TRA = tw(10, "trae"); T_FCP = tw(10, "fotocopia") + .06; T_SEL = tw(10, "ponen") - .04; T_PUM = tw(10, "sello") + .30; T_LLA2 = tw(10, "llaves"); T_ARR = tw(10, "arrancan")
T_V11 = ini(11) - .38; T_REU = tw(11, "un"); T_COC = tw(11, "coche"); T_NPR = tw(11, "nadie"); T_SOL = tw(11, "solo"); T_PAG = tw(11, "pagaba")
T_V12 = ini(12) - .36; T_COM = ini(12); T_PM = tw(12, "pagó"); T_MU2 = tw(12, "multa")
T_V13 = ini(13) - .34; T_APA = tw(13, "aparca"); T_CAF = tw(13, "café"); T_DO2 = tw(13, "dos") - .10
T_V14 = ini(14) - .36; T_SEN = tw(14, "señora"); T_MOJ = tw(14, "moja") - .10; T_BRC = tw(14, "brocha")
fr3 = lambda t: round(t * FPS) / FPS
PZ, RYZ = [23.4, 0, 3.7], .13; TZ_ = marco(PZ, RYZ)      # donde aparca torcido, delante del bar
# ================= LA RAYA (la misma curva que escenario105.js) =================
def _raya():
    RX, Z0, Z1, RR = 4.1, .16, 4.1, .34; P = []
    def arc(cx, cz, a0): [P.append([cx + RR * math.cos(a0 + i / 10 * pi / 2), cz + RR * math.sin(a0 + i / 10 * pi / 2)]) for i in range(1, 10)]
    def li(a, b): n = math.ceil(math.dist(a, b) / .05); [P.append([a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n]) for i in range(n + 1)]
    li([-RX, Z0 + .55], [-RX, Z0 + RR]); arc(-RX + RR, Z0 + RR, pi); li([-RX + RR, Z0], [RX - RR, Z0]); arc(RX - RR, Z0 + RR, -pi / 2); li([RX, Z0 + RR], [RX, Z1 - RR]); arc(RX - RR, Z1 - RR, 0); li([RX - RR, Z1], [-RX + RR, Z1]); arc(-RX + RR, Z1 - RR, pi / 2); li([-RX, Z1 - RR], [-RX, Z0 + .45])
    D = [0]; [D.append(D[-1] + math.dist(a, b)) for a, b in zip(P, P[1:])]; return P, D
_RP, _RD = _raya()
def rayaEn(u):
    d = max(0, min(1, u)) * _RD[-1]; i = 1
    while i < len(_RP) - 1 and _RD[i] < d: i += 1
    k = (d - _RD[i - 1]) / max(1e-6, _RD[i] - _RD[i - 1]); a, b = _RP[i - 1], _RP[i]; n = math.dist(a, b) or 1; return [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k], [(b[0] - a[0]) / n, (b[1] - a[1]) / n]
_b0 = bch("01", ob="brocha"); TIP0 = [_b0["foot"][0], _b0["foot"][-1]]; U0 = (12.59 + 3.76 - TIP0[0]) / 23.8; HB = _b0["H"]; RB = _b0["rot"]; F0P = bf("01", "pi"); DF0 = [F0P[0] - TIP0[0], F0P[1] - TIP0[1]]
# --- PINTAR (0 → T_CIE): S = metros recorridos por la punta de la brocha desde el fotograma 0. Horas pensadas con T_RUN = 1,18 y T_CIE = 2,82; aG las recoloca.
aG = lambda x: x * T_RUN / 1.18 if x < 1.18 else T_RUN + (x - 1.18) * (T_CIE - T_RUN) / 1.64
def kg(*K): L = [(aG(a), v) for a, v in K]; return lambda t: kl(t, L)
G_S = kg((0, 0), (.07, 0), (.17, -.13), (.22, -.09), (.44, 1.52), (.49, 1.64), (.54, 1.56), (.57, 1.57), (.66, 2.14), (.70, 2.20), (.79, 1.84), (.84, 1.92), (1.03, 3.55), (1.08, 3.70), (1.13, 3.60), (1.20, 3.64), (1.32, 4.15), (1.50, 5.15), (1.72, 6.45), (1.86, 7.156), (1.99, 7.69), (2.12, 8.25), (2.36, 9.15), (2.42, 9.25), (2.60, 9.22), (2.68, 9.24), (2.82, 10.84))
G_L = kg((0, 0), (.07, 0), (.13, .11), (.18, .11), (.22, 0), (.72, 0), (.78, .24), (.81, .22), (.845, 0), (1.10, 0), (1.14, .07), (1.18, 0), (3, 0))      # la punta en el aire
G_F = kg((0, .387), (.07, .30), (.15, -.10), (.22, 0), (.27, .70), (.42, 1), (.48, -.35), (.54, .25), (.58, .35), (.64, .85), (.70, -.20), (.78, 0), (.84, .10), (.89, .80), (1.02, 1), (1.08, -.35), (1.14, .20), (1.30, .90), (1.84, .95), (1.95, -.45), (2.06, .90), (2.36, .90), (2.44, 0), (2.67, 0), (2.73, .90), (2.81, 1), (2.87, -.30))
G_A = kg((0, 0), (.14, 0), (.21, 0), (.245, .95), (.32, .55), (.44, .60), (.49, .85), (.57, .45), (.66, .60), (.72, .2), (.80, 0), (.85, .95), (.92, .55), (1.03, .60), (1.08, .85), (1.14, .2), (1.24, .55), (1.86, .50), (1.95, .80), (2.10, .50), (2.36, .5), (2.42, 0), (2.68, 0), (2.71, 1), (2.82, .7))
G_R = kg((0, RB), (.07, 12), (.17, 20), (.22, 25), (.30, 27), (.44, 36), (.49, 24), (.54, 31), (.66, 36), (.70, 28), (.79, 24), (.84, 32), (.92, 27), (1.03, 38), (1.08, 24), (1.15, 34), (1.32, 38), (1.86, 36), (1.95, 12), (2.06, 34), (2.36, 36), (2.48, 132), (2.60, 158), (2.69, 44), (2.82, 46))      # inclinación del mango
G_O = kg((0, .58), (.06, .86), (.12, 1.22), (.20, 1.26), (.32, 1.02), (.44, 1.00), (.50, .82), (.57, .74), (.66, .86), (.70, .80), (.79, .76), (.84, .84), (1.03, 1.04), (1.08, .88), (1.18, .82), (1.32, .96), (1.86, .92), (1.99, 1.10), (2.14, 1.0), (2.34, .98), (2.46, .72), (2.60, .60), (2.69, .95), (2.82, 1.22))      # cuánto va él por detrás de la brocha
G_I = kg((0, .613), (1.75, .613), (2.2, .58), (2.35, .50), (2.50, -.40), (2.63, -.40), (2.71, .10), (2.82, .30))      # y cuánto se aparta de la raya hacia dentro
G_LE = kg((0, -5), (.05, 6), (.12, 17), (.20, 13), (.30, -24), (.44, -33), (.50, -12), (.57, -8), (.66, -26), (.70, -12), (.79, 17), (.84, 8), (.92, -26), (1.03, -35), (1.08, -12), (1.16, 6), (1.30, -31), (1.80, -33), (1.92, 17), (2.02, 12), (2.14, -17), (2.36, -18), (2.46, 4), (2.60, 9), (2.69, 6), (2.82, -8), (2.90, -6))
G_HX = kg((0, 0), (.17, 80), (.30, -50), (.44, -100), (.50, -20), (.66, -70), (.79, 80), (1.03, -110), (1.10, 10), (1.30, -60), (1.86, -40), (1.95, 60), (2.10, -60), (2.40, 0), (2.60, 60), (2.72, -60), (2.82, -100))
G_HY = kg((0, 330), (.17, 230), (.22, 300), (.44, 370), (.50, 290), (.57, 300), (.66, 350), (.70, 300), (.79, 200), (.84, 290), (1.03, 380), (1.08, 280), (1.16, 330), (1.30, 170), (1.86, 170), (1.95, 300), (2.10, 170), (2.36, 170), (2.48, 60), (2.60, 40), (2.69, 330), (2.82, 390))
_RT = [0.]
for _i in range(1, 400): _t = _i / 120; _RT.append(max(_RT[-1], (G_S(_t) - .16 * max(0, G_F(_t)) * (1 - ss(T_CIE - .10, T_CIE, _t))) if G_L(_t) < .03 and not aG(2.42) < _t < aG(2.68) else 0))
def RAYA(t):      # hasta dónde hay pintura: lo más lejos que han llegado las cerdas apoyadas
    if t <= 0: return U0 + .05 * max(-.4, t)
    if t >= T_CIE: return 1
    q = t * 120; i = int(q); return min(1, U0 + mix(_RT[i], _RT[i + 1], q - i) / 23.8)
VAN = dict(p=[0, 0, 1.75], ry=0)
AGA = dict(hip=[0, 330], L=[-150, 0], R=[150, 0], rotL=-10, rotR=10, kneeOut=.9)
def lmix(a, b, k): r = {}; [r.update({q: mix(a.get(q, 0 if q in ("rotL", "rotR", "kneeOut") else [0, 0]), b.get(q, 0 if q in ("rotL", "rotR", "kneeOut") else [0, 0]), k)}) for q in ("hip", "L", "R", "rotL", "rotR", "kneeOut")]; return {q: ([round(x, 1) for x in v] if isinstance(v, list) else round(v, 3)) for q, v in r.items()}
def brochon(s, id, who, foot, tip, rot, alto_H, K, legs, H=None, mov=0, **ex):      # con el puño rodeando el cuello de la brocha gigante, apretada contra el suelo
    E_ = alto_H / 1700; _, _, r, u, _, _ = ejes(CAM); sn, c = math.sin(rad(rot)) * 404 * E_, math.cos(rad(rot)) * 404 * E_; T = P3(tip); q = [T[0] + r[0] * sn, T[1] + c, T[2] + r[2] * sn]; v = [CAM[i] - q[i] for i in range(3)]; n = math.sqrt(sum(a * a for a in v)); g = [q[i] + v[i] / n * .22 for i in range(3)]
    K = dict(K); K["L"] = [(0, anca(q))]; c = pj(s, who, id, foot, K, legs=legs, libre=[q + [.10]], **ex); s.ch.append(ob("brocha_" + id, "brocha", tip, alto_H, rot, (0, 404), apoyo=1, zBias=1.1)); s.ch.append(ob("puno_" + id, "puno", g, (H or MD[who][0]) * .97, rot, zBias=.6, dir=-1)); return c
def salpica(s, t0, P, n=14, sd=1, v=(0, 2.6, .4), disp=1.6, esc=.5, vida=.8, k="gotaY"): vuelan(s, t0, P, v, n, sd, esc, disp, vida, 11, 0, k)
# ================= 1 · PINTÓ UNA RAYA =================
def _tpint():      # a qué hora se pinta cada trozo (cada 9 cm)
    L = []; j = 0
    for q in [k * .09 for k in range(1, 121)]:
        while j < len(_RT) - 1 and _RT[j] < q: j += 1
        if _RT[j] >= q: L.append((q, j / 120))
    return L
_TP = _tpint()
def pringa(s, t0, P, q, n, sd, v=4., up=1.7, ab=1.):      # goterones hacia donde va el golpe (q); al caer se aplastan y se quedan
    y0 = s.t - t0; m = 1 - ss(T_CIE + .06, T_LLA - .12, s.t)
    if y0 < 0 or m <= .02: return
    for j in range(n):
        y = y0 - .05 * H(j, sd + 9)
        if y < 0: continue
        w = v * (.25 + 1.0 * H(j, sd)); l = (H(j, sd + 1) - .5) * 2.6 * ab; l *= .4 if l < 0 else 1; vy = up * (.45 + .9 * H(j, sd + 2)); tc = vy / 5.5 + .02; u = min(y, tc); e = .13 + .30 * H(j, sd + 3) ** 2; p = [P[0] + (q[0] * w - q[1] * l) * u, P[1] + vy * u - 5.5 * u * u, P[2] + (q[1] * w + q[0] * l) * u]
        if y < tc: s.ob.append(dict(k="gotaF" if t0 > T_RUN + .02 or e < .27 else "gotaP", p=r3(p), r=[round(H(j, 1) * 6 + u * 9, 2), round(H(j, 2) * 6 + u * 6, 2), 0], s=round(e * min(1, .5 + y / .06) * m, 3)))
        else: s.ob.append(dict(k="pegote", p=r3([p[0], .008, p[2]]), r=[0, round(H(j, sd + 4) * 6, 2), 0], s=round(e * 1.7 * back(min(1, .4 + (y - tc) / .1), 2) * m, 3)))
def _fresca(t, s):      # rebaba a los lados, que nace gorda y se asienta, y brillos en la pintura recién puesta
    for j, (q, a) in enumerate(_TP):
        y = t - a
        if y < 0: break
        p, d = rayaEn(U0 + q / 23.8); an = -math.atan2(d[1], d[0]); sd = 1 if j % 2 else -1; h = H(j, 601); w = .155 + .035 * h; m_ = 1 - ss(T_CIE + .06, T_LLA - .12, t)
        if y < 1.0: s.ob.append(dict(k="pegote", p=r3([p[0] - d[1] * sd * w, .012, p[1] + d[0] * sd * w]), r=[0, round(an + .5 * (H(j, 602) - .5), 3), 0], s=round((.55 + .85 * h) * back(y / .10, 2.2) * (1 - ss(.55, 1.0, y)) * m_, 3)))
        if y < .62 and j % 3 == 0: s.ob.append(dict(k="lustre", p=r3([p[0] - d[1] * (.05 * (H(j, 603) - .3)), .043, p[1] + d[0] * (.05 * (H(j, 603) - .3))]), r=[0, round(an, 3), 0], s=round((.5 + .6 * h) * min(1, y / .06) * (1 - ss(.25, .62, y)) * m_, 3)))
def pintor(t, s):
    if t > T_V2 + .7: return
    f3 = bf("03", "pi")
    if t < T_CIE + .06:
        E_ = HB / 1700; S = G_S(t); en = lambda q: rayaEn(U0 + q / 23.8); g_, d = en(S); lf = G_L(t); rt = G_R(t); fl = G_F(t); ap_ = G_A(t); hu = 83 * ap_; _, _, r, _, _, _ = ejes(CAM)
        q_, dr_ = en(S - G_O(t)); iw = G_I(t); f = mix([en(0)[0][0] + DF0[0], en(0)[0][1] + DF0[1]], [q_[0] - dr_[1] * iw, q_[1] + dr_[0] * iw], ss(0, .09, t))
        sw = kl(t, [(aG(2.37), 0), (aG(2.47), 1), (aG(2.60), 1), (aG(2.685), 0)]); tip = [g_[0], lf, g_[1]]; pt_ = lambda T, y: [T[0] + r[0] * math.sin(rad(rt)) * (404 - y) * E_, T[1] + math.cos(rad(rt)) * (404 - y) * E_, T[2] + r[2] * math.sin(rad(rt)) * (404 - y) * E_]      # un punto del mango (y del dibujo)
        if sw > 0: o_ = pt_([0, 0, 0], 0); Q = [f[0] - r[0] * .66, 1.80, f[1] - r[2] * .66]; tip = [mix(tip[k], Q[k] - o_[k], sw) for k in range(3)]      # el último: la levanta por encima de la cabeza
        en_aire = lf > .03 or sw > .02; q1 = pt_(tip, hu); q2 = pt_(tip, hu - 158)
        # los pies: clavados en el suelo mientras empuja; dan un paso largo en cada brochazo
        PL = kg((0, -.36), (.24, -.36), (.36, .92), (.56, .92), (.64, 1.55), (.82, 1.55), (.94, 2.95), (3, 2.95)); PR = kg((0, -.80), (.36, -.80), (.50, .30), (.60, .30), (.72, 1.02), (.95, 1.02), (1.08, 2.42), (3, 2.42)); R_ = S - G_O(t); al = lambda P: min(150, 26 * abs(P(t + .02) - P(t - .02)) / .04)
        lg = dict(hip=[round(G_HX(t), 1), round(G_HY(t), 1)], L=[round(-(PL(t) - R_) * 1090 + 90, 1), round(-al(PL), 1)], R=[round(-(PR(t) - R_) * 1090 - 90, 1), round(-al(PR), 1)], rotL=-10, rotR=10, kneeOut=.9)
        k = ss(aG(1.12), aG(1.24), t) * (1 - ss(aG(2.36), aG(2.48), t)); pa = S * 1.5; lr, w, b, _ = anda("pi", pa, 6, -1, 250, 230); lr["hip"] = lg["hip"]; fin = dict(lg, L=[-190, 0], R=[210, 0]); lg = lmix(lg if t < aG(1.6) else fin, lr, k)
        dz = ss(aG(1.86), aG(1.92), t) * (1 - ss(aG(2.0), aG(2.08), t)); lg = lmix(lg, dict(hip=lg["hip"], L=[-330, 0], R=[120, -40], rotL=-10, rotR=10, kneeOut=.8), dz)      # derrape: las piernas por delante
        if t < .02: lg = AGA
        K = dict(rap=2.6, cu0=9, c=[(0, "k_chulo"), (aG(.08), "k_pillo"), (aG(.22), "k_esfuerzo"), (aG(.48), "k_pillo"), (aG(.60), "k_esfuerzo"), (aG(.72), "k_pillo"), (aG(.86), "k_rabia"), (aG(1.08), "k_carcajada"), (aG(1.22), "k_esfuerzo"), (aG(1.86), "k_susto"), (aG(2.02), "k_esfuerzo"), (aG(2.42), "k_carcajada"), (aG(2.66), "k_rabia")],
            L=[(0, anca(q1))], R=[(0, (.34, .62)), (.07, anca(q2))], le=[(0, G_LE(t))], lk=[(0, (-.5, -.5)), (aG(.2), (-.8, -.7)), (aG(1.2), (-.9, -.3)), (aG(1.86), (.2, .3)), (aG(2.0), (-.9, -.3)), (aG(2.44), (-.7, -.8))], ti=[(0, 0), (.05, -.30 * G_LE(t))], be=[(0, 0), (.05, G_LE(t) * 1.2)], imp=[(aG(.23), -.10), (aG(.47), .07), (aG(.85), -.12), (aG(1.05), .08), (aG(1.18), -.06), (aG(1.90), -.08), (aG(2.69), -.14)])
        c = pj(s, "pi", "pi1", f, K, legs=lg, libre=[q1 + [.10]] + ([q2 + [.12]] if t > .02 else [])); vc = lambda q, m: (lambda v: [q[i] + v[i] / math.sqrt(sum(a * a for a in v)) * m for i in range(3)])([CAM[i] - q[i] for i in range(3)])
        zf = 1.1 * (t > aG(1.99))
        if t < .02: o_ = dict(apoyo=1)
        elif en_aire: o_ = dict(fl=round(fl, 3), goteo=1)
        else: o_ = dict(apoyo=1, fl=round(fl, 3), apl=round(ap_, 3), gr=round(rt * ss(0, .1, t), 2), mr=round((rt - RB) * ss(0, .1, t) + RB * ss(0, .1, t), 2), mk=round(kl(t, [(0, 1), (aG(.10), .55), (aG(.30), .62), (aG(.49), .95), (aG(.66), .6), (aG(.70), .85), (aG(.90), .62), (aG(1.08), 1), (aG(1.3), .6), (aG(1.92), 1), (aG(2.1), .6), (aG(2.82), 1.05)]), 3))
        s.ch.append(ob("brocha_pi1", "brocha", tip, HB, rt, (0, 404), zBias=1.1 + zf, **o_)); s.ch.append(ob("puno_pi1", "puno", vc(q1, .22), MD["pi"][0] * .97, rt, zBias=.6 if t < .02 else 1.3 + zf, dir=-1))
        if t > .06: s.ch.append(ob("puno2_pi1", "puno", vc(q2, .23), MD["pi"][0] * .97, rt, zBias=1.3 + zf, dir=-1))
        if k > .05: hp = [f[0] - r[0] * .02, 0, f[1] - r[2] * .02]; s.ch.append(ob("molino", "molino", vc([hp[0], .52, hp[2]], -.05), 1.56 * min(1, k * 1.2), 0, (0, 0), a=round(-pa * 210 % 360, 1), zBias=.35))
        # la pintura: goterones hacia donde va el golpe, rebaba a los lados y brillo de recién puesta
        for a, n_, v_, up, sp in ((.225, 16, 1.2, 3.0, 3.2), (.29, 9, 4.2, 1.7, 1.2), (.34, 9, 5.0, 1.6, 1.2), (.40, 9, 5.0, 1.5, 1.2), (.46, 14, 4.6, 2.2, 1.6), (.61, 8, 3.6, 1.6, 1.2), (.66, 10, 3.4, 2.0, 1.4), (.845, 18, 1.4, 3.2, 3.4), (.90, 9, 4.6, 1.7, 1.2), (.96, 9, 5.2, 1.6, 1.2), (1.03, 16, 4.8, 2.4, 1.7), (1.90, 16, 2.0, 2.2, 2.0), (1.95, 18, -1.5, 2.4, 2.4), (2.69, 24, .8, 3.6, 3.8), (2.74, 12, 4.4, 2.0, 1.4), (2.80, 14, 4.4, 2.4, 1.8)):
            a = aG(a); p, q = en(G_S(a)); q = q if v_ > -1 else (-.9, .45); pringa(s, a, [p[0], .08, p[1]], q, n_, 20 + int(a * 100), abs(v_) * (1.7 if a < T_RUN else 1) if v_ > -1 else 3.8, up, sp / 1.3)
        for j in range(15): a = aG(1.22 + j * .076 + (.12 if j > 8 else 0)); p, q = en(G_S(a)); (pringa(s, a, [p[0], .08, p[1]], q, 7, 220 + j, 4.6, 2.0, 1.3), polvo(s, a, [p[0] - q[0] * 1.1, .05, p[1] - q[1] * 1.1 - .3 * abs(q[0])], .30, 3, 260 + j, .4)) if t >= a and a < aG(2.36) else 0
        for a in (.455, 1.04): polvo(s, aG(a), [f[0] - .35, .04, f[1] + .15], .35, 6, 90 + int(a * 10), .45)
        for j in range(4): a = aG(1.88 + .035 * j); p, q = en(G_S(a) - .9); polvo(s, a, [p[0] - .1, .05, p[1] - .2], .55, 6, 95 + j, .55)
        for a, x, y in ((.225, 3, 9), (.47, 7, 3), (.845, 4, 11), (1.05, 9, 4), (1.92, 7, 6), (2.69, 5, 16)): sacude(s, aG(a), x, y, .28)
    if t < T_CIE + .9: _fresca(t, s)
    if t >= T_CIE + .06:      # media vuelta y al teléfono
        pc = rayaEn(1)[0]; A = [pc[0] - .1, pc[1] - .5]; K = [(T_CIE + .06, -3.82, 1.84), (T_CIE + .15, -4.28, 2.05), (T_CIE + .24, -4.68, 2.72), (T_CIE + .33, -4.35, 3.60), (T_LLA - .06, *f3), (T_V2 + .7, *f3)]; f, dd, v, vx = camino(t, K); lg, w, b, k = anda("pi", dd, v, vx, 200, 170); par = T_LLA - .10; L, R = bra(w, .30, .84, .16); q = t > par
        tr = .05 * math.sin((t - T_LLA) * 17) * visto(t, T_LLA + .3, T_GRU + .35)
        c = pj(s, "pi", "pi2", f, dict(c=[(0, "k_esfuerzo"), (T_LLA - .06, "k_chulo"), (T_LLA + .42, "k_guinio"), (T_GRU + .30, "k_pillo")], L=[(0, L), (par, (-.50, 1.02)), (T_LLA + .22, (-.56, .90)), (T_GRU, (-.42, 1.20)), (T_GRU + .28, (-.50, .98))], R=[(0, R), (par - .06, (.43, 1.56)), (T_LLA + .22, (.42, 1.52)), (T_GRU - .02, (.44, 1.58)), (T_GRU + .30, (.42, 1.53))],
            le=[(0, -7), (T_CIE + .10, 10), (par, -9), (T_LLA + .1, 4), (T_GRU, -4)], lk=[(0, (.8, 0)), (T_LLA, (.4, .2)), (T_LLA + .42, (-.1, 0)), (T_GRU, (.7, .1)), (T_GRU + .35, (0, 0))], ti=[(0, -6), (T_LLA - .06, 9), (T_LLA + .45, 5), (T_GRU, 11)], be=[(0, 30), (par, -34), (T_LLA + .1, 12), (T_GRU, -14)], b=[(T_LLA + .05, T_GRU + .25)], imp=[(T_LLA - .06, -.07), (T_GRU, .04)]), legs=lg if k > .08 else None, oL=O("brocha", .95, 10 + 14 * tr * 10, goteo=1), oR=O("tel", .74, -14) if t > par - .22 else None)
        for j in range(6):
            a = T_LLA + .1 + j * .42; h = c["foot"]; salpica(s, a, [h[0] - .46, .75, h[1] + .10], 2, 60 + j, (0, .1, .1), .2, .5, .7) if t >= a else 0
        polvo(s, T_LLA - .16, [f3[0], .05, f3[1] + .1], .5, 6, 7, .5); salpica(s, T_CIE, [pc[0], .05, pc[1]], 18, 9, (-.6, 3.0, .3), 2.2, .6, .8); sacude(s, T_CIE, 5, 9, .3)
# ---------- los de la calle: miran, se asoman, se apartan ----------
def corro(t, s):
    if t < T_V2 + .3:
        fs = bf("01", "se"); g = T_RUN + .5
        pj(s, "se", "seA", fs, dict(c=[(0, "k_sospecha"), (.9, "k_duda"), (g, "k_sorpresa"), (T_CIE, "k_sospecha")], L=(-.1, .95), R=[(0, (.3, .72)), (.6, (.26, 1.24)), (1.3, (.3, .72)), (g, (.36, 1.2)), (T_CIE, (.3, .76))], lk=[(0, (-.8, -.2)), (.6, (-.3, .1)), (1.1, (-.8, -.3)), (g, (.8, -.3)), (g + .6, (-.9, -.2))], ti=[(0, 0), (.6, -7), (1.1, 6), (g, -6), (g + .6, 8)], le=[(0, 0), (.6, -4), (1.1, 5), (g, -8), (g + .6, 6)]), oL=O("bolso", .72))
        c = B["02"]["chars"]
        for w, i, K in (("no", 1, dict(c=[(0, "k_preocupado"), (g + .2, "k_susto")], R=[(0, (.15, .98)), (g + .2, (.36, 1.4))], lk=[(0, (-.7, -.3)), (g + .4, (-.2, -.5))], le=[(0, 3), (g + .2, -10)])), ("mo", 2, dict(c=[(0, "k_duda"), (T_RUN + .1, "k_sorpresa"), (T_RUN + .55, "k_carcajada")], lk=[(0, (-.7, -.6)), (T_RUN + .4, (.5, -.4)), (T_RUN + .9, (-.8, -.3))], le=[(0, 0), (T_RUN + .15, -14), (T_RUN + .6, 5)], L=[(0, (-.3, .76)), (T_RUN + .15, (-.6, 1.5)), (T_RUN + .7, (-.3, .9))], R=[(0, (.3, .76)), (T_RUN + .15, (.6, 1.5)), (T_RUN + .7, (.3, .9))]))):
            if bch("02", w) and t > .7: pj(s, w, w + "A", bf("02", w) if w == "no" else [-8.0, -1.7], K, oR=O("ramo", .7) if w == "no" else None)
for _f in ("c", "d", "b"): exec(open(os.path.join(AQUI, "escenas105%s.py" % _f)).read())      # c = frases 2-6 · d = 7-14 · b = cámara y fotograma
