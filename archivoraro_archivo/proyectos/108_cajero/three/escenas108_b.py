# escenas108_b.py — (lo carga escenas108.py) MITAD B: frases 10-21. De los ladrillos al «¡Mire, jefe!». Todos los tiempos salen de la voz (tw/ini/ult); los nombres globales acaban en _b.
W_b = lambda l, w, k=0, fin=False: tw(l, w, k, fin)
# ================= MOMENTOS =================
T_EMP_b = W_b(10, "empotra"); T_PAR_b = W_b(10, "pared", 0, True) - .06; T_DIA_b = W_b(10, "día"); T_FIN_b = W_b(10, "final"); T_CAJ_b = W_b(10, "cajero"); T_SIG_b = W_b(10, "sigue"); T_AHI_b = W_b(10, "ahí", 0, True)
T_V11_b = ini(11); T_BAI_b = W_b(11, "baila"); T_V12_b = ini(12); T_CAE_b = W_b(12, "caer")
G_b = [W_b(12, "baños") + .05]      # los ocho golpes: cada uno más cerca en el tiempo; el séptimo deja ver el cajero y el octavo lo tapa en «cajero»
for _d in (.80, .66, .56, .47, .38, .32): G_b.append(G_b[-1] + _d)
G_b.append(W_b(13, "cajero") + .03)
T_V14_b = ini(14); T_USA_b = W_b(14, "usando"); T_PUE_b = W_b(14, "vigilante") + .02; T_CIE_b = ult(14) - .02
T_V15_b = ini(15); T_SOL_b = W_b(15, "solo"); T_EFE_b = W_b(15, "efectivo"); T_UNI_b = W_b(15, "único"); T_ENF_b = W_b(15, "enfrente"); T_EST_b = W_b(15, "está")
T_V16_b = ini(16); T_DIE_b = W_b(16, "diez"); T_EU1_b = W_b(16, "euros"); T_F16_b = ult(16); T_V17_b = ini(17); T_COL_b = W_b(17, "cola"); T_TRE_b = W_b(17, "tres"); T_EU2_b = W_b(17, "euros"); T_F17_b = ult(17)
T_V18_b = ini(18); T_DUE_b = W_b(18, "dueña"); T_REL_b = W_b(18, "rellenarlo"); T_CAM_b = W_b(18, "camión"); T_F18_b = ult(18)
T_C2 = round((T_F18_b + .26) * FPS) / FPS; CORTES.append(T_C2)      # el segundo corte: de la calle a la acera de enfrente
T_V19_b = ini(19); T_DIN_b = W_b(19, "dinero"); T_RC_b = W_b(19, "robaba", 1); T_CO19_b = W_b(19, "cola"); T_V20_b = ini(20); T_SAL_b = W_b(20, "saluda"); T_V21_b = ini(21); T_JEF_b = W_b(21, "jefe"); T_SEN_b = W_b(21, "señora"); T_SIE_b = W_b(21, "siempre"); T_DEV_b = W_b(21, "devuelve"); T_F21_b = ult(21)
def lluvia_b(t): return kl(t, [(G_b[0] - 1.15, -1.75), (G_b[0] - .55, -.25), (G_b[0], 1.0)] + [(g, i + 2.0) for i, g in enumerate(G_b[1:])] + [(G_b[7] + .85, 9.7), (G_b[7] + 2, 12)])
BXB_b = lambda i: -7.35 + 1.05 * i      # sitio de cada baño
def octavo_b(t):      # el octavo, aparte: cae de golpe en el último momento, para que el cajero se vea hasta el final
    u = t - G_b[7]; k = lin(-.44, 0, u); v = u * 1.7
    if u < 0: return dict(ver=1 if k > 0 else 0, y=round(9.5 * (1 - k ** 1.9), 3), s=0, rz=round(.10 * (1 - k), 4), sombra=round(ss(-.80, 0, u), 3), polvo=-1)
    return dict(ver=1, y=round(.22 * math.sin(pi * min(1, v / .5)), 3), s=round(.30 * math.exp(-5 * v) * math.cos(15 * v), 4), rz=round(.05 * math.exp(-4 * v) * math.cos(13 * v), 4), sombra=0, polvo=round(v, 3))
# ================= MUNDO: escenario y luz =================
def mundo_b(t, s):
    e = s.ex; e.update(palotes=19, cajero={}, ladrillos=round(lin(T_C1 + .02, T_PAR_b, t) ** .92, 4), camion=None); del e["camion"]
    e["hora"] = round(kl(t, [(T_PAR_b + .08, 11.5), (T_DIA_b + .45, 17.5), (T_F17_b + .05, 17.5), (T_V18_b + .35, 18.45), (99, 18.5)]), 3)      # pasa el día hasta la final; al acabar el partido, el sol más bajo
    e["final"] = round(back(lin(T_DIA_b - .06, T_DIA_b + .42, t), 1.3), 3) if t > T_DIA_b - .06 else 0
    e["solE"] = round(ss(T_ENF_b + .30, T_V16_b + .15, t), 3) if t < T_C2 else 0
    e["cuenta"] = 0
    if G_b[0] - 1.15 < t < G_b[7] + 1.9: e["lluvia"] = round(lluvia_b(t), 4)
    elif t >= G_b[7] + 1.9: e["banos"] = 8
    if "lluvia" in e and t > G_b[6] - .30: e["banosP"] = [0] * 7 + [octavo_b(t)]
    if T_PUE_b < t < T_CIE_b + .5: e["puertaB"] = round(kl(t, [(T_PUE_b, 0), (T_PUE_b + .16, .10), (T_PUE_b + .26, .12), (T_PUE_b + .62, 1.04), (T_PUE_b + .85, 1.0), (T_CIE_b + .02, 1.0), (T_CIE_b + .34, 0)]), 3)      # chirría: se atasca un pelín y se abre
    if t > T_V15_b + .8 and t < T_C2: e["somR"] = 30
    # polvo y temblor de los golpes; bufandas que saltan con el octavo
    for i, g in enumerate(G_b): sacude(s, g, 9 + 2.6 * i, 16 + 4.5 * i, .45)
    for j in range(5):
        u = t - G_b[7]
        if 0 <= u and t < T_EFE_b: vy = 4.4 + .6 * (j % 3); tc = (vy + math.sqrt(vy * vy + 8.5)) / 9.2; w = min(u, tc); k = w / tc; s.ob.append(dict(k="bufanda", p=r3([-.25 - .34 * j - (.35 + .32 * j) * w, max(.03, .5 + vy * w - 4.6 * w * w), 2.6 + .28 * (j % 3) * w]), r=[round(6.283 * k * (1 + j % 2), 2), round(j + 2 * w, 2), round(6.283 * k * (j % 3 - 1), 2)], s=.9))
    if visto(t, T_C1 - .1, T_PAR_b + .4):
        for j in range(5): polvo(s, T_C1 + .15 + .33 * j, [(-.95, .95, -.8, .8, .3)[j], .15 + .42 * j, 1.0], .22, 5, 30 + j, .55, "#d9c4b4", .45)
    polvo(s, T_PAR_b, [0, 2.32, 1.0], .55, 9, 41, .6, "#e6d8c8", .55)
FB.append(mundo_b)
# ================= EL JEFE: ladrillos, baile, lluvia, baño =================
def chasse_b(d, v, D=.80, B=135):      # paso lateral sin cruzar los pies: uno se planta mientras el otro va a buscar el siguiente apoyo (d = metros recorridos hacia la izquierda)
    sc = 1700 / MD["je"][0]; A = D * sc / 4; k = max(0, min(1, v / .5)); p = (d / D) % 1
    def f(q): q %= 1; return (-(A - 4 * A * q), 0) if q < .5 else (-(-A + 2 * A * ss(0, 1, (q - .5) * 2)), -B * math.sin(pi * (q - .5) * 2))
    a, b = f(p), f(p + .5); u = abs(math.sin(2 * pi * p)); return dict(hip=[round(34 * math.sin(2 * pi * p) * k, 1), round((34 - 58 * u) * k, 1)], L=[round((a[0] - 30) * k, 1), round(a[1] * k, 1)], R=[round((b[0] + 30) * k, 1), round(b[1] * k, 1)], rotL=round(-14 * k * (a[1] < -20), 1), rotR=round(12 * k * (b[1] < -20), 1), kneeOut=.32)
JK_b = [(T_C1 - 1, 1.48, 1.70), (T_PAR_b - .55, 1.48, 1.70), (T_PAR_b - .12, 1.56, 1.36), (T_PAR_b + .16, 1.56, 1.36), (T_DIA_b + .22, 1.42, 1.66), (T_CAJ_b + .16, -.92, 1.86), (T_SIG_b + .04, -1.60, 1.46), (T_AHI_b + .16, -1.60, 1.52), (T_V11_b + .52, -1.62, 1.95), (G_b[0] - .28, -5.28, 2.35), (G_b[0] + .24, -5.30, 2.45),
    (G_b[1], -4.62, 2.95), (G_b[2], -3.10, 3.20), (G_b[3], -1.72, 3.30), (G_b[4], -.28, 3.15), (G_b[5], .82, 2.90), (G_b[6] - .02, 1.50, 2.72), (G_b[7] - .16, 1.52, 2.70), (G_b[7] + .12, 1.64, 2.62), (T_PUE_b - .05, 1.40, 2.40), (T_PUE_b + .34, 1.38, 2.40), (T_PUE_b + .72, 1.42, 2.34), (99, 1.42, 2.34)]
BT_b = [T_V11_b + .03 + .36 * j for j in range(7)]      # golpes de baile
def jefe_b(t, s):
    if t > T_V15_b + 1.0: return
    tb0 = BT_b[0] - .10; via = BT_b[2] - .06; tb1 = G_b[0] - .22; f, d, v, vx = camino(t, JK_b); lg = None; w = 0
    if via <= t < tb1 + .2: lg = chasse_b(-f[0], v)
    elif tb0 <= t < via:      # dos patadas en el sitio, una a cada lado, con su recogida
        q = kl(t, [(tb0, (0, 30, 0, 0, 0, 0, 0, 0)), (BT_b[0] + .05, (22, -6, -40, -150, 10, 0, -22, 0)), (BT_b[0] + .15, (0, 26, 0, 0, 0, 0, 0, 0)), (BT_b[1] + .05, (-22, -6, -10, 0, 44, -150, 0, 22)), (via, (0, 24, 0, 0, 0, 0, 0, 0))]); lg = dict(hip=q[:2], L=q[2:4], R=q[4:6], rotL=q[6], rotR=q[7], kneeOut=.32)
    else:
        lg, w, _, k = anda("je", d, v, vx, 250 if t > G_b[0] else 190, 130); lg = lg if k > .08 else None
    if T_PAR_b - .30 < t < T_PAR_b + .05 and lg is None: lg = ago(60 * hop(lin(T_PAR_b - .30, T_PAR_b + .05, t)), sep=40)
    L, R = bra(w, .40, .80); cor = [(.62, 1.42), (.50, 1.66), (.66, 1.20)]; muro = anca([.92, 1.14, .84]); lad = anca([-.88, 1.10, .84]); lad2 = anca([-.86, 1.02, .86])
    cara = [(0, "k_esfuerzo"), (T_EMP_b, "k_pillo"), (T_PAR_b - .28, "k_esfuerzo"), (T_PAR_b + .06, "k_orgullo"), (T_DIA_b, "k_sorpresa"), (T_FIN_b + .05, "k_contento"), (T_CAJ_b, "k_sospecha"), (T_SIG_b + .10, "k_orgullo"), (T_AHI_b - .05, "k_chulo"), (T_V11_b - .06, "k_carcajada"), (BT_b[2], "k_contento"), (BT_b[3] + .20, "k_carcajada"), (BT_b[5], "k_orgullo"), (BT_b[6] - .05, "k_carcajada"), (G_b[0] - .30, "k_duda"), (G_b[0] + .02, "k_susto"), (G_b[1] - .25, "k_miedo"), (G_b[1] + .05, "k_susto"), (G_b[2] + .10, "k_esfuerzo"), (G_b[3], "k_susto"), (G_b[4] + .05, "k_miedo"), (G_b[6] - .12, "k_preocupado"), (G_b[7] - .34, "k_miedo"), (G_b[7], "k_susto"), (G_b[7] + .62, "k_ido"), (T_PUE_b + .20, "k_duda"), (T_PUE_b + .50, "k_sorpresa"), (T_USA_b + .12, "k_deadpan"), (T_CIE_b + .20, "k_triste")]
    # L = la mano del móvil (siempre la misma, a la izquierda de la pantalla)
    izq = [(0, (-.52, 1.40)), (T_C1 + .35, (-.60, 1.66)), (T_EMP_b + .20, (-.44, 1.12)), (T_PAR_b - .40, (-.36, 1.48)), (T_PAR_b - .12, muro), (T_PAR_b + .20, (-.52, 1.20)), (T_DIA_b - .06, (-.58, 1.52)), (T_DIA_b + .20, (-.48, 1.08)), (T_DIA_b + .34, (-.36, .74, 0)), (T_FIN_b + .16, (-.50, 1.06)), (T_CAJ_b + .05, (-.44, 1.24)), (T_AHI_b + .02, (-.56, 1.10)),
        (BT_b[0] - .10, (-.64, 1.70)), (BT_b[1] - .10, (-.76, 1.16)), (BT_b[2] - .10, (-.66, 1.74)), (BT_b[3] - .10, (-.62, 1.60)), (BT_b[4] - .10, (-.76, 1.08)), (BT_b[5] - .10, (-.66, 1.76)), (BT_b[6] - .10, (-.74, 1.38)), (G_b[0] - .26, (-.58, 1.50)), (G_b[0] + .02, (-.70, 1.74)), (G_b[0] + .34, (-.44, 1.18)), (G_b[1] + .02, (-.60, 1.50)), (G_b[2] - .1, L), (G_b[3] + .02, (-.58, 1.24)), (G_b[4] + .1, (-.62, 1.52)), (G_b[6] - .10, (-.64, 1.30)), (G_b[7] - .16, (-.44, 1.62)), (G_b[7] + .10, (-.47, 1.52)), (G_b[7] + .62, (-.40, .78)), (T_PUE_b + .44, (-.50, 1.06)), (T_USA_b + .15, (-.40, .74)), (T_CIE_b + .15, (-.34, .66))]
    der = [(0, (.60, 1.60)), (T_C1 + .30, (.44, 1.18)), (T_EMP_b + .05, (.66, 1.52)), (T_EMP_b + .42, (.50, 1.24)), (T_PAR_b - .34, (.46, 1.30)), (T_PAR_b - .02, (.56, 1.06)), (T_DIA_b - .18, (.62, 1.36)), (T_DIA_b - .02, (.60, 1.66)), (T_FIN_b + .12, (.58, 1.28)), (T_FIN_b + .30, R), (T_CAJ_b + .20, (.52, 1.36)), (T_SIG_b + .02, lad), (T_SIG_b + .16, (.40, 1.42)), (T_SIG_b + .28, lad2), (T_SIG_b + .42, (.44, 1.36)), (T_AHI_b - .10, lad), (T_AHI_b + .12, (.44, 1.10)),
        (BT_b[0] - .08, (.76, 1.20)), (BT_b[1] - .10, (.70, 1.72)), (BT_b[2] - .10, (.76, 1.06)), (BT_b[3] - .10, (.68, 1.66)), (BT_b[4] - .10, (.74, 1.70)), (BT_b[5] - .10, (.76, 1.10)), (BT_b[6] - .10, (.74, 1.62)), (G_b[0] - .24, (.58, 1.30)), (G_b[0] + .02, (.68, 1.66)), (G_b[0] + .36, (.40, 1.06)), (G_b[1] + .04, (.62, 1.34)), (G_b[2] - .1, R), (G_b[3] + .02, (.60, 1.42)), (G_b[4] + .1, (.54, 1.14)), (G_b[6] - .08, (.50, 1.36)), (G_b[7] - .18, (.46, 1.66)), (G_b[7] + .10, (.47, 1.52)), (G_b[7] + .66, (.40, .76)), (T_PUE_b + .46, (.52, 1.12)), (T_USA_b + .15, (.40, .74)), (T_CIE_b + .15, (.34, .66))]
    aire = sum((.10 + .012 * i) * hop(lin(g + .01, g + .27, t)) for i, g in enumerate(G_b)); giro = visto(t, BT_b[3] - .02, BT_b[3] + .18); m_on = t > T_DIA_b + .42
    pj(s, "je", "je", f, dict(rap=1.12, c=cara, L=izq, R=der,
        le=[(0, -5), (T_EMP_b, 5), (T_PAR_b - .36, 9), (T_PAR_b - .08, -12), (T_PAR_b + .2, 5), (T_DIA_b, -7), (T_FIN_b + .2, -6), (T_CAJ_b + .1, 3), (T_SIG_b, 9), (T_AHI_b + .1, -5), (BT_b[0] - .06, 11), (BT_b[1] - .06, -11), (BT_b[2] - .06, 11), (BT_b[3] - .06, -4), (BT_b[4] - .06, -12), (BT_b[5] - .06, 12), (BT_b[6] - .06, -9), (G_b[0] - .24, -3), (G_b[0] + .02, 10), (G_b[1] - .2, 7), (G_b[2], 10), (G_b[4], 7), (G_b[6] - .1, -10), (G_b[7] - .1, 12), (G_b[7] + .3, 3), (T_PUE_b + .44, 11), (T_USA_b + .1, 2), (T_CIE_b + .2, -4)],
        lk=[(0, (-.6, .2)), (T_EMP_b, (-.8, .4)), (T_PAR_b - .3, (-.8, 0)), (T_PAR_b + .1, (0, 0)), (T_DIA_b, (.5, .9)), (T_FIN_b + .2, (-.8, -.2)), (T_CAJ_b + .05, (-.7, -.4)), (T_SIG_b, (.9, 0)), (T_AHI_b, (0, 0)), (BT_b[3] + .1, (-.5, 0)), (BT_b[4], (.5, .2)), (BT_b[5], (-.4, .3)), (BT_b[6], (0, 0)), (G_b[0] - .28, (-.6, 1)), (G_b[0] + .03, (-1, .3)), (G_b[1] - .28, (-.7, 1)), (G_b[1] + .06, (-1, 0)), (G_b[2] - .2, (.8, 0)), (G_b[3] - .05, (-.7, .9)), (G_b[4], (.9, 0)), (G_b[5], (-.8, .6)), (G_b[6] - .1, (-1, -.1)), (G_b[7] - .36, (-.6, 1)), (G_b[7], (-1, 0)), (G_b[7] + .6, (0, 0)), (T_PUE_b + .10, (-1, 0)), (T_USA_b + .3, (-.9, -.1)), (T_CIE_b + .05, (0, 0)), (T_CIE_b + .3, (.2, -.7))],
        ti=[(0, 4), (T_EMP_b, -6), (T_PAR_b - .3, 7), (T_PAR_b, -7), (T_DIA_b, 6), (T_CAJ_b, -5), (T_SIG_b, 7), (T_AHI_b, -6), (BT_b[0], 11), (BT_b[1], -11), (BT_b[2], 10), (BT_b[3], -6), (BT_b[4], -11), (BT_b[5], 12), (BT_b[6], -9), (G_b[0] - .26, -8), (G_b[0] + .02, 8), (G_b[2], -7), (G_b[3], 6), (G_b[4], -6), (G_b[6], 7), (G_b[7], 7), (G_b[7] + .6, -5), (T_PUE_b + .2, -7), (T_USA_b + .1, 3), (T_CIE_b + .2, 8)],
        be=[(0, 0), (T_PAR_b - .3, -16), (T_PAR_b - .08, 22), (T_PAR_b + .2, -8), (T_CAJ_b + .1, 12), (T_SIG_b, 14), (BT_b[0], -20), (BT_b[1], 20), (BT_b[2], -20), (BT_b[3], 8), (BT_b[4], 22), (BT_b[5], -22), (BT_b[6], 18), (G_b[0] - .2, -10), (G_b[0], -24), (G_b[1], 10), (G_b[6], -14), (G_b[7], 20), (G_b[7] + .6, 0), (T_PUE_b + .4, 16), (T_USA_b + .1, 0), (T_CIE_b + .2, 18)],
        imp=[(T_PAR_b - .02, -.07)] + [(b, .05 * (1 if j % 2 else -1)) for j, b in enumerate(BT_b)] + [(g + .27, -.05 - .006 * i) for i, g in enumerate(G_b)] + [(T_CIE_b + .34, -.04)]),
        legs=lg, air=aire, nuca=1 if giro else None, oL=O("movil", .85, round(-6 + 8 * math.sin(t * 7) * (tb0 < t < tb1), 1), on=round(.5 + .5 * math.sin(t * 8), 2)) if m_on and t < G_b[7] + 9 else None)
FB.append(jefe_b)
# ================= EL VIGILANTE EN EL BAÑO =================
def bano_b(t, s):
    if not visto(t, T_PUE_b - .03, T_CIE_b + .40): return
    lee = T_PUE_b + .72; a1, a2 = math.sin(t * 5.2), math.sin(t * 5.2 + 2.6); lg = dict(hip=[0, 172], L=[-10, round(-14 - 14 * a1, 1)], R=[10, round(-14 - 14 * a2, 1)], rotL=round(-14 - 8 * a1, 1), rotR=round(14 + 8 * a2, 1), kneeOut=.12)
    pj(s, "vi", "vi", [-.03, .10, 1.72], dict(rap=1.2, c=[(0, "k_deadpan"), (lee, "k_sorpresa"), (lee + .24, "k_contento"), (T_CIE_b - .10, "k_guinio")],
        L=[(0, (-.26, .86)), (lee + .10, (-.30, .98)), (lee + .30, (-.40, 1.36)), (T_CIE_b - .15, (-.30, 1.04))], R=[(0, (.10, .86)), (lee + .05, (.12, .68)), (T_CIE_b - .10, (.16, .74)), (T_CIE_b + .10, (.12, .84))],
        le=[(0, 2), (lee, -4), (lee + .30, 5), (T_CIE_b, 3)], lk=[(0, (.3, -.8)), (lee, (.8, .1)), (T_USA_b + .3, (.2, 0)), (T_CIE_b, (.9, 0))], ti=[(0, 5), (lee, -5), (lee + .3, 8), (T_CIE_b - .1, -6)], be=[(0, 8), (lee, -8), (lee + .3, 6)], imp=[(lee, .05), (lee + .34, .04)]),
        legs=lg, oL=O("bocadillo", .8, -6, mord=1), oR=O("periodico", 1.45, 0), zBias=.1, somP=0, noContacto=1)
FB.append(bano_b)
# ================= LA MULTITUD =================
semi_b = {w: (sum(ord(c) * (i + 3) for i, c in enumerate(w)) % 97) / 97 * 6.283 for w in COLA}
for _w in ("h17",): MD[_w] = MD0[_w] = (1.43, 820, 880)
def vivo_b(w, t, anda=0, ani=0, **k):      # la vida de cada hincha sale de aquí y no del número de grupo: los grupos cambian con la cámara y nadie pega un salto
    f = semi_b.get(w, 1.0); o = {}
    if anda: p = t * (6.0 + 1.6 * anda) + f; q = math.sin(p); o = dict(lean=round(1.6 * math.cos(p), 1), legIK=dict(hip=[round(16 * math.cos(p), 1), round(16 - 22 * abs(q), 1)], L=[0, round(-115 * max(0, q), 1)], R=[0, round(-115 * max(0, -q), 1)], rotL=round(10 * max(0, q), 1), rotR=round(-10 * max(0, -q), 1), kneeOut=.2))
    else: q = math.sin(t * 1.3 + f); g = max(-1, min(1, 1.9 * math.sin(t * .9 + f * 2))); o = dict(lean=round(2.0 * q, 1), look=[round(.8 * g, 2), round(.2 * math.sin(t * .7 + f), 2)], legIK=dict(hip=[round(32 * q, 1), round(10 + 8 * abs(q), 1)], L=[0, 0], R=[0, 0], kneeOut=.2))
    if ani: o["legIK"]["hip"][1] = round(o["legIK"]["hip"][1] + 90 * ani, 1)
    o.update(k); return o
def dentro_b(x, z, m=.16, y=1.0):      # ¿se ve? Los que no, no se pintan
    a = pr(CAM, [x, y, z]); r = m * 1080 + .7 * a[3]; return a[2] > .9 and -r < a[0] < 1080 + r and -1.5 * a[3] < a[1] < 1920 + 2.2 * a[3]
def masa_b(s, t, L, id, **k):
    V = [a for a in L if dentro_b(a[1], a[2])]
    if V: s.ch += grupos(CAM, V, k.pop("n", 4), id=id, t=round(t, 3), **k)
SEN_b = {(6, 2): "h09", (6, 4): "h28"}; F9_b = []      # quién hay delante de los baños: la misma colocación del boceto c_09
def _f9():
    G9 = [w for w in COLA if w not in SEN_b.values() and w != "af"]; i = 0
    for f in range(7):
        n = 8 if f % 2 == 0 else 7
        for j in range(n):
            if (f, j) == (6, 3) or i >= len(G9) and (f, j) not in SEN_b: continue
            x, z = -4.9 + (j + (0 if n == 8 else .5)) * .98 + .16 * (azar(i, 1) - .5), 3.05 + f * .98 + .22 * (azar(i, 2) - .5)
            if (f, j) == (6, 4): x -= .30
            if (f, j) in SEN_b: w = SEN_b[f, j]
            else: w = G9[i]; i += 1
            F9_b.append((w, x, z, f, j))
_f9()
T_GIR_b = T_EST_b + .06      # el primero se gira
def gira_b(w, f, j): return T_GIR_b + (0 if w in SEN_b.values() else .10 + .055 * (6 - f) + .16 * azar(f * 9 + j, 7))      # la vuelta va de los de delante de la cámara hacia los baños, como una ola
def ante_b(t, s):
    if not visto(t, T_EFE_b + .05, T_V16_b - .16): return
    L = []
    for q, (w, x, z, f, j) in enumerate(F9_b):
        tg = gira_b(w, f, j); lle = T_UNI_b - .55 + .10 * f + .25 * azar(q, 8); a = 1 - ss(lle - 1.5, lle, t); sal = max(0, t - (tg + .34 + .12 * azar(q, 9))); av = .5 * 2.6 * min(sal, .5) ** 2 + 1.3 * max(0, sal - .5); z1 = z + 1.9 * a + av * (.8 + .4 * azar(q, 6)); sb = lle + .12 + .75 * azar(q, 11); salta = .16 * hop(lin(tg - .10, tg + .16, t)) + (.24 * hop(lin(sb, sb + .30, t)) if q % 3 == 0 and sb + .30 < tg - .12 else 0); mov = (.02 < a < .995) or sal > .02; esp = t < tg
        d = vivo_b(w, t, .5 if mov else 0, ani=max(0, hop(lin(tg - .22, tg - .06, t))) * .5); d["nuca"] = 1 if esp else 0
        if not esp:
            d["look"] = [round(.5 * (azar(q, 3) - .5) + .3, 2), -.1]; d["face"] = ("k_sorpresa", "k_contento", "k_duda", "k_susto", "k_orgullo", "k_sorpresa", "k_pillo")[int(azar(q, 5) * 6.99)]
            if w in SEN_b.values(): u = back(lin(tg + .10, tg + .36, t)); d.update(pose=dict(L=dict(d=[round(v, 1) for v in libre(w, -.34, .80, "L")], hand="fist", front=1), R=dict(d=[round(v, 1) for v in libre(w, .34 + .36 * u, .80 + .68 * u, "R")], hand="fist", front=1)), look=[.9, 0], face="k_sorpresa")
        L.append((w, x, z1, dict(d, _y=salta)))
    masa_b(s, t, [(a, b, c, {k: v for k, v in d.items() if k != "_y"}) for a, b, c, d in L], "g")
    H_ = {a: d["_y"] for a, b, c, d in L}
    for g in s.ch:
        if g.get("who") == "grupo" and g["id"].startswith("g"):
            for p in g["gente"]: p["p"][1] = round(p["p"][1] + H_.get(p["who"], 0), 4)
FB.append(ante_b)
# ---------- la cola del cajero rojo ----------
def _cola(n=49, x0=1.24, z=11.75, sep=.62, esq=20.4, sin=("af", "h14", "h32", "h13", "h05")):
    L = []; i = 0; x = x0; zz = z
    for j in range(n):
        while COLA[i % NC] in sin: i += 1
        L.append((COLA[i % NC], x + .10 * (azar(j, 4) - .5), zz - .7 * math.sin(pi * min(1, x / esq)) + .28 * (1 if j % 2 else -1) * (.6 + .4 * azar(j, 5)) * (1 if x < esq else .4))); i += 1
        if x < esq: x += sep
        else: zz += sep
    return L
COLA_b = _cola(); T_QA_b = T_ENF_b + .42; T_QB_b = T_F17_b + .12
def cola_b(t, s):
    if not visto(t, T_QA_b, T_QB_b): return
    L = []
    for j, (w, x, z) in enumerate(COLA_b):
        if j == 0 and t > T_V17_b + .10: continue
        o = T_COL_b + .012 * j; h = hop(lin(o, o + .30, t)); d = vivo_b(w, t); d["_y"] = .20 * h      # una ola que recorre la cola en «cola»
        if visto(t, o - .05, o + .5): d["face"] = "k_carcajada"
        elif j < 3 and visto(t, T_DIE_b, T_F16_b + .6): d["face"] = "k_susto" if t < T_EU1_b + .2 else "k_preocupado"; d["look"] = [.8, .5]
        L.append((w, x, z, d))
    if t > T_F17_b - .06: L = []
    V = [a for a in L if dentro_b(a[1], a[2], .10)]; H_ = {a[0]: a[3].pop("_y") for a in L}; n0 = len(s.ch)
    if V: s.ch += grupos(CAM, V, 4, id="q", t=round(t, 3), suelto=0)
    for g in s.ch[n0:]:
        for p in g["gente"]: p["p"][1] = round(p["p"][1] + H_[p["who"]], 4)
    if t > T_V17_b + .10:      # la primera de la cola se planta en el cajero, teclea sin parar y se va contenta
        w, x0, z0 = COLA_b[0]; a = ss(T_V17_b + .15, T_V17_b + .62, t); gi = T_EU2_b + .10; sal = ss(gi + .16, gi + .62, t); esp = t < gi; h = hop(lin(gi - .12, gi + .12, t)); P = [lerp(x0, .52, a) + 1.7 * sal, 0, lerp(z0, 12.02, a) - .15 * sal]; mov = .02 < a < .98 or sal > .02; te = [.10, 1.02 + .05 * math.sin(t * 24), 12.42]
        d = dict(who=w, id="paga", face="k_deadpan", foot=r3([P[0], .14 * h, P[2]]), H=MD[w][0], zBias=.3, mTono=.22, **vivo_b(w, t, .6 if mov else 0)); d["pose"] = dict(L=dict(d=[round(v, 1) for v in libre(w, -.36, .80, "L")], hand="fist"), R=dict(d=[round(v, 1) for v in libre(w, .36, .80, "R")], hand="fist")); d["nuca"] = 1 if esp and a > .3 else 0
        if esp and a > .75: d["pose"] = dict(L=dict(d=[round(v, 1) for v in libre(w, -.36, .84 + .03 * math.sin(t * 9), "L")], hand="fist"), R=dict(d=[round(v, 1) for v in mano(CAM, w, P, te, "R", d["lean"], d["legIK"]["hip"])], hand="fist", front=1)); d["look"] = [.3, 0]
        elif not esp: d["pose"] = dict(L=dict(d=[round(v, 1) for v in libre(w, -.42, lerp(.90, 1.50, back(lin(gi, gi + .24, t))), "L")], hand="fist", front=1), R=dict(d=[round(v, 1) for v in libre(w, .44, lerp(1.02, 1.62, back(lin(gi, gi + .24, t))), "R")], hand="fist", front=1)); d["face"] = "k_contento"; d["oR"] = O("billete", .9, 10)
        s.ch.append(d)
    # cuatro que cruzan, de espaldas, hacia la cola
    if T_V17_b - .3 < t < T_F17_b - .06:
        u = t - (T_V17_b - .3)
        for i, (w, x, z) in enumerate((("h14", -2.35, 7.2), ("h32", -.95, 6.2), ("h13", -.15, 7.5), ("h05", 1.3, 6.9))):
            zz = z + .85 * u; s.ch.append(dict(who=w, id="v%d" % i, foot=[round(x + .25 * u, 4), sy(zz), round(zz, 4)], modo="anda", t=round(t * 1.15 + i, 3), nuca=1, zBias=.3, mTono=.22))
FB.append(cola_b)
T_VE_b = T_DIE_b - .06; T_PAG_b = T_EU1_b + .22      # el del afro ve el precio · paga
def afro_b(t, s):
    if visto(t, T_V15_b + .1, T_UNI_b + .1):      # en el puesto, con la tarjeta: ahí no vale
        t0 = T_SOL_b
        pj(s, "af", "af", [7.86, 0, 3.72], dict(rap=1.15, c=[(0, "k_contento"), (t0 + .42, "k_duda"), (T_EFE_b, "k_sorpresa"), (T_EFE_b + .32, "k_triste")], L=[(0, (-.30, .84)), (t0 + .30, (-.36, 1.24)), (T_EFE_b + .06, (-.44, 1.40)), (T_EFE_b + .40, (-.28, .72))], R=[(0, (.42, 1.44)), (t0 + .1, (.46, 1.30)), (T_EFE_b + .06, (.40, 1.06)), (T_EFE_b + .40, (.34, .92))],
            le=[(0, 4), (t0 + .4, -5), (T_EFE_b, -8), (T_EFE_b + .36, 5)], lk=[(0, (-.4, .3)), (t0 + .35, (-.9, .5)), (T_EFE_b + .30, (.6, -.7))], ti=[(0, -5), (t0 + .4, 7), (T_EFE_b, -4), (T_EFE_b + .35, 9)], be=[(0, -8), (T_EFE_b, -16), (T_EFE_b + .35, 20)], imp=[(t0 + .4, .05), (T_EFE_b, .07), (T_EFE_b + .38, -.06)]), oR=O("tarjeta", .95, 8), buf=round(.25 * math.sin(t * 2.2), 2))
    if visto(t, T_ENF_b + .40, T_COL_b + .5):      # el susto de los diez euros
        se = T_V17_b + .02; K = [(T_V16_b - .5, 1.20, 11.05), (T_V16_b + .06, .70, 11.35), (se, .70, 11.35), (se + 1.7, -2.9, 8.6)]; f, lg, w, k = va("af", t, K, 170, 110); L, R = bra(w, .28, .86); ran = anca([.10, 1.12, 12.42]); f = [f[0], sy(f[1]), f[1]]
        pj(s, "af", "af2", f, dict(rap=1.3, c=[(0, "k_contento"), (T_VE_b, "k_sorpresa"), (T_VE_b + .14, "k_susto"), (T_EU1_b - .02, "k_preocupado"), (T_PAG_b, "k_pucheros"), (T_F16_b + .1, "k_triste")], L=[(0, L), (T_V16_b + .1, (-.30, 1.02)), (T_VE_b + .05, (-.50, 1.50)), (T_EU1_b, (-.26, 1.20)), (T_PAG_b + .1, (-.30, .78)), (se + .1, L)], R=[(0, (.40, 1.30)), (T_V16_b + .15, (.46, 1.46)), (T_VE_b + .05, (.56, 1.20)), (T_EU1_b, (.34, 1.10)), (T_PAG_b - .04, ran), (T_PAG_b + .20, anca([.12, 1.06, 12.36])), (T_F16_b + .12, (.36, .84)), (se + .1, R)],
            le=[(0, 3), (T_VE_b - .1, 4), (T_VE_b + .08, -10), (T_EU1_b, 4), (T_PAG_b, 6), (se, 3)], lk=[(0, (.4, .1)), (T_VE_b - .06, (.8, 1)), (T_EU1_b, (.6, -.6)), (T_PAG_b, (.9, 0)), (T_F16_b + .15, (.1, -.6))], ti=[(0, 4), (T_VE_b, -8), (T_EU1_b, 6), (T_PAG_b, -4), (se, 8)], be=[(0, 0), (T_VE_b, -18), (T_EU1_b, 10), (T_PAG_b, 14), (se, 16)], imp=[(T_VE_b + .08, .10), (T_PAG_b, -.05)]), legs=lg, air=.12 * hop(lin(T_VE_b + .05, T_VE_b + .30, t)), oR=O("tarjeta", .95, 8) if t < T_PAG_b + .02 or t > T_PAG_b + .34 else None, buf=round(-.3 + .5 * golpe(t, T_VE_b + .1, 4, 12), 2))
FB.append(afro_b)
def cuenta_b(t, s):
    if t > T_PAG_b + .16: s.ex["cuenta"] = int(round(kl(t, [(T_PAG_b + .16, 1), (T_V17_b + .1, 1), (T_V17_b + .8, 22), (T_COL_b, 105), (T_TRE_b + .1, 210), (T_EU2_b + .12, 300), (99, 300)]))) * 10
    if visto(t, T_EU2_b + .1, T_EU2_b + 1.2): s.ex["rojoL"] = round(1 + .9 * max(0, golpe(t, T_EU2_b + .12, 3, 16)), 3)
    for j in range(7):      # al acabar el partido: papeles y alguna bufanda que barre el viento por la calle vacía
        u = t - (T_F17_b - .05 + .16 * j)
        if 0 < u < 3.6 and t < T_C2: x = 4.6 - 2.5 * u - .7 * j; s.ob.append(dict(k="bufanda" if j == 3 else "hoja", p=r3([x, .05 + .28 * abs(math.sin(u * 2.6 + j)), 9.4 + 1.6 * H(j, 3) - .6 * u]), r=[round(u * 3.1 + j, 2), round(u * 2 + j, 2), round(u * 2.3, 2)], s=.8))
FB.append(cuenta_b)
# ================= LA DUEÑA Y EL CAMIÓN DE SIEMPRE =================
CMX_b = 4.18; CMF_b = 3.95; T_PARA_b = T_V18_b + .72
def camx_b(t): return kl(t, [(T_F17_b - .1, 19.0), (T_V18_b + .1, 10.6), (T_PARA_b, CMX_b), (99, CMX_b)])
def camion_b(t, s):
    if t < T_F17_b - .1: return
    x = camx_b(t) if t < T_C2 else CMF_b; fr = golpe(t, T_PARA_b - .06, 5, 13) if t > T_PARA_b - .06 else ss(T_PARA_b - .45, T_PARA_b - .06, t)
    s.ex["camion"] = dict(p=[round(x, 4), -.14, 8.6], ry=pi, tapa=0, rueda=round((19 - x) / .42, 3), cola=round(max(0, 4.2 * fr), 2), morro=round(max(0, -3 * fr), 2) if t > T_PARA_b else 0, bota=round(.03 * abs(math.sin(x * 2.2)) * min(1, abs(x - CMX_b) / 2), 3))
    if t < T_C2:
        for j in range(4): polvo(s, T_PARA_b - .30 + .10 * j, [CMX_b - 1.5 + .2 * j, -.10, 7.5], .30, 6, 70 + j, .8, "#d8cdbd", .55)
FB.append(camion_b)
def duena_b(t, s):
    if not visto(t, T_F17_b, T_C2): return
    baja = T_PARA_b + .12; x = camx_b(t) - 1.12; K = [(baja, CMX_b - 1.12, 8.3), (baja + .36, CMX_b - 1.25, 9.80), (baja + 1.12, 1.10, 9.50), (baja + 1.52, 1.10, 7.70), (T_REL_b + .56, 2.00, 7.10), (99, 2.04, 7.10)]; T_LL = T_REL_b + .54
    if t < baja: f, lg, w, den = [x, 0, 8.3], None, 0, 1
    else: f, lg, w, k = va("la", t, K, 210, 100); f = [f[0], lerp(0, -.14, ss(baja, baja + .4, t)), f[1]]; den = t < baja + .34
    L, R = bra(w, .26, .88); vol = lambda q, y: anca([camx_b(t) - 1.57, y, 8.6 - q]); puer = anca([2.66, 1.24, 7.56])
    pj(s, "la", "la", f, dict(rap=1.15, c=[(0, "k_contento"), (T_PARA_b - .30, "k_chulo"), (baja + .5, "k_contento"), (T_REL_b, "k_pillo"), (T_LL + .10, "k_orgullo"), (T_CAM_b - .06, "k_contento"), (T_F18_b - .15, "k_guinio")],
        L=[(0, vol(.40, 1.42)), (T_PARA_b - .08, vol(.40, 1.36)), (baja, (-.24, 1.0)), (baja + .5, L), (T_LL - .1, (-.40, 1.30)), (T_LL + .08, puer), (T_CAM_b - .10, (-.42, 1.44)), (T_CAM_b + .06, puer), (T_CAM_b + .24, (-.42, 1.40)), (T_CAM_b + .40, puer)], R=[(0, vol(.14, 1.46)), (baja, (.30, 1.1)), (baja + .3, (.34, .98)), (baja + .6, R), (T_REL_b, (.42, 1.42)), (T_LL + .15, (.50, 1.24)), (T_CAM_b, (.44, 1.02)), (T_F18_b - .2, (.46, 1.30))],
        le=[(0, -2), (T_PARA_b - .25, -7), (T_PARA_b, 5), (baja + .4, 2), (T_REL_b, -3), (T_LL + .1, -7), (T_CAM_b, 4), (T_F18_b - .2, -4)], lk=[(0, (.6, 0)), (T_PARA_b, (.4, .2)), (baja + .4, (.6, 0)), (T_REL_b - .1, (.9, .2)), (T_LL, (-.5, -.1)), (T_CAM_b - .1, (-.9, -.2)), (T_F18_b - .3, (0, 0))], ti=[(0, 3), (T_PARA_b - .2, -5), (baja + .4, 4), (T_REL_b, -6), (T_LL + .1, 5), (T_CAM_b, -5), (T_F18_b - .15, 7)], be=[(0, 0), (T_LL + .1, -10), (T_CAM_b, 8), (T_F18_b - .2, -6)], imp=[(T_LL + .1, -.04), (T_CAM_b + .08, -.03), (T_CAM_b + .42, -.03)]),
        legs=lg, sinP=1 if den else None, noContacto=1 if den else None, zBias=0 if den else .3, somP=0 if den else None, oL=NADA, oR=O("llave", .95, m=round(math.sin(t * 6) * .6, 2)) if not den else NADA, cad=round(16 * math.sin(t * 5), 1))
FB.append(duena_b)
# ================= EL FINAL: los tres en la acera de enfrente =================
def final_je_b(t, s):
    if t < T_C2: return
    hun = ss(T_JEF_b + .1, T_SIE_b, t); q = round(150 * hun); lg = ago(q, sep=30) if q > 4 else None
    pj(s, "je", "je3", [2.08, 0, 10.55], dict(rap=1.1, c=[(0, "k_sospecha"), (T_V19_b + .42, "k_duda"), (T_DIN_b + .1, "k_sorpresa"), (T_RC_b - .06, "k_ido"), (T_CO19_b, "k_susto"), (T_V20_b - .05, "k_miedo"), (T_SAL_b + .05, "k_triste"), (T_JEF_b, "k_deadpan"), (T_SEN_b, "k_triste"), (T_SIE_b, "k_pucheros"), (T_DEV_b + .15, "k_triste")],
        L=[(0, (-.44, .92)), (T_V19_b + .4, (-.30, 1.34)), (T_RC_b - .15, (-.40, .98)), (T_CO19_b, (-.47, 1.50)), (T_V20_b + .15, (-.46, 1.36)), (T_SAL_b, (-.34, .70)), (T_JEF_b + .1, (-.40, .84)), (T_SEN_b, (-.42, 1.04)), (T_SIE_b - .1, (-.36, .70)), (T_DEV_b, (-.30, .60)), (T_F21_b, (-.38, .74))], R=[(0, (.42, .88)), (T_V19_b + .3, (.44, 1.00)), (T_DIN_b, (.52, 1.18)), (T_RC_b, (.40, .94)), (T_CO19_b, (.47, 1.52)), (T_V20_b + .2, (.45, 1.34)), (T_SAL_b, (.34, .70)), (T_SEN_b - .05, (.46, 1.02)), (T_SIE_b + .1, (.34, .66)), (T_F21_b, (.40, .72))],
        le=[(0, -3), (T_V19_b + .4, 6), (T_DIN_b, 8), (T_RC_b, -6), (T_CO19_b, -9), (T_SAL_b, 4), (T_JEF_b, 2), (T_SIE_b, 7), (T_F21_b, 9)], lk=[(0, (-.4, 0)), (T_V19_b + .15, (1, 0)), (T_DIN_b, (1, -.4)), (T_RC_b - .08, (.7, -.7)), (T_CO19_b - .1, (0, 0)), (T_V20_b, (1, 0)), (T_SAL_b, (-.8, .2)), (T_JEF_b, (0, 0)), (T_SEN_b - .1, (.9, 0)), (T_SIE_b + .05, (-.9, -.3)), (T_DEV_b, (0, -.9)), (T_F21_b, (0, 0))],
        ti=[(0, -4), (T_V19_b + .3, 7), (T_RC_b, -5), (T_CO19_b, 5), (T_V20_b + .1, -5), (T_SAL_b, 7), (T_SEN_b, -5), (T_SIE_b, 10), (T_F21_b, 13)], be=[(0, 0), (T_V19_b + .4, 12), (T_CO19_b, -18), (T_SAL_b, 14), (T_SIE_b, 28), (T_F21_b, 34)], imp=[(T_CO19_b, .08), (T_SAL_b, -.05), (T_SIE_b, -.05), (T_F21_b - .1, -.04)]), legs=lg)
def final_vi_b(t, s):
    if t < T_C2: return
    K = [(T_V19_b, .62, 10.45), (T_CO19_b, .62, 10.45), (T_V20_b + .25, 1.23, 10.42), (99, 1.23, 10.42)]; f, lg, w, k = va("vi", t, K, 130, 80); on = lambda j: T_V20_b + .18 + .20 * j
    pj(s, "vi", "vi3", f, dict(rap=1.2, c=[(0, "k_deadpan"), (T_V20_b - .05, "k_contento"), (T_V21_b - .06, "k_sorpresa"), (T_JEF_b + .30, "k_contento"), (T_SEN_b, "k_orgullo"), (T_SIE_b - .05, "k_contento"), (T_F21_b + .04, "k_guinio")],
        L=[(0, (-.34, .84)), (on(0), (-.50, 1.72))] + [(on(j), (-.36 - .18 * (j % 2), 1.78 - .05 * (j % 2))) for j in range(1, 5)] + [(T_V21_b - .04, (-.36, 1.10)), (T_JEF_b, (-.46, 1.36)), (T_SEN_b - .1, (-.30, 1.00)), (T_SIE_b, (-.50, 1.22)), (T_DEV_b, (-.44, 1.48)), (T_F21_b, (-.34, .90))], R=[(0, (.24, 1.16)), (T_V20_b, (.30, .94)), (T_V21_b + .05, (.34, 1.24)), (T_JEF_b + .2, (.30, .98)), (T_SEN_b - .16, (.58, 1.40)), (T_SIE_b - .06, (.42, 1.10)), (T_DEV_b, (.56, 1.28)), (T_F21_b, (.36, 1.02))],
        le=[(0, 2), (T_V20_b, -4), (T_V21_b, 6), (T_SEN_b - .1, 7), (T_SIE_b, -4), (T_DEV_b, 5), (T_F21_b, 0)], lk=[(0, (.5, -.3)), (T_V20_b - .1, (.9, 0)), (T_V21_b - .05, (.7, -.1)), (T_JEF_b + .25, (0, 0)), (T_SEN_b - .1, (.8, 0)), (T_SIE_b, (0, 0)), (T_F21_b, (.6, 0))], ti=[(0, -5), (T_V20_b, 7), (T_V21_b, -6), (T_JEF_b + .2, 5), (T_SEN_b, -6), (T_SIE_b, 7), (T_DEV_b, -5), (T_F21_b, 8)], be=[(0, 6), (T_V20_b, -10), (T_V21_b, 8), (T_SIE_b, -8), (T_DEV_b, 10)], imp=[(T_V21_b, .05), (T_SEN_b, .05), (T_DEV_b, .05)], b=[(T_V21_b, W_b(21, "jefe", 0, True)), (W_b(21, "la"), T_F21_b)]), legs=lg, oR=O("bocadillo", .8, 6, mord=2))
def final_la_b(t, s):
    if t < T_C2: return
    K = [(T_C2 - .3, 4.75, 10.85), (T_DIN_b + .1, 3.34, 10.80), (T_F21_b - .10, 3.34, 10.80), (T_F21_b + .75, 3.72, 10.88)]; f, lg, w, k = va("la", t, K, 150, 90); L, R = bra(w, .26, .88); on = lambda j: T_SAL_b + .12 + .22 * j
    pj(s, "la", "la3", f, dict(rap=1.05, c=[(0, "k_contento"), (T_DIN_b, "k_pillo"), (T_CO19_b - .1, "k_orgullo"), (T_V20_b + .2, "k_sorpresa"), (T_SAL_b + .1, "k_contento"), (T_JEF_b, "k_chulo"), (T_SEN_b, "k_contento"), (T_DEV_b + .1, "k_guinio")],
        L=[(0, (-.18, 1.12)), (T_DIN_b, (-.34, 1.36)), (T_DIN_b + .42, (-.26, 1.18)), (T_CO19_b, (-.36, 1.02)), (on(0), (-.42, 1.72))] + [(on(j), (-.30 - .20 * (j % 2), 1.74)) for j in range(1, 4)] + [(T_JEF_b, (-.26, .98)), (T_SEN_b, (-.16, 1.18)), (T_DEV_b, (-.40, 1.60)), (T_F21_b + .1, L)], R=[(0, (.16, 1.10)), (T_DIN_b, (.42, 1.46)), (T_DIN_b + .45, (.32, 1.24)), (T_CO19_b, (.22, 1.06)), (T_SAL_b, (.30, .84)), (T_SEN_b, (.18, 1.14)), (T_DEV_b, (.32, .92))],
        le=[(0, 2), (T_DIN_b, -5), (T_CO19_b, 4), (T_SAL_b, -5), (T_SEN_b, 3), (T_DEV_b, -6)], lk=[(0, (0, -.7)), (T_DIN_b, (.4, .1)), (T_CO19_b, (0, -.6)), (T_V20_b + .15, (-.9, 0)), (T_SEN_b, (0, 0)), (T_SIE_b, (-.8, 0)), (T_F21_b, (.7, 0))], ti=[(0, 5), (T_DIN_b, -6), (T_CO19_b, 5), (T_SAL_b, -6), (T_JEF_b, 4), (T_SEN_b, -5), (T_DEV_b, 7)], be=[(0, 4), (T_DIN_b, -8), (T_SAL_b, 6), (T_DEV_b, -6)], imp=[(T_SAL_b + .1, .04), (T_SEN_b, -.03)]), legs=lg, oL=NADA, oR=O("fajo", .95, 0, abre=round(kl(t, [(T_C2, .15), (T_DIN_b, .95), (T_CO19_b, .5), (T_SAL_b, .1), (T_SEN_b, .8), (99, .6)]), 2)), cad=round(14 * math.sin(t * 4.4), 1))
def tapa_b(t, s):
    if t >= T_C2: s.ex["hide"] = ["cajeroRojo"]
FB += [final_vi_b, final_je_b, final_la_b, tapa_b]
# ================= CÁMARA =================
def _tr(K): P = [(a, list(p) + list(l) + [f]) for a, p, l, f in K]; return lambda t: V8(*(lambda v: (v[:3], v[3:6], v[6]))(kl(t, P)))
CA_b = _tr([(T_C1 - .6, (.84, 1.48, 6.5), (.72, 1.08, .8), 52), (T_PAR_b, (1.00, 1.38, 6.45), (.82, 1.12, .8), 53), (T_DIA_b + .25, (.92, 1.34, 6.3), (.64, 1.42, .8), 55), (T_CAJ_b + .10, (-.10, 1.36, 6.2), (-.30, 1.26, .9), 53), (T_SIG_b + .10, (-.62, 1.38, 6.0), (-.78, 1.10, .9), 54), (T_V11_b + .15, (-1.22, 1.32, 5.9), (-1.36, .92, .9), 53), (T_V11_b + 1.0, (-1.95, 1.36, 6.3), (-2.66, .92, 1.5), 54), (G_b[0] - .45, (-3.90, 1.50, 6.5), (-5.66, 1.02, 1.9), 57), (G_b[0] + .15, (-3.90, 1.52, 6.8), (-5.92, 1.28, 1.9), 58),
    (G_b[1] + .05, (-2.70, 1.35, 7.4), (-5.10, 1.80, 1.8), 61), (G_b[2] + .10, (-.30, 1.12, 7.6), (-3.90, 2.10, 1.7), 65), (G_b[3] + .30, (1.45, 1.02, 7.6), (-2.40, 2.22, 1.6), 66), (G_b[6] - .10, (1.35, 1.16, 7.6), (.16, 1.62, 1.6), 60), (G_b[7], (1.24, 1.25, 7.6), (.84, 1.44, 1.6), 58), (T_PUE_b, (.66, 1.36, 7.3), (.72, 1.22, 1.6), 53), (T_USA_b + .1, (.30, 1.40, 7.0), (.74, 1.12, 1.6), 51), (T_V15_b + .3, (.36, 1.41, 6.8), (.78, 1.12, 1.6), 51)])
P1_b, P2_b = V8((7.50, 1.58, 8.35), (7.42, 1.62, 2.6), 51), V8((7.72, 1.56, 7.95), (7.52, 1.62, 2.6), 51)
M1_b, M2_b = V8((-.40, 7.1, 16.3), (-1.52, .85, 5.2), 44), V8((-1.10, 6.3, 15.0), (-1.90, .85, 5.2), 44)
A1_b, A2_b = V8((-2.55, 2.15, 8.55), (.52, 1.72, 11.6), 50), V8((-3.5, 2.75, 8.7), (.34, 2.08, 11.6), 61)
B1_b, B2_b = V8((-6.6, 4.8, 5.7), (3.1, 1.85, 11.9), 60), V8((-7.1, 5.1, 5.6), (3.3, 1.85, 11.9), 60)
E1_b, E2_b = V8((-.70, 2.75, 8.9), (-.04, 2.40, 12.7), 44), V8((-.62, 2.72, 9.15), (-.03, 2.40, 12.7), 43)
D1_b, D2_b = V8((2.22, 1.55, 3.40), (2.06, 1.55, 9), 65), V8((2.72, 1.46, 3.85), (2.50, 1.46, 9), 61)
F1_b, F2_b = V8((2.30, 1.48, 14.05), (2.22, 1.24, 10.6), 57), V8((2.58, 1.46, 14.0), (2.60, 1.24, 10.6), 62)
H1_b, H2_b = V8((2.22, 1.48, 15.0), (2.17, 1.20, 10.6), 64), V8((2.32, 1.44, 14.75), (2.27, 1.20, 10.6), 63)
PLB += [(T_C1, 0, CA_b, {}), (T_V15_b - .28, 1.25, dl(P1_b, P2_b, T_SOL_b, T_EFE_b + .5), {}), (T_EFE_b + .22, 1.45, dl(M1_b, M2_b, T_UNI_b, T_ENF_b + .4), {}), (T_ENF_b + .13, 1.10, dl(A1_b, A2_b, T_V16_b + .30, T_EU1_b + .25), {}), (T_V17_b - .12, 1.15, dl(B1_b, B2_b, T_V17_b + .5, T_COL_b + .4), {}), (T_COL_b + .10, 1.15, dl(E1_b, E2_b, T_EU2_b, T_V18_b), {}), (T_F17_b + .12, 1.25, dl(D1_b, D2_b, T_V18_b + .8, T_F18_b), {}), (T_C2, 0, (lambda t: [a + b for a, b in zip(mix(F1_b, F2_b, ss(T_C2 - .25, T_DIN_b + .35, t)), (.05 * (t - T_C2), 0, -.13 * (t - T_C2), .02 * (t - T_C2), 0, 0, 0, 0))]), {}), (T_V20_b - .35, 1.20, (lambda t: V8(*(lambda v: (v[:3], v[3:6], v[6]))(kl(t, [(T_V20_b, H1_b[:7]), (T_SEN_b, H2_b[:7]), (T_DEV_b + .3, [2.34, 1.43, 14.58, 2.29, 1.20, 10.6, 62.6]), (TOT + .3, [2.14, 1.41, 14.1, 2.09, 1.20, 10.6, 61])])))), {})]
