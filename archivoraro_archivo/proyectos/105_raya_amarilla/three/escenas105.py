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
T_V10 = ini(10) - .40; T_TRA = tw(10, "trae"); T_FCP = tw(10, "fotocopia") + .06; T_SEL = tw(10, "ponen") - .04; T_PUM = tw(10, "sello") + .16; T_LLA2 = tw(10, "llaves"); T_ARR = tw(10, "arrancan")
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
# --- PINTAR (0 → T_CIE), con calma: UN brochazo con peso (0–1,1), sigue la raya andando (1,1–2,5) y la cierra con un toque (2,7). Lo demás del rectángulo ya está pintado al empezar.
# S = metros que lleva la punta de la brocha desde el fotograma 0. Horas pensadas con T_RUN = 1,18 y T_CIE = 2,82; aG las recoloca.
aG = lambda x: x * T_RUN / 1.18 if x < 1.18 else T_RUN + (x - 1.18) * (T_CIE - T_RUN) / 1.64 if x < 2.82 else T_CIE + x - 2.82
def kg(*K): L = [(aG(a), v) for a, v in K]; return lambda t: kl(t, L)
S_FIN = 3.46; UB = U0 + (S_FIN - .02) / 23.8      # donde se junta con lo que ya estaba pintado
G_S = kg((0, 0), (.08, 0), (.26, -.10), (.34, -.04), (.90, 1.22), (1.06, 1.33), (1.20, 1.44), (2.42, 3.06), (2.60, 3.16), (2.68, 3.18), (2.86, S_FIN), (9, S_FIN))
G_L = kg((0, 0), (2.46, 0), (2.57, .13), (2.62, .13), (2.70, 0), (9, 0))      # la punta en el aire
G_F = kg((0, .387), (.12, .20), (.26, -.30), (.42, .60), (.80, 1), (.98, -.25), (1.10, .25), (1.35, .75), (2.40, .75), (2.50, -.10), (2.66, 0), (2.76, .80), (2.90, .05), (3.05, .30), (9, .30))
G_A = kg((0, 0), (.14, .20), (.27, .85), (.45, .60), (.80, .55), (.98, .80), (1.15, .50), (2.42, .50), (2.50, 0), (2.68, 0), (2.74, .90), (2.92, .45), (9, .45))
G_R = kg((0, RB), (.12, 14), (.27, 21), (.50, 26), (.84, 35), (1.02, 25), (1.30, 31), (2.42, 30), (2.62, 24), (2.78, 31), (3.05, 14), (9, 14))      # inclinación del mango
G_P = kg((0, -.58), (.05, -.585), (.30, -.69), (.96, .20), (1.20, .50), (2.42, 2.24), (2.86, 2.66), (3.10, 2.72), (9, 2.72))      # por dónde van sus pies (misma cuenta que S)
G_LE = kg((0, -5), (.10, -1), (.27, 7), (.42, -8), (.74, -29), (1.02, -11), (1.25, -13), (2.40, -12), (2.60, -4), (2.76, -15), (3.00, -1), (9, -1))
G_HX = kg((0, 0), (.27, 45), (.70, -90), (1.02, -20), (1.3, -30), (2.4, -30), (2.62, 0), (2.78, -50), (3.02, 0), (9, 0))
G_HY = kg((0, 330), (.27, 230), (.66, 370), (1.02, 250), (1.32, 110), (2.40, 110), (2.62, 70), (2.76, 210), (3.02, 24), (9, 24))
_RT = [0.]
for _i in range(1, 420): _t = _i / 120; _RT.append(max(_RT[-1], (G_S(_t) - .16 * max(0, G_F(_t)) * (1 - ss(aG(2.70), aG(2.86), _t))) if G_L(_t) < .03 else 0))
def RAYA(t):      # hasta dónde hay pintura fresca: lo más lejos que han llegado las cerdas apoyadas
    if t <= 0: return U0 + .05 * max(-.4, t)
    q = min(417, t * 120); i = int(q); return min(1, U0 + mix(_RT[i], _RT[i + 1], q - i) / 23.8)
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
    y0 = s.t - t0; m = 1 - ss(T_V2 + .2, T_V2 + .6, s.t)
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
        p, d = rayaEn(U0 + q / 23.8); an = -math.atan2(d[1], d[0]); sd = 1 if j % 2 else -1; h = H(j, 601); w = .155 + .035 * h; m_ = 1
        if y < 1.0: s.ob.append(dict(k="pegote", p=r3([p[0] - d[1] * sd * w, .012, p[1] + d[0] * sd * w]), r=[0, round(an + .5 * (H(j, 602) - .5), 3), 0], s=round((.55 + .85 * h) * back(y / .10, 2.2) * (1 - ss(.55, 1.0, y)) * m_, 3)))
        if y < .62 and j % 3 == 0: s.ob.append(dict(k="lustre", p=r3([p[0] - d[1] * (.05 * (H(j, 603) - .3)), .043, p[1] + d[0] * (.05 * (H(j, 603) - .3))]), r=[0, round(an, 3), 0], s=round((.5 + .6 * h) * min(1, y / .06) * (1 - ss(.25, .62, y)) * m_, 3)))
def pintor(t, s):      # tranquilo y tan a gusto: carga, empuja, pasea la brocha, cierra, sonríe y llama
    if t > T_V2 + .7: return
    E_ = HB / 1700; S = G_S(t); en = lambda q: rayaEn(U0 + q / 23.8); g_, d = en(S); lf = G_L(t); rt = G_R(t); fl = G_F(t); ap_ = G_A(t); hu = 83 * ap_; _, _, r, _, _, _ = ejes(CAM)
    R_ = G_P(t); f = [en(0)[0][0] - R_, en(0)[0][1] + DF0[1] + .24 * ss(aG(1.1), aG(2.5), t)]; tip = [g_[0], lf, g_[1]]; pt_ = lambda T, y: [T[0] + r[0] * math.sin(rad(rt)) * (404 - y) * E_, T[1] + math.cos(rad(rt)) * (404 - y) * E_, T[2] + r[2] * math.sin(rad(rt)) * (404 - y) * E_]      # un punto del mango (y del dibujo)
    if t < .001: f[0] = en(0)[0][0] + DF0[0]
    en_aire = lf > .03; q1 = pt_(tip, hu); q2 = pt_(tip, hu - 158)
    # los pies: clavados mientras empuja (un paso con cada uno); luego anda sin resbalar
    PL = kg((0, -.36), (.32, -.36), (.62, .62), (3, .62)); PR = kg((0, -.80), (.62, -.80), (.94, .04), (3, .04)); al = lambda P: min(120, 30 * abs(P(t + .02) - P(t - .02)) / .04); hip = [round(G_HX(t), 1), round(G_HY(t), 1)]
    lg = dict(hip=hip, L=[round(-(PL(t) - R_) * 1090 + 90, 1), round(-al(PL), 1)], R=[round(-(PR(t) - R_) * 1090 - 90, 1), round(-al(PR), 1)], rotL=-10, rotR=10, kneeOut=.9)
    fin = dict(hip=hip, L=[-105 - 45 * ss(aG(2.62), aG(2.74), t) * (1 - ss(aG(2.86), aG(3.05), t)), 0], R=[105 + 45 * ss(aG(2.62), aG(2.74), t) * (1 - ss(aG(2.86), aG(3.05), t)), 0], rotL=-10, rotR=10, kneeOut=.5 - .2 * ss(aG(2.86), aG(3.05), t))
    k = ss(aG(1.02), aG(1.22), t) * (1 - ss(aG(2.42), aG(2.64), t)); lr, w, b, _ = anda("pi", R_ + .2, 6, -1, 235, 105, .5); lr["hip"] = [hip[0], round(hip[1] + lr["hip"][1], 1)]; lg = lmix(lg if t < aG(1.8) else fin, lr, k)
    if t < .02: lg = AGA
    par = T_LLA - .10; bol = aG(2.92); sul = t > bol; tr = .05 * math.sin((t - T_LLA) * 17) * visto(t, T_LLA + .3, T_GRU + .35)
    K = dict(rap=1.5, cu0=9, c=[(0, "k_chulo"), (aG(1.0), "k_pillo"), (T_LLA - .06, "k_chulo"), (T_LLA + .42, "k_guinio"), (T_GRU + .30, "k_pillo")],
        L=[(0, anca(q1))], R=[(0, (.34, .62)), (.07, anca(q2)), (bol, (.30, .74)), (par - .08, (.43, 1.56)), (T_LLA + .22, (.42, 1.52)), (T_GRU - .02, (.44, 1.58)), (T_GRU + .30, (.42, 1.53))],
        le=[(0, G_LE(t) + 2.2 * w * k), (T_LLA - .10, -5), (T_LLA + .1, 4), (T_GRU, -4)], lk=[(0, (-.5, -.5)), (aG(.3), (-.7, -.6)), (aG(1.3), (-.2, -.1)), (aG(1.75), (-.7, -.5)), (aG(2.90), (.1, .1)), (T_LLA + .1, (.4, .2)), (T_LLA + .42, (-.1, 0)), (T_GRU, (.7, .1)), (T_GRU + .35, (0, 0))],
        ti=[(0, 0), (.05, -.30 * G_LE(t) + 3 * w * k), (T_LLA - .06, 9), (T_LLA + .45, 5), (T_GRU, 11)], be=[(0, 0), (.05, G_LE(t) * 1.2), (T_LLA - .1, -20), (T_LLA + .1, 12), (T_GRU, -14)], b=[(T_LLA + .05, T_GRU + .25)], imp=[(aG(.27), -.05), (aG(.97), .04), (aG(2.72), -.05), (T_LLA - .06, -.05), (T_GRU, .04)])
    c = pj(s, "pi", "pi1", f, K, legs=lg, libre=[q1 + [.10]] + ([q2 + [.12]] if .02 < t < bol else []), oR=O("tel", .74, -14) if t > bol + .12 else None); vc = lambda q, m: (lambda v: [q[i] + v[i] / math.sqrt(sum(a * a for a in v)) * m for i in range(3)])([CAM[i] - q[i] for i in range(3)])
    if t < .02: o_ = dict(apoyo=1)
    elif en_aire: o_ = dict(fl=round(fl, 3), goteo=1)
    else: o_ = dict(apoyo=1, fl=round(fl, 3), apl=round(ap_, 3), gr=round(rt * ss(0, .1, t), 2), mr=round(rt * ss(0, .1, t), 2), mk=round(kl(t, [(0, 1), (aG(.20), .62), (aG(.60), .66), (aG(.98), .95), (aG(1.3), .62), (aG(2.4), .62), (aG(2.8), .95), (aG(3.1), .8)]), 3))
    s.ch.append(ob("brocha_pi1", "brocha", tip, HB, rt, (0, 404), zBias=1.1, **o_)); s.ch.append(ob("puno_pi1", "puno", vc(q1, .22), MD["pi"][0] * .97, rt, zBias=.6 if t < .02 else 1.3, dir=-1))
    if .06 < t <= bol: s.ch.append(ob("puno2_pi1", "puno", vc(q2, .23), MD["pi"][0] * .97, rt, zBias=1.3, dir=-1))
    # la pintura: goterones hacia donde va el golpe, rebaba a los lados y brillo de recién puesta
    for a, n_, v_, up, sp in ((.27, 9, 1.2, 1.8, 1.8), (.45, 5, 2.8, 1.3, .9), (.60, 6, 3.4, 1.3, .9), (.75, 6, 3.4, 1.3, .9), (.92, 11, 3.2, 1.7, 1.3), (1.45, 4, 2.2, 1.1, .8), (1.75, 4, 2.2, 1.1, .8), (2.05, 4, 2.2, 1.1, .8), (2.35, 4, 2.2, 1.1, .8), (2.71, 12, 1.5, 2.2, 2.2)):
        a = aG(a); p, q = en(G_S(a)); pringa(s, a, [p[0], .06, p[1]], q, n_, 20 + int(a * 100), v_, up, sp / 1.3)
    polvo(s, aG(.95), [f[0] - .30, .04, f[1] + .15], .28, 5, 99, .5); sacude(s, aG(.27), 2, 4, .25); sacude(s, aG(2.71), 2, 6, .25)
    _fresca(t, s)
# ---------- los de la calle: miran, se asoman, se apartan ----------
def corro(t, s):
    if t < T_V2 + .3:
        fs = bf("01", "se"); g = T_RUN + .5
        pj(s, "se", "seA", fs, dict(c=[(0, "k_sospecha"), (.9, "k_duda"), (g, "k_sorpresa"), (T_CIE, "k_sospecha")], L=(-.1, .95), R=[(0, (.3, .72)), (.6, (.26, 1.24)), (1.3, (.3, .72)), (g, (.36, 1.2)), (T_CIE, (.3, .76))], lk=[(0, (-.8, -.2)), (.6, (-.3, .1)), (1.1, (-.8, -.3)), (g, (.8, -.3)), (g + .6, (-.9, -.2))], ti=[(0, 0), (.6, -7), (1.1, 6), (g, -6), (g + .6, 8)], le=[(0, 0), (.6, -4), (1.1, 5), (g, -8), (g + .6, 6)]), oL=O("bolso", .72))
for _f in ("c", "d", "b"): exec(open(os.path.join(AQUI, "escenas105%s.py" % _f)).read())      # c = frases 2-6 · d = 7-14 · b = cámara y fotograma
