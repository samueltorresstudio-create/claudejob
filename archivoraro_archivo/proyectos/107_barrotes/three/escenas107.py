# escenas107.py — (lo carga video107.py) qué pasa en cada momento. Todos los tiempos salen de las palabras (tw): con la voz de verdad se recolocan solos.
XP = -.30; ZB = -3.2; MX = .62; MY = 2.30; LT = 2 * MY + 2 * MX; CASA = 60.
O = lambda k, s=1, r=0, **x: dict(k=k + "106", s=s, r=r, **x)
lerp = lambda a, b, k: a + (b - a) * k
def ob(id, k, foot, H, rot=0, pivot=(0, 0), **o): ex = {q: o.pop(q) for q in ("zBias", "noCast", "libre", "op") if q in o}; return dict(ob2=dict(k=k + "106", **o), foot=r3(P3(foot)), H=round(H, 4), rot=round(rot, 2), pivot=list(pivot), somP=0, **dict(dict(id="o_" + id, zBias=.5, noCast=True), **ex))
def marcoEn(u):      # punta del pincel en el marco (igual que G.marcoEn de escenario107.js)
    d = u * LT
    for a, b in (((-MX, 0), (-MX, MY)), ((-MX, MY), (MX, MY)), ((MX, MY), (MX, 0))):
        l = math.hypot(b[0] - a[0], b[1] - a[1])
        if d <= l or a[0] == MX: k = min(1, d / l); return [XP + a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k]
        d -= l
PUN = .275      # de la mano a la punta del pincel (escala .95, tumbado hacia la izquierda)
def pinta(x, y, z=ZB + .04): return anca([x + PUN, y, z])
# ================= MOMENTOS =================
T_CEL = tw(1, "celda", 0, True); T_PID = tw(1, "pidió"); T_LLM = tw(1, "llamar")
T_RIE = tw(2, "ríe") - .12; T_DET = tw(2, "detrás"); T_DOS = tw(2, "dos"); T_PIE = tw(2, "piedra", 0, True); T_CUA = tw(2, "cuarenta"); T_CON = tw(2, "condena")
T_SEM = tw(3, "semana"); T_POM = tw(3, "pomo"); T_MIR = tw(3, "mirilla"); T_FEL = tw(3, "felpudo"); T_MES = tw(3, "mes"); T_TIM = tw(3, "timbre")
T_V4 = ini(4) - .30; T_GRA = tw(4, "gracia"); T_REG = tw(4, "regala"); T_PIN = tw(4, "pintura"); T_SOL = tw(4, "solo"); T_OTR = tw(4, "otra"); T_SAB = tw(4, "sábana")
T_V5 = ini(5); T_F5 = ult(5)
T_V6 = ini(6); T_MAN = tw(6, "mañana"); T_ASO = tw(6, "asoma"); T_Y6 = tw(6, "y"); T_VAC = tw(6, "vacía")
T_V7 = ini(7); T_COR = tw(7, "corriendo"); T_UNO = tw(7, "uno"); T_TI7 = tw(7, "timbre")
T_V8 = ini(8); T_F8 = ult(8)
T_V9 = ini(9); T_HUE = tw(9, "huelen"); T_ALC = tw(9, "alcaide"); T_MI9 = tw(9, "mirilla"); T_ALG = tw(9, "alguien"); T_EST = tw(9, "estornuda") + .10
T_V10 = ini(10); T_F10 = ult(10)
T_V11 = ini(11); T_CER = tw(11, "cerrajero"); T_MI11 = tw(11, "mira"); T_RAT = tw(11, "rato", 0, True)
T_V12 = ini(12); T_SON = tw(12, "son"); T_F12 = ult(12)
T_V13 = ini(13); T_DON = tw(13, "dónde"); T_V14 = ini(14); T_NIN = tw(14, "ningún"); T_F14 = ult(14)
T_V15 = ini(15); T_PU15 = tw(15, "puerta"); T_TOD = tw(15, "todos"); T_SA15 = tw(15, "sábana"); T_IGU = tw(15, "igualita"); T_EL = tw(15, "él") - .15; T_F15 = ult(15); T_CAE = T_EL + .10
T_V16 = ini(16); T_ABR = tw(16, "abrir"); T_VER = tw(16, "verdad"); T_MEN = tw(16, "mentira"); T_ABI = tw(16, "abrieron"); T_ELL = tw(16, "ellos")
T_V17 = ini(17); T_FAC = tw(17, "factura"); T_SAL = tw(17, "sale"); T_LLE = tw(17, "llevándole"); T_HER = tw(17, "herramientas"); T_F17 = ult(17)
T_V18 = ini(18) - .26; T_NOE = tw(18, "encuentra"); T_LLA = tw(18, "llaves", 0, True); T_V19 = ini(19); T_SAC = tw(19, "saca"); T_FIN = ult(19)
T_NOC = T_F5 + .22; T_ALB = T_MAN - .16      # anochece y amanece
CORTES = [T_V18]; T_ESP0, T_ESP1 = T_IGU - .6, T_F15 + .9      # el momento especial: la pared se cae
def va(who, t, K, A=150, B=110):      # anda por K = [(t,x,z)…] → sitio, piernas, vaivén de brazos, cuánto anda
    f, d, v, vx = camino(t, K); lg, w, b, k = anda(who, d, v, vx, A, B); return f, (lg if k > .08 else None), w, k
def ago(h, le=0, sep=60): return dict(hip=[0, h], L=[-sep, 0], R=[sep, 0], rotL=-8, rotR=8, kneeOut=.75)
def vaiv(t, a, b, F, d=.55, i=0):      # va cambiando de gesto cada d segundos entre a y b: para que nadie se quede quieto
    n = max(1, int(round((b - a) / d))); return [(a + (b - a) * j / n, F[(j + i) % len(F)]) for j in range(n)]
# ================= EL PRESO: 1 a 5 =================
def preso1(t, s):
    if t >= T_NOC + .55: return
    fin = T_CEL + .05; u0 = (MY + 2 * MX + MY - 1.72) / LT; u = u0 + (1 - u0) * (.18 * lin(0, fin, t) + .82 * ss(0, fin, t)) if t < fin else 1.; m = marcoEn(u)
    s.ex["puerta"] = p = dict(m=round(u, 4))
    r = ss(T_CUA + .72, T_SEM + .36, t); p["r"] = round(r, 3); p["d"] = round(ss(T_SEM + .2, T_SEM + .62, t), 3)
    p["pomo"] = round(back(lin(T_POM + .02, T_POM + .30, t)), 3); p["mir"] = round(back(lin(T_MIR + .02, T_MIR + .30, t)), 3); p["tim"] = round(back(lin(T_TIM - .02, T_TIM + .30, t)), 3); s.ex["felpudo"] = round(ss(T_FEL - .10, T_FEL + .42, t), 3)
    s.ex["marcas"] = int(4 + 5 * ss(T_CUA, T_CON + .5, t) + 6 * ss(T_SEM - .3, T_FEL, t) + 23 * ss(T_FEL + .6, T_TIM + .1, t))
    # dónde está: jamba derecha → delante del guardia → vuelve a la puerta y va de un sitio a otro
    K = [(0, 1.05, -2.74), (fin + .10, 1.05, -2.74), (T_PID + .55, .46, -2.62), (T_CUA - .62, .46, -2.62), (T_CUA - .1, .80, -2.74), (T_SEM - .25, .80, -2.74), (T_SEM + .2, .62, -2.74), (T_POM - .1, .66, -2.74), (T_FEL - .42, .66, -2.74), (T_FEL - .08, .58, -2.45), (T_MES - .02, .58, -2.45), (T_TIM - .34, 1.02, -2.74), (T_REG - .55, 1.02, -2.74), (T_REG, .72, -2.50), (99, .72, -2.50)]
    f, lg, w, k = va("pr", t, K, 130, 90); y = m[1]; baja = 300 * ss(.95, .10, y) if t < fin + .02 else 300 * (1 - ss(fin + .02, fin + .42, t)); aga = 330 * ss(T_FEL - .42, T_FEL - .06, t) * (1 - ss(T_MES - .10, T_MES + .28, t))
    if k < .1 and baja + aga > 4: lg = ago(round(baja + aga, 1))
    rr = ss(T_CUA + .72, T_SEM + .36, t); brocha = pinta(XP + .10 + .36 * math.cos((t - T_CUA - .72) * 2 * math.pi * 1.0 + .6), 2.16 - 1.86 * rr); w_ = (t - T_SEM - .4) * 6.2; filo = pinta(XP + .29 + .17 * math.cos(w_), 1.25 + .62 * math.sin(w_ * .5))      # va y viene, bajando con la pintura
    tim = [XP + .86, 1.38]; sab = T_SAB - .10
    c = pj(s, "pr", "pr", f, dict(rap=1.5,
        c=[(0, "k_deadpan"), (.55, "k_chulo"), (fin + .12, "k_pillo"), (T_LLM + .30, "k_deadpan"), (T_RIE + .35, "k_aburrido"), (T_DOS + .5, "k_deadpan"), (T_CUA + .2, "k_chulo"), (T_SEM + .1, "k_orgullo"), (T_POM - .15, "k_chulo"), (T_MIR - .1, "k_guinio"), (T_FEL - .2, "k_orgullo"), (T_MES + .1, "k_chulo"), (T_TIM + .32, "k_contento"), (T_V4 + .55, "k_sorpresa"), (T_GRA + .2, "k_contento"), (T_PIN, "k_orgullo"), (T_SOL, "k_chulo"), (T_SAB + .15, "k_contento"), (T_V5 - .02, "k_pillo"), (T_F5 + .02, "k_guinio")],
        L=[(0, pinta(m[0], max(.10, m[1])) if t < fin + .05 else (-.34, .92)), (fin + .05, (-.40, 1.02)), (T_LLM, (-.36, .84)), (T_RIE + .4, (-.44, 1.0)), (T_CUA + .62, brocha), (T_SEM + .40, filo), (T_POM - .10, pinta(XP + .45, 1.12)), (T_MIR - .14, pinta(XP, 1.68)), (T_FEL - .30, pinta(XP + .1, .06, -2.62)), (T_FEL + .10, pinta(XP + .30, .06, -2.66)), (T_FEL + .32, pinta(XP - .05, .06, -2.72)), (T_MES + .05, (-.40, 1.1)), (T_TIM - .14, pinta(*tim)), (T_TIM + .42, (-.42, 1.25)), (T_V4 + .5, (-.34, .86)), (T_GRA + .25, (-.42, 1.05)), (T_PIN + .1, (-.30, .84)), (T_SOL, (-.40, 1.12)), (sab, (-.14, 1.0))],
        R=[(0, (.30, .84)), (.8, (.26, .98)), (1.7, (.34, .80)), (fin + .10, (.24, 1.0)), (T_PID + .08, (.30, 1.72)), (T_PID + .55, (.24, 1.62)), (T_PID + .95, (.32, 1.76)), (T_LLM - .10, (.22, 1.60)), (T_LLM + .30, (.30, 1.0)), (T_RIE + .3, (.12, .98)), (T_DOS, (.30, .86)), (T_CUA, (.34, .92)), (T_SEM, (.24, 1.04)), (T_POM, (.36, .80)), (T_MIR, (.28, 1.02)), (T_FEL - .2, (.34, .55)), (T_MES + .1, (.24, .92)), (T_TIM + .4, (.38, 1.30)), (T_V4 + .6, (.30, .92)), (T_GRA + .3, (.20, 1.06)), (T_REG + .3, (.34, .84)), (T_SOL - .05, (.34, 1.66)), (T_OTR + .20, (.28, 1.52)), (sab, (.14, 1.0))],
        le=[(0, -3), (fin * .55, -9), (fin + .1, 0), (T_PID + .1, -7), (T_PID + .8, -3), (T_LLM + .2, 4), (T_RIE + .3, 6), (T_DOS, 2), (T_CUA + .3, -6), (T_SEM - .2, 3), (T_SEM + .3, -5), (T_POM - .1, -7), (T_MIR, -4), (T_FEL - .2, -12), (T_MES, 0), (T_TIM - .1, -6), (T_TIM + .4, 5), (T_V4 + .5, -3), (T_GRA + .2, 5), (T_REG + .2, -4), (T_SOL, -7), (sab, 4), (T_V5 + .3, -4), (T_F5, 5)],
        lk=[(0, (-.9, .2)), (fin * .5, (-.8, -.6)), (fin + .08, (-.7, .1)), (T_LLM + .3, (-.6, 0)), (T_RIE + .4, (.3, .1)), (T_RIE + 1.0, (-.7, .1)), (T_CUA - .1, (-.8, .4)), (T_SEM - .1, (-.7, -.4)), (T_POM - .1, (-.9, -.1)), (T_MIR - .1, (-.8, .5)), (T_FEL - .2, (-.6, -.8)), (T_MES, (-.2, .3)), (T_TIM - .15, (-.9, .1)), (T_TIM + .4, (.1, .1)), (T_V4 + .5, (-.8, 0)), (T_PIN, (-.6, -.4)), (T_SOL, (-.8, .1)), (sab, (-.3, -.5)), (T_V5, (-.7, .1)), (T_F5 - .1, (.4, .2))],
        ti=[(0, -4), (1.1, 3), (fin + .1, 5), (T_PID + .5, -5), (T_LLM + .3, 7), (T_RIE + .8, -5), (T_DOS + .3, 4), (T_CUA + .3, -4), (T_SEM, 5), (T_POM, -6), (T_MIR, 5), (T_FEL, -7), (T_MES + .1, 4), (T_TIM + .4, -8), (T_V4 + .5, 4), (T_GRA + .3, -5), (T_PIN, 6), (T_SOL, -5), (sab + .1, 7), (T_V5 + .4, -6), (T_F5, 9)],
        be=[(0, -14), (fin * .6, -40), (fin + .15, 6), (T_PID + .5, -10), (T_RIE + .4, 14), (T_CUA + .3, -16), (T_POM, -20), (T_MIR, 6), (T_FEL - .2, -46), (T_MES + .1, 6), (T_TIM + .4, 12), (T_GRA, -8), (sab, 10)],
        imp=[(fin + .12, -.05), (T_PID + .1, .05), (T_POM + .02, -.04), (T_MIR + .02, .04), (T_TIM, -.05), (T_TIM + .42, .06), (T_V5, .04)], b=[(T_V5, T_F5)]), legs=lg,
        oL=O("pincel", .95, 90 if t < fin + .05 or T_CUA - .1 < t < T_TIM + .40 else round(150 + 10 * math.sin(t * 3))) if t < sab else None, oR=O("dedoP", .9) if visto(t, T_PID + .08, T_LLM + .28) or visto(t, T_SOL - .02, sab) else None)
    v0 = T_OTR - .02; q = lin(v0, sab + .06, t)      # el alcaide se la lanza y él la abraza
    if t >= v0: s.ch.append(ob("sab", "sabana", [lerp(-.72, f[0], q), lerp(1.02, 1.06 + .012 * math.sin(t * 5), q) + .42 * hop(q), lerp(-1.95, f[1] + .02, q)], 1.34 * (.45 + .55 * min(1, q * 2)), 2 * math.sin(t * 3) - 14 * hop(q), zBias=.6))
    # gotitas al pintar
    for a, x_, y_, c_ in ((T_POM, XP + .45, 1.12, "#e6ae3c"), (T_MIR, XP, 1.68, "#d8dfe6"), (T_TIM, tim[0], tim[1], "#c4473a")): gotas(s, a + .02, [x_, y_, ZB + .1], [0, .8, .6], 6, 41, c_, .018, .5)
    # botes a sus pies
    s.ex["botes"] = [[1.42, -2.55], [1.68, -2.28], [1.36, -2.18] if t > T_SEM else 0]
# ================= EL GUARDIA ANCHO =================
def guardia(t, s):
    # 1–2: entra, va a llamar con los nudillos… y se parte de risa
    if t < T_CUA + .8:
        f, lg, w, k = va("gu", t, [(0, -2.05, -1.5), (T_CEL - .9, -2.05, -1.5), (T_PID + .25, -1.02, -2.25), (T_DOS - .2, -1.02, -2.25), (T_DOS + .5, -.72, -1.86), (99, -.72, -1.86)], 120, 70); L, R = bra(w, .46, .80); nu = [XP - .22, 1.42, ZB + .05]; ris = visto(t, T_RIE, 99); q = .5 + .5 * math.sin(t * 17)
        pj(s, "gu", "gu", f, dict(c=[(0, "k_deadpan"), (T_PID + .1, "k_duda"), (T_LLM - .1, "k_sospecha"), (T_LLM + .42, "k_ido"), (T_RIE, "k_carcajada")], L=[(0, L), (T_PID + .3, (-.46, .78)), (T_LLM, (-.44, .92)), (T_RIE + .05, (-.16, .82 + .02 * q))], R=[(0, R), (T_PID + .3, (.46, .80)), (T_LLM - .06, anca(nu)), (T_LLM + .12, (.34, 1.42)), (T_LLM + .24, anca(nu)), (T_LLM + .40, (.40, 1.30)), (T_RIE + .05, (.18, .80 + .02 * q)), (T_DET - .1, anca(nu)), (T_DET + .16, (.42, 1.30)), (T_DET + .30, anca(nu)), (T_DOS + .2, (.18, .82))],
            le=[(0, 3), (T_PID + .3, -3), (T_LLM, 5), (T_RIE, -7 + 2.5 * q), (T_DET - .1, 5), (T_DOS + .2, -8 + 3 * q)], lk=[(0, (.8, .1)), (T_LLM - .1, (.8, .2)), (T_LLM + .4, (.7, 0)), (T_RIE, (.4, .2))], ti=[(0, 3), (T_PID + .4, -6), (T_LLM, 6), (T_RIE, -9 + 4 * q), (T_DET, 6), (T_DOS + .2, -10 + 4 * q)], be=[(0, 0), (T_LLM, 14), (T_RIE, -10 + 10 * q)], imp=[(T_RIE + .02 + .24 * j, .05) for j in range(12)]), legs=lg)
    # 6: los ojos en la ventanilla
    if visto(t, T_MAN + .1, T_Y6 + .16):
        a = T_ASO - .02; b = T_Y6 - .25
        pj(s, "gu", "gu", [-2.92, -.97], dict(c=[(0, "k_duda"), (a + .32, "k_sospecha"), (b, "k_susto")], L=[(0, (-.4, .8))], R=[(0, (.4, .9))], lk=[(0, (0, 0)), (a + .05, (-.8, 0)), (a + .34, (.8, 0)), (b, (0, 0)), (b + .3, (.7, .1))], ti=[(0, -5), (a + .1, 6), (a + .4, -5), (b, 2)], le=[(0, -2), (a, 2), (b, 0)]), sinSil=1)
    # 7 en adelante: entra corriendo y se queda a la izquierda
    if t >= T_V7 - .30:
        e = T_V7 - .20; K = [(T_V7 - .4, -3.3, -.95), (e, -2.9, -.95), (e + .42, -2.05, -1.15), (T_COR + .2, -1.10, -2.15), (T_V11 + .1, -1.10, -2.15), (T_V11 + .8, -1.46, -2.45), (T_F12 + .3, -1.46, -2.45), (T_V13 + .3, -1.30, -2.35), (T_V15, -1.30, -2.35), (T_V15 + .5, -1.58, -2.42), (T_F15, -1.58, -2.42), (T_F15 + .5, -1.30, -2.35), (99, -1.30, -2.35)]
        f, lg, w, k = va("gu", t, K, 190, 150); L, R = bra(w, .46, .95, .2)
        G_ = [(-.46, .82), (-.42, 1.0), (-.48, .74)]; D_ = [(.46, .84), (.40, 1.02), (.48, .76)]
        pj(s, "gu", "gu", f, dict(c=[(0, "k_susto"), (T_COR + .3, "k_preocupado"), (T_TI7 + .1, "k_duda"), (T_V8 + .2, "k_sospecha"), (T_V9 + .5, "k_ido"), (T_ALC, "k_duda"), (T_EST + .10, "k_sorpresa"), (T_V10 + .1, "k_deadpan"), (T_V11 + .2, "k_aburrido"), (T_MI11 + .3, "k_sospecha"), (T_V12 + .1, "k_ido"), (T_SON + .3, "k_susto"), (T_V13 + .1, "k_duda"), (T_DON + .3, "k_ido"), (T_V14 + .2, "k_preocupado"), (T_PU15, "k_ido"), (T_TOD + .3, "k_duda"), (T_V16, "k_sospecha"), (T_VER, "k_duda"), (T_V17 - .1, "k_rabia"), (T_FAC + .2, "k_duda"), (T_SAL + .3, "k_rabia")],
            L=[(0, L)] + vaiv(t, T_COR + .3, T_V11, G_, .62) + vaiv(t, T_V11, T_V17, G_, .8, 1) + vaiv(t, T_V17, T_F17 + 1, [(-.40, 1.35), (-.46, .84), (-.38, 1.20)], .5), R=[(0, R)] + vaiv(t, T_COR + .3, T_V11, D_, .7, 1) + [(T_V13 + .1, (.20, 1.62)), (T_V13 + .7, (.24, 1.56)), (T_V14 + .1, (.44, .84))] + vaiv(t, T_V15, T_V17, D_, .85) + vaiv(t, T_V17, T_F17 + 1, [(.50, 1.30), (.42, 1.02), (.54, 1.42)], .46, 1),
            le=[(0, 9), (T_COR + .3, -2)] + vaiv(t, T_TI7, T_F17 + 1, [4, -3, 5, -4], .75), lk=[(0, (.8, 0)), (T_COR + .3, (.8, .1)), (T_V8, (.9, .3)), (T_V9 + .3, (.7, -.6)), (T_ALC, (.8, .3)), (T_EST + .15, (.9, .1)), (T_V10, (.8, .2)), (T_V11 + .3, (.7, -.2)), (T_V12 + .1, (.7, .1)), (T_V13 + .1, (.6, .1)), (T_DON, (-.3, .2)), (T_V14, (.8, .1)), (T_V17, (.8, 0))], ti=[(0, 5)] + vaiv(t, T_COR + .3, T_F17 + 1, [-5, 6, -3, 7], .68), be=[(0, 20), (T_COR + .3, -8)] + vaiv(t, T_V9, T_F17 + 1, [10, -10], 1.1), imp=[(T_COR + .3, -.07), (T_EST + .1, .05), (T_SON + .3, .05), (T_PU15 - .16, .05), (T_FAC, .05), (T_SAL, -.05)]), legs=lg, nuca=1 if t > T_PU15 - .16 else None)
# ================= EL GUARDIA LARGO: llama al timbre =================
def largo(t, s):
    if t < T_V7 - .30: return
    e = T_V7 - .28; K = [(T_V7 - .5, -3.4, -.95), (e, -2.95, -.95), (e + .36, -2.05, -1.0), (T_COR, -.55, -1.75), (T_UNO + .15, .98, -2.52), (T_V9 + .2, .98, -2.52), (T_MI9 - .1, .98, -2.52), (T_MI9 + .55, .68, -2.52), (T_V11 - .1, .68, -2.52), (T_V11 + .75, 1.02, -2.62), (T_TOD + .35, 1.02, -2.62), (T_SA15 - .1, .40, -2.66), (99, .40, -2.66)]
    f, lg, w, k = va("g2", t, K, 230, 170); L, R = bra(w, .26, .98, .2); tb = [XP + .86, 1.38, ZB + .05]; pul = T_TI7 - .04; mir = T_TI7 + .62
    s.ex["puerta"]["hue"] = round(ss(pul + .05, pul + .5, t) * .8, 3) if t > pul else 0
    pj(s, "g2", "g2", f, dict(rap=1.3, c=[(0, "k_susto"), (T_UNO + .1, "k_preocupado"), (pul + .45, "k_ido"), (mir, "k_duda"), (T_V8 - .05, "k_miedo"), (T_F8 + .1, "k_preocupado"), (T_V9 + .8, "k_ido"), (T_EST + .08, "k_susto"), (T_V10 + .2, "k_duda"), (T_V11 + .2, "k_preocupado"), (T_MI11 + .5, "k_ido"), (T_V12 + .1, "k_sorpresa"), (T_SON + .4, "k_miedo"), (T_V13 + .1, "k_duda"), (T_V14, "k_preocupado"), (T_V15 + .3, "k_ido"), (T_TOD, "k_duda"), (T_V17, "k_miedo"), (T_SAL, "k_preocupado")],
        L=[(0, L), (T_UNO + .10, (-.30, 1.2)), (pul, anca(tb)), (pul + .16, (-.34, 1.36)), (pul + .30, anca(tb)), (pul + .52, (-.30, 1.24)), (mir, (-.26, 1.52)), (T_V9 + .1, (-.24, 1.40)), (T_V9 + .9, (-.22, .86))] + vaiv(t, T_V9 + 1.5, T_F17 + 1, [(-.24, .80), (-.20, 1.02), (-.28, .74)], .72), R=[(0, R), (T_UNO + .2, (.24, .84)), (mir + .1, (.20, 1.0)), (T_V8 + .3, (.26, .80)), (T_V9 + .8, (.18, 1.08))] + vaiv(t, T_V9 + 1.4, T_F17 + 1, [(.24, .84), (.16, 1.10), (.26, .74)], .8, 1),
        le=[(0, 10), (T_UNO + .1, -3), (pul, -7), (pul + .5, 3), (T_V8, 5)] + vaiv(t, T_V9, T_F17 + 1, [-4, 4, -2, 5], .8), lk=[(0, (.8, 0)), (T_UNO, (-.8, .1)), (mir, (-.7, .4)), (T_V8 + .1, (.0, .1)), (T_F8 - .1, (-.7, .3)), (T_V9 + .4, (-.7, -.6)), (T_ALC + .1, (-.8, .2)), (T_EST + .12, (.8, .1)), (T_V10 + .1, (-.8, .1)), (T_V12, (-.7, .1)), (T_DON, (.5, .2)), (T_V14, (-.8, .1))], ti=[(0, 4), (pul, -5), (mir, 7), (T_V8 + .2, -6)] + vaiv(t, T_V9, T_F17 + 1, [6, -6, 4, -7], .7), be=[(0, 16), (pul, -10), (T_V8, 10)] + vaiv(t, T_V9, T_F17 + 1, [-10, 12], 1.0), imp=[(pul + .02, -.05), (T_V8, .05), (T_EST + .08, .08), (T_SON + .4, .05), (T_PU15 + .06, .05)], b=[(T_V8, T_F8)]), legs=lg, nuca=1 if t > T_PU15 + .06 else None, oL=O("dedoP", .85, 0, c="#c4473a" if t > pul + .05 else None) if visto(t, T_UNO + .10, T_V9 + .85) and not (t < pul + .52 and t > pul - .1) else O("dedoP", .85, -62) if visto(t, pul - .1, pul + .52) else None)
    gotas(s, pul + .04, [tb[0], tb[1], ZB + .1], [0, .6, .5], 5, 43, "#c4473a", .02, .5)
# ================= EL ALCAIDE =================
def alcaide(t, s):
    if visto(t, T_V4 - .1, T_NOC + .55):      # 4–5: entra con el carro
        cx = kl(t, [(T_V4 - .1, -2.75), (T_V4 + .15, -2.35), (T_GRA - .1, -.22), (T_NOC, -.22), (T_NOC + .6, -.9)]); s.ex["carro"] = dict(p=[round(cx, 4), 0, -1.55], ry=round(.03 * math.sin(t * 9) * (1 - ss(T_GRA - .4, T_GRA - .1, t)), 4))
        f, lg, w, k = va("al", t, [(T_V4 - .1, -3.5, -1.55), (T_V4 + .15, -3.1, -1.6), (T_GRA - .1, -1.02, -2.05), (T_NOC, -1.02, -2.05), (T_NOC + .6, -1.7, -1.8)], 100, 60); q = .5 + .5 * math.sin(t * 16); man_ = [cx - .60, 1.02, -1.55]
        pj(s, "al", "al", f, dict(c=[(0, "k_contento"), (T_GRA - .25, "k_carcajada"), (T_REG + .1, "k_contento"), (T_PIN + .2, "k_orgullo"), (T_SOL + .1, "k_duda"), (T_SAB + .15, "k_carcajada"), (T_V5 + .2, "k_contento")], L=[(0, (-.36, .60)), (T_GRA - .2, (-.20, .62 + .02 * q)), (T_REG, (-.38, .84)), (T_PIN + .2, (-.34, .56)), (T_SOL + .1, (-.30, 1.0)), (T_SAB + .15, (-.2, .62)), (T_V5 + .2, (-.38, .74))], R=[(0, anca(man_)), (T_GRA - .22, (.20, .60 + .02 * q)), (T_REG - .05, anca([-.62, 1.30, -1.55])), (T_PIN + .3, (.42, .80)), (T_SOL + .15, (.36, 1.02)), (T_OTR + .1, (.40, .72)), (T_SAB + .15, (.22, .62)), (T_V5 + .2, (.42, 1.10))],
            le=[(0, 6), (T_GRA - .2, -7 + 3 * q), (T_REG, 7), (T_PIN + .2, -3), (T_SOL + .1, 6), (T_SAB + .15, -6 + 3 * q), (T_V5 + .3, 3)], lk=[(0, (.8, .1)), (T_REG, (.6, -.3)), (T_PIN + .2, (.8, .2)), (T_SOL, (.9, .3)), (T_V5, (.8, .2))], ti=[(0, 3), (T_GRA - .2, -8 + 4 * q), (T_REG, 6), (T_PIN + .2, -5), (T_SOL + .1, 9), (T_SAB + .15, -7), (T_V5 + .2, 5)], imp=[(T_GRA - .2 + .24 * j, .045) for j in range(5)] + [(T_REG, .05), (T_SAB + .16, -.05)]), legs=lg)
    if T_NOC + .5 < t < T_V7 - .29: s.ex["botes"] = [0, 0, 0, [.62, -2.70]]      # el bote rojo ya está ahí cuando se ve la celda vacía
    if t < T_V7 - .30: return
    e = T_V7 - .02; sub = visto(t, T_V9 - .1, T_V11 + .12); K = [(T_V7 - .4, -3.5, -.95), (e, -3.0, -.95), (e + .42, -2.1, -1.1), (T_COR + .35, -1.55, -1.6), (T_TI7, -.42, -2.0), (T_V9 - .30, -.42, -2.0), (T_V9 + .15, XP, -2.70), (T_V11 + .0, XP, -2.70), (T_V11 + .55, .56, -2.44), (T_TOD + .5, .56, -2.44), (T_SA15 + .2, .06, -2.36), (99, .06, -2.36)]
    f, lg, w, k = va("al", t, K, 130, 110); L, R = bra(w, .38, .70, .16); up = .30 * ss(T_V9 + .02, T_V9 + .26, t) * (1 - ss(T_V11 - .02, T_V11 + .22, t)); foot = [f[0], round(up, 4), f[1]] if up > .001 else f; nu = visto(t, T_V9 + .10, T_V11 + .05); pw = lambda dx, y: anca([XP + dx, y, ZB + .06])
    s.ex.setdefault("botes", [[1.42, -2.55], [1.68, -2.28], [1.36, -2.18]]); s.ex["botes"] = [0, 0, 0, [round(kl(t, [(T_V9 - .55, .62), (T_V9 - .12, XP), (T_V11 + .22, XP), (T_V11 + .75, .80)]), 4), round(kl(t, [(T_V9 - .12, -2.70), (T_V11 + .22, -2.70), (T_V11 + .75, -2.95)]), 4)]]
    fa = visto(t, T_V17 - .3, 99)
    pj(s, "al", "al", foot, dict(rap=1.25, c=[(0, "k_susto"), (T_COR + .4, "k_rabia"), (T_TI7 + .1, "k_duda"), (T_V8 + .3, "k_rabia"), (T_V9 - .1, "k_sospecha"), (T_V11 + .1, "k_rabia"), (T_CER + .2, "k_sospecha"), (T_MI11 + .5, "k_duda"), (T_V12 + .15, "k_sorpresa"), (T_SON + .25, "k_susto"), (T_V13 + .1, "k_duda"), (T_DON + .2, "k_ido"), (T_V14 + .1, "k_preocupado"), (T_V15 + .4, "k_ido"), (T_TOD, "k_sospecha"), (T_V16 + .3, "k_duda"), (T_V17 - .25, "k_rabia"), (T_FAC + .1, "k_hierve"), (T_SAL + .4, "k_rabia")],
        L=[(0, L), (T_COR + .5, (-.40, .84)), (T_TI7, (-.36, .52)), (T_V8 + .3, (-.42, .90)), (T_V9 + .12, pw(-.40, 1.50)), (T_ALC + .3, pw(-.36, 1.62)), (T_V11 + .12, (-.38, .62))] + vaiv(t, T_V11 + .7, T_V17 - .3, [(-.40, .80), (-.36, .54), (-.30, .96)], .74) + [(T_V17 - .28, (-.14, .98)), (T_FAC, (-.18, 1.08)), (T_SAL, (-.12, .94)), (T_LLE, (-.18, 1.06)), (T_HER, (-.12, .96))],
        R=[(0, R), (T_COR + .5, (.42, 1.16)), (T_TI7, (.38, .60)), (T_V8 + .3, (.44, 1.0)), (T_V9 + .12, pw(.40, 1.46)), (T_ALC + .3, pw(.36, 1.58)), (T_V10 - .02, (.52, 1.36)), (T_V10 + .22, (.46, 1.18)), (T_V10 + .42, (.54, 1.38)), (T_F10 + .3, pw(.38, 1.50)), (T_V11 + .12, (.42, .66))] + vaiv(t, T_V11 + .8, T_V13, [(.38, .60), (.42, .84), (.30, .96)], .8) + [(T_V13 + .1, (.22, 1.42)), (T_V14 + .1, (.40, .62))] + vaiv(t, T_V15, T_V17 - .3, [(.38, .60), (.30, .92), (.42, .78)], .9) + vaiv(t, T_V17 - .3, T_F17 + 1, [(.30, 1.20), (.46, .86), (.24, 1.12), (.48, 1.24)], .42),
        le=[(0, 9), (T_COR + .4, -2), (T_TI7, 5), (T_V8 + .3, -4), (T_V9 + .1, 0)] + vaiv(t, T_V9 + .4, T_V11, [3, -4, 4, -2], .55) + [(T_V11 + .1, 0)] + vaiv(t, T_V11 + .6, T_F17 + 1, [5, -4, 6, -3], .74, 1), lk=[(0, (.8, 0)), (T_TI7 - .2, (.8, .3)), (T_V9 - .1, (0, .3)), (T_V11 + .2, (-.8, .1)), (T_MI11, (-.7, .2)), (T_V12 + .1, (-.8, .2)), (T_V13 + .1, (-.5, .1)), (T_DON, (.6, .2)), (T_V14, (-.3, .3)), (T_V15 + .5, (0, .5)), (T_V17 - .3, (-.7, .1)), (T_FAC, (-.2, -.5)), (T_SAL, (-.8, .1))], ti=[(0, 5), (T_COR + .4, -6), (T_TI7, 6), (T_V9 + .1, 0), (T_ALC + .25, 7), (T_MI9, -6), (T_V10, 5)] + vaiv(t, T_V11 + .2, T_F17 + 1, [-6, 6, -4, 8], .66), be=[(0, 14), (T_COR + .4, -6), (T_V9 + .1, 0)] + vaiv(t, T_V11, T_F17 + 1, [10, -8], 1.0, 1), imp=[(T_COR + .4, -.06), (T_V9 + .26, -.05), (T_V11 + .22, -.07), (T_SON + .25, .06), (T_PU15 - .04, .06), (T_FAC + .1, .05), (T_LLE, .05)], b=[(T_V10, T_F10)]), legs=lg, nuca=1 if nu or t > T_PU15 - .04 else None, zBias=.34, oL=O("factura", .74, round(5 * math.sin(t * 7)), l=1) if fa else None)
# ================= LOS PERROS =================
def perros(t, s):
    if t < T_V8 - .1: return
    for j, (x0, z0, xs, zs, fl, col, d) in enumerate([(-2.6, -1.0, -1.02, -2.28, 0, 0, 0.), (-3.2, -.9, .44, -2.02, 1, 1, .22)]):
        a = T_V8 + d; K = [(a, x0, z0), (a + .45, -1.9 + .2 * j, -1.25), (T_HUE - .05 + d * .6, xs, zs), (T_V11 - .1, xs, zs), (T_V11 + .7 + d, -2.0, -1.0), (T_V11 + 1.2 + d, -3.4, -.9)]
        f, dd, v, vx = camino(t, K)
        if t > T_V11 + 1.2 + d: continue
        k = min(1, v / .5); hu = visto(t, T_HUE - .12 + d, T_EST + .02); sn = visto(t, T_EST + .02, T_V11 - .1); hd = .92 * ss(T_HUE - .15 + d, T_HUE + .12 + d, t) * (1 - ss(T_EST, T_EST + .14, t)); izq = fl if k < .15 and t < T_V11 else vx < 0
        s.ch.append(dict(who="gu", svgx=dict(k="perro107", col=col, an=round(dd * 9.5, 3), m=round(k, 3), hd=round(hd + (.06 * math.sin(t * 11 + j) if hu else 0), 3), co=round(t * (13 if not sn else 4), 3), ol=1 if hu else 0, t=round(t, 3), le=1 if not hu and not sn else 0, mx=.8 if sn else 0), id="pe%d" % j, foot=r3(P3([f[0] + (.035 * math.sin(t * 3.1 + j) if hu else 0), f[1]])), H=1.02, flip=1 if izq else None, zBias=.3, pivot=[620, 2100], somP=0))
# ================= EL CERRAJERO =================
CAJ = [-1.02, -1.50]
def cerrajero(t, s):
    if t < T_V11 - .05: return
    ll = T_CER + .25; K = [(T_V11 - .1, -3.3, -.95), (T_V11 + .25, -2.7, -.95), (ll - .15, -1.35, -1.75), (T_MI11 - .1, -.62, -2.38), (T_V13 - .1, -.62, -2.38), (T_V13 + .4, -.74, -2.30), (T_V15 + .1, -.74, -2.30), (T_V15 + .65, -1.06, -2.24), (T_F15, -1.06, -2.24), (T_F15 + .5, -.74, -2.30), (99, -.74, -2.30)]
    f, lg, w, k = va("ce", t, K, 140, 90); deja = ll - .05
    if t >= deja and t < T_COG: s.ex["caja"] = dict(p=[CAJ[0], 0, CAJ[1]], ry=.25)
    po = [XP + .45, 1.12, ZB + .05]; a = T_MI11 - .05; ag = 210 * ss(a, a + .3, t) * (1 - ss(a + .95, a + 1.35, t)); toca = T_RAT + .02
    if k < .1 and ag > 4: lg = ago(round(ag, 1), sep=70)
    lu = lambda x, y: anca([x, y, ZB + .12]); q = math.sin(t * 9)
    pj(s, "ce", "ce", f, dict(rap=1.2, c=[(0, "k_aburrido"), (deja, "k_deadpan"), (a, "k_sospecha"), (a + .9, "k_duda"), (a + 1.6, "k_sospecha"), (toca, "k_ido"), (T_V12 - .1, "k_deadpan"), (T_SON - .06, "k_aburrido"), (T_F12 + .15, "k_deadpan"), (T_V13 + .2, "k_aburrido"), (T_V14, "k_deadpan"), (T_TOD, "k_aburrido"), (T_V17 - .2, "k_deadpan"), (T_FAC, "k_rabia"), (T_SAL + .3, "k_aburrido"), (T_LLE + .4, "k_rabia")],
        L=[(0, (-.30, .60)), (deja, (-.34, .30)), (deja + .3, (-.32, .74)), (a, (-.30, .90)), (toca - .1, (-.30, .84)), (T_SON - .10, (-.40, 1.10)), (T_SON + .35, (-.34, 1.0)), (T_F12 + .3, (-.36, 1.08))] + vaiv(t, T_V13 + .3, T_V17 - .3, [(-.32, .74), (-.34, .92), (-.30, .66)], .85) + vaiv(t, T_V17 - .3, T_F17 + 1, [(-.36, .84), (-.30, 1.10), (-.38, .70)], .55),
        R=[(0, (.32, .80)), (a, lu(XP + .36, 1.02)), (a + .42, lu(XP + .46, 1.10)), (a + .80, lu(XP + .30, .92)), (a + 1.25, lu(XP + .06, 1.36)), (a + 1.7, lu(XP + .12, 1.44)), (toca, anca(po)), (toca + .22, (.36, 1.40)), (T_V12 + .30, (.32, 1.50)), (T_SON - .10, (.22, .96)), (T_SON + .12, (.36, 1.34)), (T_F12 - .1, (.38, 1.26)), (T_F12 + .1, (.34, 1.32))] + vaiv(t, T_F12 + .2, T_V17 - .3, [(.32, .74), (.28, .96), (.34, .68)], .8, 1) + vaiv(t, T_V17 - .3, T_F17 + 1, [(.44, 1.18), (.36, .96), (.48, 1.26)], .44),
        le=[(0, 5), (deja - .1, 12), (deja + .25, 0), (a, 9), (a + .5, 12), (a + 1.2, 4), (toca, 8), (T_V12 - .1, -2), (T_SON, 3), (T_F12 + .1, -3)] + vaiv(t, T_V13 + .3, T_F17 + 1, [4, -3, 5, -4], .8), lk=[(0, (.7, .1)), (a, (.8, -.3)), (a + 1.2, (.7, .5)), (toca, (.8, .1)), (T_V12 - .12, (0, 0)), (T_SON, (.5, .1)), (T_F12 + .1, (.7, .1)), (T_V13 + .3, (.6, .2)), (T_V14, (.8, .1)), (T_V17 - .2, (.8, 0))], ti=[(0, -3), (a, 7), (a + .6, -4), (a + 1.2, 8), (toca, 3), (T_V12, -5), (T_V12 + .5, 4), (T_SON, -4), (T_SON + .5, 5)] + vaiv(t, T_V13 + .2, T_F17 + 1, [-5, 5, -7, 4], .7), be=[(0, 8), (a, 26), (a + 1.2, 6), (T_V12 - .1, -4)] + vaiv(t, T_V13, T_F17 + 1, [8, -8], 1.0), imp=[(deja, -.05), (toca + .05, .04), (T_V12, .04), (T_SON, -.05), (T_PU15 + .16, .05), (T_FAC, .05)], b=[(T_V12, T_SON - .28), (T_SON, T_F12)]), legs=lg, nuca=1 if t > T_PU15 + .16 else None, sinhat=1 if t >= T_GOR else None,
        oL=O("maletin", 1.45, round(6 * w, 1)) if t < deja else None, oR=O("lupa", .78, round(10 + 12 * math.sin(t * 2.2))) if visto(t, deja + .3, toca - .02) else O("dedoP", .9, 0, c="#e6ae3c") if visto(t, toca + .10, T_SON - .08) else O("factura", .82, round(4 * math.sin(t * 6)), l=1) if visto(t, T_SON - .08, T_V17 - .3) else None)
# ================= EL PRESO, DETRÁS DE LA SÁBANA Y FUERA =================
T_GOR = T_LLE + .02; T_COG = T_HER - .10
def preso2(t, s):
    if visto(t, T_NOC + .55, T_V18):
        on = .55 * ss(T_V14, T_SA15, t) + .45 * ss(T_SA15, T_IGU + .3, t) + .06; inf = max(0, 1.5 * golpe(t, T_EST, 4.5, 7)) if t > T_EST else .12 * hop((t - T_EST + .5) / .5) * -1 if t > T_EST - .5 else 0; cae = lin(T_CAE, T_CAE + 1.45, t)
        s.ex["sab"] = dict(bo=round(ss(T_SA15 - .5, T_SA15 + .3, t), 3), on=round(on, 3), inf=round(inf, 3), cae=round(cae, 4))
        if visto(t, T_EST, T_EST + .7): polvo(s, T_EST + .02, [1.55, 1.75, -2.30], .34, 6, 31, .65, "#d8cdbc", .55)
        polvo(s, T_CAE + 1.05, [1.7, .10, -2.25], .62, 11, 33, 1.1, "#d8cdbc", .62)
    if not visto(t, T_V15, T_V18): return
    aso = T_IGU + .02; sale = T_F15 + .28; K = [(T_V15, 1.62, -2.80), (aso - .1, 1.58, -2.80), (aso + .30, 1.24, -2.86), (T_CAE - .12, 1.24, -2.86), (T_CAE + .35, 1.62, -2.80), (sale, 1.62, -2.80), (sale + .45, 1.42, -2.16), (T_ABR + .3, .35, -.95), (T_VER + .1, -.78, -.55), (T_SAL - .55, -.78, -.55), (T_SAL, -.58, -1.10), (T_GOR + .1, -.52, -1.50), (T_COG - .05, -.80, -1.35), (T_COG + .22, -.86, -1.30), (T_F17 - .12, -2.10, -.98), (T_V18 + .1, -2.95, -.95)]
    f, lg, w, k = va("pr", t, K, 105, 150); L, R = bra(w, .30, 1.02, .10); ag = 260 * ss(T_COG - .25, T_COG, t) * (1 - ss(T_COG + .05, T_COG + .35, t)); 
    if ag > 6: lg = ago(round(ag, 1))
    elif lg and t > sale: lg["hip"][1] += 34      # de puntillas y encogido
    gor = t >= T_GOR; lle = t >= T_COG
    pj(s, "pr", "pr", f, dict(rap=1.15, c=[(0, "k_panico"), (aso + .05, "k_sospecha"), (aso + .55, "k_pillo"), (T_CAE + .1, "k_esfuerzo"), (T_CAE + 1.25, "k_alivio"), (sale + .1, "k_sospecha"), (T_ABR, "k_chulo"), (T_VER + .25, "k_sorpresa"), (T_MEN - .1, "k_pillo"), (T_ABI, "k_guinio"), (T_ELL + .2, "k_contento"), (T_V17 + .2, "k_sospecha"), (T_GOR - .1, "k_pillo"), (T_GOR + .5, "k_orgullo"), (T_COG + .3, "k_chulo"), (T_F17 - .5, "k_guinio")],
        L=[(0, (-.16, 1.30)), (aso + .1, (-.22, 1.36)), (T_CAE - .05, (-.05, 1.62)), (T_CAE + 1.3, (-.28, .90)), (sale, L), (T_VER, (-.30, .84)), (T_VER + .3, (-.36, 1.10)), (T_MEN - .1, (-.40, 1.34)), (T_ABI, (-.30, .90)), (T_ELL, (-.38, 1.05)), (T_V17 + .1, L), (T_GOR + .02, (-.42, 1.92)), (T_GOR + .34, (-.30, 1.0)), (T_COG - .16, anca([CAJ[0] + .02, .46, CAJ[1]])), (T_COG + .1, (-.32, .74))],
        R=[(0, (.14, 1.20)), (T_CAE - .05, (.10, 1.66)), (T_CAE + 1.3, (.30, 1.30)), (T_CAE + 1.6, (.28, .84)), (sale, R), (T_VER, (.28, .88)), (T_VER + .35, (.10, 1.12)), (T_MEN, (.30, 1.0)), (T_ABI + .1, (.34, 1.24)), (T_ELL + .1, (.26, .86)), (T_V17 + .1, R), (T_GOR - .26, (.44, 1.86)), (T_GOR + .04, (.44, 1.92)), (T_GOR + .36, (.30, .96)), (T_COG + .1, R)],
        le=[(0, 0), (aso, -9), (T_CAE, 2), (T_CAE + 1.3, -4), (sale, -6), (T_VER, -3), (T_VER + .3, 5), (T_MEN, -6), (T_ABI, 3), (T_ELL + .1, -4), (T_V17 + .1, -8), (T_COG - .1, -10), (T_COG + .3, -7)], lk=[(0, (-.7, 0)), (aso + .1, (-.9, .1)), (aso + .5, (-.2, .1)), (T_CAE, (0, .5)), (T_CAE + 1.2, (-.6, .1)), (sale, (-.8, .1)), (T_VER - .2, (-.9, .1)), (T_MEN, (.8, .1)), (T_ABI, (-.8, .1)), (T_ELL, (.2, 0)), (T_V17 + .1, (.8, .1)), (T_GOR - .2, (.6, .5)), (T_GOR + .3, (.1, .1)), (T_COG - .1, (-.5, -.7)), (T_COG + .3, (-.8, .1)), (T_F17 - .5, (.3, .1))], ti=[(0, 3), (aso + .1, -10), (T_CAE, 4), (T_CAE + 1.3, 8), (sale, -5), (T_VER, 4), (T_VER + .3, -7), (T_MEN, 7), (T_ABI, -8), (T_ELL, 5), (T_V17 + .2, -4), (T_GOR + .1, 7), (T_COG, -6), (T_COG + .5, 5), (T_F17 - .4, -7)], be=[(0, -6), (aso, -26), (T_CAE + .1, 4), (sale, -20), (T_VER, 6), (T_V17 + .1, -26), (T_COG + .3, -14)], imp=[(T_CAE + 1.3, .05), (T_VER + .3, .06), (T_GOR + .1, -.05), (T_COG + .1, -.05)]), legs=lg, somP=0 if t < T_CAE + 1.3 else None, noContacto=True if t < T_CAE + 1.3 else None, zBias=.02 if t < sale + .08 else .30, sinhat=2 if gor else None, oL=O("maletin", 1.45, round(5 * w, 1)) if lle else None)
# ================= EN CASA =================
def casa(t, s):
    if t < T_V18: return
    X = CASA; mu = T_SAC - .05; tip = [X + XP + MX, 1.80 - .20 * ss(mu + .42, T_FIN + .55, t), ZB + .03]; q = lambda a, b: vaiv(t, T_NOE - .75, T_LLA + .1, [a, b], .30)
    f, lg, w, k = va("pr", t, [(T_V18, X + 1.20, -2.62), (T_V18 + .5, X + 1.08, -2.70), (99, X + 1.06, -2.74)], 130, 90); L, R = bra(w, .28, .86)
    s.ex["casaR"] = [1.87, round(tip[1], 3)] if t > mu + .40 else 0; s.ex["caja"] = dict(p=[X + .40, 0, -2.25], ry=.2)
    s.ch.append(dict(hatOf="gorra", id="gorraC", foot=[X - .27, .97, -3.0], rot=9, H=.92, zBias=.4, somP=0))
    pj(s, "pr", "pr", f, dict(rap=1.3, c=[(0, "k_contento"), (T_NOE - .75, "k_duda"), (T_NOE + .25, "k_preocupado"), (T_LLA - .05, "k_susto"), (T_LLA + .30, "k_alivio"), (mu - .12, "k_pillo"), (mu + .45, "k_deadpan")], L=[(0, L)] + q((-.20, .72), (-.24, 1.12)) + [(T_LLA + .12, (-.30, .62)), (mu - .05, (.02, .98)), (mu + .14, (-.30, 1.62)), (mu + .36, anca([tip[0] + PUN, tip[1], tip[2]]))], R=[(0, R)] + q((.24, 1.08), (.20, .70)) + [(T_LLA + .12, (.32, .60)), (mu, (.26, .92)), (mu + .4, (.30, .84))],
        le=[(0, -5)] + q(-3, 3) + [(T_LLA + .2, 5), (mu, 3), (mu + .3, -3)], lk=[(0, (-.8, 0))] + q((-.5, -.8), (.5, -.8)) + [(T_LLA, (0, .1)), (T_LLA + .3, (-.8, .1)), (mu - .1, (.2, .1)), (mu + .3, (-.9, .2))], ti=[(0, 3)] + q(-7, 7) + [(T_LLA + .3, 8), (mu - .1, -7), (mu + .35, -4)], be=[(0, -8)] + q(14, -10) + [(T_LLA + .2, 20), (mu, 0), (mu + .4, -14)], imp=[(T_LLA + .02, .06), (mu + .1, -.05)]), legs=lg, oL=O("pincel", .95, round(170 - 80 * ss(mu + .16, mu + .38, t))) if t > mu + .02 else None)
# ================= CÁMARA =================
A1 = V8((.56, 1.36, 1.55), (.46, 1.27, -3.0), 42); A2 = V8((.50, 1.30, 1.35), (.44, 1.18, -3.0), 42)
B1 = V8((-.32, 1.45, 2.75), (-.32, 1.26, -3.0), 45); B2 = V8((-.38, 1.45, 2.50), (-.36, 1.28, -3.0), 45)
S1 = V8((9.4, 1.75, -3.55), (2.5, 1.36, -3.55), 45); S2 = V8((9.0, 1.72, -3.60), (2.5, 1.36, -3.60), 45)
C1 = V8((.22, 1.40, 2.30), (.20, 1.28, -3.0), 44); C2 = V8((.34, 1.38, 2.05), (.32, 1.24, -3.0), 44)
D1 = V8((-.02, 1.40, 3.42), (.00, 1.12, -3.0), 45); D2 = V8((-.18, 1.38, 3.05), (-.18, 1.14, -3.0), 45)
E1 = V8((.22, 1.36, 1.95), (.26, 1.22, -3.0), 44)
P1 = V8((.95, 1.55, -.55), (-2.4, 1.52, -.97), 40); P2 = V8((.45, 1.58, -.65), (-2.4, 1.58, -.97), 40)
W1 = V8((.34, 1.50, 2.55), (.36, 1.30, -3.0), 48); W2 = V8((.40, 1.48, 2.30), (.42, 1.30, -3.0), 48)
F1 = V8((-.16, 1.44, 2.75), (-.14, 1.24, -3.0), 46); F2 = V8((-.02, 1.42, 2.45), (.0, 1.24, -3.0), 46)
G1 = V8((.30, 1.42, 1.60), (.48, 1.36, -3.0), 43); G2 = V8((.28, 1.42, 1.50), (.46, 1.36, -3.0), 43)
H3 = V8((.46, 1.42, 2.55), (.52, 1.26, -3.0), 46); H4 = V8((.50, 1.42, 2.38), (.56, 1.26, -3.0), 46)
H1 = V8((-.18, 1.36, 2.25), (-.20, 1.18, -3.0), 45); H2 = V8((.10, 1.38, 2.20), (.24, 1.20, -3.0), 46)
I1 = V8((-.55, 1.38, 2.05), (-.45, 1.18, -3.0), 44); I2 = V8((-.12, 1.36, 2.00), (-.10, 1.22, -3.0), 43)
J1 = V8((-.35, 1.44, 2.30), (-.35, 1.24, -3.0), 46); J2 = V8((-.05, 1.46, 2.40), (.05, 1.26, -3.0), 47)
Q1 = V8((.62, 1.46, 1.35), (1.50, 1.36, -2.7), 48); Q2 = V8((.72, 1.44, .95), (1.48, 1.26, -2.7), 51)
R1 = V8((2.20, 1.62, 2.35), (-1.22, 1.10, -1.75), 54); R2 = V8((2.02, 1.58, 2.10), (-1.34, 1.12, -1.70), 53); R3 = V8((.95, 1.50, .95), (-2.05, 1.14, -1.42), 47)
Z1 = V8((CASA + .42, 1.42, 2.05), (CASA + .36, 1.30, -3.0), 44); Z2 = [v + (CASA if i in (0, 3) else 0) for i, v in enumerate(A1)]
def _pl():
    return [(0, 0, dl(A1, A2, 0, T_CEL), {}), (T_CEL - .10, 1.10, dl(B1, B2, T_CEL, T_DET), {}), (T_DET + .05, T_DOS - T_DET + .62, dl(S1, S2, T_DOS, T_PIE + .3), {}), (T_PIE + .28, 1.60, dl(C1, C2, T_CUA, T_TIM + .4), {}),
            (T_V4 - .1, 1.0, dl(D1, D2, T_V4, T_SOL), {}), (T_SOL - .1, 1.1, dl(E1, [v + .02 for v in E1], T_SOL, T_F5), {}), (T_F5 + .10, 1.10, dl(P1, P2, T_MAN - .2, T_Y6), {}), (T_Y6 + .02, .95, dl(W1, W2, T_Y6, T_V7), {}),
            (T_V7 - .25, .95, dl(F1, F2, T_V7, T_TI7), {}), (T_TI7 - .35, 1.0, dl(G1, G2, T_TI7, T_F8), {}), (T_F8 + .05, 1.0, dl(H1, H2, T_V9, T_ALG), {}), (T_ALG - .40, .95, dl(H3, H4, T_ALG, T_V11), {}), (T_V10 + .30, 1.05, dl(I1, I2, T_V11, T_V12), {}), (T_F12 + .05, 1.2, dl(J1, J2, T_V13, T_V15 + 1.4), {}),
            (T_TOD + .20, 1.75, dl(Q1, Q2, T_SA15, T_CAE + 1.5), {}), (T_F15 + .20, 1.60, dl(R1, R2, T_V16, T_V17), {}), (T_LLE - .15, 2.0, dl(R2, R3, T_V17, T_F17 + .3), {}), (T_V18, 0, dl(Z1, Z2, T_V18, TOT), {})]
PLAN = _pl()
# ================= LUZ =================
CEL = dict(luzD=[.34, .80, .62], hemiI=.92, solI=.92, niebla=3., vin=.52, calor=.35); FUE = dict(luzD=[.42, .74, .60], hemiI=.80, solI=1.18, niebla=3., vin=.10)
def luz(t, s):
    if t >= T_V18: s.ex.update(FUE, hora=9.5, rayo=0); return
    s.ex.update(CEL); h = 10.
    if visto(t, T_F5 + .10, T_ALB + .75): h = kl(t, [(T_F5 + .10, 10.), (T_NOC + .55, 22.5), (T_ALB - .05, 28.5), (T_ALB + .70, 34.)]) % 24
    s.ex["hora"] = round(h, 3); n = min(1, ss(T_NOC, T_NOC + .5, t) * (1 - ss(T_ALB - .1, T_ALB + .45, t))); s.ex["lamp"] = round(1 - .85 * n, 3); s.ex["rayo"] = round((1 - n) * .8, 3)
    # el sol de la ventana corre por el suelo en el paso de los días
    v = lin(T_SEM - .4, T_TIM + .2, t) * 3.0; u = v % 1 if t < T_TIM + .2 else 0; s.ex["rayoP"] = [round(.9 - 1.5 * u, 3), round(-1.5 + .5 * u, 3), round(.25 + .5 * u, 3)]
    if visto(t, T_SEM - .4, T_TIM + .2): s.ex["rayo"] = round(.8 * hop(u) ** .6, 3); s.ex["solI"] = round(.92 * (.72 + .28 * hop(u)), 3)
def hierro(t, s):
    e = T_V7 - .34; a = kl(t, [(0, 82), (T_F5 + .20, 82), (T_F5 + .62, 0), (e, 0), (e + .20, 104), (e + .5, 98), (99, 98)]) if t > .01 else 82
    if visto(t, e + .2, e + 1.2): a += 7 * golpe(t, e + .2, 5, 17)
    s.ex["hierro"] = round(a, 2); s.ex["trampa"] = round(back(lin(T_MAN + .22, T_MAN + .50, t)) * (1 - ss(T_Y6 - .02, T_Y6 + .12, t)), 3); s.ex["llavesP"] = 1 if t > e or t < T_F5 else 0
def estado(i):
    global CAM, NT
    class S: pass
    s = S(); s.i = i; s.t = t = i / FPS; s.ch = []; s.ob = []; s.fx = []; s.ex = {}; NT = t; v = camara(t, PLAN); m = .012; v = [v[0] + m * N(t * .8, 2), v[1] + m * .7 * N(t * .9, 5)] + v[2:]
    CAM = v; s.ex["puerta"] = dict(m=1, r=1, d=1, pomo=1, mir=1, tim=1); s.ex["felpudo"] = 1; s.ex["marcas"] = 60
    luz(t, s); hierro(t, s)
    if t < T_V18: preso1(t, s); guardia(t, s); largo(t, s); alcaide(t, s); perros(t, s); cerrajero(t, s); preso2(t, s)
    else: casa(t, s)
    if v[0] > 2.45 and v[0] < 40: s.ex["corte"] = 1
    if visto(t, T_F15, T_V18): s.ex["cama"] = 0
    return dict(name=f"{i:05d}", t=round(t, 4), p=r3(v[:3]), l=r3(v[3:6]), fov=round(v[6], 3), roll=round(v[7], 3), chars=s.ch, obj3=s.ob, fx=s.fx, _cam=v, **s.ex)
cam_t = lambda t: camara(max(0, min(t, TOT - .01)), PLAN)
def todos(): F = muelles([estado(i) for i in range(NF)]); [f.pop("_cam") for f in F]; return F
