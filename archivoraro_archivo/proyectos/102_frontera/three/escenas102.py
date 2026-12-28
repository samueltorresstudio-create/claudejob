# escenas102.py — (lo carga video102.py) qué pasa en cada momento. Todos los tiempos salen de las palabras (tw): con la voz de verdad se recolocan solos.
# ================= MOMENTOS =================
T_CAE = .484; T_TOC = tw(1, "mueve") + .22; T_SKY = tw(1, "frontera") + (.10 if os.path.exists(AL) else .20); T_DIV = tw(1, "país") + (.27 if os.path.exists(AL) else .20); T_TAC = tw(1, "metro") + .04; T_PAL = T_TAC + .32
T_IDA = ini(2) - .04; T_DES = tw(2, "noche") - .08; T_VE2 = tw(2, "nota") - .12; T_AND2 = tw(2, "porque"); T_PA1 = tw(2, "cuatro") + .10; T_PA2 = tw(2, "palos") + .04; T_NAR = tw(2, "cuerda") + .10
T_V3 = ini(3) + .06; T_FOT = tw(3, "vaca") + .12; T_SEL = tw(3, "pasaporte") + .20
T_V4 = ini(4) - .36; T_RAY = tw(4, "raya"); T_PAR = tw(4, "casa") + .04
T_URG = tw(4, "cenan") + .22; T_COR = tw(4, "país") + .10; T_V5 = tw(4, "y", 1) - .14; T_BAR = tw(4, "baño") + .10
T_V6 = ini(5) - .42; T_MOT = tw(5, "motivo"); T_PIS = tw(5, "¡que"); T_CUE = ult(5) + .02
T_V7 = ini(6) - .36; T_GEN = tw(6, "general"); T_MIR = tw(6, "mira"); T_RIS = tw(6, "parte") - .02; T_QUE = tw(6, "que", 1); T_CAM = tw(6, "camina"); T_MAP = T_CAM + .16; T_SW = round((T_MAP + .60) * FPS) / FPS
T_FOC = tw(7, "focos"); T_PER = tw(7, "perros"); T_ALA = tw(7, "alambradas"); T_DA = tw(7, "pero"); T_TO8 = tw(7, "mañana") + .06; T_M2 = tw(7, "metro") + .02; T_M3 = tw(7, "más") + .02
T_V9 = T_M3 + .14; T_SIE = tw(8, "sienta") + .10; T_ENC = max(T_SIE + .20, tw(8, "encima")); T_NOC = tw(8, "toda"); T_TUG = tw(8, "noche", 0, True) + .06; T_TO9 = T_TUG + .32
T_AMA = tw(8, "amanece"); T_EXT = tw(8, "extranjero"); T_SIL = tw(8, "silla"); T_POL = ini(9) - .60; T_DET = tw(9, "detienen") + .02; T_ARR = tw(9, "no") - .05; T_FUE = ult(9) + .16
T_V10 = ult(9) + .12; T_PQ = tw(10, "para")
T_LAP = ini(11) - .12; T_TRA = tw(11, "traga"); T_TR0 = tw(11, "raya") + .02; T_V13 = tw(11, "y") - .42; T_TR1 = T_V13 - .02; T_CEL = tw(11, "preso") + .10; T_OJO = tw(11, "despierta") + .16; T_OTR = tw(11, "otro")
T_V14 = tw(11, "donde") - .30; T_NAD = tw(11, "nada"); T_GAL = T_NAD + .16; T_NEG = T_NAD + .32; T_SW2 = round((T_NEG + .48) * FPS) / FPS
T_ABR = tw(12, "sueltan") - .10; T_PDN = tw(12, "piden"); T_CIN = tw(12, "devuelven") - .10
T_V13H = ini(13) - .22; T_ABH = tw(13, "hermano") + .10; T_SU2 = round((tw(14, "cárcel") + .10) * FPS) / FPS; T_V15 = ult(14) - .02
T_SW3 = T_V15 + .45
T_PLT = tw(15, "ni") - .10; T_PLO = tw(15, "plato") + .14; T_VUE = T_PLT + .055
T_V18A = ini(16) - .42; T_LUZ = tw(16, "noche"); T_DEC = T_LUZ + .46; T_V18 = tw(16, "hombre") + .02; T_AGA = T_V18 + 1.02; T_TI1 = tw(16, "hacia") + .02; T_TI2 = tw(16, "otro") + .06; T_POP = TOT - .245
SG = [1.62, 0, -.75, -.14]; G24 = 24.; T_CU2 = T_NAR + .69      # hasta aquí la cuerda le pasa por delante; después, por detrás
# ================= hora, luna y luz =================
def _hora(t):
    if t < T_SW: return kl(t, [(0, 23.5), (T_IDA + .1, 23.5), (T_DES + .30, 29.4), (T_AND2, 30.3), (T_V3, 30.6), (T_V3 + .95, 34.4), (T_V4, 34.8), (T_V4 + 1.0, 42.0), (T_V5, 42.8), (T_V5 + .8, 44.4), (T_V7, 44.6), (T_V7 + .95, 41.5), (T_SW, 41.7)])
    if t < T_V9 + .5: return kl(t, [(T_SW, 23.4), (T_TO8, 23.6), (T_TO8 + .34, 30.4), (T_M2 - .10, 31.0), (T_M2 + .30, 54.6), (T_V9 + .5, 60)]) % 24
    if t < T_LAP: return kl(t, [(T_V9 + .5, 12), (T_V9 + 1.05, 21.9), (T_SIE, 22.8), (T_TUG, 27.6), (T_AMA + .25, 30.4), (T_SIL, 31.0), (T_V10, 32.2), (T_V10 + .70, 47.0), (T_LAP, 47.6)])
    if t < T_CEL + .2: return kl(t, [(T_LAP, 23.6), (T_LAP + .12, 24.2), (T_TR0 - .12, 70.4), (T_TR0 + .1, 70.9), (T_TR1, 71.4), (T_V13 + .62, 77.8), (T_CEL + .2, 78.3)]) % 24
    if t < T_SW3: return kl(t, [(T_CEL + .2, 6.3), (T_SW2 - .1, 7.0), (T_SW2, 10.2), (T_V13H, 11.0), (T_V13H + .8, 16.4), (T_SU2, 17.0), (T_SU2 + .1, 17.6), (T_V15, 17.8), (T_SW3, 19.4)])
    return kl(t, [(T_SW3, 19.6), (T_V18A, 20.3), (T_DEC, 22.6), (T_V18 + .6, 23.5), (TOT, 23.5)])
_DIR = [[0, [-.25, .62, -.62]], [4.7, [-.3, .62, -.60]], [5.7, [.62, .34, .50]], [6.8, [.62, .42, .55]], [10, [.40, .74, .55]], [16, [-.48, .56, .62]], [19, [-.72, .36, .50]], [20.5, [-.5, .5, .2]], [21.8, [-.25, .62, -.62]], [24, [-.25, .62, -.62]]]
_NOC = [[0, 1], [4.7, 1], [5.7, .35], [6.8, 0], [16, 0], [19, .1], [20.5, .75], [21.8, 1], [24, 1]]
def _tab(T, h):
    h %= 24; i = max(j for j in range(len(T) - 1) if T[j][0] <= h); k = ss(T[i][0], T[i + 1][0], h); return mix(T[i][1], T[i + 1][1], k)
def noche(t): return _tab(_NOC, _hora(t))
F0L = [-.10, .56, -1, 2.9]
def _luna(t):
    if t < T_SKY + .4: return kl(t, [(0, F0L), (.35, [-.12, .56, -1, 2.8]), (1.2, [-.30, .56, -1, 1.8]), (T_TOC + .3, [.0, .36, -1, 1.9]), (T_SKY + .4, [.0, .36, -1, 1.9])])
    if t < T_V3 + .5: return kl(t, [(T_DIV + .2, [-.3, .40, -1, 1.8]), (T_IDA, [-.3, .42, -1, 1.8]), (T_DES + .2, [-.9, .02, -1, 1.8])])
    if t < T_V9 + .5: return [-.25, .5, -1, 1.4]
    if t < T_V10: return kl(t, [(T_V9, [.55, .34, -1, 2.0]), (T_ENC, [.34, .50, -1, 2.0]), (T_NOC, [.24, .54, -1, 2.0]), (T_TUG, [-.42, .52, -1, 2.0]), (T_AMA + .2, [-1.0, .05, -1, 2.0])])
    if t < T_LAP: return kl(t, [(T_V10, [-.02, .20, -1, 2.6]), (T_V10 + .35, [-.10, .40, -1, 2.6]), (T_V10 + .55, [1, .16, -.135, 2.3]), (T_LAP, [1, .165, -.12, 2.3])])
    if t < T_CEL + .2: return kl(t, [(T_LAP, [1, .165, -.12, 2.3]), (T_LAP + 1.2, [.66, .03, -1, 1.8]), (T_V13, [.66, .05, -1, 1.8])])
    return kl(t, [(T_V18, [-.3, .45, -1, 2.3]), (T_TI1, [.02, .44, -1, 2.4]), (TOT, F0L)])
def _luzD(t):
    lm = _luna(t); a = [lm[0], max(.55, lm[1]), lm[2] * .8]; h = _hora(t); d = _tab(_DIR, h); k = ss(.35, .8, noche(t)); n = lambda v: [x / math.sqrt(sum(y * y for y in v)) for x in v]; v = mix(n(d), n(a), k)
    q = ss(T_LAP + .3, T_LAP + 1.2, t) * (1 - ss(T_V13, T_V13 + .6, t)); v = mix(v, [-.75, .62, .45], q)
    if T_CEL - .2 < t < T_SW2: v = [-.75, .50, .30]
    if T_SW2 <= t < T_V15: v = mix([-.6, .62, .35], v, ss(T_V13H, T_V13H + .8, t) * .6)
    return r3(v)
def TRAGA(t): return kl(t, [(T_TR0, 0), (T_TR0 + .40, .20), (T_TR0 + (T_TR1 - T_TR0) * .56, .54), (T_TR1 - .40, .90), (T_TR1, 1)])      # sube despacio, cae de golpe
# ================= LA RAYA =================
def salto(t, t0, d, x0, x1, h=.8): u = lin(t0, t0 + d, t); return dict(desde=round(x0, 4), raya=round(x1, 4), ola=round(u * .5 if u < 1 else 1, 4), olaW=1, olaR=430, olaH=h)      # toda la raya da un salto a la vez (los de lejos, un pelín después)
def dias(t, t0, d, x0, x1, n, h=.8): u = lin(t0, t0 + d, t) * n; k = min(n - 1, int(u)); a = x0 + (x1 - x0) * k / n; b = x0 + (x1 - x0) * (k + 1) / n; return salto(u - k, 0, 1, a, b, h)      # n saltos seguidos
def alza_cam(): return ss(3, 40, CAM[1]) if CAM else 0
def _raya(t):
    if t < T_TOC: return dict(raya=0, ini=0)
    if t < T_DIV + .75:
        u = t - T_TOC; D = 2.2 * (math.exp(3.9 * u) - 1) if u < .95 else 2.2 * (math.exp(3.705) - 1) + 330 * (u - .95); B = 5 + .34 * D; h = alza_cam(); W = B / 430; r = dict(desde=round(-6 * h, 3), raya=round(1 + 9 * h, 3), ola=round(min(1, D / (430 + B)), 4), olaW=round(W, 4), olaR=430, olaH=round(1.5 + 6.5 * h, 3), gorda=1 + 4.5 * h, gordaP=1 + 2.6 * h, brilloR=.62 * h, marca=h, niebla=1 + 2 * h, somR=22 + 118 * h, ini=0 if h < .3 else -16)
        if t > T_DIV + .1: r["ola"] = 1
        return r
    if t < T_V3: return dict(raya=1, ini=0, tenso=round(.62 * ss(T_DES, T_DES + .8, t), 3), lat=round((.05 * hop((t - T_PA2) / .35) + .30 * ss(T_NAR - .10, T_NAR, t) + .36 * ss(T_NAR + .18, T_NAR + .40, t)) if t < T_NAR + .72 else .60 * golpe(t, T_NAR + .72, 3.2, 15), 4), latZ=-1.25, latF=round(pi / 2 + 1.25 * 2.6, 4))
    if t < T_V4: r = dias(t, T_V3 + .02, .84, 1, 7, 3, .9); r["ini"] = 0; r["tumbada"] = 1 if t > T_V3 + .42 else 0; return r
    if t < T_V7: 
        if t < T_V4 + .72: r = dias(t, T_V4 + .05, .67, 7, 26.0, 4, 1.0); r["ini"] = 0; return r
        x = kl(t, [(T_V4 + .72, 26.75), (T_RAY + .02, 27.1), (T_RAY + .26, 28.0), (T_RAY + .34, 28.05), (T_RAY + .52, 28.95), (max(T_RAY + .56, T_PAR - .24), 29.0), (T_PAR, 29.9)]); g = sum(golpe(t, a, 5, 20) for a in (T_RAY + .26, T_RAY + .52, T_PAR)); return dict(raya=round(x, 4), ini=0, lat=round(.03 + .10 * g, 4), latZ=-1.5, latF=round(t * 9, 3), corte=1)
    if t < T_SW: r = dias(t, T_V7 + .05, .7, 34, 39, 2, .9); r["ini"] = 0; return r
    if t < T_V9 + .42:
        if t < T_TO8: return dict(raya=60, ini=0)
        if t < T_M2: r = salto(t, T_TO8, .34, 60, 61, .8)
        elif t < T_M3: r = salto(t, T_M2, .27, 61, 62, .9)
        elif t < T_V9: r = salto(t, T_M3, .14, 62, 63, .5)
        else: r = dias(t, T_V9, .84, 63, 100, 5, 1.0)
        r["ini"] = 0; return r
    if t < T_TUG + .10: r = dias(t, T_V9, .84, 63, 100, 5, 1.0); y = t - T_SIE; r.update(ini=0, tumbada=1, lat=round(.02 + .10 * golpe(t, T_SIE, 6, 24) + .16 * ss(T_TUG - .1, T_TUG + .1, t), 3), latF=round(t * 8, 2)); return r
    if t < T_V10 + .25: return dict(raya=101.05, ini=0)
    if t < T_LAP + .06: r = dias(t, T_V10 + .25, .50, 101.05, 199, 4, 1.0) if t < T_V10 + .75 else dict(raya=199); r.update(rastro=[199.5, 298], traga=0); return r
    q = ss(T_LAP + .3, T_LAP + 1.3, t) * (1 - ss(T_V13 + .1, T_V13 + .6, t)); aire = dict(gorda=round(1 + 1.6 * q, 3), gordaP=round(1 + .5 * q, 3), brilloR=round(.45 * q, 3), somR=round(34 + 41 * q, 1), niebla=round(1 + 1.4 * q, 3))
    if t < T_TR0: return dict(dias(t, T_LAP + .06, T_TR0 - T_LAP - .06, 199, 286, 5, 1.8), rastro=[200, 298], traga=0, **aire)
    if t < T_V13 + .75 and CAM[0] < 301.25: return dict(raya=286, traga=round(TRAGA(t), 4), rastro=[200, 298], **aire)      # MOMENTO ESPECIAL 2: la boca pasa por encima de la cárcel entera
    if t < T_V14 + 1.0: x = kl(t, [(T_V13 + .7, 301.9), (T_OJO - .06, 302.0), (T_OTR - .06, 302.75), (T_OTR + .22, 304.0), (T_V14 + .30, 304.15), (T_V14 + 1.0, 306.6)]); return dict(raya=round(min(x, 305.95), 3) if x < 305.95 else 337, ini=0, lat=round(.05 * (hop((t - T_OJO) / .6) if T_OJO < t < T_OJO + .6 else .3), 3), latZ=-4, latF=round(t * 14, 2))      # se desliza por el suelo de la celda y sale por debajo del muro
    if t < T_SU2: return dict(raya=337)
    if t < T_SW3 - .12: q = 1 - ss(T_V15 + .05, T_V15 + .35, t); return dict(raya=337, rastro=[60, 299], gorda=1 + q, gordaP=1 + .25 * q, somR=75, niebla=2)
    return dict(raya=0, ini=0)
# ================= EL POSTE SUELTO (gancho, 8, 9 y final) =================
G_ = 24.; AP = .12; Y0 = 1.42      # el hombre salta con el poste: vértice .12 s después del fotograma 0
def salto_y(u): return Y0 + G_ / 2 * AP * AP - G_ / 2 * (u - AP) ** 2      # altura del hombre alrededor del fotograma 0 (u = 0)
SP0, RZ0 = [-.08, 1.16, 0], .13
def eje(rz): return [-math.sin(rz), math.cos(rz)]
def al_hombro(f, an=.86, sube=1.40, atras=.06): d = [math.sin(an), math.cos(an)]; tip = [f[0] + atras, sube - d[1] * 1.55, f[1] + .10 - d[0] * 1.55]; return dict(p=r3(tip), r=[an, 0, 0], ata=0), (lambda k: [tip[0] - .14, tip[1] + d[1] * k, tip[2] + d[0] * k])      # poste al hombro mirando a +x (boc102.py)
def en_poste(P, rz, k, z=.12): e = eje(rz); return [P[0] + e[0] * k, P[1] + e[1] * k, P[2] + z]
HX = [(0, -.52, -.16), (T_CAE, -.30, -.02), (T_CAE + .28, -.28, .06), (T_TOC - .42, .40, .10), (T_TOC - .05, .46, .10), (T_SKY + .2, .42, .10)]
def poste(t):   # → (punta, giro) o None
    if t > TOT - 1.9 - .4 and t > T_V18:
        u = t - TOT; a, r = [.05, -.40, 0], .30
        if t < T_POP: k1 = eo((t - T_TI1) / .16) * (1 - .55 * ss(T_TI1 + .2, T_TI1 + .5, t)); k2 = eo((t - T_TI2) / .16) * (1 - .4 * ss(T_TI2 + .2, T_TI2 + .5, t)); q = ss(T_AGA, T_TI1, t); w = .02 * math.sin(t * 60) * (k1 + k2); return [.02 + .03 * k1, -.62 + .10 * k1 + .16 * k2 + .06 * ss(T_POP - .1, T_POP, t) + w * .3, 0], .02 + .10 * k1 + .20 * k2 + w
        v = lin(T_POP, TOT, t); y0 = -.40; return [mix(.04, SP0[0], v), SP0[1] + salto_y(u) - Y0 if u > -.20 else mix(y0, SP0[1] + salto_y(-.20) - Y0, lin(T_POP, TOT - .2, t)), 0], mix(.26, RZ0, ss(0, 1, v))
    if t < T_TOC + .9 + .3:
        if t < T_CAE: v = ss(.10, T_CAE, t); fy = SP0[1] + salto_y(t) - Y0; h = camino(t, HX)[0]; T_ = [h[0] - 1.35, .52, .02]; return mix([SP0[0], fy, 0], T_, v), mix(RZ0, -1.10, ss(.08, T_CAE + .05, t))
        (x, z), d, v, _ = camino(t, HX); b = .09 * golpe(t, T_CAE, 7, 17); y = .47 - b + .025 * math.sin(d * 24); an = 1.10 + .14 * golpe(t, T_CAE, 6, 14); T_ = [x + .10 - math.sin(an) * 1.75, y + (1.24 - .79) - .0, .02]; T_[1] = 1.24 - math.cos(an) * 1.75 - b
        u = ss(T_TOC - .46, T_TOC - .16, t); c = lin(T_TOC - .13, T_TOC, t) ** 2; P = mix(mix(T_, [.96, .42, 0], u), [1, -.62, 0], c); r = mix(-an, .0, u) - .10 * hop(u) ; return P, r * (1 - c) + .06 * golpe(t, T_TOC, 9, 30) * (t > T_TOC)
    if visto(t, T_PA1 - .1, T_V3 + .02): return [1, -.62, 0], round(-.05 * golpe(t, T_PA1, 6, 17) - .085 * golpe(t, T_PA2, 5, 15) + .05 * golpe(t, T_NAR, 5, 19), 4)      # el poste del desayuno
    if visto(t, T_SW, T_TO8 + .3):
        a = T_DA + .06; u = lin(a, a + .16, t); q = ss(a + .12, T_TO8 - .10, t); c = lin(T_TO8 - .12, T_TO8, t) ** 2; y = -.62 + 1.12 * back(u, 1.4) * (1 - c) + .10 * hop(q); return [60 + mix(.02 * math.sin(t * 60) * hop(u), 1.0, q), y, 0], (.10 * hop(u) - .34 * hop(q)) * (1 - c) + .05 * golpe(t, T_TO8, 9, 30)
    if visto(t, T_TUG + .10, T_TO9 + .4):
        u = ss(T_TUG + .08, T_TO9 - .12, t); c = lin(T_TO9 - .12, T_TO9, t) ** 2; P = mix(mix([99.6, .25, -.50], [101.0, .45, -.1], u), [101.05, -.62, 0], c); return P, mix(-1.35, 0, u) * (1 - c) + .05 * golpe(t, T_TO9, 9, 30)
    return None
# ================= DECORADO POR SITIOS =================
def mundo(t, s):
    e = s.ex; e.update(_raya(t)); e["hora"] = round(_hora(t), 4); e["luna"] = r3(_luna(t)); e["luzD"] = _luzD(t); e["farol"] = dict(ver=0, i=0); n = noche(t); e["agujeros"] = []
    P = poste(t)
    if P and not (T_TOC + .85 < t < T_PA1 - .1): e["suelto"] = dict(p=r3(P[0]), r=[0, 0, round(P[1], 4)])
    en0 = t < T_V3 + .6 or t > T_V18 + .2
    if en0:
        fin = t > T_V18; u = t - TOT if fin else t; f0 = 1 - ss(0, .7, abs(u)) if fin or u < .8 else 0
        e["silla"] = SG; e["farol"] = dict(p=[1.34, 0, .42] if T_SKY + .5 < t < 20 else [.92, 0, .85], i=round((mix(1, .55, f0)) * ss(.2, .7, n), 3)); e["hemiI"] = round(mix(1, .62, f0), 3); e["solI"] = round(mix(1.12, 1.5, f0), 3)
        e["agujeros"] = [[0, 0, 1.0 if t < T_DIV else round(mix(1, .72, ss(T_TAC - .1, T_TAC + .1, t)), 3)]] if t < T_IDA + 1.6 or fin else [[0, 0, .9]]
        if visto(t, T_TOC + .2, T_DIV): e["agujeros"] += [[0, -3, 1], [0, -6, 1], [0, -9, 1]]
        if fin and t < T_POP: e["agujeros"] = [[0, 0, round(.55 + .45 * ss(T_TI1, T_TI2 + .1, t), 3)]]
    if visto(t, T_DIV + .2, T_IDA + .9):      # la regla de carpintero: se abre entre el agujero viejo y el nuevo
        ab = back(lin(T_TAC - .20, T_TAC, t)); c = ss(T_IDA + .0, T_IDA + .28, t); e["regla"] = dict(p=r3(mix([0, .035, .30], [.05, .62, -.30], c)), rx=round(-1.25 * (1 - c), 3), abre=round(max(0, min(1.0, ab)) * (1 - c), 3), s=round(1 - .9 * ss(T_IDA + .24, T_IDA + .36, t), 3))
        if t > T_IDA + .36: e.pop("regla")
        q = lin(T_TAC + .06, T_PAL, t) ; b = sum(golpe(t, a, 14, 30) for a in (T_PAL, T_PAL + .24)); s.ob.append(dict(k="tepe", p=[0, round(.04 + .42 * (1 - q) ** 2, 3), .02], s=round(.95 + .1 * b, 3), r=[0, .5, 0])) if t > T_TAC + .06 else None
    elif visto(t, T_IDA + .9, T_V3 + .6): s.ob.append(dict(k="tepe", p=[0, .04, .02], s=.95, r=[0, .5, 0]))
    if visto(t, T_V3, T_V4 + .9): s.pos["ventanilla"] = [9.15, 0, -2.0]
    if visto(t, T_V4, T_V7 + .9):
        e["wc"] = round(100 * (1 - eo((t - T_CUE - .30) / .16)), 2) if t > T_CUE + .2 else 100 - 36 * ss(T_V6, T_V6 + .7, t); e["barrera"] = round(74 * (1 - back(lin(T_BAR - .14, T_BAR + .10, t), 1.2)) if t < T_CUE else 0, 2); k = 1 + .16 * golpe(t, T_PAR, 6, 24) + .06 * ss(T_PAR - .02, T_PAR + .05, t); s.sc["tarta"] = r3([k, 1 / k, 1]); e["lampM"] = round(5 * sum(golpe(t, a, 1.6, 6) for a in (T_RAY + .26, T_PAR)) + 1.2 * N(t, 3), 2)
    if visto(t, T_V7, T_SW): e["mapaRaya"] = round(kl(t, [(T_V7, .24), (T_MIR + .16, .24), (T_MIR + .26, .30), (T_MIR + .42, .30), (T_MIR + .52, .36), (T_MIR + .68, .36), (T_MIR + .78, .42), (T_QUE + .3, .42), (T_QUE + .4, .48), (T_CAM, .48), (T_CAM + .10, .62), (T_CAM + .17, .62), (T_CAM + .27, .78), (T_CAM + .34, .78), (T_CAM + .46, .947)]), 4)
    if visto(t, T_SW, T_V9 + .7):
        F = [T_FOC - .06, T_FOC + .16, T_FOC + .38]; ap = 1 - ss(T_TO8 + .3, T_TO8 + .7, t); fl = lambda a: 0 if t < a else 1 if t > a + .16 else [.9, .2, 1][int((t - a) / .055) % 3]
        e["focos"] = [round(fl(a) * ap, 2) for a in F]; w = [N(t * 1.3, i) for i in range(3)]; e["focosEn"] = [round(58.6 + 1.8 * w[0] + .8 * (t - T_FOC), 3), 11, -17]
        a = back(lin(T_ALA - .06, T_ALA + .22, t), 2.4); s.pos["campoA_al"] = [0, round(-1.7 * (1 - a), 3), 0]
        for i, (k, y) in enumerate([("focoA", 2.12), ("focoB", 2.72), ("focoC", 3.02)]): b = back(lin(F[i] - .20, F[i], t), 2.2); s.pos[k + "_p"] = [0, round(-3.2 * (1 - b), 3), 0]; s.sc[k + "_c"] = [round(max(.01, back(lin(F[i] - .10, F[i] + .06, t), 2.6)), 3)] * 3
        if noche(t) > .2: e["luces"] = [dict(p=[60.2, 2.2, 1.3], i=round(8 * noche(t) * ss(T_FOC, T_FOC + .3, t), 2), d=7, c="#ffd394")]
        e["agujeros"] = [[60, 0, .9]] if t > T_SW else []
        if t > T_M2: e["agujeros"] += [[61, 0, .9]]
        if t > T_M3: e["agujeros"] += [[62, 0, .9]]
    if visto(t, T_V9 + .5, T_V10 + .4): e["focos"] = [round(.7 * ss(T_V9 + .6, T_V9 + 1, t) * (1 - ss(T_TUG, T_AMA, t)), 3), 0, 0]; e["focosEn"] = [100, 0, 0]; e["farol"] = dict(p=[100.95, 0, .75], i=round(ss(.2, .7, n), 3)) if t < T_TUG + .02 else dict(p=[98.7, 0, -1.2], i=0, ver=0)
    if visto(t, T_V9 + .3, T_V10 + .4): e["silla2"] = SILLA(t)
    if visto(t, T_AMA + .2, T_V10 + .5): e["agujeros"] = [[100.0, -1.6, .8]]
    if visto(t, T_V10 + .3, T_LAP + 1.0): x = camino(t, H10)[0]; e["suelto"] = al_hombro([x[0], x[1]], atras=.06 - .30 * (1 - ss(T_PQ - .12, T_PQ + .02, t)), sube=1.40 + .025 * math.sin(x[0] * 9))[0]; e["farol"] = dict(ver=0, i=0); e["luces"] = [dict(p=[207.9, 2.3, 3.4], i=round(4 * noche(t) * (1 - ss(T_LAP, T_LAP + .4, t)), 2), d=6, c="#a8ccff")]
    if visto(t, T_LAP + .4, T_V13 + .75): q = ss(T_LAP + .4, T_LAP + 1.2, t); e["hemiI"] = round(1 + .25 * q, 3); e["luces"] = [dict(p=[295.5, 3.4, -14.3], i=round(14 * q * noche(t), 2), d=16, c="#ffc070"), dict(p=[318, 3, 2.5], i=round(12 * q * noche(t), 2), d=16, c="#ffc070")]; polvareda(t, s)
    if visto(t, T_SW2, T_SU2): e["suelto"] = dict(p=PC, r=[round(-.03 - .035 * golpe(t, T_ABH, 5, 16), 4), 0, 0], ata=0)
    if visto(t, T_V13 + .3, T_SW2):
        e["celda"] = 1 if CAM[0] > 301.25 or t > T_V13 + 1.0 else 0
        if t > T_CEL - .35: k = ss(T_CEL - .35, T_CEL, t); e["celdaL"] = 0; e["luces"] = [dict(p=[303.2, 2.5, -2.4], i=round(13 * k, 2), d=9, c="#fff0c8")]; e["hemiI"] = round(1 + .35 * k, 3); s.bg += [dict(V_CEL, a2=.75 * k, a1=.12 * k)]; s.fx += [dict(V_CEL, solo="haz", a1=.055 * k)]
        if t > T_GAL: u = t - T_GAL; s.rot["foto_g"] = [0, 0, round(-.55 * (1 - math.exp(-u * 9) * math.cos(u * 16)), 4)]
    if visto(t, T_SU2 - .24, T_SU2 + .50): e["zen"] = 1
    if visto(t, T_SW2, T_SU2): e["puertaC"] = round(128 * back(lin(T_ABR, T_ABR + .55, t), .9), 2)
    if t >= T_SW3 and t < T_V18 + .8:
        e["puertaH"] = 0; of = 1 - ss(T_LUZ - .04, T_LUZ + .06, t); e["lampara"] = round(max(.06, of * (1 if t < T_LUZ - .3 else [1, .3, 1, .5, 1, .4][int(t * 15) % 6])), 2) if t > T_LUZ - .3 else 1
        k = of; s.bg += [dict(V_HER, a2=.62 * k + .02, a1=.10 * k + .01)]; s.fx += [dict(V_HER, solo="haz", a1=.055 * k)]
PC = [297.0, -.42, -15.83]
def polvareda(t, s):      # el golpe de la cuerda al caer detrás y el bote de la cárcel: polvo alrededor de los muros
    t0 = T_TR1 - .40; u = (t - t0) / 1.0
    if not 0 <= u < 1: return
    for i in range(44): w = eo(u) * 3.2; s.ob.append(dict(k="polvo", p=r3([300 + 34 * H(i, 5), 1.2 + 2.2 * u + .8 * H(i, 7), 1.6 + 1.6 * H(i, 6) + w] if i % 2 else [297.6 - H(i, 5) - w, 1.2 + 2.2 * u + .8 * H(i, 7), -30 + 31 * H(i, 6)]), s=round((3.6 + 2.2 * H(i, 7)) * (.45 + 1.0 * eo(u)), 2), o=round(.72 * min(1, u * 8) * (1 - u) ** 1.2, 3), c="#a9a0cc"))
V_CEL = dict(t="ventana", q=[[301.36, 2.75, -4.95], [301.36, 2.75, -3.55], [301.36, 1.45, -3.55], [301.36, 1.45, -4.95]], n=4, d=[1, -.80, .10], y=.09)
V_CASA = dict(t="ventana", q=[[27.35, 2.86, -5.0], [28.65, 2.86, -5.0], [28.65, 1.72, -5.0], [27.35, 1.72, -5.0]], n=2, m=2, d=[.42, -.62, 1], y=.37, col="#ffd890")
V_HER = dict(t="ventana", q=[[-58.3, 2.75, -5.0], [-56.7, 2.75, -5.0], [-56.7, 1.55, -5.0], [-58.3, 1.55, -5.0]], n=2, m=2, d=[-.62, -.62, 1], y=.31, col="#ffd890")
def gob(foot, w, a=.5, ang=-.55, y0=.2, y1=1.9, col="#8a78d8", dx=0):   # 27-12-2026 · «Las sombras de la cara están mal»: fuera las franjas moradas que cruzaban caras; solo queda la de los barrotes (col="reja"), gris y suave
    if col != "reja": return None
    col = "#a5a2b6"; x, z = foot[0], foot[-1]; b = suelo(x, z); return dict(a=round(a, 3), col=col, q=[[r3([x + dx + p + ang * (y - 1.0), b + y, z]) for p, y in ((u, y1), (v, y1), (v, y0), (u, y0))] for u, v in w])
# ================= 1 · GANCHO =================
def gancho(t, s):
    if t > T_IDA + 1.7: return
    # terrones que saltan en el tirón (el mismo reparto que en el último fotograma)
    terrones(t, s)
    P = poste(t); foot, d, v, vx = camino(t, HX); y = 0
    if t < T_IDA - .02:
        if t < T_CAE: y = max(0, salto_y(t)); lg = kl(t, [(0, [-150, -60, 190, -230, -30, 30, 0]), (.22, [-120, -120, 150, -160, -20, 20, 0]), (T_CAE, [-60, 0, 90, 0, 0, 0, 60])]); legs = dict(hip=[0, lg[6]], L=lg[:2], R=lg[2:4], rotL=lg[4], rotR=lg[5], kneeOut=.8 - .4 * lin(0, T_CAE, t))
        else:
            legs, w, b, k = anda("hm", d, v, vx, 175, 130); h = 150 * math.exp(-(t - T_CAE) * 9) * math.cos((t - T_CAE) * 13) + 90 * hop((t - T_TOC + .52) / .5); legs["hip"][1] = round(legs["hip"][1] * k + h, 1)
            if t > T_TOC - .02: legs = dict(hip=[0, round(120 * math.exp(-(t - T_TOC) * 8) * math.cos((t - T_TOC) * 12), 1)], L=[-70, 0], R=[60, 0], rotL=0, rotR=0, kneeOut=.4)
        if t < T_DIV + .1:
            a, r = P if P else ([1, -.62, 0], 0); g1 = kl(t, [(0, 1.00), (T_CAE, 1.25), (T_TOC - .3, 1.25), (T_TOC, 1.52)]); g2 = kl(t, [(0, 1.46), (T_CAE, 2.2), (T_TOC - .3, 1.75), (T_TOC, 1.98)]); hL = anca(en_poste(a, r, g1), 0); hR = anca(en_poste(a, r, g2), 0)
            if t > T_TOC + .12: hL = (-.42, .74); hR = anca([1.0, 1.52, .12], 0)
            c = pj(s, "hm", "hm", foot, dict(c=[(0, "k_esfuerzo"), (T_CAE - .04, "k_susto"), (T_CAE + .20, "k_pillo"), (T_TOC - .32, "k_esfuerzo"), (T_TOC + .10, "k_carcajada"), (T_TOC + .42, "k_guinio")], L=hL, R=hR, le=[(0, -12), (.30, 4), (T_CAE + .1, 6), (T_TOC - .45, -10), (T_TOC - .08, 10), (T_TOC + .14, 4), (T_TOC + .42, -3)],
                lk=[(0, (.3, .3)), (.3, (.2, -.7)), (T_CAE + .16, (.8, .1)), (.95, (-.6, .1)), (T_TOC - .3, (.7, -.3)), (T_TOC + .14, (.3, .3)), (T_TOC + .42, (-.1, 0))], ti=[(0, -4), (T_CAE, 6), (T_CAE + .2, -8), (T_TOC, 8), (T_TOC + .3, -9)], be=[(0, -10), (T_CAE, 40), (T_CAE + .3, 24), (T_TOC, 46), (T_TOC + .25, -36)], imp=[(T_CAE, -.14), (T_TOC, -.10)]),
                legs=legs, air=y, zBias=0, contra=round(.68 * (1 - ss(.1, .8, t)), 3)); c["libre"] = [x["q"] + [.13] for x in (hL, hR) if isinstance(x, dict)]
        else:      # en cuclillas: la regla entre los dos agujeros, tapa el viejo y dos palmaditas
            f = [.34, -.55]; pa = [T_PAL, T_PAL + .24]; b = sum(golpe(t, a, 12, 26) for a in pa); al = max(hop((t - a + .10) / .20) for a in pa); hL = anca([.02, .15 + .20 * al * (t > T_TAC + .2) + .3 * (1 - lin(T_TAC + .06, T_PAL, t)) * (t > T_TAC), .05], 0); hR = anca([mix(.10, .66, ss(T_TAC - .20, T_TAC, t)), .10, .26], 0)
            c = pj(s, "hm", "hm", f, dict(c=[(0, "k_esfuerzo"), (T_TAC - .02, "k_chulo"), (T_PAL + .10, "k_pillo"), (T_PAL + .42, "k_guinio")], L=hL, R=hR, le=[(0, 10), (T_TAC, 5), (T_PAL, 9), (T_PAL + .4, 3)], lk=[(0, (.5, -.6)), (T_TAC + .06, (-.4, -.7)), (T_PAL + .34, (-.1, .1))], ti=[(0, 8), (T_TAC, -9), (T_PAL, 5), (T_PAL + .4, -10)], be=[(0, 20), (T_PAL, 34), (T_PAL + .4, 10)], imp=[(T_TAC, -.06), (T_PAL, -.05), (T_PAL + .24, -.05)]),
                legs=dict(hip=[0, 400 - round(16 * al, 1)], L=[-150, 0], R=[150, 0], rotL=-10, rotR=10, kneeOut=.9), zBias=0); c["libre"] = [[.02, .15, .05, .10], [.66, .10, .26, .10]]
    else:   # se guarda la regla y se va de puntillas hacia la izquierda, mirando atrás
        K = [(T_IDA, .34, -.55), (T_IDA + .30, .26, -.50), (T_IDA + 1.05, -2.3, -.35), (T_IDA + 1.5, -3.6, -.2)]; foot, d, v, vx = camino(t, K); legs, w, b, k = anda("hm", d, v, vx, 200, 190); q = 1 - ss(T_IDA, T_IDA + .24, t); legs["hip"][1] += round(400 * q + 20, 1); L, R = bra(w * .6, .20, 1.02, .14)
        if q > 0: legs.update(L=[-150 * q, 0], R=[150 * q, 0], kneeOut=.22 + .6 * q)
        pj(s, "hm", "hm", foot, dict(c=[(0, "k_guinio"), (T_IDA + .16, "k_pillo"), (T_IDA + .55, "k_sospecha"), (T_IDA + .85, "k_pillo")], L=[(0, (.05, .74)), (T_IDA + .28, L)], R=[(0, (.10, .80)), (T_IDA + .28, R)], le=[(0, 3), (T_IDA + .22, -9)], lk=[(0, (0, 0)), (T_IDA + .2, (-.8, 0)), (T_IDA + .52, (.9, .1)), (T_IDA + .85, (-.8, 0))], ti=[(0, -8), (T_IDA + .5, 8), (T_IDA + .85, -6)], be=-30), legs=legs)
F0T = [([-.52, .95, 2.75], 2.1), ([1.0, 1.72, 2.6], 1.9), ([-.40, .30, 3.25], 1.5), ([-.18, .42, 3.2], 1.3), ([.20, 1.02, 1.6], 1.7), ([-.95, 1.55, 1.3], 1.9), ([.72, 2.05, 1.7], 1.5)]
def terrones(t, s):
    u = t if t < 5 else t - TOT
    if not -.245 <= u < .75: return
    L = terr([-.05, .45, .1], 14, 1.0, 3, s=.8, up=1.2) + [dict(k="terronC" if i % 2 else "terron", p=p, s=k, r=[i, 2, i % 3]) for i, (p, k) in enumerate(F0T)]; h = [0, .02, .05]; T_ = .245; g = 11
    for i, o in enumerate(L):
        p0 = o["p"]; vx, vz = [(p0[j] - h[j]) / T_ for j in (0, 2)]; vy = (p0[1] - h[1]) / T_ - g / 2 * T_; f = 1 / (1 + 2.0 * max(0, u)); p = [p0[0] + vx * u * f, p0[1] + vy * u - g / 2 * u * u, p0[2] + vz * u * f]      # el aire los frena
        if p[1] < .03 or p[2] > 4.25: continue
        s.ob.append(dict(k=o["k"], p=r3(p), s=round(o["s"] * lin(-.245, -.15, u) * (1 - (ss(.40, .54, u) if p0[2] > 1 else ss(.55, .75, u))), 3), r=r3([o["r"][0] + u * 7, o["r"][1] + u * 5, o["r"][2]])))
    for i in range(-1, 3): s.ob.append(dict(k="polvo", p=r3([-.05 + .3 * i, .18 + .25 * (u + .245), .2]), s=round(.9 * (.5 + 1.4 * (u + .245)), 3), o=round(.35 * lin(-.245, -.1, u) * (1 - ss(.05, .6, u)), 3)))
def dormilon(t, s, a, b):
    if not visto(t, a, b): return
    k = lambda x: hop(((t - x) % 1.5) / .9) if (t - x) % 1.5 < .9 else 0; r = k(.2) if t < T_TOC else k(T_TOC); sus = golpe(t, T_TOC, 7, 24) if t < 10 else golpe(t, T_TI1, 7, 24); u = t if t < 10 else t - TOT; f0 = 1 - ss(0, .7, abs(u))
    c = pj(s, "gf", "gfd", [1.60, -.52], dict(c="k_chulo", L=(-.14, .66 + .05 * math.sin(u * 4.2)), R=(.14, .66 + .05 * math.sin(u * 4.2)), be=[(-9, 60 + 14 * math.sin(u * 4.2))], sq=1 + .035 * math.sin(u * 4.2)), legs=sent("gf"), dormido=1, contra=round(.35 * f0, 3)); c["head"] = [0, round(12 - 16 * r * (1 - f0) - 26 * abs(sus) * (t > T_TOC), 2), round(7 + 3 * r * (1 - f0) + 9 * sus, 2)]
# ================= 2 · AMANECE: CUATRO PALOS Y UNA CUERDA =================
def amanece(t, s):      # el del cubo se despierta con el poste pegado a la silla y no nota nada; palmada al palo; la cuerda le da en la nariz… y sigue
    if not visto(t, T_DES, T_V3 + .60): return
    K = [(T_DES + .08, 1.60, -.52), (T_DES + .52, 1.60, -1.42), (T_AND2 - .10, 1.58, -1.40), (T_PA1 - .14, 1.24, -1.20), (T_PA2 + .16, 1.24, -1.20), (T_NAR - .04, 1.12, -1.22), (T_NAR + .36, 1.16, -1.24), (T_NAR + .64, .72, -1.15), (T_V3 + .60, -.35, .35)]; foot, d, v, vx = camino(t, K); lg, w, b, k = anda("gf", d, v, vx, 170, 130); q = 1 - ss(T_DES + .02, T_DES + .22, t); H_ = sent("gf"); legs = lg if k > .05 else quieta("gf", t, 3)
    ag = ss(T_NAR + .22, T_NAR + .38, t) * (1 - ss(T_NAR + .70, T_NAR + .88, t))      # se agacha para pasar por debajo
    if q > 0: legs = dict(H_, hip=[0, round(H_["hip"][1] * q, 1)])
    legs["hip"][1] = round(legs["hip"][1] + 330 * ag, 1); L, R = bra(w * .7, .22, .84, .12); sor = lambda a: visto(t, a, a + .34); pal = max(hop((t - a + .12) / .24) for a in (T_PA1, T_PA2))
    pj(s, "gf", "gfd", foot, dict(c=[(0, "k_sorpresa"), (T_DES + .16, "k_alivio"), (T_DES + .52, "k_orgullo"), (T_VE2 - .10, "k_sospecha"), (T_VE2 + .26, "k_deadpan"), (T_AND2, "k_contento"), (T_PA1 - .16, "k_chulo"), (T_PA2 + .10, "k_orgullo"), (T_NAR, "k_susto"), (T_NAR + .36, "k_ido"), (T_NAR + .74, "k_contento")],
        L=[(0, (-.42, 1.28)), (T_DES + .40, (-.24, .78)), (T_VE2 - .10, (-.46, 1.06)), (T_VE2 + .22, (-.26, .76)), (T_AND2, L), (T_PA1 - .20, anca([.99, 1.42 + .20 * pal, .02], 0) if False else (.30, 1.02 + .18 * pal)), (T_PA2 + .20, (-.26, .84)), (T_NAR, (-.46, 1.20)), (T_NAR + .36, (-.20, .80)), (T_NAR + .74, L)],
        R=[(0, (.42, 1.30)), (T_DES + .36, (.24, .98)), (T_DES + .74, (.13, 1.12)), (T_VE2, (.30, .98)), (T_VE2 + .34, (.13, 1.13)), (T_AND2 + .1, (.30, .98)), (T_PA2 + .16, (.12, 1.12)), (T_NAR - .02, (.46, 1.18)), (T_NAR + .36, (.36, .96)), (T_NAR + .92, (.13, 1.12))],
        le=[(0, -10), (T_DES + .4, 0), (T_VE2 - .1, -6), (T_VE2 + .3, 2), (T_PA1 - .16, -9), (T_PA2 + .2, 3), (T_NAR, 9), (T_NAR + .26, -10), (T_NAR + .44, 10), (T_NAR + .9, -4)], lk=[(0, (0, .4)), (T_DES + .5, (-.3, .3)), (T_VE2 - .1, (-.7, .5)), (T_VE2 + .28, (0, 0)), (T_AND2, (-.5, .1)), (T_PA1 - .16, (.5, .5)), (T_PA2 + .2, (-.5, .1)), (T_NAR, (-.1, -.3)), (T_NAR + .36, (-.4, .5)), (T_NAR + .8, (-.4, 0))],
        ti=[(0, 0), (T_DES + .42, -6), (T_VE2 - .1, 8), (T_VE2 + .28, -5), (T_PA1, 6), (T_PA2, -6), (T_NAR + .02, -10), (T_NAR + .30, 8), (T_NAR + .8, -4)], be=[(0, -30), (T_DES + .4, 0), (T_VE2 - .1, -34), (T_VE2 + .3, 6), (T_PA1 - .16, -30), (T_NAR, 30), (T_NAR + .26, -30), (T_NAR + .42, 80), (T_NAR + .9, 0)], imp=[(T_DES + .05, .09), (T_PA2, -.04), (T_NAR + .02, -.07), (T_NAR + .30, .08)]), legs=legs, oR=dict(k="taza102", s=.85) if t > T_DES + .30 else None, air=1.10 * hop((t - T_DES - .08) / .44), zBias=-.75 if visto(t, T_NAR - .12, T_CU2) else 1.2 if visto(t, T_CU2, T_NAR + 1.0) else 0, libre=[[foot[0], .12, foot[1], .52]] if visto(t, T_NAR - .12, T_CU2) else [[1.62, .42, -.52, .34]] if visto(t, T_DES + .03, T_DES + .13) else None)      # con la cuerda en la nariz, la cuerda entera va por delante
    gotas(s, T_NAR + .02, [foot[0] + .30, 1.30, -1.0], [.5, 2.2, .7], 12, 21, "#7a4a2a", .03, .5); sacude(s, T_NAR, 5, 7, .3); sacude(s, T_PA2, 2, 6, .25)
# ================= 3 · LA VACA =================
def vaca(t, s):
    if not visto(t, T_V3 + .15, T_V4 + .75): return
    sus = visto(t, T_SEL, T_SEL + .42); hs = golpe(t, T_SEL, 6, 20); mas = math.sin(t * 9) * (t < T_FOT - .3); po = ss(T_FOT - .3, T_FOT - .1, t) * (t < T_SEL)
    s.ch.append(dict(who="gf", svgx=dict(k="vaca102", cara="susto" if sus else "guapa" if t > T_FOT - .16 else "chulo", cola=round(math.sin(t * 5.2) + .5 * math.sin(t * 8.1), 3), hx=round(10 * mas - 30 * po + 24 * hs, 1), hy=round(12 * abs(mas) - 60 * po - 70 * max(0, hs), 1), hr=round(-4 + 3 * mas - 13 * po + 9 * hs, 2), masca=round(math.sin(t * 11) * (not sus) * (1 - .7 * po), 3), pecho=round(po, 3), pata=round(max(0, math.sin((t - T_V3) * 12)) * (t < T_FOT - .45) + 1.0 * max(0, hs), 3), **{"or": round(9 * math.sin(t * 6.1) + 26 * golpe(t, T_FOT, 7, 30) - 38 * max(0, hs), 1)}), id="vaca", foot=r3([6.62, suelo(6.62, 0) + .16 * max(0, math.sin((t - T_SEL) * 15)) * math.exp(-(t - T_SEL) * 6) * (t > T_SEL), -.05]), H=1.86, zBias=4 if t < T_V3 + .84 else .3))
    if visto(t, T_FOT, T_FOT + .20): s.fx.append(dict(t="flash", a=round(.75 * (1 - (t - T_FOT) / .20) ** 2, 2)))
    f = [8.42, .62]; hay = t > T_SEL - 1.0
    pj(s, "gf", "gf3", f, dict(c=[(0, "k_deadpan"), (T_FOT - .5, "k_sospecha"), (T_FOT + .10, "k_chulo"), (T_SEL - .42, "k_pillo"), (T_SEL - .02, "k_esfuerzo"), (T_SEL + .26, "k_orgullo"), (T_SEL + .7, "k_guinio")],
        L=[(0, (-.30, 1.02)), (T_FOT - .1, (-.46, .86)), (T_SEL, (-.52, .72)), (T_SEL + .24, (-.60, 1.02))], R=[(0, (.28, .80)), (T_FOT - .4, (.16, 1.46)), (T_FOT, (.26, .92)), (T_SEL - .42, (.18, 1.62)), (T_SEL - .10, (-.36, 1.04)), (T_SEL + .22, (.30, .98))],
        le=[(0, 0), (T_FOT - .45, -5), (T_SEL - .42, 7), (T_SEL - .08, -11), (T_SEL + .26, -4)], lk=[(0, (0, -.4)), (T_FOT - .5, (-.9, 0)), (T_FOT + .3, (-.5, -.5)), (T_SEL + .28, (-.8, .1)), (T_SEL + .72, (-.1, 0))], ti=[(0, 0), (T_FOT - .5, -7), (T_SEL - .42, 9), (T_SEL - .05, -9), (T_SEL + .3, 5)], be=[(0, 0), (T_SEL - .4, 30), (T_SEL - .05, -70), (T_SEL + .3, -30)], imp=[(T_SEL, -.10)]),
        oL=dict(k="pasaporte102", s=2.2, sello=1 if t > T_SEL else 0), oR=dict(k="sello102", s=1.0), gobo=gob(f, [(-.9, -.16), (.0, .9)], .34, -.4))
    polvo(s, T_SEL, [7.98, .85, .75], .22, 5, 9, .35, "#ffffff", .6); sacude(s, T_SEL, 9, 14)
# ================= 4, 5 y 6 · LA CASA =================
def casa(t, s):
    if not visto(t, T_V4 + .25, T_V7 + .6): return
    ds = dict(dentro=1); com = lambda x, sd: hop(((t + sd) % .8) / .5) if (t + sd) % .8 < .5 and t < x else 0      # cucharadas
    sal = T_RAY + .20; s2 = T_RAY + .46; a = com(sal, .1); b_ = com(s2, .45)
    # padre
    KP = [(T_COR - .1, 28.54, -3.72), (T_COR + .22, 28.90, -4.35), (T_COR + .60, 30.80, -4.10), (T_COR + .82, 30.72, -2.4), (T_COR + 1.12, 30.86, -1.40), (T_V6 + .1, 30.92, -1.40), (T_V6 + .6, 31.02, -.95), (T_CUE + .02, 31.02, -.95), (T_CUE + .34, 32.0, -1.25), (T_CUE + .50, 32.25, -2.7)]
    KP[4] = (max(T_BAR - .08, KP[3][0] + .2), *KP[4][1:]); KP[5] = (max(KP[4][0] + .1, KP[5][0]), *KP[5][1:]); KP[6] = (KP[5][0] + .5, *KP[6][1:]); foot, d, v, vx = camino(t, KP); lg, w, b, k = anda("pa", d, v, vx, 190, 170); air = .12 * hop((t - T_PAR) / .30)
    if t < T_COR + .5: air += .30 * hop((t - T_COR + .1) / .5) * 0
    bai = t > KP[4][0] and t < T_CUE; z = math.sin((t - KP[4][0]) * 2 * pi * 1.9); B = abs(z)
    if bai: q = ss(0, .3, t - KP[4][0]); lg = dict(hip=[round((10 + 14 * z) * q, 1), round((60 - 44 * B) * q + 10, 1)], L=[70 * q, round(-90 * B * q, 1) if z > 0 else 0], R=[-60 * q, round(-90 * B * q, 1) if z < 0 else 0], rotL=14 * q, rotR=-14 * q, kneeOut=-.7)
    if t > T_CUE: lg["hip"][1] += round(230 * hop((t - T_CUE) / .46), 1)
    if t < T_CUE + .52:
        L, R = bra(w, .20, .92, .16)
        pj(s, "pa", "pa", foot, dict(c=[(0, "k_contento"), (sal, "k_susto"), (sal + .5, "k_duda"), (T_PAR - .02, "k_susto"), (T_PAR + .55, "k_ido"), (T_URG - .25, "k_chulo"), (T_URG, "k_ido"), (T_URG + .36, "k_panico"), (T_BAR, "k_susto"), (T_BAR + .45, "k_miedo"), (T_MOT + .1, "k_panico"), (T_MOT + .85, "k_pucheros"), (T_PIS - .08, "k_susto"), (T_PIS + .5, "k_panico"), (T_CUE - .10, "k_esfuerzo")],
            L=[(0, (-.16 - .0 * a, .98)), (sal, (-.42, 1.30)), (sal + .5, (-.36, .95)), (T_PAR, (-.44, 1.34)), (T_PAR + .55, (-.34, .96)), (T_URG, (-.10, .86)), (T_COR, L), (KP[4][0], (-.10, .70)), (T_PIS - .05, (-.44, 1.28)), (T_PIS + .55, (-.10, .68)), (T_CUE, L)], R=[(0, (.16, 1.0 + .34 * a)), (sal, (.42, 1.34)), (sal + .5, (.34, 1.0)), (T_PAR, (.44, 1.30)), (T_PAR + .55, (.32, .98)), (T_URG, (.10, .84)), (T_COR, R), (KP[4][0], (.10, .66)), (T_MOT + .6, (.30, 1.12)), (T_MOT + 1.0, (.10, .66)), (T_PIS - .05, (.44, 1.30)), (T_PIS + .55, (.10, .66)), (T_CUE, R)],
            le=[(0, 2), (sal, -9), (sal + .5, 3), (T_PAR, -8), (T_PAR + .5, 0), (T_URG, 6), (T_COR, 11), (KP[4][0], 6 + 4 * z), (T_PIS - .05, 12), (T_PIS + .5, 6 + 4 * z), (T_CUE, 14)], lk=[(0, (.3, -.5)), (sal, (-.3, -.6)), (sal + .5, (.4, -.3)), (T_PAR, (.7, -.2)), (T_PAR + .6, (.5, .2)), (T_URG, (0, -.8)), (T_URG + .4, (.9, 0)), (KP[4][0], (.6, .1)), (T_MOT + .8, (.2, -.9)), (T_PIS - .1, (.7, .1)), (T_CUE, (.8, 0))],
            ti=[(0, 0), (sal, 8), (T_PAR, -9), (T_PAR + .5, 6), (T_URG, -5), (T_COR, 6), (KP[4][0], -5 * z), (T_PIS - .05, 9), (T_PIS + .5, -5 * z)], be=[(0, 10), (sal, -40), (sal + .5, 0), (T_PAR, -40), (T_PAR + .5, 10), (T_URG, 44), (T_COR, 30), (KP[4][0], 40), (T_PIS - .05, 66), (T_PIS + .5, 44)], imp=[(sal, .10), (T_PAR, .12), (T_BAR, .10), (T_PIS, .09)], b=[(T_PIS, ult(5))]), legs=lg, air=air, gobo=gob(foot, [(-.62, -.12), (-.04, .46)], .42 * (1 - ss(T_COR, T_COR + .4, t)), -.5) if t < T_COR + .4 else None, pared=[70, -8, 1.05, .30] if t > T_V6 else None, **(dict(zBias=.9) if visto(t, T_COR + .56, T_COR + .84) else {}), **ds)
    if t < T_V6 + .7:
        air = .14 * hop((t - T_PAR - .02) / .30); pas = T_V5 - .3
        pj(s, "ma", "ma", [29.60, -3.80], dict(c=[(0, "k_chulo"), (s2 - .1, "k_ido"), (s2, "k_sorpresa"), (T_PAR, "k_susto"), (T_PAR + .5, "k_preocupado"), (T_URG, "k_deadpan"), (T_COR, "k_sorpresa"), (T_COR + .5, "k_aburrido")], L=[(0, (-.18, .98)), (s2, (-.44, 1.30)), (T_PAR, (-.42, 1.40)), (T_PAR + .5, (-.20, 1.42)), (T_URG - .3, (-.16, 1.0)), (T_COR + .1, (-.44, 1.20)), (T_COR + .6, (-.16, 1.0))], R=[(0, (.18, 1.0 + .3 * b_)), (s2, (.42, 1.30)), (T_PAR, (.42, 1.42)), (T_PAR + .5, (.36, .98)), (T_URG - .3, (.16, 1.0 + .26 * hop((t % .9) / .5) * (t > T_URG - .2))), (T_COR + .1, (.40, 1.02)), (T_COR + .6, (.16, 1.0 + .28 * hop(((t - T_COR) % .7) / .5)))],
            le=[(0, 0), (s2, 7), (T_PAR, -8), (T_PAR + .5, 0), (T_COR, 6), (T_COR + .6, 0)], lk=[(0, (-.4, -.3)), (sal, (-.8, -.3)), (s2, (-.4, -.6)), (T_PAR, (.4, -.4)), (T_PAR + .6, (-.4, .1)), (T_URG, (-.6, 0)), (T_COR + .2, (.8, .1)), (T_COR + .8, (.2, -.2))], ti=[(0, 0), (sal, -6), (T_PAR, 8), (T_PAR + .6, -6), (T_COR + .2, 7)], be=[(0, 0), (s2, 40), (T_PAR, -40), (T_PAR + .5, 0)], imp=[(s2, .08), (T_PAR, .11)]), air=air, **ds)
        pj(s, "ni", "ni", [27.66, -3.62], dict(c=[(0, "k_contento"), (T_RAY + .04, "k_sorpresa"), (sal + .2, "k_carcajada"), (T_PAR + .1, "k_carcajada"), (T_PAR + .9, "k_burla"), (T_COR + .1, "k_carcajada"), (T_COR + .7, "k_contento")], L=[(0, (-.20, .62)), (T_RAY + .04, (-.30, .98)), (T_PAR, (-.30, 1.02)), (T_PAR + .5, (-.24, .64)), (T_COR + .1, (-.30, .96))], R=[(0, (.20, .62)), (T_RAY + .04, (.30, .92)), (T_PAR, (.30, 1.0)), (T_PAR + .5, (.34, .90)), (T_COR + .1, (.36, .84))], le=[(0, 0), (T_RAY + .04, -10), (sal + .2, 6), (T_PAR, -6), (T_COR, 7)], lk=[(0, (.4, 0)), (T_RAY, (-.6, -.4)), (sal, (.4, -.4)), (T_PAR, (.8, 0)), (T_COR, (.8, .2))], ti=[(0, 5), (sal, -8), (T_PAR, 8), (T_PAR + .7, -8), (T_COR, 7)], imp=[(T_RAY + .04, .10), (T_PAR, .10)]), air=.36 + .10 * abs(math.sin((t - T_PAR) * 9)) * (T_PAR < t < T_PAR + .9) + .08 * hop((t - T_RAY - .04) / .3), legs=dict(hip=[0, 10], L=[-10, 0], R=[10, 0], rotL=0, rotR=0, kneeOut=.2), **ds)
    if t > T_V5 - .5:
        KG = [(T_V5 - .5, 33.0, -1.60), (T_BAR - .25, 32.88, -1.60), (T_V6 + .1, 32.84, -1.60), (T_V6 + .6, 32.30, -1.45), (T_CUE + .1, 32.30, -1.45), (T_CUE + .3, 32.55, -1.35), (T_V7 + .6, 32.55, -1.35)]; f, d, v, vx = camino(t, KG); lg, w, b, k = anda("gd", d, v, vx, 110, 90); no = math.sin((t - T_MOT - .75) * 21) * visto(t, T_MOT + .75, T_PIS - .05); cz = t < T_V6 + .30
        pj(s, "gd", "gd6", f, dict(c=[(0, "k_aburrido"), (T_BAR - .1, "k_rabia"), (T_BAR + .4, "k_orgullo"), (T_V6 + .3, "k_aburrido"), (T_MOT + .75, "k_deadpan"), (T_PIS + .05, "k_sospecha"), (T_PIS + .62, "k_burla"), (T_CUE + .1, "k_susto")],
            L=[(0, (.10, 1.02)), (T_V6 + .3, (-.50, .96)), (T_MOT, (-.54, 1.24)), (T_MOT + .5, (-.46, 1.02)), (T_MOT + .85, (-.50, 1.34)), (T_PIS + .3, (-.52, 1.12)), (T_CUE + .1, (-.40, 1.30))], R=[(0, (-.10, .94)), (T_V6 + .3, (.32, .86)), (T_MOT + .4, (.40, .82)), (T_PIS + .62, (.34, 1.24)), (T_CUE + .1, (.46, 1.24))], le=[(0, -4), (T_BAR - .1, 6), (T_BAR + .3, -6), (T_MOT, -3), (T_MOT + .5, -7), (T_PIS + .1, 5), (T_PIS + .6, -5), (T_CUE + .1, 8)],
            lk=[(0, (-.5, 0)), (T_BAR + .4, (-.2, .3)), (T_MOT, (-.6, .1)), (T_MOT + .75, (-.4 + .5 * no, .1)), (T_PIS + .1, (-.8, 0)), (T_PIS + .6, (-.3, .2)), (T_CUE + .12, (.4, -.5))], ti=[(0, 0), (T_BAR, 6), (T_MOT + .4, -7), (T_MOT + .75, 3 * no), (T_PIS + .1, 8), (T_PIS + .6, -8), (T_CUE + .1, 6)], be=[(0, 0), (T_MOT, -30), (T_MOT + .5, -56), (T_PIS, 10), (T_PIS + .6, -40), (T_CUE + .1, 30)], imp=[(T_BAR, -.06), (T_CUE + .32, .08)], b=[(T_MOT, tw(5, "viaje", 0, True))]),
            legs=lg if k > .05 else None, cruz=1 if cz else None, oL=None if cz else dict(k="sello102", s=1.15), pared=[70, -8, 1.05, .30], **ds)
    s.bg.append(dict(V_CASA, a2=.7, a1=.10)); s.fx.append(dict(V_CASA, solo="haz", a1=.05))
    gotas(s, T_PAR, [29.9, 1.45, -2.5], [0, 3.0, .1], 18, 31, "#f6e7c6", .026, .55, disp=1.0); gotas(s, T_PAR, [29.9, 1.45, -2.5], [0, 3.2, .1], 8, 37, "#e0453a", .026, .6, disp=1.1); sacude(s, T_PAR, 10, 18); sacude(s, T_BAR, 6, 12, .3); sacude(s, T_CUE + .46, 8, 8, .3)
    for j, (x, z) in enumerate([(28.05, -2.72), (28.55, -3.18), (29.35, -3.18)]):
        t0 = [sal, s2 - .1, T_PAR][j]; u = t - t0
        if 0 <= u < .5: s.ob.append(dict(k="plato", p=r3([x + .3 * u, 1.25 + 2.6 * u - 5.4 * u * u, z + .4 * u]), s=.7, r=[round(9 * u, 2), 0, round(6 * u, 2)]))
# ================= 7 · EL GENERAL =================
# zBias: el borde de atrás de la mesa está en z=-2,34; con esto la mesa tapa a los dos por la cintura (queja del usuario: el cabo salía pintado encima del mapa y medio transparente). Se mide con traspasos.js
def general(t, s):
    if not visto(t, T_V7 + .2, T_SW + .01): return
    ri = ss(T_RIS, T_RIS + .12, t); b = abs(math.sin((t - T_RIS) * pi * 4.6)) * ri; q = t > T_QUE - .05; ri2 = b if not q else 0; po = abs(math.sin((t - T_RIS) * pi * 2.3)) * (ri if not q else 0); fi = visto(t, T_QUE + .15, T_CAM + .1); dd = .09 * math.sin((t - T_QUE) * 13); u7 = T_V7 + .8; c2 = t > T_CAM + .12; b2 = abs(math.sin((t - T_CAM) * pi * 4.6)) * c2
    pj(s, "ge", "ge", [45.38, -2.55], dict(c=[(0, "k_aburrido"), (T_V7 + .75, "k_sospecha"), (T_GEN, "k_duda"), (T_MIR + .1, "k_ido"), (T_MIR + .42, "k_sorpresa"), (T_RIS - .22, "k_sospecha"), (T_RIS, "k_carcajada"), (T_QUE - .22, "k_llanto"), (T_QUE, "k_burla"), (T_QUE + .5, "k_pillo"), (T_CAM + .08, "k_carcajada")],
        L=[(0, (-.46, 1.0)), (u7, (-.40, 1.30)), (T_MIR, (-.52, .98)), (T_RIS, (-.50, 1.0 + .26 * po)), (T_QUE - .22, (-.12, 1.62)), (T_QUE + .1, (-.52 + (dd if fi else 0), 1.02 + (abs(dd) if fi else 0))), (T_CAM + .1, (-.46, 1.02 + .2 * b2))], R=[(0, (.50, .95)), (u7, (.46, 1.36)), (T_MIR, (.48, 1.0)), (T_MIR + .42, (.46, 1.46)), (T_RIS, (.52, 1.02 + .28 * (1 - po) * ri)), (T_QUE - .22, (.50, 1.0)), (T_QUE + .3, (.56, 1.42)), (T_CAM + .1, (.30, .98))],
        le=[(0, -4), (u7, -7), (T_MIR, 9), (T_MIR + .6, 13), (T_RIS - .1, 0), (T_RIS, 6 - 5 * b), (T_QUE - .2, 3), (T_QUE + .2, -5), (T_CAM, 6), (T_CAM + .12, 6 - 5 * b2)], lk=[(0, (-.2, -.2)), (T_V7 + .7, (-.8, 0)), (T_MIR, (-.2, -.9)), (T_MIR + .62, (0, -.9)), (T_RIS, (-.2, .5)), (T_QUE - .2, (0, .2)), (T_QUE + .1, (-.4, -.7)), (T_QUE + .5, (-.8, .1)), (T_CAM + .1, (-.1, .4))],
        ti=[(0, 0), (u7, 8), (T_MIR, -7), (T_RIS - .1, 0), (T_RIS, 9 + 6 * b), (T_QUE - .2, -8), (T_QUE + .5, 9), (T_CAM + .1, -6 + 6 * b2)], be=[(0, -10), (u7, -40), (T_MIR, 40), (T_RIS, 10), (T_QUE, -20), (T_CAM, 20)], sq=1 - .06 * ri2 - .05 * b2, imp=[(T_RIS - .06, -.08), (T_RIS + .05, .08), (T_CAM + .1, .08)], b=[(T_QUE, T_CAM - .08), (T_CAM, T_CAM + .14)]), dentro=1, zBias=.05, pared=[90, -30, 1.10, .34], gobo=gob([45.30, -2.55], [(-1.0, .22)], .40, .35, .4, 2.3))
    te = ri * math.sin(t * 95) * 5 * (t < T_QUE)
    pj(s, "gf", "gf7", [44.10, -2.15], dict(c=[(0, "k_miedo"), (T_V7 + .7, "k_susto"), (T_V7 + 1.2, "k_preocupado"), (T_MIR + .1, "k_panico"), (T_MIR + .9, "k_ido"), (T_RIS + .06, "k_panico"), (T_RIS + .75, "k_pucheros"), (T_QUE + .2, "k_preocupado"), (T_QUE + .75, "k_triste"), (T_CAM + .15, "k_pucheros")],
        L=[(0, (-.30, .92)), (u7, (-.42, 1.36)), (u7 + .45, (-.36, 1.02)), (T_MIR + .3, (-.08, 1.36)), (T_RIS + .05, (-.26, .82)), (T_QUE + .3, (-.34, 1.0))], R=[(0, (.40, 1.0)), (u7, (.44, 1.14)), (u7 + .28, (.38, .96)), (u7 + .56, (.46, 1.12)), (T_MIR, (.40, 1.0)), (T_RIS + .05, (.34, .92)), (T_QUE + .2, (.42, 1.06)), (T_CAM + .1, (.30, .80))],
        le=[(0, 3), (u7, 9), (u7 + .5, 4), (T_MIR, 8), (T_RIS + .05, -6), (T_QUE, 4), (T_CAM, -2)], lk=[(0, (.6, 0)), (T_MIR, (.4, -.9)), (T_MIR + .8, (.8, .2)), (T_RIS + .05, (.8, .1)), (T_RIS + .75, (-.2, -.6)), (T_QUE, (.7, 0)), (T_CAM + .15, (0, .1))], ti=[(0, 5), (u7, -6), (T_MIR, 7), (T_RIS + .05, te * .4), (T_RIS + .75, 8), (T_QUE, -4)], be=[(0, 30), (u7, 56), (T_MIR, 50), (T_RIS + .05, 20 + te), (T_RIS + .75, 46), (T_QUE, 30)], imp=[(u7, .06), (T_RIS + .05, .08)], b=[(T_V7 + .75, T_MIR - .25)]), dentro=1, zBias=-.33, oR=dict(k="libreta102", s=1.05), pared=[-90, -30, 1.10, .34])
    for j in range(5):
        if visto(t, T_RIS, T_QUE): sacude(s, T_RIS + .22 + j * .435, 4, 9, .2)
# ================= 8 · FOCOS, PERROS Y ALAMBRADAS =================
H8 = [(T_DA - .62, 58.0, .12), (T_DA + .02, 59.50, .10), (T_DA + .16, 59.52, .10), (T_TO8 - .12, 60.36, .10), (T_TO8 + .02, 60.44, .10), (T_M2 + .02, 60.40, .10), (T_M2 + .24, 61.10, .12), (T_M3 + .02, 61.22, .12), (T_M3 + .18, 62.1, .12), (T_V9 + .5, 64.5, .12)]
def focos(t, s):
    if not visto(t, T_SW - .01, T_V9 + .62): return
    for j, (x, z, a) in enumerate([(61.42, 1.15, T_PER - .10), (61.75, -1.3, T_PER + .14)]):
        if t < a - .26: continue
        y = 1.6 * (1 - lin(a - .26, a, t) ** 2) if t < a else .10 * abs(math.sin((t - a) * 16)) * math.exp(-(t - a) * 9); q = 1 - .22 * golpe(t, a, 9, 26); s.ch.append(dict(who="gf", svgx=dict(k="perro102", col=j, u=round(t * .7 + j * .4, 3), len=1 if j == 0 and t > T_DA else 0), id="perro%d" % j, foot=r3([x, y, z]), H=round(1.32 * q, 4), sx=round(1 / q, 3), zBias=.3)); polvo(s, a, [x, 0, z + .1], .4, 6, 40 + j, .45, "#5a6a9c")
    # el guardia de espaldas, vigilando el lado que no es
    f = [61.05, mix(-1.7, -2.4, ss(T_DA + .5, T_TO8 + .3, t))]; vu = t > T_TO8 + .62 or t < T_ALA + .20; gi8 = hop((t - T_ALA - .10) / .20)
    pj(s, "gf", "gf8", f, dict(c=[(0, "k_sospecha"), (T_FOC - .04, "k_orgullo"), (T_PER, "k_contento"), (T_ALA - .06, "k_chulo"), (T_TO8 + .62, "k_susto"), (T_M2 + .2, "k_panico")], L=[(0, (-.26, .80)), (T_FOC - .04, (-.50, 1.50)), (T_PER, (-.30, .86)), (T_ALA, (-.14, 1.02)), (T_DA, (-.30, .76)), (T_TO8 + .62, (-.44, 1.34)), (T_M2 + .2, (-.12, 1.52))], R=[(0, (.26, .80)), (T_PER - .04, (.52, 1.12)), (T_ALA - .05, (.50, 1.52)), (T_ALA + .22, (.30, .82)), (T_DA + .1, (.30, .78)), (T_TO8 + .62, (.44, 1.30)), (T_M2 + .2, (.12, 1.50))], le=[(0, 0), (T_FOC, -6), (T_PER, 6), (T_ALA, -5), (T_DA, 5), (T_TO8 + .62, -7)], lk=[(0, (-.8, 0)), (T_FOC, (-.6, .6)), (T_PER, (.7, -.6)), (T_ALA - .05, (.8, .2)), (T_DA, (-.8, 0)), (T_TO8 + .62, (.2, -.4))], imp=[(T_FOC, .08), (T_PER, .07), (T_ALA - .05, .08), (T_TO8 + .62, .10)]), nuca=None if vu else 1, sx=round(1 - .52 * gi8, 3) if gi8 > .02 else None)
    if t > T_DA - .55:
        foot, d, v, vx = camino(t, H8); lg, w, b, k = anda("hm", d, v, vx, 180, 130); P = poste(t) if t < T_TO8 + .3 else ([61, -.62, 0], 0); pl = 0; L, R = bra(w, .24, .86, .16); vu_ = T_M2 - .16; air = .30 * hop((t - T_M2 + .1) / .30) + .30 * hop((t - T_M3 + .12) / .24)
        hL = anca(en_poste(*P, mix(1.62, 1.0, ss(T_DA + .06, T_DA + .22, t) * (1 - ss(T_TO8 - .12, T_TO8, t)))), 0); hR = anca(en_poste(*P, mix(2.02, 1.5, ss(T_DA + .06, T_DA + .22, t) * (1 - ss(T_TO8 - .12, T_TO8, t)))), 0)
        if t < T_DA - .10: hL, hR = L, R
        if t > T_TO8 + .12: hL, hR = [(0, (-.40, .76)), (vu_, (-.44, 1.30)), (T_M3, L)], [(0, (.50, 1.42)), (vu_, (.44, 1.42)), (T_M3, R)]
        if t > T_TO8 - .4: h = 110 * golpe(t, T_TO8, 9, 14); lg["hip"][1] += round(h, 1)
        c = pj(s, "hm", "hm8", foot, dict(c=[(0, "k_pillo"), (T_DA - .02, "k_esfuerzo"), (T_DA + .26, "k_guinio"), (T_TO8 - .14, "k_esfuerzo"), (T_TO8 + .12, "k_contento"), (T_M2 - .2, "k_carcajada")], L=hL, R=hR, le=[(0, 7), (T_DA + .02, -14), (T_DA + .26, 4), (T_TO8 - .06, 10), (T_TO8 + .14, -3), (vu_, 5)], lk=[(0, (.8, 0)), (T_DA - .1, (.7, .2)), (T_DA + .24, (0, 0)), (T_TO8 - .12, (.6, -.3)), (T_TO8 + .15, (-.1, .1)), (vu_, (.8, .2))], ti=[(0, -6), (T_DA - .1, 8), (T_DA + .3, -10), (T_TO8, 8), (T_TO8 + .2, -8)], be=[(0, 34), (T_TO8 - .06, 46), (T_TO8 + .14, -30), (vu_, 20)], imp=[(T_TO8, -.10), (T_M2 + .22, -.07)]), legs=lg, air=air, zBias=0, gobo=gob(foot, [(-.5, .02), (.30, .9)], .34 * noche(t), .5, .1, 2.0, "#6a62d8"))
        if T_DA - .10 <= t <= T_TO8 + .12: c["libre"] = [x["q"] + [.12] for x in (hL, hR)]
    vuelan(s, T_TO8, [61, .05, .1], [0, 2.2, .6], 9, 51, .7); polvo(s, T_TO8, [61, 0, .1], .5, 6, 52); vuelan(s, T_DA + .08, [60, .05, .1], [0, 2.6, .5], 9, 57, .7); sacude(s, T_DA + .08, 5, 9, .3); sacude(s, T_TO8, 8, 16); polvo(s, T_ALA + .14, [62.4, 0, .6], .7, 7, 53, .5, "#5a6a9c"); sacude(s, T_ALA + .12, 6, 12, .35)
    for a, x in ((T_M2 + .14, 62), (T_M3 + .08, 63)): vuelan(s, a, [x, .05, .1], [0, 2.2, .6], 7, 55, .7); polvo(s, a, [x, 0, .1], .5, 5, 56)
    for j, a in enumerate((T_FOC - .06, T_FOC + .16, T_FOC + .38)): sacude(s, a, 3, 7, .2)
# ================= 9 y 10 · EL MEJOR GUARDIA =================
KG9 = [(T_V9 + .55, 99.25, .30), (T_SIE - .30, 99.75, .30), (T_SIE + .02, 99.62, .34), (T_ENC + .02, 99.66, .30), (T_ENC + .22, 100.0, .12)]
def X10(t): u = t - T_ARR; n = .62; return 0 if u < 0 else -1.05 * (int(u / n) + ss(0, .62, (u / n) % 1))      # el policía tira de la silla a tirones
def SILLA(t):
    if t < T_SIE: (x, z), d, v, _ = camino(t, KG9); u = lin(T_SIE - .28, T_SIE, t); b = [x + .42, .62 + .03 * math.sin(d * 20), .22]; return r3([mix(b[0], 100.0, ss(0, 1, u)), b[1] + .42 * hop(u * .9) - b[1] * u ** 3, mix(b[2], -.05, u)]) + [0, round(-.35 * (1 - u), 3)]
    j = .12 * hop((t - T_TUG) / .26) + .05 * abs(golpe(t, T_ENC + .22, 9, 20)); x = X10(t) if t > T_ARR else 0; w = hop(((t - T_ARR) / .62) % 1) if t > T_ARR else 0; return r3([100.0 + x, j + .05 * w, -.05]) + [0, round(.05 * golpe(t, T_SIE, 8, 26) + .16 * w, 3)]
def guardia(t, s):
    if not visto(t, T_V9 + .5, T_V10 + .45): return
    foot, d, v, vx = camino(t, KG9); si = ss(T_ENC + .02, T_ENC + .24, t); lg, w, b, k = anda("gd", d, v, vx, 150, 110); S_ = sent("gd", .50, 40); y = SILLA(t); arr = t > T_ARR; air = y[1] if si >= 1 else 0
    if si > 0: lg = dict(S_, hip=[0, round(S_["hip"][1] * si, 1)])
    if si >= 1: foot = [y[0], .12]
    if arr: ww = (t - T_ARR) * 9; lg = dict(S_, L=[-70 + 40 * math.sin(ww), -60 - 50 * math.cos(ww)], R=[70 + 40 * math.sin(ww + 2), -60 - 50 * math.cos(ww + 2)])
    cz = visto(t, T_ENC + .42, T_AMA + .12) or visto(t, T_AMA + .55, T_EXT + .1); so = t > T_NOC + .55 and t < T_AMA + .1; ro = hop(((t - T_NOC) % .8) / .8); q = (hop((t - T_NOC - .3) / .24)); ch = visto(t, T_SIL - .06, T_SIL + .7); gr = golpe(t, T_SIL, 4, 18) * ch
    sq = [y[0] - .20, y[1] + .47, y[2] + .30]; llv = t < T_SIE - .02
    lh = [(0, (-.34, .84)), (T_SIE - .02, (.40, .62)), (T_ENC + .3, (.10, 1.0)), (T_AMA + .1, (-.44, 1.42)), (T_AMA + .55, (.10, 1.0)), (T_EXT + .1, (-.38, 1.08)), (T_SIL - .1, (-.26, .60)), (T_SIL + .7, (-.30, 1.0)), (T_DET, (-.46, 1.02)), (T_DET + .3, (-.42, 1.26)), (T_ARR, (-.52, 1.04 + .08 * math.sin(t * 20)))]
    rh = [(0, anca(sq, 0)), (T_SIE - .02, (.46, .70)), (T_ENC + .3, (-.10, .94)), (T_AMA + .1, (.44, 1.44)), (T_AMA + .55, (-.10, .94)), (T_EXT + .1, (.50, 1.16)), (T_SIL - .1, (.26, .60)), (T_SIL + .7, (.36, 1.16)), (T_DET, (.44, 1.36)), (T_DET + .3, (.20, 1.30)), (T_ARR, (.50, 1.36 + .06 * math.sin(t * 23)))]
    c = pj(s, "gd", "gd9", foot, dict(c=[(0, "k_chulo"), (T_SIE - .3, "k_esfuerzo"), (T_SIE + .1, "k_orgullo"), (T_ENC + .24, "k_rabia"), (T_NOC + .08, "k_sospecha"), (T_NOC + .36, "k_aburrido"), (T_NOC + .72, "k_alivio"), (T_AMA + .12, "k_contento"), (T_AMA + .55, "k_orgullo"), (T_EXT + .02, "k_guinio"), (T_EXT + .28, "k_susto"), (T_SIL - .05, "k_ido"), (T_SIL + .45, "k_panico"), (T_POL + .4, "k_sorpresa"), (T_DET, "k_susto"), (T_DET + .42, "k_pucheros"), (T_ARR + .02, "k_llanto")], L=lh, R=rh,
        le=[(0, 6), (T_SIE - .3, -8), (T_SIE - .04, 12), (T_SIE + .2, 0), (T_ENC + .28, 4), (T_NOC + .6, 7 + 3 * ro), (T_AMA + .1, -7), (T_AMA + .55, -2), (T_EXT + .25, 6), (T_SIL - .1, 9), (T_SIL + .6, -3), (T_DET, -7), (T_ARR, 9)], lk=[(0, (.6, 0)), (T_SIE - .3, (.6, -.7)), (T_SIE + .15, (0, 0)), (T_ENC + .3, (0, .1)), (T_ENC + .62, (-.7, 0)), (T_NOC + .05, (.6, 0)), (T_NOC + .4, (0, -.2)), (T_AMA + .15, (0, .4)), (T_AMA + .55, (.1, .2)), (T_EXT + .05, (.8, .1)), (T_EXT + .5, (.95, .3)), (T_SIL - .1, (-.2, -.9)), (T_SIL + .4, (.6, .1)), (T_POL + .4, (-.9, .1)), (T_ARR, (.7, .1))],
        ti=[(0, 0), (T_SIE, 8), (T_ENC + .3, 0), (T_NOC + .4, 9), (T_NOC + .72, 16 + 5 * ro), (T_AMA + .1, -5), (T_AMA + .55, 0), (T_EXT + .28, 8), (T_SIL - .08, -7), (T_SIL + .5, 7), (T_DET, -9), (T_ARR, 9)], be=[(0, 20), (T_SIE, 40), (T_ENC + .3, 0), (T_NOC + .72, 34), (T_AMA + .1, -34), (T_AMA + .55, -14), (T_EXT + .28, 20), (T_DET, -34), (T_ARR, 26)], imp=[(T_SIE, -.10), (T_ENC + .24, -.12), (T_TUG + .26, -.10), (T_AMA + .1, .08), (T_EXT + .28, .10), (T_DET, .09)]),
        legs=lg, air=air, cruz=1 if cz else None, gobo=gob([foot[0], foot[-1]], [(-.9, -.02)], .42 * noche(t), .32, .1, 2.0, "#5a52d0") if noche(t) > .1 else None, oL=dict(k="esposas102", s=1.1) if t > T_DET else None)
    if llv: c["libre"] = [sq + [.13]]
    # el hombre, detrás: se asoma, tira de la cuerda como de un mantel y clava el poste al otro lado
    if visto(t, T_NOC - .25, T_AMA + .48):
        K = [(T_NOC - .25, 97.7, -.80), (T_NOC + .22, 98.98, -.80), (T_TUG - .12, 98.98, -.72), (T_TO9 - .06, 100.72, -.62), (T_TO9 + .10, 100.74, -.62), (T_AMA + .48, 97.9, -1.3)]; f, d, v, vx = camino(t, K); lg, w, b, k = anda("hm", d, v, vx, 185, 120); P = poste(t); L, R = bra(w, .22, .95, .16); hL, hR = [(0, L), (T_NOC + .2, (-.35, .85)), (T_TUG - .3, (-.10, .60)), (T_TO9 + .12, L)], [(0, R), (T_NOC + .2, (.18, 1.36)), (T_TUG - .3, (.20, .55)), (T_TO9 + .12, R)]
        if P and t < T_TO9 + .12: hL, hR = anca(en_poste(*P, 1.5), 0), anca(en_poste(*P, 2.1), 0)
        pj(s, "hm", "hm9", f, dict(c=[(0, "k_sospecha"), (T_NOC + .55, "k_pillo"), (T_TUG - .20, "k_esfuerzo"), (T_TO9 + .06, "k_carcajada")], L=hL, R=hR, le=[(0, 9), (T_NOC + .22, 5), (T_TUG - .3, 14), (T_TUG, 10), (T_TO9 + .06, -8)], lk=[(0, (.8, .1)), (T_TUG - .3, (.7, -.7)), (T_TO9 + .1, (-.8, 0))], ti=[(0, 8), (T_NOC + .5, -7), (T_TUG, 7), (T_TO9 + .1, -7)], be=[(0, 20), (T_TUG - .3, 56), (T_TO9, 20)]), legs=lg if k > .05 else None, media=None and [-.02, -20, 1] if t < T_TUG - .3 else None, zBias=.02 if visto(t, T_TUG + .10, T_TO9 + .14) else None)
    # la policía del otro país
    if t > T_POL:
        x = X10(t); w = hop(((t - T_ARR) / .62) % 1) if arr else 0; K = [(T_POL, 97.3, -.20), (T_DET - .12, 98.96, -.20), (T_ARR, 98.94, -.20)]; f, d, v, vx = camino(t, K); f = [f[0] + (x if arr else 0), f[1]]; lg, wa, b, k = anda("pz", d, v, vx, 185, 130)
        if arr: lg = dict(hip=[0, round(40 + 60 * w, 1)], L=[round(-90 - 60 * w, 1), 0], R=[round(80 - 50 * w, 1), round(-50 * w, 1)], rotL=0, rotR=0, kneeOut=.4)
        L, R = bra(wa, .22, .92, .18)
        pj(s, "pz", "pz", f, dict(c=[(0, "k_rabia"), (T_DET - .12, "k_esfuerzo"), (T_DET + .16, "k_orgullo"), (tw(9, "llevar") - .1, "k_rabia")], L=[(0, L), (T_DET - .3, (-.36, 1.12)), (T_DET + .15, (-.26, .90)), (T_ARR - .1, (.24, .98)), (T_ARR, (.34, .88))], R=[(0, R), (T_DET - .3, (.26, 1.16)), (T_DET - .05, (.46, 1.02)), (T_DET + .3, (.42, 1.02)), (T_ARR, (.46, 1.0))], le=[(0, 10), (T_DET - .3, -7), (T_DET - .05, 12), (T_DET + .2, 0), (T_ARR, -15 + 7 * w)], lk=[(0, (.8, 0)), (T_DET + .2, (.6, .2)), (T_ARR, (-.7, 0)), (T_ARR + .7, (.7, .1))], ti=[(0, 5), (T_DET - .3, -8), (T_DET, 8), (T_ARR, -6)], be=[(0, 24), (T_DET - .3, -20), (T_DET, 40), (T_ARR, -40)], imp=[(T_DET, -.08), (T_ARR + .3, -.06)], b=[(T_DET + .3, T_ARR)]), legs=lg, oL=dict(k="esposas102", s=1.1) if t < T_DET else None)
    vuelan(s, T_SIE, [100, .05, .1], [0, 1.8, .7], 8, 61, .6); polvo(s, T_SIE, [100, 0, .1], .6, 7, 62); sacude(s, T_SIE, 9, 18); polvo(s, T_ENC + .24, [100, 0, .1], .5, 6, 63); sacude(s, T_ENC + .24, 6, 14, .35); vuelan(s, T_TO9, [101.05, .05, .1], [0, 2.2, .6], 9, 64, .7); polvo(s, T_TO9, [101.05, 0, .1], .5, 6, 65); sacude(s, T_TO9, 6, 12, .35); sacude(s, T_DET, 6, 8, .3)
    if arr:
        for j in range(4): polvo(s, T_ARR + .25 + j * .62, [100.1 - 1.05 * (j + .6), 0, .2], .4, 5, 66 + j, .45)
# ================= 10 · ¿PARA QUÉ? =================
H10 = [(T_V10 + .3, 208.2, 2.16), (T_PQ - .14, 210.15, 2.06), (T_PQ + .1, 210.16, 2.06), (T_LAP + .15, 210.2, 2.06), (T_LAP + 1.1, 212.4, 2.16)]
def respiro(t, s):
    if not visto(t, T_V10 + .3, T_LAP + 1.0): return
    foot, d, v, vx = camino(t, H10); lg, w, b, k = anda("hm", d, v, .01, 150, 120); g = T_PQ - .10; g2 = T_LAP + .30; nu = t < g or t > g2; _, q = al_hombro(foot, atras=.06 - .30 * (1 - ss(T_PQ - .12, T_PQ + .02, t)), sube=1.40 + .025 * math.sin(foot[0] * 9)); gi = max(hop((t - g + .10) / .20), hop((t - g2 + .10) / .20)); hR = anca(q(2.0), 0); L, _r = bra(w, .24, .80, .14)
    c = pj(s, "hm", "hm10", foot, dict(c=[(0, "k_pillo"), (g, "k_sospecha"), (T_PQ + .22, "k_pillo"), (T_PQ + .72, "k_guinio"), (T_PQ + 1.05, "k_pillo")], L=[(0, L), (g, (-.40, .74)), (T_PQ + .30, (-.44, 1.02)), (T_PQ + .72, (-.34, .72)), (g2, L)], R=hR, le=[(0, 3), (g, -4), (T_PQ + .22, 5), (T_PQ + .72, 1)], lk=[(0, (.3, 0)), (g, (-.5, .1)), (T_PQ + .1, (-.25, .1)), (T_PQ + .72, (-.1, 0))], ti=[(0, 0), (g, 8), (T_PQ + .26, -8), (T_PQ + .74, 6)], be=[(0, 10), (g, 0), (T_PQ + .22, 34), (T_PQ + .74, 10)], imp=[(g, -.05), (T_PQ + .72, .04)]), legs=lg if k > .05 else None, zBias=-1.2 if nu else .5 if t < T_PQ + .06 else 0, nuca=1 if nu else None, sx=round(1 - .52 * gi, 3) if gi > .02 else None); c["libre"] = [[foot[0], .18, foot[1], .62]] if nu else [q(2.0) + [.13]]      # de espaldas, el poste entero va delante (sin agujero en la mano)
# ================= 12, 13 y 14 · EL HERMANO =================
def hermano(t, s):
    if visto(t, T_V13 + .30, T_SW2):
        f0, f1, f2 = [302.55, -5.02], [302.62, -4.85], [303.42, -4.0]; pie_ = T_OTR - .10; f = kl(t, [(T_OJO + .42, f0), (pie_ - .15, f0), (pie_ + .16, f1), (T_V14 + .1, f1), (T_V14 + .55, f2), (T_SW2, f2)]); sal = .30 * hop((t - pie_ + .10) / .34); S_ = sent("br", .62); q = 1 - ss(pie_ - .10, pie_ + .06, t); toque = T_CEL + .26; lev = hop((t - toque) / .34) * 120 + 60 * hop((t - toque - .30) / .22); ro = hop((t % 1.3) / 1.0)
        lg = dict(S_, hip=[0, round(S_["hip"][1] * q, 1)], L=[round(S_["L"][0], 1), round(-lev, 1)], R=[S_["R"][0], round(-lev * .8, 1)]) if q > 0 else None
        if visto(t, T_V14 + .1, T_V14 + .56): _, d, v, vx = camino(t, [(T_V14 + .1, *f1), (T_V14 + .55, *f2)]); lg, w, b, k = anda("br", d, v, vx, 170, 120)
        tn = T_NAD; pr_ = T_V14 + .62
        pj(s, "br", "br", f, dict(c=[(0, "k_alivio"), (T_OJO - .16, "k_guinio"), (T_OJO + .34, "k_sospecha"), (T_OJO + .66, "k_ido"), (pie_ - .02, "k_susto"), (T_V14 + .05, "k_mareo"), (pr_ - .10, "k_sospecha"), (tn - .16, "k_pillo"), (tn + .42, "k_carcajada")],
            L=[(0, (-.22, .66)), (T_OJO, (-.12, 1.40)), (T_OJO + .34, (-.36, .72)), (pie_, (-.44, 1.32)), (T_V14 + .05, (-.38, .84)), (pr_, (-.24, .82)), (tn, (-.20, .76)), (tn + .42, (-.44, 1.30))], R=[(0, (.22, .66)), (T_OJO + .34, (.36, .72)), (T_OJO + .66, (.44, .98)), (pie_, (.46, 1.36)), (T_V14 + .05, (.38, .84)), (pr_, (.52, .92)), (pr_ + .34, (.18, 1.18)), (tn, (.46, 1.14)), (tn + .42, (.46, 1.36))],
            le=[(0, 5 + 3 * ro), (T_OJO, -4), (T_OJO + .34, 7), (pie_, -8), (T_V14 + .1, 6), (pr_, 8), (tn - .1, -5), (tn + .42, -8)], lk=[(0, (-.1, -.4)), (T_OJO, (-.1, 0)), (T_OJO + .34, (.6, -.7)), (T_OJO + .66, (.8, -.6)), (pie_, (.8, -.4)), (T_V14 + .1, (-.8, 0)), (pr_, (.8, -.7)), (pr_ + .32, (-.7, -.2)), (tn - .1, (-.1, 0)), (tn + .42, (0, .3))],
            ti=[(0, 15 + 4 * ro), (T_OJO, -8), (T_OJO + .34, 7), (pie_, -5), (T_V14 + .1, 6), (pr_, 9), (tn - .1, -9), (tn + .42, 7)], be=[(0, 34), (T_OJO, 0), (T_OJO + .34, 30), (pie_, -34), (pr_, 30), (tn - .1, -44), (tn + .42, -20)], imp=[(toque, .07), (pie_ + .20, -.12), (tn, .05)], b=[(T_OTR + .05, tw(11, "país", 0, True))]), legs=lg, air=sal, dentro=1, pared=[120, -10, 1.10, .34], gobo=gob(f, [(-.60, -.30), (-.22, .08), (.16, .46), (.54, .84)], .34, -.62, .0, 2.2, "reja"))
        polvo(s, pie_ + .24, [302.65, .06, -4.7], .4, 5, 71, .4, "#e8d8a0"); sacude(s, pie_ + .22, 6, 12, .3); sacude(s, T_GAL + .02, 4, 6, .25)
# ================= 15 · LA PUERTA GRANDE =================
def puerta(t, s):
    if not visto(t, T_SW2, T_SU2): return
    en = T_CIN + .42; ha = T_V13H + .30; vio = T_V13H + 1.05; ab = T_ABH; bz = golpe(t, ab, 5, 16); me = math.sin((t - ab) * 7) * (t > ab)
    f, d, v, vx = camino(t, [(T_ABR + .10, 303.4, -14.30), (T_ABR + .95, 299.55, -14.15), (T_V13H - .05, 299.55, -14.15), (T_V13H + .75, 297.35, -13.90), (ab - .26, 297.36, -13.92), (ab, 297.12, -14.22), (T_SU2, 297.12, -14.22)]); f = [f[0], round(f[1] + .05 * bz * (t >= ab) + .035 * me, 4)]; lg, w, b, k = anda("br", d * .8, v, .01 if t < ab - .3 else -v, 120, 150); L, R = bra(w, .20, .86, .10)
    c = pj(s, "br", "br15", f, dict(c=[(0, "k_sospecha"), (T_ABR + .5, "k_sorpresa"), (T_ABR + .95, "k_ido"), (T_PDN + .1, "k_sospecha"), (T_PDN + .62, "k_pillo"), (T_CIN + .1, "k_sorpresa"), (en + .05, "k_contento"), (en + .45, "k_carcajada"), (T_V13H - .05, "k_contento"), (T_V13H + .55, "k_duda"), (vio, "k_sorpresa"), (vio + .55, "k_pucheros"), (ab - .04, "k_susto"), (ab + .18, "k_llanto")], L=[(0, L), (T_ABR + .95, (-.20, .76)), (T_PDN + .3, (-.24, .84)), (en - .16, (.34, 1.02)), (en + .2, (-.40, 1.62)), (T_V13H - .05, L), (vio, (-.40, 1.24)), (vio + .55, (-.24, .92)), (ab - .3, (-.52, 1.30)), (ab, (-.72, 1.10 + .05 * abs(me)))], R=[(0, R), (T_ABR + .5, (.12, 1.52)), (T_ABR + .95, (.26, .76)), (T_PDN + .6, (.16, 1.14)), (en - .16, (.44, 1.0)), (en + .2, (.44, 1.66)), (T_V13H - .05, R), (vio, (.40, 1.10)), (vio + .55, (.12, 1.02)), (ab - .3, (.30, 1.34)), (ab, (-.10, .86))],
        le=[(0, 0), (T_ABR + .5, -5), (T_PDN + .3, 4), (T_CIN, -3), (en - .1, 7), (en + .2, -6), (T_V13H, 3), (vio, 6), (vio + .5, 0), (ab, -7 - 2 * me)], lk=[(0, (0, .1)), (T_ABR + .5, (-.7, .2)), (T_ABR + .9, (.8, .1)), (T_PDN + .1, (-.8, -.2)), (T_PDN + .6, (0, 0)), (T_CIN, (-.7, -.5)), (en + .2, (0, .6)), (T_V13H, (.2, 0)), (T_V13H + .55, (.5, .2)), (vio - .08, (-.8, .1)), (ab + .1, (-.3, .2))], ti=[(0, 0), (T_ABR + .5, 7), (T_PDN + .1, -7), (T_PDN + .6, 7), (T_CIN, -7), (en + .2, 6), (T_V13H + .55, -6), (vio, 8), (vio + .5, -6), (ab, -8 + 3 * me)], be=[(0, 0), (T_PDN + .6, -30), (en - .1, 30), (en + .2, -34), (T_V13H, 0), (vio, 40), (ab, -20)], imp=[(T_PDN + .1, .04), (en + .15, .09), (vio, .10), (ab, -.12)]), legs=lg if k > .05 else None, gobo=gob(f, [(-1, .1)], .45 * (1 - ss(T_ABR + .5, T_ABR + 1.0, t)), .4))
    if t > T_V13H - .3:      # 13: lo espera apoyado en el poste; se abrazan
        fh, d, v, vx = camino(t, [(T_V13H - .3, 296.75, -15.16), (ab - .30, 296.75, -15.16), (ab, 297.02, -14.92), (T_SU2, 297.02, -14.92)]); fh = [fh[0], round(fh[1] - .05 * bz * (t >= ab) + .035 * me, 4)]; lg, w, b, k = anda("hm", d, v, v, 130, 100); po = T_V13H + .95; gol = abs(math.sin((t - ab) * 9)) * (t > ab + .3)
        ch = pj(s, "hm", "hm13", fh, dict(c=[(0, "k_chulo"), (ha + .25, "k_pillo"), (po, "k_guinio"), (vio + .35, "k_contento"), (ab - .04, "k_susto"), (ab + .18, "k_contento")], L=[(0, anca([PC[0] - .14, 1.50, PC[2] + .03], 0)), (ab - .32, (-.10, 1.30)), (ab, (.46, .84))], R=[(0, (.22, .78)), (ha + .20, (.30, 1.62)), (ha + .55, (.24, .80)), (vio, (.46, 1.50 + .10 * math.sin(t * 17))), (vio + .55, (.40, .90)), (ab - .32, (.56, 1.34)), (ab, (.72, 1.06 + .14 * gol))],
            le=[(0, -9), (vio + .3, -4), (ab - .3, 6), (ab, 7 + 2 * me)], lk=[(0, (-.2, .1)), (ha + .2, (-.1, 0)), (vio - .2, (.8, 0)), (ab + .1, (.4, .2))], ti=[(0, 5), (ha + .2, -8), (vio - .2, 5), (ab, 8 + 3 * me)], be=[(0, -10), (ha + .2, 10), (ab, 20)], imp=[(ha + .2, .04), (vio, .05), (ab, -.12)]), legs=lg if k > .05 else dict(hip=[0, 8], L=[0, 0], R=[-70, -30], rotL=0, rotR=30, kneeOut=.3) if t < ab - .3 else None)
        if t < ab - .32: ch["libre"] = [[PC[0] - .14, 1.50, PC[2] + .03, .13]]
        sacude(s, ab, 6, 10, .35); polvo(s, ab, [297.1, 0, -14.5], .4, 5, 92, .4, "#d8d4e4", .5)
    ido = t > T_V13H + 1.25
    # aquí la cámara mira hacia +x: su derecha es +z
    if ido: return
    rv = 1 - math.exp(-max(0, t - T_PDN) * 7); re = hop((t - T_PDN) / .8); f, d, v, _x = camino(t, [(T_V13H + .10, 298.80, -15.04), (T_V13H + .55, 300.3, -14.7), (T_V13H + 1.2, 301.4, -11.8)]); lga, _w, _b, ka = anda('al', d, v, v, 130, 110)
    pj(s, "al", "al", f, dict(c=[(0, "k_preocupado"), (T_ABR + .4, "k_miedo"), (T_PDN - .05, "k_pucheros"), (T_PDN + .7, "k_llanto"), (T_CIN - .05, "k_contento"), (en + .1, "k_alivio")], L=[(0, (-.24, .86)), (T_ABR + .3, (-.26, 1.56)), (T_PDN, (-.12, .92)), (T_CIN, (-.30, .90)), (en + .1, (-.36, 1.3))], R=[(0, (.28, .90)), (T_PDN, (.22, .82)), (T_CIN - .02, (.40, 1.06)), (en, (.44, 1.10)), (en + .3, (.38, .90))], le=[(0, 0), (T_ABR + .3, -4), (T_PDN, 24), (T_PDN + .52, 6), (T_CIN - .05, 14), (en + .2, -4)], lk=[(0, (.6, 0)), (T_PDN, (.2, -.9)), (T_PDN + .55, (.7, .4)), (T_CIN, (.8, 0)), (en + .2, (.2, .9))], ti=[(0, 5), (T_PDN, 9), (T_PDN + .55, -6), (T_CIN, 6), (en + .2, -6)], be=[(0, 20), (T_PDN, 120), (T_PDN + .52, 30), (T_CIN, 80), (en + .2, 0)], imp=[(T_PDN + .1, -.05), (T_CIN, .05)]), sinhat=1 if t > T_ABR + .32 else None, legs=lga if ka > .05 else None, oR=dict(k="cojin102", s=1.25 if t < en else 1.25) if T_PDN + .35 < t < en + .24 else None)
    ba = math.sin(t * 8.5); f, d, v, _x = camino(t, [(T_V13H - .30, 299.10, -13.02), (T_V13H + .7, 299.6, -9.8)]); lgf, _w, _b, kf = anda('gf', d, v, v, 170, 140); stp = t > T_CIN + .1
    pj(s, "gf", "gf15", f, dict(c=[(0, "k_sorpresa"), (T_ABR + .55, "k_contento"), (T_PDN + .4, "k_guinio"), (T_PDN + 1.0, "k_pillo"), (T_CIN + .2, "k_sorpresa"), (en + .15, "k_contento")], L=[(0, (.10 + .10 * ba, 1.0)), (T_CIN + .15, (-.22, 1.40)), (en + .1, (-.36, 1.5))], R=[(0, (.16 + .12 * ba, .74)), (T_CIN + .15, (.18, .82)), (en + .1, (.16, .84))], le=[(0, -5 + 3 * ba), (T_CIN + .15, -6), (en + .1, 3)], lk=[(0, (-.6, -.5)), (T_ABR + .5, (-.8, .2)), (T_PDN + .4, (-.1, 0)), (T_CIN + .1, (-.8, 0)), (en + .15, (-.6, .8))], ti=[(0, -5), (T_PDN + .4, 8), (T_CIN + .15, -7), (en + .15, 6)], be=[(0, -20), (T_CIN + .15, 0)]), oL=dict(k="escoba102", s=.95, r=round(8 * ba, 1) if not stp else 0, y=60) if not stp else None, oR=dict(k="escoba102", s=.9, r=6) if stp else None, legs=lgf if kf > .05 else None)
    if not stp:
        for j in range(3): polvo(s, T_ABR + .5 + .37 * j, [298.4, 0, -13.2], .3, 4, 80 + j, .4, "#c8c4d8", .4)
    if t > en + .24:      # el cinturón sale volando y la cámara lo sigue hasta el cielo
        u = t - en - .24; P = [299.3 - 1.2 * u, 1.9 + 8.5 * u - 3.0 * u * u, -14.10]; s.ch.append(dict(who="gf", svgx=dict(k="obj", o=dict(k="cojin102", s=1.0, r=round(u * 420, 1))), id="vuela", foot=r3(P), H=1.4, pivot=[0, 0], noCast=1, zBias=.5))
    sacude(s, T_ABR + .5, 9, 12); polvo(s, T_ABR + .1, [300.2, 0, -14.3], 1.0, 8, 85, .7, "#d8d4e4", .5)
# ================= 14 · SACÓ LA CÁRCEL DEL PAÍS =================
def prado(t, s):      # los dos, pequeños, delante de la cárcel; el hombre la señala y chocan las manos (a esta distancia no hay con qué comparar su tamaño: ×1,4 como en el boceto)
    if not visto(t, T_SU2, T_V15 + .30): return
    a = tw(14, "sacó"); p = tw(14, "del"); sa = lambda k: abs(math.sin((t - p) * 8 + k)) * (t > p)
    pj(s, "hm", "hm14", [303.8, 42.7], dict(c=[(0, "k_contento"), (p, "k_carcajada")], L=[(0, (-.36, .84)), (a, (-.42, 1.40)), (p, (-.42, 1.5 + .2 * sa(0)))], R=[(0, (.40, .90)), (a - .06, (.60, 1.56)), (a + .3, (.72, 1.20)), (p, (.50, 1.56))], le=[(0, 0), (a, 8), (p, -5)], lk=[(0, (.5, 0)), (a, (.8, .3)), (p, (.4, .2))], ti=[(0, 5), (a, -7), (p, 7)], imp=[(a, .06), (p, .09)]), air=.42 * sa(0), H=round(MD["hm"][0] * 1.4, 3))
    pj(s, "br", "br14", [305.0, 42.6], dict(c=[(0, "k_contento"), (a + .3, "k_sorpresa"), (p, "k_carcajada")], L=[(0, (-.30, .80)), (a + .3, (-.40, 1.3)), (p, (-.46, 1.52))], R=[(0, (.36, .84)), (a + .3, (.44, 1.45)), (p, (.44, 1.5 + .2 * sa(.6)))], le=[(0, 0), (a + .3, -6), (p, 5)], lk=[(0, (-.5, 0)), (a + .2, (-.2, .6)), (p, (-.4, .2))], ti=[(0, -5), (a + .3, 7), (p, -7)], imp=[(a + .3, .07), (p, .09)]), air=.42 * sa(.6), H=round(MD["br"][0] * 1.4, 3))
# ================= 15 · NI UN PLATO =================
def hogar(t, s):
    if not visto(t, T_SW3, T_V18 + .55): return
    so = T_SW3 - .2; HS = [(T_SW3, -59.72, -3.30), (T_V18 + .02, -59.72, -3.30), (T_V18 + .6, -58.9, -2.2)]; f, d, v, vx = camino(t, HS); lg, w, b, k = anda("hm", d, v, vx, 210, 170); L, R = bra(w, .22, .92, .16)
    tH, tN, tF = tw(15, "hermano"), tw(15, "no"), tw(15, "fregado"); fr = math.sin((t - so) * 15); fri = visto(t, so, T_PLT); tem = math.sin(t * 90) * visto(t, T_PLO + .10, T_V18A + .3); ne = t > T_LUZ
    pj(s, "hm", "hm17", f, dict(c=[(0, "k_aburrido"), (T_SW3 + .55, "k_deadpan"), (tH - .06, "k_sospecha"), (tF, "k_rabia"), (T_PLT + .12, "k_susto"), (T_PLO + .08, "k_hierve"), (T_V18A + .55, "k_deadpan"), (T_LUZ + .02, "k_sospecha"), (T_DEC, "k_maldad"), (T_V18 - .06, "k_pillo"), (T_V18 + .1, "k_guinio")],
        L=[(0, (-.26, 1.12)), (T_PLT + .1, (-.36, 1.34)), (T_PLO, (-.28, 1.10)), (T_LUZ + .1, (-.16, 1.02)), (T_DEC + .1, (-.40, 1.12)), (T_V18 + .05, L)], R=[(0, (-.06 + .10 * fr, 1.12 + .05 * math.cos((t - so) * 15))), (T_PLT + .1, (.36, 1.36)), (T_PLO, (.28, 1.02)), (T_LUZ + .1, (.22, .92)), (T_DEC + .1, (.20, .80)), (T_V18 + .05, R)],
        le=[(0, -4), (tF, 3), (T_PLT + .1, 7), (T_PLO, -6), (T_LUZ, 0), (T_DEC + .1, 4), (T_V18, 9)], lk=[(0, (-.2, -.6)), (tH - .1, (-.9, 0)), (tN, (-.2, -.2)), (tF, (-.9, 0)), (T_PLT + .1, (-.5, .9)), (T_PLO, (.2, .8)), (T_PLO + .2, (-.9, .1)), (T_V18A + .5, (-.1, 0)), (T_LUZ + .12, (-.3, .1)), (T_DEC, (.7, 0)), (T_DEC + .3, (0, 0)), (T_V18, (.8, 0))],
        ti=[(0, 4), (tH - .08, -7), (tN, 5), (tF, -6), (T_PLT + .1, 7), (T_PLO, -5 + tem * .5), (T_LUZ, 0), (T_DEC + .1, -7)], be=[(0, -20), (tH - .08, -50), (T_PLT, 0), (T_PLO, -40 + tem), (T_LUZ, 0), (T_DEC, 10)], imp=[(tH - .06, .04), (T_PLO, .09), (T_DEC + .1, .04)]), legs=lg if k > .05 else None, dentro=1, oL=dict(k="plato102", s=1.2), oR=dict(k="estropajo102", s=.95), media=None and [round(kl(t, [(T_LUZ, .10), (T_DEC, .0), (T_V18, -.06)]), 3), -14, 1] if visto(t, T_LUZ - .02, T_V18 + .02) else None, pared=[60, -6, 1.05, .30] if not ne else None, gobo=gob(f, [(-.5, -.04), (.06, .5)], .42 * (1 - ss(T_LUZ - .1, T_LUZ, t)), .55, .3, 2.2))
    jb = T_SW3 + .36; f, d, v, vx = camino(t, [(T_SW3, -60.75, -3.05), (jb, -61.05, -2.95), (jb + .24, -61.50, -2.72), (T_V18 + .6, -61.50, -2.72)]); lg, w, b, k = anda("br", d, v, vx, 210, 170); st_ = t > jb + .02; pf = 40 * math.sin(t * 6.2); ri = abs(math.sin(t * 13)) * (visto(t, jb + .25, tH) or t > T_PLO); vb_ = .55 * hop((t - jb) / .24)
    if st_: q = ss(jb, jb + .22, t); lg = dict(hip=[0, round(250 * q - 20 * ri + 60 * golpe(t, jb + .24, 7, 16), 1)], L=[-10, round((-330 + pf) * q, 1)], R=[70, round((-360 - pf) * q, 1)], rotL=-20, rotR=20, kneeOut=.5)
    c = pj(s, "br", "br16", f, dict(c=[(0, "k_contento"), (jb + .2, "k_carcajada"), (tH, "k_orgullo"), (tN + .1, "k_pillo"), (T_PLT - .05, "k_burla"), (T_PLO + .1, "k_carcajada")], L=[(0, (-.44, 1.40)), (jb + .15, (-.36, 1.34)), (tH, (-.30, 1.30)), (tN, (-.36, 1.12)), (T_PLT + .3, (-.34, 1.30))], R=[(0, (.44, 1.42)), (jb + .15, (.36, 1.34)), (tH, (.30, 1.30)), (T_PLT - .30, (-.34, .98)), (T_PLT - .02, (.62, 1.36)), (T_PLT + .4, (.34, 1.30))],
        le=[(0, -10), (jb + .1, -4 + 3 * ri), (tH, 3), (T_PLT - .3, -11), (T_PLT - .02, 9), (T_PLT + .4, -4 + 3 * ri)], lk=[(0, (-.3, .3)), (jb + .2, (.2, .2)), (tH, (0, .2)), (tN, (.8, 0)), (T_PLT + .2, (.9, .6)), (T_PLO + .1, (.4, .2))], ti=[(0, 0), (jb + .2, -7 + 5 * ri), (tH, -4), (tN, 7), (T_PLT, -7), (T_PLO + .1, 6 + 5 * ri)], be=[(0, -24), (jb + .1, 0), (T_PLT - .3, -40), (T_PLT, 40), (T_PLT + .4, 0)], imp=[(jb + .24, -.13)]), legs=lg, air=vb_ if t < jb + .24 else 0, dentro=1, gobo=gob(f, [(-.52, -.06), (.04, .5)], .38 * (1 - ss(T_LUZ - .1, T_LUZ, t)), .5, .3, 2.2), oR=dict(k="plato102", s=1.1) if visto(t, T_PLT - .11, T_VUE) else None)
    if st_: c["libre"] = [[-61.50, .8, -1.75, .32]]
    if visto(t, T_VUE, T_PLO): u = lin(T_VUE, T_PLO, t); s.ch.append(dict(who='br', svgx=dict(k='obj', o=dict(k='plato102', s=1.1, r=round(u * 540, 1))), id='vuelapl', foot=r3([mix(-60.86, -59.18, u), kl(u, [(0, 1.62), (.62, 2.42), (1, 3.30)]), mix(-2.5, -4.30, u)]), H=1.4, pivot=[0, 0], noCast=1, dentro=1, zBias=.3))      # el mismo plato de la mano, girando
    if t >= T_PLO: s.ob.append(dict(k="plato", p=r3([-59.18 + .04 * golpe(t, T_PLO, 5, 22), 3.42 + .10 * abs(golpe(t, T_PLO, 7, 18)), -4.42]), s=1.35, r=[round(.22 * golpe(t, T_PLO, 3, 24), 3), 0, round(.18 * golpe(t, T_PLO + .03, 3, 21), 3)]))
    if fri or t > so:
        for j in range(4): u = (t * .8 + j * .27) % 1; s.ob.append(dict(k="polvo", p=r3([-58.95 + .3 * math.sin(j * 2 + t * 2), 1.35 + .5 * u, -3.75]), s=round(.10 + .05 * j, 2), o=round(.75 * (1 - u) * (1 - ss(T_LUZ - .1, T_LUZ, t)), 2), c="#ffffff"))
    sacude(s, jb + .24, 5, 12, .3); polvo(s, jb + .24, [-61.4, .75, -2.5], .4, 5, 90, .4, "#ffd8d0"); sacude(s, T_PLO, 4, 8, .25)
    if t > T_LUZ - .05:      # momento especial 2: media cara a oscuras cuando decide volver a salir
        q = ss(T_LUZ - .03, T_LUZ + .03, t) * (1 - ss(T_V18 + .05, T_V18 + .35, t)); x, y, _, _ = pr(CAM, [f[0], 1.72, f[1]]); s.fx.append(dict(t="mitad", x=round(x + kl(t, [(T_LUZ, 30), (T_DEC, 14), (T_V18, -26)]), 1), y=round(y, 1), ang=-14, a=round(.80 * q, 3)))
# ================= 18 · HACIA EL OTRO LADO =================
H18 = [(T_V18 + .45, -2.2, .35), (T_AGA - .12, -.46, .02), (T_AGA + .1, -.50, .0), (T_TI1, -.50, -.05), (T_TI1 + .18, -.56, -.05), (T_TI2, -.50, -.08), (T_TI2 + .18, -.58, -.08), (T_POP, -.56, -.10), (TOT, -.52, -.16)]
def final(t, s):
    if t < T_V18 + .35: return
    foot, d, v, vx = camino(t, H18); u = t - TOT; vu = t > T_POP; y = 0; P = poste(t); lg, w, b, k = anda("hm", d, v, vx, 190, 140); L, R = bra(w); ti = T_AGA - .05; p1 = visto(t, T_TI1, T_TI1 + .42) or visto(t, T_TI2, T_POP); w1 = math.sin(t * 70) * p1
    if t > ti: e_ = max(eo((t - T_TI1) / .15) * (1 - ss(T_TI1 + .25, T_TI1 + .5, t)), eo((t - T_TI2) / .15)); lg = dict(hip=[round(-60 * e_, 1), round(40 + 70 * e_ + 3 * w1, 1)], L=[round(-90 - 160 * e_, 1), 0], R=[round(110 + 80 * e_, 1), 0], rotL=0, rotR=0, kneeOut=.35)
    if vu: y = max(0, salto_y(u)); lg_ = kl(t, [(T_POP, [-250, 0, 190, 0, 0, 0, 0, .35]), (TOT, [-150, -60, 190, -230, -30, 30, 0, .8])]); lg = dict(hip=[0, lg_[6]], L=lg_[:2], R=lg_[2:4], rotL=lg_[4], rotR=lg_[5], kneeOut=lg_[7])
    g1 = kl(t, [(T_AGA, 1.62), (T_POP, 1.50), (TOT, 1.00)]); g2 = kl(t, [(T_AGA, 2.02), (T_POP, 1.92), (TOT, 1.46)]); hL, hR = [(0, L), (ti, anca(en_poste(*P, g1), 0))] if P else L, [(0, R), (ti - .06, anca(en_poste(*P, g2), 0))] if P else R; f0 = 1 - ss(0, .7, abs(u))
    c = pj(s, "hm", "hmF", foot, dict(c=[(0, "k_pillo"), (T_AGA - .1, "k_sospecha"), (T_AGA + .22, "k_guinio"), (T_TI1 - .06, "k_esfuerzo")], L=hL, R=hR, le=[(0, 9), (ti, 4), (T_TI1 - .12, 6), (T_TI1, -15 + w1), (T_TI1 + .36, -6), (T_TI2, -18 + w1), (T_POP + .02, -12)], lk=[(0, (.8, 0)), (T_AGA - .1, (.9, 0)), (T_AGA + .2, (0, 0)), (T_TI1 - .06, (-.6, .2)), (T_POP, (.3, .3))], ti=[(0, -5), (T_AGA, 8), (T_AGA + .25, -8), (T_TI1, 6), (T_TI2, -6), (T_POP, -4)], be=[(0, 26), (T_AGA, 10), (T_TI1, -40), (T_TI1 + .4, -10), (T_TI2, -46), (T_POP, -10)], imp=[(T_TI1, -.05), (T_TI2, -.06), (T_POP, .02)]), legs=lg, air=y, zBias=0, contra=round(.68 * f0, 3))
    c["libre"] = [x["q"] + [.13] for x in (st(t, hL), st(t, hR)) if isinstance(x, dict)]
    dormilon(t, s, T_V18 + .3, 999); terrones(t, s)
    for a, n in ((T_TI1, 5), (T_TI2, 8)): vuelan(s, a, [.02, .05, .1], [-.3, 2.0, .7], n, 95 + n, .75); polvo(s, a, [0, 0, .1], .5, 5, 97); sacude(s, a, 5, 10, .3)
# ================= CÁMARA =================
F0C = V8([.24, .10, 4.55], [.28, 2.16, 0], 65, 5); F0V = V8([.02, .01, -.10], [.02, -.10, 0], -1, -1.0)
f0c = lambda t: [a + b * t for a, b in zip(F0C, F0V)]      # deriva del fotograma 0: la misma antes de acabar que después de empezar
C2 = V8([.10, 1.0, 4.3], [.55, 1.25, 0], 50, -3); C2B = V8([-.72, 1.32, 1.75], [1.22, 1.16, -.95], 50, 2); C3 = V8([7.70, 1.05, 6.9], [7.56, 1.16, 0], 48.5, 3)
C4 = V8([31.415, 1.338, .75], [28.98, 1.42, -3.35], 48.6, -4); C5 = V8([32.888, 1.468, 3.76], [31.70, 1.60, -2.4], 52.4, 3); C6 = V8([33.0, 1.42, 2.25], [31.66, 1.42, -1.3], 53, -3); C7 = V8([46.08, 1.93, 1.45], [44.92, 1.46, -2.1], 54, 4); C7M = V8([45.10, 1.85, .10], [44.62, 1.02, -1.55], 52, 3)
C8 = V8([60.15, .98, 4.3], [60.72, 1.14, -1.5], 52.8, 4); C9 = V8([99.75, .52, 4.1], [99.86, 1.32, 0], 51.8, -4); C10 = V8([99.98, .80, 4.9], [99.86, 1.34, 0], 52.8, 3); C10N = V8([206.2, 1.18, 1.95], [210.0, 1.42, 1.66], 50, 2); C11 = V8([266, 33, 58], [316.3, 6.5, -16], 57, 0); C13A = V8([291.75, 1.25, -14.30], [299.0, 1.70, -14.86], 50, 2); C13B = V8([292.0, 1.32, -14.44], [299.0, 1.88, -15.0], 47, -2); C14S = V8([293, 18.5, 75], [320.0, 1.0, -14], 55, 0)
C13 = V8([304.935, 1.422, -.25], [302.55, 1.44, -4.75], 47.5, 3); C14 = V8([305.3, 1.30, -.35], [303.45, 1.36, -5.1], 51, -3)
CP0 = V8([304.75, 1.30, -5.55], [305.30, 1.20, -6.74], 50, 0); C15A = V8([298.2, 1.5, -14.25], [301, 1.75, -14.3], 60, 1); C15 = V8([292.908, 1.376, -12.124], [299.9, 2.25, -14.12], 45.6, 3); C15B = V8([293.7, 1.45, -13.2], [299.2, 1.52, -14.02], 44, 1)
CS1 = V8([287.0, 11.0, -8.0], [287.35, 17.4, -8.05], 50, 0); C16A = V8([-60.3, 5.2, 7.4], [-60.3, 11.2, 7.02], 50, 0)      # mirando al cielo; al llegar arriba, el mismo cielo ya es el de la casa
C17 = V8([-58.094, 1.494, 2.58], [-60.76, 1.42, -3.4], 47, 3); C18A = V8([-59.20, 1.62, -1.25], [-59.74, 1.60, -3.30], 46, 2); C18 = V8([.0, .22, 4.95], [-.10, 1.76, 0], 63, 4)
def emp(C, dp, dl_=(0, 0, 0), df=0, dr=0): return [C[0] + dp[0], C[1] + dp[1], C[2] + dp[2], C[3] + dl_[0], C[4] + dl_[1], C[5] + dl_[2], C[6] + df, C[7] + dr]
def hac(C, k, dl_=(0, 0, 0), df=0, dr=0, y=0): l = [C[3 + i] + dl_[i] for i in range(3)]; return [C[i] + (l[i] - C[i]) * k + (y if i == 1 else 0) for i in range(3)] + l + [C[6] + df, C[7] + dr]      # se acerca (k>0) a lo que mira
def planos():
    g2 = V8([.62, .16, 3.7], [.66, 1.34, 0], 58.9, -5); g3 = V8([-.9, .75, 4.4], [.62, 2.15, -5], 55.8, 4); g4 = V8([-30, 62, 54], [5, 0, -52], 58, -6); g5 = V8([.40, .86, 2.75], [.52, .36, 0], 60, 3)
    return [(-9, .1, f0c, {}), (.22, .95, dl(g2, emp(g2, (.16, .05, -.35), (.1, .05, 0)), .5, T_TOC), {}), (T_TOC - .22, .52, dl(g3, emp(g3, (-.05, .15, -.35)), T_TOC, T_SKY + .4), {}),
     (T_SKY, .80, dl(g4, emp(g4, (6, -5, -9), (2, 0, -6), -2, 3), T_SKY + .5, T_DIV + .3), dict(log=1)), (T_DIV, .66, dl(g5, emp(g5, (.02, -.10, -.36), (-.12, .0, 0), -2, -1), T_DIV + .5, T_IDA), dict(log=1)),
     (T_IDA - .24, .80, dl(C2, emp(C2, (.04, -.03, -.30), (.10, -.02, 0)), T_IDA + .6, T_VE2), {}), (T_DES + .30, .85, dl(hac(C2B, -.06), hac(C2B, .10, (.02, .03, 0)), T_DES + 1.0, T_PA1), {}), (T_PA1 - .30, .60, dl(hac(C2B, .08, (.10, .10, .1), 0, -5), hac(C2B, .17, (.06, .10, .1), 0, -4), T_PA1 + .2, T_NAR), {}), (T_NAR - .22, .45, dl(hac(C2B, .22, (-.18, .04, -.05), 0, 2), hac(C2B, .10, (-.45, .04, .1), 2, 3), T_NAR + .2, T_V3 + .3), {}),
     (T_V3, 1.0, dl(C3, emp(C3, (-.06, .02, -.35), (-.04, 0, 0)), T_V3 + .8, T_SEL - .3), dict(ctr=([2.2, 1.0, 6.4], [6.0, 1.0, 7.6]))), (T_FOT - .42, .52, dl(V8([6.45, 1.15, 4.15], [6.18, 1.30, 0], 48, -4), V8([6.35, 1.15, 3.85], [6.12, 1.32, 0], 48, -5), T_FOT, T_SEL - .3), {}), (T_SEL - .40, .46, dl(emp(C3, (.40, .10, -3.0), (.52, .10, 0), -4, -2), emp(C3, (.38, .12, -3.3), (.50, .12, 0), -4, -1), T_SEL, T_SEL + .5), {}), (T_SEL + .22, .50, dl(emp(C3, (-.30, -.10, -1.3), (-.32, .0, 0), 0, -1), emp(C3, (-.34, -.1, -1.7), (-.4, .0, 0), 0, -2), T_SEL + .5, T_V4 + .3), {}),
     (T_V4, 1.10, dl(C4, hac(C4, .06), T_V4 + .9, T_PAR), dict(ctr=([11, .50, 6.8], [26, .55, 9.6]))), (T_PAR - .24, .40, dl(hac(C4, .22, (.45, .02, .35), -2, 6), hac(C4, .17, (.42, .02, .3), -1, 6), T_PAR, T_PAR + .5), {}), (T_PAR + .42, .60, dl(hac(C4, .13, (-.10, .04, 0), 1, 1), hac(C4, .20, (-.15, .04, 0), 1, 2), T_PAR + 1, T_V5 + .3), {}),
     (T_V5, .95, dl(C5, hac(C5, .10, (.02, -.02, 0)), T_V5 + .7, T_V6 + .3), {}), (T_V6, .80, dl(C6, hac(C6, .10), T_V6 + .7, T_PIS), {}), (T_PIS - .16, .45, dl(hac(C6, .20, (-.34, .06, 0), -2, 5), hac(C6, .12, (-.22, .04, 0), -2, 5), T_PIS + .2, T_CUE + .2), {}),
     (T_V7, 1.05, dl(C7, hac(C7, .06), T_V7 + .8, T_MIR), dict(ctr=([32.4, 1.6, 11.0], [43.5, 1.7, 8.0]))), (T_MIR - .22, .55, dl(C7M, hac(C7M, .08), T_MIR + .3, T_RIS), {}), (T_RIS - .30, .46, dl(hac(C7, .20, (.12, .02, 0), 0, -8), hac(C7, .29, (.18, .04, 0), 0, -7), T_RIS, T_QUE), {}), (T_QUE - .15, .55, dl(hac(C7, .10, (.05, .04, 0), 0, -2), hac(C7, .20, (.10, .04, 0), 0, -3), T_QUE + .3, T_MAP + .2), {}),
     (T_MAP, .62, dl(V8([45.03, 1.10, -.98], [45.027, .726, -1.089], 50, 0), V8([45.03, 1.02, -1.0], [45.027, .726, -1.089], 50, 0), T_MAP + .5, T_SW + .2), {}),
     (T_SW, 0, dl(V8([60, 38, -1.0], [60, 0, -11.0], 50, 0), V8([60, 32, -1.0], [60, 0, -10.0], 50, 0), T_SW, T_SW + .35), {}), (T_SW + .04, .86, dl(C8, emp(C8, (-.10, .0, -.25), (-.12, 0, 0), 0, -1), T_FOC + .4, T_DA), dict(log=1, g=(.12, 1))), (T_DA - .35, .8, dl(emp(C8, (-.1, -.05, -.5), (-.22, .12, 0), 0, -7), emp(C8, (.30, -.05, -.65), (.12, .12, 0), 0, -7), T_DA + .2, T_TO8), {}), (T_TO8 - .1, .70, dl(emp(C8, (.7, .10, .1), (.5, .14, 0), 1, -4), emp(C8, (1.5, .15, .2), (1.45, .14, 0), 1, -5), T_TO8 + .5, T_V9 + .2), {}),
     (T_V9, 1.0, dl(C9, emp(C9, (.02, -.02, -.12)), T_V9 + .9, T_SIE), dict(ctr=([70, 1.3, 6.4], [90, 1.0, 6.2]))), (T_SIE - .22, .50, dl(emp(C9, (.12, -.20, -.70), (.12, -.20, 0), 0, 2), emp(C9, (.10, -.16, -.68), (.10, -.06, 0), 0, 2), T_SIE + .1, T_ENC + .3), {}), (T_ENC + .16, .70, dl(emp(C9, (-.10, .10, -.55), (-.06, .10, 0), 0, 3), emp(C9, (-.14, .08, -.75), (-.08, .10, 0), 0, 1), T_ENC + .7, T_TUG), {}),
     (T_TUG - .20, .70, dl(emp(C10, (.10, -.10, -.2), (.22, 0, 0), 1, -5), emp(C10, (.05, 0, -.55), (.12, 0, 0), 0, -1), T_TUG + .4, T_EXT), {}), (T_EXT - .02, .55, dl(emp(C10, (.24, .05, -1.2), (.30, .06, 0), 0, 0), emp(C10, (.20, .05, -1.45), (.26, .06, 0), 0, 0), T_EXT + .5, T_SIL), {}), (T_SIL - .16, .50, dl(emp(C10, (.05, -.30, -1.5), (.10, -.46, 0), 0, -2), emp(C10, (.0, -.26, -1.4), (.05, -.38, 0), 0, -2), T_SIL + .2, T_POL), {}), (T_POL - .12, .70, dl(emp(C10, (-.38, .02, -.45), (-.30, .02, 0), 0, 0), emp(C10, (-.75, .02, -.65), (-.66, .02, 0), 1, 1), T_POL + .5, T_ARR), {}), (T_ARR + .02, .80, dl(emp(C10, (-1.5, .02, -.3), (-1.45, .04, 0), 1, 1), emp(C10, (-2.7, .02, -.2), (-2.75, .04, 0), 1, 2), T_ARR + .6, T_FUE), {}),
     (T_V10, .92, dl(C10N, hac(C10N, .06), T_V10 + .8, T_PQ - .1), dict(ctr=([118, 2.0, 7.0], [190, 2.2, 3.2]), fov=10)), (T_PQ - .16, .50, dl(hac(C10N, .14, (0, .06, .16), 0, -5), hac(C10N, .24, (0, .08, .22), 0, -5), T_PQ + .3, T_LAP + .2), {}),
     (T_LAP, 1.30, dl(C11, hac(C11, .05, (0, .5, 0)), T_LAP + 1.1, T_TR1 - .42), dict(ctr=([196, 5, 8], [222, 40, 70]))), (T_TR1 - .55, .50, dl(hac(C11, .13, (0, -1, 0), 0, 3), hac(C11, .17, (0, -1, 0), 0, 3), T_TR1 - .1, T_V13 + .4), {}),
     (T_V13, .72, dl(V8([298.2, 2.12, -4.25], [303.2, 2.02, -4.25], 54, 0), V8([302.4, 1.95, -4.10], [307.4, 1.75, -4.0], 54, 0), T_V13 + .72, T_V13 + 1.02), dict(ctr=([276, 16, 24], [290, 2.6, -4.2]))), (T_V13 + .84, .52, dl(C13, hac(C13, .12), T_V13 + 1.3, T_V14), dict(vu=-1)),
(T_V14, .75, dl(C14, hac(C14, .12), T_V14 + .6, T_NEG), {}), (T_NEG - .06, .56, dl(CP0, emp(CP0, (.06, 0, -.14)), T_NEG + .4, T_SW2), {}),
     (T_SW2, 0, dl(C15A, emp(C15A, (-.25, 0, 0)), T_SW2, T_SW2 + .3), {}), (T_ABR - .04, 1.0, dl(C15, hac(C15, .08), T_ABR + .8, T_CIN), {}), (T_CIN - .20, .62, dl(C15B, hac(C15B, .09), T_CIN + .5, T_V13H), {}),
     (T_V13H, .95, dl(C13A, hac(C13A, .10, (0, 0, .1)), T_V13H + .8, T_ABH - .2), {}), (T_ABH - .22, .55, dl(hac(C13B, .06), hac(C13B, .20, (0, -.05, .1)), T_ABH + .2, T_SU2 - .3), {}), (T_SU2 - .22, .24, lambda t: V8([288.5, 6.0, -14.2], [289.2, 12.6, -14.3], 50, 0), {}),
     (T_SU2, 0, lambda t: V8([288.5, 24.0, 82.0], [289.2, 30.6, 81.9], 50, 0), {}), (T_SU2, .50, dl(emp(C14S, (0, 0, 0), (0, -2.5, 0)), hac(C14S, .34, (-9, -.5, 36)), T_SU2 + .4, T_V15 + .1), {}),
     (T_V15, 1.05, dl(C17, hac(C17, .10), T_V15 + .9, T_PLT), dict(ctr=([170, 60, 60], [-56, 7.5, 24]))), (T_PLT + .02, .50, dl(hac(C17, .20, (1.0, 1.05, 0), 0, -4), hac(C17, .26, (1.05, 1.16, 0), 0, -4), T_PLO, T_V18A + .2), {}),
     (T_V18A, .62, dl(hac(C18A, -.24, (0, .20, 0)), hac(C18A, -.12, (0, .22, 0), 0, -4), T_V18A + .5, T_V18), {}), (T_V18, 1.05, dl(C18, emp(C18, (.02, -.04, -.18), (-.06, .05, 0), 0, 0), T_V18 + .9, T_TI2), dict(ctr=([-59.6, 1.6, 11.5], [-14, .8, 8.6]))), (T_TI2 - .02, TOT - T_TI2 + .02, lambda t: f0c(t - TOT), {})]
_PL = planos(); assert all(a[0] <= b[0] + 1e-6 for a, b in zip(_PL, _PL[1:])), [(round(a[0], 2), round(b[0], 2)) for a, b in zip(_PL, _PL[1:]) if a[0] > b[0]]
def cam_t(t):
    v = camara(t, _PL); u = t if t < TOT / 2 else t - TOT; k = min(1, abs(u) / 1.0); return [v[0] + .016 * N(t * 1.3, 1) * k, v[1] + .012 * N(t * 1.1, 5) * k, v[2]] + [v[3] + .012 * N(t * 1.2, 7) * k, v[4] + .012 * N(t * .9, 9) * k, v[5]] + v[6:]
# ================= UN FOTOGRAMA =================
class S_: pass
def frame(i, t=None):
    global CAM
    t = i / FPS if t is None else t; s = S_(); s.t = t; s.i = i; s.ch, s.fx, s.bg, s.ob, s.ex, s.pos, s.rot, s.sc = [], [], [], [], {}, {}, {}, {}; CAM = cam_t(t); mundo(t, s); terr_ = None
    gancho(t, s); dormilon(t, s, -1, T_DES); amanece(t, s); vaca(t, s); casa(t, s); general(t, s); focos(t, s); guardia(t, s); respiro(t, s); hermano(t, s); puerta(t, s); prado(t, s); hogar(t, s); final(t, s)
    vuelan(s, T_TOC, [1, .05, .1], [0, 2.4, .8], 10, 41, .8); polvo(s, T_TOC, [1, 0, .1], .6, 7, 42); polvo(s, T_CAE, [-.3, 0, .1], .5, 6, 43); sacude(s, T_CAE, 6, 14, .35); sacude(s, T_TOC, 9, 20)
    for j in range(1, 5): vuelan(s, T_TOC + .10 * j, [1 - .3, .05, -3 * j], [0, 2.6, .6], 6, 44 + j, .8)
    for j, a in enumerate((T_PAL, T_PAL + .24)): polvo(s, a, [0, .02, .1], .18, 4, 48 + j, .3)
    vb = [a - b for a, b in zip(cam_t(t + .02), cam_t(t - .02))]; sp = math.hypot(*vb[:3]) / .04; al = max(1.2, CAM[1]); z = max(0, min(.20, (sp / (al + 4) - 2.2) * .018))
    if z > .015 and not visto(t, T_SW - .02, T_SW + .02): 
        if s.ex.get("raya") is not None: s.fx.append(dict(t="zoomb", k=round(z, 3), x=540, y=900))
    if visto(t, T_NEG + .22, T_SW2): s.fx.append(dict(t="negro", a=round(ss(T_NEG + .22, T_SW2 - .06, t), 3)))
    if visto(t, T_SW2, T_SW2 + .20): s.fx.append(dict(t="negro", a=round(1 - ss(T_SW2, T_SW2 + .20, t), 3)))
    c = CAM; ti = t if t < T_V18 + .3 else t - TOT
    o = dict(p=r3(c[:3]), l=r3(c[3:6]), fov=round(c[6], 3), roll=round(c[7], 3), t=round(t, 4), tm=round(ti, 4), chars=s.ch, fx=s.fx, bgfx=s.bg, obj3=[dict(q, p=r3(q["p"]), r=r3(q["r"])) if "r" in q else dict(q, p=r3(q["p"])) for q in s.ob], pos=s.pos, rot=s.rot, sc=s.sc, _cam=list(c)); o.update(s.ex); return o
FUN = 5      # fotogramas de fundido al entrar en el mapa y al bajar del cielo (dentro del mismo dibujo: mapa → campo)
def todos():
    F = [frame(i) for i in range(NF)]; muelles(F)
    for sw, dura in ((T_SW, FUN),):
        a = round(sw * FPS); base = frame(a - 1)
        for j in range(dura):
            f = dict(frame(a - 1), chars=[], fx=[], bgfx=[]); c = dl(base["_cam"], [x + (y - x) for x, y in zip(cam_t(sw - .034 - .034), base["_cam"])], 0, 1)(1); d = [y - x for x, y in zip(cam_t(sw - .068), cam_t(sw - .034))]; v = [y + x * (j + 1) for x, y in zip(d, cam_t(sw - .034))]; f.update(p=r3(v[:3]), l=r3(v[3:6]), fov=round(v[6], 3), roll=round(v[7], 3)); f.pop("_cam"); F[a + j]["fun"] = dict(s=f, a=round(1 - (j + 1) / (dura + 1), 3))
    for f in F: f.pop("_cam", None)
    return F
