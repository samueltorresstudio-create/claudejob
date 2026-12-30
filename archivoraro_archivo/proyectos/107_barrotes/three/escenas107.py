import copy
# escenas107.py — (lo carga video107.py) LOS BARROTES: qué pasa en cada momento. Todos los tiempos salen de la voz real (tw/ini/ult).
O = lambda k, s=1, r=0, **x: dict(k=k + "107", s=s, r=r, **x)
lerp = lambda a, b, k: a + (b - a) * k
def ob(id, k, foot, H, rot=0, pivot=(0, 0), **o): ex = {q: o.pop(q) for q in ("zBias", "noCast", "libre", "op") if q in o}; return dict(ob2=dict(k=k + "107", **o), foot=r3(P3(foot)), H=round(H, 4), rot=round(rot, 2), pivot=list(pivot), somP=0, **dict(dict(id="o_" + id, zBias=.3, noCast=True), **ex))
def gal(id, foot, H=1.2, rot=0, flip=0, zb=.3, **o): return dict(who="g1", svgx=dict(k="gallina107", **o), id=id, foot=r3(P3(foot)), H=H, rot=round(rot, 2), flip=1 if flip else None, zBias=zb, pivot=[620, 2100], somP=0)
def bote(id, x, z, y=0, **o): return ob(id, "bote", [x, y, z], 1.65, 0, (0, 470), suelo=1, **o)
def asa(G, dx, dy): r_ = ejes(CAM)[5]; return anca([G[0] + dx * r_[0], G[1] + dy, G[2] + dx * r_[2]])      # un punto del cuerpo de la gallina (dx en pantalla, dy desde las patas)
def hunde(lg, h):      # andando y todavía agachado: la cadera baja con los pies en su sitio (si no, se ponía de pie en un fotograma)
    lg = dict(lg or ago(0)); hp = lg.get("hip") or [0, 0]; lg["hip"] = [hp[0], round(max(hp[1], h), 1)]; return lg
def encima(s, c, q="LR", zb=.6, av=.10, cod=None):      # esos brazos, en otra copia: por delante (o por detrás) de lo que sujetan
    for l in q: d = copy.deepcopy(c); d.update(id=c["id"] + "_" + l, zBias=zb, soloB=l, noContacto=1, sinSil=1, somP=0); F_ = ejes(CAM)[1]; ft = P3(d["foot"]); d["foot"] = r3([ft[0] - av * F_[0], ft[1], ft[2] - av * F_[2]]); d.update(dict(desdeC=cod) if cod else {}); s.ch.append(d)
    if not cod: c["sinB"] = q      # cod: delante solo del codo a la mano; el brazo entero queda detrás de lo que abraza
BX = [-1.08, -.74, -.40, -.06, .28, .84, 1.13]; CEJ = 2.46      # barrotes sueltos y alto de la pintura
def va(who, t, K, A=150, B=110, cru=1): f, d, v, vx = camino(t, K); lg, w, b, k = anda(who, d, v, vx, A, B, cru); return f, (lg if k > .08 else None), w, k
def ago(h, le=0, sep=60): return dict(hip=[0, round(h, 1)], L=[-sep, 0], R=[sep, 0], rotL=-8, rotR=8, kneeOut=.75)
def vaiv(t, a, b, F, d=.55, i=0): n = max(1, int(round((b - a) / d))); return [(a + (b - a) * j / n, F[(j + i) % len(F)]) for j in range(n)]
def punta(q, r, s=.74, who="pr", L=402, pie=None):      # la herramienta toca q con la punta: dónde va la mano (r = giro del dibujo en grados)
    _, _, R_, U_, _, _ = ejes(CAM); l = L * s * MD[who][0] / 1700 * (pr(CAM, q)[2] / pr(CAM, [pie[0], 1.2, pie[-1]])[2] if pie else 1); a = rad(r); return anca([q[j] - l * (-math.sin(a) * R_[j] - math.cos(a) * U_[j]) for j in range(3)])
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
    if t > T_F3 + .14: return
    fin = T_MAN + .62; y = trazo1(t); b0 = dict(pin=round(1 - y / CEJ, 4), br=1)
    if t > T_V2: b0 = dict(pin=round(lerp(1 - .78 / CEJ, 1, ss(T_V2, T_V2 + .3, t)), 4))
    s.barr[0] = b0
    f, lg, w, k = va("pr", t, [(0, -1.02, -.74), (T_V2 - .35, -1.02, -.74), (T_V2 + .75, .24, -.62), (99, .24, -.62)], 130, 90); L, R = bra(w, .28, .84); baja = 330 * ss(1.25, .70, y) * (1 - ss(fin, fin + .4, t))
    yr = kl(t, [(3.20, 1.50), (3.50, 1.44), (4.10, 1.16), (4.60, .98), (4.92, .90)]); re_ = visto(t, 3.18, 4.96); baja = max(baja, 330 * ss(1.25, .70, yr) * ss(3.2, 3.4, t) * (1 - ss(4.94, 5.15, t)))      # repaso tranquilo, de arriba abajo
    if k < .1 and baja > 4: lg = ago(baja)
    elif baja > 4: lg = hunde(lg, baja)
    r = kl(t, [(0, -112), (T_CEL, -98), (fin, -84), (fin + .2, -100)]); q = [BX[0] - .012, y, -.05]; B2 = lambda y, r=-96: punta([BX[4] - .02, y, -.05], r)
    pj(s, "pr", "pr", f, dict(rap=1.3,
        c=[(0, "k_deadpan"), (.75, "k_chulo"), (1.7, "k_sospecha"), (T_MAN + .15, "k_pillo"), (fin + .05, "k_contento"), (T_NAD, "k_pillo"), (T_TOC - .1, "k_guinio"), (T_F1 + .05, "k_chulo"), (T_APO + .1, "k_sorpresa"), (T_REJ + .1, "k_pillo"), (T_VA, "k_carcajada"), (T_RAY + .6, "k_orgullo"), (T_V3, "k_guinio"), (T_CAI, "k_carcajada")],
        L=[(0, (-.27, .74)), (1.0, (-.30, .66)), (fin, (-.26, .80)), (T_NAD, (-.34, .72)), (T_TOC, (-.27, .86)), (T_V2 - .3, L), (T_APO, (-.30, .78)), (T_POP, (-.36, .90)), (T_RIS, (-.28, .74)), (T_ANO, (-.34, .88))],
        R=[(0, punta(q, r) if t < fin + .02 else (.36, 1.12)), (fin + .04, (.42, 1.10)), (3.18, punta([BX[0] - .012, yr, -.05], kl(t, [(3.2, -110), (4.9, -88)])) if re_ else (.36, 1.0)), (4.96, (.36, .98)), (T_V2 - .2, R)] + ([(T_V2 + .85, B2(1.62 - .5 * lin(T_V2 + .85, T_POP, t))), (T_POP, (.32, 1.02)), (T_RAY, (.40, 1.20)), (T_RIS, (.30, .96)), (T_V3 + .3, (.42, 1.14))]),
        le=[(0, 4), (1.0, 7), (T_MAN, 11), (fin + .05, -4), (T_NAD, 3), (T_TOC, -5), (T_V2 - .3, 6), (T_APO, -3), (T_POP, -7), (T_RAY, 4), (T_RIS, -8), (T_V3 + .4, 3)],
        lk=[(0, (.7, .15)), (1.0, (.75, -.2)), (T_MAN, (.7, -.6)), (fin + .05, (.8, .1)), (T_NAD, (.9, .1)), (T_TOC, (.6, .0)), (T_V2 - .2, (.7, 0)), (T_APO, (.8, 0)), (T_RAY, (.8, .1))],
        ti=[(0, 2), (1.0, -3), (T_MAN, 5), (fin + .05, -5), (T_NAD, 4), (T_TOC, -7), (T_V2, 2), (T_APO + .1, 6), (T_POP, -6), (T_RIS, 7), (T_V3 + .3, -5)], be=[(0, 8), (1.0, 18), (T_MAN, 34), (fin + .05, -8), (T_TOC, 6), (T_POP, -10), (T_RIS, 12)],
        imp=[(fin + .06, -.05), (T_TOC, .04), (T_POP + .05, .06)]), legs=lg, zBias=.02 if t > T_V2 - .2 else .30,
        oL=O("bote", .85, round(4 * math.sin(t * 2.6) + 8 * w, 1)), oR=O("brocha", .74, round(r if t < fin + .1 else kl(t, [(fin + .1, -100), (3.2, -110), (4.9, -88), (T_V2, -112), (T_V2 + .9, -96), (T_POP, -140), (T_RIS, -120), (99, -130)]), 1), goteo=1, fl=round(kl(t, [(0, .55), (fin - .1, .62), (fin + .2, 0), (3.2, .3), (3.5, .55), (4.85, .55), (5.0, 0), (T_V2 + .8, 0), (T_V2 + 1., .5), (T_POP, 0), (99, 0)]), 3)))
    # goterón que baja por el hierro desnudo y gota al suelo
    if t < fin: gotas(s, .35, [BX[0] - .03, 1.42, -.10], [0, .1, -.1], 2, 11, "#ff7318", .017, .55, disp=.3); gotas(s, 1.5, [BX[0] - .03, 1.05, -.10], [0, .1, -.1], 2, 12, "#ff7318", .015, .5, disp=.3); gotas(s, 2.35, [BX[0] - .03, .85, -.10], [0, .1, -.1], 3, 13, "#ff7318", .015, .45, disp=.4)
def f1_guardias(t, s):
    if t > T_F3 + .14: return
    # el flaco: pasa de lado, pegado a la pared de enfrente; luego vuelve a reírse
    a = T_Y1 - .25; K = [(a, 4.3, 2.20), (T_TOC + .4, 2.35, 2.22), (T_V2 + .2, 1.8, 2.22), (T_REJ, .60, 2.20), (T_ESP - .75, .36, 2.10), (T_ESP - .10, .34, 1.74), (T_F3 + .1, .34, 1.72), (T_F3 + 1, .5, 1.6)]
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
    f, lg, w, k = va("g1", t, K, 150, 100); fr_ = visto(t, T_APO + .32, T_POP - .42); f = [f[0] + .035 * math.sin(t * 15) * ss(T_APO + .32, T_APO + .5, t) * (1 - ss(T_POP - .5, T_POP - .4, t)), f[1]]; L, R = bra(w, .46, .80); nu = t > T_VA + .02; tira = lin(T_POP - .36, T_POP, t) if t < T_POP else 0; q = math.sin(t * 13)
    if t < T_POP and t > T_APO and lg is None: lg = dict(hip=[-30, 10], L=[40, 0], R=[95, 0], rotL=0, rotR=12, kneeOut=.25)
    pj(s, "g1", "g1", f, dict(rap=1.2, c=[(0, "k_chulo"), (T_APO + .02, "k_alivio"), (T_APO + .42, "k_orgullo"), (T_REJ - .22, "k_contento"), (T_REJ + .02, "k_duda"), (T_POP - .24, "k_esfuerzo"), (T_POP + .04, "k_sorpresa")],
        L=[(0, L), (T_APO - .1, (-.40, 1.10)), (T_APO + .3, (-.30, .62)), (T_APO + .55, (-.40, 1.34)), (T_REJ - .12, (-.36, .90)), (T_REJ + .05, (-.44, .86)), (T_POP - .24, (-.34, 1.12)), (T_POP + .02, (-.56, 1.28)), (T_VA, L), (T_ESP, (-.44, .80)), (T_RIS + .1, (-.20, .92)), (T_V3 + .3, (-.12, .74)), (T_ANO + .3, (-.24, 1.04)), (T_CAI + .2, (-.48, .82))], R=[(0, R), (T_APO - .1, (.42, 1.06)), (T_APO + .3, (.36, .66)), (T_APO + .60, (.42, 1.42)), (T_REJ - .16, (.40, .84)), (T_REJ + .05, (.48, .92)), (T_POP - .24, (.60, 1.16)), (T_POP + .02, (.56, 1.22)), (T_VA, R), (T_ESP, (.46, .78)), (T_RIS + .05, (.50, 1.10)), (T_V3 + .1, (.24, .86)), (T_ANO, (.14, 1.02)), (T_CAI, (.46, .90))],
        le=[(0, 3), (T_APO, -9), (T_APO + .4, -5 + 4 * math.sin(t * 15)), (T_REJ, -7), (T_POP - .3, 6 + 3 * q), (T_POP + .02, 13), (T_POP + .3, 2), (T_RIS, -5), (T_V3 + .3, 6), (T_ANO + .3, -7), (T_CAI + .3, 3)], lk=[(0, (-.6, .1)), (T_APO + .1, (.4, .2)), (T_REJ + .05, (-.8, -.1)), (T_POP - .2, (-.8, -.3)), (T_POP, (.3, .2)), (T_VA, (0, 0)), (T_RIS, (.6, 0)), (T_V3 + .3, (-.6, -.3)), (T_ANO + .4, (.6, -.3)), (T_CAI, (.5, .1))], ti=[(0, 4), (T_APO + .1, -7), (T_REJ, 6), (T_POP - .24, -5), (T_POP, 9), (T_VA, 0), (T_RIS, -7), (T_V3 + .3, 8), (T_ANO + .3, -9), (T_CAI + .2, 4)], be=[(0, 0), (T_APO, -26), (T_POP - .24, 26), (T_POP + .02, 34), (T_VA, 0), (T_RIS, 8), (T_V3 + .4, -14), (T_ANO + .4, 14), (T_CAI + .2, 0)],
        imp=[(T_APO + .02, -.06), (T_POP + .02, .09), (T_VA + .02, -.05)]), legs=lg, nuca=1 if nu else None, rayas=1 if nu else None, zBias=.34)
    # hilos de pintura entre los barrotes y la espalda
    u = t - (T_POP - .34)
    if 0 < u < .95:
        h = []
        for j in range(8):
            x = [-.74, -.40, -.06][j % 3]; y = .72 + .098 * j; dx = (-.24, .02, .24)[j % 3]; A = [x, y, .05]; B = [f[0] + dx, y + .03, f[1] - .02]; rom = T_POP + .10 + .05 * ((j * 5) % 7); d = math.dist(A, B)
            if t < rom: h.append([r3(A), r3(B), .034 / (1 + 1.6 * d), round(.03 + .10 * d, 3)])
            elif t < rom + .16: v = (t - rom) / .16; m = mix(A, B, .5); m[1] -= .08; h.append([r3(A), r3(mix(m, [A[0], A[1] - .10, A[2]], v)), .018 * (1 - v), .02]); h.append([r3(B), r3(mix(m, B, v)), .018 * (1 - v), .02])
        if h: s.bg.append(dict(t="hilo107", h=h))
    n_ = len(s.fx); gotas(s, T_POP + .04, [f[0], 1.12, f[1] - .16], [0, .9, -.1], 12, 21, "#ff7318", .022, .55, disp=2.6); s.bg += s.fx[n_:]; del s.fx[n_:]      # salen de la espalda
# ================= FRASES 4-5: el juicio y el despacho =================
def nodo(t): return .5 + .5 * math.sin(t * 17)
def f4_juicio(t, s):
    if not visto(t, T_F3 + .14, T_V5 + 1.0): return
    gx, gz = -4.18, -2.35; sus = T_VEI + .04; f = [gx, gz]; tem = ss(sus, sus + .1, t) * (1 - ss(T_ROB, T_ROB + .3, t)); q = math.sin(t * 46) * .008 * tem; abr = ss(T_ERA - .12, T_SUY + .1, t); le = st(t, [(0, 0), (sus, -4), (T_GAL, 3), (T_SUY, 5)])
    gy = .635 + .012 * math.sin(t * 5.2) + .015 * abr + .03 * golpe(t, sus, 6, 20); G = [gx + .03 + q, gy, gz + .03]; ala = asa(G, -.13 + .02 * abr, .36 + .02 * math.sin(t * 5.2)); deb = asa(G, .03 - .03 * abr, .20)
    c = pj(s, "pr", "pr", f, dict(rap=1.2, c=[(0, "k_preocupado"), (T_VEI - .35, "k_miedo"), (sus, "k_susto"), (T_ROB, "k_triste"), (T_GAL, "k_duda"), (T_GAL + .45, "k_pucheros"), (T_SUY + .2, "k_llanto")],
        L=[(0, ala)], R=[(0, deb)],
        le=[(0, 2), (T_VEI - .35, -3), (sus, -7), (T_ROB, 3), (T_GAL, 5), (T_ERA, -3), (T_SUY + .1, 6)], lk=[(0, (.6, .3)), (T_VEI - .35, (.7, .5)), (sus, (.6, .3)), (T_ROB, (.3, -.6)), (T_GAL, (.4, -.7)), (T_GAL + .45, (.7, .3)), (T_ERA, (.3, -.5))], ti=[(0, -4), (sus, 6), (T_ROB, -5), (T_GAL, 7), (T_ERA, -4), (T_SUY + .1, 9)], be=[(0, 4), (sus, -16), (T_ROB, 12), (T_ERA, 6), (T_SUY, 16)], imp=[(sus, .09), (T_SUY + .05, -.06)]), noContacto=1, limpio=1)
    encima(s, c, cod=.9)
    ca = "susto" if visto(t, sus, T_ROB + .1) or visto(t, T_ERA - .2, T_SUY - .05) else "guapa" if t >= T_SUY - .05 else "chulo"
    s.ch.append(gal("ga", G, 1.2, round(-4 + 3 * math.sin(t * 3.1) - 9 * abr, 2), zb=.3, cara=ca, sinpatas=1, al=round(.75 * abr + .9 * max(0, golpe(t, sus, 5, 26)), 3), hx=round(-150 * abr + 10 * math.sin(t * 7), 1), hy=round(-60 * abr - 24 * max(0, golpe(t, sus, 6, 18)), 1), hr=round(-12 * abr + st(t, [(0, 0), (12.5, 8), (13.6, -7), (T_GAL, 4), (T_GAL + .3, -4)]), 1), mx=round(kl(t, [(0, .8), (T_GAL, .8), (T_GAL + .15, -.6), (99, -.6)]), 2), co=round(.4 * math.sin(t * 6), 2)))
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
    s.ch.append(gal("ga", [-7.75 + q, 1.54 + .05 * max(0, po), -3.45], 1.2, round(3 * math.sin(t * 2.3) * (1 - e), 2), 0, .3, cara="dormida" if e > .25 else "susto" if visto(t, pone, pone + .35) else "chulo", cart=1, al=round(.5 * e + .8 * max(0, po), 3), hx=round(-20 * e + 14 * math.sin(t * 1.9), 1), hy=round(46 * e - 60 * max(0, po), 1), hr=round(st(t, [(0, 0), (T_QUE, -7), (T_PRU, 6), (T_DES, -5), (T_HUE + .3, 9)]) + 6 * e, 1), pi=round(.6 * max(0, po), 2), mx=-1.3 if not visto(t, T_PRU, T_PRU + .5) else .6, co=round(e * 1.2 + .3 * math.sin(t * 5), 2)))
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
        oR=O("brocha", .74, -98 if t < T_NOC else -130, goteo=1, fl=.55) if t < dor + .38 else None, oL=O("bote", .85, round(kl(t, [(q_ - .26, 0), (q_, -24)]), 1), vacio=1) if (q_ := next((a for a, _ in VUE if a - .26 <= t < a), 0)) else None)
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
    K = [(a, 3.6, 1.35), (T_RAC[0] - .1, -.06, 1.16), (T_RAC[1] + .10, -.06, 1.16), (T_V7 + .15, -.34, .86), (T_V7 + .85, -.34, .86), (T_DIC + .35, -.04, 1.16), (T_VIE + .1, -.04, 1.16), (T_V8 - .05, .10, 1.30), (T_BA8 + .15, .50, 1.20), (T_PAR - .02, .10, .58), (sale, .10, .58), (sale + 1.2, 2.6, 1.3)]
    f, lg, w, k = va("gv", t, K, 110, 70); L, R = bra(w, .32, .80); dia = t > T_V8 + .25; mu = s.__dict__.get("mun"); tra = T_TRA - .05
    lz = [(0, (-.44, 1.14)), (T_RAC[0], (-.46, 1.24)), (T_RAC[1] + .05, (-.52, 1.44)), (T_V7 + .1, (-.56, 1.20)), (T_V7 + .45, (-.50, 1.40)), (T_V7 + .8, (-.56, 1.16)), (T_DIC + .02, (-.52, 1.24)), (T_DIC + .42, (-.42, .96)), (T_F7, (-.42, .84)), (T_V8 + .04, anca([-.02, .30, 1.42])), (T_V8 + .40, (-.34, .80)), (T_EST + .3, (-.40, .96)), (T_PAR - .26, (-.52, 1.30))]
    if mu: lz += [(T_PAR - .06, anca(mu)), (T_F9 - .05, (-.42, .92))]
    lz += [(sale, L)]
    pj(s, "gv", "gv", f, dict(rap=1.35, c=[(0, "k_deadpan"), (T_RAC[0] + .04, "k_duda"), (T_RAC[2], "k_sospecha"), (T_V7 - .02, "k_deadpan"), (T_DIC + .15, "k_aburrido"), (T_VIE - .1, "k_pillo"), (T_V8 + .1, "k_deadpan"), (T_EST + .3, "k_preocupado"), (T_BA8 + .2, "k_susto"), (T_PAR + .1, "k_preocupado"), (T_V9 + .6, "k_miedo"), (T_BLA, "k_preocupado"), (T_F9 + .05, "k_alivio")],
        L=lz, R=[(0, R), (T_RAC[0], (.30, .92)), (T_RAC[1] + .1, (.24, 1.34)), (T_V7 + .3, (.34, .78)), (T_DIC, (.50, 1.24)), (T_DIC + .42, (.30, .80)), (T_VIE, (.26, 1.02)), (T_V8 + .3, (.28, .86)), (T_EST + .3, (.24, 1.08)), (T_PAR - .1, (.36, 1.02)), (T_V9, (.28, 1.16)), (tra, (-.10, 1.12)), (T_BLA, (.02, 1.22)), (T_F9, (.30, .84)), (sale, R)],
        le=[(0, 2), (T_RAC[0], -3), (T_RAC[1] + .05, -7), (T_V7 + .1, -10), (T_V7 + .5, -4), (T_DIC, 4), (T_DIC + .4, -3), (T_VIE, -5), (T_V8 + .3, 1), (T_BA8, 3), (T_PAR - .1, -9), (T_V9 + .3, -4), (tra, -8), (T_F9, 3)], lk=[(0, (.1, 0)), (T_RAC[0] + .04, (-.8, .1)), (T_V7 - .04, (-.9, -.2)), (T_V7 + .45, (-.7, .3)), (T_V7 + .8, (-.9, -.1)), (T_DIC, (0, 0)), (T_VIE - .1, (-.7, .1)), (T_V8, (.3, .1)), (T_EST, (-.7, .1)), (T_PAR, (-.9, .1)), (T_V9 + .2, (-.8, .3)), (tra, (-.8, -.4)), (T_F9, (-.7, .2))],
        ti=[(0, 0), (T_RAC[0] + .05, -6), (T_V7 + .1, 6), (T_V7 + .5, -5), (T_DIC, 9), (T_DIC + .4, -4), (T_VIE, 5), (T_V8 + .2, 0), (T_EST + .3, 6), (T_PAR, -6), (T_V9 + .4, 5), (tra, -4), (T_F9, 6)], be=[(0, 4), (T_RAC[1], -8), (T_V7 + .1, 18), (T_DIC, -14), (T_DIC + .4, 6), (T_PAR - .05, -22), (T_V9 + .4, 12), (tra, -6), (T_F9, 0)], imp=[(T_RAC[0] + .04, .04), (T_DIC, .08), (T_DIC + .4, -.05), (T_PAR, .06), (T_BLA, .04)], b=[(T_V7, T_V7 + .80), (T_V9, T_F9)]), legs=lg, oL=O("farol", .8, round(5 * w + 5 * golpe(t, T_RAC[0], 3, 9), 1), **({"apagado": 1} if dia else {"fl": round(.5 + .5 * N(t * 9, 3), 2)})) if t < T_V8 + .32 else None)
    if lg is None and t < T_V8 + .8: s.ch[-1]["legIK"] = ago(250 * ss(T_V8 - .1, T_V8 + .2, t) * (1 - ss(T_V8 + .34, T_V8 + .7, t)) + 8)
    c = s.ch[-1]; h = c["_"]["L"]
    if t < T_V8 + .4 and isinstance(h, tuple): s.ex["farol"] = dict(p=r3([f[0] + .1, 1.0, f[1] + .1]), i=round(1 - ss(T_V8 - .2, T_V8 + .35, t), 3))
    if t >= T_V8 + .32: s.ch.append(ob("farS", "farol", [-.02, 0, 1.42], 1.5 * .8, 0, (0, 386), apagado=1))      # lo ha dejado en el suelo
# ================= FRASES 8-9: el alcaide y su traje blanco =================
T_AL0 = 801 / 30; T_AL1 = 905 / 30; AL_K = []
def f8_alcaide(t, s):
    if not visto(t, T_V8 - .75, T_V10 + 1.0): return
    a = T_V8 - .7; sale = T_F9 + .10; K = [(a, 4.4, 1.55), (T_EST - .75, -.10, 1.55), (T_EST + .02, -1.12, .34), (T_MA8 + .3, -1.12, .34), (T_BA8 + .3, -1.09, .34), (T_PAR + .02, -1.09, .34), (T_V9 + .15, -1.42, .36), (sale, -1.42, .36), (sale + 1.0, -4.8, 1.0)]
    f, lg, w, k = va("al", t, K, 150, 80)
    if not AL_K: AL_K.extend((q / 30, *[kl(q / 30, [(z[0], z[m]) for z in K]) for m in (1, 2)]) for q in range(math.ceil(a * 30), 802))      # hasta el 801 entra igual
    if 784.5 / 30 < t < T_AL1:
        K2 = AL_K + [(T_AL0 + .62, -1.50, .34), (T_MA8 + .45, -1.50, .34), (T_BA8 + .3, -1.47, .34), (T_PAR + .10, -1.47, .34)]; f2, lg2, w2, k2 = va("al", t, K2, 150, 80); v_ = ss(T_PAR + .10, T_AL1, t); f = mix(f2, f, v_); lg = lg2 if t < T_PAR + .10 else lg; w = w2 if v_ < .5 else w
    L, R = bra(w, .40, .72); ace = kl(t, [(T_EST - .1, .52), (T_MA8 + .2, .22), (T_BA8 + .10, .11), (T_BA8 + .42, .090), (T_BA8 + .62, .078), (28.98, .130), (29.32, .076), (T_PAR, .072), (99, .072)]); tb = ss(T_BA8, T_BA8 + .4, t) * (t < T_PAR); toq = [BX[2] - .040 - ace + .006 * math.sin(t * 41) * tb, 1.25 - .05 * ace + .010 * math.sin(t * 53 + 1) * tb, .10]
    de = visto(t, T_EST - .1, T_F9); s.mun = None
    if t > T_PAR - .5: s.mun = punta([BX[2] - .044 - .36 * ss(T_PAR + .02, T_PAR + .5, t) + .02 * math.sin(t * 9), 1.20 + .06 * ss(T_PAR, T_PAR + .4, t), .10], 268 - 40 * ss(T_PAR, T_PAR + .3, t), .85, "al", 186 + 70)["q"]
    dd = punta(toq, 268, .85, "al", 186) if t < T_PAR + .02 else punta([BX[2] - .044 - .36 * ss(T_PAR + .02, T_PAR + .5, t), 1.20 + .06 * ss(T_PAR, T_PAR + .4, t), .10], 268 - 40 * ss(T_PAR, T_PAR + .3, t), .85, "al", 186)
    pj(s, "al", "al", f, dict(rap=1.15, c=[(0, "k_orgullo"), (T_EST - .5, "k_duda"), (T_EST + .3, "k_pillo"), (T_BA8, "k_ido"), (T_BA8 + .50, "k_contento"), (28.92, "k_duda"), (29.24, "k_pillo"), (T_PAR + .04, "k_susto"), (T_V9 + .1, "k_rabia"), (T_TRA + .1, "k_sorpresa"), (T_BLA + .25, "k_miedo"), (T_F9 + .15, "k_orgullo")],
        L=[(0, L), (T_EST - .1, (-.40, .78)), (T_MA8, (-.34, .60)), (T_BA8, (-.42, .86)), (T_PAR + .05, (-.52, 1.24)), (T_V9 + .3, (-.40, .84)), (T_TRA + .1, (-.20, .80)), (T_BLA + .1, (-.10, .96)), (T_F9, (-.24, .74)), (sale, L)], R=[(0, R), (T_EST - .08, dd), (T_BLA + .1, (.16, .98)), (T_F9, (.30, .78)), (sale, R)],
        le=[(0, -2), (T_EST - .1, 4), (T_BA8, 8), (28.92, 1), (29.22, 9), (T_PAR + .04, -9), (T_V9 + .3, -2), (T_TRA + .1, 5), (T_BLA + .1, 2), (T_F9 + .1, -4)], lk=[(0, (-.2, .1)), (T_EST - .5, (.7, .1)), (T_EST + .3, (.8, .1)), (T_PAR + .04, (.9, .1)), (T_V9 + .1, (.8, .1)), (T_TRA + .15, (.2, -.8)), (T_F9 + .15, (-.8, .1))], ti=[(0, 3), (T_EST, -5), (T_BA8, 6), (28.92, -6), (29.22, 4), (T_PAR + .04, -8), (T_V9 + .3, 5), (T_TRA + .15, 9), (T_BLA + .2, -6), (T_F9 + .1, 3)], be=[(0, -8), (T_EST, 6), (T_BA8, 22), (T_PAR + .05, -26), (T_V9 + .4, 0), (T_TRA + .15, 26), (T_F9, -10)], imp=[(T_PAR + .03, .08), (T_TRA + .15, -.05), (T_BLA + .2, .06)]), legs=lg, oR=O("dedo", .85, round(88 - 40 * ss(T_PAR, T_PAR + .3, t), 1)) if visto(t, T_EST - .1, T_BLA + .08) else None)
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
    if t > T_CRAC: r = kl(t, [(T_CRAC, .001), (T_CRAC + .14, .17), (T_CRAC + .34, .30), (T_CRAC + 1.0, .86), (T_REB - .1, 1.6), (T_REB, 1.6), (T_REB1, 0)])
    if t > T_REB1 - .25: g = lin(T_REB1 + .05, T_REB1 - .25, t)
    if t > T_REB1 + .05: g = r = 0
    if t > T_ROT: g = 1; r = kl(t, [(T_ROT, .001), (T_ROT + .5, .5), (T_ROT + 1.15, 1.6), (99, 1.6)])
    if visto(t, T_C1, T_C2): g = r = 0
    if g: s.ex["grieta"] = round(g, 3)
    if r > 0: s.ex["rotura"] = round(r, 3); s.ex["reja"] = dict(fe=0)
    if visto(t, T_REB1 + .05, T_ROT): n = kl(t, [(T_RS0, 0)] + [(T_RS0 + a + .14, .82 * (j + 1) / len(RSC)) for j, (a, _) in enumerate(RSC)] + [(T_CAD, .82), (99, .82)]); s.ex["lupa"] = dict(n=round(n, 3), lim=round(ss(T_RS0 + .05, T_RS0 + .35, t) * (1 - ss(T_CAD - .45, T_CAD - .05, t)), 3), tapa=round(tapa(t), 4))
    if t > T_DER: s.ex["derrumbe"] = round(kl(t, [(T_DER, .001), (T_DER + .14, .20), (T_DER + .55, .56), (T_DER + 1.35, 1.35), (T_DER + 2.2, 2.3), (99, 2.4)]), 3); s.ex["derrX"] = BX[0]; s.ex["reja"] = dict(fe=0)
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
RSC = [(.00, .09), (.31, .16), (.67, .12), (.96, .24), (1.34, .14), (1.58, .19), (1.86, .25)]      # pasadas de la cuchara: cuándo y cuánto baja (fuerza desigual)
T_RS0 = T_NO11 + .02
def raspa(t):      # altura de la punta de la cuchara: baja con fuerza y vuelve más despacio
    K = [(T_RS0 - .22, 1.46)]
    for j, (a, d) in enumerate(RSC):
        top = 1.46 - .03 * (j % 3); fin = RSC[j + 1][0] if j + 1 < len(RSC) else a + .34; K += [(T_RS0 + a, top), (T_RS0 + a + .13, top - d), (T_RS0 + (a + .13 + fin) / 2, top - d * .45)]
    return kl(t, K)
def fuerza(t): return max([0] + [d / .30 * math.sin(pi * max(0, min(1, (t - T_RS0 - a + .04) / .22))) for a, d in RSC])
T_TP0 = T_CAD + .08; T_TP1 = 43.22      # la brocha baja y la pintura cierra el corte
def tapa(t): return kl(t, [(T_TP0, .0), (T_TP0 + .50, .16), (T_TP0 + 1.15, .55), (T_TP0 + 1.75, .82), (T_TP1, 1)])
def f10_preso(t, s):      # frases 10, 11 y 12: agarra, parte, rasca, tapa y sale
    if not visto(t, T_V10 - .10, T_F12 + .02): return
    tab = visto(t, T_REB - .05, T_ROT); c1 = T_CRAC; x0 = BX[2]
    K = [(T_V10 - .1, .62, -1.25), (T_V10 + .10, .62, -1.25), (T_AGA - .28, x0 + .01, -.72), (c1, x0 + .01, -.72), (c1 + .24, x0 - .12, -.80), (T_REB, x0 - .06, -.74), (T_REB1 - .1, -.75, -1.10), (T_V12 - .1, -.75, -1.10), (T_V12 + .55, x0 + .01, -.72), (T_ROT - .02, x0 + .01, -.70), (T_ROT + .20, x0 + .03, -.40), (T_ROT + 1.10, x0 - .10, .85), (99, x0 - .10, .85)]
    f, lg, w, k = va("pr", t, K, 120, 90); L, R = bra(w, .28, .84); bar = lambda dx, y, z=.02: anca([x0 + dx, y, z]); te = math.sin(t * 47) * ss(T_BA10 + .3, c1 - .05, t) ** 1.5 * (t < c1); f = [f[0] + .016 * te, f[1]]
    # frase 11: la cuchara sube y baja; la brocha baja despacio
    fz = fuerza(t); ys = raspa(t); cu = punta([x0 + .004, ys, .05], 180 + 62 - 10 * fz, 1.0, "pr", 250, f); yb = 1.67 - .65 * tapa(t) + .012 * math.sin(t * 13); rb = -152 + 48 * tapa(t); br = punta([x0 + .016, yb - .01, .05], rb, .85, "pr", 385, f); dw = ss(T_CAD - .36, T_CAD - .18, t) * (1 - ss(T_CAD - .10, T_CAD + .10, t)) if t < T_V12 - .6 else ss(43.24, 43.40, t) * (1 - ss(43.46, 43.78, t))
    if t > T_REB1 - .1 and k < .1: lg = ago(330 * dw + (26 + 60 * fz if t < T_CAD - .4 else 150 * tapa(t) * (1 - dw) if t < 43.24 else 0), sep=66)
    elif visto(t, 43.0, 43.80): lg = hunde(lg, max(150 * (1 - ss(43.20, 43.62, t)), 230 * dw))
    noc = visto(t, T_REB1 - .05, T_CAD - .12); dia = visto(t, T_CAD - .12, T_V12 + .02)
    ti_ = lambda a: golpe(t, a, 6, 16)
    c = pj(s, "pr", "pr", f, dict(rap=1.35,
        c=[(0, "k_deadpan"), (T_V10 + .45, "k_sospecha"), (T_AGA - .15, "k_pillo"), (T_BA10 - .1, "k_duda"), (T_BA10 + .42, "k_esfuerzo"), (c1, "k_sorpresa"), (T_COM + .25, "k_deadpan"), (T_GLL - .02, "k_duda"), (T_GLL + .26, "k_esfuerzo2"), (T_GLL + .50, "k_asco"), (T_F10 + .22, "k_orgullo"), (T_REB1 - .1, "k_sospecha"), (T_RS0 + .30, "k_esfuerzo"), (T_HIE + .05, "k_pillo"), (T_CUC + .02, "k_esfuerzo"), (T_CUC + .36, "k_sospecha"), (T_CAD - .1, "k_contento"), (T_MA11 + .35, "k_deadpan"), (T_TAP + .30, "k_chulo"), (T_P11 + .15, "k_guinio"), (T_V12 + .1, "k_duda"), (T_ABR - .1, "k_esfuerzo"), (T_HI12 - .1, "k_aburrido"), (T_HI12 + .4, "k_pillo"), (T_ROT, "k_contento"), (T_P12 - .1, "k_orgullo"), (T_P12 + .35, "k_sospecha")],
        L=[(0, L), (T_AGA - .30, (-.30, .96)), (T_BA10 - .18, bar(-.02, 1.02)), (c1 - .02, bar(-.02, 1.0)), (c1 + .04, (-.46, 1.26)), (T_COM + .30, (-.34, .84)), (T_GLL, (-.24, 1.0)), (T_GLL + .35, (-.32, .76)), (T_REB1 - .05, (-.26, .90)), (T_RS0 - .25, anca([BX[1] + .01, 1.20, .05])), (T_CAD - .40, (-.22, .20)), (T_CAD + .02, (-.30, .90)), (T_CAD + .50, anca([BX[1] + .01, 1.30, .05])), (43.26, (-.24, .30)), (43.52, (-.30, .84)), (T_V12 + .40, bar(-.34, 1.18)), (T_ABR + .30, bar(-.34, 1.26)), (T_HI12 - .1, (-.36, .82)), (T_ROT - .22, (-.40, 1.10)), (T_ROT + .02, (-.52, 1.14)), (T_ROT + .5, L), (T_P12 + .1, (-.34, .92))],
        R=[(0, R), (T_AGA - .02, bar(0, 1.30)), (T_AGA + .30, (.28, 1.16)), (T_AGA + .44, bar(.02, 1.36)), (T_AGA + .58, (.30, 1.20)), (T_BA10 - .02, bar(0, 1.38)), (c1 - .02, bar(0, 1.38 + .02 * te)), (c1 + .14, (.44, 1.30)), (T_COM + .22, (.40, 1.06)), (T_GLL - .08, (.42, 1.34)), (T_GLL + .24, (.21, 1.06)), (T_GLL + .52, (.40, 1.10)), (T_REB, (.36, 1.26)), (T_REB1 - .26, bar(0, 1.34)), (T_REB1 - .06, (.20, .16)), (T_RS0 - .20, cu), (T_CAD - .34, (.24, .06)), (T_CAD - .16, (.40, .06)), (T_CAD - .04, br), (43.26, (.16, .10)), (43.52, (.34, 1.0)), (T_V12 + .40, bar(.34, 1.18)), (T_ABR + .30, bar(.34, 1.26)), (T_HI12 - .1, (.36, .84)), (T_ROT - .22, (.30, 1.24)), (T_ROT, bar(0, 1.34, .08)), (T_ROT + .5, R), (T_P12 + .1, (.36, 1.04))],
        le=[(0, 4), (T_AGA - .35, -1), (T_AGA + .30, 1.5), (T_BA10 + .4, -1 + 3.0 * te), (35.35, 2.5 + 3.5 * te), (c1 - .22, -3 + 4.5 * te), (c1 + .02, 7), (T_COM + .3, 0), (T_REB, -3), (T_REB1, 2 + 7 * fz), (T_CAD - .4, 8), (T_CAD, -4), (T_MA11 + .3, 3), (T_TAP + .3, 7), (T_F11, -4), (T_ABR - .12, -3), (T_ABR + .20, 2), (T_ABR + .36, -4), (T_HI12 - .1, 0), (T_ROT, 9), (T_ROT + .6, -2), (T_P12 + .1, 3)],
        lk=[(0, (.1, .1)), (T_V10 + .45, (-.8, 0)), (T_V10 + .85, (.8, 0)), (T_AGA - .1, (.2, .1)), (T_BA10 + .3, (.1, .3)), (c1 + .02, (.7, .3)), (T_COM + .25, (.7, -.1)), (T_GLL + .15, (0, 0)), (T_REB, (.6, 0)), (T_REB1, (.8, 0)), (T_HIE + .05, (-.8, 0)), (T_HIE + .42, (.8, -.1)), (T_CAD, (.7, .5)), (T_MA11 + .4, (.8, .2)), (T_TAP + .3, (.8, -.4)), (T_P11 + .1, (0, 0)), (T_V12, (.4, .3)), (T_HI12, (0, 0)), (T_HI12 + .4, (.3, .2)), (T_ROT + .4, (-.6, -.3)), (T_P12, (0, .1)), (T_P12 + .35, (-.9, 0))],
        ti=[(0, 3), (T_V10 + .5, -6), (T_V10 + .9, 6), (T_AGA + .30, 4), (T_BA10 + .4, -2), (c1 + .02, 8), (T_COM + .3, 0), (T_REB, 5), (T_REB1, -5), (T_HIE, 6), (T_CUC, -4), (T_CAD, 6), (T_TAP, -5), (T_P11 + .1, 8), (T_ABR, -6), (T_ABR + .4, 6), (T_HI12, -4), (T_ROT, 7), (T_P12, -6)], be=[(0, 6), (T_AGA + .3, 6), (T_BA10 + .4, -8), (35.35, 12), (c1 - .22, -16), (c1 + .02, 18), (T_COM + .3, 0), (T_REB1, 6 + 20 * fz), (T_CAD - .4, 26), (T_CAD, -6), (T_MA11 + .3, 8), (T_TAP + .3, 18), (T_ABR - .1, -10), (T_ABR + .2, 6), (T_ABR + .36, -12), (T_HI12, 6), (T_ROT, 20), (T_P12, -8)],
        imp=[(T_AGA, -.03), (T_BA10 - .02, .04), (c1 + .02, .10), (T_GLL + .02, -.05), (T_ABR, -.05), (T_ABR + .38, -.06), (T_ROT + .05, -.06)]), legs=lg, zBias=.02,
        oR=O("barrote", .85, round(kl(t, [(c1, 4), (c1 + .15, 34), (T_COM + .3, 14), (T_GLL, -22), (T_GLL + .26, -34), (T_GLL + .50, 14), (T_REB, 6), (T_REB1 - .1, 0)]), 1), l=350, boca=1) if visto(t, c1 + .17, T_REB1 - .10) else O("cuchara", 1.0, round(62 - 10 * fz, 1)) if visto(t, T_REB1 + .10, T_CAD - .19) else O("brocha", .85, round(rb, 1), goteo=1, fl=.5) if visto(t, T_CAD - .16, 43.40) else None)
    # la mano que agarra, por DELANTE del barrote (el cuerpo queda detrás)
    if visto(t, T_AGA - .05, c1 + .15):
        d = copy.deepcopy(c); d.update(id="prb", zBias=1.2, soloB="R", noContacto=1, sinSil=1, somP=0); d["_"]["rap"] = 1.35; c["sinB"] = "R"; s.ch.append(d)
    if visto(t, T_V12 + .36, T_HI12 - .12):      # el tirón: las dos manos por delante de los barrotes 1 y 3
        for q in "LR": d = copy.deepcopy(c); d.update(id="pr" + q, zBias=1.2, soloB=q, noContacto=1, sinSil=1, somP=0); s.ch.append(d)
        c["sinB"] = "LR"
    if visto(t, T_RS0 - .30, 43.40):      # cuchara y brocha, por delante del barrote; la otra mano se sujeta al de al lado
        for q in "LR": d = copy.deepcopy(c); d.update(id="pr" + q, zBias=1.2, soloB=q, noContacto=1, sinSil=1, somP=0); s.ch.append(d)
        c["sinB"] = "LR"
    b = []      # limaduras: salen de la punta en cada pasada, más cuanto más aprieta
    for j, (a, dd) in enumerate(RSC):
        for k_ in range(int(4 + 26 * dd)):
            t0 = T_RS0 + a + .13 * H(k_, j); y = t - t0
            if 0 < y < .55: x_ = x0 + .03 + (.10 + .45 * H(k_, j + 9)) * y; h_ = raspa(t0) + (.25 + .5 * H(k_, j + 5)) * y - 4.9 * y * y; b.append([round(x_, 3), round(h_, 3), round(.05 + .10 * y, 3), round(.0045 + .004 * H(k_, 3), 4), round(y * 14 + k_, 2), k_])
    if b: s.fx.append(dict(t="lasca107", col="#dfe8ee", col2="#8d99a4", tin="#2a3038", b=b))
    if visto(t, T_TP0, T_TP1 + .3):
        for j in range(4): gotas(s, T_TP0 + .25 + .48 * j, [x0 + .02, 1.62 - .65 * tapa(T_TP0 + .25 + .48 * j), .06], [.05, .1, .1], 2, 40 + j, "#ff7318", .010, .45, disp=.25)
    if visto(t, T_GLL + .30, T_GLL + 1.0):      # lo muerde: migas
        y = t - T_GLL - .30; h = [f[0] + .06, 1.30, f[1] + .1]; s.fx.append(dict(t="lasca107", b=[[round(h[0] + (H(j, 1) - .3) * .7 * y, 3), round(h[1] + .5 * H(j, 2) * y - 3.6 * y * y, 3), h[2], .010 + .010 * H(j, 3), round(j + y * 12, 2), j] for j in range(9) if h[1] - 3.6 * y * y > .05]))
# ================= FRASES 13-17: la puerta de la calle =================
XF = -13.42; LL = [-13.90, 1.15, .72]; T_GOL = T_HI13 - .16      # clonc
def corre(t): return camino(t, [(T_F12, BX[2] - .10, .85), (T_V13 - .12, -.95, .72), (T_V13 + .55, -3.4, .95), (T_GOL, XF - .22, 1.22), (T_GOL + .11, XF - .22, 1.22), (T_GOL + .46, XF + .46, 1.12), (T_DET + .1, XF + .36, 1.02), (T_V14 + .1, XF + .36, 1.0), (T_V14 + .5, XF + .30, .84), (99, XF + .30, .84)])
def f13_preso(t, s):
    if t < T_F12 + .02 or visto(t, T_C1, T_C2): return
    g = T_GOL; ent = T_DEV + .95; sal = T_BAS - .1
    if t < T_C1: f, d, v, vx = corre(t); lg, w, b, k = anda("pr", d, v, vx, 300, 230); lg = lg if k > .08 and t < g - .02 else None
    else: f, lg, w, k = va("pr", t, [(T_C2, XF + .42, 2.12), (T_AB16 + .16, XF + .42, 2.12), (T_DEV - .05, XF + .42, 1.88), (sal, XF + .42, 1.86), (sal + .35, XF + .2, 1.45), (sal + 1.7, -16.3, 1.35)], 130, 90)
    L, R = bra(w, .34, 1.0, .2); nu = visto(t, T_V13 + .26, g + .34) or visto(t, T_SUE + .12, T_LLA - .06) or t > sal + .12; q = math.sin(t * 31) * .012 * visto(t, T_SUE, T_C1); po = 3.2 * hop(lin(g + .11, g + .46, t)); ch_ = visto(t, g - .02, g + .15)
    gg = visto(t, ent, 99); ap = golpe(t, ent, 5, 18) if t > ent else 0; mece = .010 * math.sin(t * 4.6); G = gsale(t)[0] if t < ent else [f[0] - .14, .44 + mece, f[1] + .15] if nu else [f[0] + .06, .52 + mece - .03 * ap, f[1] + .01]; ab = asa(G, -.05, .19), asa(G, .13, .36 + .02 * math.sin(t * 4.6))
    c = pj(s, "pr", "pr", [f[0], f[1]], dict(rap=1.35, c=[(0, "k_sospecha"), (T_V13 - .1, "k_contento"), (g, "k_mareo"), (g + .84, "k_asco"), (T_DET, "k_duda"), (T_SUE + .05, "k_susto"), (T_LLA - .05, "k_panico"), (T_V14 + .10, "k_miedo"), (T_VI14 + .1, "k_sorpresa"), (T_C2, "k_preocupado"), (T_AB16 + .25, "k_sorpresa"), (T_DEV + .30, "k_duda"), (T_G16 - .15, "k_sorpresa"), (ent, "k_llanto"), (T_YA, "k_contento"), (T_YA + .7, "k_alivio")],
        L=[(0, L), (g - .12, (-.40, 1.40)), (g, (-.54, 1.30)), (g + .16, (-.50, 1.02)), (g + .46, (-.34, 1.10)), (g + .72, (-.10, 1.22)), (g + .92, (-.16, 1.06)), (T_DET + .05, (-.34, .84)), (T_SUE, (-.24, 1.14)), (T_LLA, (-.20, 1.26)), (T_V14 + .12, (-.34, 1.44)), (T_VI14 + .2, (-.28, 1.30)), (T_C2, (-.30, .84)), (T_AB16 + .3, (-.36, 1.16)), (T_DEV, (-.28, .92)), (T_G16 - .1, (-.40, 1.20)), (ent - .16, ab[0])], R=[(0, R), (g - .12, (.40, 1.40)), (g, (.54, 1.34)), (g + .16, (.52, .98)), (g + .46, (.38, 1.02)), (g + .80, (.10, 1.24)), (T_DET, (.30, .90)), (T_SUE, (.22, 1.10)), (T_LLA, (.18, 1.24)), (T_V14 + .12, (.32, 1.46)), (T_VI14 + .2, (.30, 1.24)), (T_C2, (.28, .90)), (T_AB16 + .3, (.32, 1.10)), (T_DEV, (.24, .84)), (T_G16 - .1, (.44, 1.16)), (ent - .20, ab[1])],
        le=[(0, -4), (T_V13, -10), (g - .02, 0), (g + .13, 6), (g + .42, -9), (g + .66, 8), (g + .88, -5), (T_DET, 3), (T_SUE, -5), (T_LLA, 6), (T_V14 + .1, 9), (T_VI14 + .3, 2), (T_C2, 0), (T_AB16 + .3, 6), (T_G16 - .1, -7), (ent, 3), (ent + .4, -5), (ent + .8, 4), (T_YA, -5), (T_YA + .4, 5), (T_YA + .75, -3), (sal, 0)], lk=[(0, (-.8, 0)), (T_V13, (-.8, .1)), (g + .1, (0, 0)), (g + .62, (.6, -.2)), (T_DET, (-.5, .2)), (T_SUE + .02, (-.7, .2)), (T_LLA, (-.6, .1)), (T_V14, (-.8, .1)), (T_C2, (.6, 0)), (T_AB16 + .25, (.9, .1)), (T_DEV + .3, (.5, -.3)), (T_G16, (.6, -.2)), (ent, (.3, -.7)), (T_YA, (.6, .1)), (T_YA + .7, (.2, -.6))],
        ti=[(0, 3), (T_V13, -4), (g, -3), (g + .13, 6), (g + .40, -10), (g + .64, 11), (g + .86, -7), (T_DET, -6), (T_LLA, 5), (T_V14 + .1, -7), (T_VI14 + .2, 5), (T_C2, 3), (T_AB16 + .3, -6), (T_DEV + .3, 7), (T_G16, -5), (ent, 10), (ent + .4, -7), (ent + .8, 11), (T_YA, -8), (T_YA + .4, 6), (T_YA + .7, -6), (sal + .1, 0)], be=[(0, -10), (T_V13, -16), (g + .02, 26), (g + .4, -8), (T_SUE, 8), (T_LLA, -16), (T_C2, 6), (T_AB16 + .3, -10), (ent, 14), (sal, 0)], sq=[(0, 1), (g - .01, .80), (g + .12, 1.14), (g + .30, 1)], hd=[(0, (0, 0, 0)), (g + .15, (60, 0, 0)), (g + .34, (-60, 0, 0)), (g + .44, (0, 0, 0))], imp=[ (T_SUE + .04, .06), (T_LLA, -.05), (T_V14 + .1, .08), (T_AB16 + .28, .05), (T_G16 - .1, .06), (ent + .02, -.06)]), legs=lg, air=.05 * max(0, po) if visto(t, g, g + .5) else 0, nuca=1 if nu else None)
    if t > ent - .20: encima(s, c, zb=.12 if nu else .6, av=-.07 if nu else .12, cod=None if nu else .9)
    if gg: s.ch.append(gal("ga", G, 1.2, round(3 * math.sin(t * 2.7), 2), 1, zb=0 if nu else .3, cara="guapa" if t < T_YA + .3 or t > T_BAS + .4 else "chulo", sinpatas=1, hx=round(-60 + 14 * math.sin(t * 3), 1), hy=-10, hr=round(-8 + 6 * math.sin(t * 2.1), 1), al=round(.6 * max(0, golpe(t, ent, 4, 20)), 3), mx=-.3))      # en sus brazos; de espaldas asoman por un lado la cabeza y el pecho
    if visto(t, g, g + .5): sacude(s, g, 16, 7, .4); polvo(s, g + .02, [XF - .25, 1.7, 1.2], .22, 5, 120, .5, "#d5dcde", .5)
T_LL0 = T_F14 + .02; T_LL1 = T_C2 + .16; T_LL2 = T_AB16 + .58      # las cuelga, las coge del cinto, las vuelve a colgar
T_SAC = T_G16 - .32; T_ENT = T_DEV + .95
def gsale(t): u = kl(t, [(T_SAC - .16, 0), (T_SAC + .14, .48), (T_SAC + .32, .60), (T_ENT, 1)]); return [lerp(-13.22, -12.93, ss(.40, .75, u)), lerp(.46, .52, u) + .05 * hop(lin(.5, 1, u)), lerp(.98, 1.87, u)], u
def f13_viejo(t, s):
    if t < T_V14 - .22 or visto(t, T_C1, T_C2): return
    ga = T_DEV - .05; sac = T_G16 - .32; ent = T_DEV + .95
    if t < T_C1: K = [(T_V14 - .25, -12.55, 2.75), (T_V14 + .22, -12.62, 1.80), (99, -12.62, 1.76)]
    else: K = [(T_C2, -13.30, 1.40), (T_AB16 + .16, -13.30, 1.40), (T_DEV - .05, -12.95, .98), (T_F17 + .3, -12.95, .98), (T_F17 + 1.2, -12.6, 1.1)]
    lle = visto(t, 0, T_LL0 + .14) or visto(t, T_LL1, T_LL2)      # en la mano; si no, al cinto
    f, lg, w, k = va("gv", t, K, 100, 60); gi = ss(T_V16 + .02, T_AB16 + .12, t); en_ = ss(T_LL1 + .10, T_LL1 + .19, t); gir = ss(T_LL1 + .22, T_LL1 + .32, t); ce = anca([LL[0] + .24, LL[1] + .02 + .02 * gir, LL[2] + .30 - .12 * en_]); q = 14 * math.sin(t * 8) * (.4 + math.exp(-max(0, t - T_V14) * 2))
    capa = ss(ga, ga + .28, t) * (1 - ss(ent, ent + .4, t)); hm = [f[0] + .10, .95, f[1] + .26]      # donde coge la gallina
    if visto(t, T_C2, T_AB16 + .5): s.ex["farol"] = dict(p=[-12.5, 1.75, .95], i=round(.34 * (1 - ss(T_AB16 + .05, T_AB16 + .45, t)), 3))      # que se lea la cerradura
    G, u = gsale(t); deb = asa(G, -.05, .19); ala = asa(G, .13, .36)
    c = pj(s, "gv", "gv", f, dict(rap=1.2, c=[(0, "k_sospecha"), (T_V14 + .25, "k_deadpan"), (T_VI14 + .1, "k_pillo"), (T_C2, "k_deadpan"), (T_AB16 + .2, "k_aburrido"), (ga, "k_sospecha"), (T_G16 - .1, "k_pillo"), (ent + .1, "k_deadpan"), (T_YA + .1, "k_aburrido"), (T_BAS - .05, "k_deadpan"), (T_BAS + .35, "k_guinio")],
        L=[(0, (-.30, .84)), (T_VI14, (-.34, .72)), (T_C2, (-.32, .80)), (ga, (-.30, .80)), (sac - .08, deb), (ent + .02, (-.42, 1.02)), (ent + .35, (-.32, .78)), (T_V17 + .1, (-.40, 1.10)), (T_YA - .1, (-.12, .84)), (T_YA + .35, (-.16, .92)), (T_YA + .6, (-.42, 1.12)), (T_BAS, (-.34, .82)), (T_F17, (-.26, .92))], R=[(0, (.40, .90)), (T_V14 + .22, (.40, 1.26)), (T_VI14 + .15, (.44, 1.08)), (T_LL0, (.05, .84)), (T_C2, (.05, .84)), (T_LL1 + .03, ce), (T_AB16 + .40, (.05, .84)), (T_LL2 + .04, (.18, .90)), (sac + .16, ala), (ent + .02, (.10, 1.06)), (ent + .35, (.32, .76)), (T_V17 + .3, (.42, 1.16)), (T_YA - .1, (.14, .82)), (T_YA + .22, (.18, .92)), (T_YA + .45, (.12, .82)), (T_YA + .75, (.40, 1.18)), (T_BAS + .05, (.36, .90)), (T_F17 - .1, (.30, .80))],
        le=[(0, 5), (T_V14 + .25, -2), (T_C2, 7), (T_AB16, 10), (ga, -4), (sac, 3), (ent - .2, -9), (ent + .2, 1), (T_V17 + .2, -4), (T_YA - .1, 4), (T_YA + .6, -5), (T_BAS, 3)], lk=[(0, (.7, 0)), (T_VI14 + .1, (.5, .1)), (T_C2, (.7, -.1)), (T_AB16 + .3, (-.5, .1)), (ga, (-.2, -.6)), (T_G16 - .1, (-.7, -.1)), (T_V17 - .05, (-.7, .1)), (T_YA, (0, 0)), (T_BAS - .05, (-.7, .1)), (T_BAS + .35, (-.6, .1))],
        ti=[(0, 5), (T_V14 + .25, -5), (T_VI14 + .2, 4), (T_C2, -6), (T_AB16 + .1, 6), (ga, 7), (sac, -4), (ent, -7), (T_V17, 0), (T_YA, 5), (T_BAS, -5), (T_BAS + .4, 7)], be=[(0, 4), (T_V14 + .2, -8), (T_C2, 10), (ga, 12), (ent, -14), (T_V17, 2), (T_YA, -6), (T_BAS, 5)], imp=[(T_V14 + .24, -.05), (T_AB16 + .10, -.05), (ent, -.04), (T_BAS + .1, .04)], b=[(T_V17, T_F17)]), legs=lg, capa=round(capa, 3), sinllaves=1 if lle else None,
        oR=O("llaves", .8, round(q if t < T_C1 else (-88 * ss(T_LL1 - .04, T_LL1 + .08, t) + 52 * gir) * (1 - ss(T_AB16 + .32, T_AB16 + .42, t)), 1), m=round(q if t < T_C1 else 8 * math.sin(t * 9), 1)) if lle else None)
    if t > T_C2 and visto(t, sac - .16, ent):
        encima(s, c); s.ch.append(gal("ga", G, 1.2, round(6 * hop(u), 2), 1, zb=round(-.3 + .6 * ss(.50, .62, u), 3), cara="susto" if t < T_G16 - .05 else "guapa", sinpatas=1, al=round(.7 * hop(ss(sac + .1, ent, t)), 3), hx=round(-60 * u, 1), hy=round(lerp(50, -10, ss(sac - .16, sac + .2, t)), 1), hr=-6, mx=.2))
def puerta(t, s):
    if t > T_SUE - .35 and t < T_C1: s.ex["sombraV"] = dict(op=round(ss(T_SUE - .30, T_SUE + .25, t) * (1 - ss(T_V14, T_V14 + .5, t)), 3), z=round(kl(t, [(T_SUE - .3, 2.3), (T_LLA, 1.55), (T_V14 + .3, 1.35)]), 3), k=round(kl(t, [(T_SUE - .3, .8), (T_LLA, 1.0), (T_V14, 1.12)]), 3), m=round(16 * math.sin(t * 8.5), 1))
    if t > T_C2: s.ex["calle"] = round(kl(t, [(T_AB16 + .16, 0), (T_AB16 + .85, .85), (T_DEV + .6, 1), (99, 1)]), 3)
# ================= FRASE 15: aquel día =================
def f15(t, s):
    if not visto(t, T_C1, T_C2): return
    y = kl(t, [(T_C1, 1.37), (T_C1 + .20, 1.37), (T_C1 + .55, 1.27), (T_C1 + .72, 1.26), (T_P15 + .16, 1.12)]); a1 = T_P15 + .22; q = [BX[2] + .012, y, .06]
    f, lg, w, k = va("gv", t, [(T_C1, .19, .46), (99, .19, .46)]); rd = kl(t, [(a1, -54), (a1 + .26, 14), (a1 + .55, -16), (T_SEC + .12, 12), (T_F15 - .1, -4)])
    pj(s, "gv", "gv", f, dict(rap=1.25, c=[(0, "k_deadpan"), (T_C1 + .55, "k_sospecha"), (a1 + .18, "k_duda"), (T_SEC - .16, "k_sorpresa"), (T_SEC + .20, "k_pillo"), (T_F15 - .04, "k_orgullo")],
        L=[(0, punta(q, 126, .9, "gv", 176, f) if t < a1 else (-.40, 1.02)), (a1, (-.61, 1.52 + .012 * math.sin(t * 9))), (T_SEC + .30, (-.60, 1.48)), (T_F15 - .02, (-.61, 1.54))], R=[(0, (.28, .80)), (T_C1 + .5, (.24, .96)), (a1 + .1, (.32, .84)), (T_SEC - .12, (.36, 1.04)), (T_SEC + .24, (.24, .82))], le=[(0, -5), (T_C1 + .5, -2), (a1 + .05, 2), (a1 + .30, -1), (T_SEC - .12, 1.5), (T_SEC + .24, -.5), (T_F15 - .04, 2.5)], lk=[(0, (-.8, .2)), (T_C1 + .5, (-.8, -.2)), (a1 + .10, (-.95, -.1)), (T_SEC + .24, (-.9, -.1)), (T_F15 - .04, (-.2, .1))], ti=[(0, -4), (T_C1 + .5, 4), (a1 + .15, -7), (T_SEC - .12, 2), (T_SEC + .24, -4), (T_F15 - .04, 2)], be=[(0, 8), (T_C1 + .5, 16), (a1 + .15, 14), (T_SEC - .14, -12), (T_SEC + .24, 4)], imp=[(T_SEC - .14, .06), (T_F15 - .04, -.04)]), legs=lg, oL=O("dedo", .9, round(rd, 1)))
    fp, lp, _, _ = va("pr", t, [(T_C1, -1.02, -1.25), (T_C1 + .55, -1.02, -1.25), (a1 + .05, -1.46, -1.30), (99, -1.46, -1.30)], 130, 90)      # se aparta de susto
    pj(s, "pr", "pr", fp, dict(c=[(0, "k_miedo"), (T_P15 + .1, "k_panico"), (T_SEC + .28, "k_preocupado"), (T_F15 - .04, "k_contento")], L=[(0, (-.18, 1.1)), (T_P15 + .3, (-.12, 1.2)), (T_SEC + .3, (-.26, .9))], R=[(0, (.18, 1.12)), (T_P15 + .3, (.12, 1.22)), (T_SEC + .3, (.26, .88))], lk=[(0, (.8, 0))], ti=[(0, 4), (T_P15 + .2, -5), (T_SEC + .3, 6)], le=[(0, 0), (T_P15 + .3, -5), (T_SEC + .3, 3)]), legs=lp, zBias=.02)
# ================= FRASE 18: el alcaide se queda con la reja en la mano =================
def f18(t, s):
    if t < T_F17 - .1: return
    a = T_F17 + .10; K = [(a, -7.4, .85), (T_AL18 + .05, -3.05, .85), (T_AG18 + .10, -1.66, .50), (T_DER, -1.66, .50), (T_DER + .30, -2.04, .66), (99, -2.04, .66)]
    f, lg, w, k = va("al", t, K, 210, 110); L, R = bra(w, .40, .74); g = T_AG18 + .12; bar = lambda y, d=0: anca([BX[0] - .02 - d, y, .05]); te = math.sin(t * 44) * ss(T_RE18 + .1, T_DER, t) * (t < T_DER); ti1, ti2 = hop(lin(T_RE18 + .10, T_RE18 + .42, t)), hop(lin(T_RE18 + .56, T_DER, t)); f = [f[0] - .07 * ti1 - .12 * ti2 + .010 * te, f[1]]; cae = t - T_DER
    pj(s, "al", "al", f, dict(rap=1.2, c=[(0, "k_contento"), (a + .7, "k_chulo"), (T_AL18 + .1, "k_orgullo"), (g - .1, "k_rabia"), (T_RE18 + .10, "k_esfuerzo"), (T_RE18 + .42, "k_duda"), (T_RE18 + .60, "k_esfuerzo"), (T_DER + .02, "k_ido"), (T_ELL - .1, "k_sorpresa"), (T_MA18 + .05, "k_miedo"), (T_F18 + .1, "k_panico"), (T_V19 + .4, "k_hierve")],
        L=[(0, (-.42, .86)), (a + .7, (-.44, .98)), (T_AL18, (-.40, .84)), (g + .1, (-.46, .92)), (T_RE18 + .2, (-.40, 1.02)), (T_DER + .1, (-.52, 1.14)), (T_ELL, (-.44, .82)), (T_MA18, (-.50, 1.10)), (T_F18 + .1, (-.30, 1.36))], R=[(0, R), (g - .06, bar(1.34)), (T_RE18 + .34, bar(1.34, .02 + .01 * te)), (T_DER, bar(1.34, .03)), (T_DER + .18, (.50, 1.16)), (T_ELL - .1, (.46, 1.30)), (T_MA18, (.42, 1.10)), (T_F18, (.48, 1.36)), (T_V19 + .3, (.44, 1.0))],
        le=[(0, -4), (T_AL18, 5), (g, 8), (T_RE18 + .08, -9 + 2 * te), (T_RE18 + .42, 3), (T_RE18 + .56, -13 + 3 * te), (T_DER + .04, -13), (T_DER + .35, 3), (T_ELL, 6), (T_MA18 + .1, -4), (T_F18 + .1, -7)], lk=[(0, (.5, .1)), (a + .7, (.2, 0)), (T_AL18, (.8, .1)), (g, (.8, .2)), (T_RE18 + .3, (.7, .1)), (T_DER + .05, (.8, .3)), (T_ELL - .1, (.7, .1)), (T_MA18 + .05, (0, 0)), (T_F18 + .1, (.7, -.4)), (T_V19 + .3, (.8, .1))],
        ti=[(0, 4), (a + .7, -4), (T_AL18, 5), (g, -6), (T_RE18 + .1, 6), (T_RE18 + .42, -5), (T_RE18 + .56, 8), (T_DER + .05, -10), (T_ELL - .1, 7), (T_MA18, -5), (T_F18 + .1, 6)], be=[(0, -10), (T_AL18, 6), (g, 14), (T_RE18 + .35, -20), (T_DER + .05, -30), (T_ELL, 12), (T_MA18 + .1, -6)], imp=[(g + .02, -.05), (T_DER + .06, .09), (T_MA18 + .05, .06)]), legs=lg, serv=1, oL=O("sarten", .9, round(104 + 8 * w + 14 * golpe(t, T_DER, 3, 10), 1)), oR=O("barrote", .9, round(kl(t, [(T_DER, 0), (T_DER + .2, 26), (T_ELL, 8), (T_MA18, -12), (T_F18, 16), (99, 4)]), 1), l=420, boca=1) if t >= T_DER + .20 else None, zBias=round(.30 + 1.1 * ss(T_DER + .10, T_DER + .25, t) * (1 - ss(T_DER + .95, T_DER + 1.15, t)), 3))
    if t > T_DER:
        for j in range(5): polvo(s, T_DER + .45 + .22 * j, [-1.2 + .52 * j, .06, .20], .38, 7, 140 + j, 1.0, "#e6c9b4", .5)
# ================= FRASE 19: toda la cárcel pide pintura =================
CEL = [(3.2, "p1", 0, 0, 0), (6.4, "p2", .35, 0, 0), (9.6, "p3", .78, 0, 0), (12.8, "p1", 1.10, 0, 0)]
def f19(t, s):
    if t < T_RE18: return
    for j, (x, c_, d, op, y0) in enumerate(CEL):      # op = celda de enfrente (z 2,6)
        a = T_V19 + .16 + d; z = 3.02 if op else -1.30 if j == 2 else -.42; sa = back(lin(a, a + .30, t), 1.6); q = math.sin(t * 9 + j * 2) * .04 * lin(a + .2, a + .5, t); la = "R" if not op else "L"; o_ = "L" if la == "R" else "R"; h = [x + .53, 1.12 + q, lerp(-.36, .36, sa)] if j != 2 else [x + .36, 1.16 + q, lerp(-.36, .22, sa)]; sg = 1 if la == "R" else -1
        P_ = {la: [(0, (sg * .26, .84)), (a - .08, (sg * .30, 1.04)), (a, anca(h))], o_: [(0, (-sg * .26, .84)), (a + .1, (-sg * .32, 1.24)), (a + .55, (-sg * .36, 1.46)), (a + 1.0, (-sg * .28, 1.20)), (a + 1.4, (-sg * .38, 1.46)), (a + 1.9, (-sg * .30, 1.16))]}
        for v in (0, 1):      # el cuerpo detrás de los barrotes; el brazo que sale, por delante
            pj(s, c_, "c%d%s" % (j, "b" * v), [x + (.19 if not op else -.05), y0, z] if y0 else [x + (.08 if j == 2 else .19), z], dict(rap=1.3, c=[(0, "k_sospecha"), (a - .1, "k_contento"), (T_PID + .13 * j, "k_pillo"), (T_P19 + .1 * j, "k_carcajada")], le=[(0, 0), (a, 6 * sg), (a + .6, 0), (a + 1.1, 7 * sg)], lk=[(0, (-.5, 0)), (a, (-.6, .1)), (a + .9, (.2, 0))], ti=[(0, 4), (a, -7), (a + .5, 6), (a + 1.0, -6), (a + 1.5, 5)], be=[(0, 4), (a, -14), (a + .8, 6)], imp=[(a, .06), (a + .7, -.05)], **P_), legs=quieta(c_, t, j), **(dict(zBias=1.2, soloB=la, noContacto=1, sinSil=1, somP=0, **{"o" + la: O("bote", (1.5 if j == 2 else .85) * 1.52 / MD[c_][0], round(9 * math.sin(t * 9 + j * 2 - .8) * lin(a + .1, a + .4, t), 1), vacio=1)}) if v else dict(zBias=0, sinB=la)))
# ================= CÁMARA =================
A1 = V8((-3.72, 1.46, -1.22), (-1.10, 1.22, -.47), 50); A2 = V8((-3.55, 1.42, -1.44), (-1.04, 1.18, -.56), 51)
def AA(t): p = kl(t, [(0, (-3.72, 1.46, -1.22)), (T_NAD - .5, (-3.60, 1.43, -1.38)), (T_TOC + .2, (-2.98, 1.43, -1.66)), (T_F1 + .3, (-2.90, 1.43, -1.68))]); l = kl(t, [(0, (-1.10, 1.22, -.47)), (T_NAD - .5, (-1.06, 1.19, -.54)), (T_TOC + .2, (-.72, 1.20, -.36)), (T_F1 + .3, (-.70, 1.20, -.34))]); return V8(p, l, lerp(50, 56, ss(T_NAD - .5, T_TOC + .2, t)))
def BB(t): p = kl(t, [(T_APO, (-3.36, 1.50, 1.84)), (T_ESP, (-3.12, 1.48, 1.96)), (T_F3, (-2.94, 1.48, 2.02))]); l = kl(t, [(T_APO, (-.32, 1.26, .30)), (T_VA, (-.30, 1.26, .46)), (T_ESP - .15, (.04, 1.25, 1.24)), (T_RIS, (.10, 1.24, 1.30)), (T_F3, (.10, 1.24, 1.24))]); return V8(p, l, 55)
C1 = V8((-3.80, 1.50, .72), (-3.80, 1.26, -3.0), 54); C2 = V8((-3.95, 1.46, .36), (-3.84, 1.24, -3.0), 53)
D1 = V8((-8.62, 1.50, .42), (-8.50, 1.24, -3.4), 54); D2 = V8((-8.34, 1.48, .12), (-8.36, 1.28, -3.4), 54); D3 = V8((-8.16, 1.44, -.86), (-7.93, 1.20, -3.4), 40)
E1 = V8((-3.95, 1.45, -1.12), (-.62, 1.20, -.72), 46); E2 = V8((-3.55, 1.42, -1.22), (-.48, 1.18, -.66), 46)
F1 = V8((-2.85, 1.48, 1.95), (-.06, 1.28, .86), 51); F2 = V8((-2.45, 1.46, 1.85), (.04, 1.28, .80), 48)
G1 = V8((-3.60, 1.46, 2.12), (-.74, 1.26, .35), 53); G2 = V8((-1.06, 1.44, 2.42), (-.90, 1.34, .10), 60); G2B = V8((-.92, 1.42, 2.30), (-.86, 1.33, .10), 60)
G3 = V8((-3.36, 1.48, 2.32), (-.86, 1.28, .20), 55); G4 = V8((-3.12, 1.46, 2.36), (-.78, 1.26, .24), 54)
H1 = V8((-1.10, 1.45, 2.00), (-.42, 1.27, -.6), 50); H2 = V8((-.88, 1.42, 1.50), (-.42, 1.30, -.6), 52)
H3 = V8((-.62, 1.52, 2.36), (-.40, 1.06, 0), 60); H4 = V8((-.25, 1.55, 2.42), (-.36, 1.00, 0), 64)
I1 = V8((-.60, 1.40, .92), (-.55, 1.33, -.35), 58); I2 = V8((-.51, 1.38, .74), (-.52, 1.32, -.35), 58)
J1 = V8((-.95, 1.44, 1.52), (-.42, 1.26, -.5), 52); J2 = V8((-1.30, 1.46, 2.32), (-.42, 1.16, .0), 55)
def KK(t): x = corre(max(t, T_V13 - .1))[0][0]; k = ss(T_V13 - .2, T_GOL, t); return V8((kl(t, [(T_F12, -1.45), (T_V13 + .35, -1.55), (T_V13 + .9, -2.75), (T_V13 + 1.4, -5.6), (T_GOL - .30, -8.8), (T_GOL + .45, -10.6), (99, -10.6)]), 1.48, 2.20 - .75 * k), (x + .42 - 1.07 * k, lerp(1.36, 1.28, k), .95 + .25 * k), lerp(62, 54, ss(T_V13 + .3, T_V13 + 1.1, t)))
L1 = V8((-10.60, 1.48, 1.56), (-13.6, 1.28, 1.13), 53); L2 = V8((-10.05, 1.50, 1.46), (-13.4, 1.28, 1.45), 56)
def MM(t): p = kl(t, [(T_C1, (-.08, 1.42, 2.46)), (T_P15 + .05, (-.03, 1.41, 2.42)), (T_SEC - .12, (.03, 1.43, 2.32)), (T_C2, (.03, 1.43, 2.24))]); l = kl(t, [(T_C1, (-.06, 1.26, .30)), (T_P15 + .05, (-.02, 1.28, .30)), (T_SEC - .12, (.03, 1.37, .30)), (T_C2, (.03, 1.38, .30))]); return V8(p, l, 58)
N1 = V8((-10.10, 1.50, 1.46), (-13.6, 1.24, 1.38), 54); N0 = V8((-11.36, 1.44, 1.14), (-13.9, 1.27, 1.12), 49); N2 = V8((-10.30, 1.48, 1.52), (-13.6, 1.20, 1.44), 54)
def QQ(t): x = kl(t, [(T_F17 - .30, -9.6), (T_F17 + .55, -6.2), (T_AL18 - .1, -1.75), (T_AG18 + .35, .45), (99, .45)]); return V8((x, 1.50, 2.22), (x - 2.3, 1.36, .70), 60)
Q1 = V8((.75, 1.50, 2.36), (-1.66, 1.27, .22), 60); Q2 = V8((1.00, 1.48, 2.40), (-1.62, 1.20, .22), 60)
def RR(t): x = kl(t, [(T_F18, .95), (T_V19 + .5, 1.45), (T_PID, 4.6), (T_FIN + .12, 9.66), (99, 9.80)]); e = ss(T_PID - .1, T_FIN + .1, t); return V8((x, lerp(1.48, 1.68, e), lerp(2.14, 1.46, e)), (x + lerp(2.5, .20, e), lerp(1.22, 1.14, e), lerp(-.02, -.10, e)), lerp(56, 58, e))
def _pl():
    return [(0, 0, AA, {}), (T_F1 - .35, 1.35, BB, {}),
            (T_F3 - .30, 1.10, dl(C1, C2, T_V4 + .2, T_F4), {}), (T_F4 - .16, 1.66, dl(D1, D2, T_QUE, T_F5), dict(ctr=((-3.9, 1.5, -1.75), (-7.2, 1.5, -2.6)), g=(.02, .95), mira=((-8.9, 1.35, -3.1), .42, .70))), (T_HUE - .75, .95, dl(D3, D3, 0, 1), {}),
            (T_F5 - .12, 1.75, dl(E1, E2, T_PIN, T_NOC), dict(ctr=((-9.4, 1.5, 1.6), (-6.3, 1.5, 2.0)), g=(0, .62), mira=((-1.0, 1.24, -.55), .45, .62))), (T_NOC - .15, 1.45, dl(F1, F2, T_RUI, T_F7), {}),
            (T_F7 - .15, 1.20, dl(G1, G1, 0, 1), {}), (T_EST - .15, 1.35, dl(G2, G2B, T_MA8 + .4, 29.3), {}), (T_PAR - .06, 1.10, dl(G3, G4, T_PAR, T_F9), {}),
            (T_F9 + .05, 1.25, dl(H1, H2, T_V10 + .4, T_CRAC), {}), (T_CRAC - .02, 1.05, dl(H3, H4, T_COM, T_REB), {}), (T_REB - .05, 1.15, dl(I1, I2, T_NO11, T_V12), {}),
            (T_F11 + .20, 1.25, dl(J1, J2, T_ABR, T_P12), {}), (T_F12 - .25, .90, KK, {}), (T_GOL - .10, .80, dl(L1, L2, T_GOL + .3, T_F14), {}),
            (T_C1, 0, MM, {}), (T_C2, 0, dl(N0, N0, 0, 1), {}), (T_AB16 + .10, .85, dl(N1, N2, T_C2, T_F17), {}),
            (T_F17 - .22, 1.10, QQ, {}), (T_AG18 - .20, 1.05, dl(Q1, Q2, T_RE18, T_F18), {}), (T_F18 - .10, 1.10, RR, {})]
PLAN = _pl()
# ================= LUZ Y REJA =================
T_CO5 = 576.5 / 30      # el tabique se esconde justo cuando la hoja morada de la puerta tapa todo el cuadro
def luz(t, s):
    s.ex.update(luzD=[-.5, .78, -.42], hemiI=.92, solI=.92, niebla=3, vin=.5, calor=0)
    if visto(t, T_C1, T_C2): h = 10.
    else: h = kl(t, [(0, 10.), (T_PIN + .5, 10.), (T_NOC + .55, 22.), (T_F6, 28.5), (T_F7 - .25, 28.5), (T_V8 + .45, 34.), (T_REB - .1, 34.), (T_NO11 + .1, 46.), (T_CAD - .55, 52.5), (T_CAD + .15, 58.), (T_F12 + .10, 58.), (T_V13 + .75, 70.), (T_SI + .1, 76.5), (T_AB16 + .15, 76.5), (T_G16, 77.8), (T_F17, 78.2), (T_V18 + .2, 82.), (99, 82.)])
    while h > 34.001: h -= 24
    s.ex["hora"] = round(h, 3)
    if t > T_DER: s.ex["pila"] = 8
def estado(i):
    global CAM, NT
    class S: pass
    s = S(); s.i = i; s.t = t = i / FPS; s.ch = []; s.ob = []; s.fx = []; s.bg = []; s.ex = {}; s.barr = {}; s.mun = None; NT = t; v = camara(t, PLAN); b_ = ss(T_AL0, T_EST + .55, t) * (1 - ss(T_PAR + .08, T_AL1, t)); v = [x + b_ * y for x, y in zip(v, (-.31, 0, .12, -.31, 0, 0, 5, 0))]; d_ = -.17 * hop(lin(T_PAR - .30, T_AL1, t)) ** 2; v[0] += d_; v[3] += d_; m = .010; v = [v[0] + m * N(t * .8, 2), v[1] + m * .7 * N(t * .9, 5)] + v[2:]; CAM = v
    s.ex["pila"] = 2 if t < T_V6 else 7; luz(t, s)
    for f in (f1_preso, f1_guardias, f4_juicio, f5_despacho, f6_preso, f8_preso, f8_alcaide, f8_pista, f7_viejo, rejas, f10_preso, f13_preso, f13_viejo, puerta, f15, f18, f19): f(t, s)
    if visto(t, T_F1 - .4, T_F1 + 1.05) or visto(t, T_CO5, T_RUI + .1): s.ex["corte"] = 1
    if s.barr: s.ex["barr"] = s.barr
    return dict(name=f"{i:05d}", t=round(t, 4), p=r3(v[:3]), l=r3(v[3:6]), fov=round(v[6], 3), roll=round(v[7], 3), chars=s.ch, obj3=s.ob, fx=s.fx, bgfx=s.bg, _cam=v, **s.ex)
cam_t = lambda t: camara(max(0, min(t, TOT - .01)), PLAN)
def todos(): F = muelles([estado(i) for i in range(NF)]); [f.pop("_cam") for f in F]; return F
