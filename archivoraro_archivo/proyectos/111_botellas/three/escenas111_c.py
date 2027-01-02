# escenas111_c.py — (lo carga escenas111.py con exec) PARTE C: A OSCURAS. Tramo 4 (frases 9-11, momento especial) y tramo 6 (frases 14-15, búnker). Todo nombre propio acaba en _c.
import copy, random
# ================= MOMENTOS =================
OSC_c, EST_c, CON_c, PAL_c, ASI_c, GEN_c, REP_c, FAR_c = tw(9, "oscuras"), tw(9, "estampan"), tw(9, "contra"), tw(9, "palmeras"), tw(9, "así"), tw(9, "general"), tw(9, "reparte"), tw(9, "faroles")
ESA_c, SIL_c, BOT_c, COR_c, TOD_c, YLO_c, SIG_c, CAE_c, NOH_c, CLI_c, FIN_c = ini(10), tw(10, "silba"), tw(10, "botella"), tw(10, "corren"), tw(10, "todos"), tw(10, "y"), tw(10, "siguiente"), tw(10, "cae"), tw(10, "no"), tw(10, "clinc"), ult(10)
JUS_c, PUE_c = tw(11, "Justo"), tw(11, "puerta")
G1_c, G2_c, G3_c = fot(EST_c + .13), fot(CON_c + .10), fot(PAL_c + .10)      # los tres golpazos
T_LLE_c = T_4 + .92      # la cámara ya está abajo
T_E6_c = fot(ASI_c - .10)      # la cámara pasa entre las palmeras, hacia el carro
T_CLA_c = fot(BOT_c + .36)      # la botella toca el suelo
T_ECH_c = fot(COR_c - .24)      # arranca la estampida
T_SUB_c = fot(COR_c + .24)      # la cámara despega
T_L1_c, T_L2_c, T_W_c = fot(TOD_c + .30), fot(TOD_c + .46), fot(YLO_c - .14)      # la primera lucecita · la segunda · y luego todas
T_BOM_c = fot(CAE_c)      # entra la bomba
T_CON_c = fot(CLI_c - .02)      # «clinc»: todo se para un instante
T_ABJ_c = T_CON_c + 4 / 30      # el picado final
T_ATE_c = T_CON_c + .72      # la cámara, a ras de suelo delante de la puerta
T_ULT_c = T_BUM - .44      # entra el último
T_POR_c = fot(T_BUM - .28)      # portazo
NO_c = dict(k="nada")
# ================= SITIOS =================
C5_c = V8((.05, 1.5, 9.8), (.05, 1.5, 0), 52); C6_c = V8((.10, 2.30, 4.9), (.05, .78, -5.1), 50); CM4_c = V8((.1, 1.20, 7.2), (0, 3.15, -6), 58); CM2_c = V8((6, 130, 190), (0, 47, 0), 60)
def manoP_c(f, dx, dy, z=.08): _, d, r, u = ejes(CAM)[:4]; return [f[i] + r[i] * dx + u[i] * dy - d[i] * z for i in range(3)]
def gir_c(p, ya, pi_=0, fov=52, r=0): a, b = rad(ya), rad(pi_); return V8(p, (p[0] + 10 * math.sin(a) * math.cos(b), p[1] + 10 * math.sin(b), p[2] - 10 * math.cos(a) * math.cos(b)), fov, r)      # cámara en p mirando ya grados a la derecha y pi_ hacia arriba
# las tres palmeras: [x, z, forma, giro, escala, inclina, altoY, doblez]; todas quedan DETRÁS de la cámara cuando llega al carro
PA_c = [[1.20, 5.80, 2, 0, .95, .02, .62, 0], [.74, 5.05, 2, 0, .95, -.05, .60, 0], [-.19, 7.20, 2, pi, .95, -.02, .66, 0]]
def trx_c(P, h):      # dónde está el tronco (x) a la altura h
    x0, z, f, ry, s, inc, sy, dob = P; H_, dx = [(7.6, 1.5), (9.4, -1.1), (6.2, .6)][f]; y = h / sy; u = max(0, min(1, y / H_)); X = kl(y, [(-.3, 0), (.3 * H_, .1 * dx), (.65 * H_, .42 * dx), (H_, dx)]) - dob * math.sin(pi * min(1, 1.12 * u)) ** 1.5 * math.cos(ry); return x0 + (X * s * math.cos(inc) - h * math.sin(inc)) * math.cos(ry)
# ================= CÁMARA DEL TRAMO 4 =================
# los golpes se siguen con un solo barrido, de derecha a izquierda
c5_c = kc((T_4, gir_c((.0, 1.55, 10.3), 7, -1, 53)), (G1_c - .05, gir_c((.02, 1.50, 9.9), 12.5, .5, 51)), (G2_c, gir_c((.04, 1.48, 9.65), 2, 1, 49)), (G3_c, gir_c((.02, 1.52, 9.55), -11, 2, 49)), (G3_c + .28, gir_c((.0, 1.56, 9.45), -12, 1, 49)), (G3_c + .8, gir_c((-.05, 1.70, 8.9), -3, -2, 49)))
c6_c = kc((T_E6_c, V8((-.16, 1.95, 5.6), (.02, .95, -5.1), 51)), (T_E6_c + .5, V8((-.06, 2.18, 5.2), (.03, .88, -5.1), 50)), (REP_c - .12, V8((-.22, 2.05, 4.55), (-.35, .90, -5.1), 48)), (FAR_c + .06, V8((.60, 2.00, 4.30), (1.30, 1.0, -5.1), 49)), (FAR_c + .62, V8((1.72, 1.94, 3.50), (3.95, 1.02, -5.1), 48)), (ESA_c + .24, V8((1.78, 1.92, 3.44), (3.95, 1.04, -5.1), 48)), (SIL_c + .10, V8((.16, 2.00, 4.60), (.08, 1.35, -5.1), 51)), (BOT_c - .05, V8((.10, 2.06, 4.78), (.06, 1.70, -5.1), 52)), (T_CLA_c, V8((.12, 2.10, 4.72), (.05, .75, -5.1), 50)), (T_ECH_c, V8((.12, 2.04, 4.80), (.05, .78, -5.1), 50)), (T_SUB_c + .2, V8((.10, 2.30, 5.9), (.03, .95, -5.1), 54)))
c2_c = kc((T_SUB_c, V8((5, 118, 172), (0, 44, 0), 60)), (TOD_c + .55, V8((5, 126, 186), (0, 43, 0), 60)), (CAE_c, V8((2, 120, 166), (0, 38, 0), 60)), (CAE_c + .9, V8((-1, 104, 130), (0, 26, 0), 57)))
def par_c(t): return t if t < T_CON_c else T_CON_c if t < T_ABJ_c else t      # el reloj, parado en «clinc»
HB_c = lambda t: kl(t, [(CAE_c - .5, 84), (CAE_c + .3, 72), (NOH_c + .25, 52), (T_CON_c, 33), (T_ABJ_c, 33), (T_ABJ_c + .5, 20)])      # la bomba cae cada vez más deprisa
def c3_c(t): t = par_c(t); h = HB_c(t); r = kl(t, [(CAE_c, -12), (NOH_c + .1, -2), (T_CON_c, 8)]); return V8((.22, h + 4.0, -3.1), (.10, h + 4.0 - math.cos(rad(7)) * 10, -3.1 - math.sin(rad(7)) * 10), 66, r)
c4_c = kc((T_ABJ_c, V8((.02, 1.80, -2.35), (.0, 1.40, -6.3), 50)), (T_ATE_c, V8((.02, 1.78, -2.45), (.0, 1.38, -6.3), 48)), (T_POR_c - .03, V8((.03, 1.66, -2.7), (.0, 1.42, -6.3), 48)), (T_BUM - .03, V8((.08, 1.05, 2.6), (0, 2.55, -6), 54)), (T_BUM + .16, V8((.1, 1.15, 7.3), (0, 3.15, -6), 60)), (T_BUM + .62, V8((.1, 1.30, 7.0), (0, 2.9, -6), 57)), (JUS_c + .05, V8((.10, 1.45, 5.2), (0, 2.05, -6), 54)), (PUE_c + .10, V8((.02, 1.62, 3.0), (-.05, 1.72, -6), 51)), (T_C1, V8((-.04, 1.66, 2.1), (-.10, 1.74, -6), 49)))
PLC4 += [(T_4, 0, lambda t: VISTA_4, {}), (T_4, T_LLE_c - T_4, c5_c, dict(log=1, mira=([.3, .6, -60], .30, .50), g=(0, 1))), (T_E6_c, .80, c6_c, {}), (T_SUB_c, 1.0, c2_c, dict(log=1, ctr=([.3, 24, 10], [4, 92, 110]))), (T_BOM_c - .02, .80, c3_c, {}), (T_ABJ_c, T_ATE_c - T_ABJ_c, c4_c, dict(log=1, mira=([0, 1.5, -6.2], .18, .6)))]
# ================= EL AMBIENTE: todo lo que cambia, sin saltos =================
OSC_MAX_c = .88
NEG_c = dict(top='#03061c', mid='#08153c', hor='#173a6c')      # el cielo del tramo 5: casi negro
def mez_c(a, b, k): q = [[int(c[i:i + 2], 16) for i in (1, 3, 5)] for c in (a, b)]; return '#' + ''.join('%02x' % round(x + (y - x) * k) for x, y in zip(*q))
def amb_c(t, s):
    K = [T_4, T_4 + .5, T_E6_c + .15, GEN_c + .45, T_SUB_c + .10, T_SUB_c + .55, T_BOM_c, T_BOM_c + .6, T_ABJ_c, T_ABJ_c + .40, T_BUM - .05, T_BUM + .1]
    z = lambda *v: round(kl(t, list(zip(K, v))), 4); w = lambda *v: [round(a, 4) for a in kl(t, list(zip(K, v)))]
    A, B, C, D, E, F = [-.35, .5, -.6], [.42, .62, .40], [-.5, .6, .45], [-.42, .34, -.84], [-.55, .50, -.55], [-.5, .6, .55]
    L5, L6, L2, L4 = [.35, .42, -.85, 1.5], [-.45, .48, -.8, 1.4], lunaEn(CM2_c, 430, 130, .66), [.5, .7, -1, .9]
    amb(s, hemiI=z(.40, .60, .70, .95, .95, .03, .03, .04, .04, .80, .80, 1), solI=z(.34, .80, 1.0, .95, .95, .40, .40, .36, .36, .9, .9, 1), entI=z(.30, .40, .55, .55, .55, .24, .24, .28, .28, .5, .5, .55), luzD=w(A, B, B, C, C, D, D, E, E, F, F, F), luna=w([-.3, .25, -.9, 1.2], L5, L5, L6, L6, L2, L2, [-.4, .7, -.6, 1], [-.4, .7, -.6, 1], L4, L4, L4),
        antorchas=round(kl(t, [(GEN_c + .25, 0), (FAR_c + .2, .85), (T_SUB_c, .85), (T_SUB_c + .3, 0), (99, 0)]), 3), lampP=round(kl(t, [(T_E6_c, 0), (GEN_c, 0), (GEN_c + .3, .8), (T_SUB_c, .8), (T_SUB_c + .3, 0), (T_ABJ_c, 0), (T_ABJ_c + .3, 1), (T_BUM, 1), (T_BUM + .1, 0)]), 3),
        selva=1, base=1, hide=["hamaca", "palH", "gramo"] + (["interior"] if t < T_ABJ_c + .05 or t > T_BUM else []), puerta=round(kl(t, [(T_ABJ_c, 1.75), (T_POR_c - .13, 1.75), (T_POR_c, 0), (T_POR_c + .05, .07), (T_POR_c + .10, 0), (99, 0)]), 3) if t > T_ABJ_c else 0)
    k = ss(T_SUB_c + .15, T_SUB_c + .6, t) * (1 - ss(T_ABJ_c + .1, T_ABJ_c + .45, t)); alto = CAM[1]
    if k > 0: amb(s, cielo={q: mez_c(a, NEG_c[q], k) for q, a in dict(top='#060d3c', mid='#113a8c', hor='#2a86ae').items()}, marI=round(1 - .30 * k, 3))
    osc = ss(T_SUB_c + .10, T_SUB_c + .50, t) * (1 - ss(T_ABJ_c + .08, T_ABJ_c + .34, t))
    osc = max(osc, .85 * (1 - ss(T_4 + .46, T_4 + .72, t)))      # y el picado de «a oscuras»
    if osc > 0: amb(s, selvaO=round(OSC_MAX_c * osc, 3))
    if alto > 14: amb(s, **AIRE, dof=0)
    if T_SUB_c < t < T_ABJ_c + .3 and alto > 14: amb(s, niebla=3.4, somR=130 if alto > 90 else 90)
    if t < T_4 + .46: amb(s, avion=dict(p=AV), azul=1)
    if t > T_BUM + .25: amb(s, foco=[14, 70, 3])
    s.ex.setdefault("focos", [])
    if T_4 + .3 < t < T_E6_c + .6: k = 1 - ss(T_E6_c, T_E6_c + .6, t); s.ex["focos"] += [[[-1.0, 2.5, 8.2], '#7fabff', round(15 * k, 2), 7], [[1.2, 2.4, 7.0], '#7fabff', round(14 * k, 2), 7], [[.1, 2.6, 3.4], '#6f9dff', round(13 * k, 2), 8]]
def avionA_c(t, s):      # los del avión siguen en cuadro un instante, mientras la cámara se deja caer por la compuerta
    if t < T_4 + .14:
        for f in FA3: f(t, s)
# ================= FRASE 9: TRES GOLPAZOS, UNO POR PALMERA =================
def salto_c(t, t0, d, h): u = (t - t0) / d; return h * 4 * u * (1 - u) if 0 < u < 1 else 0
def dob_c(t, g, a): return st(t, [(0, 0), (g, a), (g + .07, round(a * .6, 2)), (g + .13, round(-a * .45, 2)), (g + .23, round(a * .25, 2)), (g + .33, 0)])
def pal_c(t, i): P = list(PA_c[i]); g = (G1_c, G2_c, G3_c)[i]; l = (-1, 1, 1)[i]; P[7] = dob_c(t, g, -.20 * l); P[5] = round(P[5] - l * math.cos(P[3]) * .05 * golpe(t, g, 5, 20), 4); return P
TOC_c = [G1_c + .46, G2_c + .42, G3_c + .36]      # a cada uno le cae su coco en el casco
def coco_c(t, tc, H_, p0, lado, piso=.14):      # cae del penacho, rebota en el casco (H_) y se va rodando
    h0 = p0[1]; v = .5 * 14; d = math.sqrt((h0 - H_[1]) / v); y = t - tc
    if y < -d: return p0
    if y < 0: u = 1 + y / d; return [lerp(p0[0], H_[0], u), h0 - v * (u * d) ** 2, lerp(p0[2], H_[2], u)]
    vx = .95 * lado; yy = H_[1] + 1.9 * y - v * y * y; tf = (1.9 + math.sqrt(1.9 ** 2 + 4 * v * (H_[1] - piso))) / (2 * v)
    if y < tf: return [H_[0] + vx * y, yy, H_[2] + .5 * y]
    w = y - tf; b = .30; return [H_[0] + vx * (tf + .5 * eo(w / .8)), piso + (.22 * 4 * (w / b) * (1 - w / b) if w < b else 0), H_[2] + .5 * tf]
def palmeras_c(t, s):
    if not T_4 + .2 < t < T_E6_c + .62: return
    P = [pal_c(t, i) for i in range(3)]; amb(s, palB=P); K = []
    for i in range(3):
        h = CAB_c[i](t); p0 = [trx_c(PA_c[i], 3.5) + (.18, -.2, -.25)[i], 3.75, PA_c[i][1] + .2]; K.append([round(q, 3) for q in coco_c(t, TOC_c[i], [h[0], h[1] + .40, PA_c[i][1] + .2], p0, (1, -1, -1)[i])] + [.95])
        g = (G1_c, G2_c, G3_c)[i]; q = [p0[0] + (-.5, .45, .4)[i], 3.7, PA_c[i][1] + (.5, -.3, .35)[i]]; y = max(0, t - g - .10); K.append([round(q[0] + .3 * y * (-1, 1, 1)[i], 3), round(max(.14, 3.7 - 6.5 * y * y), 3), round(q[2], 3), .9])
    M = []
    for j in range(24):      # hojas que se sueltan y bajan planeando
        i = j % 3; g = (G1_c, G2_c, G3_c)[i]; y = t - g - .05 * H(j, 2)
        if 0 < y < 1.9: a = H(j, 3) * 6; x0 = trx_c(PA_c[i], 2.8); M.append([round(x0 + (H(j, 4) - .5) * 2.2 * eo(y / 1.2) + .18 * math.sin(y * 5 + j), 3), round(max(.04, 3.3 + .5 * H(j, 5) - 1.9 * y), 3), round(PA_c[i][1] - .2 + .9 * (H(j, 6) - .4) * eo(y), 3), round(.26 + .14 * H(j, 7), 2), round(.5 * math.sin(y * 6 + j), 3), round(a + y * 2, 3), round(.6 * math.cos(y * 5 + a), 3), 2 if j % 4 else 3])
    amb(s, cocos=K, matas=M)
    for g, dx in ((G1_c, -16), (G2_c, 18), (G3_c, 30)):
        if t >= g: sacude(s, g, dx, 9)
    for i, g in enumerate((G1_c, G2_c, G3_c)): polvo(s, g, [trx_c(PA_c[i], 1.7) + (.2, -.2, -.2)[i], 1.6, PA_c[i][1] + .25], .34, 7, 5 + i, .45, "#c9d4ea", .55)
# cada uno: lado del tronco (−1 queda a su izquierda), palmera, hora del golpe, camino hasta allí
def alto_c(who): a, b, c = MD[who]; return (b + c) * a / 1700 + .17      # a qué altura están los ojos
def head_c(i, k, h=1.57): return trx_c(PA_c[i], h) + (1, -1, -1)[i] * (.15 + .32 * (1 - .62 * k))      # x del centro de la cabeza con la mejilla pegada al tronco
CAB_c = [lambda t, i=i: [head_c(i, .85), 1.71, 0] for i in range(3)]
PEG_c = .33      # del centro del tronco al centro de la cabeza, aplastada
def choque_c(t, s, i, who, K, caras, ini_, mu=1.0):
    g = (G1_c, G2_c, G3_c)[i]; l = (-1, 1, 1)[i]; Z = PA_c[i][1] + .20; t0 = g - .13; hx = head_c(i, .85); L_ = alto_c(who); an = rad(13)
    if not ini_ < t < (T_E6_c + .60 if i == 2 else G3_c + .17): return      # los dos primeros ya están fuera de cuadro: no vuelven a salir cortados
    xh = hx - l * L_ * math.sin(an)      # pies en el momento del golpe: el cuerpo va por el aire, la cara por delante
    desliza = kl(t, [(g + .22, 0), (g + .5, .10), (g + .95, .42), (g + 1.4, .55), (99, .55)]) * mu      # y luego resbala tronco abajo, despacito
    pv = 1.6
    if t < t0: q, lg, w, k = va(who, t, K, 250, 160); f = [q[0], .05 * k, q[1]]; ro = 5 * l * ss(t0 - .5, t0, t)
    else:
        ro = l * kl(t, [(t0, 5), (g, 13 - 8 * (i == 2)), (g + .05, 16 - 11 * (i == 2)), (g + .13, 8 - 5 * (i == 2)), (g + .30, 2), (99, 2)]); hy = kl(t, [(t0, L_), (g, L_ + .10), (g + .12, L_ + .06), (g + .30, L_ + .02), (99, L_ + .02)]); hhx = lerp(xh - l * .22 + l * L_ * math.sin(rad(5)), head_c(i, .85, L_ - .41 * desliza), ss(t0, g, t)) + l * .05 * golpe(t, g, 9, 30) * (t >= g)
        f = [hhx - math.sin(rad(ro)) * L_, max(.0, hy - math.cos(rad(ro)) * L_), lerp(K[-1][2], Z, ss(t0, g, t))]
        P_ = pal_c(t, i); h_ = f[1] + math.cos(rad(ro)) * L_; a_ = pr(CAM, [trx_c(P_, h_), h_, P_[1]]); b_ = pr(CAM, [f[0] + math.sin(rad(ro)) * L_, h_, f[2]]); f[0] += ss(t0, g, t) * (a_[0] - b_[0] - l * kl(t, [(g, PEG_c), (g + .3, .37), (99, .37)]) * b_[3]) / b_[3]      # la mejilla, pegada al tronco aunque se doble
        v = hop((t - g - .10) / .34); u = math.sin((t - g) * 24) * math.exp(-max(0, t - g - .15) * 3)
        lg = dict(hip=[0, 0], L=[-l * 420 + 40, -170], R=[-l * 190, -290], rotL=40 * l, rotR=58 * l, kneeOut=.5) if t < g + .10 else dict(hip=[0, round(480 * desliza, 1)], L=[round(-70 - 120 * desliza - 110 * v), round(-150 * v - 60 * abs(u) * (1 - ss(g + .3, g + .6, t)))], R=[round(70 + 120 * desliza + 110 * v), round(-230 * v - 60 * abs(1 - u) * (1 - ss(g + .2, g + .55, t)))], rotL=round(-20 * v), rotR=round(20 * v), kneeOut=.8)
    ap = kl(t, [(g - .035, 0), (g, 1), (g + .10, .78), (g + .17, .95), (g + .45, .85), (99, .62)]); tx = trx_c(PA_c[i], 1.5); base = f[1] - .41 * desliza
    CAB_c[i] = lambda tt, c=[f[0] + math.sin(rad(ro if t >= t0 else 0)) * L_, base + L_, Z]: c
    B = [tx + l * .14, 1.06 - .42 * desliza, Z + .02]; cerca, lejos = ("L", "R") if l < 0 else ("R", "L"); agarra = t > t0 + .07
    toc = TOC_c[i]
    pj(s, who, who + ("sinA" if who == "s02" and t >= g else ""), f, dict(rap=1.6, c=[(0, caras[0]), (g - .05, caras[1]), (g + .42, caras[2]), (toc, "k_susto"), (toc + .22, caras[3])],
        **{cerca: [(0, (.52 * l, 1.34)), (t0 - .25, (.62 * l, 1.44))] + ([(t0, anca(B))] if agarra else []), lejos: [(0, (.20 * l, 1.22)), (t0 - .3, (.34 * l, 1.34)), (t0, (-.30 * l, 1.30)), (g + .03, (-.78 * l, 1.66)), (g + .22, (-.66 * l, 1.30)), (g + .40, (-.74 * l, 1.52)), (toc, (-.52 * l, 1.20)), (toc + .18, (-.60 * l, 1.36)), (toc + .5, (-.44 * l, .90))]},
        le=[(0, 6 * l), (t0, 3 * l), (g + .3, 0)], ti=[(0, -4 * l), (t0, 4 * l), (g - .04, -6 * l), (g + .05, -7 * l), (g + .5, 5 * l), (toc, -6 * l), (toc + .25, 4 * l)], lk=[(0, (.7 * l, .2)), (g + .3, (-.3 * l, .2)), (toc - .15, (-.2 * l, .8)), (toc + .2, (-.6 * l, 0))], imp=[(g, .10), (toc, -.13)]),
        legs=lg, rot=round(ro, 2), noContacto=1 if t > t0 else None, n2=dict(ex=OJ, apl=[l, round(ap, 3)]), oL=NO_c, oR=NO_c)
def golpazos_c(t, s):
    hx = [head_c(i, .85) for i in range(3)]
    # 1: el barbudo entra por la derecha · 2: el del casco viene de frente desde el búnker · 3: el del tupé cruza al fondo, da la vuelta a ciegas y llega el primero a la cámara
    choque_c(t, s, 0, "s02", [(T_4 + .05, 3.3, 5.7), (G1_c + .02, hx[0] + .55, 6.0)], ("k_miedo", "k_esfuerzo", "k_deadpan", "k_mareado"), T_4 + .05)
    choque_c(t, s, 1, "s07", [(T_4, -.9, .6), (T_4 + .55, -1.0, 2.0), (G2_c - .02, hx[1] - .55, 5.25)], ("k_panico", "k_esfuerzo", "k_triste", "k_mareado"), T_4 + .05)
    choque_c(t, s, 2, "s18", [(T_4, 2.6, 2.0), (G1_c - .05, .2, 2.4), (G1_c + .30, -1.35, 3.3), (G3_c - .02, hx[2] - .60, 7.4)], ("k_miedo", "k_esfuerzo", "k_susto", "k_mareado"), T_4 + .05, .45)
    if t >= G1_c:      # el antifaz sale volando hacia la cámara
        y = t - G1_c; A = [hx[0], 2.05, 6.1]; d = .95; p = arco(t, G1_c, G1_c + d, A, [1.15, .10, 8.0], 1.0)
        if y < d: suelto(s, "antifaz_c", "antifaz", p, -24 - 420 * y, .9, plano=1, zBias=1.5)
    for i, (w, K) in enumerate((("s12", [(T_4, -2.6, -1.5), (G1_c + .2, -.9, .2), (G2_c + .2, 1.2, .8), (T_E6_c + .3, 3.6, 0)]), ("s16", [(T_4 + .1, 2.4, -2.2), (G1_c + .3, .9, -1.4), (G2_c + .3, -.8, -.4), (T_E6_c + .3, -3.0, 0)]))):      # al fondo, dos más andan a tientas
        if T_4 + .05 < t < T_E6_c + .2: q, lg, ww, k = va(w, t, K, 210, 130); d = 1 if w == "s12" else -1; r = math.sin(t * 8 + i); pj(s, w, w + "f", [q[0], .05 * k, q[1]], dict(rap=1.3, c=[(0, "k_miedo"), (G2_c, "k_susto")], L=[(0, (.30 * d - .18, 1.30 + .1 * r))], R=[(0, (.30 * d + .18, 1.34 - .1 * r))], le=[(0, 7 * d)], ti=[(0, -5 * d + 3 * r)], lk=[(0, (.5 * d, .2))]), legs=lg, n2=dict(ex=OJ), oL=NO_c, oR=NO_c)
# ================= FRASE 9 (2.ª mitad) y 10: EL CARRO DE LOS FAROLES Y LA ESTAMPIDA =================
CA_c = pie3(C6_c, 226, 5.05); GE_c = pie3(C6_c, 236, 5.7)
def carX_c(t): return kl(t, [(T_E6_c - .24, -2.9), (GEN_c + .08, .10), (GEN_c + .22, -.05), (GEN_c + .34, 0), (99, 0)])      # el carro entra rodando, se pasa un pelo y se asienta
COLA_c = [("s05", 660, 5.35, (.36, .98), "k_contento"), ("s16", 846, 6.55, (.38, 1.12), "k_contento"), ("s03", 1000, 7.6, (.40, 1.08), "k_sorpresa"), ("s12", 1165, 8.2, (.38, 1.2), "k_contento"), ("s11", 1320, 8.6, (.38, 1.2), "k_sorpresa"), ("s09", 1465, 8.8, (.38, 1.2), "k_contento"), ("s01", 1665, 8.5, (.38, 1.25), "k_contento")]
NC_c = len(COLA_c); HP_c = .125; DK_c = .20; T0P_c = REP_c - .12; NF_c = NC_c - 1      # cadena: lo que tarda cada pase · cada cuánto sale un farol · el primero
def sale_c(k): return T0P_c + DK_c * k      # el farol k sale del carro…
def llega_c(k, j): return sale_c(k) + HP_c * (j + 1)      # …y pasa por las manos del soldado j
def dueno_c(j): return NF_c - 1 - j      # el que se queda el soldado j (el último de la cola, el primero)
T_ROB_c = llega_c(0, 5) + .04      # al último no le llega: alarga las manos… y nada
T_CAR_c = T_ROB_c + .55      # uno se alumbra la cara con el suyo
def tuyo_c(i): return llega_c(dueno_c(i), i) if i < NF_c else 99
lim_c = lambda L: [q for q in L if q[0] < 90]
def farol_c(s, id, q, e, rot=0, a=1): suelto(s, "fa" + id + "_c", "farolL", q, rot, e, plano=1, zBias=.55, sinLuz=1)
def huye_c(who, t, f0, i, xf, t1, d, via=None):
    d = math.hypot(xf - f0[0], 6.6 - f0[2]) / 6.3      # da un respingo y sale corriendo HACIA la cámara, farol en alto
    if t < t1: return f0, None, hop((t - t1 + .16) / .16) * .16 * (t > t1 - .16), 0, False
    K = [(t1, f0[0], f0[2])] + ([(t1 + d * .42, via[0], via[1])] if via else []) + [(t1 + d, xf, 6.6)]; q, lg, w, k = va(who, t, K, 240, 170); return [q[0], 0, q[1]], lg, .09 * abs(w), w, True
def colas_c(t, s):
    if not T_E6_c - .26 < t < T_SUB_c + .7 or CAM[1] > 16: return
    cx = carX_c(t); enc = int(22 * lin(T_E6_c - .02, GEN_c + .30, t) ** 1.2 + .5)      # los faroles del carro se van encendiendo uno a uno: de ahí sale la luz
    amb(s, carro=dict(p=[round(CA_c[0] + cx, 4), 0, CA_c[2]], ry=.10, s=.80, enc=enc, luz=round(.62 * enc / 22 * (1 - ss(T_SUB_c, T_SUB_c + .5, t)), 3)))
    sale = un(C6_c, 380, 1040, 5.1); sus = SIL_c + .10; PS = []
    for i, (w, x, z, m, c) in enumerate(COLA_c):
        f0 = pie3(C6_c, x, z); ent = T_E6_c - .22 + .05 * i; tl = tuyo_c(i); xf = (2.0, 1.25, 2.5, .75, 2.8, 2.0, 2.6)[i]; f, lg, y, ww, co = huye_c(w, t, f0, i, xf, T_ECH_c + (.0, .03, .05, .05, .07, .06, .09)[i], (.44, .54, .66, .74, .8, .84, .86)[i])
        if t < ent + .60: q, lg, ww, k = va(w, t, [(ent, f0[0] + 2.6, f0[2] + .2), (ent + .60, f0[0], f0[2])], 220, 140); f = [q[0], 0, q[1]]
        y += salto_c(t, tl, .22, .12) + salto_c(t, sus + .03 * i, .24, .18) + salto_c(t, T_CLA_c + .02 * i, .2, .12)
        sube = ss(T_ECH_c, T_ECH_c + .25, t) * (.55 if co else 0); b = m[1] + (.08 * math.sin(t * 9 + i) if t > tl + .2 else 0) + sube; ca = ss(T_CAR_c, T_CAR_c + .14, t) * (1 - ss(sus, sus + .12, t)) if i == 2 else 0; b += .14 * ca; PS.append((f, y, manoP_c([f[0], f[1] + y, f[2]], lerp(m[0], .04, ca) + .03 * math.sin(t * 7 + i * 2), b), tl, f0, m))
    for i, (w, x, z, m, c) in enumerate(COLA_c):
        f, y, P, tl, f0, m = PS[i]; ent = T_E6_c - .22 + .05 * i; co = t >= T_ECH_c + (.0, .03, .05, .05, .07, .06, .09)[i]; lg = None; ww = 0
        if t < ent + .60: lg = va(w, t, [(ent, f0[0] + 2.6, f0[2] + .2), (ent + .60, f0[0], f0[2])], 220, 140)[1]
        if co: lg = huye_c(w, t, f0, i, (2.0, 1.25, 2.5, .75, 2.8, 2.0, 2.6)[i], T_ECH_c + (.0, .03, .05, .05, .07, .06, .09)[i], (.44, .54, .66, .74, .8, .84, .86)[i])[1]
        pasa = [llega_c(k, i) for k in range(NF_c - i)] or [T_ROB_c]; L_ = [(0, (-.1, 1.22)), (ent + .5, (-.30, .90))]; R_ = [(0, (.30, 1.24)), (ent + .55, (.34, .90))]; ti = [(0, -5), (ent + .6, 4)]
        for n, a in enumerate(pasa):      # de mano en mano: lo coge con la izquierda, se gira y lo suelta con la derecha
            L_ += [(a - .09, (-.56, 1.24 + .06 * (n % 2))), (a + .01, (.02, 1.10))]; R_ += [(a - .05, (.04, 1.08)), (a + .04, (.58, 1.22 - .05 * (n % 2)))]; ti += [(a - .09, -8), (a + .02, 8)]
        en = t > tl - .03; r = (.6 if i % 2 else -.5); R_ += [(tl, anca(P))] if en else []; L_ += [(tl + .18, (-.44, 1.34)), (tl + .5, (-.34, .88)), (sus + .04 * i, (-.50, 1.66)), (T_CLA_c, (-.40, 1.15)), (T_ECH_c, (-.52, 1.75 + .1 * (i % 2)) if i > 1 else (-.28, .92))]
        solo = i == NF_c; C_ = [(0, "k_miedo"), (pasa[0] - .1, "k_contento" if solo else "k_sorpresa"), (tl + .06, c)] + ([(T_ROB_c + .12, "k_sorpresa"), (T_ROB_c + .34, "k_triste")] if solo else [(T_CAR_c, "k_burla")] if i == 2 else [(T_CAR_c + .05 + .07 * i, ("k_contento", "k_burla", c, "k_sorpresa", "k_contento", "k_pillo")[i])])
        if solo: L_ = L_[:2] + [(T_ROB_c, (.42, 1.30)), (T_ROB_c + .14, (-.34, 1.36)), (T_ROB_c + .34, (-.50, 1.22)), (T_CAR_c + .1, (-.36, .86))] + L_[-5:]; R_ = R_[:2] + [(T_ROB_c, (-.05, 1.16)), (T_ROB_c + .14, (.40, 1.36)), (T_ROB_c + .34, (.56, 1.22)), (T_CAR_c + .1, (.38, .86)), (sus + .04, (.50, 1.60)), (T_ECH_c, (.52, 1.70))]; ti = ti[:2] + [(T_ROB_c, -9), (T_ROB_c + .3, 8), (T_CAR_c, -8)]
        L_, R_, C_, ti = lim_c(L_), lim_c(R_), lim_c(C_), lim_c(ti)
        pj(s, w, w, f, dict(rap=1.5, c=C_ + [(sus + .04 * i, "k_susto"), (T_CLA_c + .02, "k_sorpresa"), (T_ECH_c - .02, "k_panico" if i % 3 else "k_histerico")], L=L_, R=R_,
            le=lim_c([(0, -9), (ent + .6, 3), (tl, 6), (tl + .2, -3)]) + [(sus + .04 * i, -7), (T_CLA_c, 6), (T_ECH_c, -5), (T_ECH_c + .1, 5 - 10 * (i % 2))], ti=ti + lim_c([(tl, 9), (tl + .35, -6)]) + [(ESA_c + .1 * i, 7), (sus + .04 * i, -11), (T_CLA_c, 9), (T_ECH_c, -8 + 16 * (i % 2))], lk=lim_c([(0, (-.8, .1)), (tl + .05, (.6, -.2)), (tl + .4, (r, 0))]) + ([(T_ROB_c + .12, (-.1, -.9)), (T_ROB_c + .42, (-.7, -.3))] if solo else [(ESA_c, ((.9, .1) if i > 2 else (-r, .1)))]) + [(sus + .04 * i, (-.2, .95)), (T_CLA_c - .05, (-.3, -.8)), (T_CLA_c + .14, (.7 - 1.4 * (i % 2), 0)), (T_ECH_c, (0, 0))], imp=lim_c([(tl, -.07)]) + [(sus + .04 * i, .09), (T_CLA_c + .2, -.06), (T_ECH_c, .09)]),
            legs=lg, air=max(0, y), noContacto=1 if co else None, n2=dict(ex=OJ), oL=NO_c, oR=NO_c)
        if w in ("s11", "s09", "s01") and 1234 <= round(t * FPS) <= 1264: s.ch[-1]["dentro"] = 1      # la antorcha les ponía la cara rosada: blanco neutro
        if t >= tl: farol_c(s, w, P, 1.18 * (1 + .45 * golpe(t, tl, 9, 26)), 10 * math.sin(t * 8 + i) + (16 * math.sin(t * 19 + i) if co else 0))
        if co and i < 3: s.ex["focos"].append([r3(P), '#ffae50', 7, 5])
    for k in range(NF_c):      # los faroles que van de mano en mano
        j1 = NF_c - 1 - k; a = sale_c(k)
        if not a <= t < llega_c(k, j1): continue
        v = (t - a) / HP_c; j = int(v); u = v - j; n = COLA_c; de = sale if j == 0 else [(p + q) / 2 for p, q in zip(PS[j - 1][2], manoP_c(PS[j - 1][0], 0, 1.1))]; al = PS[j][2] if j == j1 else [(p + q) / 2 for p, q in zip(PS[j][2], manoP_c(PS[j][0], 0, 1.1))]; Q = [lerp(p, q, u * u * (3 - 2 * u)) for p, q in zip(de, al)]; Q[1] += .22 * 4 * u * (1 - u); farol_c(s, COLA_c[j1][0], Q, 1.25, 26 * math.sin(v * pi)); s.ex["focos"].append([r3(Q), '#ffae50', 8, 5])
    # el general: empuja el carro y va sacando faroles
    f0 = GE_c; t1 = T_ECH_c + .04; f, lg, y, ww, co = huye_c("ge", t, f0, 0, .15, t1, .74, via=(.70, -.55))
    if t < GEN_c + .5: K = [(a, GE_c[0] + carX_c(a), GE_c[2]) for a in [T_E6_c - .24 + .06 * j for j in range(16)]]; q, lg, ww, k = va("ge", t, K, 170, 110); f = [q[0], 0, q[1]]
    L_, R_, le, ti, lk = [(0, (-.30, .96)), (GEN_c + .1, (-.60, 1.0))], [(0, (.52, .92)), (GEN_c + .10, (.44, 1.30))], [(0, 12), (GEN_c + .08, -8)], [(0, -5), (GEN_c + .1, 7)], [(0, (.7, 0))]
    for i in range(NF_c): l = sale_c(i); L_ += [(l - .05, (-.46 - .08 * (i % 2), .92 + .2 * (i % 2)))]; R_ += [(l - .07, (.36, .88)), (l + .01, (.66, 1.30 + .07 * (i % 3)))]; le += [(l - .07, -3), (l + .01, 6)]; ti += [(l - .07, 6), (l + .01, -7)]; lk += [(l - .07, (.1, -.6)), (l + .01, (.8, .1))]
    z5 = sale_c(NF_c - 1); sus = SIL_c + .06; P = manoP_c([f[0], f[1] + y, f[2]], .62, 1.06 + .05 * math.sin(t * 7) + .6 * ss(t1, t1 + .25, t)); g0 = z5 + .22
    R_ += [(z5 + .12, (.50, .86)), (g0, anca(P) if t >= g0 else (.5, .9))]; L_ += [(z5 + .2, (-.46, 1.26)), (ESA_c + .1, (-.50, .92)), (sus, (-.58, 1.62)), (T_CLA_c, (-.5, 1.1)), (t1, (-.62, 1.70))]
    pj(s, "ge", "ge", f, dict(rap=1.5, c=[(0, "k_esfuerzo"), (GEN_c + .10, "k_orgullo"), (sus, "k_susto"), (T_CLA_c + .02, "k_sorpresa"), (t1 - .04, "k_panico")], L=L_, R=R_, le=le + [(z5 + .3, -4), (ESA_c + .2, 4), (sus, -8), (T_CLA_c, 7), (t1, -5), (t1 + .2, 4)], ti=ti + [(z5 + .3, 6), (ESA_c + .15, -6), (sus, -9), (T_CLA_c, 8), (t1, -7), (t1 + .25, 7)], lk=lk + [(z5 + .3, (.3, 0)), (ESA_c + .2, (-.3, .1)), (sus, (.2, .95)), (T_CLA_c - .05, (.3, -.8)), (T_CLA_c + .14, (.8, 0)), (t1, (0, 0))], imp=[(GEN_c + .10, -.06), (sus, .09), (t1, .10)]),
        legs=lg, air=max(0, y + salto_c(t, sus, .24, .16)), noContacto=1 if co else None, oL=NO_c, oR=NO_c)
    if t >= g0: farol_c(s, "ge", P, 1.4 * (.6 + .4 * back(lin(g0, g0 + .16, t))), 8 * math.sin(t * 7) + (14 * math.sin(t * 20) if co else 0))
    if co: s.ex["focos"].append([r3(P), '#ffae50', 8, 6])
def botella_c(t, s):      # la botella que silba: baja dando vueltas desde el cielo y… clinc
    if not SIL_c - .05 < t < T_SUB_c + .5: return
    g = suelo(C6_c, 452, 1680); y = t - T_CLA_c
    if y < 0: u = lin(SIL_c - .05, T_CLA_c, t); h = 8.0 * (1 - u ** 1.35) + .12; p = [g[0] - .25 * (1 - u), h, g[2] - 5.0 * (1 - u)]; a = 200 + 1120 * (1 - u)
    else:
        h = .12; w = y
        for d, k in ((.24, .46), (.16, .20), (.10, .08)):
            if 0 <= w < d: h = .12 + k * 4 * (w / d) * (1 - w / d)
            w -= d
        p = [g[0] + .32 * eo(y / .7), h, g[2] + .1 * eo(y / .7)]; a = 200 + 430 * eo(y / .7, 2)
    amb(s, botellas=[r3(p) + [round(q, 4) for q in giroB(C6_c, a, 8)] + [1.5]]); polvo(s, T_CLA_c, [g[0], .05, g[2]], .30, 6, 4, .4, "#e0b27a", .5)
    if 0 <= y < .13: q = pr(CAM, [g[0], .12, g[2]]); s.fx.append(dict(t="clinc111", r=round(.50 + .3 * y / .13, 2), a=round(.6 + .4 * y / .13, 2), c=[round(q[0]), round(q[1])]))
# ================= EL MOMENTO ESPECIAL: LAS LUCES CORREN POR LA SELVA =================
def chispa_c(t, s):      # la cámara sube detrás de una chispa del farol del general, entre las hojas
    u = lin(T_SUB_c - .06, T_SUB_c + .74, t)
    if not 0 < u < 1: return
    for j in range(12):      # la chispa y su cola
        v = max(0, u - .011 * j); d = 2.6 + 3.2 * v; x = 540 + (190 * (1 - v) + 40) * math.sin(v * 9.5); y = lerp(1180, 820, ss(0, .35, v)) - 330 * ss(.45, 1, v); s.ob.append(dict(k="brillo", p=r3(un(CAM, x, y, d)), s=round((.11 if j == 0 else .075 * (1 - j / 12)) * (1 - ss(.82, 1, u)) * d / 3, 3), o=round(1 if j == 0 else .8 * (1 - j / 12), 2), c="#ffe9a8" if j == 0 else "#ffb040"))
    v = u; d = 2.7 + 3.2 * v; s.ob.append(dict(k="brillo", p=r3(un(CAM, 540 + (190 * (1 - v) + 40) * math.sin(v * 9.5), lerp(1180, 820, ss(0, .35, v)) - 330 * ss(.45, 1, v), d)), s=round(.34 * (1 - ss(.55, .95, u)) * d / 3, 3), o=round(.16 * (1 - ss(.30, .55, u)), 3), c="#ff9a30"))
    if .06 < u < .52:
        k = ss(.06, .14, u) * (1 - ss(.42, .52, u)); amb(s, matas=[[round(q, 3) for q in un(CAM, 540 + (1 if j % 2 else -1) * (760 - 200 * H(j, 3)) * (1 + .5 / d), 960 + 1900 * (H(j, 2) - .5), d)] + [round(.44 * k, 3), round(H(j, 4) * 6, 2), round(H(j, 5) * 6, 2), round(H(j, 6) * 6, 2), [2, 3][j % 2]] for j in range(16) for d in [((H(j, 1) - u * 5) % 1) * 2.4 + .6]])
MA_c = [[round(15.5 * math.sqrt(H(j, 41)) * math.cos(j * 2.4), 2), round(.2 + 1.6 * H(j, 42), 2), round(2 + 13 * math.sqrt(H(j, 41)) * math.sin(j * 2.4), 2), round(3.2 + 1.8 * H(j, 43), 2), 0, round(6 * H(j, 44), 2), 0, j % 2] for j in range(120)]      # copas encima del claro (las mismas del tramo 5): desde lo alto no se ve la base
# TRESCIENTOS HOMBRES CON UN FAROL (también los usa el tramo 5, escenas111_a2.py): duermen en grupitos por toda la selva que se ve, se encienden al azar en una ola y salen corriendo cada uno a su aire hasta la puerta (DI_a2)
# C = cámara desde la que se reparten; enc(q) = cuándo se enciende el farol q de CAM_a2 (los mismos tiempos que usa el sonido); lle = (llegan los primeros, llegan los últimos); sem = semilla
def gente_c(C, enc, lle, sem, lejos=185):
    r = random.Random(sem); D = DI_a2; G, L = [], []
    while len(L) < 299:
        n = r.choice((1, 1, 2, 3, 3, 4, 5, 6, 7, 9)); sx, sy = r.uniform(-90, 1170), 300 + 1750 * r.random() ** .85; q = un(C, sx, sy, 1)
        if q[1] >= C[1] - .02: continue
        k = C[1] / (C[1] - q[1]); x, z = C[0] + (q[0] - C[0]) * k, C[2] + (q[2] - C[2]) * k; R = math.hypot(x - D[0], z - D[2])
        if not 13 < R < lejos or z < -142: continue
        g = dict(i=len(G), send=r.random() < .5, f=r.uniform(0, 6.3), am=r.uniform(.05, .20) * r.choice((-1, 1)), pr=r.uniform(-.10, .10), an=r.uniform(.15, .60)); G.append(g); sg = 2.2 + .9 * math.sqrt(n) + R * .012
        for _ in range(n): L.append(dict(g=g, x=x + r.gauss(0, sg), z=z + r.gauss(0, sg)))
    L = L[:299]; SEN = [(-2.75, .45, .9), (-.70, .50, 2.6), (1.72, .50, 1.7)]      # tres senderos anchos y torcidos, mal repartidos
    for q in L: q["R0"] = max(9, math.hypot(q["x"] - D[0], q["z"] - D[2])); q["a"] = math.atan2(q["z"] - D[2], q["x"] - D[0]); q["or"] = q["R0"] * r.uniform(.72, 1.28)
    L.sort(key=lambda q: q["or"]); Rm = max(q["R0"] for q in L)
    for j, q in enumerate(sorted(L, key=lambda q: q["R0"])): q["u"] = (.6 * j / 298 + .4 * q["R0"] / Rm)
    for q, m in zip(L, sorted(CAM_a2, key=lambda m: m["u"])):
        d = lambda s: (s[0] + s[1] * math.sin(q["R0"] * .045 + s[2]) - q["a"] + pi) % (2 * pi) - pi
        s = min(SEN, key=lambda s: abs(d(s))); q.update(t0=enc(m), m=m, s=s, send=q["g"]["send"] and abs(d(s)) < .95, lat=max(-8, min(8, r.gauss(0, 3.3))), fl=r.uniform(.05, .11), f=r.uniform(0, 6.3), tam=r.choice((.72, .85, .95, 1, 1.1, 1.3)), bri=r.uniform(.55, 1.15), am=q["g"]["am"] + r.uniform(-.05, .05), cae=(r.uniform(.25, .75), r.uniform(.10, .20)) if r.random() < .22 else None, paso=r.uniform(22, 34))
        q["sale"] = q["t0"] + r.uniform(.03, .16) + (r.uniform(.05, .22) if r.random() < .2 else 0); u = q["u"] ** .8; q["ll"] = max(q["sale"] + .30, min(lle[1], lle[0] + (lle[1] - lle[0]) * (u + q["g"]["pr"] + r.uniform(-.13, .13)) + (.05 if q["cae"] else 0)))
    return L
def va_c(q, t):      # por dónde va corriendo el hombre q → x, z, ya ha llegado 0..1
    u = lin(q["sale"], q["ll"], t)
    if q["cae"]: a, d = q["cae"]; d = d / (q["ll"] - q["sale"]); u = lin(0, 1 - d, u) if d > .6 else (u if u < a * (1 - d) else max(a * (1 - d), u - d)) / (1 - d)      # tropieza, se para un instante y sigue
    p = u * u / .36 * .2 if u < .36 else .2 + (u - .36) * .8 / .64 if u < .999 else 1; p = lerp(u, p, .45); R = q["R0"] * (1 - p); k = R / q["R0"]; s = q["s"]; an = q["g"]["an"]; w = ss(13, 2.5, R)
    b = q["a"] + q["am"] * math.sin(pi * min(1, 1.15 * (1 - k))) * 2.2 + .05 * (math.sin(R * q["fl"] * 1.7 + q["f"]) - math.sin(q["R0"] * q["fl"] * 1.7 + q["f"])); la = 0
    if q["send"]: c = s[0] + s[1] * math.sin(R * .045 + s[2]); h = ss(1, an, k); b += ((c - b + pi) % (2 * pi) - pi) * h; la = h * (q["lat"] * lerp(.6, 1.5, lin(10, 90, R)) + 1.1 * math.sin(R * q["fl"] * 2.2 + q["f"]))
    al, ro = q["m"]["q"]; al_ = (1 + .22 * math.sin(3 * al + 1) * w) * 8.5 * ro; mo = 1 - .6 * w
    x = R * math.cos(b) - la * math.sin(b) * (1 - w) + al_ * math.cos(al) * w + .35 * mo * math.sin(t * 9 + q["f"] * 3); z = R * math.sin(b) + la * math.cos(b) * (1 - w) + al_ * math.sin(al) * w + .55 * mo * abs(math.sin(t * q["paso"] * .5 + q["f"]))
    return x + DI_a2[0], z + DI_a2[2], w
def tapa_c(x, z): n = math.sin(x * .36 + 1.4 * math.sin(z * .19)) + math.sin(z * .43 + 1.8 * math.sin(x * .15 + 1)); return ss(-1.05, -.25, n)      # entre las copas: 1 se ve, 0 tapado
def luces_c(L, C, t, hp, np, man, cer=1, jun=.95):      # los faroles de toda la gente en el instante t; hp, np = halo y núcleo en píxeles a la distancia de la puerta; man = mancha en las copas
    F = []; dd = math.dist(C[:3], DI_a2)
    for i, q in enumerate(L):
        y = t - q["t0"]
        if y <= 0: continue
        x, z, w = va_c(q, t); en = ss(0, .06, y); gp = math.exp(-10 * y); e = max(.5, min(1.75, (dd / math.dist(C[:3], (x, 0, z))) ** 1.5)); e = lerp(1, e, 1 - w); ta = lerp(.10 + .90 * tapa_c(x, z), 1, max(w, math.exp(-7 * y), q.get("solo", 0)))
        f = en * ta * (.90 + .13 * math.sin(t * 11 + q["f"] * 5) + .07 * math.sin(t * 23 + i) + .9 * gp) * lerp(q["bri"], jun, w); k = e * lerp(q["tam"], 1, w)
        F.append([round(x, 2), round(z, 2), round(min(1.6, f), 3), round(lerp(7.5, 4.5, w), 1), round(hp * k * (1 + .8 * gp), 1), round(np * k * (1 + .4 * gp), 1), round(en * (.55 + .45 * ta) * man(w), 3)])
    return F
HOM_c = []
def faroles_c(t, s):
    if CAM[1] > 14: k = ss(16, 40, CAM[1]); amb(s, matas=(s.ex.get("matas") or []) + [q[:3] + [round(q[3] * k, 2)] + q[4:] for q in MA_c])
    if not T_L1_c - .02 < t < T_ABJ_c + .5 or CAM[1] < 6: return
    if not HOM_c:
        HOM_c.extend(gente_c(c2_c(T_W_c + .1), lambda q: T_W_c + .40 * (.88 * q["u"] + .12 * q["e"]), (T_W_c + .75, T_CON_c - .05), 6))
        for b, X, Y in ((T_L1_c, 300, 1110), (T_L2_c, 640, 1640)): q = min(HOM_c, key=lambda q: math.dist(pr(c2_c(T_W_c), (q["x"], 0, q["z"]))[:2], (X, Y)) + 9999 * (q["t0"] < T_W_c)); q.update(t0=b, sale=T_W_c + .2, tam=1.15, bri=1.15, solo=1)      # los dos primeros, solos
    t = par_c(t); cer = ss(150, 50, CAM[1]); vis = ss(8, 24, CAM[1]); suel = .8 * lin(8, 34, CAM[1]) + .2 * ss(14, 30, CAM[1]); ap = ss(NOH_c - .1, T_CON_c - .05, t); solo = 1 - ss(T_W_c, T_W_c + .2, t)
    F = luces_c(HOM_c, CAM, t, lerp(38, 84, cer), lerp(13, 24, cer), lambda w: lerp(lerp(.60, .24, cer), .07, w) * suel)
    for q in F: q[2] = round(q[2] * vis * (1 + .5 * solo), 3); q[4] = round(q[4] * (1 + .8 * solo), 1); q[5] = round(q[5] * (1 + .5 * solo), 1)
    F.append([DI_a2[0], DI_a2[2], 0, round(lerp(16, 26, ap), 1), 1, 1, round((.08 * ss(T_W_c + .3, CAE_c, t) + .20 * ap) * suel, 3)]); gr = ss(T_BOM_c - .3, T_CON_c - .05, t) * vis
    if gr > 0: F += [[DI_a2[0], DI_a2[2], round(.24 * gr, 3), 1, round(lerp(260, 1250, gr)), 1, 0], [DI_a2[0], DI_a2[2], round(.12 * gr, 3), 1, round(lerp(140, 700, gr)), 1, 0]]      # el resplandor crece en las copas según llegan
    amb(s, faroles=F, farolesO=dict(sube=round(lerp(.15, .25, cer), 3)))
def bomba_c(t, s):
    t0 = T_BOM_c
    if not t0 <= t < T_BUM: return
    tq = t; t = par_c(t); t2 = T_BOM_c + .80; caida = lambda t: lerp(HB_c(T_ABJ_c), 1.5, lin(T_ABJ_c, T_BUM, t) ** 1.25)
    if t < t2:      # entra por arriba, enorme, rozando la cámara, y la cámara se va detrás
        q = pr(c3_c(t2), [0, HB_c(t2), -5]); x, y, z = kl(t, [(t0, [1420, -1300, 1.25]), (t0 + .08, [1080, -160, 1.5]), (t0 + .18, [860, 420, 2.1]), (t0 + .32, [740, 430, 3.2]), (t2, list(q[:3]))]); p = un(CAM, x, y, z); rx = kl(t, [(t0, 2.5), (t0 + .4, 1.95), (t2, pi / 2)])
    elif tq < T_ABJ_c: p = [0, HB_c(t), -5]; rx = pi / 2
    else: u = lin(T_ABJ_c, T_BUM, t); p = [0, caida(t), -5 + 1.1 * ss(.2, .9, u)]; rx = pi / 2
    amb(s, bomba=dict(p=r3(p), r=[round(rx + .03 * math.sin(t * 9), 4), 0, round(.5 + 9 * (t - t0), 4)], mundo=1))
    if CAM[1] > 20: s.ex["focos"] += [[[p[0] + .9, p[1] + 2.2, p[2] + 1.6], '#9cc4ff', 13, 6], [[p[0] - 1.3, p[1] + .6, p[2] + 1.0], '#7fa8ff', 8, 5], [[p[0] - .5, p[1] - 2.3, p[2] + 1.0], '#ffb050', round(15 * ss(CAE_c, NOH_c, t), 2), 6]]
    elif t > T_POR_c: s.ex["focos"] += [[[p[0] + .8, p[1], p[2] + 1.4], '#9cc4ff', 9, 5]]
# ================= LA PUERTA, EL SILENCIO Y EL ¡BUM! =================
APR_c = [("ge", -.34, -6.52, "k_susto"), ("ay", .50, -6.54, "k_deadpan"), ("s02", -.98, -6.75, "k_panico"), ("s05", .10, -6.95, "k_susto"), ("s16", 1.0, -6.80, "k_miedo"), ("s09", -.54, -7.22, "k_panico"), ("s12", .58, -7.25, "k_susto")]
def embudo_c(t, s):      # dentro ya no cabe nadie más: caras apretadas mirando arriba; entra el último… y portazo
    if not T_ABJ_c + .08 < t < T_POR_c + .02 or CAM[1] > 40: return
    emp = T_ULT_c + .10; fue = 1.35 * (1 - ss(T_ABJ_c + .14, T_ABJ_c + .28, t))      # mientras baja la cámara aún están entrando: se les ve en el umbral, no un búnker vacío
    for i, (w, x, z, c) in enumerate(APR_c):
        y = .10 + (0, 0, .14, .22, .14, .42, .42)[i]; k = math.sin(t * 22 + i * 1.7); em = .07 * golpe(t, emp, 6, 22) * (1 if x > .2 else -1) if t >= emp else 0; f = [x + .012 * k + em, y, z + fue]; es = w == "ay"
        FL = manoP_c(f, -.50, 1.34 + .02 * k, .05) if w == "ge" else manoP_c(f, .04, 1.12 + .02 * k, .05)
        if w in ("ge", "s16"): farol_c(s, "q" + w, FL, 1.15, 10 * math.sin(t * 15 + i)); s.ex["focos"].append([[FL[0], FL[1], FL[2] + .3], '#ffb658', 5, 5])
        pj(s, w, w + "q", f, dict(rap=1.5, c=[(0, c)] + ([] if es else [(emp, ("k_esfuerzo", "k_susto", "k_panico")[i % 3])]), L=[(0, anca(FL) if w == "ge" else (-.20, 1.02) if es else (-.34, 1.34 + .1 * k))], R=[(0, anca(FL) if w == "s16" else (.12 + .04 * k, 1.05) if es else (.34, 1.30 - .1 * k))], le=[(0, 2 * k)], ti=[(0, (-5, 3, 7, -7, 6, 6, -8)[i]), (emp, (4, -4, -6, 6, 9, -7, 7)[i])], lk=[(0, (-.1, -.75) if es else (-.12 * (x > 0) + .06, .95))], imp=[(emp, -.10)]), noContacto=1, zBias=.05, n2=dict(ex=OJ) if w[0] == "s" else None, oL=O("libreta", .95, -6) if es else NO_c, oR=NO_c)
    # el último: llega de espaldas, a la carrera, con el osito… que se le cae en el umbral
    if t > T_ULT_c - .36:
        q, lg, ww, k = va("s08", t, [(T_ULT_c - .36, 1.5, -3.5), (T_ULT_c + .10, .12, -6.36)], 250, 170); pj(s, "s08", "s08q", [q[0], .05 * k + .1 * ss(-5, -5.6, q[1]), q[1]], dict(rap=1.6, c=[(0, "k_panico")], L=[(0, anca(osoM_c(t)) if t < T_SUE_c else (-.24, .90))], R=[(0, (.24, .90))], le=[(0, -8), (T_ULT_c + .1, 0)], ti=[(0, 5)]), legs=lg, nuca=1, zBias=.05, oL=NO_c, oR=NO_c)
T_SUE_c = T_ULT_c - .08      # se le escapa el osito
def osoM_c(t): q = va("s08", t, [(T_ULT_c - .36, 1.5, -3.5), (T_ULT_c + .10, .12, -6.36)], 250, 170)[0]; return manoP_c([q[0], .1 * ss(-5, -5.6, q[1]), q[1]], -.44, .84 + .03 * math.sin(t * 20))      # el osito, en la mano del último
def osito_c(t, s):      # el osito se queda fuera, solo, debajo de la bomba; luego vuela y acaba el último encima del montón
    t0 = T_SUE_c; baja = lambda p: [p[0], p[1] - .30, p[2] + .06]
    if T_ULT_c - .34 < t < t0: suelto(s, "osi_c", "oso", baja(osoM_c(t)), 12 * math.sin(t * 22), 1.2, plano=1, zBias=1)
    if t0 <= t < T_BUM: u = t - t0; suelto(s, "osi_c", "oso", arco(t, t0, t0 + .22, baja(osoM_c(t0)), [.26, .52, -4.72], .12), -28 * hop(u / .22) * (u < .22) + 6 * eo(u / .26) + 10 * golpe(t, t0 + .24, 8, 20) * (u > .24), 1.2, plano=1, zBias=1)
    t1 = PUE_c + .06; A, B = [1.1, 5.6, -4.0], [.62, 2.06, -3.55]
    if t >= t1: y = t - t1; d = .26; p = arco(t, t1, t1 + d, A, B, .3) if y < d else [B[0], B[1] + .16 * hop((y - d) / .16) * (y < d + .16), B[2]]; suelto(s, "osf_c", "oso", p, 380 * (1 - lin(0, d, y)) + 12 + (10 * golpe(t, t1 + d, 7, 20) if y > d else 0), 1.0, plano=1, zBias=1.2)
r4_c = random.Random(11); O4_c = [0, .7, -4.2]
RO_c = [(r4_c.choice(['terron', 'terronC']), un(CM4_c, 540 + 560 * math.cos(a) * m, 1190 - 1000 * abs(math.sin(a)) * m, r4_c.uniform(6, 10)), r4_c.uniform(.6, 1.9), [r4_c.random() * 6 for _ in range(4)]) for a, m in [(r4_c.random() * 6.28, r4_c.uniform(.40, 1.05)) for _ in range(90)]]
HO_c = [(un(CM4_c, 540 + 520 * math.cos(a) * m, 1100 - 950 * abs(math.sin(a)) * m, r4_c.uniform(5, 9)), r4_c.uniform(.45, .85), [r4_c.random() * 6 for _ in range(3)], r4_c.choice([2, 2, 3])) for a, m in [(r4_c.random() * 6.28, r4_c.uniform(.55, 1.05)) for _ in range(20)]]
F4_c = [suelo(CM4_c, 265, 1700), suelo(CM4_c, 860, 1560)]
def vuelo_c(y, q, g, piso=.05):      # sale como una bala, se frena en el aire y cae: a las .30 s está donde en el boceto → sitio y cuánto lleva en el suelo
    P = lambda y: [O4_c[i] + (q[i] - O4_c[i]) * (1 - math.exp(-4.5 * y)) / (1 - math.exp(-1.35)) - (g / 2 * max(0, y - .12) ** 2 if i == 1 else 0) for i in range(3)]; p = P(y)
    if p[1] >= piso: return p, 0
    a, b = .1, y
    for _ in range(9):
        m = (a + b) / 2
        if P(m)[1] > piso: a = m
        else: b = m
    p = P(b); return [p[0], piso, p[2]], y - b
def acam_c(y, d, X, Y):      # sale de la puerta y pasa rozando la cámara a los d segundos por el borde (X, Y) del cuadro
    u = y / d
    if not 0 < u < 1.25: return None
    v = .25 * u + .75 * u * u; A = [O4_c[0], 1.2, O4_c[2]]; q = pr(CAM, A); z = lerp(q[2], .55, v)
    if z < .42: return None
    return un(CAM, lerp(q[0], 540 + (X - 540) * (.55 / max(z, .55)) ** .35, min(1, 1.6 * u)), lerp(q[1], 960 + (Y - 960) * (.55 / max(z, .55)) ** .35, min(1, 1.6 * u)) - 160 * hop(min(1, u)), z)
VC_c = [(.34, -260, 300), (.40, 1380, 200), (.46, 240, -260), (.52, 1420, 820), (.58, -300, 900), (.64, 980, -300), (.72, 1330, 420), (.80, -240, 560), (.50, 1000, 1900), (.44, 60, 1950), (.90, 1200, 60), (.98, -120, 160)]
def bum_c(t, s):
    if t > T_ABJ_c + .1: y0 = t - T_BUM; k = ss(.05, .32, y0); pa = 1 if t < JUS_c else .25 + .75 * (math.sin(t * 31) * math.sin(t * 47 + 1) > -.25); amb(s, faroles3=[dict(p=[round(F4_c[0][0], 3), round(.09 * k + .5 * hop(lin(.03, .34, y0)) * (y0 > 0), 3), round(F4_c[0][2], 3)], r=[0, .5, round(1.45 * k + (.2 * golpe(t, T_BUM + .32, 6, 20) if y0 > .32 else 0), 3)], s=1.2), dict(p=[round(F4_c[1][0], 3), round(.25 * hop(lin(.05, .28, y0)) * (y0 > 0), 3), round(F4_c[1][2], 3)], r=[0, .2, round(.05 + (.35 * golpe(t, T_BUM + .05, 4, 16)), 3)], s=1.2)])
    if t < T_BUM: return
    y = t - T_BUM; u = kl(y, [(0, .15), (.07, .36), (.32, .58), (.9, .84), (2.4, 1)]); a = kl(y, [(0, 1), (.95, 1), (1.35, .72), (1.75, .26), (2.1, .0), (9, 0)]); af = kl(y, [(0, 1), (.42, 1), (.80, .55), (1.15, .0), (9, 0)]); ab = kl(y, [(.60, 0), (1.0, .25), (1.5, .9), (2.1, 1.6), (9, 1.6)])
    i0 = math.ceil(T_BUM * FPS - 1e-6); fl = [.96, .78, .42, .18, .07][s.i - i0] if 0 <= s.i - i0 < 5 else 0      # fogonazo: cinco fotogramas
    if fl: s.ch.append(dict(who="ob", id="o_fog_c", ob2=dict(k="velo111", a=fl, c="#fff4d2"), foot=r3(un(CAM, 540, 960, .6)), H=1.46, rot=0, zBias=99, noContacto=1, sinSil=1, somP=0, noCast=True, plano=1, sinLuz=1))
    if a > .01: amb(s, boom=dict(p=[0, round(.1 + 1.2 * ss(.4, 2.0, y), 3), -3.2], u=round(u, 4), luz=round(kl(y, [(0, 1.5), (.10, .75), (.20, .50), (.30, .62), (.45, .40), (1.0, .20), (1.6, 0)]), 3), a=round(a, 3), af=round(af, 3), at=round(1 - .8 * ss(.5, 1.1, y), 3), abre=round(ab, 3)))
    amb(s, tapada=1 if y > .12 else 0); sacude(s, T_BUM, 50, 64, .9)
    if y < .60:      # la onda de luz, que corre por el suelo y las hojas
        R = 3 + 21 * eo(y / .6, 2); amb(s, faroles=[[round(R * math.cos(b), 2), round(-4 + R * math.sin(b), 2), 0, 3.4, 1, 1, round(.55 * (1 - y / .6), 3)] for j in range(44) for b in [j / 44 * 2 * pi]], farolesO=dict(sube=.1))
    for j in range(16):      # y la de polvo, a ras de suelo
        v = y - .04
        if 0 < v < .8: b = pi * (j + .5) / 16; R = 2 + 7.5 * eo(v / .8, 2); s.ob.append(dict(k="polvo", p=r3([R * math.cos(b), .35 + .3 * v, -4 + R * math.sin(b)]), s=round(1.3 + 2.2 * v, 2), o=round(.42 * (1 - v / .8), 2), c="#e8b070" if j % 2 else "#c98a58"))
    s.ex["focos"].append([[0, 2.9, -1.8], '#ffb468', round(13 * ss(.7, 1.3, y), 2), 9])      # para que la puerta tapada se vea bien
    for j, (k, q, e, r) in enumerate(RO_c):
        p, z = vuelo_c(y, q, 10); w = y - z
        if (z > 1.0 and j % 3) or math.dist(p, CAM[:3]) < 2.2: continue
        s.ob.append(dict(k=k, p=r3([p[0], p[1] + .03, p[2]]), s=round(e * (.5 + .5 * ss(0, .12, y)), 2), r=[round(r[0] + w * (4 + r[2]), 2), round(r[1] + w * 5, 2), 0]))
    M = [r3(p) + [round(e, 2), round(r[0] + 2.2 * min(y, 2 - z), 2), round(r[1] + 3 * min(y, 2), 2), round(r[2] + 1.6 * min(y, 2), 2), k] for q, e, r, k in HO_c for p, z in [vuelo_c(y, q, 3.2)] if math.dist(p, CAM[:3]) > 1.6]
    for j, (d, X, Y) in enumerate(VC_c):      # cosas que vienen HACIA la cámara
        for n in range(2):
            p = acam_c(y - .07 * n - .02, d + .12 * n, X + (260 if X < 540 else -260) * n * .6, Y + 170 * n)
            if not p: continue
            if (j + n) % 2: M.append(r3(p) + [round(.34 + .16 * H(j, 5), 2), round(y * 7 + j, 2), round(y * 5 + j * 2, 2), round(y * 6, 2), 3 if j % 3 else 2])
            else: s.ob.append(dict(k="terron" if j % 4 else "terronC", p=r3(p), s=round(.8 + .7 * H(j, 6), 2), r=[round(y * 8 + j, 2), round(y * 6, 2), 0]))
    # telón de hojas que se va
    amb(s, matas=M[:80])
    for j, (k, d, X, Y, e, gi) in enumerate([('almohada', .62, -160, 560, .8, 260), ('oso', .74, 1120, 380, .85, -420), ('reloj', .86, 330, -120, .8, 500), ('botella', .48, 1240, 1240, .9, 620), ('coco', .60, 1330, 760, .55, 380), ('cepillo', .95, 900, 120, .8, -560)]):
        p = acam_c(y - .03, d, X, Y)
        if p: suelto(s, k + "b_c", k, p, j * 50 + gi * y, e, plano=1, zBias=3)
    # «justo en la puerta»: la última piedra rueda por el montón, el volante asoma y se menea… y no abre
    for k, tk, x0, e in (("terronC", JUS_c + .08, -.35, 3.0), ("terron", JUS_c + .34, .75, 2.2)):
        v = t - tk
        if v > 0: h = lin(0, .28, v); w = ss(.28, .95, v); s.ob.append(dict(k=k, p=r3([x0 + (.5 if x0 > 0 else -.55) * w, 5.5 - 3.3 * h * h - 1.75 * w + .22 * hop(lin(.28, .5, v)), -4.9 + 1.9 * w]), s=e, r=[round(6 * w + 2 * h, 2), round(3 * w, 2), 0]))
    if y > .98:      # un farol que cae del cielo, se queda a medio enterrar y aún parpadea
        on = (math.sin(t * 23) + math.sin(t * 37 + 1) > -.35) if t > JUS_c else True; q = [-.30, 1.66 + 2.4 * (1 - lin(.98, 1.24, y) ** 2), -2.95]; suelto(s, "fz_c", "farolL" if on else "farol", q, 58 - 300 * (1 - lin(.98, 1.24, y)) + 6 * golpe(t, PUE_c + .32, 6, 18) * (t > PUE_c + .32), 1.15, plano=1, zBias=.5, **(dict(sinLuz=1) if on else {})); on and s.ex["focos"].append([[q[0], q[1] + .1, q[2] + .5], '#ffae50', 8, 4])
    polvo(s, JUS_c + .36, [-.3, 2.0, -4.6], .5, 7, 3, .7, "#b98a5c", .6); polvo(s, PUE_c + .32, [.62, 2.1, -3.5], .36, 7, 4, .5, "#c99a68", .6)
    if y > .4:
        g = 0
        for a, b in ((JUS_c + .28, .9), (JUS_c + .50, -1.1), (PUE_c - .02, 1.3), (PUE_c + .16, -1.3), (PUE_c + .34, .7)): g += b * hop((t - a) / .17) * (1 if 0 < t - a < .17 else 0)
        s.ex["pos"] = dict(volante=[round(-1.62 + .02 * math.sin(t * 60) * (abs(g) > .05), 3), 2.14, 2.02]); s.ex["rot"] = dict(volante=[-.55, 0, round(g, 3)])
TAP3_c = 12      # desde este fotograma (1118) sigue la dibujada, ya lejos; con 12, toda la caída es de cristal
def tapon3_c(t, s):      # la botella de CRISTAL de la lluvia pasa rozando la cámara: la etiqueta llena el cuadro justo en el cambio y nos tiramos detrás de ella
    f = t * FPS - math.ceil(T_4 * FPS - 1e-6) - 1      # 0 = el primero que ya no es el avión (1113)
    if f > 1: f = 1 + (f - 1) * .62      # la caída dura más
    if not -4.5 < f < TAP3_c - .5: return
    e = 2.4; k = 960 / math.tan(rad(CAM[6]) / 2); q = kl(f, [(-5, 2500), (-1, 2800), (0, 2800), (1, 1500), (2, 800), (3, 430), (4, 235), (5, 147), (8, 54), (11, 10)]); X = kl(f, [(-5, 620), (0, 540), (11, 560)]); Y = kl(f, [(-5, -3300), (-4, -2400), (-3, -1520), (-2, -560), (-1, 700), (0, 1130), (1, 1330), (2, 1190), (3, 1050), (4, 990), (5, 980), (11, 1010)])
    a = rad(kl(f, [(-5, -3), (-1, 0), (0, 5.5), (1, 31.5), (11, 291.5)])); g = rad(kl(f, [(-5, -34), (0, -4), (5, 50), (11, 150)])); z = .125 * e * k / q + .0606 * e; _, F_, r, u = ejes(CAM)[:4]
    A = [r[i] * math.sin(a) + u[i] * math.cos(a) for i in range(3)]; P = [r[i] * math.cos(a) - u[i] * math.sin(a) for i in range(3)]; Zl = [-F_[i] * math.cos(g) + P[i] * math.sin(g) for i in range(3)]; Xl = [A[1] * Zl[2] - A[2] * Zl[1], A[2] * Zl[0] - A[0] * Zl[2], A[0] * Zl[1] - A[1] * Zl[0]]      # eje de la botella, de lado, y hacia dónde mira la etiqueta
    c = un(CAM, 540 + (X - 540) * (z - .0606 * e) / z, 960 + (Y - 960) * (z - .0606 * e) / z, z); amb(s, botellas=(s.ex.get("botellas") or []) + [[round(v, 4) for v in [c[i] + .092 * e * A[i] for i in range(3)] + [math.atan2(-Zl[1], Zl[2]), math.asin(max(-1, min(1, Zl[0]))), math.atan2(-A[0], Xl[0])]] + [e]])
    if t < T_4 + 1.5 / FPS:      # los del avión: detrás de la etiqueta no asoma nada; por el culo de cristal, sí se les ve
        Yb = Y + .5 * q; R = 8000; o = un(CAM, 540, Yb + R, 3); lo, hi = 0, 60
        for _ in range(30): m = (lo + hi) / 2; A_, B_ = pr(CAM, o), pr(CAM, [o[0], o[1] + m, o[2]]); lo, hi = (m, hi) if math.hypot(A_[0] - B_[0], A_[1] - B_[1]) < R else (lo, m)
        for h in s.ch: h["libre"] = [v for v in h.get("libre") or [] if pr(CAM, v)[1] > Yb] + ([[round(v, 4) for v in o + [lo]]] if Yb < 1900 else [])
def tapon_c(t, s):      # de un tirón del avión a la selva: una botella cae pegada a la cámara, tapa TODO el cuadro en el cambio y la cámara se tira detrás de ella
    f = t * FPS - math.ceil(T_4 * FPS - 1e-6)      # 0 = primer fotograma del tramo 4
    if not TAP3_c + .5 < f < 12: return      # hasta ahí va la de cristal (tapon3_c)
    k = 960 / math.tan(rad(CAM[6]) / 2); u = kl(f, [(-4, 12), (1.01, 12), (2, 7.6), (3, 4.2), (4, 2.5), (6, 1.15), (9, .42), (12, .08)]); X = kl(f, [(-3, 620), (0, 540), (2, 540), (12, 560)]); Y = kl(f, [(-3, -1650), (-2, -900), (-1, 250), (0, 760), (1, 960), (2, 1000), (4, 980), (12, 1010)]); d = .46 * 12 / max(.3, u) if f > 1 else .46
    a = 4 + 1.5 * f if f < 1 else 5.5 + 26 * (f - 1); q = [X + 39 * u * math.sin(rad(a)), Y - 39 * u * math.cos(rad(a))]; suelto(s, "tap_c", "botellaT", un(CAM, q[0], q[1], d), a, u * 1700 * d / (1.46 * k), plano=1, zBias=60, sinLuz=1)
FA3 += [lambda t, s: tapon3_c(t, s) if t < T_4 - 1e-6 else None]
FC4 += [tapon_c, avionA_c, amb_c, golpazos_c, palmeras_c, colas_c, botella_c, bomba_c, chispa_c, faroles_c, embudo_c, osito_c, bum_c, tapon3_c]
# ================= TRAMO 6 · DENTRO DEL BÚNKER =================
DEN_c, GE6_c, PRE_c, CUA_c, VEN_c, SAC_c, F14_c = ini(14), tw(14, "general"), tw(14, "pregunta"), tw(14, "cuándo"), tw(14, "vendrán"), tw(14, "sacarlos"), ult(14)
MI_c, MIG_c, AQ_c, ENC_c, NAD_c, F15_c = ini(15), tw(15, "general"), tw(15, "aquí"), tw(15, "encuentra"), tw(15, "nadie"), ult(15)
LU1_c, LU2_c, LU3_c = fot(DEN_c + .12), fot(DEN_c + .60), fot(GE6_c + .16)      # se encienden los tres faroles
T_APA_c = fot(F15_c + .20)      # y se apaga
C7_c = V8((.05, 2.50, 3.9), (.05, 1.50, -3), 54)
c7_c = kc((T_C2, V8((-.16, 2.20, 2.72), (-.06, 1.05, -3), 50)), (GE6_c + .12, V8((-.18, 2.24, 2.78), (-.08, 1.07, -3), 50)), (PRE_c + .1, V8((-.02, 2.46, 3.52), (.0, 1.40, -3), 53)), (VEN_c, V8((-.16, 2.42, 3.28), (-.08, 1.42, -3), 52)), (F14_c, V8((-.10, 2.38, 3.10), (-.03, 1.34, -3), 52)), (MI_c + .05, V8((-.02, 2.36, 3.16), (.10, 1.34, -3), 52)), (MIG_c + .45, V8((.44, 2.26, 3.20), (.42, 1.10, -3), 52)), (ENC_c + .02, V8((.40, 2.22, 3.16), (.38, .90, -3), 52)), (ENC_c + .30, V8((.38, 2.22, 3.20), (.36, .90, -3), 52)), (NAD_c - .02, V8((.06, 2.26, 3.66), (.05, 1.15, -3), 54)), (T_APA_c, V8((.05, 2.24, 3.56), (.04, 1.14, -3), 54)), (TOT, V8((.05, 2.28, 3.68), (.04, 1.16, -3), 54)))      # se va con el ayudante, que es quien remata; y en «nadie» se abre: él delante, el general detrás
PLC6 += [(T_C2, 0, c7_c, {})]
FILAS_c = [('s03', 540, 4.25, 0, 'k_triste'), ('s06', 84, 4.95, .46, 'k_preocupado'), ('s09', 318, 4.9, .48, 'k_aburrido'), ('s12', 548, 4.95, .46, 'k_miedo'), ('s02', 778, 4.9, .48, 'k_aburrido'), ('s07', 1000, 4.95, .46, 'k_triste'), ('s01', 196, 5.55, .90, 'k_aburrido'), ('s08', 428, 5.55, .93, 'k_triste'), ('s05', 656, 5.55, .90, 'k_preocupado'), ('s11', 890, 5.55, .93, 'k_aburrido'), ('s10', 312, 6.1, 1.30, 'k_triste'), ('s14', 546, 6.1, 1.32, 'k_aburrido'), ('s16', 776, 6.1, 1.30, 'k_miedo'), ('s04', 1078, 4.3, 0, 'k_aburrido'), ('s13', 1215, 4.85, .44, 'k_preocupado'), ('s17', 1112, 5.5, .90, 'k_triste'), ('s15', 996, 6.1, 1.31, 'k_aburrido')]
CAS_c = .47      # del ojo del general a lo alto del salacot
TEM_c = [fot(CUA_c + .05), fot(NAD_c - .07)]      # cae polvo del techo
def ojos_c(s, id, who, f, dx, lk, p, e=1, t=1, sep=100):      # los ojos blancos en la oscuridad, justo donde estaba la cara
    x, y, z, k = pr(CAM, [f[0] + dx, f[1] + alto_c(who), f[2]]); m = .8 / z; suelto(s, "oj_" + id, "ojos", un(CAM, x, y, .8), 0, m * e, o=dict(x=round(lk[0], 2), y=round(lk[1], 2), p=round(p, 2), t=t, e=sep), plano=1, zBias=99, sinLuz=1)
def parp_c(t, i, a):      # párpado: un parpadeo de .13 s a la hora a (+ uno suyo)
    return max([hop((t - h) / .13) for h in a if 0 < t - h < .13] or [0])
def bunker_c(t, s):
    l1, l2, l3 = [back(lin(a, a + .16, t)) if t >= a else 0 for a in (LU1_c, LU2_c, LU3_c)]; fin = 1 - ss(T_APA_c, T_APA_c + .16, t); par = (1 - .6 * ss(T_APA_c - .29, T_APA_c - .15, t) * (1 - ss(T_APA_c - .12, T_APA_c - .01, t))) * fin
    l1, l2, l3 = l1 * par, l2 * par, l3 * par; tot = max(0, .30 * l1 + .28 * l2 + .42 * l3)
    lz = un(C7_c, 540, 1480, 3.3); amb(s, bunker=1, selva=0, base=0, hemiI=round(.02 + 1.0 * tot, 3), solI=.0, entI=round(.01 + .32 * tot, 3), lampB=round(1.15 * max(0, l3), 3), niebla=6, dof=0, focos=[[r3(lz), '#ffc27a', round(5 * max(0, l1), 2), 5], [[0, 2.9, -1.6], '#ffb468', round(7 * max(0, l3), 2), 5]])
    OJOS = []; lad = lambda f, k=1, h=0: [f[0] - k * math.sin(rad(s.ch[-1]["_"]["ti"])) * alto_c(s.ch[-1]["who"]), f[1] + h, f[2]]      # los ojos, donde los deja la inclinación del cuerpo: al encenderse la luz no saltan
    # ---- el general
    fg = pie3(C7_c, 262, 3.62); tem = sum(.02 * golpe(t, a, 5, 40) for a in TEM_c); sub = kl(t, [(PRE_c - .25, 0), (PRE_c + .10, 1), (VEN_c, .8), (SAC_c + .4, .5), (MI_c + .1, 0), (99, 0)])
    PG = manoP_c(fg, .50 + .02 * math.sin(t * 2.3), .80 + .62 * sub + .03 * math.sin(t * 3.1) + tem)
    lkg = [(0, (.4, .1)), (LU2_c, (-.5, .1)), (GE6_c - .1, (.3, .5)), (PRE_c - .1, (.1, .95)), (VEN_c, (-.3, .95)), (SAC_c, (.2, .9)), (F14_c, (0, .8)), (MI_c + .1, (.95, .05)), (ENC_c, (.5, .2)), (NAD_c + .10, (0, .6)), (NAD_c + .26, (0, 0))]
    pj(s, "ge", "ge", fg, dict(rap=1.2, c=[(0, "k_sorpresa"), (GE6_c, "k_preocupado"), (PRE_c + .1, "k_duda"), (CUA_c + .08, "k_susto"), (VEN_c - .02, "k_rabia"), (F14_c + .1, "k_sospecha"), (MIG_c, "k_sorpresa"), (AQ_c + .1, "k_preocupado"), (ENC_c + .05, "k_susto"), (NAD_c + .14, "k_deadpan")], b=[(PRE_c - .05, CUA_c - .06), (CUA_c + .25, F14_c)],
        L=[(0, (-.40, .90)), (LU1_c + .1, (-.50, 1.30)), (GE6_c, (-.52, 1.10)), (PRE_c - .05, (-.34, 1.78)), (CUA_c, (-.46, 1.50)), (VEN_c, (-.38, 2.16)), (VEN_c + .16, (-.46, 1.80)), (SAC_c - .04, (-.38, 2.18)), (SAC_c + .14, (-.46, 1.80)), (SAC_c + .30, (-.38, 2.16)), (F14_c + .02, (-.44, 1.1)), (MIG_c, (-.50, 1.20)), (AQ_c, (-.42, .84)), (ENC_c, (-.50, 1.0)), (NAD_c + .1, (-.40, .78))], R=[(0, anca(PG))],
        le=[(0, 2), (GE6_c, -4), (PRE_c, 5), (VEN_c, -5), (SAC_c, 4), (F14_c + .1, 0), (MIG_c, 7), (AQ_c, 3), (NAD_c + .1, 0)], ti=[(0, -5), (LU2_c, 5), (GE6_c, -6), (PRE_c, -9), (CUA_c, 7), (VEN_c, -7), (SAC_c, 7), (F14_c + .1, -3), (MI_c + .1, 9), (AQ_c, 5), (ENC_c, -5), (NAD_c + .14, 0)], lk=lkg, imp=[(LU1_c, .05), (CUA_c + .05, -.09), (VEN_c, .06), (SAC_c, .05), (MIG_c, -.05), (NAD_c + .06, -.11)]), oL=NO_c, oR=NO_c)
    OJOS.append(("ge", "ge", lad(fg, .70), 0, None))
    # ---- el ayudante: apunta sin parar y ni mira
    fa = pie3(C7_c, 806, 3.58); _q, lgA, _w, kA = va('ay', t, [(MI_c + .10, fa[0], fa[2]), (AQ_c - .05, .47, .80), (AQ_c + .05, .47, .80), (NAD_c, .25, 1.30)], 150, 90); fa = [_q[0], .03 * kA, _q[1]]; es = math.sin(t * 17) if not (F14_c < t < MI_c + .1) else 0
    raya = (.12 + .045 * es, 1.06 + .03 * math.sin(t * 11) + .05 * math.sin(t * 2.1))
    pj(s, "ay", "ay", fa, dict(rap=1.1, c=[(0, "k_deadpan")], b=[(MI_c, MI_c + .6), (AQ_c, F15_c)], L=[(0, (-.20, 1.02)), (MI_c, (-.18, 1.12)), (AQ_c, (-.24, 1.04))], R=[(0, raya), (MIG_c + .12, (.34, 1.26)), (MIG_c + .42, raya), (MIG_c + .62, (.20, 1.34)), (AQ_c - .10, raya), (ENC_c, (.36, 1.20)), (ENC_c + .3, raya), (NAD_c + .22, (.14, 1.12))], le=[(0, 0), (PRE_c, 2), (MI_c, -3), (AQ_c, 3), (NAD_c, -2)], ti=[(0, 4), (GE6_c, 8), (CUA_c, 2), (SAC_c, 8), (MI_c, -4), (AQ_c, 5), (ENC_c, -2), (NAD_c, 5)], lk=[(0, (-.45, -.75)), (CUA_c, (-.15, -.8)), (SAC_c, (-.5, -.75)), (AQ_c, (-.3, -.8)), (NAD_c + .04, (0, -.05)), (NAD_c + .34, (-.55, .05))], imp=[(MI_c, .04), (NAD_c, .04)]), legs=lgA, oL=O("libreta", .95, -6), oR=NO_c)
    OJOS.append(("ay", "ay", lad(fa, .50, -.04) if t < 60 else lad(fa, .45), 0, None))
    # ---- los demás, mejilla con mejilla: respiran, se empujan y miran a quien habla
    for i, (w, x, z, y, c) in enumerate(FILAS_c):
        su, ca = .62 * H(i, 71), .75 * H(i, 72); sus = ("k_miedo", "k_susto", "k_preocupado", "k_sorpresa", "k_esfuerzo")[int(H(i, 73) * 5)]      # cada uno se asusta (y se le pasa) a su hora y a su manera
        f = pie3(C7_c, x, z, y); q = .9 * i; em = .035 * math.sin(t * 1.9 + q) + .05 * sum(golpe(t, a + .05 * (i % 4), 4, 13) for a in (LU1_c + .2, LU3_c, VEN_c, MIG_c + .1, NAD_c)) * (1 if i % 2 else -1); d = round((540 - x) / 700, 2); iz, de = ((262 - x) / 420, -.35), ((806 - x) / 420, -.35); iz, de = [(max(-1, min(1, a)), b) for a, b in (iz, de)]
        pj(s, w, w, [f[0] + em, f[1] + .012 * math.sin(t * 2.6 + q), f[2]], dict(rap=1.2, c=[(0, c), (LU2_c + .05 * (i % 5), "k_sorpresa" if i % 3 == 0 else c), (GE6_c + .1 * (i % 4), c), (TEM_c[0] + .04 + su, sus), (SAC_c + .25 + ca, c), (NAD_c + .10 + .03 * i, ("k_triste", "k_aburrido", "k_preocupado")[i % 3])],
            lk=[(0, (d, 0)), (LU2_c + .03 * i, (-d, .2)), (GE6_c + .05 * (i % 4), iz), (TEM_c[0] + .02 + .8 * su, (.1, .9)), (VEN_c + .12 + .6 * ca, iz), (F14_c - .25 + .55 * H(i, 74), de), (AQ_c + .05 * (i % 3), de), (NAD_c + .12 + .03 * (i % 6), iz)], ti=[(0, 6 - 12 * (i % 2)), (LU2_c + .05 * i, -5 + 10 * (i % 2)), (GE6_c + .07 * i, 5 - 10 * (i % 2)), (CUA_c + .06 * i, -6 + 12 * (i % 2)), (SAC_c + .05 * i, 4 - 8 * (i % 2)), (MI_c + .03 * i, -6 + 12 * (i % 2)), (MIG_c + .36 + .03 * i, 5 - 10 * (i % 2)), (AQ_c - .04 + .03 * i, -5 + 10 * (i % 2)), (ENC_c + .03 * i, 5 - 10 * (i % 2)), (NAD_c + .2, -7 + 14 * (i % 2))], imp=[(LU3_c, .05), (TEM_c[0] + .03 + .8 * su, -.06), (NAD_c + .10, -.05)]),
            zBias=1.6 if z > 4.5 else .6, noContacto=1, n2=dict(ex=OJ), oL=NO_c, oR=NO_c); OJOS.append((w, w, [f[0] + .3 * (lad(f)[0] - f[0]), f[1], f[2]], em, i))
    # el osito, apretado entre dos mejillas
    suelto(s, "osb_c", "oso", un(CAM, *[pr(CAM, pie3(C7_c, 545, 5.45, 2.55))[q] for q in (0, 1)], pr(CAM, pie3(C7_c, 545, 5.45, 2.55))[2]), 8 * math.sin(t * 2.2) + 5, .62, plano=1, zBias=1.0)
    # ---- sombra azulada por capas: cada farol que se enciende destapa una fila más
    for j, (z, lo, l) in enumerate(((5.85, .20, .35 * l2 + .65 * l3), (5.25, .17, .45 * l2 + .55 * l3), (4.6, .12, .06 * l1 + .62 * l2 + .32 * l3), (4.06, .05, .35 * l1 + .65 * l2), (.9, 0, .80 * l1 + .2 * l2))): a = round(max(0, min(1, 1 - (1 - lo) * max(0, l))), 3); k = min(1, max(0, l)); (a > .005) and s.ch.append(dict(who="ob", id="o_velo%d_c" % j, ob2=dict(k="velo111", a=a, c=mez_c("#06040c", "#06040c" if j == 4 else "#3a3c9a", k)), foot=r3(un(CAM, 540, 960, z - (3.9 - CAM[2]) * (j < 4))), H=1.46, rot=0, zBias=99, noContacto=1, sinSil=1, somP=0, noCast=True, plano=1, sinLuz=1))
    if l1 > .02:
        farol_c(s, "g", PG, 1.25, 5 * math.sin(t * 2.6) + 300 * tem); suelto(s, "brg_c", "brillo", [PG[0], PG[1] - .22, PG[2] + .05], 0, .9 * max(.1, l1), o=dict(a=.5), plano=1, zBias=9, sinLuz=1)
    if l3 > .02:
        for j, (x, y, z) in enumerate([(-.97, 3.22, -.9), (1.06, 3.14, -.9)]): suelto(s, "brc%d_c" % j, "brillo", [x, y + .1, z], 0, .95 * max(.1, l3), o=dict(a=.8), plano=1, zBias=9, sinLuz=1)
    # ---- a oscuras solo se ven los OJOS
    if t < LU3_c + .05 or t > T_APA_c - .01:
        for id, w, f, em, i in OJOS:
            n = {"ge": 20, "ay": 21}.get(id, i); ven = l1 if n in (20, 21) else l2 if FILAS_c[n][2] < 5.2 or t < 60 else l3
            if ven > .05 or (n < 20 and FILAS_c[n][2] < 5.2 and l1 > .2 and t < 60): continue
            if w != "ge":      # los que quedan detrás del salacot no asoman por encima
                a, b = pr(CAM, [f[0] + (em or 0), f[1] + alto_c(w), f[2]]), pr(CAM, [fg[0], fg[1] + alto_c("ge"), fg[2]])
                if w != "ay" and abs(a[0] - b[0]) < .42 * b[3] and -.70 * b[3] < a[1] - b[1] < .35 * b[3]: continue
                h = pr(CAM, [fa[0], fa[1] + alto_c("ay"), fa[2]])      # ni por encima del ayudante
                if w != "ay" and abs(a[0] - h[0]) < .40 * h[3] and -.50 * h[3] < a[1] - h[1] < .35 * h[3]: continue
            if t < 60:
                pb = parp_c(t, n, [T_C2 + .10 + .05 * (n * 7 % 6), T_C2 + .45 + .09 * (n * 5 % 7)]); lk = (.5 * math.sin(n * 2.1 + t * 3), .2)
                if w == "ay": lk = (-.45, -.75)
                if w == "ge": lk = (.4, .1); pb = parp_c(t, n, [T_C2 + .03])
            else:      # el final: todos parpadean y al general se le van los ojos hacia el ayudante
                y = t - T_APA_c; pb = parp_c(y, n, [.10 + .045 * (n * 7 % 6), .36 + .04 * (n * 5 % 5)]); lk = (.35 * (1 if n % 2 else -1) * (1 - ss(.2, .3, y)) + max(-1, min(1, (pr(CAM, fa)[0] - pr(CAM, f)[0]) / 500)) * ss(.2, .3, y), 0)
                if w == "ge": pb = parp_c(y, n, [.08]); lk = (ss(.24, .36, y) * 1.0, 0)
                if w == "ay": pb = parp_c(y, n, [.16]); lk = (-.55 * (1 - ss(.20, .30, y)), 0)
            ojos_c(s, id, w, f, em or 0, lk, pb, 1, 1 if w == "ge" else 1, 86 if w == "ge" else 100)
    a = TEM_c[0]      # piedrecitas del techo
    for j in range(16):
        y = t - a - .30 * H(j, 31)
        if 0 < y < .9: s.ob.append(dict(k="terron", p=r3([-1.1 + 2.2 * H(j, 32), 3.75 - 5 * y * y, .2 - 1.8 * H(j, 33)]), s=round(.25 + .35 * H(j, 34), 2), r=[round(y * 9, 2), j, 0]))
    for j in range(5): polvo(s, a + .05 * j, [-.9 + .45 * j, 3.3 - 1.1 * lin(a, a + .9, t), -.4], .34, 4, j, .95, "#c9a070", .5)
    a = TEM_c[1]      # «nadie»: un chorrito de tierra le cae justo encima del salacot y ahí se queda
    if t > a:
        x, y, z, k = pr(CAM, [fg[0], fg[1] + alto_c("ge") + CAS_c, fg[2]]); m = lin(a + .14, a + .46, t)
        suelto(s, "tie_c", "tierra", un(CAM, x, y, z), 2 * golpe(t, a + .46, 6, 16), 1, o=dict(u=round(lin(a, a + .80, t), 3), m=round(m + .10 * golpe(t, a + .46, 8, 22) * (m >= 1), 3)), plano=1, zBias=3)
    if t > TEM_c[0]: sacude(s, TEM_c[0], 7, 12, .5); sacude(s, TEM_c[1], 7, 14, .5)
FC6 += [bunker_c]
# ================= DESPUÉS DE LOS MUELLES (para no mover nada más) =================
if "mueS_c" not in globals(): mueS_c = muelles
def muelles(Fs):      # tercer golpazo, f1171-1178: la cabeza sigue pegada al tronco hasta que el coco le da en el casco y lo despega; en f1179 ya está donde estaba
    F = mueS_c(Fs)
    for n in range(1171, min(1179, len(F))):
        for h in F[n]["chars"]:
            if h.get("id") == "s18": h["foot"] = r3([h["foot"][0] + kl(n, [(1170, 0), (1171, .05), (1173, .09), (1174, .125), (1176, .125), (1178, .115), (1179, 0)])] + list(h["foot"][1:]))
    for n in range(1178, min(1200, len(F))):      # al despegarse, la cara recupera la forma de golpe, con un rebote
        for h in F[n]["chars"]:
            if h.get("id") == "s18" and "apl" in h["n"]: h["n"]["apl"] = [h["n"]["apl"][0], round(kl(n, [(1177, .888), (1178, .8), (1179, .42), (1180, .02), (1181, .16), (1182, .05), (1183, 0), (1200, 0)]), 3)]
    return F
