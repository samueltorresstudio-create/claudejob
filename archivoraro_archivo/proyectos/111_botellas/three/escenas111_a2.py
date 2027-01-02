# escenas111_a2.py — (se carga DESPUÉS de escenas111_a.py y usa sus ayudas) EL AVIÓN, tramo 3 (frase 8) y tramo 5 (frases 12-13). Nombres propios nuevos: acaban en _a2.
# ================= TRAMO 3: «¿LOS QUIERES DEJAR SIN DORMIR?» =================
V8_a, QUI_a, DEJ_a, SIN_a, DOR_a, ESO_a, TAM_a, F8_a = ini(8), tw(8, "quieres"), tw(8, "dejar"), tw(8, "sin"), tw(8, "dormir"), tw(8, "eso"), tw(8, "también"), ult(8)
LL8_a = T_3 + .66
def SUB_a(t):
    u = lin(T_3, LL8_a, t); a, b = _ang(VISTA_3), _ang(VISTA_4); y = math.exp(kl(u, [(0, math.log(a[1])), (.18, math.log(2.6)), (.42, math.log(28)), (.70, math.log(270)), (.84, math.log(AV[1] - 1.6)), (1, math.log(b[1]))]))
    x = kl(u, [(0, a[0]), (.5, .25), (1, b[0])]); z = kl(u, [(0, a[2]), (.45, 2.6), (.80, 1.55), (1, b[2])]); ya = kl(u, [(0, a[3]), (1, b[3])]); e = kl(u, [(0, a[4]), (.24, rad(62)), (.58, rad(83)), (.80, rad(46)), (1, b[4])]); f = kl(u, [(0, a[5]), (.45, 70), (1, b[5])]); r = kl(u, [(0, a[6]), (.5, -14), (1, b[6])])
    if t > LL8_a: k = lin(LL8_a, T_4, t); q = mv_a(VISTA_4, (-.03 * hop(k), 0, -.16 * hop(k)), (.02 * hop(k), .05 * hop(k), 0), 0, -2.5 * hop(k)); return q
    return V8([x, y, z], [x + math.sin(ya) * math.cos(e) * 5, y + math.sin(e) * 5, z - math.cos(ya) * math.cos(e) * 5], f, r)
PLA3.append((T_3, 0, SUB_a, {}))
BA3_a = [LL8_a - .1, DEJ_a + .28, DOR_a + .30, TAM_a + .16]
def mundo3_a(t, s):
    k = ss(T_3, LL8_a, t)
    if t < T_3 + .42: de_b_a(t, s, FB2)
    e = s.ex; G = lambda a, b: round(lerp(e.get(a, 1), b, k), 4); b = dict(avion=dict(p=AV), selva=1, base=1 if t < LL8_a else 0, far=5000, niebla=round(lerp(e.get("niebla", 1), 6, ss(T_3, T_3 + .3, t)), 3), hemiI=G("hemiI", 1.1), entI=G("entI", .8), luzD=r3(mix(e.get("luzD", [-.55, .6, .5]), [-.35, .5, -.6], k)), luna=[-.3, .25, -.9, 1.2],
        bomba=dict(p=r3([-.27, -.70 + bache_a(t, BA3_a), -1.28]), r=r3([.06 + .03 * math.sin(t * 2.6), .98 + .03 * math.sin(t * 1.9), .03 * math.sin(t * 2.2)]), cuelga=1.3), cajas=[dict(p=[-.78, -1.10, -3.0], r=[0, .25, 0]), dict(p=[-.74, -.73, -3.05], r=[0, .05, 0], v=1), dict(p=[-.05, -1.10, -3.6], r=[0, -.15, 0])])
    if T_3 + .10 < t < LL8_a: b["dof"] = 0
    u = lin(T_3, LL8_a, t)
    if .04 < u < .50:      # entre las hojas de las palmeras
        b["matas"] = (e.get("matas") or []) + [un(CAM, 540 + (1 if j % 2 else -1) * (620 - 150 * H(j, 3)) * (1 + .35 / d), 960 + 1700 * (H(j, 2) - .5), d) + [.42, round(H(j, 4) * 6, 2), round(H(j, 5) * 6, 2), round(H(j, 6) * 6, 2), [2, 3][j % 2]] for j in range(14) for d in [((H(j, 1) - u * 4.5) % 1) * 2.2 + .55]]
    if .40 < u < .84: b["botellas"] = [bot(CAM, 540 + 900 * (H(j, 22) - .5) * (1 + 2.4 / d), 960 + 1500 * (H(j, 23) - .5) * (1 + 2.4 / d), d, 185 + 50 * (H(j, 24) - .5), -60 + 40 * H(j, 25), min(1, (31.2 - d) / 5)) for j in range(20) for d in [((H(j, 21) - t * 1.9) % 1) * 30 + 1.2]]
    amb(s, **b)
def gente3_a(t, s):
    if t < T_3 + .30: return
    sa = bache_a(t - .05, BA3_a, .11); f = av(-.27, -1.14 + sa, -1.26); le = dict(MONTA); le["L"] = [-150 - 450 * sa, -60 - sa * 520]; le["R"] = [150 + 450 * sa, -60 - sa * 420]; so = .5 + .5 * math.sin(t * 9)
    pj(s, 'bo', 'bo', f, dict(rap=1.3, c=[(0, "k_beso"), (ESO_a - .03, "k_pillo"), (F8_a - .02, "k_beso")], L=[(0, (.01, 1.235)), (QUI_a, (.02, 1.25)), (DOR_a, (.01, 1.225)), (ESO_a - .06, (-.10, 1.10)), (TAM_a + .08, (-.18, 1.06)), (F8_a - .06, (.01, 1.235))], R=[(0, (.42, .93)), (DEJ_a, (.50, 1.12)), (SIN_a + .08, (.44, .86)), (DOR_a + .22, (.52, 1.06)), (ESO_a, (.58, 1.28)), (TAM_a + .05, (.50, .80)), (F8_a, (.46, 1.00))], lk=[(0, (0, 0)), (ESO_a - .05, (.8, .1)), (TAM_a + .1, (0, -.9)), (F8_a + .1, (-.1, -.9))], ti=[(0, 3), (QUI_a, -5), (SIN_a, 5), (DOR_a + .1, -4), (ESO_a, 9), (TAM_a + .05, -6), (F8_a, 5)], le=[(0, 0), (QUI_a, -3), (SIN_a, 3), (DOR_a + .1, -3), (ESO_a, 4), (F8_a - .08, 4), (F8_a + .05, -4)], sq=[(0, .97), (QUI_a, 1.03), (DEJ_a + .1, .96), (DOR_a, 1.03), (DOR_a + .2, .96), (ESO_a, 1), (F8_a, 1.04), (F8_a + .14, .96)], b=[(ESO_a, F8_a)]), legs=le, noContacto=1, zBias=.75, oL=O('botella', 1.0, round(3 * math.sin(t * 5), 1)), oR=NADA)
    co = av(1.12, .42, -2.3); c = av(.73 - .06 * ss(QUI_a - .1, QUI_a + .2, t), -1.10, -2.40)
    pj(s, 'ca', 'ca', c, dict(rap=1.3, c=[(0, "k_duda"), (DEJ_a, "k_preocupado"), (DOR_a - .02, "k_sospecha"), (ESO_a + .22, "k_sorpresa"), (F8_a - .05, "k_deadpan")], L=[(0, (-.38, 1.12)), (QUI_a + .02, (-.56, 1.34)), (DEJ_a + .05, (-.50, .78)), (SIN_a, (-.30, 1.20)), (DOR_a, (.02, 1.16)), (ESO_a - .1, (-.34, .86)), (ESO_a + .26, (-.44, 1.30)), (F8_a - .04, (-.14, 1.66))], R=[(0, anca(co)), (DOR_a - .06, (.26, 1.20)), (ESO_a - .08, anca(co))], lk=[(0, (-.7, -.1)), (DOR_a, (-.3, .3)), (ESO_a - .1, (-.8, -.1)), (F8_a, (0, .05))], ti=[(0, -7), (DEJ_a, 5), (DOR_a, 15), (ESO_a - .1, -6), (ESO_a + .24, 6), (F8_a, -5)], le=[(0, -6), (QUI_a, -10), (SIN_a, -4), (DOR_a, 4), (ESO_a - .05, -8), (ESO_a + .24, 5), (F8_a, 0)], b=[(V8_a, tw(8, "dormir", 0, True))]), buf=round(.5 + .3 * math.sin(t * 5), 2), oL=NADA, oR=NADA, libre=[[*co, .22]])
FA3 += [mundo3_a, gente3_a]
# ================= TRAMO 5: DESDE ARRIBA, TODO NEGRO… =================
V12_a, ARR_a, TOD_a, NEG_a, HAS_a, TRE_a, FAR_a, COR_a, MIS_a, SIT_a, F12_a = ini(12), tw(12, "arriba"), tw(12, "todo"), tw(12, "negro"), tw(12, "hasta"), tw(12, "trescientos"), tw(12, "faroles"), tw(12, "corrieron"), tw(12, "mismo"), tw(12, "sitio"), ult(12)
V13_a, ENC_a, ESC_a, LOS_a, MAN_a, AES_a, F13_a = ini(13), tw(13, "encontraba"), tw(13, "escondite"), tw(13, "los"), tw(13, "mandó"), tw(13, "esconderse"), ult(13)
YB_a = lambda t: kl(t, [(T_C1, -3.55), (F12_a - .1, -3.30), (V13_a + .55, -1.04), (99, -1.04)]); ZB_a = lambda t: kl(t, [(T_C1, 0), (F12_a - .1, 0), (V13_a + .55, -1.28), (99, -1.28)]); XB_a = lambda t: kl(t, [(T_C1, .22), (F12_a - .1, .22), (V13_a + .55, -.27), (99, -.27)]); RB_a = lambda t: kl(t, [(T_C1, pi + .98), (F12_a - .1, pi + .98), (V13_a + .55, pi + 1.15), (99, pi + 1.15)])
V5A_a = V8(a1(-.74, -1.66, 3.2), a1(-.20, -4.50, -3), 57); V5B_a = V8(a1(-.72, -1.70, 3.30), a1(-.20, -4.95, -3), 55, -3); V5C_a = V8(a1(-.66, -1.72, 3.1), a1(-.16, -5.15, -3), 54, 2); V5D_a = V8(a1(.10, .34, 1.85), a1(.05, .10, -2.6), 54)
PAT_a = MAN_a + .10      # la patadita
CAM5_a = KA_a([(T_C1, V5A_a), (HAS_a, V5B_a), (F12_a - .18, V5C_a), (F12_a + .12, VA_a(a1(-.35, -2.0, 2.0), 4, -4, 58, -4)), (V13_a + .38, V5D_a), (LOS_a - .05, mv_a(V5D_a, (-.04, .02, -.28), (0, -.05, 0), -1, 2)), (PAT_a + .14, mv_a(V5D_a, (.0, .06, -.34), (0, -.42, 0), 1, -2)), (T_C2 + .1, mv_a(V5D_a, (.10, .02, -.62), (.14, .05, 0), -4, 1))])
PLA5.append((T_C1, 0, CAM5_a, {}))
def faroles_a(t):      # trescientos faroles por once caminos que se curvan hasta la puerta; se encienden a la vez que se nombran
    if t < HAS_a - .02: return []
    r = random.Random(4); L = []; K = 11; n = 299; u0 = kl(t, [(TRE_a - .1, 0), (FAR_a, .10), (COR_a + .1, .42), (MIS_a + .1, .80), (SIT_a + .22, 1), (99, 1)])
    for i in range(n):
        k = i % K; a = k / K * 2 * pi + .25 * math.sin(k * 2.3); u = ((i // K) + r.random() * .8) / (n / K); R = 3 + (1 - u0) * (104 if math.sin(a) > -.2 else 88) * u ** 1.25; b = a + .75 * math.sin(k * 1.7 + 1) * (R / 100) + .16 * math.sin(R * .13 + k); dx, dz, fu = r.uniform(-.7, .7), r.uniform(-.7, .7), .62 + .25 * r.random(); t0 = HAS_a + .02 + (.95 * H(i, 5) if i else 0); e = ss(t0, t0 + .12, t) * (1 + .5 * golpe(t, t0 + .1, 6, 14))
        if e > .01: L.append([round(R * math.cos(b) + dx, 2), round(-3 + R * math.sin(b) + dz, 2), round(fu * e * (1.9 if i == 0 else 1.0), 3), 6.5])
    g = ss(MIS_a - .1, F12_a, t); return L + ([[0, -3, round(1.9 * g, 2), 24]] if g > .01 else [])
def mundo5_a(t, s):
    k = ss(F12_a - .1, V13_a + .4, t); y = t - PAT_a; b = dict(avion=dict(p=A1), selva=1, base=0, antorchas=0, lampP=0, faroles=faroles_a(t) if t < V13_a + .25 or t > PAT_a + .66 else [], luna=[-.18, .16, -.95, 1.5], luzD=r3(mix([-.3, .5, -.7], [-.35, .5, -.6], k)), hemiI=round(lerp(.09, .95, k), 3), solI=round(lerp(.05, .7, k), 3), entI=round(lerp(.30, .75, k), 3), marI=.24, niebla=6, far=5000, cielo=dict(top='#03061a', mid='#071236', hor='#12295f'), focos=[[a1(.2, -1.2, .8), '#ffb468', round(12 * (1 - k), 2), 7], [a1(-1.4, -2.6, 1.6), '#7fb0ff', round(7 * (1 - k), 2), 6]],
        cajas=[dict(p=[-.82, -1.10, -3.3], r=[0, .25, 0], v=1), dict(p=[-.80, -.73, -3.35], r=[0, .05, 0], v=1), dict(p=[.88, -1.10, -3.7], r=[0, -.15, 0], v=1)])
    if k < .05: b["dof"] = 0
    P = [XB_a(t), YB_a(t) + bache_a(t, [ENC_a + .02]), ZB_a(t)]; R_ = [.04 + .03 * math.sin(t * 2.4), RB_a(t) + .03 * math.sin(t * 1.7), .03 * math.sin(t * 2.1)]; g = golpe(t, PAT_a - .02, 9, 26)
    if y < .02: b["bomba"] = dict(p=r3(P), r=r3(R_), cuelga=1.3)
    elif y < 2.2: b["bomba"] = dict(p=r3(a1(P[0], P[1] - .5 * y - 4.9 * y * y, P[2] + .15 * y)), r=r3([R_[0] + .5 * y, R_[1] + .2 * y, R_[2]]), mundo=1)
    amb(s, **b)
BAJ_a = ESC_a - .02      # se baja de la bomba
def gente5_a(t, s):
    p = [XB_a(t), YB_a(t) + bache_a(t, [ENC_a + .02]), ZB_a(t)]; k = ss(BAJ_a, BAJ_a + .36, t); sa = bache_a(t - .05, [ENC_a + .02], .11); D = [-.36, -1.10, -2.46]; q = mix([p[0], p[1] - .44 + sa, p[2] + .02], D, k); q[1] += .42 * hop((t - BAJ_a) / .36)
    le = dict(MONTA); le["L"] = [-150, -60 - sa * 520]; le["R"] = [150, -60 - sa * 420]; pa = t - PAT_a
    if k > 0: le = dict(hip=[0, round(70 * hop((t - BAJ_a - .30) / .22), 1)], L=[lerp(-150, -30, k), -60 * (1 - k) - 260 * hop(k)], R=[lerp(150, 40, k), -60 * (1 - k) - 340 * hop(k)], rotL=round(24 * (1 - k), 1), rotR=round(-24 * (1 - k), 1), kneeOut=.5)
    if -.22 < pa < .45: z = kl(pa, [(-.22, [40, 0, 0]), (-.07, [130, -430, 30]), (.02, [-80, -120, -30]), (.15, [-96, -50, -34]), (.42, [40, 0, 0])]); le = dict(hip=[0, 14], L=[-30, 0], R=[z[0], z[1]], rotL=0, rotR=z[2], kneeOut=.5)
    bt = t < AES_a + .12
    pj(s, 'bo', 'bo', a1(*q), dict(rap=1.3, c=[(0, "k_duda"), (TOD_a, "k_aburrido"), (HAS_a, "k_sorpresa"), (COR_a, "k_sospecha"), (MIS_a, "k_pillo"), (V13_a, "k_duda"), (BAJ_a, "k_contento"), (MAN_a - .1, "k_pillo"), (AES_a + .2, "k_contento")],
        L=[(0, (-.76, 1.34)), (ARR_a, (-.66, 1.02)), (NEG_a, (-.60, 1.30)), (HAS_a + .04, (-.72, 1.56)), (FAR_a, (-.62, 1.00)), (COR_a + .05, (-.50, .80)), (V13_a + .1, (-.52, 1.10)), (ENC_a + .1, (-.44, .82)), (BAJ_a - .10, (-.40, .70)), (BAJ_a + .08, (-.60, 1.62)), (BAJ_a + .42, (-.46, .96)), (PAT_a - .16, (-.56, 1.30)), (PAT_a + .04, (-.62, 1.02)), (AES_a + .2, (-.46, .80)), (AES_a + .42, (-.52, 1.32))],
        R=[(0, (.46, .98)), (ARR_a - .05, (.24, 1.62)), (TOD_a + .15, (.60, 1.20)), (NEG_a + .1, (.56, .80)), (HAS_a + .06, (.64, 1.50)), (TRE_a + .2, (.50, 1.10)), (COR_a, (.30, 1.00)), (MIS_a - .04, (-.30, 1.28)), (MIS_a + .14, (.10, .70)), (SIT_a + .02, (.12, 1.28)), (SIT_a + .18, (-.34, .72)), (V13_a + .1, (.50, 1.20)), (ENC_a + .15, (.20, 1.66)), (BAJ_a - .10, (.50, .62)), (BAJ_a + .08, (.62, 1.56)), (BAJ_a + .42, (.46, .92)), (PAT_a - .16, (.52, .80)), (PAT_a + .04, (.56, 1.42)), (AES_a - .02, (.58, 1.16)), (AES_a + .24, (.44, .82)), (AES_a + .42, (.56, 1.30))],
        lk=[(0, (-.9, -.9)), (TOD_a, (-.4, -.9)), (HAS_a, (-.9, -.8)), (V13_a, (.4, -.3)), (BAJ_a, (0, -.5)), (MAN_a - .2, (-.2, -.9)), (AES_a, (.8, .1)), (AES_a + .4, (.2, 0))], ti=[(0, -9), (ARR_a, -3), (TOD_a + .1, 7), (HAS_a, -10), (TRE_a + .2, -4), (COR_a, -11), (MIS_a + .1, -5), (V13_a + .1, 7), (ENC_a + .2, -7), (BAJ_a + .1, 5), (MAN_a - .12, -8), (PAT_a + .05, 8), (AES_a, 4), (AES_a + .3, -5)], le=[(0, -5), (ARR_a, -9), (TOD_a + .1, 2), (HAS_a + .02, -10), (FAR_a, -5), (MIS_a, -9), (V13_a, 2), (BAJ_a - .12, -6), (BAJ_a + .1, 5), (MAN_a - .12, 7), (PAT_a + .02, -8), (AES_a, 5), (AES_a + .3, 0)]),
        legs=le, noContacto=1 if k < 1 else None, zBias=.95 if k < .5 else .4, oL=NADA if not t < BAJ_a + .2 else O('botella', 1.0, 8, ag='cuello'), oR=O('botella', 1.0, 6, ag='cuello') if BAJ_a + .2 <= t and bt else NADA)
    if t > F12_a - .1:
        c = a1(.73 - .10 * ss(AES_a - .15, AES_a + .1, t), -1.10, -2.42); co = a1(1.12, .42, -2.3)
        pj(s, 'ca', 'ca', c, dict(rap=1.35, c=[(0, "k_duda"), (BAJ_a + .1, "k_sorpresa"), (PAT_a + .02, "k_susto"), (AES_a + .34, "k_beso")], L=[(0, (-.40, 1.10)), (V13_a + .1, (-.56, 1.24)), (ENC_a + .05, (-.50, .84)), (BAJ_a + .12, (-.34, 1.20)), (LOS_a, (-.42, .90)), (PAT_a + .06, (-.50, 1.52)), (AES_a - .06, (-.62, 1.16)), (AES_a + .14, (-.50, 1.18)), (AES_a + .30, (.0, 1.20))], R=[(0, anca(co)), (V13_a + .12, (.50, 1.26)), (ENC_a + .05, (.46, .84)), (ENC_a + .32, (.26, 1.84)), (BAJ_a + .14, (.50, 1.10)), (PAT_a + .04, (.52, 1.66)), (AES_a, (.46, 1.00)), (AES_a + .34, (.50, 1.30))], lk=[(0, (-.6, -.6)), (ENC_a, (-.2, -.8)), (BAJ_a, (-.8, 0)), (PAT_a, (-.6, -.9)), (AES_a, (-.8, 0)), (AES_a + .3, (0, 0))], ti=[(0, -5), (V13_a + .1, 6), (ENC_a + .1, -6), (BAJ_a + .1, 5), (PAT_a + .03, -9), (AES_a, 5), (AES_a + .3, -3)], le=[(0, -3), (ENC_a, 4), (BAJ_a + .1, -5), (PAT_a + .03, 7), (AES_a - .04, -8), (AES_a + .28, 2)], sq=[(0, 1), (PAT_a + .02, 1.06), (PAT_a + .22, 1), (AES_a + .28, 1.04), (AES_a + .42, .95)]), buf=round(.5 + .4 * math.sin(t * 6), 2), oL=NADA if bt else O('botella', 1.0, 0), oR=NADA, libre=[[*co, .22]] if t < V13_a + .2 else None)
FA5 += [mundo5_a, gente5_a]
