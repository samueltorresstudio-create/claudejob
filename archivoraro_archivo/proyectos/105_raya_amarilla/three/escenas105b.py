# ================= MUNDO, CÁMARA Y FOTOGRAMA =================
_DIR = [[0, [-.25, .62, -.62]], [4.7, [-.3, .62, -.60]], [5.7, [.62, .34, .50]], [6.8, [.62, .42, .55]], [10, [.40, .74, .55]], [16, [-.48, .56, .62]], [19, [-.72, .36, .50]], [20.5, [-.5, .5, .2]], [21.8, [-.25, .62, -.62]], [24, [-.25, .62, -.62]]]
def _tab(T, h): h %= 24; i = max(j for j in range(len(T) - 1) if T[j][0] <= h); k = ss(T[i][0], T[i + 1][0], h); return mix(T[i][1], T[i + 1][1], k)
def nor3(v): n = math.sqrt(sum(x * x for x in v)); return [x / n for x in v]
OFIC = ("13", "14", "15", "17", "20b"); OFL = dict(luzD=nor3([-.90, .50, .06]), hemiI=.78, solI=2.05, haz=.15)      # el sol entra por la ventana del patio y cruza la cola
def luz_de(n):
    s = B["01" if n in ("21", "22") else n]; q = s if (n not in OFIC or "luzD" in s) else dict(B["13"], hora=s["hora"]); h = s["hora"]; dia = ss(5.5, 8, h) * (1 - ss(18, 20.5, h)); return dict(dict(hora=h, luzD=nor3(q.get("luzD") or _tab(_DIR, h)), hemiI=q.get("hemiI", 1), solI=q.get("solI", 1), niebla=q.get("niebla", 1), haz=q.get("haz", 0), vin=q.get("vin") if q.get("vin") is not None else (.74 if n in OFIC else .66 - .36 * dia)), **(OFL if n in OFIC else {}))
def emp(C, dp, dl_=(0, 0, 0), df=0, dr=0): return [C[0] + dp[0], C[1] + dp[1], C[2] + dp[2], C[3] + dl_[0], C[4] + dl_[1], C[5] + dl_[2], C[6] + df, C[7] + dr]
def hac(C, k, dl_=(0, 0, 0), df=0, dr=0, y=0): l = [C[3 + i] + dl_[i] for i in range(3)]; return [C[i] + (l[i] - C[i]) * k + (y if i == 1 else 0) for i in range(3)] + l + [C[6] + df, C[7] + dr]      # se acerca (k>0) a lo que mira
C1 = cb("01"); C1V = V8([-.42, .05, -.02], [-.42, .02, 0], 0, 0); f1c = lambda t: [a + b * t for a, b in zip(C1, C1V)]
C2G = V8([-9.5, 5.8, 6.6], [-.6, .60, 2.75], 46, 0)      # la alta del gancho: desde detrás del furgón y con más teleobjetivo, para que él se vea grande y la raya siga rodeándolo
_gt = lambda t: rayaEn(U0 + G_S(max(0, t)) / 23.8)[0]
def _seg(t): w = .16 * ss(0, .25, t); n = 13; L = [_gt(t + w * (k / (n - 1) * 2 - 1.25)) for k in range(n)]; return [sum(q[i] for q in L) / n for i in (0, 1)]      # la punta, con la mano floja del cámara
_c0 = C1; _az0 = math.degrees(math.atan2(_c0[0] - TIP0[0], _c0[2] - TIP0[1])); _D0 = math.hypot(_c0[0] - TIP0[0], _c0[2] - TIP0[1]); _lk = [_c0[3 + i] - _c0[i] for i in range(3)]; _de0 = math.degrees(math.atan2(-_lk[0], -_lk[2])) - _az0; _pi0 = math.degrees(math.atan2(_lk[1], math.hypot(_lk[0], _lk[2])))
G_C = [kg(*K) for K in (      # ángulo alrededor de la brocha · distancia · alto · desvío de la mirada · inclinación · fov · giro
    [(0, _az0), (.45, 37), (1.03, 33), (1.70, 30), (1.90, 16), (2.15, -14), (2.36, -28), (2.60, -45), (2.95, -50)],
    [(0, _D0), (.20, 3.15), (.44, 2.95), (.72, 3.10), (1.03, 2.95), (1.35, 3.75), (1.80, 3.9), (2.15, 4.3), (2.50, 4.7), (2.64, 4.95), (2.78, 6.1), (2.90, 8.3), (3.02, 10.3)],
    [(0, _c0[1]), (.45, .62), (1.03, .72), (1.40, 1.25), (1.80, 1.55), (2.15, 2.7), (2.50, 3.7), (2.68, 4.1), (2.99, 6.4)],
    [(0, _de0), (.17, -9.5), (.44, -6), (.62, -9), (.78, -15), (.88, -13), (1.03, -7.5), (1.16, -13), (1.42, -7), (1.85, -6), (2.2, -6), (2.45, 0), (2.6, 0), (2.80, -1), (2.90, -8), (3.0, -15)],
    [(0, _pi0), (.30, -1.0), (1.03, -2.5), (1.40, -10), (1.80, -13), (2.15, -25), (2.50, -32), (2.95, -31)],
    [(0, _c0[6]), (.44, 61), (1.03, 60), (1.40, 60), (2.95, 52)],
    [(0, _c0[7]), (.20, 0), (.44, 4), (.60, 1), (.80, -1), (1.03, 5), (1.40, 2), (1.92, -4), (2.2, 0), (3, 0)])]
def fG(t):
    if t <= 0: return f1c(t)
    T = _seg(t); az, D, h, de, pi_, fv, ro = [k(t) for k in G_C]; a = rad(az); b = rad(az + de); p = [T[0] + D * math.sin(a), h, T[1] + D * math.cos(a)]; return V8(p, [p[0] - math.sin(b) * math.cos(rad(pi_)) * 5, p[1] + math.sin(rad(pi_)) * 5, p[2] - math.cos(b) * math.cos(rad(pi_)) * 5], fv, ro)
def planos():
    C2, C3 = cb("02"), cb("03")
    P = [(-9, .1, fG, dict(b="01")), (T_RUN - .26, .86, fG, dict(b="02")), (T_CIE + .02, .66, dl(C3, hac(C3, .07, (-.02, .14, 0), 0, -3), T_LLA, T_V2), dict(b="03"))]
    # ---------- 7 a 14 (las frases 2 a 6, en planosA) ----------
    P += planosA(); C11, C12, C13, C14, C15, C16, C17, C18, C19 = [cb(n) for n in ("11", "12", "13", "14", "15", "16", "17", "18", "19")]; C22 = cb("22")
    P += [(T_V7, 1.45, dl(emp(C11, (-1.2, .5, .6), (-1.2, .5, 0)), emp(C11, (.6, -.3, -.4), (.3, -.4, 0)), T_V7 + 1.1, T_NAD), dict(b="11", ctr=([1.6, 11.5, 8.4], [17, 17.0, 8.2]))), (T_NAD + .05, 1.15, dl(C12, hac(C12, .09, (-.02, .04, 0)), T_NAD + 1.0, T_V8), dict(b="12", ctr=([26.6, 8.0, 9.5], [26.2, 2.6, 6.5]))),
     (T_V8, 1.35, dl(hac(C13, -.02), hac(C13, .10, (.15, 0, 0)), T_V8 + 1.0, T_FAL), dict(b="13", ctr=([27.7, 3.5, -5.2], [28.6, 1.5, -8.2]), mira=([36.1, 1.45, -7.6], .55, .9))), (T_FAL - .18, .72, dl(emp(C14, (0, 0, 0), (-.06, 0, 0)), hac(C14, .08, (-.24, .02, 0)), T_FAL + .4, T_V9), dict(b="14")),
     (T_V9, .62, dl(C15, hac(C15, .07), T_V9 + .5, T_FIJ), dict(b="15")), (T_FIJ - .02, .55, dl(hac(C15, .15, (-.14, .10, 0), 0, -4), hac(C15, .23, (-.16, .12, 0), 0, -6), T_FIJ + .3, T_V16), dict(b="15")),
     (T_V16, .95, dl(hac(C16, .02), hac(C16, .13, (-.05, 0, .1)), T_V16 + .7, T_V10), dict(b="16", ctr=([32.6, 2.1, -7.2], [19.2, 5.6, -2.0]))), (T_V10, .92, dl(hac(C14, -.02), hac(C14, .10, (.0, 0, 0)), T_V10 + .8, T_SEL), dict(b="14", ctr=([20.0, 5.4, -2.6], [33.0, 2.1, -7.0]))),
     (T_SEL - .16, .52, dl(C17, hac(C17, .13, (0, .02, 0), 0, -2), T_SEL + .2, T_PUM), dict(b="17")), (T_PUM + .13, .56, dl(C18, hac(C18, -.05, (0, .2, 0), 0, 2), T_PUM + .5, T_ARR - .5), dict(b="18", ctr=([34.2, 1.8, -6.2], [28.6, 3.4, -5.4]))),
     (T_ARR - .52, .88, dl(emp(C19, (0, 0, .2)), hac(C19, .03), T_ARR + .2, T_V11), dict(b="19"))]
    def esp(d0, d1, a, b): return lambda t: (lambda m, d: V8([m[0], m[1], m[2] + d], [m[0], m[1], m[2] - 4], 50, 0))(ESP(t), d0 + (d1 - d0) * ss(a, b, t))
    P += [(T_V11 - .02, .80, esp(1.7, .36, T_V11 + .35, T_MEM - .02), dict(b="20", g=(0, .8)))]
    def ret(t): F = Fv(t); n = [math.sin(R21), 0, math.cos(R21)]; m = F(E21); return V8([m[0] + n[0] * .34, m[1], m[2] + n[2] * .34], [m[0] - n[0], m[1], m[2] - n[2]], 53, 0)
    def c21(k, dx=(0, 0, 0), df=0, dr=0): return lambda t: (lambda F: hac(V8(F(C21L[0]), F(C21L[1]), C21L[2], C21L[3]), k, dx, df, dr))(Fv(t))
    def mz(a, b, t0, t1): return lambda t: mix(a(t), b(t), lin(t0, t1, t))
    P += [(T_V12, 0, ret, dict(b="21")), (T_V12 + .10, .86, mz(c21(-.02), c21(.10, (0, .02, 0)), T_V12 + .7, T_PM), {}), (T_PM - .14, .62, mz(c21(.10, (.0, .12, -.13), 0, 3), c21(.17, (.0, .15, -.17), 0, 5), T_PM + .3, T_V13 + .2), {}),
     (T_V13 + .16, 1.0, dl(C22, hac(C22, .10, (.06, 0, 0)), T_V13 + 1.0, T_V14), dict(b="22", ctr=None)), (T_V14, .86, lambda t: camF(min(0, t - TOT)), dict(b="23" if "23" in B else "22"))]
    for p in P:
        if p[3].get("ctr", 1) is None: p[3].pop("ctr")
    return [(a, b, (f if callable(f) else (lambda t, f=f: list(f))), o) for a, b, f, o in P]
def camF(u): u = u if u > -.6 else -.6 + (u + .6) * .22; c = f1c(u); a, b = TF(c[:3]), TF(c[3:6]); return a + b + c[6:]
_PL = planos(); assert all(a[0] <= b[0] + 1e-6 for a, b in zip(_PL, _PL[1:])), [(round(a[0], 2), round(b[0], 2)) for a, b in zip(_PL, _PL[1:]) if a[0] > b[0]]
_LZ = [(p[0], p[1], p[3]["b"], luz_de(p[3]["b"])) for p in _PL if p[3].get("b")]
def cam_t(t):
    v = camara(t, _PL); u = t if t < TOT / 2 else t - TOT; k = min(1, abs(u) / 1.0); return [v[0] + .014 * N(t * 1.3, 1) * k, v[1] + .010 * N(t * 1.1, 5) * k, v[2]] + [v[3] + .010 * N(t * 1.2, 7) * k, v[4] + .010 * N(t * .9, 9) * k, v[5]] + v[6:]
def ambiente(t):
    v = None; go = []; pr_ = []; nom = "01"
    for j, (a, d, n, L) in enumerate(_LZ):
        if a > t: break
        k = ss(a, a + max(d, .01), t); v = dict(L) if v is None else {q: mix(v[q], L[q], k) for q in L}; nom = n if t > a + d * .5 else nom
    act = [(a, d, n) for a, d, n, _ in _LZ]; vis = set()
    for j, (a, d, n) in enumerate(act):
        fin = act[j + 1][0] + act[j + 1][1] if j + 1 < len(act) else 1e9
        if (T_RUN - .55 if n == "03" and j < 4 else a - .02) <= t < fin:      # el cono y los papeles del 03 ya están cuando la cámara alta llega (si no, aparecen de golpe a la vista)
            for p in B[n].get("props") or []:
                q = json.dumps(p, sort_keys=True)
                if q not in vis: vis.add(q); pr_.append(p)
            m = ss(a, a + d * .8, t) * (1 - ss(fin - .5, fin, t))
            for g in B[n].get("gobo") or []:
                if m > .02 and not any(g is x[0] for x in go): go.append((g, m))
    return v, [dict(g, s=round(g.get("s", 1) * m, 3)) for g, m in go], pr_, nom
def mundo(t, s):
    v, go, pr_, nom = ambiente(t); e = s.ex
    if T_RUN - .6 < t < T_CIE + .32: ac = T_CIE + .12; pr_ = [q if q["k"] != "cono" or abs(q["p"][0] + 4.256) > .02 else dict(q, p=arco(t, ac, ac + .17, [-4.40, .95, 2.30], q["p"], .35)) for q in pr_ if t > ac or q["k"] != "cono" or abs(q["p"][0] + 4.256) > .02]      # el cono lo planta él al salir corriendo: antes taparía la brocha en la esquina
    e = s.ex; e.update(hora=round(v["hora"], 3), luzD=r3(nor3(v["luzD"])), hemiI=round(v["hemiI"], 3), solI=round(v["solI"], 3), niebla=round(v["niebla"], 3), vin=round(v["vin"], 3))
    if v["haz"] > .005: e["haz"] = round(v["haz"], 3)
    e["gobo"] = go; e["props"] = pr_; e["hide"] = ["cal1"]; e["raya"] = round(RAYA(t), 4) if t < T_CIE + .1 else 1
    e["hide"] = e["hide"] + [h for h in (B[nom].get("hide") or []) if nom not in OFIC and h not in e["hide"]]
    if CAM[0] > 33.2 and CAM[0] < 39.95 and -10.9 < CAM[2] < -4.1: e["hide"] = e["hide"] + (B["13"].get("hide") or [])
    if t < T_V7 + .8: calleV(t, s)
    else: e["furgon"] = furgon_dep(t)
    kv = ss(T_V11 + .25, T_MEM - .12, t) if t < T_MEM else 1 - ss(T_V12 + .06, T_V12 + .7, t) if t >= T_V12 else 1
    if visto(t, T_V11, T_V13): e["vin"] = round(max(.001, e["vin"] * (1 - kv)), 3)      # el cristal ya trae su propia viñeta
    if t > T_V13: e["rayaVer"] = 0
    if t > T_V14 - .02:      # la señora ya lleva media raya pintada alrededor del furgón
        e["rayaVer"] = 1; e["rayaP"] = RAYP; e["raya"] = round(RAYF(t), 4); e["props"] = [dict(p, p=TF(p["p"]), ry=round(p.get("ry", 0) + RYZ, 3)) for p in B["01"].get("props") or []]
        e["gobo"] = [dict(g, q=TF(g["q"])) for g in B["01"].get("gobo") or []]
class S_: pass
def frame(i, t=None):
    global CAM
    t = i / FPS if t is None else t; s = S_(); s.t = t; s.i = i; s.ch, s.fx, s.bg, s.ob, s.ex, s.pos, s.rot, s.sc = [], [], [], [], {}, {}, {}, {}; CAM = cam_t(t); mundo(t, s)
    for f in ESCENAS: f(t, s)
    return cierra(t, s)
ESCENAS = [pintor, corro] + ESCENASA + [cielo, vigia, cola, funcionario, policia, sellazo, arrancan, al_volante, bar, cafe, senora]
CARA_R = dict(pi=.34, mu=.36, fu=.24, gg=.44, no=.33)
def aparta(s):      # nada suelto (gotas, hojas, billetes) pasa por delante de una cara: se encoge al acercarse
    p, f, r, u, k, _ = ejes(CAM); f = nor3(f); pr_ = lambda q: (lambda v: (sum(a * b for a, b in zip(v, f)), sum(a * b for a, b in zip(v, r)), sum(a * b for a, b in zip(v, u))))([q[i] - p[i] for i in range(3)]); L = []
    for c in s.ch:
        if "who" in c: ft = P3(c["foot"]); z, x, y = pr_([ft[0], ft[1] + c["H"] * 1.10, ft[2]]); L.append((z, x / z, y / z, CARA_R.get(c["who"], .30) / z)) if z > .3 else 0
    for o in s.ob:
        if (o["k"] in ("gotaY", "gotaR", "hoja", "billete") or o["k"] in ("gotaP", "gotaF") and s.t < T_CIE + .3) and not o.pop("fijo", 0):
            z, x, y = pr_(o["p"])
            if z > .1:
                for a, X, Y, R in L:
                    m = 1.7 if o["k"] == "gotaR" else 1.1
                    if z < a + .6: o["s"] = round(o["s"] * ss(R * m, R * m * 1.4, math.hypot(x / z - X, y / z - Y)), 3)
    s.ob = [o for o in s.ob if o.get("s", 1) > .03]
def cierra(t, s, blur=1):
    aparta(s)
    vb = [a - b for a, b in zip(cam_t(t + .02), cam_t(t - .02))]; sp = math.hypot(*vb[:3]) / .04; al = max(1.2, CAM[1]); z = max(0, min(.16, (sp / (al + 4) - 2.2) * .016))
    if z > .015 and blur: s.fx.append(dict(t="zoomb", k=round(z, 3), x=540, y=900))
    c = CAM; o = dict(p=r3(c[:3]), l=r3(c[3:6]), fov=round(c[6], 3), roll=round(c[7], 3), t=round(t, 4), chars=s.ch, fx=s.fx, bgfx=s.bg, obj3=[dict(q, p=r3(q["p"]), r=r3(q["r"])) if "r" in q else dict(q, p=r3(q["p"])) for q in s.ob], pos=s.pos, rot=s.rot, sc=s.sc, _cam=list(c)); o.update(s.ex)
    o["pisa"] = [[c["foot"][0], P3(c["foot"])[1], P3(c["foot"])[-1], .34] for c in s.ch if "who" in c and not c.get("sinpisa") and c.get("air", 0) < .3]; return o
def todos():
    F = [frame(i) for i in range(NF)]; a, b, c = round(T_MEM * FPS), round(T_V12 * FPS), round(T_ESP2 * FPS); i0 = round((T_V11 + .02) * FPS); M = {i: recuerdo(i / FPS) for i in range(i0, c + 5)}
    for i in range(a, b): F[i] = M[i]      # lo que pasa DENTRO del espejo llena la pantalla
    muelles([F[i] if not (a <= i < b) else dict(chars=[]) for i in range(NF)]); ks = sorted(M); muelles([dict(chars=[]) for _ in range(ks[0])] + [M[i] for i in ks])
    lim = lambda f: {k: v for k, v in f.items() if k not in ("_cam", "sub")}
    for i in range(NF):
        if F[i].get("espejo") and i in M: F[i]["mir"] = lim(M[i]); F[i]["mirC"] = [540, 960, 1080, round(1 - ss(a - 9, a - .5, i) if i < b else ss(b - .5, b + 8, i), 3)]
    for f in F: f.pop("_cam", None)
    return F
