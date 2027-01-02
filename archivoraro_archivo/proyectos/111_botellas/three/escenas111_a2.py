# escenas111_a2.py — (se carga DESPUÉS de escenas111_a.py y usa sus ayudas) EL AVIÓN, tramo 3 (frase 8) y tramo 5 (frases 12-13). Nombres propios: los nuevos acaban en _a2.
# ================= TRAMO 3: «¿LOS QUIERES DEJAR SIN DORMIR?» =================
V8_a, QUI_a, DEJ_a, SIN_a, DOR_a, ESO_a, TAM_a, F8_a = ini(8), tw(8, "quieres"), tw(8, "dejar"), tw(8, "sin"), tw(8, "dormir"), tw(8, "eso"), tw(8, "también"), ult(8)
LL8_a = T_3 + .56      # ya dentro del avión
SOP_a2 = F8_a + .22      # vuelve a soplar
D_a2 = [-.36, -.80, .48]      # desde dónde se mira el avión en la subida: por debajo, por detrás y por la izquierda
def _sub(D, px=540, py=880, f=62, r=0):      # cámara a D metros del avión, con el avión en el píxel px,py
    p = [AV[i] + D_a2[i] * D for i in range(3)]; k = 960 / math.tan(rad(f) / 2); y = math.atan2(-D_a2[0], D_a2[2]) - math.atan((px - 540) / k); e = math.atan2(-D_a2[1], math.hypot(D_a2[0], D_a2[2])) + math.atan((py - 960) / k); return VA_a(p, math.degrees(y), math.degrees(e), f, r)
SUBE_a2 = KA_a([(T_3, VISTA_3), (T_3 + .06, VA_a((-.3, 3.2, 1.6), 4, 42, 60, 4)), (T_3 + .13, VA_a((-2.5, 12, 7), 22, 60, 64, 12)), (T_3 + .22, _sub(150, 560, 980, 62, 16)), (T_3 + .32, _sub(62, 560, 900, 62, 8)), (T_3 + .41, _sub(24, 540, 860, 64, -4)), (T_3 + .47, VA_a(av(-.9, -6.2, 2.6), 10, 58, 66, -6)), (T_3 + .51, VA_a(av(-.05, -1.9, 1.55), 2, 26, 62, -4)), (LL8_a, VA_a(av(.12, .10, 1.98), -1, 1, 58, -2)),
    (DEJ_a + .36, VA_a(av(.20, .31, 1.74), -1, -2.5, 54, 0)), (ESO_a - .05, VA_a(av(.16, .37, 1.56), -2, -4, 54, 1)), (TAM_a + .12, VA_a(av(.14, .42, 1.44), -2, -8, 54.5, 1)), (SOP_a2 - .10, VA_a(av(.12, .41, 1.38), -2, -7.5, 54.5, 1)), (T_4, VISTA_4)])
PLA3.append((T_3, 0, SUBE_a2, {}))
BA3_a = [LL8_a - .04, DOR_a + .30, ESO_a + .02]
_c8 = SUBE_a2(T_3 + .32); LU8_a2 = lunaEn(_c8, 690, 640, 3.3); NU8_a2 = [un(_c8, x, y, 520) + [w, o, k, c] for x, y, w, o, k, c in [(60, 1560, 330, .9, 0, '#5a80cc'), (1010, 1700, 360, .9, 1, '#4f74c4'), (1050, 300, 260, .8, 2, '#5a80cc'), (70, 250, 250, .75, 3, '#4f74c4')]]
def mundo3_a(t, s):
    k = ss(T_3, LL8_a, t); dy = t - T_3
    if dy < .30: de_b_a(t, s, FB2)
    e = s.ex; G = lambda a, b: round(lerp(e.get(a, 1), b, ss(0, .12, dy)), 4); f = ss(LL8_a - .12, LL8_a + .02, t); luz0 = mix(e.get("luzD", [-.55, .6, .5]), [-.35, .30, -.80], ss(.06, .14, dy))
    b = dict(avion=dict(p=AV), selva=1, base=1 if t < LL8_a else 0, far=5000, niebla=round(lerp(e.get("niebla", 1), 6, ss(0, .15, dy)), 3), hemiI=round(lerp(G("hemiI", 1.3), 1.1, f), 3), entI=round(lerp(G("entI", .95), .8, f), 3), luzD=r3(mix(luz0, [-.35, .5, -.6], f)), luna=LU8_a2 if dy > .08 and t < LL8_a else [-.3, .25, -.9, 1.2] if t >= LL8_a else e.get("luna", LU8_a2), azul=round(lerp(1, .8, f), 3),
        bomba=dict(p=r3([-.27, -.70 + bache_a(t, BA3_a), -1.28]), r=r3([.06 + .03 * math.sin(t * 2.6), .98 + .03 * math.sin(t * 1.9), .03 * math.sin(t * 2.2)]), cuelga=1.3), cajas=[dict(p=[-.78, -1.10, -3.0], r=[0, .25, 0]), dict(p=[-.74, -.73, -3.05], r=[0, .05, 0], v=1), dict(p=[-.05, -1.10, -3.6], r=[0, -.15, 0])])
    if dy > .08 and t < LL8_a: b["dof"] = 0; b["nubesP"] = NU8_a2
    M = []
    if .03 < dy < .30:      # las hojas pasan rozando: muy cerca, a los lados, cada una a su aire
        for j in range(20):
            d = ((H(j, 1) - dy * 5.5) % 1) * 2.0 + .45; a = H(j, 2) * 2 * pi; R = (430 + 330 * H(j, 3)) * (1 + .5 / d) * (1 + 1.6 * ss(.17, .30, dy)); M.append(un(CAM, 540 + R * .9 * math.cos(a), 960 + R * 1.5 * math.sin(a), d) + [round(.40 + .25 * H(j, 7), 2), round(H(j, 4) * 6, 2), round(H(j, 5) * 6, 2), round(H(j, 6) * 6, 2), [2, 3, 2, 1][j % 4]])
        b["matas"] = (e.get("matas") or []) + M
    if .14 < dy < .53:      # las que siguen cayendo: salen de la compuerta, se abren en abanico y las grandes rozan la cámara
        o = pr(CAM, av(0, -2, 0)); D = o[2]; B = []
        for j in range(64 if D > 34 else 40 if D > 14 else 16):
            v = (H(j, 21) - dy * (1.6 + H(j, 27))) % 1; d = .75 + (min(D, 46) - .75) * v ** 1.7; w = 1 - d / max(D, 1.5); a = H(j, 22) * 2 * pi; R = (120 + 620 * H(j, 23) ** .7) * (.15 + w ** 3) * (1 + .7 / d); B.append(bot(CAM, lerp(540, o[0], 1 - w * .8) + R * math.cos(a), lerp(960, o[1], 1 - w * .8) + 1.5 * R * math.sin(a), d, 180 + 360 * H(j, 24) + 500 * dy * (H(j, 28) - .5), 70 * (H(j, 25) - .5), round((1 + .9 * v) * min(1, (1.02 - v) * 8), 2)))
        b["botellas"] = [q for q in B if math.dist(q[:3], CAM[:3]) > .6]
    amb(s, **b)
CA3_a2 = [(T_3, .96, -3.75), (LL8_a - .10, .96, -3.75), (DEJ_a + .40, .86, -2.42), (ESO_a + .10, .80, -2.46), (TAM_a + .02, .80, -2.48), (TAM_a + .36, .66, -2.52), (F8_a + .06, .67, -2.52), (T_4 - .02, .84, -2.44)]      # el capitán se acerca por el pasillo y se arrima
def cable_a2(t, h=.42):      # punto del cable de la derecha, a h de alto
    q = s_bomba3_a2(t); k = (h - q[1]) / (1.3 - q[1]); return av(q[0] * (1 - .25 * k), h, q[2] * (1 - .25 * k))
def s_bomba3_a2(t): q = giro((0, .42, .66), (.06, .98, 0)); return [-.27 + q[0], -.70 + bache_a(t, BA3_a) + q[1], -1.28 + q[2]]
def sopla_a2(t): return dict(ex=dict(b='infla' if int(t * 7.5) % 2 else 'infla2'))      # mofletes hinchados que sueltan y cogen aire
def gente3_a(t, s):
    if t < T_3 + .30: return
    sa = bache_a(t - .05, BA3_a, .11); f = av(-.27, -1.14 + sa, -1.26); le = dict(MONTA); le["L"] = [-150 - 450 * sa, -60 - sa * 520]; le["R"] = [150 + 450 * sa, -60 - sa * 420]
    pj(s, 'bo', 'bo', f, dict(rap=1.3, c=[(0, "k_beso"), (DOR_a + .12, "k_sospecha"), (ESO_a - .06, "k_pillo"), (TAM_a + .02, "k_contento"), (SOP_a2 - .03, "k_beso")],
        L=[(0, LAB_a), (DEJ_a + .12, LAB_a), (DOR_a - .04, LAB_a), (DOR_a + .10, (-.14, 1.06)), (ESO_a - .04, (-.34, .98)), (TAM_a + .02, (-.40, .88)), (SOP_a2 - .10, (-.14, 1.06)), (SOP_a2 + .02, LAB_a)],
        R=[(0, (.42, .93)), (DEJ_a, (.50, 1.06)), (SIN_a + .08, (.44, .84)), (DOR_a + .22, (.50, .98)), (ESO_a - .04, (.52, .74)), (TAM_a - .02, (.40, .58)), (TAM_a + .30, (.44, .66)), (SOP_a2, (.46, 1.00))],
        lk=[(0, (0, 0)), (DOR_a + .10, (.85, .15)), (TAM_a + .02, (.15, -1.7)), (SOP_a2, (0, -.2))], ti=[(0, 3), (QUI_a, -4), (SIN_a, 4), (DOR_a + .12, 8), (ESO_a, 4), (TAM_a + .02, -9), (SOP_a2, 4)], le=[(0, 0), (QUI_a, -3), (SIN_a, 3), (DOR_a + .1, 5), (ESO_a, 6), (TAM_a + .02, -7), (SOP_a2 - .08, 4), (SOP_a2 + .05, -4)],
        sq=[(0, .97), (QUI_a, 1.03), (DEJ_a + .1, .96), (DOR_a, 1.02), (ESO_a, 1.03), (TAM_a + .04, .97), (SOP_a2 - .08, 1.04), (SOP_a2 + .06, .96)], b=[(ESO_a, F8_a)]), legs=le, n2=dict(ex=dict(o='OO', b='media', c=[[6, 14], [-44, -6]])) if TAM_a + .02 <= t < SOP_a2 - .03 else sopla_a2(t) if t < DOR_a + .02 or t >= SOP_a2 - .02 else None, noContacto=1, zBias=.75, oL=O('botella', 1.0, kl(t, [(0, 0), (DOR_a + .1, 0), (ESO_a, -16), (SOP_a2 - .12, -12), (SOP_a2 + .04, 0)])), oR=NADA)
    q, lg, w, v = va('ca', t, CA3_a2, 170, 130); c = av(q[0], -1.10, q[1]); cb = cable_a2(t, -.05); k = ss(DEJ_a + .30, ESO_a, t)
    pj(s, 'ca', 'ca', c, dict(rap=1.3, c=[(0, "k_duda"), (SIN_a, "k_preocupado"), (DOR_a + .10, "k_sospecha"), (TAM_a + .08, "k_sorpresa"), (SOP_a2, "k_duda")],
        L=[(0, (-.34, .86)), (DEJ_a + .10, anca(cb)), (TAM_a + .10, (-.40, .84)), (SOP_a2, anca(cb))], R=[(0, (.34, .84)), (V8_a + .1, (.56, .78)), (DEJ_a - .02, (.60, 1.30)), (SIN_a + .04, (.52, 1.12)), (DOR_a - .03, (.34, 1.34)), (ESO_a - .12, (.32, .92)), (TAM_a + .10, (.56, 1.34)), (SOP_a2 - .04, (.46, .92))],
        lk=[(0, (-.6, -.4)), (QUI_a, (-.4, -.8)), (DEJ_a + .1, (-.8, -.1)), (TAM_a + .14, (-.6, -.9)), (SOP_a2 + .04, (-.8, 0))], ti=[(0, -5), (DEJ_a, 4), (DOR_a - .03, 17), (ESO_a - .12, -7), (TAM_a + .10, 7), (SOP_a2, -6)], le=[(0, 0), (DEJ_a + .2, -4), (DOR_a, -7), (ESO_a - .10, -8), (TAM_a + .10, 4), (SOP_a2, -3)], b=[(V8_a, tw(8, "dormir", 0, True))]),
        legs=lg or dict(hip=[0, round(10 + 24 * k, 1)], L=[-46, 0], R=[52, 0], rotL=-6, rotR=8, kneeOut=.4), buf=round(.5 + .3 * math.sin(t * 5), 2), oL=NADA, oR=dict(k='palma110', s=1, r=-12) if DOR_a - .06 <= t < ESO_a - .12 else NADA, libre=[[*cb, .22]])
FA3 += [mundo3_a, gente3_a]
# ================= TRAMO 5: DESDE ARRIBA, TODO NEGRO… =================
V12_a, ARR_a, TOD_a, NEG_a, HAS_a, TRE_a, FAR_a, COR_a, MIS_a, SIT_a, F12_a = ini(12), tw(12, "arriba"), tw(12, "todo"), tw(12, "negro"), tw(12, "hasta"), tw(12, "trescientos"), tw(12, "faroles"), tw(12, "corrieron"), tw(12, "mismo"), tw(12, "sitio"), ult(12)
V13_a, ENC_a, ESC_a, LOS_a, MAN_a, AES_a, F13_a = ini(13), tw(13, "encontraba"), tw(13, "escondite"), tw(13, "los"), tw(13, "mandó"), tw(13, "esconderse"), ult(13)
SUB0_a2, SUB1_a2 = F12_a - .06, V13_a + .34      # el torno sube la bomba, con él encima, del aire a la bodega
PAT_a = MAN_a + .10      # la patadita
BAJ_a = ESC_a + .16      # se baja de la bomba
DI_a2 = [0, 2, -3]      # LA PUERTA: el sitio al que corren todos
def A5_a2(t):      # el avión vuela hacia las luces y baja: así crecen sin perder de vista al basurero
    z = kl(t, [(T_C1, 345), (HAS_a, 236), (FAR_a, 160), (COR_a, 132), (SIT_a + .1, 80), (PAT_a, 70), (T_C2 + .5, 65)]); h = kl(t, [(T_C1, 152), (HAS_a, 138), (FAR_a, 108), (COR_a, 96), (SIT_a + .1, 67), (T_C2 + .5, 66)]); x = .18 * (z + 3) * (1 - ss(F12_a, PAT_a, t)) + .6 + 2 * ss(F12_a, PAT_a, t); return [x, h, z]
def p5_a2(t, x, y, z): A = A5_a2(t); return [A[0] + x, A[1] + y, A[2] + z]
ENV_a2 = [-.10, -4.20, -1.28]; DEN_a2 = [-.30, -1.04, -1.46]
kS_a2 = lambda t: ss(SUB0_a2, SUB1_a2, t)
def P5_a2(t): k = kS_a2(t); p = mix(ENV_a2, DEN_a2, k); p[1] += bache_a(t, [ENC_a + .04]); return p
def R5_a2(t): k = kS_a2(t); return [.05 + .03 * math.sin(t * 2.4), pi + lerp(.52, 1.12, k) + .03 * math.sin(t * 1.7), .03 * math.sin(t * 2.1)]
CAM5_a2 = KA_a([(T_C1, VA_a((-.27, -3.17, 1.06), .5, -8, 58, -3)), (ARR_a, VA_a((-.22, -3.00, 1.10), .5, -13, 57, -1)), (NEG_a + .1, VA_a((-.24, -2.84, 1.06), 0, -18, 57, 1)), (HAS_a, VA_a((-.25, -2.76, .98), 0, -19, 57, 2)), (TRE_a + .1, VA_a((-.34, -2.62, 1.30), -3, -24, 59, 2)), (COR_a, VA_a((-.38, -2.38, 1.50), -5, -30, 60, 0)), (SIT_a, VA_a((-.36, -2.42, 1.28), -7, -33, 60, -2)), (SUB0_a2, VA_a((-.35, -2.42, 1.20), -7, -33, 60, -2)),
    (SUB0_a2 + .24, VA_a((-.16, -1.10, 2.10), -3, -9.5, 71, 0)), (SUB1_a2, VA_a((.02, .50, 1.80), -.5, -14, 60, 1)), (BAJ_a - .1, VA_a((.04, .62, 1.55), 0, -15, 59, 0)), (LOS_a, VA_a((.06, .74, 1.62), 1.5, -20, 62, -1)), (PAT_a + .22, VA_a((.05, .74, 1.58), 1, -19.5, 62, 1)), (T_C2 + .1, VA_a((.10, .66, 1.38), 2, -17.5, 62, 2))])
BUM_a2 = 58.42      # el fogonazo, allá abajo
def cam5_a2(t): v = CAM5_a2(t); A = A5_a2(t); d = .05 * golpe(t, BUM_a2 + .05, 9, 34) if t > BUM_a2 + .05 else 0; v = list(v); v[1] += d; v[4] += d; v[7] += 22 * d; return [v[0] + A[0], v[1] + A[1], v[2] + A[2], v[3] + A[0], v[4] + A[1], v[5] + A[2], v[6], v[7]]
PLA5.append((T_C1, 0, cam5_a2, {}))
_r5 = random.Random(11); CAM_a2 = []      # 300 faroles por once caminos; cada uno con su sitio, su salida y su llegada
for i in range(299):
    k = i % 11; a = k / 11 * 2 * pi + .25 * math.sin(k * 2.3); u = ((i // 11) + _r5.random() * .9) / 27.2; CAM_a2.append(dict(k=k, a=a, R0=10 + lerp(88, 150, max(0, math.sin(a))) * u ** .85, u=u, dx=_r5.uniform(-1, 1), dz=_r5.uniform(-1, 1), ve=_r5.uniform(.9, 1.12), q=(_r5.random() * 2 * pi, math.sqrt((i + .5) / 299)), e=_r5.random()))
JUN_a2 = SIT_a + .16      # aquí están todos, apretados en el mismo sitio
def faroles_a(t):
    if t < HAS_a: return []
    L = []; G_ = lambda t: kl(t, [(FAR_a - .12, 1), (FAR_a + .16, .93), (COR_a, .70), (MIS_a, .24), (SIT_a, .045), (JUN_a2, 0), (99, 0)]); GK = [G_(t + o * (1 - ss(MIS_a + .1, JUN_a2, t))) for o in (.06, .46, .20, .0, .38, .12, .54, .28, .03, .42, .16)]; ap = ss(MIS_a, JUN_a2, t)
    for i, q in enumerate([dict(k=3, a=2.75, R0=19, u=.1, dx=0, dz=0, ve=1, q=(1, .3), e=0)] + CAM_a2):
        t0 = HAS_a + .03 if i == 0 else TRE_a - .12 + .62 * (.25 * q["e"] + .75 * q["u"]); e = ss(t0, t0 + .08, t); y = max(0, t - t0)
        if e < .02: continue
        R = q["R0"] * max(0, GK[q["k"]]) ** q["ve"]; b = q["a"] + .75 * math.sin(q["k"] * 1.7 + 1) * (R / 100) + .16 * math.sin(R * .13 + q["k"]); m = min(3.4, .6 + R / 30); w = ss(15, 3, R)
        al = lerp(1, 1 + .22 * math.sin(3 * q["q"][0] + 1), w) * 8.5 * q["q"][1]; x = R * math.cos(b) + lerp(q["dx"] * m, al * math.cos(q["q"][0]), w) + .35 * math.sin(t * 13 + i); z = R * math.sin(b) + lerp(q["dz"] * m, al * math.sin(q["q"][0]), w) + .35 * math.sin(t * 11 + 2.3 * i) + DI_a2[2]
        f = e * (1.0 + .32 * math.sin(t * 14 + i * 2.1) + 1.0 * golpe(t, t0 + .04, 7, 12)) * (1.6 if i == 0 and t < TRE_a else 1) * lerp(1, .80, ap); hp = lerp(66, 46, ap) * (1.5 - .5 * ss(TRE_a - .1, TRE_a + .2, t) if i == 0 else 1); np = lerp(27, 15, ap) * (1.7 - .7 * ss(TRE_a - .1, TRE_a + .2, t) if i == 0 else 1)
        L.append([round(x, 2), round(z, 2), round(min(1.6, f), 3), round(lerp(8, 4.5, w), 1), round(hp, 1), round(np, 1), round(e * lerp(.85, .16, w), 3)])
    L.append([DI_a2[0], DI_a2[2], 0, 20, 1, 1, round(.34 * ap, 3)])      # el resplandor cálido debajo de todos
    y = t - BUM_a2
    if y >= 0:      # el fogonazo: destello y un anillo de luz que corre por las copas; los faroles se apagan de golpe
        for q in L: q[2] = round(q[2] * (1 - ss(0, .05, y)), 3); q[6] = round(q[6] * (1 - ss(0, .05, y)), 3)
        de = kl(y, [(0, .9), (.034, 1.9), (.10, 1.4), (.30, .55), (9, .5)]); L.append([DI_a2[0], DI_a2[2], round(de, 3), 60, round(1500 * (.55 + .45 * eo(y / .1, 2)) * min(1, de), 1), round(620 * min(1, de), 1), round(min(1, de), 3)]); R = 5 + 62 * eo(y / .42, 2)
        L += [[round(R * math.cos(b), 2), round(DI_a2[2] + R * math.sin(b), 2), 0, 9, 1, 1, round(.62 * (1 - ss(.05, .40, y)), 3)] for j in range(56) for b in [j / 56 * 2 * pi]]
    return L
MA5_a2 = [[round(15.5 * math.sqrt(H(j, 41)) * math.cos(j * 2.4), 2), round(.2 + 1.6 * H(j, 42), 2), round(2 + 13 * math.sqrt(H(j, 41)) * math.sin(j * 2.4), 2), round(3.2 + 1.8 * H(j, 43), 2), 0, round(6 * H(j, 44), 2), 0, j % 2] for j in range(120)]      # copas encima del claro de la base: desde arriba no se ve nada
def mundo5_a(t, s):
    k = kS_a2(t); y = t - PAT_a; A = A5_a2(t); p, r = P5_a2(t), R5_a2(t); g = ss(FAR_a, SIT_a + .1, t) * (1 - k)
    os_ = 1 - .62 * k; b = dict(avion=dict(p=r3(A)), selva=1, selvaO=round(os_, 3), base=0, antorchas=0, lampP=0, azul=round(.9 * k, 3), matas=[[q_[0], q_[1] - 1.2 * ss(FAR_a, MIS_a, t) * (j % 2)] + q_[2:] for j, q_ in enumerate(MA5_a2)], luna=[-.18, .16, -.95, 1.5], luzD=r3(mix([-.45, .55, -.72], [-.35, .5, -.6], k)), hemiI=round(lerp(.12, .40, k), 3), solI=round(lerp(.34, .42, k), 3), entI=round(lerp(.26, .62, k), 3), lamp=round(lerp(1, 1.45, k), 3), marI=.50, niebla=6, far=5000, cielo=dict(top='#03061a', mid='#071236', hor='#12295f'), focos=[[p5_a2(t, .3, -2.3, .7), '#ffb468', round(12 * (1 - k), 2), 7], [p5_a2(t, -1.4, -3.5, 1.2), '#7fb0ff', round(8 * (1 - k), 2), 6], [p5_a2(t, -1.3, -5.2, -1.6), '#ff9a3a', round(16 * g, 2), 6]],
        cajas=[dict(p=[-.82, -1.10, -3.3], r=[0, .25, 0], v=1), dict(p=[-.80, -.73, -3.35], r=[0, .05, 0], v=1), dict(p=[.90, -1.10, -4.75], r=[0, -.15, 0], v=1)], dof=0)
    if y < 0: b["bomba"] = dict(p=r3(p), r=r3(r), cuelga=1.3)
    else:      # cae por el hueco y se va haciendo pequeña camino de las luces
        p0, r0 = P5_a2(PAT_a), R5_a2(PAT_a); q = pr(CAM, [A[i] + p0[i] for i in range(3)]); tg = pr(CAM, DI_a2); u = eo(y / .50, 2); w = un(CAM, lerp(q[0], tg[0], ss(0, .45, y)), lerp(q[1], tg[1], u) + 90 * hop(y / .6), q[2] + 1.6 * y + 330 * y ** 4); gi = ss(.02, .55, y); R_ = [r0[0] - .80 * gi, r0[1] - 1.05 * gi, r0[2] + .22 * math.sin(y * 8) * (1 - gi)]
        if t < BUM_a2: b["bomba"] = dict(p=r3(w), r=r3(R_), mundo=1)
        if y < .24: b["cab"] = dict(p=r3([p0[0], p0[1] + 1.9 * (y / .24), p0[2]]), r=r3(r0), y=1.3)
    b["faroles"] = faroles_a(t); b["farolesO"] = dict(sube=.15); z = t - BUM_a2
    if z >= 0:      # la bodega se enciende de naranja desde abajo; queda una bola pequeña y su humo
        fu = luz_a2(t); b["focos"] = [[p5_a2(t, x_, -2.5, .5), '#ff5a10', round(52 * fu, 2), 12] for x_ in (-2.7, 2.7)]; b["lamp"] = round(b["lamp"] * (1 - .55 * min(1, fu)), 3)
        b["nubesP"] = [[round(3.2 * math.cos(j * 2.1) * (1 + 3 * z), 2), round(5 + 2.2 * (j % 3) + 13 * z * (1 + .3 * (j % 2)), 2), round(DI_a2[2] + 2.6 * math.sin(j * 2.1), 2), round((7 + 2.2 * (j % 3)) * (.45 + .9 * eo(z / .3, 2)), 2), round(.72 * ss(.03, .12, z), 3), j % 3, ['#d88a4c', '#b8683c', '#8c5a48'][j % 3]] for j in range(5)]      # humo pequeño, con la luz por dentro
    amb(s, **b)
def luz_a2(t): z = t - BUM_a2; return 0 if z < 0 else kl(z, [(0, .6), (.034, 1), (.10, .85), (.20, .55), (.32, .38), (9, .3)])      # fuerza del fogonazo
CA5_a2 = [(T_C1, .92, -4.1), (SUB0_a2 + .16, .92, -4.1), (ENC_a + .22, .76, -2.44)]
def gente5_a(t, s):
    p = P5_a2(t); k = ss(BAJ_a, BAJ_a + .34, t); sa = bache_a(t - .05, [ENC_a + .04], .11) + .17 * hop((t - HAS_a - .06) / .26); bb = .06 * hop((t - BUM_a2 - .05) / .16); D = [-.40, -1.10, -2.46]; q = mix([p[0], p[1] - .44 + sa, p[2] + .02], D, k); q[1] += .46 * hop((t - BAJ_a) / .34) + bb
    le = dict(MONTA); le["L"] = [-150 - 300 * sa, -60 - sa * 620]; le["R"] = [150 + 300 * sa, -60 - sa * 520]; pa = t - PAT_a
    if k > 0: le = dict(hip=[0, round(70 * hop((t - BAJ_a - .28) / .22), 1)], L=[lerp(-150, -36, k), -60 * (1 - k) - 260 * hop(k)], R=[lerp(150, 44, k), -60 * (1 - k) - 340 * hop(k)], rotL=round(24 * (1 - k), 1), rotR=round(-24 * (1 - k), 1), kneeOut=.5)
    if -.34 < pa < .50: z = kl(pa, [(-.34, [44, 0, 0]), (-.14, [230, -560, 40]), (-.08, [235, -570, 40]), (.0, [20, 190, -34]), (.12, [40, 150, -28]), (.46, [44, 0, 0])]); le = dict(hip=[0, 14], L=[-36, 0], R=[z[0], z[1]], rotL=0, rotR=z[2], kneeOut=.5)
    ob = AES_a + .10; bt = t < ob; CJ = p5_a2(t, .10, -.20, -2.44); pun = MIS_a + .16 <= t < F12_a + .02; enc = ENC_a - .06 <= t < ESC_a - .02
    tg = pr(CAM, DI_a2); f = p5_a2(t, *q); h = pr(CAM, p5_a2(t, q[0] - .90, q[1] + 1.05, q[2])); an = math.degrees(math.atan2(tg[0] - h[0], -(tg[1] - h[1])))
    gl = ss(TRE_a, SIT_a, t) * (1 - kS_a2(t)) * (1 + .07 * math.sin(t * 19))
    pj(s, 'bo', 'bo', f, dict(rap=1.3, c=[(0, "k_sospecha"), (T_C1 + .27, "k_duda"), (TOD_a, "k_sospecha"), (NEG_a + .05, "k_aburrido"), (HAS_a + .05, "k_sorpresa"), (FAR_a + .05, "k_pasmo"), (COR_a + .20, "k_pillo"), (SIT_a - .02, "k_contento"), (V13_a + .02, "k_duda"), (ENC_a + .10, "k_preocupado"), (ESC_a + .02, "k_pillo"), (MAN_a - .06, "k_burla"), (AES_a + .28, "k_contento")],
        L=[(0, (-.34, 1.50)), (V12_a + .10, (-.30, 1.62)), (ARR_a - .22, (-.50, 1.34)), (ARR_a - .08, (-.58, 1.00)), (TOD_a, (-.70, 1.22)), (TOD_a + .28, (-.56, .78)), (NEG_a + .10, (-.44, .66)), (NEG_a + .36, (-.34, .84)), (HAS_a + .02, (-.60, 1.00)), (HAS_a + .09, (-.66, 1.48)), (TRE_a + .10, (-.56, 1.06)), (FAR_a + .02, (-.60, .86)), (COR_a + .10, (-.44, .80)), (MIS_a - .06, (-.46, 1.40)), (MIS_a + .14, (-.92, 1.12)), (SIT_a + .02, (-.84, 1.02)), (SIT_a + .20, (-.90, 1.08)), (F12_a + .04, (-.46, .90)), (ENC_a - .06, (-.58, 1.30)), (ENC_a + .24, (-.56, 1.14)), (ESC_a - .04, (-.48, .78)), (BAJ_a - .10, (-.58, 1.10)), (BAJ_a - .01, (-.60, 1.46)), (BAJ_a + .34, (-.48, .90)), (PAT_a - .20, (-.60, 1.36)), (PAT_a + .02, (-.64, 1.00)), (AES_a + .14, (-.50, .76)), (AES_a + .36, (-.56, 1.26))],
        R=[(0, (.52, .96)), (V12_a + .30, (.58, 1.14)), (ARR_a + .10, (.50, .84)), (TOD_a + .20, (.62, 1.08)), (NEG_a + .05, (.50, .80)), (NEG_a + .34, (.58, 1.16)), (HAS_a + .02, (.60, 1.06)), (HAS_a + .09, (.66, 1.40)), (TRE_a + .14, (.56, 1.02)), (COR_a, (.50, .88)), (MIS_a + .05, (.60, 1.16)), (SIT_a + .05, (.52, .92)), (F12_a + .06, (.50, 1.02)), (ENC_a - .04, (.70, 1.28)), (ENC_a + .26, (.68, 1.14)), (ESC_a - .02, (.52, .82)), (BAJ_a - .10, (.60, 1.10)), (BAJ_a - .01, (.62, 1.40)), (BAJ_a + .36, (.50, .88)), (PAT_a - .18, (.58, 1.30)), (PAT_a + .05, (.56, .96)), (AES_a - .10, anca(CJ)), (ob + .03, (.46, .80)), (AES_a + .42, (.56, 1.22))],
        lk=[(0, (-.8, -.8)), (V12_a + .42, (.7, -.9)), (ARR_a + .10, (-.5, -1)), (TOD_a + .22, (.5, -1)), (NEG_a + .10, (0, -.3)), (NEG_a + .34, (.8, .1)), (HAS_a + .03, (-.9, -.9)), (TRE_a + .2, (-.5, -1)), (FAR_a, (-.9, -.9)), (F12_a + .05, (.2, .2)), (ENC_a + .05, (0, .1)), (ESC_a + .02, (-.2, -1)), (BAJ_a + .2, (0, -.6)), (MAN_a - .2, (-.1, -1)), (AES_a + .05, (.8, .1)), (AES_a + .5, (.5, 0))],
        ti=[(0, -9), (V12_a + .40, 8), (ARR_a + .10, -7), (TOD_a + .24, 7), (NEG_a + .08, -3), (NEG_a + .34, 10), (HAS_a + .05, -11), (TRE_a + .2, -5), (COR_a, -10), (SIT_a + .05, -6), (F12_a + .08, 5), (ENC_a - .02, 11), (ESC_a, -8), (BAJ_a + .1, 5), (MAN_a - .16, -8), (PAT_a + .04, 7), (AES_a + .1, 5), (AES_a + .36, -5)],
        le=[(0, -7), (V12_a + .40, 6), (ARR_a + .10, -6), (TOD_a + .24, 5), (NEG_a + .08, 0), (NEG_a + .34, 5), (HAS_a + .03, 8), (HAS_a + .30, -6), (FAR_a, -9), (MIS_a, -4), (SIT_a, -11), (F12_a + .05, 1), (ENC_a, 3), (ESC_a, -5), (BAJ_a + .1, 5), (MAN_a - .16, 7), (PAT_a + .02, -8), (AES_a, 4), (AES_a + .3, 0)],
        sq=[(0, 1), (NEG_a + .08, .955), (HAS_a + .02, 1.07), (HAS_a + .30, .97), (TRE_a, 1), (SIT_a, 1.04), (SIT_a + .14, .97), (F12_a, 1), (ENC_a - .06, 1.07), (ESC_a - .04, .97), (BAJ_a - .1, .94), (BAJ_a, 1.05), (BAJ_a + .34, .93), (BAJ_a + .48, 1)]),
        legs=le, n2=dict(ex=dict(o='OO', b='sonrisa')) if SIT_a + .02 <= t < F12_a - .04 else None, brasa=[*p5_a2(t, q[0] - .42, q[1] + .92, q[2]), 1.25, '#ffc46e', round(.42 * gl, 3)] if gl > .02 else [*p5_a2(t, q[0] + .1, q[1] + .35, q[2]), 2.0, '#ff8218', round(1.0 * luz_a2(t), 3)] if t >= BUM_a2 else None, noContacto=1 if k < 1 else None, zBias=.95 if k < .5 else 1.3, oL=dict(k="dedo110", s=1, g=1.75, r=round(an, 1)) if pun else dict(k="palma110", s=1, r=-20) if enc else NADA, oR=O('botella', 1.0, 6, ag='cuello') if bt else NADA)
    if t > SUB0_a2 + .19:      # antes solo se le verían las piernas
        vi, lv, _, _ = va('ca', t, CA5_a2, 170, 130); c = p5_a2(t, vi[0] - .10 * ss(AES_a - .20, AES_a + .05, t), -1.10 + bb, vi[1]); co = p5_a2(t, 1.14, .42, -2.3)
        pj(s, 'ca', 'ca', c, dict(rap=1.35, c=[(0, "k_duda"), (ENC_a + .1, "k_sospecha"), (BAJ_a + .1, "k_sorpresa"), (PAT_a + .02, "k_susto"), (AES_a + .30, "k_beso")], L=[(0, (-.38, .90)), (V13_a + .1, (-.50, 1.10)), (ENC_a + .05, (-.46, .80)), (BAJ_a + .12, (-.36, 1.10)), (LOS_a, (-.42, .86)), (PAT_a + .06, (-.62, 1.16)), (AES_a - .12, anca(CJ)), (ob + .03, (-.30, 1.02)), (AES_a + .28, LAB_a)], R=[(0, (.40, .90)), (V13_a + .12, (.48, 1.16)), (ENC_a + .05, (.46, .84)), (BAJ_a + .14, (.50, 1.10)), (LOS_a + .05, (.48, .90)), (PAT_a + .04, (.54, 1.50)), (AES_a, (.46, .96)), (AES_a + .32, (.50, 1.16))],
            lk=[(0, (-.6, -.6)), (ENC_a, (-.9, -.1)), (BAJ_a, (-.8, 0)), (PAT_a, (-.5, -1)), (AES_a - .1, (-.8, 0)), (AES_a + .3, (0, 0))], ti=[(0, -5), (V13_a + .1, 6), (ENC_a + .1, -6), (BAJ_a + .1, 5), (PAT_a + .03, -9), (AES_a, 5), (AES_a + .3, -3)], le=[(0, -3), (ENC_a, 4), (BAJ_a + .1, -5), (PAT_a + .03, 7), (AES_a - .08, -9), (AES_a + .28, 2)], sq=[(0, 1), (PAT_a + .02, 1.06), (PAT_a + .22, 1), (AES_a + .26, 1.04), (AES_a + .40, .95)]), buf=round(.5 + .4 * math.sin(t * 6), 2), oL=NADA if bt else O('botella', 1.0, 0), oR=NADA, n2=sopla_a2(t) if t >= AES_a + .30 else None, **(dict(legs=lv) if lv else {}), **(dict(brasa=[*p5_a2(t, vi[0], -.75, vi[1]), 2.1, '#ff8218', round(1.0 * luz_a2(t), 3)]) if t >= BUM_a2 else {}))
FA5 += [mundo5_a, gente5_a]
