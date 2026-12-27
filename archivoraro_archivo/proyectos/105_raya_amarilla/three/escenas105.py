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
def RAYA(t): return kl(t, [(-.4, U0 - .02), (0, U0), (.26, U0 + .036), (.44, U0 + .040), (.72, U0 + .072), (T_RUN - .16, U0 + .078), (T_RUN, U0 + .086), (T_RUN + .30, U0 + .13), (T_CIE - .10, .985), (T_CIE, 1)])
VAN = dict(p=[0, 0, 1.75], ry=0)
AGA = dict(hip=[0, 330], L=[-150, 0], R=[150, 0], rotL=-10, rotR=10, kneeOut=.9)
def lmix(a, b, k): r = {}; [r.update({q: mix(a.get(q, 0 if q in ("rotL", "rotR", "kneeOut") else [0, 0]), b.get(q, 0 if q in ("rotL", "rotR", "kneeOut") else [0, 0]), k)}) for q in ("hip", "L", "R", "rotL", "rotR", "kneeOut")]; return {q: ([round(x, 1) for x in v] if isinstance(v, list) else round(v, 3)) for q, v in r.items()}
def brochon(s, id, who, foot, tip, rot, alto_H, K, legs, H=None, mov=0, **ex):      # con el puño rodeando el cuello de la brocha gigante, apretada contra el suelo
    E_ = alto_H / 1700; _, _, r, u, _, _ = ejes(CAM); sn, c = math.sin(rad(rot)) * 404 * E_, math.cos(rad(rot)) * 404 * E_; T = P3(tip); q = [T[0] + r[0] * sn, T[1] + c, T[2] + r[2] * sn]; v = [CAM[i] - q[i] for i in range(3)]; n = math.sqrt(sum(a * a for a in v)); g = [q[i] + v[i] / n * .22 for i in range(3)]
    K = dict(K); K["L"] = [(0, anca(q))]; c = pj(s, who, id, foot, K, legs=legs, libre=[q + [.10]], **ex); s.ch.append(ob("brocha_" + id, "brocha", tip, alto_H, rot, (0, 404), apoyo=1, zBias=1.1)); s.ch.append(ob("puno_" + id, "puno", g, (H or MD[who][0]) * .97, rot, zBias=.6, dir=-1)); return c
def salpica(s, t0, P, n=14, sd=1, v=(0, 2.6, .4), disp=1.6, esc=.5, vida=.8, k="gotaY"): vuelan(s, t0, P, v, n, sd, esc, disp, vida, 11, 0, k)
# ================= 1 · PINTÓ UNA RAYA =================
def pintor(t, s):
    if t > T_V2 + .7: return
    u = RAYA(t); tip, d = rayaEn(u); f3 = bf("03", "pi")
    if t < T_CIE + .06:
        k = ss(T_RUN - .10, T_RUN + .22, t); at = [tip[0] - d[0] * .62 - d[1] * .10, tip[1] - d[1] * .62 + d[0] * .10]; f = mix([tip[0] + DF0[0], tip[1] + DF0[1]], at, k); w1 = [(a, *mix([rayaEn(RAYA(a))[0][0] + DF0[0], rayaEn(RAYA(a))[0][1] + DF0[1]], rayaEn(RAYA(a))[0], 1)) for a in (0,)]
        dist = (u - U0) * 23.8; v = (RAYA(t + .03) - u) * 23.8 / .03; lg, w, b, _ = anda("pi", dist * .62, max(.5, v), 1 if d[0] >= 0 else -1, 190, 190); lg = lmix(AGA, lg, k); tir = ss(0, .3, t) * (1 - ss(.5, .7, t))
        esq = [T_RUN + .30 + j * (T_CIE - .4 - T_RUN) / 2 for j in range(3)]
        brochon(s, "pi1", "pi", f, tip, RB + 4 * math.sin(t * 9) * (1 - k) + 16 * k * (1 if d[0] <= 0 else -1), HB, dict(c=[(0, "k_chulo"), (T_RUN - .38, "k_pillo"), (T_RUN, "k_esfuerzo"), (T_CIE - .25, "k_carcajada")], R=[(0, (.34, .62)), (.42, (.30, .74)), (.80, (.42, .58)), (T_RUN - .2, (.46, 1.06)), (T_RUN + .15, (.40, .92))],
            le=[(0, -5), (.35, -10), (.75, -3), (T_RUN - .22, 8), (T_RUN, -16)], lk=[(0, (-.5, -.5)), (.42, (.1, .1)), (.80, (-.6, -.5)), (T_RUN - .3, (-.8, .3)), (T_RUN + .1, (-.7, 0))], ti=[(0, 0), (.42, -6), (.8, 4), (T_RUN - .3, -8), (T_RUN, 6)], be=[(0, 0), (.4, -20), (.8, 14), (T_RUN, -40)], imp=[(.42, .04), (T_RUN, -.08)]), lg)
        for j in range(12):      # goterones que salen despedidos de la brocha mientras corre
            a = T_RUN + j * (T_CIE - T_RUN) / 12
            if t >= a: p, q = rayaEn(RAYA(a)); salpica(s, a, [p[0], .06, p[1]], 5, 20 + j, (-q[0] * 1.8, 2.3, -q[1] * 1.8), 1.8, .55, .6)
        salpica(s, .02, [TIP0[0], .05, TIP0[1]], 8, 3, (-1.0, 1.7, .5), 1.4, .42, .6); salpica(s, .55, [tip[0], .05, tip[1]], 6, 4, (-.8, 1.4, .4), 1.2, .4, .5)
    else:      # brochazo final, media vuelta y al teléfono
        pc = rayaEn(1)[0]; A = [pc[0] - .1, pc[1] - .5]; K = [(T_CIE + .06, *A), (T_CIE + .11, A[0] - .30, A[1] + .25), (T_CIE + .23, -4.95, 1.75), (T_CIE + .33, -4.45, 3.35), (T_LLA - .06, *f3), (T_V2 + .7, *f3)]; f, dd, v, vx = camino(t, K); lg, w, b, k = anda("pi", dd, v, vx, 200, 170); par = T_LLA - .10; L, R = bra(w, .30, .84, .16); q = t > par
        tr = .05 * math.sin((t - T_LLA) * 17) * visto(t, T_LLA + .3, T_GRU + .35)
        c = pj(s, "pi", "pi2", f, dict(c=[(0, "k_esfuerzo"), (T_LLA - .06, "k_chulo"), (T_LLA + .42, "k_guinio"), (T_GRU + .30, "k_pillo")], L=[(0, L), (par, (-.50, 1.02)), (T_LLA + .22, (-.56, .90)), (T_GRU, (-.42, 1.20)), (T_GRU + .28, (-.50, .98))], R=[(0, R), (par - .06, (.43, 1.56)), (T_LLA + .22, (.42, 1.52)), (T_GRU - .02, (.44, 1.58)), (T_GRU + .30, (.42, 1.53))],
            le=[(0, 10), (par, -9), (T_LLA + .1, 4), (T_GRU, -4)], lk=[(0, (.8, 0)), (T_LLA, (.4, .2)), (T_LLA + .42, (-.1, 0)), (T_GRU, (.7, .1)), (T_GRU + .35, (0, 0))], ti=[(0, -6), (T_LLA - .06, 9), (T_LLA + .45, 5), (T_GRU, 11)], be=[(0, 30), (par, -34), (T_LLA + .1, 12), (T_GRU, -14)], b=[(T_LLA + .05, T_GRU + .25)], imp=[(T_LLA - .06, -.07), (T_GRU, .04)]), legs=lg if k > .08 else None, oL=O("brocha", .95, 10 + 14 * tr * 10, goteo=1), oR=O("tel", .74, -14) if t > par - .22 else None)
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
            if bch("02", w) and t > .7: pj(s, w, w + "A", bf("02", w) if w == "no" else [-.70, 5.0], K, oR=O("ramo", .7) if w == "no" else None)
for _f in ("c", "d", "b"): exec(open(os.path.join(AQUI, "escenas105%s.py" % _f)).read())      # c = frases 2-6 · d = 7-14 · b = cámara y fotograma
