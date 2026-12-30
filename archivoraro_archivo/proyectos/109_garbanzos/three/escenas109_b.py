# escenas109_b.py — (lo carga escenas109.py) MITAD B: frases 9 a 17, un solo viaje de T_C1 a T_C2. Los nombres propios acaban en _b. Todo sale de tw/ini/ult.
import camino109 as C_b
W_b = lambda l, w, k=0, fin=False: tw(l, w, k, fin)
# ================= MOMENTOS =================
T_BAC_b = W_b(9, "baches"); T_ACE_b = W_b(9, "acelera"); T_PAS_b = W_b(10, "pastor"); T_SEP_b = W_b(10, "señala"); T_SAL_b = W_b(10, "saluda"); T_ABU_b = W_b(11, "abuelo"); T_SEA_b = W_b(11, "señala"); T_CAM_b = W_b(11, "camión"); T_TIR_b = W_b(11, "tira"); T_BES_b = W_b(11, "beso")
T_V12_b = ini(12); T_SEC_b = W_b(12, "señala"); T_CUR_b = W_b(12, "cura"); T_BIC_b = W_b(12, "bicicleta"); T_LAD_b = W_b(12, "ladrón"); T_FAM_b = W_b(12, "famoso"); T_V13_b = ini(13); T_CNO_b = W_b(13, "camino"); T_SAR_b = W_b(13, "sargento"); T_V14_b = ini(14); T_HEL_b = W_b(14, "helado"); T_DER_b = W_b(14, "derretido"); T_F14_b = ult(14)
T_V15_b = ini(15); T_RET_b = W_b(15, "reta"); T_REG_b = W_b(15, "registrarlo"); T_ENT_b = W_b(15, "entero"); T_SG2_b = W_b(15, "sargento"); T_LEV_b = W_b(15, "levanta"); T_DED_b = W_b(15, "dedo"); T_V16_b = ini(16); T_MAL_b = W_b(16, "maleta"); T_ARR_b = W_b(16, "arriba"); T_TOD_b = W_b(16, "todo"); T_V17_b = ini(17); T_PUS_b = W_b(17, "puse"); T_ABJ_b = W_b(17, "abajo"); T_F17_b = ult(17)
T_STOP_b = T_SAR_b - .78      # el camión ya está quieto
G_b = lambda x, z, y=0: [x, C_b.suelo(x, z) + y, z]
PTX_b, PTZ_b = 61.7, 20.8; ABX_b, ABZ_b = 92.0, 14.2      # pastor, y sitio al que salta el abuelo
# ================= EL CAMIÓN: recorrido y física (muelles de los dos ejes: vuela en los baches y cae) =================
KX_b = [(T_C1 - 1.0, 18.5), (T_C1, 27.0), (T_BAC_b, 35.0), (T_ACE_b, 43.6), (ini(10), 52.0), (T_SEP_b, 56.6), (T_SAL_b, 62.0), (T_SAL_b + .38, 64.0), (T_ABU_b + .10, 69.6), (T_CAM_b, 80.3), (T_TIR_b, 87.0), (T_BES_b + .15, 89.0), (T_V12_b + .1, 92.4), (T_CUR_b, 104.0), (T_LAD_b, 120.5), (T_FAM_b + .15, 131.5), (T_V13_b - .07, 136.6), (T_STOP_b, 146.0), (99, 146.0)]
X_b = lambda t: kl(t, KX_b)
def _fisica():
    N0 = int(round((T_C1 - .6) * 240)); N1 = int(round((T_C2 + .4) * 240)); D = 240.; gx = [20 + .1 * i for i in range(1330)]; gy = [sum(C_b.suelo(x + e, C_b.caminoZ(x + e) + l) for e in (-.22, 0, .22) for l in (-.92, .92)) / 6 for x in gx]
    def g(x): u = max(0, min(1328, (x - 20) / .1)); i = int(u); return gy[i] + (gy[i + 1] - gy[i]) * (u - i)
    X = [X_b(n / D) for n in range(N0, N1)]; out = {}; h = [g(X[0] + 2.42), g(X[0] - 1.95)]; v = [0, 0]; b = 0; bv = 0
    for n, x in enumerate(X):
        for j, a in enumerate((2.42, -1.95)):
            y = g(x + a); y0 = g((X[n - 1] if n else x) + a); vy = (y - y0) * D; f = max(0, 12.5 + 300 * (y - h[j]) + 15 * (vy - v[j])); v[j] += (min(f, 90) - 12.5) / D; h[j] += v[j] / D
            if h[j] < y - .11: h[j] = y - .11; v[j] = max(v[j], vy)
        if n % 8 == 0: B = C_b.camion(x, suave=.6)
        bv += (160 * (B["bal"] * 1.6 - b) - 9 * bv) / D; b += bv / D
        if (n + N0) % 8 == 0: G2 = (g(x + 2.42), g(x - 1.95)); K = 1.55 - .55 * ss(T_PAS_b, T_SEP_b + .4, (n + N0) / D); a = [(h[j] - G2[j]) * (K if h[j] > G2[j] else 1) for j in (0, 1)]; out[(n + N0) // 8] = (x, G2[0] + a[0], G2[1] + a[1], b, a[0], a[1])      # en la frase de los baches vuela un 55 % más
    return out
FIS_b = _fisica()
def cam_b(i):
    x, hf, hr, b, af, ar = FIS_b[max(min(FIS_b), min(max(FIS_b), i))]; k = C_b.camion(x); L = 4.37; a = math.atan((hf - hr) / L); fr = .055 * ss(T_STOP_b - 1.4, T_STOP_b - .2, i / FPS) * (1 - ss(T_STOP_b - .05, T_STOP_b + .12, i / FPS)) - .035 * golpe(i / FPS, T_STOP_b + .06, 4.5, 11)      # frenazo: hinca el morro, y al pararse rebota
    k.update(p=r3([x, hr + (hf - hr) * 1.95 / L, k["p"][2]]), cab=round(a - fr, 5), bal=round(b, 5)); return k
def t_en_b(x):      # hora a la que el centro del camión pasa por x
    a, b = T_C1 - .6, T_STOP_b
    for _ in range(40): m = (a + b) / 2; a, b = (m, b) if X_b(m) < x else (a, m)
    return a
GOL_b = [(g, t_en_b(g - 1.55), t_en_b(g + 2.6)) for g in C_b.GORDOS]      # (bache, golpe de delante, golpe de detrás)
def pat_b(s, t0, P, V, n, sd):      # patatas que saltan de la caja, botan en el camino y se quedan atrás
    for j in range(n):
        y = s.t - t0 - .05 * H(j, sd + 9)
        if not 0 <= y < 1.5: continue
        v = [V[0] * (.75 + .35 * H(j, sd)), V[1] * (.65 + .6 * H(j, sd + 1)), V[2] * (.4 + 1.2 * H(j, sd + 2))]; q = [P[0] - 2.6 * H(j, sd + 4), P[1], P[2]]; pi_ = C_b.suelo(q[0] + v[0] * .9, q[2] + v[2] * .9) + .04; g = 11; tc = (v[1] + math.sqrt(v[1] ** 2 + 2 * g * max(0, q[1] - pi_))) / g
        if y < tc: p = [q[0] + v[0] * y, q[1] + v[1] * y - g / 2 * y * y, q[2] + v[2] * y]
        else: w = y - tc; vb = 2.2; tb = 2 * vb / g; p = [q[0] + v[0] * tc + v[0] * .35 * eo(min(1, w / .7), 2) * .7, pi_ + max(0, vb * w - g / 2 * w * w if w < tb else 0), q[2] + v[2] * tc + .2 * w]
        s.ob.append(dict(k="patata", p=r3(p), r=[round(H(j, 1) * 6 + y * 8, 2), round(H(j, 2) * 6 + y * 5, 2), 0], s=round(1.15 * min(1, (1.5 - y) / .15), 2)))
def mundo_b(t, s):
    e = s.ex; k = cam_b(s.i); v = (X_b(t + .02) - X_b(t - .02)) / .04; k["polvo"] = round(min(1.7, v / 6.5) * (1 if t < T_STOP_b else 0) + (1.7 * (1 - ss(T_STOP_b, T_STOP_b + .5, t)) if t >= T_STOP_b - .3 else 0), 3); k["maleta"] = 1 if t > T_LEV_b - .1 else 0      # sube a 1 cuando la cabeza del sargento la tapa: se descubre al subir la cámara
    for g, a, b in GOL_b:
        if b - .10 <= t < b + .55: k["salta"] = round((t - b + .10) / .65, 3)
        if T_C1 < b < T_STOP_b:
            if a > T_C1: sacude(s, a, 3, 7, .3)
            sacude(s, b, 4, 10, .35)
            if 0 <= t - b < 1.6: P = C_b.punto(cam_b(int(b * FPS)), [-.4, 2.75, .75]); pat_b(s, b - .03, P, [v * .72 if v > 3 else 5, 3.9, 1.5], 7, int(g))
        for tt, dx in ((a, 2.42), (b, -1.95)):
            if 0 <= t - tt < .75: x0 = X_b(tt) + dx; polvo(s, tt, G_b(x0, C_b.caminoZ(x0) + 1.1), .8, 7, int(g) + int(dx * 3), .75, "#dcc49c", .75)
    e["camion"] = k; e["sinBalas"] = 1; e["conos"] = 1; e["barrera"] = 1; e["ovejas"] = round(ss(T_PAS_b - .1, T_PAS_b + .35, t), 3); e["puesto"] = 1; e["viento"] = round(1 + .5 * hop(lin(T_CAM_b, T_V12_b + .4, t)), 3); e["sabana"] = round(ss(T_TIR_b + .1, T_V12_b + .6, t) if t < T_CUR_b else 1, 3)
    # el coche patrulla adelanta por la autovía, lisa y vacía, mientras el camión bota; al final, cruzado
    xc = X_b(t) + kl(t, [(T_C1 + .4, -18), (T_BAC_b, -9), (T_ACE_b - .35, .5), (T_ACE_b + .15, 5.5), (T_ACE_b + .9, 12.5), (T_SEP_b + .3, 40), (T_SAL_b + 1, 80)])
    if t < T_SAL_b + .5: e["patrulla"] = dict(p=[round(xc, 3), 0, .9], ry=0, luces=1, rueda=round(xc / .31, 2))
    else: e["patrulla"] = dict(p=[156.6, -.03, 15.4], ry=1.5708, luces=1)
FB.append(mundo_b)
# ================= EL LADRÓN EN LA VENTANILLA =================
def ladron_b(t, s):
    k = s.ex["camion"]; k0 = cam_b(s.i - 3); dy = max(-.03, min(.11, .7 * (k0["p"][1] - k["p"][1]) + .25 * max(0, FIS_b[min(max(FIS_b), s.i)][4]))); f = C_b.punto(k, [1.79, .69, 1.10]); f[1] += dy; T = T_C1; can = [(T_C1 - 1, 4)] + [(T_C1 + .42 * j, 9 * (-1) ** j) for j in range(7)]
    on = [(T_SAL_b - .32 + min(.20, (T_ABU_b - .12 - T_SAL_b + .32) / 5) * j, ((-.56, 2.10, 0), (-.92, 1.86, 0))[j % 2]) for j in range(6)]; fir = [(T_LAD_b + .30 + min(.11, (T_FAM_b - .10 - T_LAD_b - .30) / 5) * j, ((-.50, 1.78, 0), (-.78, 1.66, 0), (-.58, 1.52, 0), (-.82, 1.42, 0))[j % 4]) for j in range(6)]
    g_on = T_CUR_b + .55      # se pone las gafas de sol
    c = pj(s, "la", "la_b", f, dict(rap=.7,
        c=[(0, "k_carcajada"), (T_BAC_b + .3, "k_guapo"), (T_ACE_b, "k_carcajada"), (ini(10) + .1, "k_contento"), (T_SAL_b - .25, "k_guapo"), (T_SAL_b + .45, "k_carcajada"), (T_CAM_b, "k_guapo"), (T_TIR_b - .10, "k_beso"), (T_BES_b + .42, "k_guapo"), (T_CUR_b - .1, "k_contento"), (g_on + .2, "k_guapo"), (T_FAM_b + .1, "k_carcajada"), (T_V13_b + .25, "k_sorpresa"), (T_SAR_b + .35, "k_sorpresa"), (T_V14_b + .3, "k_chulo"), (T_RET_b, "k_guapo"), (T_ENT_b, "k_carcajada"), (T_LEV_b, "k_guapo"), (T_DED_b + .15, "k_sorpresa"), (T_ARR_b + .30, "k_espanto")],
        L=[(0, (-.46, 1.0))] + [(T_C1 + .16 + .21 * j, ((-.50, .84), (-.46, 1.02))[j % 2]) for j in range(8)] + [(T_ACE_b - .1, (-.70, 1.66, 0)), (T_ACE_b + .15, (-.60, 1.82, 0)), (T_ACE_b + .55, (-.46, 1.0))] + on + [(T_ABU_b, (-.46, 1.02)), (T_SEC_b, (-.50, .86)), (T_CUR_b, (-.46, 1.0))] + fir + [(T_FAM_b + .05, (-.72, 1.40, 0)), (T_FAM_b + .32, (-.08, 1.36)), (T_V13_b + .2, (-.46, 1.0)), (T_SAR_b, (-.44, .98)), (T_RET_b - .12, (-.42, 1.0)), (T_RET_b + .06, (-.76, 1.50, 0)), (T_REG_b + .35, (-.72, 1.34, 0)), (T_ENT_b, (-.80, 1.62, 0)), (T_SG2_b + .2, (-.46, 1.0)), (T_ARR_b + .45, (-.36, 1.76)), (T_PUS_b, (-.44, 1.66)), (T_PUS_b + .15, (-.36, 1.80)), (T_ABJ_b, (-.62, 1.42)), (T_ABJ_b + .22, (-.38, 1.74))],
        R=[(0, (.40, 1.30, 0)), (T_SEP_b, (.40, 1.10)), (T_CAM_b + .1, (.40, 1.02)), (T_TIR_b - .16, (.12, 1.30)), (T_TIR_b + .20, (.10, 1.33)), (T_BES_b, (.84, 1.62, 0)), (T_BES_b + .5, (.62, 1.36, 0)), (T_V12_b + .3, (.40, 1.04)), (g_on - .16, (.30, 1.92)), (g_on + .18, (.32, 1.66)), (g_on + .45, (.42, 1.02)), (T_FAM_b + .05, (.76, 1.44, 0)), (T_FAM_b + .32, (.60, 1.40, 0)), (T_FAM_b + .60, (.42, 1.02)), (T_V13_b + .15, (.42, 1.02)), (T_SAR_b + .2, (.40, 1.0)), (T_RET_b - .12, (.40, 1.10)), (T_RET_b + .06, (.76, 1.50, 0)), (T_REG_b + .35, (.72, 1.34, 0)), (T_ENT_b, (.80, 1.62, 0)), (T_SG2_b + .1, (.42, 1.02)), (T_ARR_b + .45, (.36, 1.76)), (T_PUS_b, (.44, 1.66)), (T_PUS_b + .15, (.36, 1.80)), (T_ABJ_b, (.62, 1.42)), (T_ABJ_b + .22, (.38, 1.74))],
        le=[(a, b * .5) for a, b in can] + [(T_SEP_b, -3), (T_SAL_b - .2, -8), (T_SAL_b + .6, 4), (T_TIR_b, -5), (T_BES_b, 9), (T_V12_b, 0), (g_on, -6), (T_LAD_b + .3, -7), (T_FAM_b + .02, -8), (T_FAM_b + .30, 13), (T_V13_b + .05, -5), (max(T_STOP_b - .7, T_V13_b + .12), 12), (T_STOP_b + .05, -9), (T_STOP_b + .4, 2), (T_RET_b, -6), (T_ENT_b, 6), (T_LEV_b, 0), (T_DED_b, -7), (T_ARR_b, -11), (T_ABJ_b, -5)],
        ti=can + [(T_SEP_b, 5), (T_SAL_b - .1, -10), (T_SAL_b + .25, 6), (T_SAL_b + .5, -6), (T_TIR_b, 7), (T_BES_b, 12), (T_V12_b, -4), (g_on, 8), (T_LAD_b + .3, -9), (T_FAM_b + .02, -10), (T_FAM_b + .30, 14), (T_V13_b, 0), (max(T_STOP_b - .6, T_V13_b + .1), 9), (T_STOP_b + .05, -10), (T_STOP_b + .5, 3), (T_RET_b, -8), (T_ENT_b, 9), (T_LEV_b, 4), (T_DED_b, -8), (T_PUS_b, 7), (T_ABJ_b, -8)],
        lk=[(0, (.5, .1)), (T_BAC_b, (-.4, .2)), (T_ACE_b, (.7, 0)), (T_SEP_b - .1, (.6, -.3)), (T_SAL_b + .1, (-.6, -.3)), (T_ABU_b, (.8, 0)), (T_SEC_b, (.8, -.2)), (g_on + .3, (.6, -.2)), (T_FAM_b + .3, (.3, -.8)), (T_V13_b + .1, (1, 0)), (T_SAR_b - .1, (.8, -.3)), (T_V15_b, (-.7, -.4)), (T_ENT_b, (0, .3)), (T_LEV_b, (-.8, -.1)), (T_DED_b + .1, (-.6, .5)), (T_ARR_b + .2, (-.8, .5)), (T_ABJ_b, (-.4, -.6)), (T_ABJ_b + .25, (-.8, .5))],
        be=[(0, 0), (T_FAM_b + .30, 26), (T_V13_b, 0), (T_STOP_b - .6, 16), (T_STOP_b + .05, -14), (T_STOP_b + .4, 0), (T_ARR_b + .3, -12)], imp=[(b, -.05) for _, _, b in GOL_b] + [(T_ARR_b + .3, .07)], b=[(T_RET_b, T_ENT_b), (T_V17_b, T_F17_b)]),
        legs=dict(hip=[0, 0], L=[0, 0], R=[0, 0], kneeOut=.2), H=1.30, sinP=1, zBias=.42, somP=0, sinSil=1, corte=round(C_b.punto(k, [1.79, 1.712, 1.08])[1], 4), noContacto=1, cad=round(26 * math.sin(t * 7.3) * min(1, (X_b(t + .1) - X_b(t - .1)) / 1.2), 1), gs=round(ss(g_on, g_on + .16, t) if t < T_ARR_b + .5 else -1, 3))
    fuera = any(visto(t, a, b) for a, b in ((T_BES_b - .16, T_V12_b + .42), (g_on - .10, g_on + .55), (T_FAM_b - .02, T_FAM_b + .70), (T_RET_b - .04, T_SG2_b + .22), (T_ARR_b + .42, 99)))      # la otra mano, dentro de la cabina (al volante) salvo cuando saluda
    encima(s, c, "LR" if fuera else "L", .6, .02)
    for d in s.ch:
        if d["id"].startswith("la_b_"): d.pop("corte", None)      # asomado por la ventanilla: el cuerpo se corta en el borde; los brazos, no
    u = t - T_ARR_b - .5      # las gafas se le caen
    if 0 <= u < 1.1: P = C_b.punto(k, [1.80, 2.15, 1.25]); y = P[1] + 1.2 * u - 4.9 * u * u; pi_ = G_b(P[0] + .1, P[2] + .5)[1] + .03; s.ch.append(ob("gaf", "gafasol", [P[0] + .15 * u, max(pi_, y), P[2] + .6 * min(u, .8)], 1.22, 260 * min(u, .8), pat=0))
FB.append(ladron_b)
# ================= PASTOR =================
def salto_b(t, L, h=.10): return sum(h * hop(lin(a, a + .28, t)) for a in L)
def pastor_b(t, s):
    if not visto(t, T_C1 + 1.6, T_ABU_b + .6): return
    pa = T_SEP_b + .75; f = G_b(PTX_b, PTZ_b); hs = [T_SEP_b + .02, pa + .10, pa + .52, pa + .95]
    pj(s, "pt", "pt", f, dict(rap=.62, c=[(0, "k_deadpan"), (T_PAS_b - .08, "k_pasmo")], L=[(0, (-.42, .82, 0)), (T_PAS_b, (-.40, 1.02, 0)), (T_SEP_b - .18, (-.36, .92, 0)), (T_SEP_b, (-.62, 2.02, 0)), (T_SEP_b + .4, (-.68, 1.92, 0)), (pa, (-.56, 2.04, 0)), (pa + .3, (-.60, 1.20, 0))], R=[(0, (.46, .98)), (pa - .05, (.50, 1.06)), (pa + .10, (.62, 1.52)), (pa + .5, (.70, 1.40)), (pa + .9, (.60, 1.56))],
        le=[(0, 0), (T_PAS_b, 5), (T_SEP_b, -8), (pa, -2), (pa + .15, 8), (pa + .6, 5)], ti=[(0, 0), (T_PAS_b, 8), (T_SEP_b, -9), (pa + .1, 9)], lk=[(0, (-.5, 0)), (T_PAS_b + .1, (-.7, .5)), (pa, (.1, .7)), (pa + .25, (.7, .5))], be=[(0, 6), (T_SEP_b, -12), (pa + .1, 10)], imp=[(a + .28, -.06) for a in hs]),
        air=salto_b(t, hs), oL=O("dedo", 1, -22) if T_SEP_b - .1 < t < pa + .18 else None, oR=O("garrote", .98, round(196 * ss(pa - .06, pa + .20, t) + 9 * math.sin((t - pa) * 11) * ss(pa + .2, pa + .4, t), 1)))
FB.append(pastor_b)
# ================= ABUELO =================
def abuelo_b(t, s):
    if not visto(t, T_SAL_b - .2, T_CUR_b): return
    up = T_SEA_b - .10; k = ss(up, up + .26, t); K = [(up + .05, 89.80, 12.02), (T_CAM_b - .02, ABX_b - .5, ABZ_b), (T_TIR_b, ABX_b, ABZ_b), (T_V12_b + .3, ABX_b + .3, ABZ_b)]; f, lg, w, kk = va("ab", t, K, 150, 120); x, z = f; hs = [T_CAM_b + .06, T_CAM_b + .50, T_BES_b]
    if k < 1: L0 = sent("ab", .47); lg = dict(hip=[0, round(L0["hip"][1] * (1 - k), 1)], L=[-30 * (1 - k), 0], R=[30 * (1 - k), 0], rotL=-8 * (1 - k), rotR=8 * (1 - k), kneeOut=round(.55 - .35 * k, 2))
    pj(s, "ab", "ab", G_b(x, z), dict(rap=.75, c=[(0, "k_deadpan"), (T_ABU_b + .02, "k_pasmo")], L=[(0, (-.30, .74)), (up - .12, (-.36, .62)), (up + .10, (-.60, 1.44)), (T_CAM_b, (-.66, 1.52)), (T_BES_b + .1, (-.62, 1.40))], R=[(0, (.30, .72, 0)), (up, (.46, 1.2, 0)), (T_CAM_b, (.52, 1.50, 0)), (T_TIR_b + .1, (.40, 1.72, 0)), (T_BES_b + .1, (.52, 1.60, 0))],
        le=[(0, -4), (up - .15, 7), (up + .08, -9), (T_CAM_b, -5), (T_TIR_b, -9), (T_BES_b, -4)], ti=[(0, 5), (T_ABU_b, -8), (up + .1, 6), (T_CAM_b, -8), (T_BES_b, 6)], lk=[(0, (.3, -.3)), (T_ABU_b, (-.8, .3)), (T_SEA_b, (-.6, .5))], be=[(0, 10), (up, -14), (T_CAM_b, 6)], imp=[(up + .3, .06)] + [(a + .28, -.05) for a in hs]),
        legs=lg, air=salto_b(t, hs, .11) + .10 * hop(lin(up + .04, up + .30, t)), oL=O("baston", .98, round(-(20 + 142 * ss(up - .06, up + .16, t)) + 10 * math.sin((t - up) * 12) * ss(up + .16, up + .3, t), 1)))
FB.append(abuelo_b)
# ================= CURA EN BICICLETA =================
KCU_b = [(T_BES_b, 14), (T_SEC_b + .1, 8.6), (T_CUR_b - .1, 5.0), (T_LAD_b, 4.7), (T_FAM_b + .1, 4.6), (T_V13_b + .2, .5), (T_V13_b + .9, -9)]
def cura_b(t, s):
    if not visto(t, T_BES_b, T_V13_b + .7): return
    x = X_b(t) + kl(t, KCU_b); z = C_b.caminoZ(x) + 3.55; y = sum(C_b.suelo(x + e, z) for e in (-.5, -.25, 0, .25, .5)) / 5; a = x * 150; cae = 9 * math.sin((t - T_BIC_b) * 7.5) * ss(T_BIC_b, T_BIC_b + .5, t) + 7 * hop(lin(T_FAM_b - .1, T_FAM_b + .6, t))
    c = pj(s, "cu", "cu", [x, y, z], dict(rap=.8, c=[(0, "k_pasmo")], L=[(0, (-.60, 1.92, 0)), (T_SEC_b + .2, (-.50, 1.78, 0)), (T_SEC_b + .42, (-.64, 2.02, 0)), (T_CUR_b + .1, (-.54, 1.84, 0)), (T_CUR_b + .3, (-.66, 2.0, 0)), (T_BIC_b + .5, (-.80, 1.60, 0)), (T_BIC_b + .85, (-.60, 2.0, 0)), (T_LAD_b + .3, (-.72, 1.72, 0)), (T_LAD_b + .6, (-.62, 2.02, 0))], R=[(0, (.40, 1.0))], le=[(0, 6), (T_SEC_b + .4, 2), (T_BIC_b, -6), (T_BIC_b + .4, 8), (T_LAD_b, 0), (T_FAM_b, 10)], ti=[(0, 5), (T_SEC_b + .4, -8), (T_BIC_b, 8), (T_LAD_b, -8), (T_FAM_b, 9)], lk=[(0, (-.6, .5)), (T_BIC_b + .1, (.6, -.4)), (T_BIC_b + .5, (-.6, .5))]),
        legs=dict(hip=[0, 0], L=[0, 0], R=[0, 0]), oL=O("dedo", 1, -18), bici=dict(a=round(a % 360, 1), r=round(x * 261 % 360, 1), t=round(t, 3), cae=round(cae, 2), man=round(math.sin((t - T_BIC_b) * 9) * ss(T_BIC_b, T_BIC_b + .4, t), 2)))
    c["manillar_b"] = 1
FB.append(cura_b)
_mue_b = muelles
def muelles(Fs):      # la mano derecha del cura va sola al manillar (sin pose)
    Fs = _mue_b(Fs)
    for s in Fs:
        for c in s["chars"]:
            if c.pop("manillar_b", 0): c["pose"].pop("R", None)
    return Fs
# ================= SARGENTO =================
SG_b = [(T_V14_b + .55, 151.55, 14.15), (T_F14_b, 151.65, 16.7), (T_REG_b, 150.9, 19.0), (T_SG2_b + .15, 149.4, 20.65), (99, 149.4, 20.65)]
def sarg_b(t, s):
    if t < T_V13_b: return
    up = T_V14_b + .15; k = ss(up, up + .45, t); f, lg, w, kk = va("sa", t, SG_b, 105, 70); L_, R_ = bra(w, .50, .80); fo = G_b(*f); go = lin(T_HEL_b - .5, T_HEL_b + .30, t)
    if k < 1: L0 = sent("sa", .45); lg = dict(hip=[0, round(L0["hip"][1] * (1 - k), 1)], L=[-20 * (1 - k), 0], R=[20 * (1 - k), 0], rotL=-10 * (1 - k), rotR=10 * (1 - k), kneeOut=round(.55 - .35 * k, 2))
    an = up + .4 < t < T_SG2_b + .15; lam = T_HEL_b + .22
    pj(s, "sa", "sa", fo, dict(rap=.75, c=[(0, "k_tranquila"), (lam - .1, "k_come"), (T_V15_b + .1, "k_tranquila"), (T_SG2_b, "k_chulo"), (T_LEV_b, "k_pille"), (T_V17_b + .1, "k_come"), (T_ABJ_b + .3, "k_contento")], L=[(0, (-.48, .70, 0)), (T_SAR_b + .15, (-.62, 1.40, 0)), (T_SAR_b + .55, (-.50, .74, 0)), (up, (-.46, .72, 0))] + ([(up + .4, (-L_[0] * -1, L_[1], 0))] if an else []) + [(T_SG2_b + .15, (-.50, .76, 0)), (T_LEV_b - .22, (-.52, .92, 0)), (T_LEV_b + .06, (-.62, 1.62, 0)), (T_DED_b + .25, (-.64, 1.54, 0)), (T_DED_b + .42, (-.62, 1.66, 0)), (T_V17_b, (-.52, .84, 0))],
        R=[(0, (.68, 1.22, 0)), (T_SAR_b + .15, (.66, 1.10, 0)), (T_SAR_b + .5, (.70, 1.30, 0)), (lam - .12, (.22, .92)), (T_F14_b, (.46, 1.0)), (T_V17_b, (.22, .92)), (T_ABJ_b + .3, (.46, 1.04))], le=[(0, 0), (up - .1, 5), (up + .3, -3), (T_LEV_b, -3), (T_V17_b, 2)], ti=[(0, 3), (T_SAR_b + .1, -6), (lam, 6), (T_V15_b, -3), (T_SG2_b + .2, 5), (T_LEV_b, -6), (T_V17_b, 5)], lk=[(0, (-.5, 0)), (lam - .6, (.6, -.2)), (T_F14_b, (-.6, .1)), (T_SG2_b, (.5, .3)), (T_LEV_b + .1, (0, .1)), (T_DED_b + .3, (-.4, .5)), (T_V17_b, (.5, .3))], imp=[(up + .4, .05), (T_LEV_b, .05)]),
        legs=lg, gaf=round(9 * w * kk, 1), oL=O("dedo", 1, round(8 * math.sin((t - T_LEV_b) * 9) * (T_DED_b < t < T_DED_b + .7), 1)) if T_LEV_b - .1 < t < T_V17_b else None, oR=O("helado", .8, -24 if lam - .1 < t < T_F14_b or T_V17_b < t < T_ABJ_b + .3 else 6, est=2, g=round(go, 3) if t < lam else 0, gl=-1))
FB.append(sarg_b)
CO_b = [(T_SAR_b + .10, 155.2, 13.5), (T_V14_b + .15, 154.1, 13.0), (T_DER_b, 153.5, 13.3), (99, 153.5, 13.3)]
def comp_b(t, s):      # el compañero, mareado, sale dando tumbos del coche y se queda agarrado a la nevera
    if t < T_V13_b: return
    y = math.sin(t * 2.1); f, lg, w, kk = va("co", t, CO_b, 120, 90); f = G_b(f[0] + .05 * y * (1 - kk), f[1])
    pj(s, "co", "co", f, dict(rap=.75, c=[(0, "k_mareado")], L=[(0, (-.36, 1.02)), (T_V14_b, (-.14, 1.36)), (T_F14_b, (-.34, .80)), (T_ENT_b, (-.14, 1.34)), (T_LEV_b, (-.40, 1.0)), (T_MAL_b, (-.30, .80))], R=[(0, (.46, 1.16)), (T_V14_b + .1, (.52, 1.30, 0)), (T_F14_b + .2, (.40, .94))], le=[(0, 6)] + vaiv(t, T_V13_b, T_C2 + .5, [9, -7, 6, -9], .62), ti=vaiv(t, T_V13_b, T_C2 + .5, [-12, 10, -9, 12], .62, 1), lk=vaiv(t, T_V13_b, T_C2 + .5, [(.5, 0), (-.5, .3), (.2, -.5)], .5), be=[(0, 14)]), verde=1, legs=lg or dict(hip=[round(40 * y, 1), 40], L=[-40, 0], R=[40, 0], rotL=-8, rotR=8, kneeOut=.6))
FB.append(comp_b)
# ================= POLVO DEL FRENAZO =================
def velo_b(t, s):
    a = T_STOP_b - .22; u = t - a
    if not 0 <= u < 2.4: return
    B = []
    for j in range(34):
        n = .38 * H(j, 3); w = u - n
        if w < 0: continue
        abre = ss(T_SAR_b - .28 + .25 * H(j, 6), T_SAR_b + .75 + .3 * H(j, 6), t); X, Y, Z = 146.5 + 9.5 * H(j, 1), .1 + 2.6 * H(j, 2), 17.5 + 2.4 * H(j, 4); lado = 1 if X > 151 else -1
        r = (.5 + 1.5 * eo(w / .6)) * (.7 + .6 * H(j, 5)); al = min(1, w / .22) * (1 - abre) * .92
        if al > .01: B.append([round(X - 1.5 * (1 - eo(w / .7)) + lado * 2.8 * abre, 3), round(Y + .5 * w + .8 * abre, 3), Z, round(r, 3), round(al, 3)])
    s.fx.append(dict(t="vapor92", b=B, col="238,217,178", col2="226,200,156"))
FB.append(velo_b)
def brillo_b(t, s):      # la maleta brilla al sol
    if t < T_ARR_b - .1: return
    P = C_b.punto(s.ex["camion"], [-1.1, 2.85, 1.0])
    for j, (dx, dy) in enumerate([(-.34, .22), (.32, .30), (.05, -.10)]):
        u = (t - T_ARR_b - .12 - .22 * j) % 1.1
        if t > T_ARR_b + .12 + .22 * j and u < .5: s.fx.append(dict(t="brillo", p=r3([P[0] + dx, P[1] + dy, P[2]]), r=1, a=round(hop(u / .5), 3)))
# ================= CÁMARA: una sola curva; x relativa al camión (que acaba quieto en 146), y del mundo =================
def camara_b():
    r = lambda x: x - 146
    return [      # (hora, (cámara x rel, y, z, mira x rel, y, z, ángulo))
        (T_C1 - .5, (3.0, .10, 37.0, 1.0, 2.9, 15.5, 46)), (T_C1 + .1, (2.8, .12, 37.0, 1.0, 2.9, 15.5, 46)), (T_ACE_b, (.2, .20, 36.0, .6, 2.8, 16.0, 45)), (ini(10) + .05, (5.6, 1.05, 29.0, 4.9, 1.7, 18.5, 48)),
        (T_SEP_b + .1, (4.0, 1.1, 27.6, 3.8, 1.5, 18.5, 49)), (T_SAL_b + .15, (.7, 1.1, 27.6, 1.0, 1.5, 18.5, 49)),
        (T_ABU_b + .40, (15.4, 1.0, 21.6, 15.9, 1.35, 12.5, 47)), (T_CAM_b + .05, (9.8, 1.0, 21.2, 10.2, 1.35, 13.0, 47)), (T_TIR_b + .05, (3.3, 1.05, 24.2, 3.1, 1.35, 14.5, 47)), (T_BES_b + .1, (2.2, 1.1, 24.6, 1.9, 1.4, 14.8, 48)),
        (T_SEC_b + .60, (7.0, 1.2, 26.2, 4.4, 1.4, 18.5, 50)), (T_BIC_b, (6.9, 1.25, 26.6, 3.75, 1.35, 18.5, 50)), (T_FAM_b + .1, (7.4, 1.3, 26.8, 3.6, 1.35, 18.0, 50)),
        (T_STOP_b - .25, (7.6, 1.3, 25.4, 2.6, 1.35, 17.0, 50)), (T_SAR_b + .1, (6.8, 1.2, 20.9, 5.8, 1.5, 13.6, 47)), (T_V14_b + .2, (7.1, 1.45, 20.6, 6.0, 1.45, 13.6, 46)), (T_DER_b, (11.4, 3.7, 21.6, 5.1, .95, 10.8, 50)), (T_V15_b + .5, (9.4, 2.7, 24.4, 3.6, 1.25, 17.4, 50)),
        (T_ENT_b - .1, (7.9, 2.35, 24.8, 2.0, 1.45, 17.4, 49)), (T_SG2_b + .35, (7.65, .75, 24.6, 1.6, 1.95, 17.4, 48)), (T_DED_b + .1, (7.4, .50, 24.4, 1.15, 2.05, 17.4, 48)), (T_V16_b + .12, (6.0, 3.0, 25.2, -.1, 2.3, 17.0, 49)), (T_ARR_b + .1, (1.9, 4.5, 20.7, -.95, 2.75, 16.8, 47)), (T_TOD_b - .08, (1.1, 4.3, 20.3, -.9, 2.7, 16.8, 46)), (T_V17_b + .32, (7.9, 2.9, 24.4, .75, 1.25, 17.0, 41)), (T_C2 + .4, (8.0, 2.7, 24.6, .8, 1.25, 17.0, 40))]
KC_b = camara_b()
def _pl_b(t): v = kl(t, KC_b); x = X_b(t); return [v[0] + x, v[1], v[2], v[3] + x, v[4], v[5], v[6]]
_GA_b = [(q * .055, math.exp(-(q * .055 / .13) ** 2 / 2)) for q in range(-6, 7)]
def plano_b(t):      # la curva, pasada por una campana de ±0,33 s: ni un tirón
    Q = [(w, _pl_b(t + d)) for d, w in _GA_b]; S_ = sum(w for w, _ in Q); v = [sum(w * q[j] for w, q in Q) / S_ for j in range(7)]; return V8(v[:3], v[3:6], v[6])
PLB.append((T_C1, 0, plano_b, {}))
