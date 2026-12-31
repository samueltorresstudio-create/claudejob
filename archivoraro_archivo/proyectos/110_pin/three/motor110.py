# motor110.py — (lo carga video110.py; viene de motor102.py) medidas del reparto, manos, piernas, muelles y cámara.
MD0 = dict(pi=(1.46, 800, 820), ri=(1.5, 790, 700), v01=(1.5, 800, 680), v02=(1.45, 800, 860), v03=(1.49, 770, 700), v04=(1.43, 820, 880), v05=(1.49, 790, 700), v06=(1.45, 790, 860), v07=(1.46, 810, 800), v08=(1.44, 840, 880), v09=(1.49, 770, 700), v10=(1.45, 800, 860), v11=(1.5, 800, 680), v12=(1.43, 820, 880), v13=(1.49, 790, 700), v14=(1.42, 860, 930), v15=(1.49, 770, 700), v16=(1.46, 810, 800), v17=(1.45, 800, 860), v18=(1.49, 790, 700), v19=(1.44, 840, 880), v20=(1.49, 770, 700), v21=(1.49, 790, 700), v22=(1.46, 810, 800), v23=(1.42, 860, 930), v24=(1.49, 770, 700), v25=(1.42, 860, 930), n01=(1.07, 650, 580), n02=(1.07, 650, 580))      # alto, h del cuerpo, pierna: salen de CUERPO y LISTA (multitud110.js) y de N (chars110_2d.js)
MD = MD0; LX = dict(pi=84, ri=130, v01=120, v02=56, v03=88, v04=64, v05=104, v06=58, v07=78, v08=64, v09=88, v10=56, v11=120, v12=64, v13=104, v14=60, v15=88, v16=78, v17=56, v18=108, v19=64, v20=88, v21=104, v22=78, v23=60, v24=88, v25=60, n01=60, n02=60)
def suelo(x, z): return -.13 if 14 < z < 21 else 0.      # la calzada está más baja que la acera
def ejes(c):   # c = [px,py,pz,lx,ly,lz,fov,roll]
    p, l = c[:3], c[3:6]; f = [l[i] - p[i] for i in range(3)]; n = math.sqrt(sum(v * v for v in f)) or 1; f = [v / n for v in f]
    r = [-f[2], 0, f[0]]; n = math.hypot(r[0], r[2]) or 1e-6; r = [v / n for v in r]; u = [r[1] * f[2] - r[2] * f[1], r[2] * f[0] - r[0] * f[2], r[0] * f[1] - r[1] * f[0]]; a = rad(c[7]); co, s = math.cos(a), math.sin(a)
    return p, f, [r[i] * co + u[i] * s for i in range(3)], [u[i] * co - r[i] * s for i in range(3)], 960 / math.tan(rad(c[6]) / 2), r
def pr(c, q): p, f, r, u, k, _ = ejes(c); d = [q[i] - p[i] for i in range(3)]; z = max(.05, sum(d[i] * f[i] for i in range(3))); return 540 + k * sum(d[i] * r[i] for i in range(3)) / z, 960 - k * sum(d[i] * u[i] for i in range(3)) / z, z, k / z
def P3(foot, air=0): return [foot[0], suelo(foot[0], foot[-1]) + air, foot[-1]] if len(foot) == 2 else foot
def mano(C, who, foot, q, lado, lean=0, hip=(0, 0), rot=0):   # la mano cae EXACTAMENTE en el punto q del mundo (deshace perspectiva, inclinación y lean)
    H_, h, pi_ = MD[who]; a = pr(C, foot); b = pr(C, [foot[0], foot[1] + 1, foot[2]]); S = math.hypot(b[0] - a[0], b[1] - a[1]) * H_ / 1700; t = pr(C, q); _, _, r, u, _, _ = ejes(C); g = math.degrees(math.atan2(r[1], u[1])) + rot
    dx, dy = t[0] - a[0], t[1] - a[1]; c, s = math.cos(-rad(g)), math.sin(-rad(g)); X, Y = (dx * c - dy * s) / S, (dx * s + dy * c) / S; X += 595; Y += 2100; X -= hip[0]; Y -= hip[1]; py = 2220 - pi_; c, s = math.cos(-rad(lean)), math.sin(-rad(lean)); x, y = X - 595, Y - py; X, Y = 595 + x * c - y * s, py + x * s + y * c
    return [305 - X, Y - (2294 - h - pi_)] if lado == "L" else [X - 888, Y - (2304 - h - pi_)]
def libre(who, dx, dy, lado): H_, h, pi_ = MD0[who]; s = 1700 / H_; X = 595 + dx * s; Y = 2100 - dy * s; return [305 - X, Y - (2294 - h - pi_)] if lado == "L" else [X - 888, Y - (2304 - h - pi_)]      # mano a dx metros a la derecha y dy de alto desde los pies
def sent(who, y=.50, sep=0, **k): H_, h, pi_ = MD[who]; s = 1700 / H_; return dict(hip=[0, round(pi_ - y * s)], L=[-30 - sep, 0], R=[30 + sep, 0], rotL=-8, rotR=8, kneeOut=.55, **k)
VO = ['habla', 'habla2', 'o', 'dientes', 'habla', 'raya', 'habla2', 'habla', 'o', 'habla2']
CAM = None; NT = 0; NI = 0
# ---------- recorridos y piernas ----------
def camino(t, K):   # K = [(t, x, z)…] → sitio, distancia andada, velocidad (m/s) y sentido
    x, z = kl(t, [(a, [b, c]) for a, b, c in K]); d = 0
    for (a, x0, z0), (b, x1, z1) in zip(K, K[1:]):
        if t >= b: d += math.hypot(x1 - x0, .8 * (z1 - z0))
        elif t > a: d += math.hypot(x - x0, .8 * (z - z0))
    x2, z2 = kl(t + .034, [(a, [b, c]) for a, b, c in K]); v = math.hypot(x2 - x, z2 - z) / .034; return [round(x, 4), round(z, 4)], d, v, (x2 - x) / .034
def pie(p, A, B): p %= 1; return [A - 2 * A * p / .55, 0] if p < .55 else [-A + 2 * A * ss(0, 1, (p - .55) / .45), -B * math.sin(pi * (p - .55) / .45)]
def anda(who, d, v, vx, A=150, B=120, cru=1):   # piernas al andar o correr: el pie apoyado no resbala; las piernas se cruzan
    esc = MD[who][0] / 1700; k = max(0, min(1, v / .45)); p = d * .55 / (2 * A * esc); s = 1 if vx >= 0 else -1; fr = min(1, .35 + abs(vx) / max(v, .01) * .65); q = (LX[who] * 1.15 - 27) * cru; fr *= .55 + .45 * cru
    a, b = pie(p, A, B), pie(p + .5, A, B); bo = abs(math.sin(p * 2 * pi)); w = math.sin(p * 2 * pi)
    xa, xb = (s * a[0] * fr + q) * k, (s * b[0] * fr - q) * k; o = max(0, (xa - xb) / 2 + 6) * (1 if A < 250 else max(0, min(1, (1.0 - v) / .4))); xa -= o; xb += o      # despacio (recolocarse) los pies no se trenzan
    return dict(hip=[0, round((22 - 26 * bo) * k, 1)], L=[round(xa, 1), round(a[1] * k, 1)], R=[round(xb, 1), round(b[1] * k, 1)], rotL=0, rotR=0, kneeOut=.22), w * s * k, bo * k, k
def quieta(who, t, sd=0): w = N(t * 1.1, sd); return dict(hip=[round(16 * w, 1), round(12 + 8 * N(t * 1.7, sd + 4), 1)], L=[0, 0], R=[0, 0], rotL=0, rotR=0, kneeOut=.2)
def anca(P, i=0, w=1): return dict(q=[round(x, 4) for x in P], w=w)      # mano agarrada a un punto del mundo
# ---------- un personaje: K = pistas por escalones; los muelles y el parpadeo los pone el motor ----------
def pj(s, who, id, foot, K, legs=None, air=0, **ex):
    t = s.t; g = lambda k, d=0: st(t, K[k]) if k in K else d; c = dict(who=who, id=id, H=MD[who][0], foot=r3(foot), face=g("c", "k_chulo"), _=dict(L=g("L", (-.24, .72)), R=g("R", (.24, .72)), le=g("le"), lk=list(g("lk", (0, 0))), ti=g("ti"), be=g("be"), sq=g("sq", 1) + sum(a * golpe(t, b) for b, a in K.get("imp", [])), hv=K.get("hv", 0), rap=K.get("rap", 1), cu0=K.get("cu0", 0), hd=list(g("hd", (0, 0, 0)))))
    if air: c["air"] = round(air, 4)
    c["legIK"] = legs or quieta(who, t, len(id) + ord(id[-1]))
    for a, b in K.get("b", []):
        if a <= t < b: c["_"]["b"] = VO[int((t - a) / .10) % len(VO)]
    c.update({k: v for k, v in ex.items() if v is not None}); c.setdefault("zBias", .30); c.setdefault("mTono", .22); s.ch.append(c); return c
def bra(w, a=.24, y=.84, b=.12, dx=0): return (-a - .20 * w + dx, y + b * abs(w)), (a + .20 * w + dx, y + b * abs(w))      # brazos al andar: al revés que las piernas
# ---------- muelles: el gesto salta, se pasa y se asienta; cabeza antes que cuerpo, gorro el último ----------
class Mu:
    def __init__(s, f, z): s.w = 2 * pi * f; s.z = z; s.x = None; s.v = 0
    def __call__(s, T, dt=1 / FPS):
        if s.x is None: s.x = T; return T
        for _ in range(4): h = dt / 4; s.v += (s.w * s.w * (T - s.x) - 2 * s.z * s.w * s.v) * h; s.x += s.v * h
        return s.x
FM = dict(lkx=(6.5, .75), lky=(6.5, .75), ti=(5.2, .5), le=(3.5, .55), be=(3.7, .5), Lx=(4.7, .56), Ly=(4.4, .54), Rx=(4.9, .56), Ry=(4.6, .54), sq=(5, .5), hr=(2.6, .26), h0=(3.4, .6), h1=(3.4, .6), h2=(3.4, .6))
VALE = ("k_chulo", "k_deadpan", "k_pillo", "k_sospecha", "k_preocupado", "k_rabia", "k_triste", "k_aburrido", "k_duda", "k_ido", "k_guinio", "k_sorpresa", "k_miedo", "k_tranquila", "k_pille", "k_guapo", "k_histerico", "k_admira", "k_pasmo", "k_espanto")
TORSO = {"pi": [800, 183.2, 800, 820, 820], "ri": [790, 293.7, 790, 700, 700], "v01": [800, 283.6, 800, 680, 680], "v02": [800, 114.3, 800, 860, 860], "v03": [770, 191.4, 770, 700, 700], "v04": [820, 129.3, 820, 880, 880], "v05": [790, 270.4, 790, 700, 700], "v06": [790, 108.3, 790, 860, 860], "v07": [810, 313.6, 810, 800, 800], "v08": [840, 150.8, 840, 880, 880], "v09": [770, 191.4, 770, 700, 700], "v10": [800, 114.3, 800, 860, 860], "v11": [800, 283.6, 800, 680, 680], "v12": [820, 129.3, 820, 880, 880], "v13": [790, 270.4, 790, 700, 700], "v14": [860, 129.8, 860, 930, 930], "v15": [770, 191.4, 770, 700, 700], "v16": [810, 313.6, 810, 800, 800], "v17": [800, 114.3, 800, 860, 860], "v18": [790, 216.2, 790, 700, 700], "v19": [840, 150.8, 840, 880, 880], "v20": [770, 165.8, 770, 700, 700], "v21": [790, 270.4, 790, 700, 700], "v22": [810, 313.6, 810, 800, 800], "v23": [860, 129.8, 860, 930, 930], "v24": [770, 191.4, 770, 700, 700], "v25": [860, 129.8, 860, 930, 930], "n01": [650, 128.7, 650, 580, 580], "n02": [650, 128.7, 650, 580, 580]}      # alto del torso, medio ancho en el hombro, h, pierna y pierna dibujada (chars110_2d.js)
def codo(c, a):   # las dos posturas posibles del codo, con la misma cuenta que pjn.js → cuánto gana la de fuera
    B, m, h0, pi0, leg = TORSO[c["who"]]; X = c.get("n", {}); h = B * X.get("sq", 1); m = m / X.get("sq", 1); l = -1 if a == "L" else 1; hip = c["legIK"].get("hip", (0, 0)); alza = (leg - pi0) * (1 - min(1, max(0, hip[1]) / 250)); hx, hy = 595 + hip[0], 2100 - pi0 + hip[1] - alza; le = rad(c.get("lean", 0)); be = X.get("bend", 0) * .5; co, sn = math.cos(le), math.sin(le)
    def G(x, y): u = max(0, -y / h); an = math.atan(2 * be * u / h); x, y = x * math.cos(an) + be * u * u, y + x * math.sin(an); return [hx + x * co - y * sn, hy + x * sn + y * co]
    p = c["pose"][a]; s_ = G(l * m * .84, -h * (.74 if p.get("front") else .885)); x = 305 - p["d"][0] if l < 0 else p["d"][0] + 888; y = p["d"][1] + (2294 if l < 0 else 2304) - h0 - pi0; py = 2220 - pi0; b = [595 + (x - 595) * co - (y - py) * sn + hip[0], py + (x - 595) * sn + (y - py) * co + hip[1]]
    L = max(290, h * .46); dx, dy = b[0] - s_[0], b[1] - s_[1]; d = max(1, math.hypot(dx, dy)); k = math.sqrt(max(0, max(L, d * .52) ** 2 - d * d / 4)); return 2 * k * (-dy * l + dx * .55) / d
def muelles(Fs):
    Q = {}      # series por personaje; si falta un fotograma, empieza de cero
    for i, s in enumerate(Fs):
        for c in s["chars"]:
            if "_" in c: Q.setdefault(c["id"], []).append((i, c))
    for id, L in Q.items():
        ser = []; 
        for i, c in L:
            if ser and i == ser[-1][-1][0] + 1: ser[-1].append((i, c))
            else: ser.append([(i, c)])
        for S_ in ser:
            rap = S_[0][1]["_"].get("rap", 1); M = {k: Mu(v[0] * (rap if k in ("le", "be", "Lx", "Ly", "Rx", "Ry", "ti") else 1), v[1]) for k, v in FM.items()}; cu = {}; hv = max(c["_"].get("hv", 0) for _, c in S_); cv, de, n0, ub, wL, wR, ax, avx = None, None, -99, -30, 0, 0, None, 0; sd = sum(map(ord, id)) % 50; ang0 = None
            for j, (i, c) in enumerate(S_):
                d = c.pop("_"); t = i / FPS
                if d.get("cu0"): c["_cu0"] = d["cu0"]
                t = i / FPS; who = c["who"]; fut = d if j == 0 and "rap" in d and d["rap"] > 1 else S_[min(len(S_) - 1, j + 3)][1].get("_", d)
                an = lambda a, b, k=.15: a - k * (b - a)      # anticipación: justo antes de un gesto, un pelín al revés
                if c["face"] != cv: de = cv; cv = c["face"]; n0 = i if de else -99
                u = (i - n0 + 1) / 4
                if de and u < 1: c["faceFrom"] = de; c["faceU"] = round(u, 3)
                prox = next((S_[m][0] for m in range(j, min(len(S_), j + 12)) if S_[m][1]["face"] != cv), 10 ** 6)
                if i - ub > 46 + (i * 7 + sd) % 31 and i - n0 > 12 and prox - i > 9 and c["face"] in VALE and not c.get("dormido"): ub = i
                if 0 <= i - ub < 3: c["blink"] = 1
                lk = [round(M["lk" + a](d["lk"][q]), 3) for q, a in enumerate("xy")]; ti = M["ti"](an(d["ti"], fut["ti"]) + 5 * lk[0]); le = M["le"](an(d["le"], fut["le"])); be = M["be"](d["be"] + 30 * lk[0] + 5 * N(t * 2.3, sd))
                c["look"] = lk; c["lean"] = round(le + .7 * N(t * 1.9, sd + 1), 2); sq = M["sq"](d["sq"]) if abs(d["sq"] - 1) < .05 else M["sq"](d["sq"])
                hd = [M["h%d" % q](d["hd"][q]) for q in range(3)]
                if any(abs(v) > .3 for v in hd): c["head"] = [round(v, 1) for v in hd]
                P = {}
                for a in "LR":
                    h, hf = d[a], fut[a]; fr = 1; w = 0; ob = None
                    if isinstance(h, dict): ob = h; h = h.get("f", (-.24, .8) if a == "L" else (.24, .8)); w = ob.get("w", 1)
                    if isinstance(hf, dict): hf = hf.get("f", h)
                    fr = h[2] if len(h) > 2 else 1; x = M[a + "x"](an(h[0], hf[0]) + .012 * N(t * 2.1, sd + ord(a))); y = M[a + "y"](an(h[1], hf[1]) + .014 * N(t * 1.7, sd + 3 + ord(a))); D = libre(who, x, y, a); v = wL if a == "L" else wR; v = v + max(-.25, min(.25, w - v)) if j else w
                    if a == "L": wL = v
                    else: wR = v
                    if v > 0:
                        if ob: c["_q" + a] = ob["q"]
                        q = c.get("_q" + a) or S_[j - 1][1].get("_q" + a); c["_q" + a] = q
                        if q: D = mix(D, mano(Fs[i]["_cam"], who, P3(c["foot"], c.get("air", 0)), q, a, c["lean"], c["legIK"].get("hip", (0, 0)), c.get("rot", 0)), v * v * (3 - 2 * v))
                    P[a] = dict(d=[round(D[0], 1), round(D[1], 1)], hand="fist", **({"front": 1} if fr else {}))
                c["pose"] = P
                x = c["foot"][0]; vx = 0 if ax is None else (x - ax) * FPS; ax = x; acx = vx - avx; avx = vx; ang = le * .7 + ti * .6; va = 0 if ang0 is None else (ang - ang0) * FPS; ang0 = ang; hr = M["hr"](max(-24, min(24, -.085 * va - 1.6 * acx - .25 * lk[0] * 6)))
                c["n"] = dict(bend=round(be, 1), tilt=round(ti, 2), hr=round(hr, 2), sq=round(max(.82, min(1.18, sq)), 4), **({"b": d["b"]} if d.get("b") else {})); c["n"].update(c.pop("n2", {}))
            for a in "LR":      # el codo solo cambia de lado si de verdad toca, y pasa despacio (unos 18 fotogramas, sin arranque brusco)
                V = [codo(c, a) for _, c in S_]; lado = 1 if V[0] > 0 else -1; O_ = []
                for j, v in enumerate(V):
                    w = sum(V[max(0, j - 2):j + 5]) / len(V[max(0, j - 2):j + 5])
                    if w * lado < -150: lado = -lado
                    O_.append(lado)
                for _k in (6, 4): O_ = [sum(O_[max(0, j - _k):j + _k + 1]) / len(O_[max(0, j - _k):j + _k + 1]) for j in range(len(O_))]
                _n = S_[0][1].get("_cu0", 0)
                for j, ((_, c), u) in enumerate(zip(S_, O_)): c["pose"][a]["cu"] = round(ss(-1, 1, u) * (ss(0, _n, j) if _n else 1), 3)
            for _, c in S_: c.pop("_qL", 0); c.pop("_cu0", 0); c.pop("_qR", 0)
    return Fs
# ---------- cámara ----------
def V8(p, l, f, r=0): return list(p) + list(l) + [f, r]
def dl(a, b, t0, t1): return lambda t: [x + (y - x) * max(-.6, min(1.6, (t - t0) / (t1 - t0))) for x, y in zip(a, b)]      # deriva a velocidad constante: la cámara nunca se para del todo
def kc(*K): return lambda t: kl(t, [(a, v) for a, v in K])
def ang(v): d = [v[3] - v[0], v[4] - v[1], v[5] - v[2]]; return v[:3], math.atan2(d[0], -d[2]), math.atan2(d[1], math.hypot(d[0], d[2])), v[6], v[7]
def funde(A, B, k, k2, vu=0):   # se mueve el sitio y la vista gira por el camino corto (vu = ±1: por el largo)
    a, ya, pa, fa, ra = ang(A); b, yb, pb, fb, rb = ang(B); dy = (yb - ya + pi) % (2 * pi) - pi
    if vu and dy * vu < 0: dy += 2 * pi * vu
    y = ya + dy * k2; q = pa + (pb - pa) * k2; p = mix(a, b, k); return [p[0], p[1], p[2], p[0] + math.sin(y) * math.cos(q) * 5, p[1] + math.sin(q) * 5, p[2] - math.cos(y) * math.cos(q) * 5, fa + (fb - fa) * k2, ra + (rb - ra) * k2]
def sua(u): u = max(0, min(1, u)); u = 1 - (1 - u) ** 1.25; return u * u * u * (u * (6 * u - 15) + 10)      # arranca con ganas y frena blando
def camara(t, PL):   # PL = [(inicio, dura, plano(t), opciones)…]
    i = max(j for j, p in enumerate(PL) if p[0] <= t); j = i; pend = []
    while j > 0 and PL[j][1] > 0 and t < PL[j][0] + PL[j][1]: pend.append(j); j -= 1
    v = PL[j][2](t)
    for q in reversed(pend):
        a, d, f, o = PL[q]; u = lin(a, a + d, t); g = o.get("g", (0, 1)); B = f(t); k = sua(u); A = v
        if o.get("log"): h0, h1 = max(.3, A[1]), max(.3, B[1]); kk = (math.exp(math.log(h0) + (math.log(h1) - math.log(h0)) * k) - h0) / (h1 - h0) if abs(h1 - h0) > .5 else k; k = kk      # subidas y picados: la altura cambia por proporción
        v = funde(A, B, k, sua(lin(g[0], g[1], u)), o.get("vu", 0))
        if "ctr" in o: c1, c2 = o["ctr"]; P = [(1 - k) ** 3 * A[m] + 3 * k * (1 - k) ** 2 * c1[m] + 3 * k * k * (1 - k) * c2[m] + k ** 3 * B[m] for m in range(3)]; v = P + [v[3 + m] - v[m] + P[m] for m in range(3)] + v[6:]
        if "mira" in o:      # mientras viaja no pierde de vista un punto: (punto, entra del todo en u, empieza a soltarlo en u)
            q, ue, us, *u0 = o["mira"]; w = ss(u0[0] if u0 else 0, ue, u) * (1 - ss(us, 1, u)); _, y0, p0, _, _ = ang(v); _, y1, p1, _, _ = ang(v[:3] + list(q) + v[6:]); y = y0 + ((y1 - y0 + pi) % (2 * pi) - pi) * w; e = p0 + (p1 - p0) * w; v[3:6] = [v[0] + math.sin(y) * math.cos(e) * 5, v[1] + math.sin(e) * 5, v[2] - math.cos(y) * math.cos(e) * 5]
        v[6] += o.get("fov", 0) * hop(u)
    return v
# ---------- objetos ----------
def terr(p, n, r, sd, k="terron", s=1., up=1.):
    o = []
    for i in range(n): a = H(i, sd) * 2 * pi; q = .25 + .75 * H(i, sd + 1); o.append(dict(k="terronC" if i % 3 == 1 else k, p=[p[0] + math.cos(a) * r * q, p[1] + up * (.15 + .95 * H(i, sd + 2)) * r, p[2] + abs(math.sin(a)) * r * q], s=round(s * (.55 + .9 * H(i, sd + 3)), 2), r=[H(i, sd + 4) * 6, H(i, sd + 5) * 6, 0]))
    return o
def vuelan(s, t0, P, V, n, sd, esc=.8, disp=1.2, vida=1.1, g=11, piso=0, k="terron"):   # terrones que saltan de verdad: salen, caen, ruedan y se quedan un momento
    for j in range(n):
        y = s.t - t0 - .04 * H(j, sd + 9)
        if y < 0 or y > vida: continue
        v = [V[q] * (.6 + .7 * H(j, sd + q)) + (H(j, sd + 3 + q) - .5) * disp * (2 if q != 1 else 1) for q in range(3)]; tc = (v[1] + math.sqrt(max(0, v[1] ** 2 + 2 * g * max(0, P[1] - piso)))) / g; w = min(y, tc) + max(0, min(.25, y - tc)) * .35
        s.ob.append(dict(k="terronC" if j % 3 == 1 and k == "terron" else k, p=r3([P[0] + v[0] * w, piso + .02 if y >= tc else P[1] + v[1] * y - g / 2 * y * y, P[2] + v[2] * w]), r=[round(H(j, 1) * 6 + w * 9, 2), round(H(j, 2) * 6 + w * 6, 2), 0], s=round((esc * (.5 + H(j, sd + 12))) * min(1, (vida - y) / .2), 2)))
def polvo(s, t0, P, r=.5, n=6, sd=3, d=.7, c="#cfc6d4", o=.5):
    y = s.t - t0
    if 0 <= y < d:
        u = y / d
        for j in range(n): a = j / n * 6.28 + H(j, sd); q = r * eo(u) * (.7 + .6 * H(j, sd + 1)); s.ob.append(dict(k="polvo", p=r3([P[0] + math.cos(a) * q, P[1] + .06 + .28 * u * (.5 + H(j, sd + 2)), P[2] + math.sin(a) * q * .6 + .05]), s=round(r * (.5 + 1.1 * eo(u)) * (.6 + .6 * H(j, sd + 3)), 2), o=round(o * (1 - u) ** 1.3, 2), c=c))
def gotas(s, t0, P, V, n, sd, col, r=.03, vida=.6, g=9.8, disp=1.2, tin='#5a1804'):
    y = s.t - t0
    if 0 <= y < vida: s.fx.append(dict(t="agua", col=col, tin=tin, b=[[round(P[q] + ((V[q] + (H(j, sd + q) - .5) * disp * (2 if q != 1 else 1)) * y - (g / 2 * y * y if q == 1 else 0)), 3) for q in range(3)] + [round(r * (.5 + H(j, sd + 7)) * min(1, (vida - y) / .15), 4), round(V[0] + (H(j, sd) - .5) * disp * 2, 2), round(V[1] - g * y, 2)] for j in range(n)]))
def sacude(s, t0, dx, dy, d=.45):
    y = s.t - t0
    if 0 <= y < d: s.fx.append(dict(t="sacude", dx=round(dx * math.exp(-y * 9) * math.sin(s.i * 2.6), 1), dy=round(dy * math.exp(-y * 9) * math.sin(s.i * 3.7), 1), z=round(1.1 * math.exp(-y * 9) * max(abs(dx) / 540, abs(dy) / 960), 4)))
def arco(t, a, b, A, B, h): u = lin(a, b, t); return [A[0] + (B[0] - A[0]) * u, A[1] + (B[1] - A[1]) * u + h * 4 * u * (1 - u), A[2] + (B[2] - A[2]) * u]
# ---------- subtítulos: los mismos trozos que subs85.py ----------
import unicodedata
_nr = lambda s: re.sub(r'[^a-z0-9ñ]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode()); CH_ = []; _c = []
def _fl():
    global _c
    if _c: CH_.append([_c[0][0], _c[-1][1], re.sub(r'[,.:;…]+$', '', ' '.join(w[2] for w in _c).replace('«', '').replace('»', '')).upper()]); _c = []
for _i, _w in enumerate(WORDS):
    _x = WORDS[_i + 1] if _i + 1 < len(WORDS) else None
    if _c and len(' '.join(x[2] for x in _c) + ' ' + _w[2]) > 17: _fl()
    _c.append(_w); _t = ' '.join(x[2] for x in _c); _co = len(_nr(_w[2])) <= 3 and not re.search(r'[,.:…?!»]$', _w[2])
    if (not _x or _x[3] != _w[3] or re.search(r'[.:…?!»]$', _w[2]) or (_w[2].endswith(',') and not _t.startswith('«')) or (not _co and (len(_c) >= 2 or len(_nr(_w[2])) >= 9)) or (_x and len(_nr(_x[2])) >= 9 and not _co) or len(_c) >= 3): _fl()
def subt(t):
    r = ''
    for i, c in enumerate(CH_):
        nx = CH_[i + 1] if i + 1 < len(CH_) else None
        if t >= c[0] - .04 and (not nx or t < nx[0] - .04): r = '' if ((nx and nx[0] - c[1] > .7 and t > c[1] + .35) or (nx and c[2].startswith('A LA GR') and t > c[1] + .06) or (not nx and t > c[1] + .5)) else c[2]
    return r
