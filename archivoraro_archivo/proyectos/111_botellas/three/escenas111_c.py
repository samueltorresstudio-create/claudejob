# escenas111_c.py — (lo carga escenas111.py con exec) PARTE C: A OSCURAS. Tramo 4 (frases 9-11, momento especial) y tramo 6 (frases 14-15, búnker). Todo nombre propio acaba en _c.
import copy, random
# ================= MOMENTOS =================
OSC_c, EST_c, CON_c, PAL_c, ASI_c, GEN_c, REP_c, FAR_c = tw(9, "oscuras"), tw(9, "estampan"), tw(9, "contra"), tw(9, "palmeras"), tw(9, "así"), tw(9, "general"), tw(9, "reparte"), tw(9, "faroles")
ESA_c, SIL_c, BOT_c, COR_c, TOD_c, YLO_c, SIG_c, CAE_c, NOH_c, CLI_c, FIN_c = ini(10), tw(10, "silba"), tw(10, "botella"), tw(10, "corren"), tw(10, "todos"), tw(10, "y"), tw(10, "siguiente"), tw(10, "cae"), tw(10, "no"), tw(10, "clinc"), ult(10)
JUS_c, PUE_c = tw(11, "Justo"), tw(11, "puerta")
G1_c, G2_c, G3_c = fot(EST_c + .13), fot(CON_c + .10), fot(PAL_c + .10)      # los tres golpazos
T_LLE_c = T_4 + .60      # la cámara ya está abajo
T_E6_c = fot(ASI_c - .14)      # sale hacia el carro
T_CLA_c = fot(BOT_c + .40)      # la botella toca el suelo
T_ECH_c = fot(COR_c + .02)      # echan a correr
T_SUB_c = fot(COR_c - .04)      # la cámara despega
T_ABJ_c = fot(FIN_c + .02)      # el picado final, en silencio
T_POR_c = T_BUM - .15      # portazo
NO_c = dict(k="nada")
# ================= SITIOS =================
DZ_c = 3.6; C5_c = V8((.05, 1.45, 3.9 + DZ_c), (.05, 1.62, -6 + DZ_c), 52); C6_c = V8((.10, 2.30, 4.9), (.05, .78, -5.1), 50); CM4_c = V8((.1, 1.20, 7.2), (0, 3.15, -6), 58); CM2_c = V8((6, 130, 190), (0, 47, 0), 60)
TA_c = pie3(C5_c, 262, 4.05); TB_c = pie3(C5_c, 1060, 5.9); TC_c = [.42, 0, .55]
def manoP_c(f, dx, dy, z=.08): _, d, r, u = ejes(CAM)[:4]; return [f[i] + r[i] * dx + u[i] * dy - d[i] * z for i in range(3)]
def puerta_c(h): return [0, h, -5]
# ================= CÁMARA DEL TRAMO 4 =================
c5_c = kc((T_4, V8((.02, 1.55, 7.9), (-.05, 1.50, -2.4), 52)), (G1_c, V8((-.02, 1.45, 7.45), (-.10, 1.62, -2.4), 51)), (G2_c, V8((.16, 1.45, 7.15), (.34, 1.60, -2.4), 50)), (G3_c, V8((.14, 1.50, 6.85), (.30, 1.50, -2.4), 50)), (ASI_c + .5, V8((.10, 1.75, 6.5), (.20, 1.30, -2.4), 50)))
c6_c = kc((T_E6_c, V8((.16, 2.20, 5.3), (.02, .95, -5.1), 50)), (REP_c, V8((.10, 2.28, 4.95), (.05, .82, -5.1), 50)), (SIL_c, V8((.06, 2.22, 4.70), (.05, .92, -5.1), 49)), (BOT_c - .12, V8((.10, 2.10, 4.75), (.06, 1.75, -5.1), 52)), (T_CLA_c, V8((.12, 2.14, 4.72), (.05, .75, -5.1), 50)), (T_CLA_c + .9, V8((.14, 2.20, 4.9), (.05, .80, -5.1), 50)))
c2_c = kc((T_SUB_c, V8((5, 120, 176), (0, 44, 0), 60)), (TOD_c + .55, V8((6, 128, 186), (0, 46, 0), 60)), (CAE_c + .9, V8((4, 120, 166), (0, 34, 0), 58)))
HB_c = lambda t: kl(t, [(CAE_c - .5, 62), (CAE_c + .3, 54), (NOH_c + .3, 48), (T_ABJ_c, 42), (T_ABJ_c + .5, 34)])
def c3_c(t): h = HB_c(t); r = kl(t, [(CAE_c, -5), (NOH_c, -1), (T_ABJ_c, 4)]); return V8((.22, h + 4.0, -3.1), (.10, h + 4.0 - math.cos(rad(15)) * 10, -3.1 - math.sin(rad(15)) * 10), 68, r)
c4_c = kc((T_ABJ_c, V8((.1, 1.25, 7.0), (0, 2.5, -6), 56)), (T_BUM - .02, V8((.1, 1.20, 6.8), (0, 2.9, -6), 56)), (T_BUM + .14, V8((.1, 1.25, 7.9), (0, 3.25, -6), 60)), (T_BUM + .7, V8((.1, 1.30, 7.1), (0, 2.9, -6), 57)), (JUS_c + .1, V8((.08, 1.45, 5.0), (0, 2.05, -6), 54)), (PUE_c + .15, V8((.06, 1.55, 3.3), (0, 1.75, -6), 52)), (T_C1, V8((.05, 1.55, 2.7), (0, 1.70, -6), 51)))
PLC4 += [(T_4, 0, lambda t: VISTA_4, {}), (T_4, T_LLE_c - T_4, c5_c, dict(log=1, mira=([0, 0, 1.2], .22, .55), g=(0, .9))), (T_E6_c, .56, c6_c, {}), (T_SUB_c, 1.14, c2_c, dict(log=1, ctr=([.3, 24, 10], [4, 92, 110]))), (CAE_c - .22, .88, c3_c, {}), (T_ABJ_c, .56, c4_c, dict(log=1, mira=([0, 1.2, -5.4], .18, .55)))]
# ================= EL AMBIENTE: todo lo que cambia, sin saltos =================
def amb_c(t, s):
    K = [T_4, T_4 + .5, T_E6_c, T_E6_c + .5, T_SUB_c + .15, T_SUB_c + .95, CAE_c, CAE_c + .6, T_ABJ_c, T_ABJ_c + .45]
    z = lambda *v: round(kl(t, list(zip(K, v))), 4); w = lambda *v: [round(a, 4) for a in kl(t, list(zip(K, v)))]
    A, B, C, D, E = [-.35, .5, -.6], [.42, .62, .40], [-.5, .6, .45], [-.3, .5, -.8], [-.55, .62, -.35]; alto = CAM[1]
    L5, L6, L2, L4 = [.35, .42, -.85, 1.5], [-.45, .48, -.8, 1.4], lunaEn(CM2_c, 330, 118, .62), [.5, .7, -1, .9]
    amb(s, hemiI=z(1.1, 1.7, 1.7, 1, 1, .36, .36, .32, .30, 1), solI=z(1, 2.1, 2.1, 1, 1, .45, .45, .42, .42, 1), entI=z(.8, .9, .9, .55, .55, .30, .30, .6, .6, .55), luzD=w(A, B, B, C, C, D, D, E, E, [-.5, .6, .55]), luna=w([-.3, .25, -.9, 1.2], L5, L5, L6, L6, L2, L2, [-.4, .7, -.6, 1], [-.4, .7, -.6, 1], L4),
        antorchas=round(kl(t, [(T_E6_c, 0), (GEN_c - .05, 0), (GEN_c + .30, 1), (T_SUB_c + .3, 1), (T_SUB_c + .8, 0), (99, 0)]), 3), lampP=round(kl(t, [(T_E6_c, 0), (GEN_c, 0), (GEN_c + .3, 1), (T_SUB_c + .4, 1), (T_SUB_c + .8, 0), (T_ABJ_c, 0), (T_ABJ_c + .3, 1), (T_BUM, 1), (T_BUM + .1, 0)]), 3),
        selva=1, base=1, hide=["hamaca", "palH", "gramo"] + (["interior"] if t < T_E6_c or T_SUB_c + .7 < t < T_ABJ_c + .15 or t > T_BUM else []), puerta=round(kl(t, [(T_ECH_c - .08, 0), (T_ECH_c + .28, 1.75), (T_POR_c - .10, 1.75), (T_POR_c, 0), (99, 0)]), 3))
    if alto > 14: amb(s, **AIRE, dof=0)
    if T_SUB_c < t < T_ABJ_c + .3 and alto > 14: amb(s, niebla=2.6, marI=.5, somR=130 if alto > 90 else 90)
    if t < T_4 + .34: amb(s, avion=dict(p=AV), azul=1)
    if t > T_BUM + .25: amb(s, foco=[14, 70, 3])
    s.ex.setdefault("focos", [])
    if T_4 + .3 < t < T_E6_c + .5: k = 1 - ss(T_E6_c, T_E6_c + .5, t); s.ex["focos"] += [[[-.2, 2.6, 2.4 + DZ_c], '#6f9dff', round(15 * k, 2), 8], [[1.6, 2.2, .2 + DZ_c], '#6f9dff', round(13 * k, 2), 7], [[-.4, .9, 3.0 + DZ_c], '#6f9dff', round(9 * k, 2), 7]]
def avionA_c(t, s):      # los del avión siguen en cuadro un instante, mientras la cámara se deja caer por la compuerta
    if t < T_4 + .14:
        for f in FA3: f(t, s)
# ================= FRASE 9: TRES GOLPAZOS =================
def coco_c(t, t0, p, vx=0, vz=0, s=.9, r=.13):      # un coco cae, bota y se queda
    y = t - t0
    if y < 0: return p + [s]
    h = p[1] - r; tc = math.sqrt(2 * h / 11)
    if y < tc: return [p[0] + vx * y, p[1] - 5.5 * y * y, p[2] + vz * y, s]
    y -= tc; v = 11 * tc * .42; d = 2 * v / 11; x = vx * tc; zz = vz * tc; 
    for k in (1, .45, .2):
        vv, dd = v * k, d * k
        if y < dd: return [p[0] + x + vx * 1.5 * y, r + vv * y - 5.5 * y * y, p[2] + zz + vz * 1.5 * y, s]
        y -= dd; x += vx * 1.5 * dd; zz += vz * 1.5 * dd
    return [p[0] + x, r, p[2] + zz, s]
def dob_c(t, g, a, r=0): return st(t, [(0, r), (g, a), (g + .10, round(a * .5, 2)), (g + .17, round(-a * .4, 2)), (g + .27, round(a * .25, 2)), (g + .37, r)])
TH_c = lambda t: kl(t, [(G3_c - .01, 0), (G3_c + .07, 9), (G3_c + .16, 7), (G3_c + .52, 86), (G3_c + .60, 80), (G3_c + .70, 86), (99, 86)])      # grados que lleva caídos la palmera tronchada
CO_c = [(G1_c + .02, [-.35, 3.3, 3.6], .9, .1), (G1_c + .10, [-1.25, 3.5, 3.5], -.3, .5), (G1_c + .18, [.10, 3.5, 3.2], .6, .5), (G2_c + .02, [1.25, 3.6, 1.9], -.5, .6), (G2_c + .09, [.80, 3.4, 2.2], -.9, .4), (G2_c + .17, [1.7, 3.5, 2.4], .2, .7), (G3_c + .04, [.15, 3.6, 1.1], -.8, .4), (G3_c + .12, [.8, 3.7, 1.0], .5, .8)]
def palmeras_c(t, s):
    if not T_4 + .2 < t < T_SUB_c + .9: return
    th = TH_c(t); w1, w2 = golpe(t, G1_c, 5, 20), golpe(t, G2_c, 5, 20)
    P = [[TA_c[0], TA_c[2], 2, 1.0, .95, round(.03 + .05 * w1, 4), .60, dob_c(t, G1_c, .42)], [TB_c[0], TB_c[2], 0, 2.9, .95, round(-.02 - .05 * w2, 4), .56, dob_c(t, G2_c, .36)], [TC_c[0], TC_c[2], 2, 0, .92, round(-rad(th), 4), .58, 0]]
    amb(s, palB=P, cocos=[[round(q, 3) for q in coco_c(t, a, p, vx, vz)] for a, p, vx, vz in CO_c] if t > G1_c - .1 else [])
    M = []
    for j in range(15):      # hojas que se sueltan y bajan planeando
        g = (G1_c, G2_c, G3_c)[j % 3]; y = t - g - .05 * H(j, 2)
        if 0 < y < 1.9: c = (TA_c, TB_c, TC_c)[j % 3]; a = H(j, 3) * 6; M.append([round(c[0] + (H(j, 4) - .4) * 2.0 * eo(y / 1.2) + .18 * math.sin(y * 5 + j), 3), round(max(.04, 3.3 + .5 * H(j, 5) - 1.75 * y), 3), round(c[2] + .3 + 1.0 * H(j, 6) * eo(y), 3), round(.34 + .14 * H(j, 7), 2), round(.5 * math.sin(y * 6 + j), 3), round(a + y * 2, 3), round(.6 * math.cos(y * 5 + a), 3), 2 if j % 4 else 3])
    amb(s, matas=M)
    if t >= G1_c: sacude(s, G1_c, -16, 8); sacude(s, G2_c, 18, 8); sacude(s, G3_c, 12, 20); sacude(s, G3_c + .52, 4, 26)
    polvo(s, G1_c + .34, [-.2, 0, 3.6], .4, 6, 5, .6, "#8fa2c8", .5); polvo(s, G2_c + .40, [.1, 0, 1.9], .5, 6, 7, .6, "#8fa2c8", .5); polvo(s, G3_c + .52, [1.3, 0, .8], .9, 9, 9, .8, "#9fb0cc", .6)
def choca_c(t, g, a=.55): return round(1 + a * (1 if g <= t < g + .10 else 0) + a * .55 * (golpe(t, g + .10, 7, 24) if t >= g + .10 else 0), 3)      # la cabeza, aplastada contra el tronco
def barbas_c(t, s):      # 1: el de la barba viene por la derecha y se come la palmera de la izquierda
    if not T_4 + .25 < t < T_E6_c + .5: return
    f1 = un(C5_c, 612, 1470, 4.12); a, b = un(C5_c, 92, 900, 3.8), un(C5_c, 150, 1120, 3.8); t0 = G1_c - .14; lg = None; ro = kl(t, [(t0, 0), (G1_c, -19), (G1_c + .05, -23), (G1_c + .12, -14), (G1_c + .38, 84), (G1_c + .48, 77), (G1_c + .60, 85), (9e9, 85)])
    if t < t0: q, lg, w, k = va("s02", t, [(T_4 - .1, 3.6, 3.3), (t0 + .12, .42, 3.42)], 230, 150); f = [q[0], .04 * k, q[1]]
    else: f = kl(t, [(t0, [.62, 0, 3.42]), (G1_c, f1), (G1_c + .11, [f1[0] - .03, f1[1] + .02, f1[2]]), (G1_c + .38, [f1[0] - .46, .24, f1[2] + .1]), (G1_c + .48, [f1[0] - .44, .34, f1[2] + .1]), (G1_c + .60, [f1[0] - .42, .24, f1[2] + .1]), (9e9, [f1[0] - .42, .24, f1[2] + .1])])
    sen = ss(G1_c + .26, G1_c + .46, t)
    if t0 <= t: lg = dict(hip=[10, 0], L=[170, -250], R=[420, -150], rotL=-40, rotR=-64, kneeOut=.5) if t < G1_c + .16 else dict(hip=[0, 0], L=[round(-60 - 60 * hop((t - G1_c - .2) / .6)), round(-60 - 220 * hop((t - G1_c - .2) / .5))], R=[70, round(-90 - 260 * hop((t - G1_c - .26) / .6))], rotL=-20, rotR=20, kneeOut=.6)
    if lg: lg.pop("noContacto", 0)
    toca = t0 + .07 < t < G1_c + .17
    pj(s, "s02", "s02" if t < G1_c else "s02sinA", f, dict(rap=1.5, c=[(0, "k_miedo"), (G1_c - .03, "k_esfuerzo"), (G1_c + .34, "k_mareado")], L=[(0, (-.78, 1.20)), (t0 - .2, (-.84, 1.34))] + ([(t0, anca(a))] if toca else []) + ([(G1_c + .17, (-.60, 1.60)), (G1_c + .55, (-.62, .95))] if t >= G1_c + .17 else []), R=[(0, (-.20, 1.28))] + ([(t0, anca(b))] if toca else []) + ([(G1_c + .17, (.62, 1.50)), (G1_c + .50, (.60, 1.1))] if t >= G1_c + .17 else []),
        le=[(0, -10), (t0, -4), (G1_c + .3, 6), (G1_c + .6, -4)], ti=[(0, 6), (t0, -6), (G1_c + .3, 12), (G1_c + .55, -12), (G1_c + .8, 9), (G1_c + 1.05, -7)], lk=[(0, (-.8, .2)), (t0, (-1, 0)), (G1_c + .3, (.3, .2))], imp=[(G1_c, .12), (G1_c + .40, -.14)]),
        legs=lg, rot=round(ro, 2), noContacto=1 if t0 < t else None, n2=dict(ex=OJ, hs=choca_c(t, G1_c, .40)), oL=NO_c, oR=NO_c)
    if t >= G1_c:      # el antifaz sale volando
        y = t - G1_c; A = un(C5_c, 300, 640, 3.85); d = 1.20; p = arco(t, G1_c, G1_c + d, A, [.95, .10, 4.9], 1.35); suelto(s, "antifaz_c", "antifaz", p, 24 + 420 * min(y, d), .95, plano=1, zBias=1.5)
def casco_c(t, s):      # 2: el del casco viene por la izquierda y se come la de la derecha; sale rebotado de espaldas
    if not T_4 + .3 < t < T_E6_c + .5: return
    t0 = G2_c - .13; X = TB_c[0] - .92; Z = TB_c[2] + .22
    if t < t0: q, lg, w, k = va("s07", t, [(T_4 + .1, -3.3, Z + .2), (t0 + .12, X - .38, Z)], 250, 160); f = [q[0], .04 * k, q[1]]
    else: f = kl(t, [(t0, [X - .55, 0, Z]), (G2_c, [X, .50, Z]), (G2_c + .11, [X + .02, .48, Z]), (G2_c + .38, [X - .30, .34, Z + .1]), (G2_c + .46, [X - .42, .22, Z + .1]), (G2_c + .56, [X - .48, .30, Z + .1]), (G2_c + .66, [X - .50, .22, Z + .1]), (9e9, [X - .5, .22, Z + .1])]); lg = dict(hip=[0, 0], L=[-330, -120], R=[-90, -230], rotL=46, rotR=32, kneeOut=.6) if t < G2_c + .14 else dict(hip=[0, 0], L=[-50, round(-60 - 130 * hop((t - G2_c - .14) / .5))], R=[70, round(-120 - 150 * hop((t - G2_c - .2) / .5))], rotL=-30, rotR=-36, kneeOut=.6)
    ro = kl(t, [(t0, 0), (G2_c, 24), (G2_c + .05, 28), (G2_c + .12, 20), (G2_c + .46, -84), (G2_c + .56, -76), (G2_c + .68, -84), (9e9, -84)]); m = un(CAM, *pr(CAM, [TB_c[0] - .12, 1.55, Z])[:2], math.dist(CAM[:3], [TB_c[0], 1.5, Z]) - .1); toca = t0 + .06 < t < G2_c + .14
    pj(s, "s07", "s07", f, dict(rap=1.5, c=[(0, "k_miedo"), (G2_c - .03, "k_esfuerzo"), (G2_c + .16, "k_mareado")], L=[(0, (.10, 1.24)), (t0, (.30, 1.66)), (G2_c + .14, (-.55, 1.62)), (G2_c + .6, (-.62, 1.0))], R=[(0, (.74, 1.18))] + ([(t0, anca(m))] if toca else [(t0, (.74, 1.4))]) + [(G2_c + .14, (.62, 1.40)), (G2_c + .6, (.60, .9))] * (t >= G2_c + .14),
        le=[(0, 11), (t0, 4), (G2_c + .14, -6)], ti=[(0, -6), (t0, 7), (G2_c + .2, -10), (G2_c + .62, 8)], lk=[(0, (.8, .2)), (G2_c + .1, (.2, 0))], imp=[(G2_c, .12), (G2_c + .46, -.12)]), legs=lg, rot=round(ro, 2), noContacto=1 if t > t0 else None, n2=dict(ex=OJ, hs=choca_c(t, G2_c, .40)), oL=NO_c, oR=NO_c)
def tronco_c(t, s):      # 3: el último se come la del centro, la troncha y se cae abrazado a ella
    if not T_4 + .5 < t < T_SUB_c + .5: return
    t0 = G3_c - .12; th = TH_c(t); Z = TC_c[2] + .26; X = TC_c[0] - .44
    if t < t0: q, lg, w, k = va("s18", t, [(G1_c - .1, -3.3, Z + .1), (t0 + .10, X - .30, Z)], 260, 170); f = [q[0], .04 * k, q[1]]
    else:
        a = rad(th); h = kl(t, [(t0, 0), (G3_c, .22), (G3_c + .2, .18), (9e9, .18)]); dx = kl(t, [(t0, X - .42 - TC_c[0]), (G3_c, -.44), (G3_c + .5, -.24), (9e9, -.24)]); f = [TC_c[0] + dx * math.cos(a) + h * math.sin(a), max(0, -dx * math.sin(a) + h * math.cos(a)), Z]; u = math.sin(t * 9) * (1 - ss(REP_c, REP_c + .6, t)); lg = dict(hip=[0, 0], L=[round(-120 + 40 * u), round(-60 - 60 * u)], R=[round(40 + 40 * u), round(-150 + 70 * u)], rotL=20, rotR=-20, kneeOut=.6)
    P = lambda y: [TC_c[0] + (.05) * math.cos(rad(th)) + y * math.sin(rad(th)), -.05 * math.sin(rad(th)) + y * math.cos(rad(th)) + .05, Z + .12]; toca = t > t0 + .05
    pj(s, "s18", "s18", f, dict(rap=1.4, c=[(0, "k_miedo"), (G3_c - .03, "k_esfuerzo"), (G3_c + .18, "k_susto"), (G3_c + .55, "k_mareado")], L=[(0, (.16, 1.30)), (t0, anca(P(.72)) if toca else (.3, 1.3))], R=[(0, (.74, 1.24)), (t0, anca(P(1.22)) if toca else (.6, 1.3))], le=[(0, 12), (t0, 3)], ti=[(0, -7), (t0, 8), (G3_c + .2, -8), (G3_c + .6, 10), (REP_c, -6), (SIL_c, 8)], lk=[(0, (.8, .2)), (G3_c + .15, (.6, .5)), (G3_c + .6, (-.3, .2)), (SIL_c, (-.4, .8))], imp=[(G3_c, .10), (G3_c + .52, -.16)]),
        legs=lg, rot=round(kl(t, [(t0, 0), (G3_c, 12), (G3_c + .1, 6), (9e9, 6)]) + th, 2), noContacto=1 if t > t0 else None, n2=dict(ex=OJ, hs=choca_c(t, G3_c, .36)), oL=NO_c, oR=NO_c)
# ================= FRASE 9 (2.ª mitad) y 10: EL CARRO DE LOS FAROLES Y LA ESTAMPIDA =================
CA_c = pie3(C6_c, 226, 5.05); GE_c = pie3(C6_c, 236, 5.7)
def carX_c(t): return kl(t, [(T_E6_c + .02, -3.1), (GEN_c + .10, .10), (GEN_c + .24, -.05), (GEN_c + .36, 0), (99, 0)])      # el carro entra rodando, se pasa un pelo y se asienta
COLA_c = [("s05", 668, 5.35, (.36, .96), "k_contento"), ("s16", 850, 6.7, (.38, 1.12), "k_contento"), ("s03", 992, 7.7, (.42, 1.08), "k_sorpresa"), ("s12", 968, 9.3, (.36, 1.9), "k_contento"), ("s11", 760, 10.0, (.38, 1.9), "k_sorpresa")]
LZ_c = [fot(REP_c + .04 + .17 * i) for i in range(5)]      # lanzamientos: uno tras otro
VU_c = .26      # lo que vuela cada farol
PTA_c = [(-.55, -5.6), (.15, -5.4), (.60, -5.7), (-.25, -5.9), (.35, -6.0), (0, -5.8)]
def farol_c(s, id, q, e, rot=0, a=1): suelto(s, "fa" + id + "_c", "farolL", q, rot, e, plano=1, zBias=.55, sinLuz=1)
def corre_c(who, t, f0, i):      # da media vuelta con un bote y corre a la puerta
    t1 = T_ECH_c + .05 * (i % 3) + .03 * i; x, z = PTA_c[i]
    if t < t1: return f0, None, hop((t - t1 + .20) / .20) * .22 * (t > t1 - .20), 0, False
    q, lg, w, k = va(who, t, [(t1, f0[0], f0[2]), (t1 + .18 + .13 * abs(z - f0[2]), x, z)], 240, 170); return [q[0], 0, q[1]], lg, .10 * abs(w), w, True
def colas_c(t, s):
    if not T_E6_c - .05 < t < T_SUB_c + 1.0 or CAM[1] > 22: return
    cx = carX_c(t); amb(s, carro=dict(p=[round(CA_c[0] + cx, 4), 0, CA_c[2]], ry=.10, s=.80, luz=round(.55 * ss(T_E6_c + .1, GEN_c + .2, t) * (1 - ss(T_SUB_c + .3, T_SUB_c + .8, t)), 3)))
    sale = un(C6_c, 330, 1060, 5.0); sus = SIL_c + .10
    for i, (w, x, z, m, c) in enumerate(COLA_c):
        f0 = pie3(C6_c, x, z); ent = T_E6_c + .02 + .05 * i; tl = LZ_c[i] + VU_c; f, lg, y, ww, co = corre_c(w, t, f0, i + 1)
        if t < ent + .62 + .05 * i: q, lg, ww, k = va(w, t, [(ent, 3.4 + .25 * i, f0[2] + .2), (ent + .60 + .05 * i, f0[0], f0[2])], 220, 140); f = [q[0], 0, q[1]]
        y += salto_c(t, tl, .22, .13) + salto_c(t, sus + .03 * i, .24, .20) + salto_c(t, T_CLA_c + .03 * i, .2, .10)
        b = m[1] + (.10 * math.sin(t * 9 + i) if t > tl + .2 else 0) + (.10 * ww if co else 0); P = manoP_c([f[0], f[1] + y, f[2]], m[0] + .03 * math.sin(t * 7 + i * 2), b)
        en = visto(t, tl - .03, 99); r = (.6 if i % 2 else -.5)
        pj(s, w, w, f, dict(rap=1.3, c=[(0, "k_miedo"), (tl - .22, "k_sorpresa"), (tl + .06, c), (sus + .04 * i, "k_susto"), (T_CLA_c + .02, "k_panico")],
            L=[(0, (-.66, 1.20)), (ent + .6, (-.34, .86)), (tl - .25, (.05, m[1] + .2)), (tl + .12, (-.36, .90)), (tl + .35, (-.44, 1.28)), (tl + .6, (-.34, .86)), (sus + .04 * i, (-.46, 1.62)), (T_CLA_c, (-.40, 1.20))], R=[(0, (-.1, 1.22)), (ent + .6, (.34, .90)), (tl - .25, (m[0], m[1] + .1)), (tl - .03, anca(P))] if en else [(0, (-.1, 1.22)), (ent + .6, (.34, .90)), (tl - .25, (m[0], m[1] + .1))],
            le=[(0, -9), (ent + .6, 3), (tl, 7), (tl + .2, -3), (sus + .04 * i, -7), (T_CLA_c, 6)], ti=[(0, 5), (tl - .25, -7), (tl, 9), (tl + .35, -6), (ESA_c + .1 * i, 7), (sus + .04 * i, -11), (T_CLA_c, 9)], lk=[(0, (-.8, .1)), (tl - .25, (-.7, .6)), (tl + .05, (.6, .4)), (tl + .4, (r, 0)), (ESA_c, (-r, .1)), (sus + .04 * i, (-.2, .95)), (T_CLA_c, (-.3, -.8))], imp=[(tl, -.07), (sus + .04 * i, .09), (T_CLA_c + .2, -.06)]),
            legs=lg, air=max(0, y), nuca=1 if co else None, n2=dict(ex=OJ), oL=NO_c, oR=NO_c)
        if t >= LZ_c[i]:      # el farol: vuela del carro a la mano, encendido
            u = lin(LZ_c[i], tl, t); e = 1.18 * (1 + .35 * (golpe(t, tl, 9, 26) if t >= tl else 0)); Q = P if u >= 1 else arco(t, LZ_c[i], tl, sale, P, .55); farol_c(s, w, Q, e, 330 * u if u < 1 else (10 * math.sin(t * 8 + i)))
            if u < 1 or t < tl + .5: s.ex["focos"].append([r3(Q), '#ffae50', round(7 * (1 if u < 1 else 1 - lin(tl + .2, tl + .5, t)), 2), 5])
    # el general: empuja el carro y va lanzando faroles
    f0 = GE_c; f, lg, y, ww, co = corre_c("ge", t, f0, 0)
    if t < GEN_c + .5: K = [(a, GE_c[0] + carX_c(a), GE_c[2]) for a in [T_E6_c + .02 + .06 * j for j in range(14)]]; q, lg, ww, k = va("ge", t, K, 170, 110); f = [q[0], 0, q[1]]
    L_, R_, le, ti, lk = [(0, (-.30, .96)), (GEN_c + .2, (-.60, 1.0)), (GEN_c + .42, (-.50, .94))], [(0, (.52, .92)), (GEN_c + .16, (.44, 1.30))], [(0, 12), (GEN_c + .12, -8), (GEN_c + .36, 3)], [(0, -5), (GEN_c + .15, 7)], [(0, (.7, 0))]
    for i, l in enumerate(LZ_c): L = (-.50 - .08 * (i % 2), .98 + .2 * (i % 2)); L_ += [(l - .02, L)]; R_ += [(l - .11, (.34, .86)), (l + .01, (.62, 1.46 + .07 * (i % 3)))]; le += [(l - .11, -5), (l + .01, 8)]; ti += [(l - .1, 6), (l + .02, -7)]; lk += [(l - .1, (.1, -.6)), (l + .01, (.8, .5))]
    z5 = LZ_c[-1]; sus = SIL_c + .06; P = manoP_c([f[0], f[1] + y, f[2]], .62, 1.06 + .05 * math.sin(t * 7) + (.1 * ww if co else 0)); g0 = z5 + .34
    R_ += [(z5 + .2, (.50, .86)), (g0, anca(P) if t >= g0 else (.5, .9))]; L_ += [(z5 + .3, (-.46, 1.26)), (ESA_c + .1, (-.50, .92)), (sus, (-.58, 1.62)), (T_CLA_c, (-.5, 1.1))]
    pj(s, "ge", "ge", f, dict(rap=1.35, c=[(0, "k_esfuerzo"), (GEN_c + .14, "k_orgullo"), (sus, "k_susto"), (T_CLA_c + .02, "k_panico")], L=L_, R=R_, le=le + [(z5 + .3, -4), (ESA_c + .2, 4), (sus, -8), (T_CLA_c, 7)], ti=ti + [(z5 + .3, 6), (ESA_c + .15, -6), (sus, -9), (T_CLA_c, 8)], lk=lk + [(z5 + .3, (.3, 0)), (ESA_c + .2, (-.3, .1)), (sus, (.2, .95)), (T_CLA_c, (.3, -.8))], imp=[(GEN_c + .14, -.06), (sus, .09)]),
        legs=lg, air=max(0, y + salto_c(t, sus, .24, .16)), nuca=1 if co else None, oL=NO_c, oR=NO_c)
    if t >= g0: farol_c(s, "ge", P, 1.4 * (.6 + .4 * back(lin(g0, g0 + .16, t))), 8 * math.sin(t * 7))
def salto_c(t, t0, d, h): u = (t - t0) / d; return h * 4 * u * (1 - u) if 0 < u < 1 else 0
def botella_c(t, s):      # la botella que silba: baja dando vueltas desde el cielo y… clinc
    if not SIL_c - .05 < t < T_SUB_c + .9: return
    g = suelo(C6_c, 470, 1700); y = t - T_CLA_c
    if y < 0: u = lin(SIL_c - .05, T_CLA_c, t); h = 8.0 * (1 - u ** 1.35) + .12; p = [g[0] + .30 * (1 - u), h, g[2] - 5.0 * (1 - u)]; a = 200 + 620 * (1 - u)
    else:
        h = .12; x = 0; w = y
        for d, k in ((.24, .46), (.16, .20), (.10, .08)):
            if 0 <= w < d: h = .12 + k * 4 * (w / d) * (1 - w / d)
            w -= d
        p = [g[0] + .32 * eo(y / .7), h, g[2] + .1 * eo(y / .7)]; a = 200 + 430 * eo(y / .7, 2)
    amb(s, botellas=[r3(p) + [round(q, 4) for q in giroB(C6_c, a, 8)] + [1.5]])
    if 0 <= y < .16: q = pr(CAM, [g[0], .12, g[2]]); s.fx.append(dict(t="clinc111", r=round(.55 + .3 * y / .16, 2), a=round(.6 + .4 * y / .16, 2), c=[round(q[0]), round(q[1])]))
# ================= EL MOMENTO ESPECIAL: LAS LUCES CORREN POR LA SELVA =================
def caminos_c():
    r = random.Random(4); L = []; K = 11
    for i in range(330): k = i % K; L.append((k, ((i // K) + r.random() * .8) / 30, r.uniform(-1, 1), r.uniform(-1, 1), r.random(), r.random() * 6.28, r.random()))
    return L
LU_c = caminos_c()
def faroles_c(t, s):
    if not T_SUB_c + .25 < t < T_BUM - .1: return
    vis = ss(8, 28, CAM[1]) if t < CAE_c else ss(5, 26, CAM[1])
    if vis < .02: return
    u0 = kl(t, [(T_SUB_c + .3, 0), (TOD_c + .30, .12), (SIG_c, .32), (CAE_c, .54), (NOH_c, .72), (CLI_c, .88), (T_ABJ_c + .2, 1)]); F = []; B = s.ex.get("bomba"); se = None
    if B: q = B["p"]; d = giro([0, 0, 1], B["r"]); a, b = pr(CAM, [q[i] - d[i] * 1.7 for i in range(3)]), pr(CAM, [q[i] + d[i] * 1.5 for i in range(3)]); se = (a, b)
    for k, u, jx, jz, h, fa, e in LU_c:
        v = max(0, min(1, u0 * (1 + .30 * e) + .02 * math.sin(t * 5 + fa))); a = k / 11 * 2 * pi + .25 * math.sin(k * 2.3); R = 7.5 * math.sqrt(h) * (.35 + .65 * (1 - v)) + .8 + (1 - v) ** 1.15 * (104 if math.sin(a) > -.2 else 88) * (.06 + u) ** 1.2; b = a + .75 * math.sin(k * 1.7 + 1) * (R / 100) + .16 * math.sin(R * .13 + k) + (fa - 3.14) * .55 * max(0, 1 - R / 14)
        x = R * math.cos(b) + jx * (.9 + .02 * R) + .35 * math.sin(t * 13 + fa); z = -2.6 + R * math.sin(b) + jz * (.9 + .02 * R) + .35 * math.cos(t * 11 + fa)
        if se:
            q = pr(CAM, [x, 1, z]); (ax, ay, _, ak), (bx, by, _, bk) = se; w = max(0, min(1, ((q[0] - ax) * (bx - ax) + (q[1] - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2 + 1)))
            if math.hypot(q[0] - ax - w * (bx - ax), q[1] - ay - w * (by - ay)) < .52 * (ak * (1 - w) + bk * w): continue
        F.append([round(x, 2), round(z, 2), round((.58 + .26 * h) * vis * (1 - .58 * max(0, 1 - R / 16)), 3), 8 if R > 14 else 4])
    c = ss(.2, .9, u0); F.append([0, -3, round(.9 * vis * c, 3), 20]); amb(s, faroles=F)
def bomba_c(t, s):
    t0 = CAE_c - .10
    if not t0 <= t < T_BUM: return
    if t < NOH_c + .25:      # pasa rozando la cámara y la cámara se va detrás
        C3 = c3_c(NOH_c + .25); q = pr(C3, [0, HB_c(NOH_c + .25), -5]); t2 = NOH_c + .25; x, y, z = kl(t, [(t0, [1010, -900, 2.6]), (t0 + .16, [820, 260, 4.2]), (t0 + .36, [610, 720, 5.6]), (t2, list(q[:3]))]); p = un(CAM, x, y, z); rx = kl(t, [(t0, 2.35), (t0 + .5, 1.9), (t2, pi / 2)]); w = ss(t2 - .22, t2, t); p = mix(p, [0, HB_c(t), -5], w)
    elif t < T_ABJ_c: p = [0, HB_c(t), -5]; rx = pi / 2
    else: u = lin(T_ABJ_c, T_BUM, t); h = HB_c(T_ABJ_c); p = [0, h - (h - 1.3) * (.35 * u + .65 * u ** 1.7), -5 + .9 * u]; rx = pi / 2
    amb(s, bomba=dict(p=r3(p), r=[round(rx + .03 * math.sin(t * 9), 4), 0, round(.5 + 1.1 * (t - t0), 4)], mundo=1))
    if CAM[1] > 20: s.ex["focos"] += [[[p[0] + .9, p[1] + 2.2, p[2] + 1.6], '#9cc4ff', 12, 6], [[p[0] - .5, p[1] - 2.3, p[2] + 1.0], '#ffb050', round(16 * ss(CAE_c, NOH_c, t), 2), 6]]
# ================= LA PUERTA, EL SILENCIO Y EL ¡BUM! =================
def embudo_c(t, s):      # los últimos caben a duras penas, miran arriba… y portazo
    if not T_ABJ_c + .2 < t < T_POR_c + .06 or CAM[1] > 16: return
    den = T_POR_c - .16
    for i, (w, x, z, c) in enumerate([("ge", -.62, -5.30, "k_susto"), ("s05", .02, -5.05, "k_panico"), ("s16", .66, -5.35, "k_susto"), ("s03", -.18, -5.75, "k_panico")]):
        u = ss(den + .02 * i, den + .16 + .01 * i, t); zz = z - 1.9 * u; P = manoP_c([x * (1 - .4 * u), .10 * hop(u), zz], .30 if i else -.34, 1.02 + .05 * math.sin(t * 20 + i)); a = "R" if i else "L"; k = math.sin(t * 24 + i)
        pj(s, w, w + "p", [x * (1 - .4 * u), 0, zz], dict(rap=1.5, c=[(0, c)], **{a: [(0, anca(P))], "L" if i else "R": [(0, ((-.42 if i else .42), 1.35 + .1 * k))]}, le=[(0, 5 * k)], ti=[(0, -6 + 4 * i)], lk=[(0, (-.1 * i, .95))]), air=.10 * hop(u), n2=dict(ex=OJ), oL=NO_c, oR=NO_c)
        if u < .9: farol_c(s, w, P, 1.1, 8 * k)
r4_c = random.Random(11); O4_c = [0, .7, -4.2]
RO_c = [(r4_c.choice(['terron', 'terronC']), un(CM4_c, 540 + 560 * math.cos(a) * m, 1190 - 1000 * abs(math.sin(a)) * m, r4_c.uniform(5, 10)), r4_c.uniform(.7, 2.1), [r4_c.random() * 6 for _ in range(4)]) for a, m in [(r4_c.random() * 6.28, r4_c.uniform(.40, 1.05)) for _ in range(120)]]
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
def bum_c(t, s):
    if T_ABJ_c + .1 < t: y0 = t - T_BUM; k = ss(.05, .32, y0); amb(s, faroles3=[dict(p=[round(F4_c[0][0], 3), round(.09 * k + .5 * hop(lin(.03, .34, y0)) * (y0 > 0), 3), round(F4_c[0][2], 3)], r=[0, .5, round(1.45 * k + (.2 * golpe(t, T_BUM + .32, 6, 20) if y0 > .32 else 0), 3)], s=1.2), dict(p=[round(F4_c[1][0], 3), round(.25 * hop(lin(.05, .28, y0)) * (y0 > 0), 3), round(F4_c[1][2], 3)], r=[0, .2, round(.05 + (.35 * golpe(t, T_BUM + .05, 4, 16)), 3)], s=1.2)])
    if t < T_BUM: return
    y = t - T_BUM; u = kl(y, [(0, .15), (.07, .34), (.32, .55), (.9, .85), (2.4, 1)]); a = kl(y, [(0, 1), (.55, 1), (JUS_c - T_BUM + .05, .38), (PUE_c - T_BUM + .05, .0), (9, 0)]); af = kl(y, [(0, 1), (.42, 1), (1.0, .0), (9, 0)])
    if a > .01: amb(s, boom=dict(p=[0, round(.1 + 1.6 * ss(.4, 2.0, y), 3), -3.2], u=round(u, 4), luz=round(kl(y, [(0, 1.3), (.12, .55), (.35, .42), (1.0, .10), (1.7, 0)]), 3), a=round(a, 3), af=round(af, 3)))
    amb(s, tapada=1 if y > .12 else 0); sacude(s, T_BUM, 46, 60, .8)
    s.ex["focos"].append([[0, 2.6, -1.6], '#ffb468', round(14 * ss(.8, 1.3, y), 2), 9])      # para que la puerta tapada se vea bien
    for j, (k, q, e, r) in enumerate(RO_c):
        p, z = vuelo_c(y, q, 10); w = y - z
        if z > 1.4 and j % 3: continue
        s.ob.append(dict(k=k, p=r3([p[0], p[1] + .03, p[2]]), s=round(e * (.5 + .5 * ss(0, .12, y)), 2), r=[round(r[0] + w * (4 + r[2]), 2), round(r[1] + w * 5, 2), 0]))
    amb(s, matas=[r3(p) + [round(e, 2), round(r[0] + 2.2 * min(y, 2 - z), 2), round(r[1] + 3 * min(y, 2), 2), round(r[2] + 1.6 * min(y, 2), 2), k] for q, e, r, k in HO_c for p, z in [vuelo_c(y, q, 3.2)]])
    for k, x, yy, z, an, e in [] if y < .05 else [('almohada', 190, 640, 6.4, -35, 1.5), ('oso', 880, 800, 6.2, 24, 1.5), ('reloj', 790, 330, 7, -25, 1.5), ('botella', 300, 260, 7, 130, 1.5)]:
        p, zz = vuelo_c(y, un(CM4_c, x, yy, z), 8, .22); w = y - zz; suelto(s, k + "b_c", k, p, an + 300 * (min(w, .30) - .30) + 160 * max(0, w - .30), e, plano=1, zBias=1 if zz else 3)
    # «justo en la puerta»: la última piedra rueda por el montón y un coco remata
    for k, tk, x0, e in (("terronC", JUS_c + .10, -.35, 3.0), ("terron", PUE_c - .12, .45, 2.4)):
        v = t - tk
        if v > 0: h = lin(0, .28, v); w = ss(.28, .95, v); s.ob.append(dict(k=k, p=r3([x0 + (.5 if x0 > 0 else -.55) * w, 5.5 - 3.3 * h * h - 1.75 * w + .22 * hop(lin(.28, .5, v)), -4.9 + 1.9 * w]), s=e, r=[round(6 * w + 2 * h, 2), round(3 * w, 2), 0]))
    polvo(s, JUS_c + .38, [-.3, 2.0, -4.6], .5, 7, 3, .7, "#b98a5c", .6); polvo(s, PUE_c + .16, [.45, 2.0, -4.6], .5, 7, 4, .7, "#b98a5c", .6)
FC4 += [avionA_c, amb_c, palmeras_c, barbas_c, casco_c, tronco_c, colas_c, botella_c, bomba_c, faroles_c, embudo_c, bum_c]
# ================= TRAMO 6 · DENTRO DEL BÚNKER =================
DEN_c, GE6_c, PRE_c, CUA_c, VEN_c, SAC_c, F14_c = ini(14), tw(14, "general"), tw(14, "pregunta"), tw(14, "cuándo"), tw(14, "vendrán"), tw(14, "sacarlos"), ult(14)
MI_c, MIG_c, AQ_c, ENC_c, NAD_c, F15_c = ini(15), tw(15, "general"), tw(15, "aquí"), tw(15, "encuentra"), tw(15, "nadie"), ult(15)
LU1_c, LU2_c, LU3_c = fot(DEN_c + .10), fot(DEN_c + .52), fot(DEN_c + .88)      # se encienden los tres faroles
T_APA_c = fot(F15_c + .22)      # y se apaga
C7_c = V8((.05, 2.50, 3.9), (.05, 1.50, -3), 54)
c7_c = kc((T_C2, V8((.0, 2.36, 3.15), (.0, 1.34, -3), 50)), (PRE_c, V8((.0, 2.44, 3.45), (.02, 1.36, -3), 53)), (F14_c, V8((-.06, 2.40, 3.30), (-.02, 1.36, -3), 52)), (AQ_c, V8((.10, 2.34, 3.12), (.12, 1.24, -3), 51)), (TOT, V8((.12, 2.30, 2.92), (.14, 1.20, -3), 50)))
PLC6 += [(T_C2, 0, c7_c, {})]
FILAS_c = [('s03', 552, 4.35, 0, 'k_triste'), ('s06', 120, 5.1, .50, 'k_preocupado'), ('s09', 340, 5.15, .53, 'k_aburrido'), ('s12', 548, 5.1, .52, 'k_miedo'), ('s02', 760, 5.15, .53, 'k_aburrido'), ('s07', 960, 5.1, .52, 'k_triste'), ('s01', 235, 5.8, 1.00, 'k_aburrido'), ('s08', 448, 5.85, 1.03, 'k_triste'), ('s05', 652, 5.8, 1.00, 'k_preocupado'), ('s11', 862, 5.85, 1.03, 'k_aburrido')]
TEM_c = [fot(CUA_c + .05), fot(F15_c - .28)]      # cae polvo del techo
def bunker_c(t, s):
    l1, l2, l3 = [back(lin(a, a + .16, t)) if t >= a else 0 for a in (LU1_c, LU2_c, LU3_c)]; fin = 1 - ss(T_APA_c, T_APA_c + .10, t); par = (1 - .55 * (1 if visto(t, T_APA_c - .26, T_APA_c - .20) or visto(t, T_APA_c - .12, T_APA_c - .07) else 0)) * fin
    l1, l2, l3 = l1 * par, l2 * par, l3 * par; tot = max(0, .30 * l1 + .28 * l2 + .42 * l3)
    lz = un(C7_c, 540, 1480, 3.3); amb(s, bunker=1, selva=0, base=0, hemiI=round(.02 + 1.0 * tot, 3), solI=.0, entI=round(.01 + .32 * tot, 3), lampB=round(1.15 * max(0, l3), 3), niebla=6, dof=0, focos=[[r3(lz), '#ffc27a', round(5 * max(0, l1), 2), 5], [[0, 2.9, -1.6], '#ffb468', round(7 * max(0, l3), 2), 5]])
    # ---- el general
    fg = pie3(C7_c, 262, 3.62); tem = sum(.02 * golpe(t, a, 5, 40) for a in TEM_c); sub = kl(t, [(PRE_c - .1, 0), (PRE_c + .3, 1), (SAC_c + .4, .8), (MI_c + .2, 0), (99, 0)])
    PG = manoP_c(fg, .50 + .02 * math.sin(t * 2.3), .80 + .56 * sub + .03 * math.sin(t * 3.1) + tem)
    pj(s, "ge", "ge", fg, dict(rap=1.1, c=[(0, "k_duda"), (GE6_c, "k_preocupado"), (PRE_c + .1, "k_duda"), (VEN_c + .1, "k_rabia"), (F14_c + .1, "k_sospecha"), (MIG_c, "k_sorpresa"), (AQ_c + .1, "k_preocupado"), (ENC_c + .05, "k_pasmo"), (NAD_c + .2, "k_deadpan")], b=[(PRE_c - .05, CUA_c - .06), (CUA_c, F14_c)],
        L=[(0, (-.44, .90)), (GE6_c, (-.52, 1.24)), (PRE_c, (-.60, 1.66)), (CUA_c, (-.50, 1.40)), (VEN_c, (-.64, 1.74)), (SAC_c, (-.48, 1.20)), (SAC_c + .35, (-.60, 1.52)), (F14_c + .1, (-.46, .90)), (MIG_c, (-.50, 1.10)), (AQ_c, (-.42, .84)), (NAD_c, (-.56, .96)), (F15_c, (-.40, .80))], R=[(0, anca(PG))],
        le=[(0, 2), (GE6_c, -4), (PRE_c, 5), (VEN_c, -5), (SAC_c, 4), (F14_c + .1, 0), (MIG_c, 7), (AQ_c, 3), (NAD_c, -3)], ti=[(0, -5), (GE6_c, 5), (PRE_c, -8), (CUA_c, 6), (VEN_c, -7), (SAC_c, 7), (F14_c + .1, -3), (MI_c + .1, 9), (AQ_c, 5), (ENC_c, -5), (NAD_c, 6)], lk=[(0, (.4, .1)), (GE6_c - .1, (-.4, .5)), (PRE_c, (.1, .95)), (VEN_c, (-.3, .95)), (SAC_c, (.2, .9)), (F14_c, (0, .7)), (MI_c + .1, (.95, .05)), (ENC_c, (.5, .2)), (NAD_c + .05, (0, 0))], imp=[(LU1_c, .05), (CUA_c, .05), (VEN_c, .05), (MIG_c, -.05), (NAD_c, -.07)]), oL=NO_c, oR=NO_c)
    # ---- el ayudante: apunta sin parar y ni mira
    fa = pie3(C7_c, 812, 3.60); hab = t >= MI_c; es = math.sin(t * 17) if not (F14_c < t < MI_c + .1) else 0
    PL_ = manoP_c(fa, -.20, 1.00 + tem); raya = (.12 + .045 * es, 1.06 + .03 * math.sin(t * 11) + .05 * math.sin(t * 2.1))
    pj(s, "ay", "ay", fa, dict(rap=1.1, c=[(0, "k_deadpan"), (F15_c + .02, "k_deadpan")], b=[(MI_c, MI_c + .6), (AQ_c, F15_c)], L=[(0, (-.20, 1.02)), (MI_c, (-.18, 1.10)), (AQ_c, (-.24, 1.04))], R=[(0, raya), (MIG_c + .12, (.34, 1.22)), (MIG_c + .42, raya), (ENC_c, (.36, 1.16)), (ENC_c + .3, raya), (NAD_c + .22, (.14, 1.12))], le=[(0, 0), (PRE_c, 2), (MI_c, -3), (AQ_c, 3), (NAD_c, -2)], ti=[(0, 4), (GE6_c, 7), (CUA_c, 3), (SAC_c, 7), (MI_c, -4), (AQ_c, 5), (ENC_c, -2), (NAD_c, 5)], lk=[(0, (-.45, -.75)), (CUA_c, (-.15, -.8)), (SAC_c, (-.5, -.75)), (AQ_c, (-.3, -.8))], imp=[(MI_c, .04), (NAD_c, .04)]), oL=O("libreta", .95, -6), oR=NO_c)
    # ---- los demás, mejilla con mejilla: respiran, se empujan y miran a quien habla
    for i, (w, x, z, y, c) in enumerate(FILAS_c):
        f = pie3(C7_c, x, z, y); q = .9 * i; em = .035 * math.sin(t * 1.9 + q) + .05 * sum(golpe(t, a + .05 * (i % 4), 4, 13) for a in (LU3_c, GE6_c + .3, VEN_c, MIG_c + .1, NAD_c)) * (1 if i % 2 else -1); d = round((540 - x) / 700, 2); iz, de = ((262 - x) / 620, -.3), ((812 - x) / 620, -.3)
        pj(s, w, w, [f[0] + em, f[1] + .012 * math.sin(t * 2.6 + q), f[2]], dict(c=[(0, c), (LU1_c + .1 * (i % 5) + .5, "k_sorpresa" if i % 3 == 0 else c), (GE6_c + .1 * (i % 4), c), (TEM_c[0] + .04 * (i % 4), "k_miedo"), (F14_c - .1 + .05 * i, c), (NAD_c + .03 * i, ("k_triste", "k_aburrido", "k_preocupado")[i % 3])],
            lk=[(0, (d, 0)), (LU2_c + .05 * i, (-d, .2)), (GE6_c + .06 * (i % 4), iz), (TEM_c[0] + .05 * (i % 3), (.1, .9)), (VEN_c + .07 * (i % 5), iz), (MI_c + .05 * (i % 4), de), (AQ_c + .1 * (i % 3), (-.2 if i % 2 else .2, 0)), (NAD_c + .04 * i, (0, -.5) if i % 2 else (d, .1))], ti=[(0, 6 - 12 * (i % 2)), (LU2_c + .05 * i, -5 + 10 * (i % 2)), (GE6_c + .07 * i, 5 - 10 * (i % 2)), (CUA_c + .06 * i, -6 + 12 * (i % 2)), (SAC_c + .05 * i, 4 - 8 * (i % 2)), (MI_c + .06 * i, -6 + 12 * (i % 2)), (ENC_c + .03 * i, 5 - 10 * (i % 2)), (NAD_c + .2, -7 + 14 * (i % 2))], imp=[(LU3_c, .05), (TEM_c[0] + .03, -.06), (NAD_c + .25, -.05)]),
            zBias=1.6, noContacto=1, n2=dict(ex=OJ), oL=NO_c, oR=NO_c)
    # ---- oscuridad por capas: cada farol que se enciende destapa una fila más
    m = lambda a, b: round(max(0, min(1, a + (b - a))), 3)
    for j, (z, lo, l) in enumerate(((6.15, .22, l3), (5.5, .24, l3), (4.75, .16, .06 * l1 + .62 * l2 + .32 * l3), (4.0, .06, .35 * l1 + .65 * l2), (.9, 0, .80 * l1 + .2 * l2))): a = round(max(0, min(1, 1 - (1 - lo) * max(0, l))), 3); (a > .005) and s.ch.append(dict(who="ob", id="o_velo%d_c" % j, ob2=dict(k="velo111", a=a, c="#040308" if j == 4 else "#090716"), foot=r3(un(CAM, 540, 960, z)), H=1.46, rot=0, zBias=99, noContacto=1, sinSil=1, somP=0, noCast=True, plano=1, sinLuz=1))
    if l1 > .02:
        farol_c(s, "g", PG, 1.25, 5 * math.sin(t * 2.6) + 300 * tem); suelto(s, "brg_c", "brillo", [PG[0], PG[1] - .22, PG[2] + .05], 0, .9 * max(.1, l1), o=dict(a=.5), plano=1, zBias=9, sinLuz=1)
    if l3 > .02:
        for j, (x, y, z) in enumerate([(-.97, 3.22, -.9), (1.06, 3.14, -.9)]): suelto(s, "brc%d_c" % j, "brillo", [x, y + .1, z], 0, .95 * max(.1, l3), o=dict(a=.8), plano=1, zBias=9, sinLuz=1)
    for a, n in ((TEM_c[0], 16), (TEM_c[1], 26)):      # polvo y piedrecitas del techo
        for j in range(n):
            y = t - a - .35 * H(j, 31)
            if 0 < y < .9: s.ob.append(dict(k="terron", p=r3([-1.1 + 2.2 * H(j, 32), 3.75 - 5 * y * y, .2 - 1.8 * H(j, 33)]), s=round(.25 + .35 * H(j, 34), 2), r=[round(y * 9, 2), j, 0]))
        for j in range(5): polvo(s, a + .05 * j, [-.9 + .45 * j, 3.3 - 1.1 * lin(a, a + .9, t), -.4], .34, 4, j, .95, "#c9a070", .5)
    if t > TEM_c[0]: sacude(s, TEM_c[0], 7, 12, .5); sacude(s, TEM_c[1], 7, 14, .5)
FC6 += [bunker_c]
