# escenas105c.py — frases 2 a 6: los guardias en el banco, el municipal, la mano levantada, la grúa y el rectángulo.
P4 = {w: bf("04", w) for w in ("gg", "gl")}; P5 = bf("05", "mu"); P6 = {w: bf("06", w) for w in ("pi", "mu", "se")}; P6["no"] = [P6["se"][0] - 1.35, P6["se"][1] + .05]; P7 = dict(pi=[P6["pi"][0] + .10, P6["pi"][1] + .08], se=[P6["pi"][0] - .95, P6["pi"][1] - .42]); D7 = [P7["pi"][0] - bf("07", "pi")[0], P7["pi"][1] - bf("07", "pi")[1]]      # el encuadre 07, llevado al sitio donde está de pie
SUELTO = lambda n, q: [c for c in B[n]["chars"] if c.get("ob2", {}).get("k") == q + "105"]
def quietos(t, s):      # cubos y charcos: están en su sitio desde antes de que llegue la cámara
    for n, a, b, qs in (("01", -9, T_RUN + .45, ("cubo", "charco")), ("03", T_RUN - .55, T_V2 + .9, ("cubo", "charco")), ("06", T_V4 - .3, T_V5 + 1.0, ("cubo", "charco"))):
        if a <= t < b:
            for q in qs:
                for j, c in enumerate(SUELTO(n, q)):
                    c = dict(c, id="q%s%s%d" % (n, q, j)); ac = T_CIE + .15
                    if n == "03" and q == "cubo":      # el cubo también lo planta él al salir: antes taparía la brocha
                        if t < ac: continue
                        if t < ac + .20: c["foot"] = r3(arco(t, ac, ac + .20, [-4.55, .7, 2.6], P3(c["foot"]), .45)); c["H"] = round(c["H"] * mix(.35, 1, lin(ac, ac + .10, t)), 4)
                    if n == "03" and q == "charco" and t < T_CIE: continue
                    s.ch.append(c)
CU6 = P3(SUELTO("06", "cubo")[0]["foot"]) if SUELTO("06", "cubo") else [-1.3, 0, 5.6]; P9 = {w: bf("09", w) for w in ("gg", "gl")}; P10 = {w: bf("10", w) for w in ("in", "gg")}
# ---------- el municipal: entra, pisa y va dejando el rastro ----------
KM = [(T_V3 - .1, 5.6, 4.9), (T_PIS, 2.75, 4.14), (T_PIS + .30, 2.20, 4.42), (T_PIS + .70, 1.35, 4.72), (T_NAR - .02, *P5), (T_V4 + .1, *P5), (T_V4 + .75, *P6["mu"]), (T_DOB + .02, *P6["mu"]), (T_DOB + .55, P6["mu"][0] + 2.6, P6["mu"][1] - .5), (999, P6["mu"][0] + 2.6, P6["mu"][1] - .5)]
def _huellas():
    H_ = []; t = T_PIS + .02; f0 = camino(t, KM)[0]; d0 = 0; sg = 1
    while t < T_NAR - .02:
        t += 1 / 60; f, d, v, vx = camino(t, KM); f2 = camino(t + .03, KM)[0]
        if math.dist(f, f0) > .40: a = math.atan2(f2[0] - f[0], f2[1] - f[1]); H_.append((t, [round(f[0] + .13 * sg * math.cos(a), 3), round(f[1] - .13 * sg * math.sin(a) + .06, 3), round(a, 3)])); f0 = f; sg = -sg
    return H_
HU = _huellas()
# ---------- la grúa y el furgón en la calle ----------
def gx(t): return kl(t, [(T_V5 - .2, 17.5), (T_V5 + .62, 6.95), (T_TIR - .12, 6.95), (T_TIR + .12, 7.55), (T_TIR + .35, 7.85), (T_TIR + .9, 9.6), (T_TIR + 1.5, 14.5), (T_TIR + 2.3, 27.0), (T_TIR + 3.2, 46)])
def vx_(t): return 0 if t < T_TIR else kl(t, [(T_TIR, 0), (T_TIR + .16, .62), (T_TIR + .35, .90), (T_TIR + .9, 2.65), (T_TIR + 1.5, 7.55), (T_TIR + 2.3, 20.05), (T_TIR + 3.2, 39)])
def calleV(t, s):
    e = s.ex; mece = sum(.035 * golpe(t, a, 5, 15) for a in (T_RUN + .62, T_CIE - .5, T_CIE)); f = dict(p=[0, 0, 1.75], ry=0, rx=round(mece, 4))
    if visto(t, T_V2 + .3, T_V3 + .9): e["pedestal"] = B["04"].get("pedestal", 1)
    elif t < T_V2 + .3: e["pedestal"] = B["04"].get("pedestal", 1)
    if t > T_V5 - .2:
        x = vx_(t); g = gx(t); te = T_TIR - .42; mo = 5 * eo((t - te) / .3) + 16 * back((t - T_TIR) / .30, 1.6) if t > te else 0; f.update(p=[round(x, 4), 0, 1.75], morro=round(mo + 1.6 * math.sin(t * 13) * (t > T_TIR + .3), 3), porton=round(.75 * back((t - T_TIR - .06) / .25, 2.0) + .16 * math.sin(t * 9) * (t > T_TIR + .4), 3) if t > T_TIR + .06 else 0, rueda=round(x / .52, 3), giroR=.12); pt = 27 * (ss(te, te + .34, t) if t < T_TIR else 1 - .50 * ss(T_TIR + .30, T_TIR + .8, t)) + (4 * golpe(t, T_TIR, 4, 17) if t > T_TIR else 0)
        e["grua"] = dict(p=[round(g, 4), 0, 1.75], pata=round(pt, 3), brazo=50, giro=round(t * 9, 3), rueda=round(g / .42, 3)); 
        if t > T_V5 + .68: e["grua"]["engancha"] = 1
        if g > 40: e.pop("grua"); f = dict(ver=0)
        if CAM[0] > 4.6: e["hide"] = e["hide"] + (B["08"].get("hide") or [])
        G0 = bch("08", "gr")
        if t < T_TIR + 1.7:      # el gruista rebota en la cabina
            a_ = rad(pt); ca, sa = math.cos(a_), math.sin(a_); gl_ = lambda x, y, z: [g - 1.65 + (x + 1.65) * ca - (y - .42) * sa, .42 + (x + 1.65) * sa + (y - .42) * ca, 1.75 + z]      # un punto de la grúa, con el morro levantado
            Hg = 1.25; bo = .07 * golpe(t, T_TIR, 4, 15) + .02 * math.sin(t * 13) * (t > T_TIR + .3); ph = a_ * .75; hc = gl_(1.03, 1.93 + bo, .62); ft = [hc[0] + 1.10 * Hg * math.sin(ph), hc[1] - 1.10 * Hg * math.cos(ph), hc[2]]; mg = lambda q: anca([ft[k] + (q[k] - ft[k]) * MD["gr"][0] / Hg for k in range(3)]); m1, m2 = gl_(.80, 1.52, .98), gl_(1.50, 1.52, .98)      # las manos, en el borde de la ventanilla
            pj(s, "gr", "gr", ft, dict(c=[(0, "k_aburrido"), (T_TIR - .42, "k_esfuerzo"), (T_TIR - .10, "k_susto"), (T_TIR + .45, "k_contento")], L=[(0, mg(m1))], R=[(0, mg(m2))], le=[(0, -4), (T_TIR - .42, 8), (T_TIR + .1, -8), (T_TIR + .5, 4)], lk=[(0, (-.7, 0)), (T_TIR + .5, (.6, 0))], ti=[(0, 5), (T_TIR, -10), (T_TIR + .5, 5)]), H=Hg, rot=round(-math.degrees(ph), 2), zBias=0, sinpisa=1, noCast=1, sinpalillo=1, noContacto=1, libre=[m1 + [.10], m2 + [.10], gl_(1.03, 1.99 + bo, .62) + [.40]])
        for j in range(4): polvo(s, T_TIR + .02 + j * .22, [gx(T_TIR + .02 + j * .22) - 1.65, .3, 3.1], 1.3, 6, 200 + j, .7)
        for j in range(5): a = T_TIR + j * .10; vuelan(s, a, [gx(a) - 1.4, .5, 2.9], [-3.0, 3.6, 1.0], 9, 210 + j, 1.7, 3.0, .45, 11, .05, "chispa")
        for j in range(7): a = T_TIR + .08 + j * .16; X = vx_(a); vuelan(s, a, [X - 3.2, 2.2, 1.75], [-.4, 6.8 - .5 * (j > 3), 1.5], 6, 220 + j, 1.35, 3.6, 2.3, 5.2, .06, "billete")
        sacude(s, T_TIR, 11, 14, .45); sacude(s, T_V5 + .62, 4, 9, .25); polvo(s, T_V5 + .6, [5.4, .3, 3.0], 1.0, 6, 240, .5)
    e["furgon"] = f; e["huellas"] = [h for a, h in HU if a <= t][:26] if t < T_V6 + .8 else B["10"].get("huellas") or []
    if t > T_V6 + 2 and CAM[1] > 8: e["huellas"] = []
# ================= 2 · LOS GUARDIAS EN EL BANCO =================
def guardias(t, s):
    if not visto(t, T_V2 - .2, T_V3 + .75): return
    b = T_BOL - .10; d = T_DOS; fi = T_V2 + .75; w = .045 * math.sin(t * 31) * visto(t, fi, T_LLV)
    pj(s, "gg", "gg", P4["gg"], dict(c=[(0, "k_aburrido"), (T_V2 + .9, "k_contento"), (T_LLV, "k_pillo"), (b + .4, "k_orgullo"), (d, "k_contento"), (d + .62, "k_carcajada")], L=[(0, (-.34, .80)), (T_LLV + .1, (-.30, .78)), (d + .62, (-.20, .86))], R=[(0, (.40, 1.10)), (T_V2 + 1.2, (.34, .84)), (T_LLV - .15, (.56, .98)), (T_LLV + .05, (.40, .66)), (b - .12, (.62, .94)), (b, (.38, .62)), (b + .17, (.56, .86)), (b + .30, (.38, .62)), (d - .13, (.30, .92)), (d, (.46, 1.44)), (d + .55, (.40, 1.30))],
        le=[(0, 4), (T_V2 + 1.2, -5), (T_LLV, 6), (b, 9), (b + .4, -6), (d, 5), (d + .62, -11)], lk=[(0, (.6, -.4)), (T_V2 + 1.1, (.1, 0)), (T_LLV, (.5, -.8)), (b + .4, (0, .1)), (d, (.4, .2)), (d + .4, (0, 0))], ti=[(0, -5), (T_V2 + 1.2, 7), (T_LLV, -8), (b + .4, 6), (d, -7), (d + .62, 9)], be=[(0, 0), (T_LLV, 20), (b + .4, -22), (d, -10), (d + .62, -30)], b=[(d + .02, d + .6)], imp=[(b, -.05), (b + .30, -.05), (d, .05), (d + .75, -.05), (d + .95, -.05)]), oR=O("dos", 1.25) if t > d - .05 else O("llave", .55, 10) if visto(t, T_LLV - .2, b) else None)
    pj(s, "gl", "gl", P4["gl"], dict(c=[(0, "k_deadpan"), (T_V2 + 1.1, "k_esfuerzo"), (T_LLV, "k_aburrido"), (b + .2, "k_duda"), (d + .2, "k_deadpan"), (d + .75, "k_contento")], L=[(0, (-.16, 1.02 + w))] + [(fi + .16 * j, (-.10 - .14 * (j % 2), 1.00 + .10 * ((j // 2) % 2))) for j in range(9)] + [(T_LLV, (-.16, 1.02)), (T_LLV + .5, (-.30, 1.30)), (b + .25, (-.18, 1.0)), (d + .3, (-.22, 1.36)), (d + .8, (-.30, .90))], R=[(0, (.26, .98)), (T_LLV + .4, (.34, .8)), (d + .3, (.40, 1.0)), (d + .8, (.34, .78))], le=[(0, -5), (T_LLV, 5), (b + .2, -6), (d + .3, 7), (d + .75, -5)], lk=[(0, (-.5, -.8)), (T_LLV, (-.7, -.3)), (b + .25, (.1, .1)), (d + .1, (-.8, .2)), (d + .8, (0, 0))], ti=[(0, 8), (T_LLV, -6), (b + .2, 8), (d + .3, -7), (d + .75, 7)], be=[(0, 20), (T_LLV, 0), (d + .75, -16)], imp=[(d + .9, -.05)]), oL=O("boli", .9))
    for j in range(4): a = fi + .1 + .30 * j; vuelan(s, a, [.30, 2.15, -4.4], [.9 - .6 * j, 3.6, 1.5], 2, 250 + j, 1.5, 2.6, 1.7, 5.0, .7, "hoja")
# ================= 3 · EL MUNICIPAL =================
def municipal(t, s):
    if not visto(t, T_V3 - .05, T_V5 + .75): return
    f, d, v, vx = camino(t, KM); lg, w, b, k = anda("mu", d, v, vx, 170, 130, .25); L, R = bra(w, .30, .84); o = T_NAR + .22; tr = T_MUL; T4 = T_V4 + .1
    bo = ["#ffc800" if t > T_PIS else "", "#ffc800" if t > T_PIS + .34 else ""]; q = visto(t, o, T4); ex = {}
    if q: lg = lmix(lg, dict(hip=[60, 90], L=[-120, 0], R=[130, 0]), ss(o, o + .25, t) * (1 - ss(tr + .28, tr + .6, t)))
    es = .035 * math.sin(t * 34) * visto(t, T_HAY - .25, tr - .12)
    if t < T4:
        K = dict(c=[(0, "k_aburrido"), (T_PIS + .30, "k_chulo"), (o, "k_sospecha"), (o + .55, "k_asco"), (T_HAY - .1, "k_sospecha"), (tr, "k_orgullo")], L=[(0, L), (o - .1, (-.22, .92))], R=[(0, R), (o - .1, (.02, .90)), (tr - .14, (-.10, .84)), (tr, (.44, 1.30)), (tr + .25, (.38, 1.24))], le=[(0, 5), (o, -34), (o + .45, -40), (T_HAY - .3, -20), (tr - .14, -24), (tr, 9)], lk=[(0, (-.6, .4)), (o, (-.4, -1)), (T_HAY - .3, (-.2, -.7)), (tr, (.1, .1)), (tr + .4, (.6, .2))], ti=[(0, -7), (T_PIS + .3, 7), (o, -4), (T_HAY - .2, 6), (tr, -9)], hd=[(0, (0, 0, 0)), (o, (-30, 60, -8)), (T_HAY - .3, (-14, 34, -4)), (tr, (0, 0, 0))], be=[(0, 0), (o, 30), (tr, -20)], imp=[(T_PIS, -.05), (tr, .07)])
        if es: K["R"] = [(0, (.03 + es, .92 + .4 * es))]
        ex = dict(oL=O("taco", .95, 0, l=-1) if t > o - .15 else None, oR=O("multa", .85, 8) if t > tr - .02 else O("boli", .9) if t > o - .1 else None)
    else:
        p = T_PRE; m = T_MAN; da = T_DOB - .22; K = dict(c=[(0, "k_orgullo"), (p - .15, "k_sospecha"), (T_BRO - .5, "k_rabia"), (T_BRO + .40, "k_duda"), (m + .10, "k_sorpresa"), (da + .1, "k_orgullo")], L=[(0, (-.22, .94)), (p - .1, (-.38, 1.02)), (p + .45, (-.32, .88)), (p + .8, (-.42, 1.04)), (T_BRO, (-.30, .90)), (m + .1, (-.26, 1.0)), (da - .1, (-.20, 1.1)), (da, (-.52, 1.08)), (da + .35, (-.30, .84))], R=[(0, (.42, 1.40)), (T4 + .16, (-.12, 1.0)), (T4 + .42, (.34, .84)), (p, (.44, 1.02)), (T_BRO + .45, (.24, 1.70)), (m + .1, (.40, .92))], le=[(0, 0), (p - .1, 6), (p + .45, -6), (T_BRO + .4, 4), (m + .1, 10), (da, -8)], lk=[(0, (.3, 0)), (p, (-.7, .1)), (p + .5, (-.2, .1)), (p + .85, (-.8, .1)), (T_BRO + .42, (-.1, 1)), (m, (-.8, .6)), (m + .5, (-.8, .1))], ti=[(0, -6), (p, 6), (p + .5, -5), (T_BRO + .4, 9), (m + .1, -7), (da, 6)], be=[(0, 0), (p, -20), (m + .1, -34), (da, 16)], b=[(tw(4, "quién"), T_BRO - .5)], imp=[(p, .04), (T_BRO + .40, -.05), (m + .1, .06)])
        if t > da: K["L"] = [(0, (-.52, 1.08)), (da + .35, (-.32, .84))]
        ex = dict(oL=O("taco", .95, 0, l=-1) if t < T4 + .32 else O("multa", .85, -6, l=-1) if t < da + .02 else None, oR=O("multa", .85, 8) if t < T4 + .32 else None)
        gt = T_BRO + .22      # S: el goterón le cae en el casco
        if visto(t, gt, gt + .20): u = (t - gt) / .20; s.ob.append(dict(k="gotaY", p=r3([f[0] + .02, 2.55 - .88 * u * u, f[1] + .05]), s=.8, r=[0, 0, 0]))
        salpica(s, gt + .20, [f[0] + .02, 1.68, f[1] + .1], 9, 260, (0, 1.7, .3), 1.6, .5, .6)
    pj(s, "mu", "mu", f, K, legs=lg if k > .05 or q else None, botas=bo if t > T_PIS else None, **ex)
    salpica(s, T_PIS, [2.70, .06, 4.16], 26, 270, (-.6, 3.4, .5), 2.6, .44, .8, "gotaP"); salpica(s, T_PIS + .34, [2.2, .06, 4.42], 14, 271, (-.4, 2.6, .5), 2.0, .38, .7, "gotaP"); sacude(s, T_PIS, 5, 13, .28)
    for a, h in HU: salpica(s, a, [h[0], .04, h[1]], 3, 280 + int(a * 7) % 40, (-.3, 1.3, .2), .9, .4, .4)
    if visto(t, tr, tr + .5): vuelan(s, tr, [f[0] + .1, 1.0, f[1] + .1], [.4, 2.2, .4], 4, 290, .4, 1.5, .5, 6, 0, "hoja")
# ================= 4 · LEVANTA LA MANO =================
BCAE = lambda u: arco(u, 0, 1, [P6["pi"][0] + .45, 1.30, P6["pi"][1] + .30], [CU6[0] - .02, CU6[1] + .46, CU6[2]], .06)      # de la mano al cubo
def levanta(t, s):
    if visto(t, T_V4 - .10, T_V5 + .60):
        p = T_PRE + .35; m = T_MAN; q = [(0, (-.02, -.1))]; f = lambda w, a: camino(t, [(0, *a), (T_DOB + .1, *a), (T_DOB + .6, *a), (999, *a)])[0]
        ap = ss(T_V4 - .1, T_V4 + .5, t); fs = camino(t, [(T_V4 - .1, P6["se"][0] - 2.1, P6["se"][1] + .1), (T_V4 + .40, *P6["se"]), (T_MAN + .25, *P6["se"]), (T_DOB + .30, *P7["se"]), (999, *P7["se"])]); lg, w, b, k = anda("se", *fs[1:], 130, 90)
        pj(s, "se", "seB", fs[0], dict(c=[(0, "k_sospecha"), (p, "k_deadpan"), (T_BRO + .1, "k_duda"), (m, "k_sorpresa"), (T_DOB + .2, "k_sospecha")], L=[(0, (-.16, .98)), (p, (-.12, 1.10))], R=[(0, (.3, .72)), (p + .2, (.34, .92)), (m, (.36, 1.2)), (T_DOB + .3, (.26, 1.20))], hd=[(0, (0, 0, 0)), (p, (-6, 24, -10)), (T_BRO + .1, (0, 0, 0))], le=[(0, 0), (p, 5), (p + .5, -2), (p + 1.0, 6), (m, -6)], lk=[(0, (.7, .1)), (p, (-.7, -1)), (T_BRO + .1, (-.7, .5)), (m, (-.6, .2)), (T_DOB + .2, (.7, 0))], ti=[(0, 5), (p, -8), (T_BRO + .1, 6), (m, -5)]), legs=lg if k > .08 else None, oL=O("bolso", .85))
        fn = camino(t, [(T_V4 - .1, P6["no"][0] - 2.0, P6["no"][1] + .1), (T_V4 + .55, *P6["no"]), (999, *P6["no"])]); ln = anda("no", *fn[1:], 140, 100)
        pj(s, "no", "noB", fn[0], dict(c=[(0, "k_preocupado"), (p + .1, "k_miedo"), (T_BRO + .2, "k_sorpresa")], L=[(0, (-.3, .78)), (p + .3, (-.36, .92))], R=[(0, (.15, .98)), (p + .1, (.10, 1.10)), (m, (.2, .96))], hd=[(0, (0, 0, 0)), (p + .12, (-6, 24, -8)), (T_BRO + .2, (0, 0, 0))], le=[(0, 2), (p + .1, -5), (m, 7)], lk=[(0, (.8, 0)), (p + .12, (.6, -1)), (p + .6, (-.6, -1)), (T_BRO + .2, (.6, .6))], ti=[(0, -5), (p + .12, 7), (p + .6, -6), (T_BRO + .2, 5)]), legs=ln[0] if ln[3] > .08 else None, oR=O("ramo", .7)) if t < T_DOB + .3 else 0
        f6 = P6["pi"]; f7 = P7["pi"]; K = [(0, f6[0] - 1.7, f6[1] + .15), (T_BRO - .12, f6[0] - 1.7, f6[1] + .15), (m - .06, *f6), (T_DOB, *f6), (T_DOB + .35, *f7), (999, *f7)]; fp, d, v, vx = camino(t, K); lg, w, b, k = anda("pi", d, v, vx, 160, 120)
        if t > T_BRO - .15:
            da = T_DOB - .20; do = T_DOB + .16; gu = T_DOB + .55; pa = gu + .22
            c = pj(s, "pi", "piD", fp, dict(c=[(0, "k_chulo"), (m, "k_deadpan"), (T_DOB, "k_contento"), (do + .1, "k_orgullo"), (pa, "k_pillo")], L=[(0, (-.30, .76)), (m - .1, (-.40, .90)), (da - .1, (.10, 1.0)), (da, (.46, 1.06)), (do, (-.02, 1.02)), (gu, (-.10, .84)), (pa, (-.04, .72)), (pa + .14, (-.18, .84)), (pa + .28, (-.04, .72))], R=[(0, (.10, 1.86)), (m - .12, (.12, 1.70)), (m, (.14, 2.06)), (T_DOB - .06, (.44, 1.62)), (T_DOB + .08, (.42, 1.0)), (do, (.14, 1.04)), (gu, (.02, .82)), (pa, (.32, .76))], le=[(0, -5), (m, 6), (da, 8), (do, -4), (gu, 5), (pa, -5)], lk=[(0, (.8, 0)), (m + .2, (.6, 0)), (do, (.1, -.8)), (gu, (.1, -.9)), (pa, (0, 0)), (pa + .3, (-.6, .1))], ti=[(0, 5), (m, -7), (da, 6), (do, -6), (pa, 7)], be=[(0, 10), (m, -26), (do, 10), (pa, -14)], imp=[(m, .07), (pa, -.05), (pa + .28, -.05)]), legs=lg if k > .08 else None, oR=O("brocha", 1.1, 180, arriba=1) if t < T_DOB else O("multaD", .8) if do + .06 < t < gu + .06 else None, oL=O("multa", .66, -4) if visto(t, da + .02, do + .06) else None)
            if t < T_DOB: [salpica(s, T_BRO + .3 + j * .5, [fp[0] + .2, 2.4, fp[1] + .1], 2, 300 + j, (0, .1, .2), .3, .5, .6) for j in range(4)]
    if visto(t, T_DOB - .02, T_V5 + 1.0): u = lin(T_DOB, T_DOB + .20, t); w_ = 9 * golpe(t, T_DOB + .16, 6, 20); s.ch.append(ob("brochaC", "brocha", BCAE(u), HB * .48, 14 + 150 * (1 - u) + w_, (0, 404), zBias=.2 if u >= .6 else 1.1, goteo=1)); salpica(s, T_DOB + .16, [CU6[0], .6, CU6[2]], 9, 310, (0, 2.0, .3), 1.2, .5, .6)
# ================= 5 · SOLO UN RECTÁNGULO =================
def vacio(t, s):
    if visto(t, T_GUA - .5, T_V7 + .45):
        r = T_REC; a = T_GUA - .30; q = T_V6 + .15; g9, l9 = P9["gg"], P9["gl"]; gA = P10["gg"]
        f, d, v, vx = camino(t, [(a - .25, -.4, -4.3), (a + .20, -1.3, -2.6), (a + .55, -2.1, -.4), (r - .20, *g9), (q, *g9), (q + .62, *gA), (999, *gA)]); lg, w, b, k = anda("gg", d, v, vx, 190, 150); L, R = bra(w, .30, .86); aq = T_AQU; no_ = T_NOP
        te = .02 * math.sin(t * 47) * (t > aq); kn = dict(hip=[round(30 * te * 30, 1), round(46 + 10 * math.sin(t * 47) * (t > aq), 1)], L=[-14, 0], R=[14, 0], kneeOut=round(-.13 - .05 * math.sin(t * 47 + 1) * (t > aq), 3))
        pj(s, "gg", "ggB", f, dict(c=[(0, "k_carcajada"), (r - .22, "k_sorpresa"), (r + .10, "k_susto"), (r + 1.0, "k_miedo"), (q, "k_susto"), (aq - .2, "k_miedo"), (T_NOS + .2, "k_susto"), (no_ + .5, "k_llanto")], L=[(0, L), (r - .2, (-.60, 1.0)), (r + .12, (-.34, 1.60)), (r + .78, (-.62, 1.16)), (r + .95, (-.40, 1.02)), (r + 1.10, (-.66, .92)), (r + 1.25, (-.42, 1.18)), (q, L), (q + .62, (-.34, .82)), (aq - .16, (-.24, 1.10)), (aq, (-.60 + te, .52)), (aq + .30, (-.52 + te, .62)), (aq + .42, (-.62 + te, .50)), (no_ + .32, (-.44, 1.0)), (no_ + .45, (-.32, 1.42))], R=[(0, R), (r - .2, (.60, 1.0)), (r + .12, (.34, 1.62)), (r + .70, (.62, 1.10)), (r + .87, (.42, .94)), (r + 1.03, (.66, 1.20)), (r + 1.2, (.44, .96)), (q, R), (aq - .1, (.32, .84)), (no_ + .4, (.30, 1.64))], le=[(0, -8), (r - .2, 14), (r + .12, -8), (r + .8, 4), (q, -8), (q + .62, 4), (aq, -11), (no_ + .3, -7)], lk=[(0, (.7, 0)), (r - .2, (.4, -.6)), (r + .35, (-.6, -.7)), (r + .7, (.6, -.7)), (r + 1.0, (.8, 0)), (q, (.7, 0)), (aq, (-.6, -.8)), (aq + .35, (.7, .1)), (no_, (.7, 0))], ti=[(0, 8), (r - .2, -10), (r + .12, 6), (r + .7, -7), (q + .62, -6), (aq, 9), (no_ + .3, -9)], be=[(0, 0), (r - .2, 44), (r + .12, -34), (q + .62, 20), (aq, 30), (no_ + .3, 44)], b=[(aq + .02, aq + .34)], imp=[(r - .2, -.10), (r + .12, .10), (aq, .05), (no_ + .3, -.07)]), legs=lg if k > .08 else kn if t > q + .6 else None, oL=O("dedo", 1.25, -118) if visto(t, aq - .08, no_ + .24) else None)
        ga = kl(t, [(r + .10, 0), (r + .34, 96), (r + .44, 78), (r + .55, 96)]) if t > r + .1 else 0
        P6l = [2.05, 1.35]; f, d, v, vx = camino(t, [(a - .10, .5, -4.4), (a + .35, -.5, -2.5), (a + .72, -1.2, -.2), (r - .12, *l9), (q + .1, *l9), (q + .95, -1.75, 2.3), (T_NOS - .1, -1.5, 2.2), (T_NOS + .7, .35, 1.75), (999, .35, 1.75)]); lg, w, b, k = anda("gl", d, v, vx, 210, 160, .35 if t > T_REC else 1); L, R = bra(w, .28, .86)
        pj(s, "gl", "glB", f, dict(c=[(0, "k_contento"), (r - .14, "k_duda"), (r + .16, "k_sorpresa"), (q + .1, "k_preocupado"), (T_NOS + .7, "k_duda")], L=[(0, L), (r - .12, (-.30, .96)), (r + .16, (-.46, 1.12)), (r + .7, (-.40, .84)), (q + .1, L), (q + .95, (-.20, 1.66)), (T_NOS - .1, L), (T_NOS + .7, (-.44, 1.1))], R=[(0, R), (r - .12, (.30, .94)), (r + .16, (.46, 1.14)), (q + .1, R), (q + .95, (.34, .82)), (T_NOS - .1, R), (T_NOS + .7, (.44, 1.1))], le=[(0, -8), (r - .12, 13), (r + .16, -6), (q + .1, -7), (q + .95, 9), (T_NOS + .7, -6)], lk=[(0, (-.6, 0)), (r - .1, (-.5, -.8)), (r + .5, (.5, -.8)), (r + .95, (-.7, .1)), (q + .95, (-.8, .1)), (q + 1.3, (.8, .1)), (T_NOS + .7, (0, -.8))], ti=[(0, -7), (r - .1, 9), (r + .5, -7), (q + .95, 6), (T_NOS + .7, -8)], be=[(0, 0), (r - .1, 30), (r + .16, -20), (T_NOS + .7, 16)], imp=[(r - .12, -.08), (r + .16, .06)]), legs=lmix(dict(hip=[0, 14], L=[-10, 0], R=[10, 0], kneeOut=.06), lg, ss(.12, .55, v)) if k > .08 else None, gafas=round(ga, 1) if ga > 1 else None)
        polvo(s, r - .2, [g9[0] + .1, .05, g9[1] + .2], .55, 6, 320, .5); polvo(s, r - .12, [l9[0], .05, l9[1] + .2], .55, 6, 321, .5)
        vuelan(s, T_GUA - .2, [-2.4, 4.4, 2.2], [-.2, .1, .3], 5, 322, 1.3, 1.5, 2.2, 1.7, .05, "billete")
    # el inspector
    if visto(t, T_V6 - .05, T_V7 + .45):
        e = P10["in"]; f, d, v, vx = camino(t, [(T_V6 - .1, e[0] + 2.6, e[1] + .5), (T_V6 + .55, *e), (999, *e)]); lg, w, b, k = anda("in", d, v, vx, 160, 120); aq = T_AQU; n0 = T_NOS; no_ = T_NOP; es = .03 * math.sin(t * 33) * visto(t, no_ + .35, T_V7 + .4); ne = 9 * math.sin((t - n0) * 15) * visto(t, no_ - .1, no_ + .45)
        K = dict(c=[(0, "k_deadpan"), (T_V6 + .5, "k_sospecha"), (aq + .25, "k_duda"), (n0, "k_deadpan"), (no_ + .45, "k_orgullo")], L=[(0, (-.14, .98)), (T_V6 + .5, (-.18, 1.06)), (n0, (-.14, 1.0))], R=[(0, (.10, .96)), (T_V6 + .42, (.34, 1.30)), (tw(6, "aquí") - .2, (.14, 1.0)), (n0 - .1, (.24, 1.16)), (no_ - .02, (.42, 1.52)), (no_ + .18, (.34, 1.44)), (no_ + .3, (-.02, .98))], le=[(0, 7), (T_V6 + .5, -4), (aq + .2, -13), (n0, 3), (no_ + .4, -5)], lk=[(0, (-.7, 0)), (T_V6 + .7, (-.7, .1)), (aq + .18, (-.6, -.95)), (n0, (-.7, .1)), (no_ + .3, (-.4, -.9))], ti=[(0, -5), (T_V6 + .5, 6), (aq + .2, -6), (n0, ne), (no_ + .45, 6)], be=[(0, 0), (aq + .2, 24), (n0, -14)], b=[(ini(6), tw(6, "aquí") - .25), (n0, ult(6))], imp=[(T_V6 + .5, -.04), (no_, .05)])
        if es: K["R"] = [(0, (-.03 + es, .98 + .4 * es))]
        pj(s, "in", "in", f, K, legs=lg if k > .08 else None, oL=O("libreta", .95, 0, l=-1), oR=O("lapiz", .9))
ESCENASA = [quietos, guardias, municipal, levanta, vacio]
def planosA():
    C4, C5, C6, C7_, C8, C9, C10 = [cb(n) for n in ("04", "05", "06", "07", "08", "09", "10")]; C7 = emp(C7_, (D7[0], 0, D7[1]), (D7[0], 0, D7[1])); BOT = V8([2.35, .34, 6.2], [2.45, .06, 4.0], 52, -4)
    return [(T_V2, 1.28, dl(emp(C4, (-.05, .05, 0)), hac(C4, .06), T_V2 + 1.0, T_LLV), dict(b="04", ctr=([-2.6, 5.6, 4.4], [.5, 6.0, .35]), mira=([.15, 1.62, -4.0], .32, .62))), (T_LLV - .16, .62, dl(hac(C4, .17, (-.42, -.42, .5), -2, 3), hac(C4, .21, (-.44, -.44, .5), -2, 3), T_LLV + .4, T_DOS), dict(b="04")), (T_DOS - .16, .55, dl(hac(C4, .06, (-.12, .05, 0), 0, -2), hac(C4, .15, (-.14, .05, 0), 0, -3), T_DOS + .3, T_V3), dict(b="04")),
     (T_V3, T_PIS - T_V3 - .02, BOT, dict(b="05", ctr=([.5, 6.0, .3], [1.6, 4.8, 7.4]), mira=([.2, 1.50, -4.0], .20, .42))), (T_PIS + .14, 1.05, dl(C5, hac(C5, .06), T_NAR, T_HAY), dict(b="05")), (T_HAY - .30, .80, dl(hac(C5, .06, (.12, .14, 0), 0, 1), hac(C5, .10, (.52, .30, 0), 0, 2), T_HAY + .4, T_V4), dict(b="05")),
     (T_V4, .82, dl(C6, hac(C6, .08), T_V4 + .6, T_BRO), dict(b="06")), (T_MAN - .16, .50, dl(hac(C6, .03, (-.05, .10, 0), 0, 2), hac(C6, .10, (-.06, .12, 0), 0, 3), T_MAN + .3, T_DOB), dict(b="06")), (T_DOB - .04, .58, dl(C7, hac(C7, .12, (.1, .02, 0)), T_DOB + .4, T_V5 + .1), dict(b="07")),
     (T_V5 + .02, .92, dl(C8, hac(C8, -.05, (.6, 0, 0), 0, 1), T_V5 + .8, T_GUA), dict(b="08", ctr=([3.0, 1.3, 9.0], [9.0, 1.0, 9.2]))), (T_GUA - .52, 1.12, dl(C9, hac(C9, .06), T_GUA + .5, T_REC), dict(b="09", ctr=([8.0, 3.2, 8.8], [-2.0, 3.6, 9.0]))), (T_REC - .02, .55, dl(hac(C9, .12, (-1.0, .75, .9), 0, 3), hac(C9, .20, (-1.1, .80, 1.1), 0, 4), T_REC + .4, T_V6), dict(b="09")),
     (T_V6, .88, dl(C10, hac(C10, .06), T_V6 + .7, T_AQU), dict(b="10")), (T_AQU - .14, .46, dl(hac(C10, .05, (-.84, -.26, .32), 0, -3), hac(C10, .08, (-.88, -.28, .34), 0, -3), T_AQU + .3, T_NOS), dict(b="10")), (T_NOS - .10, .50, dl(hac(C10, .08, (.10, .10, 0), 0, 2), hac(C10, .16, (.12, .16, 0), 0, 3), T_NOS + .3, T_V7), dict(b="10"))]
