# escenas105d.py — frases 7 a 14: el cielo, el depósito, el sellazo, el retrovisor, el bar y la señora.
FD = dict(B["12"]["furgon"]); FDZ = FD["p"][2]; Z19 = B["19"]["furgon"]["p"][2]; FU_ = bch("17", "fu")["foot"]; ST = B["17"]["sello"]
COCHES = [([29, .02, -7.4], -1.531), ([19.3, .02, -8.4], -1.621), ([19.6, .02, -14.4], -1.471), ([22.6, .02, -15.2], -1.571), ([30.4, .02, -13.6], -1.631), ([21.9, .02, -7.9], -1.541)]
# ---------- el furgón en cada momento (a partir del depósito) ----------
XF0 = 6.0
def furgon_dep(t):
    if t < T_ARR - .15 + .0:
        z = kl(t, [(T_PUM + .20, FDZ), (T_PUM + .55, FDZ - 4.6), (T_PUM + .75, FDZ - 4.7), (T_ARR, FDZ - 4.7)]); y = .02 + .55 * hop((t - T_PUM - .20) / .35) + .12 * hop((t - T_PUM - .55) / .18); return dict(p=[26, round(y, 4), round(z, 4)], ry=-pi / 2, rueda=round((z - FDZ) / .52, 3), rz=round(.10 * hop((t - T_PUM - .20) / .45), 4), cartel=1 if t > T_PEG + .06 else 0, cartelA=round(26 * golpe(t, T_PEG + .06, 7, 24) + 9 * golpe(t, T_PUM + .3, 2.5, 13), 2))
    if t < T_MEM:
        z = kl(t, [(T_ARR + .02, FDZ - 4.7), (T_ARR + .82, Z19), (T_V11 - .02, Z19 + .05), (T_REU - .02, .2), (T_MEM + 1, .5)]); tr = math.sin(t * 61) * visto(t, T_ARR - .15, T_ARR + .05); return dict(p=[26, round(.02 * (z < -3.3) + .02 * abs(tr), 4), round(z, 4)], ry=-pi / 2, rueda=round((z - FDZ) / .52, 3), rz=round(.018 * tr + .05 * golpe(t, T_ARR + .82, 5, 15), 4), rx=0, faros=round((0 if t < T_ARR - .12 else .25 if visto(t, T_ARR - .04, T_ARR + .02) else .8) * (1 - .75 * ss(T_ARR + .5, T_ARR + 1.0, t)), 3), cartel=1, cartelA=round(-3 + 8 * golpe(t, T_ARR + .82, 4, 14), 2))
    PK = T_APA + .12; x = PZ[0] - (PZ[0] - XF0) * (1 - (1 - (1 - lin(T_V12 - .1, PK, t)) ** 1.35)); b = golpe(t, PK, 5, 15) if t > PK else 0; return dict(p=[round(x, 4), 0, round(3.4 + (PZ[2] - 3.4) * ss(PK - .5, PK, t), 4)], ry=round(RYZ * eo((t - PK + .32) / .32), 4), rueda=round((x - XF0) / .52, 3), giroR=round(.10 * math.sin(t * 2.4) * (t < PK - .4) - .35 * hop((t - PK + .45) / .5), 3), rz=round(-.030 * b, 4), multa=1, multaS=B["21"]["furgon"].get("multaS", 1), cartel=1, cartelA=round(-38 - 14 * golpe(t, PK, 3, 11), 1) if t > PK else 0)
def Fv(t): f = furgon_dep(t); m = marco(f["p"], f["ry"]); return lambda q: (lambda r: [r[0], r[1] + f["p"][1], r[2]] if len(r) == 3 else r)(m(q))
def dentro(t, s, id, K, zB=0., vol=0, **ex):      # él al volante: las manos en el aro, que gira
    F = Fv(t); f = F([1.42, 0, 2.23]); f[1] = .40 + F([0, 0, 0])[1]; g = furgon_dep(t).get("giroR", 0) * 1.2; a = F([2.05, 1.76 + .27 * math.sin(g), 2.23 + .27 * math.cos(g)]); b = F([2.05, 1.76 - .27 * math.sin(g), 2.23 - .27 * math.cos(g)]); K = dict(K); K.setdefault("L", [(0, anca(a))]); K.setdefault("R", [(0, anca(b))])
    if vol: r = -8 + g * 57.3; s.ch.append(ob("vol" + id, "volante", F([2.12, 1.70, 2.23]), 1.55, r, zBias=.3)); s.ch += [ob("puv%d%s" % (d, id), "puno", F([2.16, 1.72 - d * -.27 * math.sin(g), 2.23 - d * .27]), 1.5, r, zBias=.4, dir=d) for d in (-1, 1)]
    return pj(s, "pi", id, f, K, legs=dict(hip=[0, 0], L=[0, 0], R=[0, 0], kneeOut=.2), zBias=zB, libre=[a + [.075], b + [.075]], sinpisa=1, **ex)
# ================= 7 · TRES HELICÓPTEROS =================
T_MEM = fr3(T_REU + .34)
def cielo(t, s):
    if not visto(t, T_V7 + .1, T_V8 + 1.0): return
    H11 = B["11"]["helis"]; L = []
    for j, h in enumerate(H11):
        a = T_HEL - .40 + .16 * j; e = eo((t - a) / 1.0, 3); D = [[-16, 6, 4], [17, 7, 2], [2, 13, 14]][j]; bz = [.25 * N(t * 1.7, j), .22 * N(t * 2.1, j + 5), .2 * N(t * 1.3, j + 9)]; sale = 9 * ss(T_NAD, T_NAD + 1.6, t); p = [h["p"][i] + D[i] * (1 - e) + bz[i] - (sale * [.5, -.7, .6][j] if i == 0 else 0) for i in range(3)]
        w = [5.5 * math.sin(t * 1.5 + j * 2.1), 0, 2.2 * math.sin(t * 1.1 + j)]; f = [h["foco"][i] + w[i] for i in range(3)]
        if j == 2: x = kl(t, [(T_HEL, 17.5), (T_HEL + .5, 21), (T_NAD - .05, 24.4), (T_NAD + .32, 26.2), (T_NAD + .8, 33.5), (T_NAD + 2, 40)]); f = [x, .2, h["foco"][2] + 3.2 * ss(T_HEL + .3, T_NAD, t)]      # este pasa justo por encima del furgón… y sigue
        L.append(dict(p=r3(p), ry=round(h.get("ry", 0) + .10 * math.sin(t * 1.3 + j), 3), rz=round(-.22 * (1 - e) * [1, -1, .6][j] + .05 * N(t * 2, j + 3), 3), foco=r3(f), rad=h.get("rad", 2.2), s=h.get("s", 1), i=round(ss(a + .2, a + .5, t), 3)))
    s.ex["helis"] = L
def vigia(t, s):      # el de los prismáticos: mira a todas partes menos detrás
    if not visto(t, T_V7 + 1.0, T_V8 + 1.0): return
    f = bf("12", "po"); g = T_PRO + .10; m = T_MAL + .22; x = f[0] + .22 * ss(g, g + .3, t)
    pj(s, "po", "poV", [x, f[1]], dict(c=[(0, "k_sospecha"), (g, "k_deadpan"), (m, "k_aburrido"), (m + .75, "k_orgullo")], L=[(0, (-.215, 1.75)), (m + .02, (-.23, 1.50)), (m + .12, (-.27, 1.18)), (m + .22, (-.34, .84))], R=[(0, (.215, 1.75)), (m + .02, (.23, 1.50)), (m + .12, (.27, 1.20)), (m + .22, (.30, .96)), (m + .70, (.27, 1.02))], le=[(0, -9), (T_NAD + .5, 7), (g, -6), (m, 3)], lk=[(0, (-.7, .8)), (T_NAD + .5, (.8, .7)), (g, (-.6, .5)), (m, (.2, 0)), (m + .5, (-.7, .2))], ti=[(0, -8), (T_NAD + .5, 9), (g, -7), (m, 4), (m + .6, -5)], be=[(0, -30), (T_NAD + .5, 20), (g, -24), (m, 6)], imp=[(g, .05), (m, -.05)]), prism=1 if t < m else None, oR=O("prism", 1.0, round(-14 * ss(m, m + .3, t)), x=round(-150 + 60 * ss(m, m + .35, t)), y=round(-20 + 40 * ss(m, m + .35, t))) if t >= m else None)
# ================= 8 · LA COLA =================
P13 = {w: bf("13", w) for w in ("pi", "se", "no", "ba")}; P14 = bf("14", "pi"); P15 = {w: bf("15", w) for w in ("pi", "po", "se", "no")}
def reloj(t): m = 140 + 180 * ss(T_TRE - .15, T_TRE + 1.05, t) + max(0, t - T_TRE - 1.05) * .5; return [int(m // 60), round(m % 60, 2)]
def horas(t): return ss(T_TRE - .15, T_TRE + 1.05, t)
def cola(t, s):
    if not visto(t, T_V8 + .35, T_PUM + .2): return
    s.ex["relojO"] = reloj(t); h = T_TRE - .12; pa = [h + .22 * j for j in range(6)]; cg = T_ENT + .28; z = lambda L, k: [(a, L[(j + k) % len(L)]) for j, a in enumerate(pa)]      # tres horas en un segundo: cambian de postura a golpes
    # el cordón de la cola: ella se apoya en él y se mece
    ci = dict([p for p in B["14"]["props"] if p["k"] == "cinta"][0]); in_ = 1 - ss(T_FAL - .3, T_FAL + .5, t); ti_ = (.05 + .035 * math.sin(t * 4.2) + .05 * golpe(t, h + .2, 3, 11)) * in_; qC = [ci["p"][0] - .286 * math.cos(ci["ry"]), .05 + .71, ci["p"][2] + .286 * math.sin(ci["ry"]) + .71 * ti_]
    if t < T_FAL + .8: s.ex["props"] = [p for p in s.ex["props"] if not (p["k"] == "cinta" and p["p"] == ci["p"])] + [dict(ci, r=[round(ti_, 4), ci["ry"], 0])]
    if t < T_V9 + .4: s.ex["props"] = s.ex["props"] + [dict(k="silla", p=[P13["ba"][0], .054, P13["ba"][1] - .16], ry=.5, s=1.0)]
    # él
    if t < T_V10 + .3 or True:
        fin = T_FAL - .10; K = [(T_V8, *P13["pi"]), (fin, *P13["pi"]), (fin + .55, *P14), (T_V9 - .05, *P14), (T_V9 + .4, *P15["pi"]), (T_V10 - .05, *P15["pi"]), (T_V10 + .1, P14[0] + 2.3, P14[1] + .5), (T_V10 + .22, P14[0] + 2.0, P14[1] + .5), (T_TRA + .16, *P14), (T_SEL - .30, *P14), (T_SEL + .12, 34.7, -6.9), (99, 34.7, -6.9)]
        if t < T_SEL + .5:
            f, d, v, vx = camino(t, K); lg, w, b, k = anda("pi", d, v, vx, 150, 110); L, R = bra(w); mu = T_FCP - .02; Q = [36.12, 1.32, -8.62]; an = visto(t, T_TRA - .1, mu)
            c = pj(s, "pi", "piC", f, dict(c=[(0, "k_aburrido"), (h, "k_ido"), (h + .66, "k_alivio"), (T_TRE + 1.0, "k_aburrido"), (fin, "k_contento"), (T_FOT - .55, "k_deadpan"), (T_FOT + .05, "k_preocupado"), (T_V9 + .1, "k_ido"), (T_FIJ + .1, "k_susto"), (T_FIJ + .75, "k_ido"), (T_PEG - .1, "k_alivio"), (T_V10, "k_chulo"), (mu, "k_pillo")],
                L=[(0, (-.36, .76))] + z([(-.30, .92), (-.44, .74), (-.16, .62), (-.40, .84)], 0) + [(T_TRE + 1.0, (-.34, .78)), (fin, (-.30, .90)), (fin + .5, (-.36, .76)), (T_FOT, (-.44, .98)), (T_V9, (-.30, .74)), (T_FIJ + .1, (-.34, .66)), (T_TRA - .1, (-.34, 1.12)), (mu, (-.30, .80))],
                R=[(0, (.16, 1.02))] + z([(.20, 1.10), (.30, .84), (.50, 1.36), (.32, .92)], 1) + [(T_TRE + 1.0, (.18, 1.00)), (fin + .42, anca([36.66, 1.33, -8.46])), (T_V9 + .1, (-.02, .96)), (T_V10, (.40, 1.80)), (mu - .12, (.36, 1.98)), (mu, anca(Q)), (T_SEL - .02, (.34, .96))],
                le=[(0, -3)] + z([5, -6, 8, -4], 0) + [(T_TRE + 1.0, -4), (fin + .2, 6), (T_FOT, -8), (T_FIJ, -9), (T_PEG - .1, 2), (T_V10, 8), (mu, 11), (T_SEL - .02, -3)], lk=[(0, (-.2, -.3))] + z([(.4, .6), (-.6, 0), (0, -.7), (.7, .2)], 0) + [(T_TRE + 1.0, (.7, .1)), (fin, (.7, .1)), (T_FOT + .05, (.3, -.7)), (T_FOT + .4, (.7, .1)), (cg, (.9, 0)), (T_FIJ + .62, (-.3, .1)), (T_FIJ + 1.0, (.9, 0)), (T_PEG - .1, (.8, .1)), (T_V10, (.6, .1)), (T_SEL, (.7, .7))],
                ti=[(0, -4)] + z([7, -8, 10, -5], 0) + [(T_TRE + 1.0, -6), (fin, 5), (T_FOT, 9), (T_FIJ, -4), (T_PEG - .1, 6), (T_V10, -6), (mu, 6)], be=[(0, 14)] + z([-20, 30, -10, 24], 0) + [(fin, -10), (T_FOT, 34), (T_FIJ, -30), (T_FIJ + .8, -36), (T_PEG, 10), (T_V10, 0)], imp=[(T_FOT, -.09), (T_FIJ + .05, .05), (mu, -.06)] + [(a, .03) for a in pa]), legs=lg if k > .08 else None, gotaA=1 if visto(t, T_FIJ + .1, T_V10) else None, oR=O("papel", .85, -8) if visto(t, T_V10 - .02, mu + .04) else O("multa", .85, 6) if t < T_V10 - .02 else None)
            if visto(t, T_FIJ + .1, T_V10): c["n2"] = dict(ex=dict(g=1, o="oo"))
    if t >= T_FCP: s.ex["multaM"] = dict(p=[36.3, 1.26, -8.72], r=[0, round(.10 + .3 * golpe(t, T_FCP, 9, 20), 3), 0]); polvo(s, T_FCP, [36.2, 1.32, -8.6], .30, 5, 12, .35, "#eaf6f2")
    # la señora: no pierde detalle de la multa ni de la brocha
    fs = P13["se"]; f, d, v, vx = camino(t, [(T_V8, *fs), (T_FAL - .42, *fs), (T_FAL + .12, *P15["se"]), (99, *P15["se"])]); lg, w, b, k = anda("se", d, v, vx, 130, 90)
    if t < T_PEG + .7: pj(s, "se", "seC", f, dict(c=[(0, "k_sospecha"), (h, "k_duda"), (h + .66, "k_sospecha"), (T_TRE + 1.0, "k_pillo"), (T_FAL, "k_sospecha"), (cg, "k_sorpresa"), (T_FIJ + .9, "k_miedo")], L=[(0, (-.16, .98)), (cg, (-.10, 1.12))], R=[(0, anca(qC)), (T_TRE + 1.0, (.20, 1.26)), (T_FAL, (.3, .72)), (cg, (.34, 1.24))], le=[(0, 3)] + z([-5, 7, -3, 9], 1) + [(T_TRE + 1.0, 9), (T_FAL, 2), (cg, -7)], lk=[(0, (.8, -.3)), (h, (.7, .6)), (h + .44, (.8, -.5)), (T_TRE + 1.0, (.9, -.4)), (cg, (.7, .1))], ti=[(0, 5)] + z([-6, 8, -4, 7], 0) + [(T_TRE + 1.0, 9), (T_FAL + .3, -6), (T_FAL + .9, 8), (T_FAL + 1.4, -4), (cg, -5), (T_FIJ + .3, 6)], be=[(0, 0), (T_TRE + 1.0, 20), (cg, -26)], imp=[(cg, .06)]), legs=lg if k > .08 else None, oL=O("bolso", .85), zBias=.04, libre=[qC + [.09]] if t < T_TRE + 1.0 else None)
    # el novio: se le va marchitando el ramo de esperar
    fn = P13["no"]; f, d, v, vx = camino(t, [(T_V8, *fn), (T_FAL + .75, *fn), (T_FAL + .76, P15["no"][0] + .75, P15["no"][1] + .2), (T_ENT, P15["no"][0] + .75, P15["no"][1] + .2), (T_ENT + .5, *P15["no"]), (99, *P15["no"])]); lg, w, b, k = anda("no", d, v, vx, 150, 110)
    if t < T_PEG + .7: pj(s, "no", "noC", f, dict(c=[(0, "k_triste"), (h + .22, "k_aburrido"), (h + .7, "k_llanto"), (T_TRE + 1.2, "k_triste"), (cg, "k_sorpresa"), (T_FIJ + .9, "k_miedo")], L=[(0, (-.3, .8))] + z([(-.36, .92), (-.26, .70), (-.40, .80)], 0), R=[(0, (.15, .98)), (h + .2, (.18, .86)), (h + .7, (.26, .66)), (cg, (.20, .98))], le=[(0, -3)] + z([6, -7, 4, -5], 0) + [(cg, 6)], lk=[(0, (.3, -.6)), (h, (-.5, .3)), (h + .5, (.2, -.8)), (cg, (-.7, 0))], ti=[(0, 6)] + z([-9, 11, -6, 9], 1) + [(cg, 0), (cg + .55, 8), (T_FIJ + .6, -6)], be=[(0, 20), (h + .7, 44), (cg, -10)]), legs=lg if k > .08 else None, oR=O("ramo", .8, round(24 * ss(h, h + 1, t))))
    if t < T_V9 + .1: pj(s, "ba", "baC", P13["ba"], dict(c=[(0, "k_aburrido"), (h + .3, "k_ido"), (h + .9, "k_deadpan")], L=[(0, (-.22, .62)), (h + .3, (-.26, .66)), (h + .9, (-.22, .60))], R=[(0, (.22, .62)), (h + .2, (.14, 1.02)), (h + .8, (.24, .60))], le=[(0, 0)] + z([-6, 5, -3, 11], 0), lk=[(0, (.5, 0)), (h, (-.4, .5)), (h + .6, (.4, -.4))], ti=[(0, 0)] + z([8, -7, 6, 14], 0), be=[(0, 0), (h + .8, 36)]), legs=dict(hip=[0, 215], L=[-34, 0], R=[34, 0], rotL=-10, rotR=10, kneeOut=.55))      # sentado
def funcionario(t, s):
    if not visto(t, T_V8 + .5, T_PUM + .26): return
    a = T_FAL + .30; no_ = visto(t, a, T_FOT + .5); su = T_SEL - .02; gp = T_PUM
    y = kl(t, [(su, .70), (su + .32, 2.36), (gp - .26, ST["p"][1]), (gp - .09, ST["p"][1] + .22), (gp, 1.29), (gp + .3, 1.29)]); zz = kl(t, [(su, -9.42), (su + .3, ST["p"][2]), (gp - .09, ST["p"][2] - .05), (gp, -8.86), (gp + .3, -8.86)]); vaiv = .11 * math.sin((t - su) * 13) * visto(t, su + .2, gp - .1) * (1 - ss(gp - .35, gp - .1, t)); P = [ST["p"][0] + vaiv, y + .05 * golpe(t, gp, 9, 30), zz]; sel = t >= su
    if sel: s.ex["sello"] = dict(p=r3(P), r=[round(.12 * (1 - ss(gp - .08, gp, t)), 3), 0, round(-.05 * (1 - ss(gp - .08, gp, t)) + vaiv * 1.2, 3)], s=ST["s"]); q = ss(su + .1, gp - .08, t); s.ex["sombra"] = dict(p=[36.3, 1.285, -8.72], s=round(.12 + .62 * q, 3))
    K = dict(c=[(0, "k_aburrido"), (T_FOT + .3, "k_deadpan"), (T_FCP, "k_deadpan"), (su, "k_esfuerzo"), (gp - .16, "k_rabia")], L=[(0, (-.30, .46)), (T_FCP + .1, (-.36, .60))], R=[(0, (.30, .50)), (a - .1, (.36, .98)), (T_FOT + .5, (.30, .52)), (T_FCP + .1, (.32, .74))], le=[(0, 3), (a, -4 + 3 * math.sin((t - a) * 13) * no_), (T_FCP, 6), (su, 0), (su + .1, -14 * vaiv / .11 * .5)], lk=[(0, (-.2, -.6)), (a, (.5, .3)), (T_FOT + .5, (-.2, -.7)), (T_FCP, (-.4, -.4)), (su, (0, .8)), (gp - .08, (0, -.4))], ti=[(0, 4), (a, 7 * math.sin((t - a) * 13) * no_), (T_FCP, -7), (su, 0)], sq=[(0, 1), (su + .1, .92), (gp - .22, 1.10)], imp=[(T_FCP, .05)])
    if no_: K["R"] = [(0, (.36 + .10 * math.sin((t - a) * 13), .98))]
    if sel: K["L"] = [(0, anca([P[0] - .27, P[1] + .08, P[2]]))]; K["R"] = [(0, anca([P[0] + .27, P[1] + .08, P[2]]))]
    pj(s, "fu", "fuC", FU_, K, legs=dict(hip=[0, round(40 * (su < t < gp) * abs(vaiv) * 9, 1)], L=[0, 0], R=[0, 0], kneeOut=.5), zBias=.05, oL=O("boli", .9) if not sel else None, sinpisa=1)
# ================= 9 · EL POLICÍA =================
P16 = bf("16", "po")
def policia(t, s):
    if visto(t, T_ENT - .05, T_PEG - .02 + .30) and t < T_V16 + .42:
        e = EN(cb("15"), 1420, 3.3); fo = P15["po"]; K = [(T_ENT, *e), (T_FIJ - .18, *fo), (99, *fo)]; f, d, v, vx = camino(t, K); lg, w, b, k = anda("po", d, v, vx, 190, 150); L, R = bra(w, .30, .82); c_ = T_FIJ + .06
        pj(s, "po", "poO", f, dict(c=[(0, "k_deadpan"), (T_FIJ - .2, "k_sospecha"), (T_FIJ + .55, "k_rabia"), (T_FIJ + 1.05, "k_sospecha"), (T_PEG - .42, "k_contento")], L=[(0, L), (T_FIJ - .15, (-.10, .74)), (T_FIJ + .5, (-.30, .98)), (T_PEG - .5, (-.52, 1.30))], R=[(0, R), (T_FIJ - .15, (.40, .76)), (T_PEG - .5, (.40, .90))], le=[(0, -9), (T_FIJ - .2, 5), (c_, -13), (T_FIJ + .6, -17), (T_PEG - .45, -2)], lk=[(0, (-.6, 0)), (T_FIJ, (-.95, 0)), (T_FIJ + .55, (-.95, -.4)), (T_FIJ + .8, (-.95, .3)), (T_PEG - .45, (-.5, -.3))], ti=[(0, -4), (c_, -11), (T_FIJ + .6, -6), (T_PEG - .45, 7)], be=[(0, -20), (c_, -44), (T_PEG - .45, 0)], imp=[(T_FIJ - .18, -.06), (c_, .06)]), legs=lg if k > .08 else None, oL=O("cartel", .66) if t > T_PEG - .46 else None)
    if visto(t, T_V16 + .42, T_V10 + .55):
        pg = T_PEG + .06; F = B["16"]["furgon"]; mb = marco(FD["p"], FD["ry"]); A = mb([-.62, 1.40 + 0, 1.75 + 1.46]); al = lambda u: [A[0], 1.14 + .44 * (.5 + .5 * math.cos(u * 11)), A[2] - .62 + .16 * u]
        c0 = bch("16", "po"); H0 = [24.58, 1.40, -10.66]; q = al(max(0, t - pg - .22)) if t > pg + .2 else [H0[0], 1.46, H0[2]]; ok_ = T_BUS + .12
        pj(s, "po", "poF", P16, dict(c=[(0, "k_contento"), (pg, "k_esfuerzo"), (pg + .25, "k_orgullo"), (ok_, "k_contento"), (T_ENF + .15, "k_orgullo")], L=[(0, (-.30, 1.70)), (pg - .05, anca(q)), (ok_, (-.34, .84))], R=[(0, (.50, 1.86)), (pg, (.44, 1.3)), (pg + .3, (.36, .78)), (ok_, (.30, 1.24)), (T_ENF, (.42, 1.80))], le=[(0, 6), (pg, -14), (pg + .3, -5 + 3 * math.sin(t * 11)), (ok_, 6), (T_ENF, -3)], lk=[(0, (-.6, .2)), (pg + .2, (-.8, .1)), (ok_, (-.8, .2)), (ok_ + .35, (0, 0)), (T_ENF, (-.1, .1))], ti=[(0, 7), (pg, -9), (pg + .3, -4), (ok_, 8), (T_ENF, -5)], be=[(0, 20), (pg, -30), (ok_, 6)], imp=[(pg, .08), (T_ENF, .04)]), oL=O("cartel", .92) if t < pg else None)
        polvo(s, pg, [24.5, 1.8, -10.6], .55, 7, 33, .45); sacude(s, pg, 5, 8, .28)
T_V16 = T_PEG - .62
# ================= 10 · EL SELLAZO =================
V18 = B["18"]["vuelo"]; J_VER = 4      # el verde, a la derecha y arriba: que no lo tape la cabeza de él
def _verde(X=680, Y=470, D=10.2): C = cb("18"); p, f, r, u, k, _ = ejes(C); a, b = (X - 540) / k * D, (960 - Y) / k * D; return [round(p[i] + f[i] * D + r[i] * a + u[i] * b, 3) for i in range(3)]
PVER = _verde(); F18 = bf("18", "pi"); G18 = [c for c in B["18"]["chars"] if c.get("hatOf")]; G18 = G18[0]["foot"] if G18 else [F18[0] + .3, 3.3, F18[1] + .1]; FZ18 = bch("18", "fu"); SE18 = B["18"]["sello"]
def sellazo(t, s):
    e = s.ex; gp = T_PUM; u = t - gp
    if visto(t, T_SEL - .1, gp): q = ss(T_SEL, gp - .15, t); e["hemiI"] = round(e["hemiI"] * (1 - .42 * q), 3); e["vin"] = round(e["vin"] + (.80 - e["vin"]) * q, 3)      # silencio: se va la luz
    if visto(t, gp - .02, gp + .5):
        vuelan(s, gp, [36.3, 1.34, -8.60], [0, 3.2, 3.6], 26, 71, 1.0, 4.2, .6, 9, .1, "gotaR"); polvo(s, gp, [36.3, 1.35, -8.5], .9, 7, 72, .4, "#ff5a68", .38)
    sacude(s, gp, 16, 34, .5); sacude(s, gp + .22, 12, 18, .6)
    if visto(t, gp + .10, T_ARR - .05):
        cr = back((u - .10) / .42, 1.3); fin = ss(T_LLA2 - .25, T_ARR - .15, t); o = dict(B["18"]["onda"]); k0 = o.get("s", 1); ro = ss(gp + .62, T_LLA2, t); o.update(s=round(max(.03, k0 * (.10 + .90 * cr) * (1 + .05 * u + .13 * ro)), 4), h=round(o.get("h", 1) * (1 + .07 * math.sin(u * 7)) * (1 - .48 * ro) * (1 - .97 * fin), 4), d=round(o.get("d", 0) - .7 * fin, 3)); e["onda"] = o
        for j in range(5): a = gp + .16 + .13 * j; vuelan(s, a, [31.6 - .5 * j, 2.2, -6.6 - .4 * j], [-3.2, 6.0, .4], 9, 81 + j, 1.15, 3.6, 1.25, 9, .05, "gotaR"); vuelan(s, a, [32.6, 2.2, -6.8], [-3.4, 5.4, .2], 4, 91 + j, 1.1, 3.4, 1.5, 5.0, .05, "hoja")
    # los coches, uno detrás de otro: suben, se quedan flotando… y caen aparcados
    if t > gp:
        V = []; caen = {}
        for j, (P, ry) in enumerate(COCHES):
            w = V18[j] if j < len(V18) else 0
            if w and j == J_VER: w = PVER + list(w[3:])
            if not w: V.append(0); continue
            a = gp + .40 + .085 * j; z = T_LLA2 - .22 + .13 * j; k = .16 * ss(a - .06, a + .14, t) + .84 * eo((t - a - .10) / .42, 3); g = lin(z, z + .30, t) ** 2.2; fl = [.18 * N(t * 1.3, j), .30 * math.sin((t - a) * 1.6 + j) * k, .14 * N(t * 1.1, j + 3)]; q = k * (1 - g); W = w[:3]; salpica(s, a + .02, [mix(P[0], W[0], .16), 1.6, mix(P[2], W[2], .16)], 9, 400 + j, (-1.2, 4.6, .3), 3.0, 1.0, .8, "gotaR"); rr = [w[3], w[4] if w[4] is not None else ry, w[5]]; gi = (.5 * (t - a) + 1.5 * lin(a + .35, z, t) ** 1.4) * k * (1 - g); W = [W[0], W[1] - .26 * W[1] * lin(a + .45, z, t) ** 1.6, W[2]]
            b = abs(golpe(t, z + .30, 6, 17)) * .32 * (t > z + .30); alz = .025 * math.sin(t * 52) * visto(t, z + .4, z + 1.5); V.append([round(P[0] + (W[0] + fl[0] - P[0]) * q, 4), round(P[1] + (W[1] + fl[1] - P[1]) * q + b, 4), round(P[2] + (W[2] + fl[2] - P[2]) * q, 4), round((rr[0] + gi * .5) * q + .10 * b, 4), round(ry + (rr[1] - ry) * q, 4), round((rr[2] + gi * (.6 if j % 2 else -.6)) * q + alz, 4)]); polvo(s, z + .29, [P[0], .1, P[2] + 1.4], 1.3, 6, 100 + j, .6); sacude(s, z + .29, 5, 13, .25)
        e["vuelo"] = V
        B0 = [28.35, 1.10, -3.75]; W = B["18"]["barreraP"]; k = eo((u - .20) / .45); g = ss(T_ARR - .62, T_ARR - .25, t)
        if t < T_ARR - .25: q = k * (1 - g); fin_ = -78 * pi / 180 * g; e["barreraP"] = [round(B0[i] + (W[i] - B0[i]) * q + (.25 * math.sin(t * 1.7) * q if i == 1 else 0), 4) for i in range(3)] + [round(W[3] * q + fin_ + (t - gp) * 1.1 * q, 4), round(W[4] * q, 4), round(W[5] * q, 4)]
    if t >= T_ARR - .25 and t < T_V12: e["barrera"] = round(78 + 7 * golpe(t, T_ARR - .25, 5, 14), 2)
    # el funcionario, asomado a la ventana con su sello
    if visto(t, gp + .26, T_ARR + .3):
        fz = FZ18["foot"]; P = SE18["p"]; bo = .10 * abs(golpe(t, gp + .3, 4, 12)); P = [P[0], P[1] + bo, P[2]]; e["sello"] = dict(SE18, p=r3(P)); ry_ = SE18["r"][1]
        pj(s, "fu", "fuV", fz, dict(c=[(0, "k_malvado"), (gp + 1.0, "k_orgullo"), (T_LLA2 + .1, "k_deadpan")], L=[(0, anca([P[0], P[1] + 1.0, P[2] - .11]))], R=[(0, anca([P[0], P[1] + .96, P[2] + .11]))], le=[(0, 5 * math.sin(t * 5)), (gp + 1.0, -4)], lk=[(0, (-.4, .4)), (T_LLA2, (-.6, -.2))], ti=[(0, 5), (gp + 1.0, -6), (T_LLA2, 4)]), H=FZ18.get("H", 1.5), zBias=.05, sinpisa=1, legs=dict(hip=[0, 0], L=[0, 0], R=[0, 0]))
    N18 = bch("18", "no")      # S: el novio pasa volando con su ramo, y se queda flotando
    if N18 and visto(t, gp + .24, T_ARR - .05):
        cr_ = ss(.10, .60, t - gp); q = eo((t - gp - .24) / .5, 3); g = lin(T_LLA2 - .02, T_LLA2 + .30, t) ** 2; fn = P3(N18["foot"]); y = .02 + (fn[1] - .02 + .22 * math.sin((t - gp) * 2.2)) * (1 - g); ft = [33.6 + (fn[0] - 33.6) * q, y - 1.7 * (1 - cr_), -6.4 + (fn[2] + 6.4) * q]; ai = g < 1; w = math.sin(t * 13) * ai
        pj(s, "no", "noV", ft, dict(c=[(0, "k_susto"), (gp + .9, "k_sorpresa"), (T_LLA2 + .3, "k_alivio")], L=[(0, (-.62, 1.5 + .14 * w)), (T_LLA2 + .3, (-.34, .8))], R=[(0, (.60, 1.5 - .14 * w)), (T_LLA2 + .3, (.2, .98))], le=[(0, 14 + 5 * math.sin((t - gp) * 2.6)), (T_LLA2 + .3, 0)], lk=[(0, (-.6, -.4)), (gp + 1.1, (.2, -.8))], ti=[(0, 8 * math.sin((t - gp) * 3.1))], imp=[(T_LLA2 + .3, -.12)]), legs=dict(hip=[0, 0], L=[-120 + 60 * w, -90], R=[130 + 60 * w, -60], rotL=-25, rotR=25, kneeOut=.6) if ai else None, sinpisa=1 if ai else None, sinSil=1 if ai else None, noContacto=1 if ai else None, zBias=.35, oR=O("ramo", .8, round(12 * w)))
    # él sale volando por la ventana y cae de pie; el gorro, después
    a, b = gp + .17, gp + .66
    if visto(t, a, T_V11):
        ca = b; vu = lin(a, b, t); A = [33.6, 1.6, -6.4]; hs = T_LLA2 - .05; fu_ = T_ARR - .34; ir = visto(t, fu_, 99); Z = [22.6, -8.0]
        if t < fu_ + .09:
            if vu < 1: ft = arco(t, a, b, A, P3(F18), 1.1); lg = dict(hip=[0, 0], L=[-170, -150], R=[190, -110], rotL=-30, rotR=30, kneeOut=.7)
            else:
                f, d, v, vx = camino(t, [(b, *F18), (b + .16, F18[0] - .14, F18[1]), (fu_, F18[0] - .14, F18[1]), (fu_ + .42, 25.3, -10.3), (fu_ + .9, 25.3, -10.3)]); ft = f; lg, w, _b, k = anda("pi", d, v, vx, 190, 160); q = abs(golpe(t, b, 6, 13)); re = visto(t, b + .44, b + .92); wr = math.sin((t - b - .44) * 21) * hop((t - b - .44) / .48); en_ = ss(b + .16, b + .28, t) * (1 - ss(b + .42, b + .52, t)); lg = lg if t > fu_ else dict(hip=[round(60 * wr), round(190 * q + 20 + 150 * en_ + 40 * abs(wr))], L=[round(-60 - 150 * wr), round(-110 * max(0, wr))], R=[round(60 - 150 * wr), round(-110 * max(0, -wr))], kneeOut=.6); ft = [f[0] + .10 * wr + .14 * ss(b + .30, b + .60, t) * (1 - ss(b + .95, b + 1.15, t)), f[1]]
            pj(s, "pi", "piV", ft, dict(c=[(0, "k_susto"), (b + .1, "k_sorpresa"), (b + .24, "k_susto"), (b + .62, "k_esfuerzo"), (b + .98, "k_ido"), (hs, "k_pillo"), (T_LLA2 + .30, "k_chulo")], L=[(0, (-.62, 1.50)), (b + .05, (-.50, .90)), (b + .22, (-.56, 1.80)), (b + .52, (-.74, 1.36)), (b + .66, (-.62, 1.66)), (b + .80, (-.72, 1.10)), (b + .98, (-.40, .90)), (hs, (-.34, 1.62)), (hs + .3, (-.34, .80))], R=[(0, (.60, 1.60)), (b + .05, (.50, .80)), (b + .22, (.58, 1.78)), (b + .52, (.70, 1.62)), (b + .66, (.76, 1.20)), (b + .80, (.62, 1.56)), (b + .98, (.36, .94)), (hs, (.30, 1.66)), (hs + .3, (.34, .78))], le=[(0, 14), (b, -12), (b + .22, -16), (b + .52, 19), (b + .72, -15), (b + .98, 3), (hs, 4), (fu_, 10)], lk=[(0, (.7, .5)), (b + .2, (.9, .5)), (b + .5, (.6, -.7)), (b + .98, (.1, .95)), (hs - .3, (-.1, .9)), (hs + .08, (0, 0)), (T_LLA2 + .35, (.8, .1))], ti=[(0, -10), (b, 10), (b + .22, 9), (b + .52, -14), (b + .72, 12), (b + .98, -6), (hs, 4)], be=[(0, -50), (b, 40), (b + .22, 46), (b + .52, -44), (b + .72, 36), (b + .98, 0), (hs, 0)], imp=[(b, -.16), (b + .30, -.13), (hs, -.10)]), legs=lg, sinhat=1 if t < hs else None, sinpisa=1 if vu < 1 else None)
        for j_, (a_, n_) in enumerate(((b + .16, 16), (b + .34, 12), (b + .56, 9))): salpica(s, a_, [F18[0] + 1.3, 1.5 - .5 * j_, F18[1] - .5], n_, 520 + j_, (-3.0, 2.4, .7), 1.8, .8, .75, "gotaR")      # la cresta le cae encima
        for j_ in range(4): salpica(s, b + .46 + .12 * j_, [F18[0] - .1, .05, F18[1] + .15], 5, 530 + j_, (-.5 + .5 * (j_ % 2), 1.7, .5), 1.6, .5, .5, "gotaR")      # y patina en el charco
        if t < hs:      # el gorro de papel: sube, planea y le cae en la cabeza
            q = [F18[0] - .14, 0, F18[1] + .02]; y = kl(t, [(a, 2.6), (gp + .75, G18[1]), (gp + 1.4, G18[1] + .10), (hs, 1.98)]); x = kl(t, [(a, 32.6), (gp + .55, G18[0] + .5), (gp + 1.4, G18[0] + .1), (hs, q[0] + .02)]); s.ch.append(dict(hatOf="pi", id="gorro", foot=r3([x, y, kl(t, [(a, -6.3), (gp + .55, G18[2]), (hs, q[2])])]), rot=round(-34 * math.cos((t - gp) * 4.2) * (1 - ss(hs - .25, hs, t)) + 5, 1), H=1.45, zBias=.4, mTono=.10, somT="#f4f2f9"))
    polvo(s, T_ARR - .10, [24.4, .4, FDZ - 1.0], 1.6, 8, 120, 1.0); polvo(s, T_ARR - .05, [27.6, .4, FDZ - 1.0], 1.6, 8, 121, 1.0)
    for j in range(3): polvo(s, T_ARR + .2 + .2 * j, [24.7 + 2.6 * (j % 2), .3, Z19 - 2.0 + j * .9], 1.2, 6, 124 + j, .7)
    polvo(s, T_ARR + .82, [24.8, .25, Z19 + 2.4], .9, 6, 130, .6); polvo(s, T_ARR + .82, [27.2, .25, Z19 + 2.4], .9, 6, 131, .6)
P19 = {w: bf("19", w) for w in ("me", "po")}
ME19 = [27.30, -2.95]; CAPO = lambda t: [26.72, 1.44, furgon_dep(t)["p"][2] + 3.30]      # el mecánico, a un lado del morro, y el punto del capó donde da la palmada
def arrancan(t, s):
    if not visto(t, T_ARR - .60, T_MEM): return
    ap = T_V11 + .02; X = T_ARR + .62      # se apartan de un salto cuando sale
    for w, sg in (("me", 1), ("po", -1)):
        f0 = P19[w] if w == "po" else ME19; f, d, v, vx = camino(t, [(0, f0[0] + 2.6 * sg, f0[1] + .3), (T_ARR + .04, f0[0] + 2.6 * sg, f0[1] + .3), (T_ARR + .50, *f0), (ap, *f0), (ap + .30, (28.45 if sg > 0 else 23.35), f0[1] + .3), (99, (28.45 if sg > 0 else 23.35), f0[1] + .3)]); air = .45 * hop((t - ap) / .30); lg = dict(hip=[0, 0], L=[-90, -90], R=[100, -80], kneeOut=.6) if air > .02 else (lambda q: q[0] if q[3] > .08 else None)(anda(w, d, v, vx, 180, 140, .2))
        if w == "me":
            m = .10 * math.sin(t * 15); K = dict(c=[(0, "k_carcajada"), (X - .1, "k_contento"), (X + .3, "k_orgullo"), (ap, "k_guinio")], L=[(0, (-.50, 1.45 + m)), (X - .14, (-.36, 1.46)), (X - .04, anca(CAPO(t))), (ap + .1, (-.40, 1.52))], R=[(0, (.50, 1.45 - m)), (X - .12, (.40, 1.10)), (X, (.24, 1.02)), (ap + .2, (.36, .86))], le=[(0, -4 + 20 * m), (X - .14, 6), (X, -21), (ap, 4)], lk=[(0, (-.6, .1)), (X, (-.6, -.4)), (ap + .1, (-.8, .1))], ti=[(0, 6), (X, -9), (ap, 7)], be=[(0, -16), (X, -36), (ap, 10)], imp=[(X, -.05), (ap + .3, -.08)]); k = dict(oR=O("llave", 1.0, 20))
        else: K = dict(c=[(0, "k_deadpan"), (T_ARR, "k_sorpresa"), (X - .1, "k_orgullo")], L=[(0, (-.36, .76)), (ap + .1, (-.44, 1.0)), (ap + .4, (-.34, .76))], R=[(0, (.36, .78)), (T_ARR, (.48, 1.1)), (X - .05, (.40, 1.80))], le=[(0, 2), (T_ARR, -7), (X, -3)], lk=[(0, (.4, .1)), (T_ARR, (.8, 0)), (X, (.4, 0)), (ap + .3, (.8, .1))], ti=[(0, 5), (T_ARR, -6), (X, 0)], be=[(0, 0), (T_ARR, -20), (X, -10)], imp=[(X, .06), (ap + .3, -.08)]); k = {}
        pj(s, w, w + "D", f, K, legs=lg, air=air, **k)
        if w == "me": h_ = CAPO(X + .1); polvo(s, X + .10, [h_[0], h_[1] + .05, h_[2] + .1], .28, 5, 155, .4)
    s.ex["cabina"] = 1
    if t >= T_ARR - .25: dentro(t, s, "piG", dict(c=[(0, "k_chulo"), (T_V11 + .3, "k_pillo"), (T_REU - .1, "k_chulo")], le=[(0, 0), (T_ARR + .82, 5), (T_V11, -4)], lk=[(0, (.1, 0)), (X, (.4, .1)), (T_V11 + .2, (0, 0)), (T_REU - .2, (-.8, .1))], ti=[(0, 0), (T_ARR + .82, 8), (T_V11 + .1, -5), (T_REU - .2, 5)], imp=[(T_ARR + .82, .05)]))
    if t > T_V11 + .02: s.ex["espejo"] = dict(p=ESP(t), r=[0, 0, 0], s=ESs)
ESs = .30
def ESP(t): f = furgon_dep(t)["p"]; return r3([24.22, 2.26 + f[1], f[2] + 2.74])
# ================= 11 · EL RECUERDO (dentro del retrovisor) =================
PM = bf("20b", "pi"); CM = cb("20b")
def cam_mem(t): a = [(T_MEM - 1.2, hac(CM, -.10, (.35, 0, 0))), (T_COC, hac(CM, .02, (.12, 0, 0))), (T_NPR + .2, hac(CM, .10, (.20, .0, 0), 0, 2)), (T_SOL, hac(CM, .13, (.10, 0, 0), 0, 2)), (T_PAG + .3, hac(CM, .24, (-.05, .06, .3), 0, -4)), (T_V12 + 1.2, hac(CM, .32, (-.08, .06, .3), 0, -4))]; return kl(t, a)
def recuerdo(t):
    global CAM
    CAM = cam_mem(t); s = S_(); s.t = t; s.i = round(t * FPS); s.ch, s.fx, s.bg, s.ob, s.ex, s.pos, s.rot, s.sc = [], [], [], [], {}, {}, {}, {}
    L = luz_de("20b"); s.ex.update({k: (round(v, 3) if not isinstance(v, list) else r3(v)) for k, v in L.items()}); s.ex["props"] = B["20b"].get("props") or []; s.ex["gobo"] = B["20b"].get("gobo") or []; s.ex["hide"] = B["13"].get("hide") or []; s.ex["furgon"] = dict(ver=0); s.ex["relojO"] = [11, round(5 + (t - T_MEM) * .4, 2)]
    pa = T_PAG - .05; id_ = T_PAG + .28; se = T_COC - .10; du = T_NPR + .05
    pj(s, "pi", "piM", [PM[0] + .10 * ss(se, se + .25, t) - .06 * ss(pa - .2, pa, t), PM[1]], dict(c=[(0, "k_contento"), (se + .5, "k_carcajada"), (du + .55, "k_duda"), (T_SOL - .15, "k_ido"), (pa + .02, "k_sospecha"), (id_ + .1, "k_orgullo"), (id_ + .75, "k_pillo")], L=[(0, (-.36, .80)), (se, (-.44, .92)), (du + .3, (-.44, .96)), (T_SOL, (-.34, .76)), (id_, (-.12, 1.14))], R=[(0, anca([36.86, 1.33, -8.46])), (se - .14, (.18, .66)), (se, (.50, 1.44)), (se + .30, (.46, 1.32)), (se + .52, (.52, 1.46)), (du + .16, anca([36.86, 1.33, -8.46])), (T_SOL - .16, (.16, .60)), (T_SOL + .16, (.38, .98)), (pa - .12, (.40, 1.06)), (pa, anca([36.62, 1.46, -8.75])), (id_ - .05, (.36, .84))], le=[(0, 3), (se - .1, 6), (se, -9), (se + .5, -5), (du + .3, 4), (pa, 10), (id_, -3)], lk=[(0, (.6, .1)), (se - .08, (-.9, .1)), (se + .4, (.7, .1)), (du + .5, (.8, 0)), (T_SOL, (.6, -.3)), (pa + .1, (.7, -.2)), (id_, (.1, .5)), (id_ + .55, (0, 0))], ti=[(0, -4), (se, -9), (se + .4, 6), (du + .4, 11), (pa, 3), (id_, -8), (id_ + .55, 6)], be=[(0, 0), (se, -24), (du + .3, 14), (pa, 30), (id_, -10)], b=[(se + .05, se + .5)], imp=[(se, .05), (id_ + .1, .06)]), oR=O("billetes", round(.30 + .65 * eo((t - T_SOL - .12) / .20), 3)) if visto(t, T_SOL + .12, pa + .04) else O("llavero", .80, round(9 * math.sin((t - se) * 9))) if visto(t, se - .08, du + .24) else None)
    if t >= pa + .04: s.ob += [dict(k="billete", p=[36.60 + .012 * (j % 2), 1.275 + .012 * j, -8.70 + .010 * (j % 3)], r=[0, .28 + .07 * math.sin(j * 2.3), 0], s=1.35, fijo=1) for j in range(7)]; polvo(s, pa + .04, [36.6, 1.32, -8.62], .22, 5, 340, .3, "#eaf6f2")
    o = visto(t, T_SOL - .15, pa + .1); g_ = .05 * math.sin((t - T_SOL) * 19) * o
    pj(s, "fu", "fuM", bch("20b", "fu")["foot"], dict(c=[(0, "k_aburrido"), (T_SOL - .1, "k_deadpan"), (pa + .1, "k_orgullo")], L=[(0, (-.30, .50)), (se + .2, (-.34, .62)), (du, (-.24, .50))], R=[(0, (.28, .52)), (du + .1, (.34, .72)), (T_SOL - .12, (.30 + g_, .66)), (pa + .06, (.10, .62))], le=[(0, 3), (du, -5), (T_SOL - .1, -9), (pa + .1, 4)], lk=[(0, (-.1, -.7)), (se + .3, (.2, -.7)), (du + .2, (-.2, -.6)), (pa + .06, (.1, -.6))], ti=[(0, 5), (T_MEM + .4, -4), (se + .2, 5), (du, -7), (du + .55, 5), (du + 1.1, -5), (T_SOL, 4), (pa + .1, -6)], b=[(du + .1, du + .5)]), zBias=.05, sinpisa=1, oL=O("boli", .9), legs=dict(hip=[0, 0], L=[0, 0], R=[0, 0], kneeOut=.4))
    return cierra(t, s, 0)
# ================= 12 · PAGÓ LA MULTA =================
C21L = (lambda F: [[F[0] - B["21"]["furgon"]["p"][0], F[1], F[2] - B["21"]["furgon"]["p"][2] + 1.75], [F[3] - B["21"]["furgon"]["p"][0], F[4], F[5] - B["21"]["furgon"]["p"][2] + 1.75], F[6], F[7]])(cb("21"))
E21 = [2.06, 2.70, 1.75]; R21 = math.atan2(C21L[0][0] - E21[0], C21L[0][2] - E21[2]); T_ESP2 = T_V12 + .72
def _rx(a): c, s = math.cos(a), math.sin(a); return [[1, 0, 0], [0, c, -s], [0, s, c]]
def _ry(a): c, s = math.cos(a), math.sin(a); return [[c, 0, s], [0, 1, 0], [-s, 0, c]]
def _mm(A, B): return [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
def girado(a, b, q, o): M_ = _mm(_rx(a), _ry(b)); return [o[i] + sum(M_[i][j] * q[j] for j in range(3)) for i in range(3)]
def papel(a, b, ry): m = _mm(_mm(_ry(ry), _mm(_rx(a), _ry(b))), [[0, 1, 0], [0, 0, 1], [1, 0, 0]]); y = math.asin(max(-1, min(1, m[0][2]))); return [math.atan2(-m[1][2], m[2][2]), y, math.atan2(-m[0][1], m[0][0])]      # la hoja (tumbada) puesta de pie y pegada a la multa
def al_volante(t, s):
    if not visto(t, T_V12 - .02, T_BAJ + .02): return
    s.ex["cabina"] = .42; m = T_MU2 - .12; ri = .5 + .5 * math.sin(t * 15)
    dentro(t, s, "piH", dict(c=[(0, "k_deadpan"), (T_V12 + .7, "k_chulo"), (T_PM - .25, "k_guinio"), (m + .2, "k_pillo"), (T_V13 + .15, "k_contento")], le=[(0, -2), (T_COM + .6, 5), (T_PM - .3, -4), (T_APA + .12, 11)], lk=[(0, (.1, 0)), (T_COM + .3, (-.5, .1)), (T_COM + .9, (.3, 0)), (T_PM - .3, (0, 0)), (m, (.9, .3)), (m + .5, (.1, 0)), (T_V13, (.7, 0))], ti=[(0, 0), (T_COM + .3, -6), (T_COM + .9, 7), (T_PM - .3, -8), (m, 7), (T_V13, 0)], be=[(0, 0), (T_COM + .6, 20), (m, -14)], imp=[(T_PM - .25, .05), (T_APA + .12, -.10)]), zB=B["21"]["chars"][0].get("zBias", .16), vol=1); s.ex["furgon"]["vol"] = 0
    # la multa cuelga del revés (papel en blanco) y no se lee PAGADO hasta que la voz dice «pagó la multa»: ahí gira
    a = .10 * math.sin(t * 5.1) + .16 * golpe(t, T_MU2 - .05, 3, 9) + .5 * golpe(t, T_APA + .12, 2.5, 9); u = lin(T_PM + .04, T_MU2 - .02, t); th = pi * back(u ** 1.7, 1.3) + .16 * math.sin(t * 3.7) * (1 - u); s.rot["multaR"] = [round(a, 4), round(th, 4), 0]
    if th < 2.9: x = furgon_dep(t); s.ob.append(dict(k="reverso", p=Fv(t)(girado(a, th, [.0135, -.30, 0], [1.93, 2.64, 1.75])), r=papel(a, th, x["ry"]), s=1.55, fijo=1))
    if t < T_ESP2: F = Fv(t); s.ex["espejo"] = dict(p=F(E21), r=[0, round(R21, 4), 0], s=.26)
# ================= 13 · UN CAFÉ =================
T_BAJ = T_APA + .22; P22 = bf("22", "pi")
def bar(t, s):      # toldo y pizarra: están en su sitio desde que la cámara sale hacia allí
    if t < T_V13 + .16 or t > T_V14 + .75: return
    C_ = cb("22"); p_, f_, r_, u_, k_, _ = ejes(C_); sb = .55 * (1 - ss(T_V13 + .55, T_V13 + 1.05, t)) + .55 * ss(T_V14 - .02, T_V14 + .30, t); D_ = 1.75; tp = [p_[i] + f_[i] * D_ + u_[i] * (960 - 85) / k_ * D_ + (sb + .012 * math.sin(t * 2.3) if i == 1 else 0) for i in range(3)]
    if sb < .54: s.ch.append(ob("toldo", "toldo", tp, 1.45, 1.1 * math.sin(t * 1.9), zBias=1.5))
    s.ch.append(ob("pizarra", "pizarra", EN(C_, 905, 3.05), 2.35, 0, (0, 470), zBias=.4))
def cafe(t, s):
    if t < T_BAJ or t > T_V14 + .75: return
    F = Fv(t); A = F([1.42, 0, 3.35]); d2 = T_DO2; va = d2 + .62; salt = lin(T_BAJ, T_BAJ + .34, t)
    if salt < 1: ft = arco(t, T_BAJ, T_BAJ + .34, [A[0], 1.0, A[2] - .3], [A[0] + .3, 0, A[2] + .9], .55); lg = dict(hip=[0, 0], L=[-140, -60], R=[150, -130], rotL=-20, rotR=20, kneeOut=.6); d = 0; w = 0; k = 0
    else:
        q = [A[0] + .3, A[2] + .9]; f, d, v, vx = camino(t, [(T_BAJ + .34, *q), (T_CAF + .02, *P22), (va, *P22), (va + .75, P22[0] + 2.1, P22[1] + 1.35), (va + 1.4, P22[0] + 4.4, P22[1] + 2.2)]); ft = f; lg, w, b, k = anda("pi", d, v, vx, 170, 130)
    L, R = bra(w, .28, .84); pj(s, "pi", "piB", ft, dict(c=[(0, "k_esfuerzo"), (T_BAJ + .34, "k_chulo"), (T_CAF, "k_contento"), (va, "k_guinio"), (va + .3, "k_chulo")], L=[(0, (-.54, 1.4)), (T_BAJ + .36, L), (T_CAF, (-.34, .76)), (va + .1, L)], R=[(0, (.54, 1.5)), (T_BAJ + .36, R), (d2 - .10, (.26, 1.0)), (d2, (.44, 1.50)), (d2 + .3, (.40, 1.40)), (va + .12, R)], le=[(0, 8), (T_BAJ + .34, -8), (T_CAF - .3, 6), (T_CAF, -4), (d2, 5), (va, 9)], lk=[(0, (.3, 0)), (T_BAJ + .5, (.6, 0)), (T_CAF, (.1, 0)), (d2 + .45, (-.7, .1)), (va, (.8, 0))], ti=[(0, 0), (T_BAJ + .34, 8), (T_CAF, -6), (d2, 7), (va, -4)], be=[(0, 0), (T_BAJ + .34, 40), (T_CAF, 0), (d2, -14)], b=[(d2 + .04, d2 + .56)], imp=[(T_BAJ + .34, -.12), (d2, .05)]), legs=lg if (k > .08 or salt < 1) else None, oR=O("dos", 1.05, 0) if visto(t, d2 - .05, va + .08) else None, sinpisa=1 if salt < 1 else None)
    polvo(s, T_BAJ + .34, [A[0] + .3, .05, A[2] + 1.0], .5, 6, 140, .5); pk = T_APA + .12
    for q in ([-1.95, 0, 3.0], [2.15, 0, 3.0]): g = F(q); polvo(s, pk - .1, [g[0], .15, g[2]], .9, 6, 141 + int(q[0]), .7)
# ================= 14 · LA SEÑORA =================
def TF(p): q = TZ_([p[0], 0, p[-1]]); return [q[0], p[1], q[2]] if len(p) == 3 else [q[0], q[2]]
def ENT(C, X, D): return EN(C, X, D)
TIPF = TF(TIP0); PF_ = TF(F0P); CUB = bch("01", ob="cubo"); CUBF = TF([CUB["foot"][0], CUB["foot"][-1]]); RAYP = TF([0, 0]) + [RYZ]; UC = (12.59 + 3.76 - 3.86) / 23.8; RAYF = lambda t: kl(t, [(0, UC), (TOT - .40, UC), (TOT, U0)]); TC = [3.98, 0, 4.12]; PHF = [TIPF[0] + .25, TIPF[1] - .2]
def senora(t, s):
    if t < T_V14 - .1: return
    m = T_MOJ; dp = T_BRC - .02; ap = TOT - .34; E0 = [PF_[0] + 2.6, PF_[1] - .9]; lle = T_SEN + .15; ag = ss(T_SEN + .35, T_SEN + .62, t); f, d, v, vx = camino(t, [(T_V14, *E0), (lle, *PF_), (99, *PF_)]); lg, w, b, k = anda("se", d, v, vx, 150, 100); lg = lmix(lg if k > .05 else dict(hip=[0, 14], L=[0, 0], R=[0, 0]), AGA, ag); cu = P3(CUBF)
    cub = arco(t, T_SEN - .02, T_SEN + .22, [f[0] + .25, .5, f[1] + .2], cu, .15) if t < T_SEN + .22 else cu; s.ch.append(ob("cuboF", "cubo", cub, CUB["H"], 0 if t > T_SEN + .22 else 6, tuple(CUB["pivot"]), suelo=1, zBias=.3)); 
    if t > T_SEN + .22: polvo(s, T_SEN + .22, [cu[0], .05, cu[2] + .1], .3, 5, 150, .35); salpica(s, T_SEN + .22, [cu[0], .55, cu[2]], 7, 151, (0, 2.0, .3), 1.0, .4, .6)
    if t > T_SEN + .20: s.ch.append(ob("charcoF", "charco", TF([bch("01", ob="charco")["foot"][0], bch("01", ob="charco")["foot"][-1]]), round(bch("01", ob="charco")["H"] * max(.03, back((t - T_SEN - .20) / .30, 1.3)), 4))) if bch("01", ob="charco") else 0
    sac = T_SEN + .62      # S: del bolso diminuto sale la brocha gigante
    up = [cu[0] + .10, cu[1] + .74, cu[2] + .05]; fnd = [cu[0] - .06, cu[1] + .12, cu[2] + .03]; sal = [fnd[0], cu[1] + .56, fnd[2]]; bo_ = [f[0] + .42, .64, f[1] + .10]; SB = sac + .36; yc = None; gy = 0; TP = P3(TIPF); TQ = TF(TC); E_ = HB / 1700
    if t < sac: tip = None
    elif t < SB: v_ = lin(sac - .03, SB, t); y_ = bo_[1] - 666 * E_ + 700 * E_ * (v_ * .7 + .3 * eo(v_)); tip = [bo_[0], y_, bo_[2]]; yc = 404 - (bo_[1] - y_) / E_; gy = max(-190, min(0, yc - 60))
    elif t < m: tip = mix([bo_[0], bo_[1] + 34 * E_, bo_[2]], up, back((t - SB) / .30, 1.2))
    elif t < dp - .02: tip = mix(up, fnd, eo((t - m) / .18)); tip[1] += .07 * abs(math.sin((t - m - .18) * 13)) * (t > m + .18)      # entra hasta la virola y remueve
    elif t < dp + .14: tip = mix(fnd, sal, ss(dp - .02, dp + .14, t))
    elif t < ap - .06: u = ss(dp + .14, ap - .06, t); tip = mix(sal, TQ, u); tip[1] += .10 * hop(u) ** .8
    else: rr_ = rayaEn(RAYF(t))[0]; tip = P3(mix(TQ, TP, ss(ap - .06, TOT, t))); tip = P3(TF(rr_)) if False else tip
    K = dict(c=[(0, "k_chulo"), (T_SEN + .1, "k_sospecha"), (sac, "k_pillo"), (m, "k_contento"), (dp + .15, "k_pillo"), (ap - .05, "k_chulo")], L=[(0, (-.16, .98)), (sac - .20, (.40, .97)), (SB + .04, (-.34, .86)), (m, (-.40, .98)), (dp + .1, (-.36, .78)), (ap, (-.42, .84))], R=[(0, (.36, .84)), (T_SEN + .2, (.32, .60)), (sac - .16, (.28, .90))], le=[(0, -6), (T_SEN + .2, 5), (sac, -7), (m, 4), (dp + .1, 6), (ap, 5)], lk=[(0, (-.7, 0)), (T_SEN + .1, (.8, .1)), (T_SEN + .5, (-.8, .1)), (sac, (.3, -.2)), (m, (.3, -.7)), (dp + .12, (0, 0)), (ap - .06, (-.5, -.5))], ti=[(0, -5), (T_SEN + .1, 8), (T_SEN + .5, -8), (sac, 5), (dp, -7), (ap, 0)], be=[(0, -10), (sac, 16), (ap, 0)], imp=[(sac, .07), (m + .1, -.04)])
    if tip:
        rt = kl(t, [(sac, 5), (SB, 3), (SB + .3, 19), (m, 15), (m + .16, 5), (dp + .10, 7), (dp + .30, 46), (ap - .02, 46), (ap + .12, 38), (ap + .21, 23), (TOT, RB)]) + 3.2 * math.sin((t - sac) * 9) * ss(SB + .1, SB + .3, t) * (1 - ss(m - .15, m, t)); sn, c = math.sin(rad(rt)) * (404 - gy) * E_, math.cos(rad(rt)) * (404 - gy) * E_; _, _, r, uu, _, _ = ejes(CAM); q = [tip[0] + r[0] * sn, tip[1] + c, tip[2] + r[2] * sn]; vv = [CAM[i] - q[i] for i in range(3)]; n = math.sqrt(sum(a * a for a in vv)); g = [q[i] + vv[i] / n * .22 for i in range(3)]; K["R"] = [(0, anca(q, 0, 1))]
    c = pj(s, "se", "seF", f, K, legs=lg, oL=O("bolso", .85), libre=[q + [.10]] if tip else None)
    if tip:
        d_ = {} if m + .1 < t < ap - .07 and tip[1] < cu[1] + .36 else dict(goteo=1) if t < ap - .07 and t > m + .1 else dict(seca=1, **(dict(corta=round(yc, 1)) if yc is not None else {})) if t <= m + .1 else dict(apoyo=1, mr=round(rt - RB, 2), mk=round(max(.12, eo((t - ap + .06) / (TOT - 1 / FPS - ap + .06))), 3) if t < TOT - 1.5 / FPS else 1); den = visto(t, m - .02, dp + .16); s.ch += [ob("cuboD", "cubo", [cub[0], cub[1], cub[2] + .06], CUB["H"], 0, tuple(CUB["pivot"]), suelo=1, frente=1, zBias=.36)] if den else []; s.ch.append(ob("brochaF", "brocha", tip, HB, rt, (0, 404), zBias=1.1, **d_)); s.ch.append(ob("punoF", "puno", g, MD["se"][0] * 1.4, rt, zBias=1.3, dir=-1))
        for a in (m + .10, m + .30): salpica(s, a, [cu[0], .85, cu[2]], 7, 160 + int(a * 10) % 7, (0, 2.0, .3), 1.2, .42, .6)
        for j in range(5):
            a = dp + .14 + j * .08; salpica(s, a, [tip[0], tip[1], tip[2]], 1, 170 + j, (0, -.2, 0), .3, .5, .4)
        salpica(s, ap - .06, TQ, 10, 180, (-.5, 2.0, .4), 1.6, .45, .5)
    # al fondo, las luces naranjas de la grúa que ya viene
    x = kl(t, [(T_SEN + .4, 8.0), (TOT + .2, 15.6)]); s.ex["grua"] = dict(p=[round(x, 3), 0, 4.6], ry=0, giro=round(t * 9, 3), rueda=round(x / .42, 3), brazo=32, pata=0)
