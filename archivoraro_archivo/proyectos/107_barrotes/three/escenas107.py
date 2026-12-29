import copy
# escenas107.py — (lo carga video107.py) LOS BARROTES: qué pasa en cada momento. Todos los tiempos salen de la voz real (tw/ini/ult).
O = lambda k, s=1, r=0, **x: dict(k=k + "107", s=s, r=r, **x)
lerp = lambda a, b, k: a + (b - a) * k
def ob(id, k, foot, H, rot=0, pivot=(0, 0), **o): ex = {q: o.pop(q) for q in ("zBias", "noCast", "libre", "op") if q in o}; return dict(ob2=dict(k=k + "107", **o), foot=r3(P3(foot)), H=round(H, 4), rot=round(rot, 2), pivot=list(pivot), somP=0, **dict(dict(id="o_" + id, zBias=.3, noCast=True), **ex))
def gal(id, foot, H=1.2, rot=0, flip=0, zb=.3, **o): return dict(who="g1", svgx=dict(k="gallina107", **o), id=id, foot=r3(P3(foot)), H=H, rot=round(rot, 2), flip=1 if flip else None, zBias=zb, pivot=[620, 2100], somP=0)
def bote(id, x, z, y=0, **o): return ob(id, "bote", [x, y, z], 1.65, 0, (0, 470), suelo=1, **o)
BX = [-1.08, -.74, -.40, -.06, .28, .84, 1.13]; CEJ = 2.46      # barrotes sueltos y alto de la pintura
def va(who, t, K, A=150, B=110, cru=1): f, d, v, vx = camino(t, K); lg, w, b, k = anda(who, d, v, vx, A, B, cru); return f, (lg if k > .08 else None), w, k
def ago(h, le=0, sep=60): return dict(hip=[0, round(h, 1)], L=[-sep, 0], R=[sep, 0], rotL=-8, rotR=8, kneeOut=.75)
def vaiv(t, a, b, F, d=.55, i=0): n = max(1, int(round((b - a) / d))); return [(a + (b - a) * j / n, F[(j + i) % len(F)]) for j in range(n)]
def punta(q, r, s=.74, who="pr", L=402):      # la herramienta toca q con la punta: dónde va la mano (r = giro del dibujo en grados)
    _, _, R_, U_, _, _ = ejes(CAM); l = L * s * MD[who][0] / 1700; a = rad(r); return anca([q[j] - l * (-math.sin(a) * R_[j] - math.cos(a) * U_[j]) for j in range(3)])
# ================= MOMENTOS =================
T_CEL = tw(1, "celda"); T_MAN = tw(1, "mañanas"); T_Y1 = tw(1, "y"); T_NAD = tw(1, "nadie"); T_TOC = tw(1, "tocarlos"); T_F1 = ult(1)
T_V2 = ini(2); T_GUA = tw(2, "guardia"); T_APO = tw(2, "apoya"); T_REJ = tw(2, "reja", 0, True); T_SEV = tw(2, "se", 1); T_VA = tw(2, "va"); T_RAY = tw(2, "rayas"); T_ESP = tw(2, "espalda"); T_F2 = ult(2)
T_RIS = T_F2 + .34; T_V3 = ini(3); T_ANO = tw(3, "años"); T_CAI = tw(3, "caído"); T_F3 = ult(3)
T_V4 = ini(4); T_VEI = tw(4, "veinte"); T_ROB = tw(4, "robar"); T_GAL = tw(4, "gallina"); T_SUY = tw(4, "suya"); T_ERA = tw(4, "era"); T_F4 = ult(4)
T_V5 = ini(5); T_QUE = tw(5, "quedó"); T_PRU = tw(5, "prueba"); T_DES = tw(5, "desayuna"); T_HUE = tw(5, "huevos"); T_F5 = ult(5)
T_V6 = ini(6); T_SIG = tw(6, "sigue"); T_PIN = tw(6, "pintando"); T_NOC = tw(6, "noches"); T_OYE = tw(6, "oye"); T_RUI = tw(6, "ruidito"); T_F6 = ult(6)
T_RAC = [T_F6 + .06 + .16 * j for j in range(3)]      # rac, rac, rac
T_V7 = ini(7); T_DIC = tw(7, "dice"); T_VIE = tw(7, "viejo"); T_F7 = ult(7)
T_V8 = ini(8); T_ALC = tw(8, "alcaide"); T_EST = tw(8, "estira"); T_MA8 = tw(8, "mano"); T_BA8 = tw(8, "barrotes"); T_VI8 = tw(8, "viejo"); T_PAR = tw(8, "para") - .12; T_F8 = ult(8)
T_V9 = ini(9); T_TRA = tw(9, "traje"); T_BLA = tw(9, "blanco"); T_F9 = ult(9)
T_V10 = ini(10); T_AGA = tw(10, "agarra"); T_BA10 = tw(10, "barrote"); T_PT = tw(10, "parte"); T_COM = tw(10, "como"); T_GLL = tw(10, "galleta"); T_F10 = ult(10)
T_V11 = ini(11); T_NO11 = tw(11, "noche"); T_RAS = tw(11, "rascaba"); T_HIE = tw(11, "hierro"); T_CUC = tw(11, "cuchara"); T_CAD = tw(11, "cada", 1); T_MA11 = tw(11, "mañana"); T_TAP = tw(11, "tapaba"); T_P11 = tw(11, "pintura"); T_F11 = ult(11)
T_V12 = ini(12); T_ABR = tw(12, "abrir"); T_HI12 = tw(12, "hierro"); T_HIZ = tw(12, "hizo"); T_P12 = tw(12, "pintura"); T_F12 = ult(12)
T_V13 = ini(13); T_SAL = tw(13, "salida"); T_PUE = tw(13, "puerta"); T_SI = tw(13, "sí"); T_HI13 = tw(13, "hierro"); T_DET = tw(13, "detrás"); T_SUE = tw(13, "suenan"); T_LLA = tw(13, "llaves"); T_F13 = ult(13)
T_V14 = ini(14); T_VI14 = tw(14, "viejo"); T_F14 = ult(14); T_V15 = ini(15); T_P15 = tw(15, "pintura"); T_SEC = tw(15, "seca"); T_F15 = ult(15)
T_V16 = ini(16); T_AB16 = tw(16, "abre"); T_DEV = tw(16, "devuelve"); T_G16 = tw(16, "gallina"); T_F16 = ult(16); T_V17 = ini(17); T_YA = tw(17, "ya"); T_BAS = tw(17, "bastante"); T_F17 = ult(17)
T_V18 = ini(18); T_AL18 = tw(18, "alcaide"); T_AG18 = tw(18, "agarra"); T_RE18 = tw(18, "reja"); T_QUE18 = tw(18, "queda"); T_ELL = tw(18, "ella"); T_MA18 = tw(18, "mano"); T_F18 = ult(18)
T_V19 = ini(19); T_TOD = tw(19, "toda"); T_CAR = tw(19, "cárcel"); T_PID = tw(19, "pidió"); T_P19 = tw(19, "pintura"); T_FIN = ult(19)
T_C1 = round((T_V15 - .06) * FPS) / FPS; T_C2 = round((T_V16 - .16) * FPS) / FPS; CORTES = [T_C1, T_C2]
T_ESP0, T_ESP1 = T_AGA - .35, T_V11 - .06
T_POP = T_SEV - .02      # se despega
# ================= FRASES 1-3 =================
def trazo1(t): return kl(t, [(0, 1.46), (.9, 1.26), (T_CEL + .3, 1.00), (T_MAN + .55, .80)]) if t > .001 else 1.46      # por dónde va la brocha en el barrote 0
def f1_preso(t, s):
    if t > T_F3 + .75: return
    fin = T_MAN + .62; y = trazo1(t); b0 = dict(pin=round(1 - y / CEJ, 4), br=1)
    if t > T_V2: b0 = dict(pin=round(lerp(1 - .78 / CEJ, 1, ss(T_V2, T_V2 + .3, t)), 4))
    s.barr[0] = b0
    f, lg, w, k = va("pr", t, [(0, -1.02, -.74), (T_V2 - .35, -1.02, -.74), (T_V2 + .75, .24, -.62), (99, .24, -.62)], 130, 90); L, R = bra(w, .28, .84); baja = 330 * ss(1.25, .70, y) * (1 - ss(fin, fin + .4, t))
    if k < .1 and baja > 4: lg = ago(baja)
    r = kl(t, [(0, -112), (T_CEL, -98), (fin, -84), (fin + .2, -100)]); q = [BX[0] - .012, y, -.05]; B2 = lambda y, r=-96: punta([BX[4] - .02, y, -.05], r)
    pj(s, "pr", "pr", f, dict(rap=1.3,
        c=[(0, "k_deadpan"), (.75, "k_chulo"), (1.7, "k_sospecha"), (T_MAN + .15, "k_pillo"), (fin + .05, "k_contento"), (T_NAD, "k_pillo"), (T_TOC - .1, "k_guinio"), (T_F1 + .05, "k_chulo"), (T_APO + .1, "k_sorpresa"), (T_REJ + .1, "k_pillo"), (T_VA, "k_carcajada"), (T_RAY + .6, "k_orgullo"), (T_V3, "k_guinio"), (T_CAI, "k_carcajada")],
        L=[(0, (-.27, .74)), (1.0, (-.30, .66)), (fin, (-.26, .80)), (T_NAD, (-.34, .72)), (T_TOC, (-.27, .86)), (T_V2 - .3, L), (T_APO, (-.30, .78)), (T_POP, (-.36, .90)), (T_RIS, (-.28, .74)), (T_ANO, (-.34, .88))],
        R=[(0, punta(q, r) if t < fin + .02 else (.36, 1.12)), (fin + .04, (.42, 1.10)), (T_NAD - .05, (.30, .92)), (T_TOC - .15, (.44, 1.16)), (T_TOC + .35, (.34, 1.00)), (T_V2 - .3, R)] + ([(T_V2 + .85, B2(1.62 - .5 * lin(T_V2 + .85, T_POP, t))), (T_POP, (.32, 1.02)), (T_RAY, (.40, 1.20)), (T_RIS, (.30, .96)), (T_V3 + .3, (.42, 1.14))]),
        le=[(0, 4), (1.0, 7), (T_MAN, 11), (fin + .05, -4), (T_NAD, 3), (T_TOC, -5), (T_V2 - .3, 6), (T_APO, -3), (T_POP, -7), (T_RAY, 4), (T_RIS, -8), (T_V3 + .4, 3)],
        lk=[(0, (.7, .15)), (1.0, (.75, -.2)), (T_MAN, (.7, -.6)), (fin + .05, (.8, .1)), (T_NAD, (.9, .1)), (T_TOC, (.6, .0)), (T_V2 - .2, (.7, 0)), (T_APO, (.8, 0)), (T_RAY, (.8, .1))],
        ti=[(0, 2), (1.0, -3), (T_MAN, 5), (fin + .05, -5), (T_NAD, 4), (T_TOC, -7), (T_V2, 2), (T_APO + .1, 6), (T_POP, -6), (T_RIS, 7), (T_V3 + .3, -5)], be=[(0, 8), (1.0, 18), (T_MAN, 34), (fin + .05, -8), (T_TOC, 6), (T_POP, -10), (T_RIS, 12)],
        imp=[(fin + .06, -.05), (T_TOC, .04), (T_POP + .05, .06)]), legs=lg, zBias=.02 if t > T_V2 - .2 else .30,
        oL=O("bote", .85, round(4 * math.sin(t * 2.6) + 8 * w, 1)), oR=O("brocha", .74, round(r if t < fin + .1 else kl(t, [(fin + .1, -100), (T_NAD, -122), (T_TOC, -96), (T_V2, -120), (T_V2 + .9, -96), (T_POP, -140), (T_RIS, -120), (99, -130)]), 1), goteo=1, fl=round(kl(t, [(0, .55), (fin - .1, .62), (fin + .2, 0), (T_V2 + .8, 0), (T_V2 + 1., .5), (T_POP, 0), (99, 0)]), 3)))
    # goterón que baja por el hierro desnudo y gota al suelo
    if t < fin: gotas(s, .35, [BX[0] - .03, 1.42, -.10], [0, .1, -.1], 2, 11, "#ff7318", .017, .55, disp=.3); gotas(s, 1.5, [BX[0] - .03, 1.05, -.10], [0, .1, -.1], 2, 12, "#ff7318", .015, .5, disp=.3); gotas(s, 2.35, [BX[0] - .03, .85, -.10], [0, .1, -.1], 3, 13, "#ff7318", .015, .45, disp=.4)
def f1_guardias(t, s):
    if t > T_F3 + .75: return
    # el flaco: pasa de lado, pegado a la pared de enfrente; luego vuelve a reírse
    a = T_Y1 - .25; K = [(a, 3.3, 2.16), (T_TOC - .1, .95, 2.18), (T_V2 + .3, -.10, 2.18), (T_REJ, -.10, 2.18), (T_ESP - .75, .30, 2.12), (T_ESP + .02, .34, 1.72), (T_F3 + .1, .34, 1.72), (T_F3 + 1, .5, 1.6)]
    if t > a:
        f, lg, w, k = va("g2", t, K, 95, 60); ris = T_RIS - .06; q = .5 + .5 * math.sin((t - ris) * 17); esp = anca([.12, 1.02, .98])
        pj(s, "g2", "g2", f, dict(rap=1.2, c=[(0, "k_miedo"), (T_NAD + .2, "k_preocupado"), (T_TOC, "k_susto"), (T_V2, "k_alivio"), (T_ESP - .1, "k_sorpresa"), (T_F2 + .05, "k_pillo"), (ris, "k_carcajada"), (T_V3 - .02, "k_burla"), (T_CAI + .35, "k_carcajada")],
            L=[(0, (-.22, 1.36)), (T_NAD, (-.26, 1.22)), (T_TOC, (-.20, 1.40)), (T_V2, (-.24, .90)), (T_ESP - .1, (-.32, 1.24)), (ris, (-.12, .84 + .03 * q)), (T_V3 - .05, esp), (T_ANO, anca([.08, .84, .98])), (T_CAI, anca([.14, 1.10, .98])), (T_CAI + .4, (-.14, .82 + .03 * q))], R=[(0, (.20, 1.38)), (T_NAD, (.24, 1.24)), (T_TOC, (.18, 1.42)), (T_V2, (.24, .92)), (T_ESP - .1, (.30, 1.20)), (ris, (.14, .82 + .03 * q)), (T_V3, (.30, .92)), (T_ANO + .1, (.24, 1.06)), (T_CAI + .4, (.18, .80 + .03 * q))],
            le=[(0, 0), (T_TOC, 3), (T_V2, 0), (T_ESP - .1, 5), (ris, -9 + 4 * q), (T_V3, 5), (T_ANO, 1), (T_CAI, 6), (T_CAI + .4, -7 + 4 * q)], lk=[(0, (-.9, 0)), (T_NAD + .2, (-.6, .2)), (T_TOC, (-.9, -.1)), (T_ESP - .5, (-.7, 0)), (T_F2, (-.8, -.4)), (ris, (-.4, .3)), (T_V3, (-.7, .1)), (T_ANO, (-.8, -.3)), (T_CAI, (-.7, .1))], ti=[(0, 0), (T_TOC, 4), (T_ESP, -6), (ris, -9 + 4 * q), (T_V3, 6), (T_ANO, -4), (T_CAI, 8), (T_CAI + .4, -9 + 4 * q)], be=[(0, -14), (T_TOC, -24), (T_V2, 0), (ris, 26 + 14 * q), (T_V3, 10), (T_CAI + .4, 24 + 12 * q)],
            imp=[(T_ESP - .08, .07)] + [(ris + .24 * j, .05) for j in range(3)], b=[(T_V3, T_F3)]), legs=lg, oL=O("dedo", .9, -88) if visto(t, T_V3 - .05, T_CAI + .38) else None)
    # el ancho: llega tan tranquilo, se apoya, se queda pegado y se va con las rayas
    a = T_F1 - .55
    if t < a: return
    K = [(a, 3.6, 1.25), (T_GUA - .05, .95, .95), (T_APO - .02, -.42, .30), (T_POP - .25, -.42, .30), (T_POP + .02, -.44, .40), (T_POP + .30, -.52, .90), (T_RAY + .05, -.40, 1.00), (T_ESP + .1, -.02, .80), (99, .02, .80)]
    f, lg, w, k = va("g1", t, K, 150, 100); L, R = bra(w, .46, .80); nu = t > T_VA + .02; tira = lin(T_POP - .36, T_POP, t) if t < T_POP else 0; q = math.sin(t * 13)
    if t < T_POP and t > T_APO and lg is None: lg = dict(hip=[-30, 10], L=[40, 0], R=[95, 0], rotL=0, rotR=12, kneeOut=.25)
    pj(s, "g1", "g1", f, dict(rap=1.2, c=[(0, "k_chulo"), (T_APO + .02, "k_alivio"), (T_REJ - .30, "k_orgullo"), (T_REJ + .02, "k_duda"), (T_POP - .24, "k_esfuerzo"), (T_POP + .04, "k_sorpresa")],
        L=[(0, L), (T_APO - .1, (-.40, 1.10)), (T_APO + .3, (-.30, .62)), (T_REJ + .05, (-.44, .86)), (T_POP - .24, (-.34, 1.12)), (T_POP + .02, (-.56, 1.28)), (T_VA, L), (T_ESP, (-.44, .80)), (T_RIS + .1, (-.20, .92)), (T_V3 + .3, (-.12, .74)), (T_ANO + .3, (-.24, 1.04)), (T_CAI + .2, (-.48, .82))], R=[(0, R), (T_APO - .1, (.42, 1.06)), (T_APO + .3, (.36, .66)), (T_REJ + .05, (.48, .92)), (T_POP - .24, (.60, 1.16)), (T_POP + .02, (.56, 1.22)), (T_VA, R), (T_ESP, (.46, .78)), (T_RIS + .05, (.50, 1.10)), (T_V3 + .1, (.24, .86)), (T_ANO, (.14, 1.02)), (T_CAI, (.46, .90))],
        le=[(0, 3), (T_APO, -9), (T_REJ, -7), (T_POP - .3, 6 + 3 * q), (T_POP + .02, 13), (T_POP + .3, 2), (T_RIS, -5), (T_V3 + .3, 6), (T_ANO + .3, -7), (T_CAI + .3, 3)], lk=[(0, (-.6, .1)), (T_APO + .1, (.4, .2)), (T_REJ + .05, (-.8, -.1)), (T_POP - .2, (-.8, -.3)), (T_POP, (.3, .2)), (T_VA, (0, 0)), (T_RIS, (.6, 0)), (T_V3 + .3, (-.6, -.3)), (T_ANO + .4, (.6, -.3)), (T_CAI, (.5, .1))], ti=[(0, 4), (T_APO + .1, -7), (T_REJ, 6), (T_POP - .24, -5), (T_POP, 9), (T_VA, 0), (T_RIS, -7), (T_V3 + .3, 8), (T_ANO + .3, -9), (T_CAI + .2, 4)], be=[(0, 0), (T_APO, -26), (T_POP - .24, 26), (T_POP + .02, 34), (T_VA, 0), (T_RIS, 8), (T_V3 + .4, -14), (T_ANO + .4, 14), (T_CAI + .2, 0)],
        imp=[(T_APO + .02, -.06), (T_POP + .02, .09), (T_VA + .02, -.05)]), legs=lg, nuca=1 if nu else None, rayas=1 if nu else None, zBias=.10 if t < T_POP + .1 else .30)
    # hilos de pintura entre los barrotes y la espalda
    u = t - (T_POP - .34)
    if 0 < u < .95:
        h = []
        for j in range(8):
            x = [-.74, -.40, -.06][j % 3]; y = .72 + .098 * j; dx = (-.24, .02, .24)[j % 3]; A = [x, y, .05]; B = [f[0] + dx, y + .03, f[1] - .02]; rom = T_POP + .10 + .05 * ((j * 5) % 7); d = math.dist(A, B)
            if t < rom: h.append([r3(A), r3(B), .034 / (1 + 1.6 * d), round(.03 + .10 * d, 3)])
            elif t < rom + .16: v = (t - rom) / .16; m = mix(A, B, .5); m[1] -= .08; h.append([r3(A), r3(mix(m, [A[0], A[1] - .10, A[2]], v)), .018 * (1 - v), .02]); h.append([r3(B), r3(mix(m, B, v)), .018 * (1 - v), .02])
        if h: s.bg.append(dict(t="hilo107", h=h))
    gotas(s, T_POP + .04, [-.42, 1.1, .5], [.1, .7, .8], 9, 21, "#ff7318", .022, .55)
# ================= FRASES 4-5: el juicio y el despacho =================
def nodo(t): return .5 + .5 * math.sin(t * 17)
def f4_juicio(t, s):
    if not visto(t, T_F3 - .35, T_V5 + 1.0): return
    gx, gz = -4.18, -2.35; sus = T_VEI + .04; f = [gx, gz]; tem = ss(sus, sus + .1, t) * (1 - ss(T_ROB, T_ROB + .3, t)); q = math.sin(t * 46) * .008 * tem; abr = ss(T_ERA - .12, T_SUY + .1, t); le = st(t, [(0, 0), (sus, -4), (T_GAL, 3), (T_SUY, 5)])
    gy = .74 + .03 * math.sin(t * 5.2) + .07 * abr + .04 * golpe(t, sus, 6, 20)
    pj(s, "pr", "pr", f, dict(rap=1.2, c=[(0, "k_preocupado"), (T_VEI - .35, "k_miedo"), (sus, "k_susto"), (T_ROB, "k_triste"), (T_GAL, "k_duda"), (T_GAL + .45, "k_pucheros"), (T_SUY + .2, "k_llanto")],
        L=[(0, (-.20, .90)), (sus, (-.18, 1.0)), (T_ROB, (-.24, .86)), (T_GAL, (-.20, .94)), (T_ERA, (-.16, 1.06)), (T_SUY + .1, (-.22, 1.0))], R=[(0, (.24, .84)), (sus, (.20, .94)), (T_ROB, (.28, .84)), (T_GAL, (.22, .88)), (T_ERA, (.20, 1.0)), (T_SUY + .1, (.26, .92))],
        le=[(0, 2), (T_VEI - .35, -3), (sus, -7), (T_ROB, 3), (T_GAL, 5), (T_ERA, -3), (T_SUY + .1, 6)], lk=[(0, (.6, .3)), (T_VEI - .35, (.7, .5)), (sus, (.6, .3)), (T_ROB, (.3, -.6)), (T_GAL, (.4, -.7)), (T_GAL + .45, (.7, .3)), (T_ERA, (.3, -.5))], ti=[(0, -4), (sus, 6), (T_ROB, -5), (T_GAL, 7), (T_ERA, -4), (T_SUY + .1, 9)], be=[(0, 4), (sus, -16), (T_ROB, 12), (T_ERA, 6), (T_SUY, 16)], imp=[(sus, .09), (T_SUY + .05, -.06)]), noContacto=1, limpio=1)
    ca = "susto" if visto(t, sus, T_ROB + .1) or visto(t, T_ERA - .2, T_SUY - .05) else "guapa" if t >= T_SUY - .05 else "chulo"
    s.ch.append(gal("ga", [gx + .10 + q, gy, gz + .03], 1.2, round(-4 + 3 * math.sin(t * 3.1) - 9 * abr, 2), zb=.3, cara=ca, sinpatas=1, al=round(.75 * abr + .9 * max(0, golpe(t, sus, 5, 26)), 3), hx=round(-150 * abr + 10 * math.sin(t * 7), 1), hy=round(-60 * abr - 24 * max(0, golpe(t, sus, 6, 18)), 1), hr=round(-12 * abr + st(t, [(0, 0), (12.5, 8), (13.6, -7), (T_GAL, 4), (T_GAL + .3, -4)]), 1), mx=round(kl(t, [(0, .8), (T_GAL, .8), (T_GAL + .15, -.6), (99, -.6)]), 2), co=round(.4 * math.sin(t * 6), 2)))
    if "ju" in MD:
        TA = [-2.80, 1.45, -3.62]; hit = punta([TA[0], 1.55, TA[2]], 66 + 180, .9, "ju", 246); arr = T_VEI - .30; g2 = T_VEI + .30
        pj(s, "ju", "ju", [-3.20, .35, -4.05], dict(rap=1.7, c=[(0, "k_aburrido"), (arr, "k_rabia"), (T_VEI + .02, "k_orgullo"), (T_ROB - .1, "k_rabia"), (T_GAL + .1, "k_asco"), (T_ERA, "k_aburrido"), (T_SUY + .2, "k_orgullo")], L=[(0, (-.36, 1.12)), (T_ROB - .08, (-.52, 1.30)), (T_ROB + .3, (-.46, 1.22)), (T_GAL, (-.54, 1.34)), (T_ERA, (-.32, 1.10))], R=[(0, (.38, 1.20)), (arr, (.46, 1.72)), (T_VEI - .05, hit), (T_VEI + .14, (.42, 1.40)), (g2 - .05, hit), (T_ROB, (.40, 1.24)), (T_SUY, (.44, 1.40)), (T_SUY + .22, hit)],
            le=[(0, -3), (arr, -7), (T_VEI, 7), (T_ROB, -4), (T_ERA, 2)], lk=[(0, (-.5, -.4)), (T_ROB, (-.6, -.5)), (T_ERA, (.3, -.3))], ti=[(0, 5), (arr, -6), (T_VEI, 6), (T_ROB, -6), (T_GAL, 5), (T_ERA, -4)], be=[(0, 0), (arr, -20), (T_VEI, 22), (T_ROB, 6)], imp=[(T_VEI, -.06), (g2, -.04)], b=[(T_VEI, T_VEI + .4)]), oR=O("mazo", .9, round(kl(t, [(0, 20), (arr, 20), (arr + .18, -50), (T_VEI - .02, 66), (T_VEI + .1, 60), (g2 - .1, 10), (g2, 66), (T_SUY, 40), (T_SUY + .2, 66)]), 1)), noContacto=1)
def f5_despacho(t, s):
    if not visto(t, T_V5 - .45, T_V6 + .9): return
    ax, az = -9.05, -3.55; pone = T_HUE - .22; cae = pone + .16; s.ex["desp"] = dict(huevo=round(kl(t, [(cae, .001), (cae + .30, .3), (cae + .42, .45), (T_V6 + .6, 1)]) if t > cae else 0, 3), fuego=1, sarten=1, serv=1)
    f = [ax, az]; lg = sent("al", .52); ap = anca([-8.16, 1.42, -3.2]); mano_ = math.sin(t * 15)
    pj(s, "al", "al", f, dict(rap=1.15, c=[(0, "k_orgullo"), (T_QUE, "k_pillo"), (T_PRU, "k_contento"), (T_DES - .1, "k_ido"), (T_DES + .35, "k_pillo"), (T_HUE - .05, "k_sorpresa"), (T_HUE + .22, "k_contento")],
        L=[(0, (-.42, .86)), (T_QUE - .1, (-.36, 1.0)), (T_DES - .1, (-.12, .98 + .02 * mano_)), (T_DES + .45, (-.40, .90)), (T_HUE, (-.44, 1.14)), (T_HUE + .3, (-.16, .98))], R=[(0, (.40, .88)), (T_QUE - .15, ap), (T_PRU - .1, anca([-8.10, 1.30, -3.2])), (T_PRU + .25, ap), (T_DES - .1, (.12, .98 - .02 * mano_)), (T_DES + .45, (.42, .92)), (T_HUE, (.50, 1.14)), (T_HUE + .3, (.18, 1.0))],
        le=[(0, -4), (T_QUE - .1, 5), (T_PRU, 2), (T_DES - .1, 4), (T_HUE - .1, 9), (T_HUE + .3, -3)], lk=[(0, (.3, 0)), (T_QUE - .1, (.9, .3)), (T_PRU + .2, (0, 0)), (T_DES, (.8, .1)), (T_HUE - .05, (.9, .1)), (T_HUE + .2, (.9, -.4))], ti=[(0, -4), (T_QUE, 6), (T_PRU + .2, -6), (T_DES, 5), (T_HUE, -5), (T_HUE + .3, 7)], be=[(0, -10), (T_QUE, 8), (T_DES, 14), (T_HUE, 24)], imp=[(T_PRU, .05), (T_HUE, .06), (T_DES, -.05)]), legs=lg, oR=O("dedo", .85, 84) if visto(t, T_QUE - .1, T_DES - .12) else None, noContacto=True)
    e = ss(pone - .45, pone - .02, t) * (1 - ss(pone, pone + .10, t)); po = golpe(t, pone + .02, 7, 20) if t > pone else 0; q = math.sin(t * 40) * .012 * e
    s.ch.append(gal("ga", [-7.75 + q, 1.62 + .05 * max(0, po), -3.45], 1.2, round(3 * math.sin(t * 2.3) * (1 - e), 2), 0, .3, cara="dormida" if e > .25 else "susto" if visto(t, pone, pone + .35) else "chulo", cart=1, al=round(.5 * e + .8 * max(0, po), 3), hx=round(-20 * e + 14 * math.sin(t * 1.9), 1), hy=round(46 * e - 60 * max(0, po), 1), hr=round(st(t, [(0, 0), (T_QUE, -7), (T_PRU, 6), (T_DES, -5), (T_HUE + .3, 9)]) + 6 * e, 1), pi=round(.6 * max(0, po), 2), mx=-1.3 if not visto(t, T_PRU, T_PRU + .5) else .6, co=round(e * 1.2 + .3 * math.sin(t * 5), 2)))
# ================= FRASES 6-7: sigue pintando, anochece, «Ratones» =================
VUE = [(T_SIG + .34 + .54 * j, j) for j in range(3)]      # botes vacíos que vuelan a la pila
PIL = [(.35, 0, -2.15), (.30, 0, -1.88), (.08, 0, -2.12), (.02, 0, -1.90), (.20, .30, -2.02), (-.02, .30, -1.98), (.10, .60, -2.0), (.22, 0, -1.62)]
def f6_preso(t, s):
    if not visto(t, T_V6 - .30, T_V8 + .7): return
    dor = T_NOC + .25; K = [(T_V6 - .4, -.72, -.62), (T_PIN + .15, -.72, -.62), (T_PIN + .55, -.36, -.62), (T_NOC + .1, -.36, -.62), (T_NOC + .7, .30, -.80), (T_V8, .30, -.80), (T_V8 + .7, .62, -1.25)]
    f, lg, w, k = va("pr", t, K, 120, 80); L, R = bra(w, .28, .84); y1 = lerp(1.50, .95, lin(T_V6 - .3, T_PIN + .1, t)); y2 = lerp(1.55, 1.00, lin(T_PIN + .5, T_NOC, t)); b = lambda j, y: punta([BX[j] - .012, y, -.05], -98); noche = t > dor + .3
    rac = any(a <= t < a + .15 for a in T_RAC); ag = 330 * ss(dor + .1, dor + .5, t) * (1 - ss(T_V7 + .02, T_V7 + .26, t))
    if ag > 4 and k < .1: lg = ago(ag)
    qr = math.sin((t - T_RAC[0]) * 2 * pi / .16) if visto(t, T_RAC[0], T_RAC[2] + .16) else 0; sil = t > T_V7
    pj(s, "pr", "pr", f, dict(rap=1.4, c=[(0, "k_chulo"), (T_PIN - .05, "k_deadpan"), (T_PIN + .55, "k_pillo"), (T_NOC - .1, "k_sospecha"), (dor, "k_pillo"), (T_V7 + .02, "k_susto"), (T_V7 + .55, "k_chulo"), (T_DIC + .35, "k_guinio")],
        L=[(0, (-.30, .84)), (VUE[0][0] - .16, (-.20, 1.0))] + [x for a, _ in VUE for x in ((a - .34, (-.34, .74)), (a - .16, (-.42, 1.02)), (a - .02, (-.46, 1.34)), (a + .20, (-.36, .98)))] + [(T_NOC, (-.30, 1.0)), (dor + .3, (-.12, .82 + .04 * qr)), (T_V7 + .05, (-.34, 1.16)), (T_V7 + .6, (-.24, .92))],
        R=[(0, b(1, y1)), (T_PIN + .14, (.40, 1.12)), (T_PIN + .50, b(2, y2)), (T_NOC + .04, (.34, .96)), (dor + .3, (.13, .80 - .05 * qr)), (T_V7 + .05, (.32, 1.10)), (T_V7 + .6, (.28, .82))],
        le=[(0, 5), (T_PIN, 9), (T_PIN + .3, -3), (T_PIN + .6, 6), (T_NOC, -4), (dor + .3, 6 + 3 * qr), (T_V7 + .04, -6), (T_V7 + .6, 3)], lk=[(0, (.8, 0)), (T_PIN - .1, (.7, -.4)), (T_PIN + .5, (.8, .2)), (T_NOC - .1, (-.8, 0)), (T_NOC + .15, (.8, 0)), (T_V7 + .05, (-.7, .1)), (T_V7 + .6, (.4, .5))], ti=[(0, -3), (T_PIN, 5), (T_PIN + .5, -4), (T_NOC, 7), (T_NOC + .3, -5), (T_V7 + .05, 6), (T_V7 + .6, -7)], be=[(0, 10), (T_PIN, 24), (T_PIN + .5, 8), (dor + .3, 34 + 10 * qr), (T_V7 + .05, -10)], imp=[(a, .04) for a, _ in VUE] + [(T_V7 + .05, .08)]), legs=lg, nuca=1 if visto(t, dor + .25, T_V7 + .02) else None, zBias=.30 if t < T_NOC + .3 else .02,
        oR=O("brocha", .74, -98 if t < T_NOC else -130, goteo=1, fl=.55) if t < dor + .12 else None, oL=O("bote", .85, round(kl(t, [(q_ - .26, 0), (q_, -24)]), 1), vacio=1) if (q_ := next((a for a, _ in VUE if a - .26 <= t < a), 0)) else None)
    if t < dor + .5 and t > dor + .1: pass
    n = 2 + sum(t >= a + .42 for a, _ in VUE)
    for a, j in VUE:
        if a <= t < a + .42:
            P = PIL[2 + j]; A = [f[0] - .02, 1.20, f[1] - .46]; q = arco(t, a, a + .42, A, [P[0], P[1] + .02, P[2]], .34); s.ch.append(bote("vu%d" % j, q[0], q[2], q[1], vacio=1)); s.ch[-1]["rot"] = round(-360 * lin(a, a + .42, t), 1)
        polvo(s, a + .42, [PIL[2 + j][0], PIL[2 + j][1], PIL[2 + j][2] + .1], .16, 4, 60 + j, .4, "#c9d2d6", .4)
    s.ex["pila"] = n
def f7_viejo(t, s):
    if not visto(t, T_NOC - .2, T_V10 + 1.3): return
    a = T_NOC - .1; sale = T_F9 + .15
    K = [(a, 3.6, 1.35), (T_RAC[0] - .1, -.10, 1.12), (T_VIE + .1, -.10, 1.12), (T_V8 - .05, .10, 1.30), (T_BA8 + .15, .14, 1.20), (T_PAR - .02, -.12, .56), (sale, -.12, .56), (sale + 1.2, 2.6, 1.3)]
    f, lg, w, k = va("gv", t, K, 110, 70); L, R = bra(w, .32, .80); dia = t > T_V8 + .25; mu = s.__dict__.get("mun"); tra = T_TRA - .05
    lz = [(0, (-.44, 1.14)), (T_RAC[0], (-.46, 1.24)), (T_RAC[1] + .05, (-.50, 1.44)), (T_V7, (-.48, 1.34)), (T_DIC + .1, (-.44, 1.02)), (T_F7, (-.42, .84)), (T_V8 + .04, anca([-.02, .30, 1.42])), (T_V8 + .40, (-.34, .80)), (T_EST + .3, (-.40, .96)), (T_PAR - .26, (-.52, 1.30))]
    if mu: lz += [(T_PAR - .06, anca(mu)), (T_F9 - .05, (-.42, .92))]
    lz += [(sale, L)]
    pj(s, "gv", "gv", f, dict(rap=1.35, c=[(0, "k_deadpan"), (T_RAC[0] + .04, "k_duda"), (T_RAC[2], "k_sospecha"), (T_V7 - .02, "k_deadpan"), (T_DIC + .15, "k_aburrido"), (T_VIE - .1, "k_pillo"), (T_V8 + .1, "k_deadpan"), (T_EST + .3, "k_preocupado"), (T_BA8 + .2, "k_susto"), (T_PAR + .1, "k_preocupado"), (T_V9 + .6, "k_miedo"), (T_BLA, "k_preocupado"), (T_F9 + .05, "k_alivio")],
        L=lz, R=[(0, R), (T_RAC[0], (.30, .92)), (T_V7, (.34, .74)), (T_DIC, (.26, .98)), (T_VIE, (.32, .72)), (T_V8 + .3, (.28, .86)), (T_EST + .3, (.24, 1.08)), (T_PAR - .1, (.36, 1.02)), (T_V9, (.28, 1.16)), (tra, (-.10, 1.12)), (T_BLA, (.02, 1.22)), (T_F9, (.30, .84)), (sale, R)],
        le=[(0, 2), (T_RAC[0], -3), (T_RAC[1] + .05, -7), (T_V7, 0), (T_DIC, 3), (T_VIE, -4), (T_V8 + .3, 1), (T_BA8, 3), (T_PAR - .1, -9), (T_V9 + .3, -4), (tra, -8), (T_F9, 3)], lk=[(0, (.1, 0)), (T_RAC[0] + .04, (-.8, .1)), (T_V7 - .04, (0, 0)), (T_VIE - .1, (-.7, .1)), (T_V8, (.3, .1)), (T_EST, (-.7, .1)), (T_PAR, (-.9, .1)), (T_V9 + .2, (-.8, .3)), (tra, (-.8, -.4)), (T_F9, (-.7, .2))],
        ti=[(0, 0), (T_RAC[0] + .05, -6), (T_V7, 0), (T_DIC + .1, 5), (T_VIE, -5), (T_V8 + .2, 0), (T_EST + .3, 6), (T_PAR, -6), (T_V9 + .4, 5), (tra, -4), (T_F9, 6)], be=[(0, 4), (T_RAC[1], -8), (T_V7, 2), (T_PAR - .05, -22), (T_V9 + .4, 12), (tra, -6), (T_F9, 0)], imp=[(T_RAC[0] + .04, .04), (T_PAR, .06), (T_BLA, .04)], b=[(T_V7, T_V7 + .80), (T_V9, T_F9)]), legs=lg, oL=O("farol", .8, round(5 * w + 5 * golpe(t, T_RAC[0], 3, 9), 1), **({"apagado": 1} if dia else {"fl": round(.5 + .5 * N(t * 9, 3), 2)})) if t < T_V8 + .32 else None)
    if lg is None and t < T_V8 + .8: s.ch[-1]["legIK"] = ago(250 * ss(T_V8 - .1, T_V8 + .2, t) * (1 - ss(T_V8 + .34, T_V8 + .7, t)) + 8)
    c = s.ch[-1]; h = c["_"]["L"]
    if t < T_V8 + .4 and isinstance(h, tuple): s.ex["farol"] = dict(p=r3([f[0] + .1, 1.0, f[1] + .1]), i=round(1 - ss(T_V8 - .2, T_V8 + .35, t), 3))
    if t >= T_V8 + .32: s.ch.append(ob("farS", "farol", [-.02, 0, 1.42], 1.5 * .8, 0, (0, 386), apagado=1))      # lo ha dejado en el suelo
# ================= FRASES 8-9: el alcaide y su traje blanco =================
def f8_alcaide(t, s):
    if not visto(t, T_V8 - .75, T_V10 + 1.0): return
    a = T_V8 - .7; sale = T_F9 + .10; K = [(a, 4.4, 1.55), (T_EST - .75, -.10, 1.55), (T_EST + .02, -1.55, .24), (T_PAR + .02, -1.55, .24), (T_V9 + .15, -1.74, .34), (sale, -1.74, .34), (sale + 1.0, -4.8, 1.0)]
    f, lg, w, k = va("al", t, K, 150, 80); L, R = bra(w, .40, .72); ace = kl(t, [(T_EST - .1, .52), (T_MA8 + .2, .22), (T_BA8 + .1, .07), (T_BA8 + .62, .004), (T_PAR, .003), (99, .003)]); toq = [BX[3] - .040 - ace, 1.20 - .05 * ace, .10]
    de = visto(t, T_EST - .1, T_F9); s.mun = None
    if t > T_PAR - .5: s.mun = punta([BX[3] - .044 - .36 * ss(T_PAR + .02, T_PAR + .5, t) + .02 * math.sin(t * 9), 1.20 + .06 * ss(T_PAR, T_PAR + .4, t), .10], 268 - 40 * ss(T_PAR, T_PAR + .3, t), .85, "al", 186 + 70)["q"]
    dd = punta(toq, 268, .85, "al", 186) if t < T_PAR + .02 else punta([BX[3] - .044 - .36 * ss(T_PAR + .02, T_PAR + .5, t), 1.20 + .06 * ss(T_PAR, T_PAR + .4, t), .10], 268 - 40 * ss(T_PAR, T_PAR + .3, t), .85, "al", 186)
    pj(s, "al", "al", f, dict(rap=1.15, c=[(0, "k_orgullo"), (T_EST - .5, "k_duda"), (T_EST + .3, "k_pillo"), (T_BA8, "k_ido"), (T_BA8 + .55, "k_contento"), (T_PAR + .04, "k_susto"), (T_V9 + .1, "k_rabia"), (T_TRA + .1, "k_sorpresa"), (T_BLA + .25, "k_miedo"), (T_F9 + .15, "k_orgullo")],
        L=[(0, L), (T_EST - .1, (-.40, .78)), (T_MA8, (-.34, .60)), (T_BA8, (-.42, .86)), (T_PAR + .05, (-.52, 1.24)), (T_V9 + .3, (-.40, .84)), (T_TRA + .1, (-.20, .80)), (T_BLA + .1, (-.10, .96)), (T_F9, (-.24, .74)), (sale, L)], R=[(0, R), (T_EST - .08, dd), (T_BLA + .1, (.16, .98)), (T_F9, (.30, .78)), (sale, R)],
        le=[(0, -2), (T_EST - .1, 4), (T_BA8, 8), (T_PAR + .04, -9), (T_V9 + .3, -2), (T_TRA + .1, 5), (T_BLA + .1, 2), (T_F9 + .1, -4)], lk=[(0, (-.2, .1)), (T_EST - .5, (.7, .1)), (T_EST + .3, (.8, .1)), (T_PAR + .04, (.9, .1)), (T_V9 + .1, (.8, .1)), (T_TRA + .15, (.2, -.8)), (T_F9 + .15, (-.8, .1))], ti=[(0, 3), (T_EST, -5), (T_BA8, 6), (T_PAR + .04, -8), (T_V9 + .3, 5), (T_TRA + .15, 9), (T_BLA + .2, -6), (T_F9 + .1, 3)], be=[(0, -8), (T_EST, 6), (T_BA8, 22), (T_PAR + .05, -26), (T_V9 + .4, 0), (T_TRA + .15, 26), (T_F9, -10)], imp=[(T_PAR + .03, .08), (T_TRA + .15, -.05), (T_BLA + .2, .06)]), legs=lg, oR=O("dedo", .85, round(88 - 40 * ss(T_PAR, T_PAR + .3, t), 1)) if visto(t, T_EST - .1, T_BLA + .08) else None)
def f8_pista(t, s):      # el bote cerrado y la brocha tiesa: la pintura está seca
    if t < T_V5 + .5: return
    for j, x in enumerate((.53, .57)): s.ch.append(bote("pz%d" % j, x, -.42, .47 * j, vacio=1))
    s.ch.append(bote("pt", .55, -.40, .94, tapa=1, tiesa=1))
    for c in s.ch[-3:]: c["zBias"] = .02
def f8_preso(t, s):
    if not visto(t, T_V8 + .7, T_V10 - .1): return
    pj(s, "pr", "pr", [.62, -1.25], dict(c=[(0, "k_chulo"), (T_EST + .4, "k_sospecha"), (T_BA8 + .1, "k_miedo"), (T_BA8 + .7, "k_panico"), (T_PAR + .1, "k_alivio"), (T_V9 + .5, "k_pillo"), (T_BLA, "k_guinio")], L=[(0, (-.26, .80)), (T_EST + .4, (-.30, 1.0)), (T_BA8 + .1, (-.14, 1.12)), (T_PAR + .2, (-.30, .84)), (T_V9 + .5, (-.24, 1.0))], R=[(0, (.28, .84)), (T_BA8, (.14, 1.14)), (T_PAR + .2, (.30, .80)), (T_V9 + .4, (.26, .98))], lk=[(0, (-.6, 0)), (T_V9 + .6, (-.4, .1))], ti=[(0, 4), (T_BA8, -5), (T_PAR + .1, 7), (T_V9 + .5, -6)], le=[(0, 0), (T_BA8, -6), (T_PAR + .1, 4)], imp=[(T_PAR + .1, -.06)]), zBias=.02)
# ================= FRASE 10: EL BARROTE DE GALLETA =================
T_CRAC = T_PT + .06; T_REB = T_F10 + .30; T_REB1 = T_REB + .72      # crac · empieza y acaba el rebobinado
def rejas(t, s):
    g = kl(t, [(T_BA10 + .45, 0), (T_F10 - 1.62, .40), (T_CRAC - .16, .62), (T_CRAC, 1)]) if t > T_BA10 + .45 else 0; r = 0
    if t > T_CRAC: r = kl(t, [(T_CRAC, .001), (T_CRAC + .30, .20), (T_CRAC + 1.0, .86), (T_REB - .1, 1.6), (T_REB, 1.6), (T_REB1, 0)])
    if t > T_REB1 - .25: g = lin(T_REB1 + .05, T_REB1 - .25, t)
    if t > T_REB1 + .05: g = r = 0
    if t > T_ROT: g = 1; r = kl(t, [(T_ROT, .001), (T_ROT + .5, .5), (T_ROT + 1.15, 1.6), (99, 1.6)])
    if visto(t, T_C1, T_C2): g = r = 0
    if g: s.ex["grieta"] = round(g, 3)
    if r > 0: s.ex["rotura"] = round(r, 3); s.ex["reja"] = dict(fe=0)
    if visto(t, T_REB1 + .05, T_ROT): n = kl(t, [(T_NO11, 0), (T_NO11 + .45, 0), (T_CUC + .3, .45), (T_CAD, .5), (T_TAP - .2, .55), (T_F11, .72), (T_V12 + .1, .78), (T_HI12, 1), (99, 1)]); s.ex["lupa"] = dict(n=round(n, 3), lim=round(ss(T_RAS - .1, T_RAS + .3, t) * (1 - ss(T_CAD - .1, T_CAD + .3, t)), 3))
    if t > T_DER: s.ex["derrumbe"] = round(kl(t, [(T_DER, .001), (T_DER + .55, .5), (T_DER + 1.35, 1.35), (T_DER + 2.2, 2.3), (99, 2.4)]), 3); s.ex["derrX"] = BX[0]; s.ex["reja"] = dict(fe=0)
    # sacudida, polvo y lascas del crac
    for c, k in ((T_CRAC, 1), (T_ROT, .7)):
        if visto(t, c, c + .1 + 1.3):
            sacude(s, c, 13 * k, 9 * k, .4); y = t - c; b = []
            for j in range(12):
                x0 = BX[1 + j % 3]; v = [(H(j, 3) - .5) * 1.7, .4 + 1.6 * H(j, 4), .25 + 1.2 * H(j, 5)]; yy = .5 + 1.5 * H(j, 6); w = y * .75; h = yy + v[1] * w - 4.9 * w * w
                if h > .02 and y < 1.3: b.append([round(x0 + v[0] * w, 3), round(h, 3), round(.04 + v[2] * w, 3), round(.010 + .014 * H(j, 7), 4), round(H(j, 8) * 6 + w * 9, 2), j])
            if b: s.fx.append(dict(t="lasca107", b=b))
        for j, (dx, d) in enumerate(((-.34, .62), (0, .72), (.34, .58), (.1, .95))): polvo(s, c + d, [BX[2] + dx, .06, .16], .34 * k, 7, 80 + j, .95, "#e6c9b4", .50)
        polvo(s, c + .02, [BX[2], 1.28, .06], .26 * k, 6, 90, .6, "#f0d3bd", .55)
T_ROT = T_HIZ - .02; T_DER = T_QUE18 - .10
def f10_preso(t, s):      # frases 10, 11 y 12: agarra, parte, rasca, tapa y sale
    if not visto(t, T_V10 - .10, T_F12 + .02): return
    tab = visto(t, T_REB - .05, T_ROT); c1 = T_CRAC; x0 = BX[2]
    K = [(T_V10 - .1, .62, -1.25), (T_V10 + .10, .62, -1.25), (T_AGA - .28, x0 + .01, -.72), (c1, x0 + .01, -.72), (c1 + .24, x0 - .12, -.80), (T_REB, x0 - .06, -.74), (T_REB1 - .1, .10, -.90), (T_V12 - .1, .04, -.90), (T_V12 + .45, x0 + .01, -.72), (T_ROT - .02, x0 + .01, -.70), (T_ROT + .20, x0 + .03, -.40), (T_ROT + 1.10, x0 - .10, .85), (99, x0 - .10, .85)]
    f, lg, w, k = va("pr", t, K, 120, 90); L, R = bra(w, .28, .84); bar = lambda dx, y, z=.02: anca([x0 + dx, y, z]); te = math.sin(t * 47) * ss(T_BA10 + .4, c1 - .1, t) * (t < c1)
    # frase 11: la cuchara sube y baja; la brocha baja despacio
    ra = lambda t: 1.17 + .07 * math.cos((t - T_RAS) * 2 * pi / .34); cu = punta([x0 - .012, ra(t), .0], 270, .85, "pr", 225); yb = lerp(1.30, 1.07, lin(T_MA11 - .05, T_F11 + .1, t)); br = punta([x0 - .012, yb, .0], -100)
    noc = visto(t, T_REB1 - .05, T_CAD - .12); dia = visto(t, T_CAD - .12, T_V12 + .02)
    ti_ = lambda a: golpe(t, a, 6, 16)
    c = pj(s, "pr", "pr", f, dict(rap=1.35,
        c=[(0, "k_deadpan"), (T_V10 + .45, "k_sospecha"), (T_AGA - .15, "k_pillo"), (T_BA10 - .1, "k_duda"), (T_BA10 + .42, "k_esfuerzo"), (c1, "k_sorpresa"), (T_COM + .25, "k_deadpan"), (T_GLL + .12, "k_chulo"), (T_F10 + .1, "k_orgullo"), (T_REB1 - .1, "k_sospecha"), (T_RAS, "k_pillo"), (T_HIE + .2, "k_sospecha"), (T_CUC + .2, "k_chulo"), (T_CAD, "k_contento"), (T_MA11 + .2, "k_chulo"), (T_TAP + .3, "k_deadpan"), (T_P11 + .1, "k_guinio"), (T_V12 + .1, "k_duda"), (T_ABR - .1, "k_esfuerzo"), (T_HI12 - .1, "k_aburrido"), (T_HI12 + .4, "k_pillo"), (T_ROT, "k_contento"), (T_P12 - .1, "k_orgullo"), (T_P12 + .35, "k_sospecha")],
        L=[(0, L), (T_AGA - .30, (-.30, .96)), (T_BA10 - .18, bar(-.02, 1.02)), (c1 - .02, bar(-.02, 1.0)), (c1 + .04, (-.46, 1.26)), (T_COM + .30, (-.34, .84)), (T_GLL, (-.24, 1.0)), (T_GLL + .35, (-.32, .76)), (T_REB1, (-.26, .90)), (T_HIE, (-.32, 1.08)), (T_CUC, (-.24, .92)), (T_CAD, (-.32, .78)), (T_TAP, (-.26, .98)), (T_V12 + .40, bar(-.34, 1.18)), (T_ABR + .30, bar(-.34, 1.26)), (T_HI12 - .1, (-.36, .82)), (T_ROT - .22, (-.40, 1.10)), (T_ROT + .02, (-.52, 1.14)), (T_ROT + .5, L), (T_P12 + .1, (-.34, .92))],
        R=[(0, R), (T_AGA - .02, bar(0, 1.30)), (T_AGA + .30, (.28, 1.16)), (T_AGA + .44, bar(.02, 1.36)), (T_AGA + .58, (.30, 1.20)), (T_BA10 - .02, bar(0, 1.38)), (c1 - .02, bar(0, 1.38 + .02 * te)), (c1 + .04, (.44, 1.30)), (T_COM + .22, (.40, 1.06)), (T_GLL - .08, (.42, 1.34)), (T_GLL + .30, (.38, 1.12)), (T_REB, (.36, 1.26)), (T_REB1 - .14, (.42, 1.16)), (T_REB1 + .1, cu if noc else br), (T_CAD - .12, (.34, .92)), (T_MA11 - .15, br), (T_V12 - .02, (.34, 1.0)), (T_V12 + .40, bar(.34, 1.18)), (T_ABR + .30, bar(.34, 1.26)), (T_HI12 - .1, (.36, .84)), (T_ROT - .22, (.30, 1.24)), (T_ROT, bar(0, 1.34, .08)), (T_ROT + .5, R), (T_P12 + .1, (.36, 1.04))],
        le=[(0, 4), (T_AGA - .35, -1), (T_AGA + .30, 1.5), (T_BA10 + .4, -1 + 1.0 * te), (c1 - .12, -2 + 1.2 * te), (c1 + .02, 7), (T_COM + .3, 0), (T_REB, -3), (T_REB1, 5), (T_HIE + .2, 7), (T_CAD, -3), (T_MA11, 6), (T_F11, -4), (T_ABR - .12, -3), (T_ABR + .20, 2), (T_ABR + .36, -4), (T_HI12 - .1, 0), (T_ROT, 9), (T_ROT + .6, -2), (T_P12 + .1, 3)],
        lk=[(0, (.1, .1)), (T_V10 + .45, (-.8, 0)), (T_V10 + .85, (.8, 0)), (T_AGA - .1, (.2, .1)), (T_BA10 + .3, (.1, .3)), (c1 + .02, (.7, .3)), (T_COM + .25, (.7, -.1)), (T_GLL + .15, (0, 0)), (T_REB, (.6, 0)), (T_REB1, (.8, .1)), (T_HIE, (-.7, 0)), (T_HIE + .5, (.8, .1)), (T_CAD, (.7, .4)), (T_MA11 + .4, (.8, .2)), (T_TAP + .3, (.8, -.3)), (T_P11 + .1, (0, 0)), (T_V12, (.4, .3)), (T_HI12, (0, 0)), (T_HI12 + .4, (.3, .2)), (T_ROT + .4, (-.6, -.3)), (T_P12, (0, .1)), (T_P12 + .35, (-.9, 0))],
        ti=[(0, 3), (T_V10 + .5, -6), (T_V10 + .9, 6), (T_AGA + .30, 4), (T_BA10 + .4, -2), (c1 + .02, 8), (T_COM + .3, 0), (T_REB, 5), (T_REB1, -5), (T_HIE, 6), (T_CUC, -4), (T_CAD, 6), (T_TAP, -5), (T_P11 + .1, 8), (T_ABR, -6), (T_ABR + .4, 6), (T_HI12, -4), (T_ROT, 7), (T_P12, -6)], be=[(0, 6), (T_AGA + .3, 6), (T_BA10 + .4, -8), (c1 + .02, 18), (T_COM + .3, 0), (T_REB1, 14), (T_CAD, -6), (T_MA11, 14), (T_ABR - .1, -10), (T_ABR + .2, 6), (T_ABR + .36, -12), (T_HI12, 6), (T_ROT, 20), (T_P12, -8)],
        imp=[(T_AGA, -.03), (T_BA10 - .02, .04), (c1 + .02, .10), (T_GLL + .02, -.05), (T_ABR, -.05), (T_ABR + .38, -.06), (T_ROT + .05, -.06)]), legs=lg, zBias=.02,
        oR=O("barrote", .85, round(kl(t, [(c1, 4), (c1 + .15, 34), (T_COM + .3, 14), (T_GLL, -22), (T_GLL + .4, 10), (T_REB, 6), (T_REB1 - .1, 0)]), 1), l=350, boca=1) if visto(t, c1 + .02, T_REB1 - .10) else O("cuchara", .85, 90) if visto(t, T_REB1 + .08, T_CAD - .15) else O("brocha", .74, -100, goteo=1, fl=.5) if visto(t, T_CAD + .02, T_V12 + .02) else None)
    # la mano que agarra, por DELANTE del barrote (el cuerpo queda detrás)
    if visto(t, T_AGA - .05, c1 + .01):
        d = copy.deepcopy(c); d.update(id="prb", zBias=1.2, soloB="R", noContacto=1, sinSil=1, somP=0); d["_"]["rap"] = 1.35; c["sinB"] = "R"; s.ch.append(d)
    if visto(t, T_V12 + .36, T_HI12 - .12):      # el tirón: las dos manos por delante de los barrotes 1 y 3
        for q in "LR": d = copy.deepcopy(c); d.update(id="pr" + q, zBias=1.2, soloB=q, noContacto=1, sinSil=1, somP=0); s.ch.append(d)
        c["sinB"] = "LR"
    if visto(t, T_RAS - .15, T_CUC + .35):      # limaduras que caen de la cuchara
        y = ra(t); s.fx.append(dict(t="lasca107", col="#c9d3da", col2="#8d99a4", tin="#2a3038", b=[[round(x0 - .03 + (H(j, 1) - .5) * .10, 3), round(1.20 - u * .75 * (.5 + u), 3), round(.05 + .05 * H(j, 2), 3), .008 + .006 * H(j, 3), round(u * 9 + j, 2), j] for j in range(9) for u in [((t * 1.5 + H(j, 5)) % 1)]]))
    if visto(t, T_GLL - .02, T_GLL + .7):
        y = t - T_GLL + .02; h = [f[0] + .42, 1.52, f[1] + .1]; s.fx.append(dict(t="lasca107", b=[[round(h[0] + (H(j, 1) - .3) * .7 * y, 3), round(h[1] + .5 * H(j, 2) * y - 3.6 * y * y, 3), h[2], .010 + .010 * H(j, 3), round(j + y * 12, 2), j] for j in range(9) if h[1] - 3.6 * y * y > .05]))
# ================= FRASES 13-17: la puerta de la calle =================
XF = -13.42; LL = [-13.90, 1.15, .72]; T_GOL = T_HI13 - .16      # clonc
def corre(t): return camino(t, [(T_F12, BX[2] - .10, .85), (T_V13 - .12, -.95, .72), (T_V13 + .55, -3.4, .95), (T_GOL, XF, 1.25), (T_GOL + .34, XF + .42, 1.12), (T_DET + .1, XF + .36, 1.02), (T_V14 + .1, XF + .36, 1.0), (T_V14 + .5, XF + .30, .84), (99, XF + .30, .84)])
def f13_preso(t, s):
    if t < T_F12 + .02 or visto(t, T_C1, T_C2): return
    g = T_GOL; ent = T_DEV + .95; sal = T_BAS - .1
    if t < T_C1: f, d, v, vx = corre(t); lg, w, b, k = anda("pr", d, v, vx, 300, 230); lg = lg if k > .08 else None
    else: f, lg, w, k = va("pr", t, [(T_C2, XF + .42, 1.86), (T_V16 + .4, XF + .42, 1.90), (sal, XF + .42, 1.86), (sal + .35, XF + .2, 1.45), (sal + 1.7, -16.3, 1.35)], 130, 90)
    L, R = bra(w, .34, 1.0, .2); nu = visto(t, T_V13 + .26, g + .10) or visto(t, T_SUE + .12, T_LLA - .06) or t > sal + .12; q = math.sin(t * 31) * .012 * visto(t, T_SUE, T_C1); po = golpe(t, g, 7, 21) if t > g else 0
    gg = visto(t, ent, 99); ab = (-.20, .92 + .02 * math.sin(t * 4)), (.24, .86 + .02 * math.sin(t * 4 + 1))
    pj(s, "pr", "pr", [f[0], f[1]], dict(rap=1.35, c=[(0, "k_sospecha"), (T_V13 - .1, "k_contento"), (g, "k_mareo"), (g + .62, "k_asco"), (T_DET, "k_duda"), (T_SUE + .05, "k_susto"), (T_LLA - .05, "k_panico"), (T_V14 + .10, "k_miedo"), (T_VI14 + .1, "k_sorpresa"), (T_C2, "k_preocupado"), (T_AB16 + .25, "k_sorpresa"), (T_DEV + .30, "k_duda"), (T_G16 - .15, "k_sorpresa"), (ent, "k_llanto"), (T_YA, "k_contento"), (T_YA + .7, "k_alivio")],
        L=[(0, L), (g - .10, (-.36, 1.36)), (g + .02, (-.44, 1.50)), (g + .32, (-.10, 1.18)), (g + .70, (-.16, 1.06)), (T_DET + .05, (-.34, .84)), (T_SUE, (-.24, 1.14)), (T_LLA, (-.20, 1.26)), (T_V14 + .12, (-.34, 1.44)), (T_VI14 + .2, (-.28, 1.30)), (T_C2, (-.30, .84)), (T_AB16 + .3, (-.36, 1.16)), (T_DEV, (-.28, .92)), (T_G16 - .1, (-.40, 1.20)), (ent - .22, (-.42, 1.05)), (ent, ab[0]), (sal + .3, (-.18, 1.0))], R=[(0, R), (g - .10, (.36, 1.36)), (g + .02, (.46, 1.48)), (g + .30, (.30, 1.0)), (g + .62, (.10, 1.20)), (T_DET, (.30, .90)), (T_SUE, (.22, 1.10)), (T_LLA, (.18, 1.24)), (T_V14 + .12, (.32, 1.46)), (T_VI14 + .2, (.30, 1.24)), (T_C2, (.28, .90)), (T_AB16 + .3, (.32, 1.10)), (T_DEV, (.24, .84)), (T_G16 - .1, (.44, 1.16)), (ent - .22, (.50, 1.02)), (ent, ab[1]), (sal + .3, (.20, 1.0))],
        le=[(0, -4), (T_V13, -10), (g, 0), (g + .1, 10), (g + .5, -4), (T_DET, 3), (T_SUE, -5), (T_LLA, 6), (T_V14 + .1, 9), (T_VI14 + .3, 2), (T_C2, 0), (T_AB16 + .3, 6), (T_G16 - .1, -7), (ent, 3), (T_YA, -5), (sal, 0)], lk=[(0, (-.8, 0)), (T_V13, (-.8, .1)), (g + .1, (0, 0)), (g + .62, (.6, -.2)), (T_DET, (-.5, .2)), (T_SUE + .02, (-.7, .2)), (T_LLA, (-.6, .1)), (T_V14, (-.8, .1)), (T_C2, (.6, 0)), (T_AB16 + .25, (.9, .1)), (T_DEV + .3, (.5, -.3)), (T_G16, (.6, -.2)), (ent, (.3, -.7)), (T_YA, (.6, .1)), (T_YA + .7, (.2, -.6))],
        ti=[(0, 3), (T_V13, -4), (g + .06, 12), (g + .3, -9), (g + .62, 6), (T_DET, -6), (T_LLA, 5), (T_V14 + .1, -7), (T_VI14 + .2, 5), (T_C2, 3), (T_AB16 + .3, -6), (T_DEV + .3, 7), (T_G16, -5), (ent, 10), (T_YA, -8), (T_YA + .7, 9), (sal + .1, 0)], be=[(0, -10), (T_V13, -16), (g + .02, 26), (g + .4, -8), (T_SUE, 8), (T_LLA, -16), (T_C2, 6), (T_AB16 + .3, -10), (ent, 14), (sal, 0)], imp=[(g + .01, -.16), (T_SUE + .04, .06), (T_LLA, -.05), (T_V14 + .1, .08), (T_AB16 + .28, .05), (T_G16 - .1, .06), (ent + .02, -.06)]), legs=lg, air=.05 * max(0, po) if visto(t, g, g + .4) else 0, nuca=1 if nu else None)
    if gg:      # la gallina en sus brazos; de espaldas, asoma por encima del hombro
        _, F_, _, _, _, r_ = ejes(CAM); de = ss(sal + .02, sal + .30, t); y = lerp(.58, .86, de) + .02 * math.sin(t * 4.6); s.ch.append(gal("ga", [f[0] - .04 * F_[0] + .08 * r_[0], y, f[1] - .04 * F_[2] + (.08 - .30 * de) * r_[2]], 1.2, round(4 * math.sin(t * 2.7), 2), zb=.3, cara="guapa" if t < T_YA + .3 or t > T_BAS + .4 else "chulo", sinpatas=1, hx=round(-120 + 20 * math.sin(t * 3), 1), hy=-40, hr=round(-10 + 6 * math.sin(t * 2.1), 1), al=round(.8 * max(0, golpe(t, ent, 4, 20)), 3), mx=-.3))
    if visto(t, g, g + .5): sacude(s, g, 16, 7, .4); polvo(s, g + .02, [XF - .25, 1.7, 1.2], .22, 5, 120, .5, "#d5dcde", .5)
def f13_viejo(t, s):
    if t < T_V14 - .22 or visto(t, T_C1, T_C2): return
    ga = T_DEV - .05; sac = T_G16 - .32; ent = T_DEV + .95
    if t < T_C1: K = [(T_V14 - .25, -12.55, 2.75), (T_V14 + .22, -12.62, 1.80), (99, -12.62, 1.76)]
    else: K = [(T_C2, -13.30, 1.14), (T_AB16 + .45, -13.30, 1.14), (T_DEV - .05, -12.95, .98), (T_F17 + .3, -12.95, .98), (T_F17 + 1.2, -12.6, 1.1)]
    f, lg, w, k = va("gv", t, K, 100, 60); gi = ss(T_V16 + .02, T_AB16 + .12, t); ce = anca([LL[0] + .30, LL[1] - .02, LL[2] - .02]); q = 14 * math.sin(t * 8) * (.4 + math.exp(-max(0, t - T_V14) * 2))
    capa = ss(ga, ga + .28, t) * (1 - ss(ent, ent + .4, t)); hm = [f[0] + .10, .95, f[1] + .26]      # donde coge la gallina
    _, F_, _, _, _, r_ = ejes(CAM); gp = lambda u: [lerp(f[0] - .03 * F_[0], XF + .42 - .04 * F_[0], u), lerp(.42, .58, u) + .16 * hop(u), lerp(f[1], 1.86 + .08 * r_[2], u)]
    u = ss(sac + .12, ent, t); G = gp(u); ma = lambda d: anca([G[0], G[1] + .30, G[2] + d * r_[2]])
    pj(s, "gv", "gv", f, dict(rap=1.2, c=[(0, "k_sospecha"), (T_V14 + .25, "k_deadpan"), (T_VI14 + .1, "k_pillo"), (T_C2, "k_deadpan"), (T_AB16 + .2, "k_aburrido"), (ga, "k_sospecha"), (T_G16 - .1, "k_pillo"), (ent + .1, "k_deadpan"), (T_YA + .1, "k_aburrido"), (T_BAS - .05, "k_deadpan"), (T_BAS + .35, "k_guinio")],
        L=[(0, (-.30, .84)), (T_VI14, (-.34, .72)), (T_C2, (-.32, .80)), (ga, (-.16, .92)), (sac, ma(-.20)), (ent + .02, (-.42, 1.02)), (ent + .35, (-.32, .78)), (T_YA, (-.28, 1.0)), (T_BAS, (-.34, .82)), (T_F17, (-.26, .92))], R=[(0, (.40, .90)), (T_V14 + .22, (.40, 1.26)), (T_VI14 + .15, (.44, 1.08)), (T_C2, ce if t < T_AB16 + .42 else (.36, .92)), (T_AB16 + .42, (.36, .92)), (ga, (.18, .90)), (sac, ma(.18)), (ent + .02, (.10, 1.06)), (ent + .35, (.32, .76)), (T_V17 + .3, (.36, 1.02)), (T_YA + .4, (.28, .82)), (T_BAS, (.36, 1.10)), (T_F17 - .1, (.30, .80))],
        le=[(0, 5), (T_V14 + .25, -2), (T_C2, 7), (T_AB16, 10), (ga, -4), (sac, 3), (ent - .2, -9), (ent + .2, 1), (T_YA, -3), (T_BAS, 3)], lk=[(0, (.7, 0)), (T_VI14 + .1, (.5, .1)), (T_C2, (.7, -.1)), (T_AB16 + .3, (-.5, .1)), (ga, (-.2, -.6)), (T_G16 - .1, (-.7, -.1)), (T_V17 - .05, (-.7, .1)), (T_YA, (0, 0)), (T_BAS - .05, (-.7, .1)), (T_BAS + .35, (-.6, .1))],
        ti=[(0, 5), (T_V14 + .25, -5), (T_VI14 + .2, 4), (T_C2, -6), (T_AB16 + .1, 6), (ga, 7), (sac, -4), (ent, -7), (T_V17, 0), (T_YA, 5), (T_BAS, -5), (T_BAS + .4, 7)], be=[(0, 4), (T_V14 + .2, -8), (T_C2, 10), (ga, 12), (ent, -14), (T_V17, 2), (T_YA, -6), (T_BAS, 5)], imp=[(T_V14 + .24, -.05), (T_AB16 + .10, -.05), (ent, -.04), (T_BAS + .1, .04)], b=[(T_V17, T_F17)]), legs=lg, capa=round(capa, 3), sinllaves=1,
        oR=O("llaves", .8, round(lerp(q, 60, 0) if t < T_C1 else 0, 1), m=round(q if t < T_C1 else 6 * math.sin(t * 6), 1)) if t < ga - .02 else None)
    if t > T_C2 and visto(t, sac - .16, ent): s.ch.append(gal("ga", G, 1.2, round(8 * hop(u), 2), zb=.3 if u > .02 else .3, cara="susto" if t < T_G16 - .05 else "guapa", sinpatas=1, al=round(.7 * hop(ss(sac, ent, t)), 3), hx=round(-90 * u, 1), hy=round(lerp(90, -20, ss(sac - .16, sac + .2, t)), 1), hr=-6, mx=.2))
def puerta(t, s):
    if t > T_SUE - .35 and t < T_C1: s.ex["sombraV"] = dict(op=round(ss(T_SUE - .30, T_SUE + .25, t) * (1 - ss(T_V14, T_V14 + .5, t)), 3), z=round(kl(t, [(T_SUE - .3, 2.3), (T_LLA, 1.55), (T_V14 + .3, 1.35)]), 3), k=round(kl(t, [(T_SUE - .3, .8), (T_LLA, 1.0), (T_V14, 1.12)]), 3), m=round(16 * math.sin(t * 8.5), 1))
    if t > T_C2: s.ex["calle"] = round(kl(t, [(T_AB16 + .16, 0), (T_AB16 + .85, .85), (T_DEV + .6, 1), (99, 1)]), 3)
# ================= FRASE 15: aquel día =================
def f15(t, s):
    if not visto(t, T_C1, T_C2): return
    u = t - T_C1; y = kl(t, [(T_C1, 1.42), (T_C1 + .35, 1.42), (T_P15 + .10, 1.16)]) if t < T_P15 + .25 else 1.16; q = [BX[3] + .040, y, .06]
    x15 = .56; f, lg, w, k = va("gv", t, [(T_C1, x15, .50), (99, x15, .50)])
    pj(s, "gv", "gv", f, dict(rap=1.25, c=[(0, "k_deadpan"), (T_P15 - .3, "k_sospecha"), (T_P15 + .35, "k_duda"), (T_SEC - .22, "k_sorpresa"), (T_SEC + .22, "k_deadpan"), (T_F15 - .10, "k_pillo")],
        L=[(0, punta(q, 92, .9, "gv", 186) if t < T_P15 + .25 else (-.30, 1.2)), (T_P15 + .22, (-.44, 1.24)), (T_SEC + .1, (-.46, 1.30)), (T_F15 - .08, (-.34, 1.02))], R=[(0, (.30, .80)), (T_P15, (.26, .98)), (T_SEC, (.34, .78)), (T_F15 - .1, (.28, .92))], le=[(0, -6), (T_P15 + .2, 2), (T_SEC - .2, 5), (T_F15 - .1, -4)], lk=[(0, (-.8, .1)), (T_P15 - .3, (-.8, -.3)), (T_P15 + .3, (-.8, .1)), (T_SEC + .2, (-.2, 0)), (T_F15 - .1, (-.8, .1))], ti=[(0, -5), (T_P15, 4), (T_SEC - .2, -7), (T_SEC + .25, 0), (T_F15 - .1, 6)], be=[(0, 10), (T_P15 + .25, -10), (T_SEC + .2, 4)], imp=[(T_SEC - .2, .06)]), legs=lg, oL=O("dedo", .9, round(kl(t, [(T_P15 + .18, -88), (T_P15 + .42, -14), (99, -8)]), 1)) if t < T_F15 - .06 else None)
    pj(s, "pr", "pr", [.62, -1.25], dict(c=[(0, "k_miedo"), (T_P15 + .3, "k_panico"), (T_SEC + .25, "k_preocupado"), (T_F15 - .1, "k_contento")], L=[(0, (-.18, 1.1)), (T_P15 + .3, (-.12, 1.2)), (T_SEC + .3, (-.26, .9))], R=[(0, (.18, 1.12)), (T_P15 + .3, (.12, 1.22)), (T_SEC + .3, (.26, .88))], lk=[(0, (-.7, 0))], ti=[(0, 4), (T_P15 + .2, -5), (T_SEC + .3, 6)], le=[(0, 0), (T_P15 + .3, -5), (T_SEC + .3, 3)]), zBias=.02)
# ================= FRASE 18: el alcaide se queda con la reja en la mano =================
def f18(t, s):
    if t < T_F17 - .1: return
    a = T_F17 + .10; K = [(a, -8.5, -.9), (a + .32, -8.45, .55), (a + .75, -7.2, .90), (T_AG18 - .55, -3.7, .85), (T_AG18 + .10, -1.66, .50), (T_DER, -1.66, .50), (T_DER + .35, -1.80, .62), (99, -1.80, .62)]
    f, lg, w, k = va("al", t, K, 210, 110); L, R = bra(w, .40, .74); g = T_AG18 + .12; bar = lambda y, d=0: anca([BX[0] - .02 - d, y, .05]); te = math.sin(t * 44) * visto(t, T_RE18 + .35, T_DER); cae = t - T_DER
    pj(s, "al", "al", f, dict(rap=1.2, c=[(0, "k_contento"), (a + .7, "k_chulo"), (T_AL18 + .1, "k_orgullo"), (g - .1, "k_rabia"), (T_RE18 + .05, "k_sospecha"), (T_RE18 + .36, "k_esfuerzo"), (T_DER + .02, "k_ido"), (T_ELL - .1, "k_sorpresa"), (T_MA18 + .05, "k_miedo"), (T_F18 + .1, "k_panico"), (T_V19 + .4, "k_hierve")],
        L=[(0, (-.42, .86)), (a + .7, (-.44, .98)), (T_AL18, (-.40, .84)), (g + .1, (-.46, .92)), (T_RE18 + .2, (-.40, 1.02)), (T_DER + .1, (-.52, 1.14)), (T_ELL, (-.44, .82)), (T_MA18, (-.50, 1.10)), (T_F18 + .1, (-.30, 1.36))], R=[(0, R), (g - .06, bar(1.34)), (T_RE18 + .34, bar(1.34, .02 + .01 * te)), (T_DER, bar(1.34, .10)), (T_DER + .10, (.50, 1.16)), (T_ELL - .1, (.46, 1.30)), (T_MA18, (.42, 1.10)), (T_F18, (.48, 1.36)), (T_V19 + .3, (.44, 1.0))],
        le=[(0, -4), (T_AL18, 5), (g, 8), (T_RE18 + .3, -8 + 1.4 * te), (T_DER + .04, -13), (T_DER + .35, 3), (T_ELL, 6), (T_MA18 + .1, -4), (T_F18 + .1, -7)], lk=[(0, (.5, .1)), (a + .7, (.2, 0)), (T_AL18, (.8, .1)), (g, (.8, .2)), (T_RE18 + .3, (.7, .1)), (T_DER + .05, (.8, .3)), (T_ELL - .1, (.7, .1)), (T_MA18 + .05, (0, 0)), (T_F18 + .1, (.7, -.4)), (T_V19 + .3, (.8, .1))],
        ti=[(0, 4), (a + .7, -4), (T_AL18, 5), (g, -6), (T_RE18 + .3, 4), (T_DER + .05, -10), (T_ELL - .1, 7), (T_MA18, -5), (T_F18 + .1, 6)], be=[(0, -10), (T_AL18, 6), (g, 14), (T_RE18 + .35, -20), (T_DER + .05, -30), (T_ELL, 12), (T_MA18 + .1, -6)], imp=[(g + .02, -.05), (T_DER + .06, .09), (T_MA18 + .05, .06)]), legs=lg, serv=1, oL=O("sarten", .9, round(104 + 8 * w + 14 * golpe(t, T_DER, 3, 10), 1)), oR=O("barrote", .9, round(kl(t, [(T_DER, 0), (T_DER + .2, 26), (T_ELL, 8), (T_MA18, -12), (T_F18, 16), (99, 4)]), 1), l=420, boca=1) if t >= T_DER + .02 else None)
    if t > T_DER:
        for j in range(5): polvo(s, T_DER + .45 + .22 * j, [-1.2 + .52 * j, .06, .20], .38, 7, 140 + j, 1.0, "#e6c9b4", .5)
# ================= FRASE 19: toda la cárcel pide pintura =================
CEL = [(3.2, "p1", 0, 0, 0), (6.4, "p2", .35, 0, 0), (9.6, "p3", .80, 0, .20), (12.8, "p1", 1.10, 0, 0)]
def f19(t, s):
    if t < T_RE18: return
    for j, (x, c_, d, op, y0) in enumerate(CEL):      # op = celda de enfrente (z 2,6)
        a = T_V19 + .16 + d; z = 3.02 if op else -.42; sa = back(lin(a, a + .30, t), 1.6); q = math.sin(t * 9 + j * 2) * .04 * lin(a + .2, a + .5, t); la = "R" if not op else "L"; o_ = "L" if la == "R" else "R"; h = [x - .40, 1.12 + q, lerp(3.0, 2.24, sa)] if op else [x + .53, 1.12 + y0 * .5 + q, lerp(-.36, .36, sa)]; sg = 1 if la == "R" else -1
        P_ = {la: [(0, (sg * .26, .84)), (a - .08, (sg * .30, 1.04)), (a, anca(h))], o_: [(0, (-sg * .26, .84)), (a + .1, (-sg * .32, 1.24)), (a + .55, (-sg * .36, 1.46)), (a + 1.0, (-sg * .28, 1.20)), (a + 1.4, (-sg * .38, 1.46)), (a + 1.9, (-sg * .30, 1.16))]}
        for v in (0, 1):      # el cuerpo detrás de los barrotes; el brazo que sale, por delante
            pj(s, c_, "c%d%s" % (j, "b" * v), [x + (.19 if not op else -.05), y0, z] if y0 else [x + (.19 if not op else -.05), z], dict(rap=1.3, c=[(0, "k_sospecha"), (a - .1, "k_contento"), (T_PID + .13 * j, "k_pillo"), (T_P19 + .1 * j, "k_carcajada")], le=[(0, 0), (a, 6 * sg), (a + .6, 0), (a + 1.1, 7 * sg)], lk=[(0, (-.5, 0)), (a, (-.6, .1)), (a + .9, (.2, 0))], ti=[(0, 4), (a, -7), (a + .5, 6), (a + 1.0, -6), (a + 1.5, 5)], be=[(0, 4), (a, -14), (a + .8, 6)], imp=[(a, .06), (a + .7, -.05)], **P_), legs=quieta(c_, t, j), **(dict(zBias=1.2, soloB=la, noContacto=1, sinSil=1, somP=0, **{"o" + la: O("bote", .85 * 1.52 / MD[c_][0], round(9 * math.sin(t * 9 + j * 2 - .8) * lin(a + .1, a + .4, t), 1), vacio=1)}) if v else dict(zBias=0, sinB=la)))
# ================= CÁMARA =================
A1 = V8((-3.70, 1.46, -1.22), (-1.10, 1.22, -.36), 48); A2 = V8((-3.50, 1.42, -1.44), (-1.04, 1.18, -.46), 50)
B1 = V8((-3.30, 1.50, 1.80), (-.32, 1.26, .62), 53); B2 = V8((-2.98, 1.48, 2.02), (.10, 1.24, 1.20), 55)
C1 = V8((-3.80, 1.50, .72), (-3.80, 1.26, -3.0), 54); C2 = V8((-3.95, 1.46, .36), (-3.84, 1.24, -3.0), 53)
D1 = V8((-8.62, 1.50, .42), (-8.50, 1.24, -3.4), 54); D2 = V8((-8.34, 1.48, .12), (-8.36, 1.28, -3.4), 54)
E1 = V8((-3.95, 1.45, -1.12), (-.62, 1.20, -.72), 46); E2 = V8((-3.55, 1.42, -1.22), (-.48, 1.18, -.66), 46)
F1 = V8((-2.85, 1.48, 1.95), (-.06, 1.28, .86), 51); F2 = V8((-2.45, 1.46, 1.85), (.04, 1.28, .80), 48)
G1 = V8((-3.60, 1.46, 2.12), (-.74, 1.26, .35), 53); G2 = V8((-3.30, 1.46, 2.18), (-.96, 1.38, .16), 45)
G3 = V8((-3.66, 1.48, 2.30), (-1.04, 1.26, .20), 53); G4 = V8((-3.36, 1.46, 2.36), (-.98, 1.26, .24), 53)
H1 = V8((-1.10, 1.45, 2.00), (-.42, 1.27, -.6), 50); H2 = V8((-.88, 1.42, 1.50), (-.42, 1.30, -.6), 52)
H3 = V8((-.62, 1.52, 2.36), (-.40, 1.06, 0), 60); H4 = V8((-.25, 1.55, 2.42), (-.36, 1.00, 0), 64)
I1 = V8((-1.46, 1.42, .96), (-.12, 1.34, -.35), 50); I2 = V8((-1.24, 1.38, .88), (-.16, 1.32, -.35), 49)
J1 = V8((-.95, 1.44, 1.52), (-.42, 1.26, -.5), 52); J2 = V8((-1.30, 1.46, 2.32), (-.42, 1.16, .0), 55)
def KK(t): x = corre(max(t, T_V13 - .1))[0][0]; k = ss(T_V13 - .2, T_GOL, t); return V8((kl(t, [(T_F12, -1.45), (T_V13 + .35, -1.55), (T_V13 + .9, -2.75), (T_V13 + 1.4, -5.6), (T_GOL - .30, -8.8), (T_GOL + .45, -10.6), (99, -10.6)]), 1.48, 2.20 - .75 * k), (x + .42 - 1.07 * k, lerp(1.36, 1.28, k), .95 + .25 * k), lerp(62, 54, ss(T_V13 + .3, T_V13 + 1.1, t)))
L1 = V8((-10.60, 1.48, 1.60), (-13.6, 1.28, 1.24), 53); L2 = V8((-10.05, 1.50, 1.46), (-13.4, 1.28, 1.36), 54)
M1 = V8((-1.90, 1.44, 1.90), (.20, 1.25, .22), 50); M2 = V8((-1.60, 1.40, 1.86), (.30, 1.25, .22), 50)
N1 = V8((-10.10, 1.50, 1.46), (-13.6, 1.24, 1.38), 54); N2 = V8((-10.30, 1.48, 1.52), (-13.6, 1.20, 1.44), 54)
def QQ(t): x = kl(t, [(T_F17 + .2, -6.4), (T_V18 + .25, -4.6), (T_AL18, -1.7), (T_AG18 + .2, .45), (99, .45)]); return V8((x, 1.50, 2.22), (x - 2.3, 1.36, .70), 60)
Q1 = V8((.75, 1.50, 2.36), (-1.52, 1.27, .22), 59); Q2 = V8((1.00, 1.48, 2.40), (-1.42, 1.20, .22), 60)
def RR(t): x = kl(t, [(T_F18, .95), (T_V19 + .5, 1.45), (T_FIN + .65, 6.7)]); return V8((x, 1.48, 2.14), (x + 2.5, 1.22, -.02), 56)
def _pl():
    return [(0, 0, dl(A1, A2, 0, T_F1), {}), (T_F1 - .35, 1.35, dl(B1, B2, T_APO, T_F3 - .3), {}),
            (T_F3 - .30, 1.10, dl(C1, C2, T_V4 + .2, T_F4), {}), (T_F4 - .12, 1.50, dl(D1, D2, T_QUE, T_F5), dict(ctr=((-3.9, 1.5, -1.75), (-7.2, 1.5, -2.6)), g=(.05, .95))),
            (T_F5 - .22, 1.80, dl(E1, E2, T_PIN, T_NOC), dict(ctr=((-8.4, 1.5, 2.0), (-5.4, 1.5, 1.7)), g=(0, .62), mira=((-1.0, 1.24, -.55), .45, .62))), (T_NOC - .15, 1.45, dl(F1, F2, T_RUI, T_F7), {}),
            (T_F7 - .15, 1.20, dl(G1, G1, 0, 1), {}), (T_EST - .15, 1.55, dl(G2, G2, 0, 1), {}), (T_BA8 + .55, 1.25, dl(G3, G4, T_PAR, T_F9), {}),
            (T_F9 + .05, 1.25, dl(H1, H2, T_V10 + .4, T_CRAC), {}), (T_CRAC - .02, 1.05, dl(H3, H4, T_COM, T_REB), {}), (T_REB - .05, 1.15, dl(I1, I2, T_NO11, T_V12), {}),
            (T_F11 + .20, 1.25, dl(J1, J2, T_ABR, T_P12), {}), (T_F12 - .25, .90, KK, {}), (T_GOL - .10, .80, dl(L1, L2, T_GOL + .3, T_F14), {}),
            (T_C1, 0, dl(M1, M2, T_C1, T_C2), {}), (T_C2, 0, dl(N1, N2, T_C2, T_F17), {}),
            (T_F17 + .02, 1.15, QQ, {}), (T_AG18 - .20, 1.05, dl(Q1, Q2, T_RE18, T_F18), {}), (T_F18 - .10, 1.10, RR, {})]
PLAN = _pl()
# ================= LUZ Y REJA =================
def luz(t, s):
    s.ex.update(luzD=[-.5, .78, -.42], hemiI=.92, solI=.92, niebla=3, vin=.5, calor=0)
    if visto(t, T_C1, T_C2): h = 10.
    else: h = kl(t, [(0, 10.), (T_PIN + .5, 10.), (T_NOC + .55, 22.), (T_F6, 28.5), (T_F7 - .25, 28.5), (T_V8 + .45, 34.), (T_REB - .1, 34.), (T_NO11 + .1, 46.), (T_CAD - .55, 52.5), (T_CAD + .15, 58.), (T_V12 + .9, 58.), (T_ROT - .1, 70.), (T_F12, 76.5), (T_AB16 + .15, 76.5), (T_G16, 77.8), (T_F17, 78.2), (T_V18 + .2, 82.), (99, 82.)])
    while h > 34.001: h -= 24
    s.ex["hora"] = round(h, 3)
    if t > T_DER: s.ex["pila"] = 8
def estado(i):
    global CAM, NT
    class S: pass
    s = S(); s.i = i; s.t = t = i / FPS; s.ch = []; s.ob = []; s.fx = []; s.bg = []; s.ex = {}; s.barr = {}; s.mun = None; NT = t; v = camara(t, PLAN); m = .010; v = [v[0] + m * N(t * .8, 2), v[1] + m * .7 * N(t * .9, 5)] + v[2:]; CAM = v
    s.ex["pila"] = 2 if t < T_V6 else 7; luz(t, s)
    for f in (f1_preso, f1_guardias, f4_juicio, f5_despacho, f6_preso, f8_preso, f8_alcaide, f8_pista, f7_viejo, rejas, f10_preso, f13_preso, f13_viejo, puerta, f15, f18, f19): f(t, s)
    if visto(t, T_F1 - .4, T_F1 + 1.05) or visto(t, T_F5 + .35, T_RUI + .1): s.ex["corte"] = 1
    if s.barr: s.ex["barr"] = s.barr
    return dict(name=f"{i:05d}", t=round(t, 4), p=r3(v[:3]), l=r3(v[3:6]), fov=round(v[6], 3), roll=round(v[7], 3), chars=s.ch, obj3=s.ob, fx=s.fx, bgfx=s.bg, _cam=v, **s.ex)
cam_t = lambda t: camara(max(0, min(t, TOT - .01)), PLAN)
def todos(): F = muelles([estado(i) for i in range(NF)]); [f.pop("_cam") for f in F]; return F
