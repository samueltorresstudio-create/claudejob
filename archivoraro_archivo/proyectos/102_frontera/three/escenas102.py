# escenas102.py — (lo carga video102.py) qué pasa en cada momento. Todos los tiempos salen de las palabras (tw): con la voz de verdad se recolocan solos.
# ================= MOMENTOS =================
T_CAE = .484; T_TOC = tw(1, "mueve") + .22; T_SKY = tw(1, "frontera") + .20; T_DIV = tw(1, "país") + .20; T_TAC = tw(1, "metro") + .04; T_PAL = T_TAC + .32
T_IDA = ini(2) - .04; T_DES = tw(2, "nadie") - .10; T_TAZ = tw(2, "nota", 0, True) + .04; T_CRA = T_TAZ + .40; T_BUS = tw(2, "mide") - .06; T_HOM = tw(2, "país") - .08
T_V3 = ini(3) - .42; T_FOT = tw(3, "vaca") + .12; T_SEL = tw(3, "pasaporte") + .20
T_V4 = ini(4) - .40; T_RAY = tw(4, "raya"); T_PAR = tw(4, "mitad") + .02
T_URG = tw(5, "cena") + .05; T_COR = tw(5, "país") + .05; T_V5 = tw(5, "y") - .18; T_BAR = tw(5, "baño") + .10
T_V6 = ini(6) - .45; T_MOT = tw(6, "motivo"); T_PIS = tw(6, "¡que"); T_CUE = ult(6) + .02
T_V7 = ini(7) - .36; T_MIR = tw(7, "él"); T_RIS = tw(7, "parte") - .02; T_QUE = tw(7, "¿que"); T_CAM = tw(7, "camina"); T_MAP = T_CAM + .16; T_SW = round((T_MAP + .60) * FPS) / FPS
T_FOC = tw(8, "focos"); T_PER = tw(8, "perros"); T_ALA = tw(8, "alambradas"); T_DA = tw(8, "da"); T_TO8 = tw(8, "cada") - .06; T_M2 = tw(8, "metro") + .02; T_M3 = tw(8, "más") + .02
T_V9 = T_M3 + .14; T_SIE = tw(9, "sienta") + .10; T_ENC = tw(9, "encima"); T_NOC = tw(9, "toda"); T_TUG = ult(9) + .02; T_TO9 = T_TUG + .32
T_AMA = tw(10, "amanece"); T_EXT = tw(10, "extranjero"); T_SIL = tw(10, "silla"); T_POL = tw(10, "y", 1) - .30; T_DET = tw(10, "detienen") + .02; T_ARR = tw(10, "no") - .05; T_FUE = ult(10) + .22
T_V11 = ini(11) - .22; T_EMP = tw(11, "nada") - .12; T_QUI = tw(11, "¿quién"); T_REG = tw(11, "un") - .26
T_RUN = ini(12) - .22; T_CAR = tw(12, "cárcel"); T_PAN = tw(12, "a") - .12; T_LEJ = tw(12, "metros")
T_LAP = ini(13) - .10; T_V13 = tw(13, "noches") + .02; T_CEL = tw(13, "preso") - .12; T_OJO = tw(13, "despierta"); T_OTR = tw(13, "otro")
T_V14 = ini(14) - .40; T_NAD = tw(14, "nada"); T_GAL = T_NAD + .16; T_NEG = T_NAD + .32; T_SW2 = round((T_NEG + .48) * FPS) / FPS
T_ABR = tw(15, "abren") - .02; T_PDN = tw(15, "piden"); T_CIN = tw(15, "devuelven") - .10; T_CIE = ult(15) - .06; T_SW3 = round((T_CIE + .46) * FPS) / FPS
T_ABZ = tw(16, "hermanos") + .16; T_V17 = tw(17, "a") - .30; T_PLT = tw(17, "ni") - .10; T_PLO = tw(17, "plato") + .14
T_V18A = ini(18) - .42; T_LUZ = tw(18, "noche"); T_DEC = T_LUZ + .46; T_V18 = tw(18, "hombre") - .12; T_AGA = T_V18 + 1.02; T_TI1 = tw(18, "hacia") + .02; T_TI2 = tw(18, "otro") + .06; T_POP = TOT - .245
SG = [1.62, 0, -.75, -.14]; G24 = 24.
# ================= hora, luna y luz =================
def _hora(t):
    if t < T_SW: return kl(t, [(0, 23.5), (T_IDA + .1, 23.5), (T_DES + .25, 29.3), (T_TAZ, 30.3), (T_V3, 30.5), (T_V3 + .95, 34.4), (T_V4, 34.8), (T_V4 + 1.0, 42.0), (T_V5, 42.8), (T_V5 + .8, 44.4), (T_V7, 44.6), (T_V7 + .95, 41.5), (T_SW, 41.7)])
    if t < T_V9 + .5: return kl(t, [(T_SW, 23.4), (T_TO8, 23.6), (T_TO8 + .55, 30.4), (T_M2 - .10, 31.0), (T_M2 + .38, 54.6), (T_V9 + .5, 60)]) % 24
    if t < T_LAP: return kl(t, [(T_V9 + .5, 12), (T_V9 + 1.05, 21.9), (T_SIE, 22.8), (T_TUG, 27.6), (T_AMA + .25, 30.4), (T_SIL, 31.0), (T_V11, 31.8), (T_V11 + .9, 40.4), (T_RUN, 40.8), (T_RUN + 1.2, 45.8), (T_LAP, 46.4)])
    if t < T_CEL + .2: return kl(t, [(T_LAP, 22.4), (T_LAP + .3, 28), (T_CEL - .1, 22.4 + 24 * 4 - 16.4), (T_CEL + .2, 24 * 4 + 6.3)]) % 24
    if t < T_SW3: return kl(t, [(T_CEL + .2, 6.3), (T_SW2 - .1, 7.0), (T_SW2, 10.2), (T_SW3, 10.9)])
    return kl(t, [(T_SW3, 17.6), (T_V17, 18.6), (T_V17 + .75, 20.1), (T_V18A, 20.3), (T_DEC, 22.6), (T_V18 + .6, 23.5), (TOT, 23.5)])
_DIR = [[0, [-.25, .62, -.62]], [4.7, [-.3, .62, -.60]], [5.7, [.62, .34, .50]], [6.8, [.62, .42, .55]], [10, [.40, .74, .55]], [16, [-.48, .56, .62]], [19, [-.72, .36, .50]], [20.5, [-.5, .5, .2]], [21.8, [-.25, .62, -.62]], [24, [-.25, .62, -.62]]]
_NOC = [[0, 1], [4.7, 1], [5.7, .35], [6.8, 0], [16, 0], [19, .1], [20.5, .75], [21.8, 1], [24, 1]]
def _tab(T, h):
    h %= 24; i = max(j for j in range(len(T) - 1) if T[j][0] <= h); k = ss(T[i][0], T[i + 1][0], h); return mix(T[i][1], T[i + 1][1], k)
def noche(t): return _tab(_NOC, _hora(t))
F0L = [-.10, .56, -1, 2.9]
def _luna(t):
    if t < T_SKY + .4: return kl(t, [(0, F0L), (.35, [-.12, .56, -1, 2.8]), (1.2, [-.30, .56, -1, 1.8]), (T_TOC + .3, [.0, .36, -1, 1.9]), (T_SKY + .4, [.0, .36, -1, 1.9])])
    if t < T_V3 + .5: return kl(t, [(T_DIV + .2, [-.3, .40, -1, 1.8]), (T_IDA, [-.3, .42, -1, 1.8]), (T_DES, [-.9, .02, -1, 1.8])])
    if t < T_V9 + .5: return [-.25, .5, -1, 1.4]
    if t < T_V11: return kl(t, [(T_V9, [.55, .34, -1, 2.0]), (T_ENC, [.34, .50, -1, 2.0]), (T_NOC, [.24, .54, -1, 2.0]), (T_TUG, [-.42, .52, -1, 2.0]), (T_AMA + .2, [-1.0, .05, -1, 2.0])])
    if t < T_LAP: return kl(t, [(T_PAN, [.95, .62, .02, 1.6]), (T_PAN + .3, [-.95, .30, -.22, 1.7])])
    if t < T_CEL + .2: u = ((_hora(t) - 18) % 24) / 12; return [-.95, .10 + .55 * hop(u), .75 - 1.5 * u, 1.6]
    return kl(t, [(T_V18, [-.3, .45, -1, 2.3]), (T_TI1, [.02, .44, -1, 2.4]), (TOT, F0L)])
def _luzD(t):
    lm = _luna(t); a = [lm[0], max(.55, lm[1]), lm[2] * .8]; h = _hora(t); d = _tab(_DIR, h); k = ss(.35, .8, noche(t)); n = lambda v: [x / math.sqrt(sum(y * y for y in v)) for x in v]; v = mix(n(d), n(a), k)
    if T_CEL - .2 < t < T_SW2: v = [-.75, .50, .30]
    if T_SW2 <= t < T_SW3: v = [-.6, .62, .35]
    if visto(t, T_V11 + .5, T_RUN + .4): v = mix(v, [-.45, .6, .6], ss(T_V11 + .5, T_V11 + .9, t) * (1 - ss(T_RUN, T_RUN + .4, t)))
    return r3(v)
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
    if t < T_V3: return dict(raya=1, ini=0)
    if t < T_V4: r = dias(t, T_V3 + .02, .84, 1, 7, 3, .9); r["ini"] = 0; r["tumbada"] = 1 if t > T_V3 + .42 else 0; return r
    if t < T_V7: 
        if t < T_V4 + .72: r = dias(t, T_V4 + .05, .67, 7, 26.0, 4, 1.0); r["ini"] = 0; return r
        x = kl(t, [(T_V4 + .72, 26.75), (T_RAY + .05, 27.1), (T_RAY + .30, 28.0), (T_RAY + .52, 28.1), (T_RAY + .78, 28.95), (T_PAR - .30, 29.05), (T_PAR, 29.9)]); g = sum(golpe(t, a, 5, 20) for a in (T_RAY + .30, T_RAY + .78, T_PAR)); return dict(raya=round(x, 4), ini=0, lat=round(.03 + .10 * g, 4), latZ=-1.5, latF=round(t * 9, 3), corte=1)
    if t < T_SW: r = dias(t, T_V7 + .05, .7, 34, 39, 2, .9); r["ini"] = 0; return r
    if t < T_V9 + .42:
        if t < T_TO8: return dict(raya=60, ini=0)
        if t < T_M2: r = salto(t, T_TO8, .34, 60, 61, .8)
        elif t < T_M3: r = salto(t, T_M2, .27, 61, 62, .9)
        elif t < T_V9: r = salto(t, T_M3, .14, 62, 63, .5)
        else: r = dias(t, T_V9, .84, 63, 100, 5, 1.0)
        r["ini"] = 0; return r
    if t < T_TUG + .10: r = dias(t, T_V9, .84, 63, 100, 5, 1.0); y = t - T_SIE; r.update(ini=0, tumbada=1, lat=round(.02 + .10 * golpe(t, T_SIE, 6, 24) + .16 * ss(T_TUG - .1, T_TUG + .1, t), 3), latF=round(t * 8, 2)); return r
    if t < T_RUN + .35: return dict(raya=101.05, ini=0)
    if t < T_LAP: return dict(raya=101, ini=-16, gordaP=1.0)
    if t < T_CEL + .5:
        if t < T_CEL - .1: r = dias(t, T_LAP + .05, T_CEL - T_LAP - .15, 101, 301.4, 13, 1.5); r["ini"] = -16; return r
        x = kl(t, [(T_CEL - .1, 301.4), (T_CEL + .28, 302.6), (T_CEL + .5, 304.05)]); return dict(raya=round(x, 3), ini=0, lat=round(.05 * (1 - lin(T_CEL + .2, T_CEL + .5, t)), 3), latZ=-4, latF=round(t * 14, 2))
    if t < T_SW3: return dict(raya=304.05, ini=0)
    return dict(raya=0, ini=0)
# ================= EL POSTE SUELTO (gancho, 8, 9 y final) =================
G_ = 24.; AP = .12; Y0 = 1.42      # el hombre salta con el poste: vértice .12 s después del fotograma 0
def salto_y(u): return Y0 + G_ / 2 * AP * AP - G_ / 2 * (u - AP) ** 2      # altura del hombre alrededor del fotograma 0 (u = 0)
SP0, RZ0 = [-.08, 1.16, 0], .13
def eje(rz): return [-math.sin(rz), math.cos(rz)]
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
    if visto(t, T_SW, T_TO8 + .3):
        (x, z), d, v, _ = camino(t, H8); an = 1.10; T_ = [x + .10 - math.sin(an) * 1.60, 1.24 - math.cos(an) * 1.60 + .02 * math.sin(d * 22), .02]; u = ss(T_TO8 - .42, T_TO8 - .14, t); c = lin(T_TO8 - .12, T_TO8, t) ** 2; return mix(mix(T_, [60.96, .42, 0], u), [61, -.62, 0], c), mix(-an, 0, u) * (1 - c) + .05 * golpe(t, T_TO8, 9, 30)
    if visto(t, T_TUG + .10, T_TO9 + .4):
        u = ss(T_TUG + .08, T_TO9 - .12, t); c = lin(T_TO9 - .12, T_TO9, t) ** 2; P = mix(mix([99.6, .25, -.50], [101.0, .45, -.1], u), [101.05, -.62, 0], c); return P, mix(-1.35, 0, u) * (1 - c) + .05 * golpe(t, T_TO9, 9, 30)
    return None
# ================= DECORADO POR SITIOS =================
def mundo(t, s):
    e = s.ex; e.update(_raya(t)); e["hora"] = round(_hora(t), 4); e["luna"] = r3(_luna(t)); e["luzD"] = _luzD(t); e["farol"] = dict(ver=0, i=0); n = noche(t); e["agujeros"] = []
    P = poste(t)
    if P and not (T_TOC + .85 < t < T_SW): e["suelto"] = dict(p=r3(P[0]), r=[0, 0, round(P[1], 4)])
    en0 = t < T_V3 + .6 or t > T_V18 + .2
    if en0:
        fin = t > T_V18; u = t - TOT if fin else t; f0 = 1 - ss(0, .7, abs(u)) if fin or u < .8 else 0
        e["silla"] = SG; e["farol"] = dict(p=[.92, 0, .85], i=round((mix(1, .55, f0)) * ss(.2, .7, n), 3)); e["hemiI"] = round(mix(1, .62, f0), 3); e["solI"] = round(mix(1.12, 1.5, f0), 3)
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
        e["wc"] = round(100 * (1 - eo((t - T_CUE - .30) / .16)), 2) if t > T_CUE + .2 else 100 - 36 * ss(T_V6, T_V6 + .7, t); e["barrera"] = round(74 * (1 - back(lin(T_BAR - .14, T_BAR + .10, t), 1.2)) if t < T_CUE else 0, 2); k = 1 + .16 * golpe(t, T_PAR, 6, 24) + .06 * ss(T_PAR - .02, T_PAR + .05, t); s.sc["tarta"] = r3([k, 1 / k, 1]); e["lampM"] = round(5 * sum(golpe(t, a, 1.6, 6) for a in (T_RAY + .3, T_PAR)) + 1.2 * N(t, 3), 2)
    if visto(t, T_V7, T_SW): e["mapaRaya"] = round(kl(t, [(T_V7, .24), (T_MIR + .42, .24), (T_MIR + .52, .30), (T_MIR + .72, .30), (T_MIR + .82, .36), (T_MIR + 1.02, .36), (T_MIR + 1.12, .42), (T_QUE + .3, .42), (T_QUE + .4, .48), (T_CAM, .48), (T_CAM + .1, .54)]), 4)
    if visto(t, T_SW, T_V9 + .7):
        F = [T_FOC - .06, T_FOC + .16, T_FOC + .38]; ap = 1 - ss(T_TO8 + .3, T_TO8 + .7, t); fl = lambda a: 0 if t < a else 1 if t > a + .16 else [.9, .2, 1][int((t - a) / .055) % 3]
        e["focos"] = [round(fl(a) * ap, 2) for a in F]; w = [N(t * 1.3, i) for i in range(3)]; e["focosEn"] = [round(58.6 + 1.8 * w[0] + .8 * (t - T_FOC), 3), 11, -17]
        a = back(lin(T_ALA - .06, T_ALA + .22, t), 2.4); s.pos["campoA_al"] = [0, round(-1.7 * (1 - a), 3), 0]
        for i, (k, y) in enumerate([("focoA", 2.12), ("focoB", 2.72), ("focoC", 3.02)]): b = back(lin(F[i] - .20, F[i], t), 2.2); s.pos[k + "_p"] = [0, round(-3.2 * (1 - b), 3), 0]; s.pos[k] = [[63.9, 66.6, 64.2][i], round(y - 3.2 * (1 - b), 3), [-1.9, -6.4, -12.5][i]]
        if noche(t) > .2: e["luces"] = [dict(p=[60.2, 2.2, 1.3], i=round(8 * noche(t) * ss(T_FOC, T_FOC + .3, t), 2), d=7, c="#ffd394")]
        e["agujeros"] = [[60, 0, .9]] if t > T_SW else []
        if t > T_M2: e["agujeros"] += [[61, 0, .9]]
        if t > T_M3: e["agujeros"] += [[62, 0, .9]]
    if visto(t, T_V9 + .5, T_V11 + .3): e["focos"] = [round(.7 * ss(T_V9 + .6, T_V9 + 1, t) * (1 - ss(T_TUG, T_AMA, t)), 3), 0, 0]; e["focosEn"] = [100, 0, 0]; e["farol"] = dict(p=[100.95, 0, .75], i=round(ss(.2, .7, n), 3)) if t < T_TUG + .02 else dict(p=[98.7, 0, -1.2], i=0, ver=0)
    if visto(t, T_V9 + .3, T_V11 + .3): e["silla2"] = SILLA(t)
    if visto(t, T_AMA + .2, T_RUN + .5): e["agujeros"] = [[100.0, -1.6, .8]]; e["regla"] = dict(p=[100.34, .05, .62], rx=-1.0, ry=.06, abre=.90, s=1.25)
    if visto(t, T_RUN + .25, T_SW2):
        LB = [dict(p=[302.0, 2.75, -3.9], i=8, d=6, c='#ffcf8a'), dict(p=[300.0, 2.3, -4.25], i=1.6, d=4, c='#ffcf8a')]; cel = t > T_PAN + .55; e["celda"] = 1 if cel else 0
        if t < T_LAP + .2: e["luces"] = LB; e["somR"] = 40; s.ob.append(dict(k='brillo', p=[300.2, 2.1, -4.25], s=4.6, o=round(.35 * (1 - ss(T_CAR - .8, T_CAR - .3, t)), 3)))
        if visto(t, T_PAN, T_V13 + .3): x = 100.55; s.ob.append(dict(k='brillo', p=[x + .5, 1.0, .9], s=6.5, o=round(.85 + .1 * math.sin(t * 17), 3))); e["farol"] = dict(p=[x + .5, round(.75 + .5 * abs(math.sin((t - T_LEJ) * 7)) * (t > T_LEJ), 3), .9], i=1) if t < T_LAP + .1 else dict(ver=0, i=0)
        if t > T_CEL - .35: k = ss(T_CEL - .35, T_CEL, t); e["celdaL"] = 0; e["luces"] = [dict(p=[303.2, 2.5, -2.4], i=round(13 * k, 2), d=9, c="#fff0c8")]; e["hemiI"] = round(1 + .35 * k, 3); s.bg += [dict(V_CEL, a2=.75 * k, a1=.12 * k)]; s.fx += [dict(V_CEL, solo="haz", a1=.055 * k)]
        if t > T_GAL: u = t - T_GAL; s.rot["foto_g"] = [0, 0, round(-.55 * (1 - math.exp(-u * 9) * math.cos(u * 16)), 4)]
    if visto(t, T_SW2, T_SW3 + .1): e["puertaC"] = round(128 * back(lin(T_ABR, T_ABR + .55, t), .9), 2)
    if t >= T_SW3 and t < T_V18 + .8:
        e["puertaH"] = 78 if t < T_V17 + .3 else round(78 * (1 - ss(T_V17 + .3, T_V17 + .6, t)), 2); of = 1 - ss(T_LUZ - .04, T_LUZ + .06, t); e["lampara"] = round(max(.06, of * (1 if t < T_LUZ - .3 else [1, .3, 1, .5, 1, .4][int(t * 15) % 6])), 2) if t > T_LUZ - .3 else 1
        k = of; s.bg += [dict(V_HER, a2=.62 * k + .02, a1=.10 * k + .01)]; s.fx += [dict(V_HER, solo="haz", a1=.055 * k)]
V_CEL = dict(t="ventana", q=[[301.36, 2.75, -4.95], [301.36, 2.75, -3.55], [301.36, 1.45, -3.55], [301.36, 1.45, -4.95]], n=4, d=[1, -.80, .10], y=.09)
V_CASA = dict(t="ventana", q=[[27.35, 2.86, -5.0], [28.65, 2.86, -5.0], [28.65, 1.72, -5.0], [27.35, 1.72, -5.0]], n=2, m=2, d=[.42, -.62, 1], y=.37, col="#ffd890")
V_HER = dict(t="ventana", q=[[-58.3, 2.75, -5.0], [-56.7, 2.75, -5.0], [-56.7, 1.55, -5.0], [-58.3, 1.55, -5.0]], n=2, m=2, d=[-.62, -.62, 1], y=.31, col="#ffd890")
def gob(foot, w, a=.5, ang=-.55, y0=.2, y1=1.9, col="#8a78d8", dx=0):   # sombra de borde duro sobre el personaje con huecos de luz: w = [(desde, hasta)…] en metros, a la derecha de los pies; ang = inclinación
    x, z = foot[0], foot[-1]; b = suelo(x, z); return dict(a=round(a, 3), col=col, q=[[r3([x + dx + p + ang * (y - 1.0), b + y, z]) for p, y in ((u, y1), (v, y1), (v, y0), (u, y0))] for u, v in w])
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
            a, r = P if P else ([1, -.62, 0], 0); g1 = kl(t, [(0, 1.00), (T_CAE, 1.25), (T_TOC - .3, 1.3), (T_TOC, 1.75)]); g2 = kl(t, [(0, 1.46), (T_CAE, 2.2), (T_TOC - .3, 2.1), (T_TOC, 2.3)]); hL = anca(en_poste(a, r, g1), 0); hR = anca(en_poste(a, r, g2), 0)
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
        s.ob.append(dict(k=o["k"], p=r3(p), s=round(o["s"] * lin(-.245, -.15, u) * (1 - ss(.55, .75, u)), 3), r=r3([o["r"][0] + u * 7, o["r"][1] + u * 5, o["r"][2]])))
    for i in range(-1, 3): s.ob.append(dict(k="polvo", p=r3([-.05 + .3 * i, .18 + .25 * (u + .245), .2]), s=round(.9 * (.5 + 1.4 * (u + .245)), 3), o=round(.35 * lin(-.245, -.1, u) * (1 - ss(.05, .6, u)), 3)))
def dormilon(t, s, a, b):
    if not visto(t, a, b): return
    k = lambda x: hop(((t - x) % 1.5) / .9) if (t - x) % 1.5 < .9 else 0; r = k(.2) if t < T_TOC else k(T_TOC); sus = golpe(t, T_TOC, 7, 24) if t < 10 else golpe(t, T_TI1, 7, 24); u = t if t < 10 else t - TOT; f0 = 1 - ss(0, .7, abs(u))
    c = pj(s, "gf", "gfd", [1.60, -.52], dict(c="k_chulo", L=(-.14, .66), R=(.14, .66), be=[(-9, 60)], sq=1), legs=sent("gf"), dormido=1, contra=round(.35 * f0, 3)); c["head"] = [0, round(12 - 16 * r * (1 - f0) - 26 * abs(sus) * (t > T_TOC), 2), round(7 + 3 * r * (1 - f0) + 9 * sus, 2)]
# ================= 2 · AMANECE Y CUELGA LA TAZA EN EL AIRE =================
def amanece(t, s):
    if not visto(t, T_DES, T_V3 + .55): return
    K = [(T_DES + .12, 1.60, -.52), (T_DES + .34, 1.42, .30), (T_TAZ - .10, -.50, .12), (T_BUS + .10, -.50, .12), (T_BUS + .42, -.34, .16), (T_V3 + .55, -.30, .2)]; foot, d, v, vx = camino(t, K); le_, w, b, k = anda("gf", d, v, vx, 170, 130); q = 1 - ss(T_DES + .04, T_DES + .22, t); H_ = sent("gf"); legs = le_
    if q > 0: legs = dict(H_, hip=[0, round(H_["hip"][1] * q, 1)])
    elif k < .05: legs = None
    L, R = bra(w * .8); en = t < T_TAZ
    pj(s, "gf", "gfd", foot, dict(c=[(0, "k_sorpresa"), (T_DES + .16, "k_alivio"), (T_DES + .42, "k_orgullo"), (T_TAZ + .10, "k_contento"), (T_CRA - .02, "k_susto"), (T_BUS + .05, "k_ido"), (T_BUS + .42, "k_panico"), (T_HOM + .02, "k_duda"), (T_HOM + .38, "k_aburrido")],
        L=[(0, (-.40, 1.25)), (T_DES + .30, L), (T_TAZ + .1, (-.26, .72)), (T_CRA, (-.46, 1.18)), (T_BUS + .1, (-.22, .80)), (T_BUS + .42, (-.10, 1.50)), (T_HOM + .04, (-.52, 1.02)), (T_HOM + .40, (-.24, .74))],
        R=[(0, (.40, 1.25)), (T_DES + .30, (.17, 1.12)), (T_DES + .62, (.20, 1.02)), (T_TAZ - .26, (.52, 1.40)), (T_TAZ + .12, (.30, .95)), (T_CRA, (.50, 1.22)), (T_BUS + .1, (.44, 1.24)), (T_BUS + .42, (.40, .80)), (T_HOM + .04, (.54, 1.02)), (T_HOM + .40, (.24, .74))],
        le=[(0, -10), (T_DES + .3, -4), (T_TAZ - .24, 5), (T_CRA, -9), (T_BUS + .1, 9), (T_BUS + .42, -4), (T_HOM + .04, 0)], lk=[(0, (0, .4)), (T_DES + .4, (-.3, .2)), (T_TAZ + .12, (-.6, .2)), (T_CRA, (.6, -.7)), (T_BUS, (.6, .4)), (T_BUS + .28, (.95, .2)), (T_HOM + .02, (0, 0)), (T_HOM + .4, (-.2, .1))],
        ti=[(0, 0), (T_DES + .42, -6), (T_TAZ + .12, 8), (T_CRA, -4), (T_BUS + .1, 10), (T_HOM, -8), (T_HOM + .38, 6)], be=[(0, -30), (T_CRA, -30), (T_BUS + .1, 36), (T_HOM, 0)], imp=[(T_DES + .05, .09), (T_CRA, .09), (T_HOM + .04, -.05)], b=[(T_HOM + .10, T_HOM + .36)]), legs=legs, oR=dict(k="taza102", s=.85) if visto(t, T_DES + .28, T_TAZ) else None)
    if visto(t, T_TAZ, T_CRA): u = t - T_TAZ; s.ob.append(dict(k="taza", p=r3([.03 + .12 * u, 1.36 + .15 * u - 8.2 * u * u, .20]), s=1.45, r=[round(3 * u, 2), 0, round(-5 * u, 2)]))
    if visto(t, T_CRA, T_V3 + .6): u = t - T_CRA; s.ob.append(dict(k="taza", p=r3([.08 + .30 * eo(u / .5), .09 + abs(math.sin(u * 9)) * .22 * math.exp(-u * 6), .24 + .22 * eo(u / .5)]), s=1.45, r=[1.45, round(4 * eo(u / .7), 2), .3]))
    gotas(s, T_CRA, [.09, .10, .26], [.2, 2.4, .5], 16, 21, "#7a4a2a", .035, .5); polvo(s, T_CRA, [.09, 0, .25], .25, 4, 5, .4)
# ================= 3 · LA VACA =================
def vaca(t, s):
    if not visto(t, T_V3 + .15, T_V4 + .75): return
    sus = visto(t, T_SEL, T_SEL + .42); hs = golpe(t, T_SEL, 6, 20); mas = math.sin(t * 9) * (t < T_FOT - .3); po = ss(T_FOT - .3, T_FOT - .1, t) * (t < T_SEL)
    s.ch.append(dict(who="gf", svgx=dict(k="vaca102", cara="susto" if sus else "guapa" if t > T_FOT - .16 else "chulo", cola=round(math.sin(t * 5.2) + .5 * math.sin(t * 8.1), 3), hx=round(10 * mas - 30 * po + 24 * hs, 1), hy=round(12 * abs(mas) - 60 * po - 70 * max(0, hs), 1), hr=round(-4 + 3 * mas - 13 * po + 9 * hs, 2)), id="vaca", foot=r3([6.62, suelo(6.62, 0) + .16 * max(0, math.sin((t - T_SEL) * 15)) * math.exp(-(t - T_SEL) * 6) * (t > T_SEL), -.05]), H=1.86, zBias=.3))
    if visto(t, T_FOT, T_FOT + .20): s.fx.append(dict(t="flash", a=round(.75 * (1 - (t - T_FOT) / .20) ** 2, 2)))
    al = ss(T_SEL - .42, T_SEL - .16, t); go = lin(T_SEL - .10, T_SEL, t) ** 2; f = [8.72, .75]; hay = t > T_SEL - 1.0
    pj(s, "gf", "gf3", f, dict(c=[(0, "k_deadpan"), (T_FOT - .5, "k_sospecha"), (T_FOT + .10, "k_chulo"), (T_SEL - .42, "k_pillo"), (T_SEL - .02, "k_esfuerzo"), (T_SEL + .26, "k_orgullo"), (T_SEL + .7, "k_guinio")],
        L=[(0, (-.30, 1.02)), (T_FOT - .1, (-.46, .86)), (T_SEL, (-.52, .72)), (T_SEL + .24, (-.60, 1.02))], R=[(0, (.28, .80)), (T_FOT - .4, (.16, 1.46)), (T_FOT, (.26, .92)), (T_SEL - .42, (.18, 1.62)), (T_SEL - .10, (-.36, 1.04)), (T_SEL + .22, (.30, .98))],
        le=[(0, 0), (T_FOT - .45, -5), (T_SEL - .42, 7), (T_SEL - .08, -11), (T_SEL + .26, -4)], lk=[(0, (0, -.4)), (T_FOT - .5, (-.9, 0)), (T_FOT + .3, (-.5, -.5)), (T_SEL + .28, (-.8, .1)), (T_SEL + .72, (-.1, 0))], ti=[(0, 0), (T_FOT - .5, -7), (T_SEL - .42, 9), (T_SEL - .05, -9), (T_SEL + .3, 5)], be=[(0, 0), (T_SEL - .4, 30), (T_SEL - .05, -70), (T_SEL + .3, -30)], imp=[(T_SEL, -.10)]),
        oL=dict(k="pasaporte102", s=2.2, sello=1 if t > T_SEL else 0), oR=dict(k="sello102", s=1.0), gobo=gob(f, [(-.9, -.16), (.0, .9)], .34, -.4))
    polvo(s, T_SEL, [8.25, .8, .8], .22, 5, 9, .35, "#ffffff", .6); sacude(s, T_SEL, 9, 14)
# ================= 4, 5 y 6 · LA CASA =================
def casa(t, s):
    if not visto(t, T_V4 + .25, T_V7 + .6): return
    ds = dict(dentro=1); com = lambda x, sd: hop(((t + sd) % .8) / .5) if (t + sd) % .8 < .5 and t < x else 0      # cucharadas
    sal = T_RAY + .24; s2 = T_RAY + .70; a = com(sal, .1); b_ = com(s2, .45)
    # padre
    KP = [(T_COR - .1, 28.32, -3.72), (T_COR + .22, 28.75, -4.35), (T_COR + .60, 30.95, -4.10), (T_COR + .82, 31.05, -2.4), (T_COR + 1.12, 30.42, -1.50), (T_V6 + .1, 30.42, -1.50), (T_V6 + .6, 31.02, -.95), (T_CUE + .02, 31.02, -.95), (T_CUE + .34, 32.0, -1.25), (T_CUE + .50, 32.25, -2.7)]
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
            ti=[(0, 0), (sal, 8), (T_PAR, -9), (T_PAR + .5, 6), (T_URG, -5), (T_COR, 6), (KP[4][0], -5 * z), (T_PIS - .05, 9), (T_PIS + .5, -5 * z)], be=[(0, 10), (sal, -40), (sal + .5, 0), (T_PAR, -40), (T_PAR + .5, 10), (T_URG, 44), (T_COR, 30), (KP[4][0], 40), (T_PIS - .05, 66), (T_PIS + .5, 44)], imp=[(sal, .10), (T_PAR, .12), (T_BAR, .10), (T_PIS, .09)], b=[(T_PIS, ult(6))]), legs=lg, air=air, gobo=gob(foot, [(-.62, -.12), (-.04, .46)], .42 * (1 - ss(T_COR, T_COR + .4, t)), -.5) if t < T_COR + .4 else None, pared=[70, -8, 1.05, .30] if t > T_V6 else None, **ds)
    if t < T_V6 + .7:
        air = .14 * hop((t - T_PAR - .02) / .30); pas = T_V5 - .3
        pj(s, "ma", "ma", [29.60, -3.80], dict(c=[(0, "k_chulo"), (s2 - .1, "k_ido"), (s2, "k_sorpresa"), (T_PAR, "k_susto"), (T_PAR + .5, "k_preocupado"), (T_URG, "k_deadpan"), (T_COR, "k_sorpresa"), (T_COR + .5, "k_aburrido")], L=[(0, (-.18, .98)), (s2, (-.44, 1.30)), (T_PAR, (-.42, 1.40)), (T_PAR + .5, (-.20, 1.42)), (T_URG - .3, (-.16, 1.0)), (T_COR + .1, (-.44, 1.20)), (T_COR + .6, (-.16, 1.0))], R=[(0, (.18, 1.0 + .3 * b_)), (s2, (.42, 1.30)), (T_PAR, (.42, 1.42)), (T_PAR + .5, (.36, .98)), (T_URG - .3, (.16, 1.0 + .26 * hop((t % .9) / .5) * (t > T_URG - .2))), (T_COR + .1, (.40, 1.02)), (T_COR + .6, (.16, 1.0))],
            le=[(0, 0), (s2, 7), (T_PAR, -8), (T_PAR + .5, 0), (T_COR, 6), (T_COR + .6, 0)], lk=[(0, (-.4, -.3)), (sal, (-.8, -.3)), (s2, (-.4, -.6)), (T_PAR, (.4, -.4)), (T_PAR + .6, (-.4, .1)), (T_URG, (-.6, 0)), (T_COR + .2, (.8, .1)), (T_COR + .8, (.2, -.2))], ti=[(0, 0), (sal, -6), (T_PAR, 8), (T_PAR + .6, -6), (T_COR + .2, 7)], be=[(0, 0), (s2, 40), (T_PAR, -40), (T_PAR + .5, 0)], imp=[(s2, .08), (T_PAR, .11)]), air=air, **ds)
        pj(s, "ni", "ni", [27.72, -3.70], dict(c=[(0, "k_contento"), (T_RAY + .04, "k_sorpresa"), (sal + .2, "k_carcajada"), (T_PAR + .1, "k_carcajada"), (T_PAR + .9, "k_burla"), (T_COR + .1, "k_carcajada"), (T_COR + .7, "k_contento")], L=[(0, (-.20, .62)), (T_RAY + .04, (-.30, .98)), (T_PAR, (-.30, 1.02)), (T_PAR + .5, (-.24, .64)), (T_COR + .1, (-.30, .96))], R=[(0, (.20, .62)), (T_RAY + .04, (.30, .92)), (T_PAR, (.30, 1.0)), (T_PAR + .5, (.34, .90)), (T_COR + .1, (.36, .84))], le=[(0, 0), (T_RAY + .04, -10), (sal + .2, 6), (T_PAR, -6), (T_COR, 7)], lk=[(0, (.4, 0)), (T_RAY, (-.6, -.4)), (sal, (.4, -.4)), (T_PAR, (.8, 0)), (T_COR, (.8, .2))], ti=[(0, 5), (sal, -8), (T_PAR, 8), (T_PAR + .7, -8), (T_COR, 7)], imp=[(T_RAY + .04, .10), (T_PAR, .10)]), air=.36 + .10 * abs(math.sin((t - T_PAR) * 9)) * (T_PAR < t < T_PAR + .9) + .08 * hop((t - T_RAY - .04) / .3), legs=dict(hip=[0, 10], L=[-10, 0], R=[10, 0], rotL=0, rotR=0, kneeOut=.2), **ds)
    if t > T_V5 - .5:
        KG = [(T_V5 - .5, 33.0, -1.60), (T_BAR - .25, 32.80, -1.56), (T_V6 + .1, 32.72, -1.55), (T_V6 + .6, 32.30, -1.45), (T_CUE + .1, 32.30, -1.45), (T_CUE + .3, 32.55, -1.35), (T_V7 + .6, 32.55, -1.35)]; f, d, v, vx = camino(t, KG); lg, w, b, k = anda("gd", d, v, vx, 110, 90); no = math.sin((t - T_MOT - .75) * 21) * visto(t, T_MOT + .75, T_PIS - .05); cz = t < T_V6 + .30
        pj(s, "gd", "gd6", f, dict(c=[(0, "k_aburrido"), (T_BAR - .1, "k_rabia"), (T_BAR + .4, "k_orgullo"), (T_V6 + .3, "k_aburrido"), (T_MOT + .75, "k_deadpan"), (T_PIS + .05, "k_sospecha"), (T_PIS + .62, "k_burla"), (T_CUE + .1, "k_susto")],
            L=[(0, (.10, 1.02)), (T_V6 + .3, (-.50, .96)), (T_MOT, (-.54, 1.24)), (T_MOT + .5, (-.46, 1.02)), (T_MOT + .85, (-.50, 1.34)), (T_PIS + .3, (-.52, 1.12)), (T_CUE + .1, (-.40, 1.30))], R=[(0, (-.10, .94)), (T_V6 + .3, (.32, .86)), (T_MOT + .4, (.40, .82)), (T_PIS + .62, (.34, 1.24)), (T_CUE + .1, (.46, 1.24))], le=[(0, -4), (T_BAR - .1, 6), (T_BAR + .3, -6), (T_MOT, -3), (T_MOT + .5, -7), (T_PIS + .1, 5), (T_PIS + .6, -5), (T_CUE + .1, 8)],
            lk=[(0, (-.5, 0)), (T_BAR + .4, (-.2, .3)), (T_MOT, (-.6, .1)), (T_MOT + .75, (-.4 + .5 * no, .1)), (T_PIS + .1, (-.8, 0)), (T_PIS + .6, (-.3, .2)), (T_CUE + .12, (.4, -.5))], ti=[(0, 0), (T_BAR, 6), (T_MOT + .4, -7), (T_MOT + .75, 3 * no), (T_PIS + .1, 8), (T_PIS + .6, -8), (T_CUE + .1, 6)], be=[(0, 0), (T_MOT, -30), (T_MOT + .5, -56), (T_PIS, 10), (T_PIS + .6, -40), (T_CUE + .1, 30)], imp=[(T_BAR, -.06), (T_CUE + .32, .08)], b=[(T_MOT, tw(6, "viaje", 0, True))]),
            legs=lg if k > .05 else None, cruz=1 if cz else None, oL=None if cz else dict(k="sello102", s=1.15), pared=[70, -8, 1.05, .30], **ds)
    s.bg.append(dict(V_CASA, a2=.7, a1=.10)); s.fx.append(dict(V_CASA, solo="haz", a1=.05))
    gotas(s, T_PAR, [29.9, 1.45, -2.5], [0, 2.6, 1.2], 18, 31, "#f6e7c6", .05, .55); gotas(s, T_PAR, [29.9, 1.45, -2.5], [0, 2.8, 1.0], 8, 37, "#e0453a", .045, .6); sacude(s, T_PAR, 10, 18); sacude(s, T_BAR, 6, 12, .3); sacude(s, T_CUE + .46, 8, 8, .3)
    for j, (x, z) in enumerate([(28.05, -2.72), (28.55, -3.18), (29.35, -3.18)]):
        t0 = [sal, s2 - .1, T_PAR][j]; u = t - t0
        if 0 <= u < .5: s.ob.append(dict(k="plato", p=r3([x + .3 * u, 1.25 + 2.6 * u - 5.4 * u * u, z + .4 * u]), s=.7, r=[round(9 * u, 2), 0, round(6 * u, 2)]))
# ================= 7 · EL GENERAL =================
def general(t, s):
    if not visto(t, T_V7 + .2, T_SW + .01): return
    ri = ss(T_RIS, T_RIS + .12, t); b = abs(math.sin((t - T_RIS) * pi * 4.6)) * ri; q = t > T_QUE - .05; ri2 = b if not q else 0; po = abs(math.sin((t - T_RIS) * pi * 2.3)) * (ri if not q else 0); fi = visto(t, T_QUE + .15, T_CAM + .1); dd = .09 * math.sin((t - T_QUE) * 13); u7 = T_V7 + .8; c2 = t > T_CAM + .12; b2 = abs(math.sin((t - T_CAM) * pi * 4.6)) * c2
    pj(s, "ge", "ge", [45.45, -2.55], dict(c=[(0, "k_aburrido"), (T_V7 + .75, "k_sospecha"), (tw(7, "general"), "k_duda"), (T_MIR + .1, "k_ido"), (T_MIR + .62, "k_sorpresa"), (T_MIR + 1.05, "k_sospecha"), (T_RIS - .14, "k_ido"), (T_RIS, "k_carcajada"), (T_QUE - .22, "k_llanto"), (T_QUE, "k_burla"), (T_QUE + .5, "k_pillo"), (T_CAM + .08, "k_carcajada")],
        L=[(0, (-.46, 1.0)), (u7, (-.40, 1.30)), (T_MIR, (-.52, .98)), (T_RIS, (-.50, 1.0 + .26 * po)), (T_QUE - .22, (-.12, 1.62)), (T_QUE + .1, (-.52 + (dd if fi else 0), 1.02 + (abs(dd) if fi else 0))), (T_CAM + .1, (-.46, 1.02 + .2 * b2))], R=[(0, (.50, .95)), (u7, (.20, 1.50)), (T_MIR, (.48, 1.0)), (T_MIR + .62, (.20, 1.52)), (T_RIS, (.52, 1.02 + .28 * (1 - po) * ri)), (T_QUE - .22, (.50, 1.0)), (T_QUE + .3, (.56, 1.42)), (T_CAM + .1, (.30, .98))],
        le=[(0, -4), (u7, -7), (T_MIR, 9), (T_MIR + .6, 13), (T_RIS - .1, 0), (T_RIS, 6 - 5 * b), (T_QUE - .2, 3), (T_QUE + .2, -5), (T_CAM, 6), (T_CAM + .12, 6 - 5 * b2)], lk=[(0, (-.2, -.2)), (T_V7 + .7, (-.8, 0)), (T_MIR, (-.2, -.9)), (T_MIR + .62, (0, -.9)), (T_RIS, (-.2, .5)), (T_QUE - .2, (0, .2)), (T_QUE + .1, (-.4, -.7)), (T_QUE + .5, (-.8, .1)), (T_CAM + .1, (-.1, .4))],
        ti=[(0, 0), (u7, 8), (T_MIR, -7), (T_RIS - .1, 0), (T_RIS, 9 + 6 * b), (T_QUE - .2, -8), (T_QUE + .5, 9), (T_CAM + .1, -6 + 6 * b2)], be=[(0, -10), (u7, -40), (T_MIR, 40), (T_RIS, 10), (T_QUE, -20), (T_CAM, 20)], sq=1 - .06 * ri2 - .05 * b2, imp=[(T_RIS - .06, -.08), (T_RIS + .05, .08), (T_CAM + .1, .08)], b=[(T_QUE, T_CAM - .08), (T_CAM, T_CAM + .14)]), dentro=1, pared=[90, -30, 1.10, .34], gobo=gob([45.45, -2.55], [(-1.0, .22)], .40, .35, .4, 2.3))
    te = ri * math.sin(t * 95) * 5 * (t < T_QUE)
    pj(s, "gf", "gf7", [44.12, -2.15], dict(c=[(0, "k_miedo"), (T_V7 + .7, "k_susto"), (T_V7 + 1.2, "k_preocupado"), (T_MIR + .1, "k_panico"), (T_MIR + .9, "k_ido"), (T_RIS + .06, "k_panico"), (T_RIS + .75, "k_pucheros"), (T_QUE + .2, "k_preocupado"), (T_QUE + .75, "k_triste"), (T_CAM + .15, "k_pucheros")],
        L=[(0, (-.30, .92)), (u7, (-.42, 1.36)), (u7 + .45, (-.36, 1.02)), (T_MIR + .3, (-.08, 1.36)), (T_RIS + .05, (-.26, .82)), (T_QUE + .3, (-.34, 1.0))], R=[(0, (.40, 1.0)), (u7, (.54, 1.34)), (u7 + .28, (.46, 1.08)), (u7 + .56, (.56, 1.30)), (T_MIR, (.48, 1.12)), (T_RIS + .05, (.34, .92)), (T_QUE + .2, (.50, 1.26)), (T_CAM + .1, (.30, .80))],
        le=[(0, 3), (u7, 9), (u7 + .5, 4), (T_MIR, 8), (T_RIS + .05, -6), (T_QUE, 4), (T_CAM, -2)], lk=[(0, (.6, 0)), (T_MIR, (.4, -.9)), (T_MIR + .8, (.8, .2)), (T_RIS + .05, (.8, .1)), (T_RIS + .75, (-.2, -.6)), (T_QUE, (.7, 0)), (T_CAM + .15, (0, .1))], ti=[(0, 5), (u7, -6), (T_MIR, 7), (T_RIS + .05, te * .4), (T_RIS + .75, 8), (T_QUE, -4)], be=[(0, 30), (u7, 56), (T_MIR, 50), (T_RIS + .05, 20 + te), (T_RIS + .75, 46), (T_QUE, 30)], imp=[(u7, .06), (T_RIS + .05, .08)], b=[(T_V7 + .75, T_MIR - .25)]), dentro=1, oR=dict(k="libreta102", s=1.05), pared=[-90, -30, 1.10, .34])
    for j in range(5):
        if visto(t, T_RIS, T_QUE): sacude(s, T_RIS + .22 + j * .435, 4, 9, .2)
# ================= 8 · FOCOS, PERROS Y ALAMBRADAS =================
H8 = [(T_DA - .55, 58.2, .12), (T_TO8 - .34, 60.38, .10), (T_TO8 + .02, 60.44, .10), (T_M2 - .2, 60.46, .10), (T_M2 + .06, 61.30, .12), (T_M3 - .12, 61.42, .12), (T_M3 + .08, 62.3, .12), (T_V9 + .5, 64.5, .12)]
def focos(t, s):
    if not visto(t, T_SW - .01, T_V9 + .62): return
    for j, (x, z, a) in enumerate([(61.15, .75, T_PER - .10), (61.6, -1.6, T_PER + .14)]):
        if t < a - .26: continue
        y = 1.6 * (1 - lin(a - .26, a, t) ** 2) if t < a else .10 * abs(math.sin((t - a) * 16)) * math.exp(-(t - a) * 9); q = 1 - .22 * golpe(t, a, 9, 26); s.ch.append(dict(who="gf", svgx=dict(k="perro102", col=j, u=round(t * .7 + j * .4, 3), len=1 if j == 0 and t > T_DA else 0), id="perro%d" % j, foot=r3([x, y, z]), H=round(1.15 * q, 4), sx=round(1 / q, 3), zBias=.3)); polvo(s, a, [x, 0, z + .1], .4, 6, 40 + j, .45, "#5a6a9c")
    # el guardia de espaldas, vigilando el lado que no es
    f = [60.95, -4.2]; vu = t > T_TO8 + .62
    pj(s, "gf", "gf8", f, dict(c=[(0, "k_chulo"), (T_TO8 + .62, "k_susto"), (T_M2 + .2, "k_panico")], L=[(0, (-.26, .80)), (T_ALA, (-.14, 1.02)), (T_DA, (-.30, .76)), (T_TO8 + .62, (-.44, 1.34)), (T_M2 + .2, (-.12, 1.52))], R=[(0, (.26, .80)), (T_ALA + .1, (.36, 1.50)), (T_DA + .1, (.30, .78)), (T_TO8 + .62, (.44, 1.30)), (T_M2 + .2, (.12, 1.50))], le=[(0, 0), (T_FOC, -6), (T_PER, 6), (T_ALA, -5), (T_DA, 5), (T_TO8 + .62, -7)], lk=[(0, (-.8, 0)), (T_PER, (.8, 0)), (T_DA, (-.8, 0)), (T_TO8 + .62, (.2, -.4))], imp=[(T_FOC, .06), (T_TO8 + .62, .10)]), nuca=None if vu else 1)
    if t > T_DA - .55:
        foot, d, v, vx = camino(t, H8); lg, w, b, k = anda("hm", d, v, vx, 180, 130); P = poste(t) if t < T_TO8 + .3 else ([61, -.62, 0], 0); pl = t > T_TO8 - .4; L, R = bra(w, .24, .86, .16); vu_ = T_M2 - .16; air = .30 * hop((t - T_M2 + .1) / .30) + .30 * hop((t - T_M3 + .12) / .24)
        hL = anca(en_poste(*P, 1.05 if not pl else 1.7), 0); hR = anca(en_poste(*P, 2.05 if not pl else 2.25), 0)
        if t > T_TO8 + .12: hL, hR = [(0, (-.40, .76)), (vu_, (-.44, 1.30)), (T_M3, L)], [(0, (.50, 1.42)), (vu_, (.44, 1.42)), (T_M3, R)]
        if t > T_TO8 - .4: h = 90 * hop((t - T_TO8 + .46) / .44) + 110 * golpe(t, T_TO8, 9, 14); lg["hip"][1] += round(h, 1)
        c = pj(s, "hm", "hm8", foot, dict(c=[(0, "k_pillo"), (T_DA - .1, "k_chulo"), (T_DA + .30, "k_guinio"), (T_TO8 - .30, "k_esfuerzo"), (T_TO8 + .12, "k_contento"), (T_M2 - .2, "k_carcajada")], L=hL, R=hR, le=[(0, 7), (T_TO8 - .4, -9), (T_TO8 - .06, 10), (T_TO8 + .14, -3), (vu_, 5)], lk=[(0, (.8, 0)), (T_DA - .1, (.4, -.8)), (T_DA + .28, (0, 0)), (T_TO8 - .3, (.6, -.3)), (T_TO8 + .15, (-.1, .1)), (vu_, (.8, .2))], ti=[(0, -6), (T_DA - .1, 8), (T_DA + .3, -10), (T_TO8, 8), (T_TO8 + .2, -8)], be=[(0, 34), (T_TO8 - .06, 46), (T_TO8 + .14, -30), (vu_, 20)], imp=[(T_TO8, -.10), (T_M2 + .22, -.07)]), legs=lg, air=air, zBias=0, gobo=gob(foot, [(-.5, .02), (.30, .9)], .34 * noche(t), .5, .1, 2.0, "#6a62d8"))
        if t <= T_TO8 + .12: c["libre"] = [x["q"] + [.12] for x in (hL, hR)]
    vuelan(s, T_TO8, [61, .05, .1], [0, 2.2, .6], 9, 51, .7); polvo(s, T_TO8, [61, 0, .1], .5, 6, 52); sacude(s, T_TO8, 8, 16); polvo(s, T_ALA + .14, [62.4, 0, .6], .7, 7, 53, .5, "#5a6a9c"); sacude(s, T_ALA + .12, 6, 12, .35)
    for a, x in ((T_M2 + .14, 62), (T_M3 + .08, 63)): vuelan(s, a, [x, .05, .1], [0, 2.2, .6], 7, 55, .7); polvo(s, a, [x, 0, .1], .5, 5, 56)
    for j, a in enumerate((T_FOC - .06, T_FOC + .16, T_FOC + .38)): sacude(s, a, 3, 7, .2)
# ================= 9 y 10 · EL MEJOR GUARDIA =================
KG9 = [(T_V9 + .55, 98.0, .30), (T_SIE - .30, 99.75, .30), (T_SIE + .02, 99.62, .34), (T_ENC + .02, 99.66, .30), (T_ENC + .22, 100.0, .12)]
def X10(t): u = t - T_ARR; n = .62; return 0 if u < 0 else -1.05 * (int(u / n) + ss(0, .62, (u / n) % 1))      # el policía tira de la silla a tirones
def SILLA(t):
    if t < T_SIE: (x, z), d, v, _ = camino(t, KG9); u = lin(T_SIE - .28, T_SIE, t); b = [x + .42, .62 + .03 * math.sin(d * 20), .22]; return r3([mix(b[0], 100.0, ss(0, 1, u)), b[1] + .42 * hop(u * .9) - b[1] * u ** 3, mix(b[2], -.05, u)]) + [0, round(-.35 * (1 - u), 3)]
    j = .12 * hop((t - T_TUG) / .26) + .05 * abs(golpe(t, T_ENC + .22, 9, 20)); x = X10(t) if t > T_ARR else 0; w = hop(((t - T_ARR) / .62) % 1) if t > T_ARR else 0; return r3([100.0 + x, j + .05 * w, -.05]) + [0, round(.05 * golpe(t, T_SIE, 8, 26) + .16 * w, 3)]
def guardia(t, s):
    if not visto(t, T_V9 + .5, T_V11 + .55): return
    foot, d, v, vx = camino(t, KG9); si = ss(T_ENC + .02, T_ENC + .24, t); lg, w, b, k = anda("gd", d, v, vx, 150, 110); S_ = sent("gd", .50, 40); y = SILLA(t); arr = t > T_ARR; air = y[1] if si >= 1 else 0
    if si > 0: lg = dict(S_, hip=[0, round(S_["hip"][1] * si, 1)])
    if si >= 1: foot = [y[0], .12]
    if arr: ww = (t - T_ARR) * 9; lg = dict(S_, L=[-70 + 40 * math.sin(ww), -60 - 50 * math.cos(ww)], R=[70 + 40 * math.sin(ww + 2), -60 - 50 * math.cos(ww + 2)])
    cz = visto(t, T_ENC + .42, T_AMA + .12) or visto(t, T_AMA + .55, T_EXT + .1); so = t > T_NOC + .55 and t < T_AMA + .1; ro = hop(((t - T_NOC) % .8) / .8); q = (hop((t - T_NOC - .3) / .24)); ch = visto(t, T_SIL - .06, T_SIL + .7); gr = golpe(t, T_SIL, 4, 18) * ch
    lh = [(0, (.30, .78)), (T_SIE - .02, (.40, .62)), (T_ENC + .3, (.10, 1.0)), (T_AMA + .1, (-.44, 1.42)), (T_AMA + .55, (.10, 1.0)), (T_EXT + .1, (-.38, 1.08)), (T_SIL - .1, (-.26, .60)), (T_SIL + .7, (-.30, 1.0)), (T_DET, (-.46, 1.02)), (T_DET + .3, (-.42, 1.26)), (T_ARR, (-.52, 1.04 + .08 * math.sin(t * 20)))]
    rh = [(0, (.44, .86)), (T_SIE - .02, (.46, .70)), (T_ENC + .3, (-.10, .94)), (T_AMA + .1, (.44, 1.44)), (T_AMA + .55, (-.10, .94)), (T_EXT + .1, (.50, 1.16)), (T_SIL - .1, (.26, .60)), (T_SIL + .7, (.36, 1.16)), (T_DET, (.44, 1.36)), (T_DET + .3, (.20, 1.30)), (T_ARR, (.50, 1.36 + .06 * math.sin(t * 23)))]
    c = pj(s, "gd", "gd9", foot, dict(c=[(0, "k_chulo"), (T_SIE - .3, "k_esfuerzo"), (T_SIE + .1, "k_orgullo"), (T_ENC + .24, "k_rabia"), (T_NOC + .08, "k_sospecha"), (T_NOC + .36, "k_aburrido"), (T_NOC + .72, "k_alivio"), (T_AMA + .12, "k_contento"), (T_AMA + .55, "k_orgullo"), (T_EXT + .02, "k_guinio"), (T_EXT + .28, "k_susto"), (T_SIL - .05, "k_ido"), (T_SIL + .45, "k_panico"), (T_POL + .4, "k_sorpresa"), (T_DET, "k_susto"), (T_DET + .42, "k_pucheros"), (T_ARR + .02, "k_llanto")], L=lh, R=rh,
        le=[(0, 6), (T_SIE - .3, -8), (T_SIE - .04, 12), (T_SIE + .2, 0), (T_ENC + .28, 4), (T_NOC + .6, 7 + 3 * ro), (T_AMA + .1, -7), (T_AMA + .55, -2), (T_EXT + .25, 6), (T_SIL - .1, 9), (T_SIL + .6, -3), (T_DET, -7), (T_ARR, 9)], lk=[(0, (.6, 0)), (T_SIE - .3, (.6, -.7)), (T_SIE + .15, (0, 0)), (T_ENC + .3, (0, .1)), (T_ENC + .62, (-.7, 0)), (T_NOC + .05, (.6, 0)), (T_NOC + .4, (0, -.2)), (T_AMA + .15, (0, .4)), (T_AMA + .55, (.1, .2)), (T_EXT + .05, (.8, .1)), (T_EXT + .5, (.95, .3)), (T_SIL - .1, (-.2, -.9)), (T_SIL + .4, (.6, .1)), (T_POL + .4, (-.9, .1)), (T_ARR, (.7, .1))],
        ti=[(0, 0), (T_SIE, 8), (T_ENC + .3, 0), (T_NOC + .4, 9), (T_NOC + .72, 16 + 5 * ro), (T_AMA + .1, -5), (T_AMA + .55, 0), (T_EXT + .28, 8), (T_SIL - .08, -7), (T_SIL + .5, 7), (T_DET, -9), (T_ARR, 9)], be=[(0, 20), (T_SIE, 40), (T_ENC + .3, 0), (T_NOC + .72, 34), (T_AMA + .1, -34), (T_AMA + .55, -14), (T_EXT + .28, 20), (T_DET, -34), (T_ARR, 26)], imp=[(T_SIE, -.10), (T_ENC + .24, -.12), (T_TUG + .26, -.10), (T_AMA + .1, .08), (T_EXT + .28, .10), (T_DET, .09)]),
        legs=lg, air=air, cruz=1 if cz else None, gobo=gob([foot[0], foot[-1]], [(-.9, -.02)], .42 * noche(t), .32, .1, 2.0, "#5a52d0") if noche(t) > .1 else None, oL=dict(k="esposas102", s=1.1) if t > T_DET else None)
    # el hombre, detrás: se asoma, tira de la cuerda como de un mantel y clava el poste al otro lado
    if visto(t, T_NOC - .25, T_AMA + .1):
        K = [(T_NOC - .25, 97.7, -.80), (T_NOC + .22, 98.98, -.80), (T_TUG - .12, 98.98, -.72), (T_TO9 - .06, 100.72, -.62), (T_TO9 + .10, 100.74, -.62), (T_AMA + .1, 97.9, -1.3)]; f, d, v, vx = camino(t, K); lg, w, b, k = anda("hm", d, v, vx, 185, 120); P = poste(t); L, R = bra(w, .22, .95, .16); hL, hR = [(0, L), (T_NOC + .2, (-.35, .85)), (T_TUG - .3, (-.10, .60)), (T_TO9 + .12, L)], [(0, R), (T_NOC + .2, (.18, 1.36)), (T_TUG - .3, (.20, .55)), (T_TO9 + .12, R)]
        if P and t < T_TO9 + .12: hL, hR = anca(en_poste(*P, 1.5), 0), anca(en_poste(*P, 2.1), 0)
        pj(s, "hm", "hm9", f, dict(c=[(0, "k_sospecha"), (T_NOC + .55, "k_pillo"), (T_TUG - .20, "k_esfuerzo"), (T_TO9 + .06, "k_carcajada")], L=hL, R=hR, le=[(0, 9), (T_NOC + .22, 5), (T_TUG - .3, 14), (T_TUG, 10), (T_TO9 + .06, -8)], lk=[(0, (.8, .1)), (T_TUG - .3, (.7, -.7)), (T_TO9 + .1, (-.8, 0))], ti=[(0, 8), (T_NOC + .5, -7), (T_TUG, 7), (T_TO9 + .1, -7)], be=[(0, 20), (T_TUG - .3, 56), (T_TO9, 20)]), legs=lg if k > .05 else None, media=[-.02, -20, 1] if t < T_TUG - .3 else None)
    # la policía del otro país
    if t > T_POL:
        x = X10(t); w = hop(((t - T_ARR) / .62) % 1) if arr else 0; K = [(T_POL, 97.3, -.20), (T_DET - .12, 99.06, -.20), (T_ARR, 99.02, -.20)]; f, d, v, vx = camino(t, K); f = [f[0] + (x if arr else 0), f[1]]; lg, wa, b, k = anda("pz", d, v, vx, 185, 130)
        if arr: lg = dict(hip=[0, round(40 + 60 * w, 1)], L=[round(-90 - 60 * w, 1), 0], R=[round(80 - 50 * w, 1), round(-50 * w, 1)], rotL=0, rotR=0, kneeOut=.4)
        L, R = bra(wa, .22, .92, .18)
        pj(s, "pz", "pz", f, dict(c=[(0, "k_rabia"), (T_DET - .12, "k_esfuerzo"), (T_DET + .16, "k_orgullo"), (tw(10, "llevar") - .1, "k_rabia")], L=[(0, L), (T_DET - .3, (-.10, 1.36)), (T_DET + .15, (-.26, .90)), (T_ARR - .1, (.24, .98)), (T_ARR, (.34, .88))], R=[(0, R), (T_DET - .3, (.10, 1.44)), (T_DET - .05, (.46, 1.02)), (T_DET + .3, (.42, 1.02)), (T_ARR, (.46, 1.0))], le=[(0, 10), (T_DET - .3, -7), (T_DET - .05, 12), (T_DET + .2, 0), (T_ARR, -15 + 7 * w)], lk=[(0, (.8, 0)), (T_DET + .2, (.6, .2)), (T_ARR, (-.7, 0)), (T_ARR + .7, (.7, .1))], ti=[(0, 5), (T_DET - .3, -8), (T_DET, 8), (T_ARR, -6)], be=[(0, 24), (T_DET - .3, -20), (T_DET, 40), (T_ARR, -40)], imp=[(T_DET, -.08), (T_ARR + .3, -.06)], b=[(T_DET + .3, T_ARR)]), legs=lg, oL=dict(k="esposas102", s=1.1) if t < T_DET else None)
    vuelan(s, T_SIE, [100, .05, .1], [0, 1.8, .7], 8, 61, .6); polvo(s, T_SIE, [100, 0, .1], .6, 7, 62); sacude(s, T_SIE, 9, 18); polvo(s, T_ENC + .24, [100, 0, .1], .5, 6, 63); sacude(s, T_ENC + .24, 6, 14, .35); vuelan(s, T_TO9, [101.05, .05, .1], [0, 2.2, .6], 9, 64, .7); polvo(s, T_TO9, [101.05, 0, .1], .5, 6, 65); sacude(s, T_TO9, 6, 12, .35); sacude(s, T_DET, 6, 8, .3)
    if arr:
        for j in range(4): polvo(s, T_ARR + .25 + j * .62, [100.1 - 1.05 * (j + .6), 0, .2], .4, 5, 66 + j, .45)
# ================= 11 · NADIE ENTIENDE NADA =================
def pasmados(t, s):
    if not visto(t, T_V11 - .15, T_RUN + .5): return
    ida = T_V11 - .10
    f, d, v, vx = camino(t, [(ida, 102.9, -.75), (ida + .85, 99.92, -.50), (T_RUN + .5, 99.92, -.50)]); lg, w, b, k = anda("gf", d, v, vx, 215, 160); L, R = bra(w)
    pj(s, "gf", "gf11", f, dict(c=[(0, "k_panico"), (ida + .85, "k_ido"), (T_EMP + .3, "k_susto"), (T_QUI - .05, "k_duda"), (T_QUI + .6, "k_preocupado"), (T_REG + .1, "k_sorpresa")], L=[(0, L), (ida + .8, (-.24, .78)), (T_QUI - .1, (-.10, 1.52)), (T_QUI + .28, (-.17, 1.46)), (T_QUI + .52, (-.10, 1.54)), (T_REG + .1, (-.36, .90))], R=[(0, R), (ida + .8, (.30, .80)), (T_EMP + .3, (.42, 1.22)), (T_QUI, (.28, .78)), (T_REG + .1, (.38, .70))], le=[(0, -9), (ida + .8, 4), (T_EMP + .3, -7), (T_QUI, 4), (T_REG + .1, 10)], lk=[(0, (-.6, 0)), (ida + .8, (.8, .3)), (T_EMP + .2, (.9, -.2)), (T_QUI, (.6, .6)), (T_QUI + .6, (.8, 0)), (T_REG + .05, (.5, -.9))], ti=[(0, 5), (ida + .8, 9), (T_EMP + .3, -7), (T_QUI, 9), (T_QUI + .5, -6), (T_REG, 7)], be=[(0, -20), (ida + .8, 24), (T_QUI, 0), (T_REG, 44)], imp=[(ida + .85, -.06), (T_EMP + .3, .08)]), legs=lg if k > .05 else None)
    f, d, v, vx = camino(t, [(ida + .10, 103.8, -1.2), (ida + 1.05, 100.66, -1.05), (T_RUN + .5, 100.66, -1.05)]); lg, w, b, k = anda("ge", d, v, vx, 170, 110); L, R = bra(w, .50, .92, .14)
    pj(s, "ge", "ge11", f, dict(c=[(0, "k_aburrido"), (ida + .8, "k_sospecha"), (T_EMP, "k_duda"), (T_EMP + .42, "k_ido"), (T_QUI - .04, "k_sospecha"), (T_QUI + .55, "k_duda"), (T_REG + .06, "k_ido")], L=[(0, L), (ida + 1.0, (-.52, .92)), (T_QUI, (-.62, 1.18)), (T_QUI + .5, (-.52, .90)), (T_REG + .05, (-.60, 1.14))], R=[(0, R), (ida + 1.0, (.14, 1.42)), (T_EMP + .4, (.54, .94)), (T_QUI, (.64, 1.22)), (T_QUI + .5, (.16, 1.40)), (T_REG + .05, (.60, 1.14))], le=[(0, -6), (ida + 1.0, 5), (T_EMP + .3, -5), (T_QUI, 6), (T_QUI + .5, -3)], lk=[(0, (-.6, 0)), (ida + .9, (.6, .4)), (T_EMP + .2, (.8, 0)), (T_QUI, (-.7, .1)), (T_QUI + .5, (.6, .5)), (T_REG, (-.4, -.8))], ti=[(0, 0), (ida + 1.0, -7), (T_EMP + .3, 7), (T_QUI, -8), (T_QUI + .5, 8)], be=[(0, 0), (T_QUI, -30), (T_QUI + .5, 10)], imp=[(ida + 1.05, -.07), (T_QUI, .06)], b=[(T_QUI, ult(11))]), legs=lg if k > .05 else None)
    if t > T_EMP - .5:      # lo devuelven de un empujón, con las esposas puestas
        f, d, v, vx = camino(t, [(T_EMP - .5, 98.6, .30), (T_EMP + .16, 101.55, .10), (T_EMP + .42, 101.78, -.45), (T_RUN + .5, 101.78, -.45)]); lg, w, b, k = anda("gd", d, v, vx, 200, 170); e_ = math.sin((t - T_EMP) * 16) * math.exp(-max(0, t - T_EMP) * 3) if t < T_EMP + .8 else 0
        pj(s, "gd", "gd9", f, dict(c=[(0, "k_susto"), (T_EMP + .35, "k_mareo"), (T_QUI, "k_ido"), (T_QUI + .6, "k_pucheros"), (T_REG + .1, "k_sorpresa")], L=[(0, (-.44, 1.30 + .1 * e_)), (T_EMP + .4, (-.16, .92)), (T_QUI + .5, (-.14, 1.20)), (T_REG, (-.16, .88))], R=[(0, (.46, 1.34 - .1 * e_)), (T_EMP + .4, (.14, .92)), (T_QUI + .5, (.16, 1.20)), (T_REG, (.14, .88))], le=[(0, 14 + 5 * e_), (T_EMP + .3, -9), (T_EMP + .6, 0), (T_QUI + .5, 4)], lk=[(0, (.7, 0)), (T_EMP + .4, (-.6, .3)), (T_QUI, (-.7, .4)), (T_QUI + .6, (-.4, -.6)), (T_REG, (-.8, -.5))], ti=[(0, 8), (T_EMP + .3, -9), (T_QUI, 7), (T_QUI + .6, -7)], be=[(0, 40), (T_EMP + .3, -30), (T_QUI, 0)], imp=[(T_EMP + .34, -.10)]), legs=lg if k > .05 else None, oL=dict(k="esposas102", s=1.15, x=60) if t > T_EMP + .3 else None)
# ================= 12, 13 y 14 · EL HERMANO =================
def hermano(t, s):
    if visto(t, T_RUN + .55, T_V13 + .35):      # en la ventana, con las manos en los barrotes
        f = [301.95, .30, -4.22]; u = T_CAR - .55; ss_ = T_PAN - .45; no = math.sin((t - u) * 15) * visto(t, u, u + .5); hL, hR = anca([301.0, 1.80, -4.68], 0), anca([301.0, round(1.80 + .06 * golpe(t, T_CAR, 6, 24), 3), -3.82], 0)
        c = pj(s, "br", "brv", f, dict(c=[(0, "k_triste"), (u, "k_pucheros"), (T_CAR + .1, "k_llanto"), (ss_, "k_alivio"), (T_PAN + .2, "k_pucheros")], L=hL, R=[(0, hR), (ss_, hR)], le=[(0, 0), (u, 5), (T_CAR + .1, -4), (ss_, 3)], lk=[(0, (-.4, .5)), (u, (.2 + .5 * no, .1)), (T_CAR + .1, (0, .3)), (ss_, (-.6, .1))], ti=[(0, -7), (u, 5), (T_CAR, -8), (ss_, 8)], be=[(0, -30), (u, 20), (T_CAR, -20), (ss_, 30)], imp=[(T_CAR + .1, .06), (ss_, -.06)]), zBias=0, sombraN=0, gobo=dict(a=.5, col="#7a68d0", inv=1, q=[[[301.7, 3.0 - .10 * j, -4.95 + .42 * j + o], [301.7, 3.0 - .10 * j, -4.81 + .42 * j + o], [301.7, 1.2 - .10 * j, -4.45 + .42 * j + o], [301.7, 1.2 - .10 * j, -4.59 + .42 * j + o]] for j in range(4) for o in (.05,)])); c["libre"] = [[301.0, 1.80, -4.68, .10], [301.0, 1.80, -3.82, .10]]
    if visto(t, T_PAN - .1, T_LAP + .25):      # allí lejos, su hermano levanta el farol
        pj(s, "hm", "hm12", [100.45, .8], dict(c=[(0, "k_contento"), (T_LEJ + .5, "k_carcajada")], L=(-.36, .8 + .5 * abs(math.sin((t - T_LEJ) * 5))), R=(.44, 1.25 + .4 * abs(math.sin((t - T_LEJ) * 7)) * (t > T_LEJ)), le=[(0, 4), (T_LEJ, -4)], lk=(0, .1)), dentro=1)
    if visto(t, T_V13 + .30, T_SW2):
        f0, f1, f2 = [302.55, -5.02], [302.62, -4.85], [303.10, -4.0]; pie_ = T_OTR - .10; f = kl(t, [(T_OJO + .42, f0), (pie_ - .15, f0), (pie_ + .16, f1), (T_V14 + .1, f1), (T_V14 + .55, f2), (T_SW2, f2)]); sal = .30 * hop((t - pie_ + .10) / .34); S_ = sent("br", .62); q = 1 - ss(pie_ - .10, pie_ + .06, t); toque = T_CEL + .26; lev = hop((t - toque) / .34) * 120 + 60 * hop((t - toque - .30) / .22); ro = hop((t % 1.3) / 1.0)
        lg = dict(S_, hip=[0, round(S_["hip"][1] * q, 1)], L=[round(S_["L"][0], 1), round(-lev, 1)], R=[S_["R"][0], round(-lev * .8, 1)]) if q > 0 else None
        if visto(t, T_V14 + .1, T_V14 + .56): _, d, v, vx = camino(t, [(T_V14 + .1, *f1), (T_V14 + .55, *f2)]); lg, w, b, k = anda("br", d, v, vx, 170, 120)
        tn = T_NAD; pr_ = T_V14 + .62
        pj(s, "br", "br", f, dict(c=[(0, "k_alivio"), (T_OJO - .10, "k_guinio"), (T_OJO + .34, "k_sospecha"), (T_OJO + .66, "k_ido"), (pie_ - .02, "k_susto"), (T_V14 + .05, "k_mareo"), (pr_ - .10, "k_sospecha"), (tn - .16, "k_pillo"), (tn + .42, "k_carcajada")],
            L=[(0, (-.22, .66)), (T_OJO, (-.12, 1.40)), (T_OJO + .34, (-.36, .72)), (pie_, (-.44, 1.32)), (T_V14 + .05, (-.38, .84)), (pr_, (-.24, .82)), (tn, (-.20, .76)), (tn + .42, (-.44, 1.30))], R=[(0, (.22, .66)), (T_OJO + .34, (.36, .72)), (T_OJO + .66, (.44, .98)), (pie_, (.46, 1.36)), (T_V14 + .05, (.38, .84)), (pr_, (.52, .92)), (pr_ + .34, (.18, 1.18)), (tn, (.46, 1.14)), (tn + .42, (.46, 1.36))],
            le=[(0, 5 + 3 * ro), (T_OJO, -4), (T_OJO + .34, 7), (pie_, -8), (T_V14 + .1, 6), (pr_, 8), (tn - .1, -5), (tn + .42, -8)], lk=[(0, (-.1, -.4)), (T_OJO, (-.1, 0)), (T_OJO + .34, (.6, -.7)), (T_OJO + .66, (.8, -.6)), (pie_, (.8, -.4)), (T_V14 + .1, (-.8, 0)), (pr_, (.8, -.7)), (pr_ + .32, (-.7, -.2)), (tn - .1, (-.1, 0)), (tn + .42, (0, .3))],
            ti=[(0, 15 + 4 * ro), (T_OJO, -8), (T_OJO + .34, 7), (pie_, -5), (T_V14 + .1, 6), (pr_, 9), (tn - .1, -9), (tn + .42, 7)], be=[(0, 34), (T_OJO, 0), (T_OJO + .34, 30), (pie_, -34), (pr_, 30), (tn - .1, -44), (tn + .42, -20)], imp=[(toque, .07), (pie_ + .20, -.12), (tn, .05)], b=[(T_OTR + .05, ult(13))]), legs=lg, air=sal, dentro=1, pared=[120, -10, 1.10, .34], gobo=gob(f, [(-.60, -.30), (-.22, .08), (.16, .46), (.54, .84)], .52, -.62, .0, 2.2, "#8a6ad0"))
        polvo(s, pie_ + .24, [302.65, .06, -4.7], .4, 5, 71, .4, "#e8d8a0"); sacude(s, pie_ + .22, 6, 12, .3); sacude(s, T_GAL + .02, 4, 6, .25)
# ================= 15 · LA PUERTA GRANDE =================
def puerta(t, s):
    if not visto(t, T_SW2, T_SW3): return
    f, d, v, vx = camino(t, [(T_ABR + .10, 303.4, -14.30), (T_ABR + .95, 299.55, -14.15), (T_SW3, 299.55, -14.15)]); esc = .5; lg, w, b, k = anda("br", d * .7, v, .01, 120, 150); L, R = bra(w, .20, .86, .10); en = T_CIN + .42
    c = pj(s, "br", "br15", f, dict(c=[(0, "k_sospecha"), (T_ABR + .5, "k_sorpresa"), (T_ABR + .95, "k_ido"), (T_PDN + .1, "k_sospecha"), (T_PDN + .62, "k_pillo"), (T_CIN + .1, "k_sorpresa"), (en + .05, "k_contento"), (en + .45, "k_carcajada")], L=[(0, L), (T_ABR + .95, (-.20, .76)), (T_PDN + .3, (-.24, .84)), (en - .16, (.34, 1.02)), (en + .2, (-.40, 1.62))], R=[(0, R), (T_ABR + .5, (.12, 1.52)), (T_ABR + .95, (.26, .76)), (T_PDN + .6, (.16, 1.14)), (en - .16, (.44, 1.0)), (en + .2, (.44, 1.66))],
        le=[(0, 0), (T_ABR + .5, -5), (T_PDN + .3, 4), (T_CIN, -3), (en - .1, 7), (en + .2, -6)], lk=[(0, (0, .1)), (T_ABR + .5, (-.7, .2)), (T_ABR + .9, (.8, .1)), (T_PDN + .1, (-.8, -.2)), (T_PDN + .6, (0, 0)), (T_CIN, (-.7, -.5)), (en + .2, (0, .6))], ti=[(0, 0), (T_ABR + .5, 7), (T_PDN + .1, -7), (T_PDN + .6, 7), (T_CIN, -7), (en + .2, 6)], be=[(0, 0), (T_PDN + .6, -30), (en - .1, 30), (en + .2, -34)], imp=[(T_PDN + .1, .04), (en + .15, .09)]), legs=lg if k > .05 else None, gobo=gob(f, [(-1, .1)], .45 * (1 - ss(T_ABR + .5, T_ABR + 1.0, t)), .4))
    # aquí la cámara mira hacia +x: su derecha es +z
    rv = 1 - math.exp(-max(0, t - T_PDN) * 7); re = hop((t - T_PDN) / .8); f = [298.70, -15.12]
    pj(s, "al", "al", f, dict(c=[(0, "k_preocupado"), (T_ABR + .4, "k_miedo"), (T_PDN - .05, "k_pucheros"), (T_PDN + .7, "k_llanto"), (T_CIN - .05, "k_contento"), (en + .1, "k_alivio")], L=[(0, (-.24, .86)), (T_ABR + .3, (-.26, 1.56)), (T_PDN, (-.12, .92)), (T_CIN, (-.30, .90)), (en + .1, (-.36, 1.3))], R=[(0, (.28, .90)), (T_PDN, (.22, .82)), (T_CIN - .02, (.40, 1.06)), (en, (.44, 1.10)), (en + .3, (.38, .90))], le=[(0, 0), (T_ABR + .3, -4), (T_PDN, 24), (T_PDN + .52, 6), (T_CIN - .05, 14), (en + .2, -4)], lk=[(0, (.6, 0)), (T_PDN, (.2, -.9)), (T_PDN + .55, (.7, .4)), (T_CIN, (.8, 0)), (en + .2, (.2, .9))], ti=[(0, 5), (T_PDN, 9), (T_PDN + .55, -6), (T_CIN, 6), (en + .2, -6)], be=[(0, 20), (T_PDN, 120), (T_PDN + .52, 30), (T_CIN, 80), (en + .2, 0)], imp=[(T_PDN + .1, -.05), (T_CIN, .05)]), sinhat=1 if t > T_ABR + .32 else None, oR=dict(k="cojin102", s=1.25 if t < en else 1.25) if t > T_PDN + .35 else None)
    ba = math.sin(t * 8.5); f = [298.70, -13.05]; stp = t > T_CIN + .1
    pj(s, "gf", "gf15", f, dict(c=[(0, "k_sorpresa"), (T_ABR + .55, "k_contento"), (T_PDN + .4, "k_guinio"), (T_PDN + 1.0, "k_pillo"), (T_CIN + .2, "k_sorpresa"), (en + .15, "k_contento")], L=[(0, (.10 + .10 * ba, 1.0)), (T_CIN + .15, (-.22, 1.40)), (en + .1, (-.36, 1.5))], R=[(0, (.16 + .12 * ba, .74)), (T_CIN + .15, (.18, .82)), (en + .1, (.16, .84))], le=[(0, -5 + 3 * ba), (T_CIN + .15, -6), (en + .1, 3)], lk=[(0, (-.6, -.5)), (T_ABR + .5, (-.8, .2)), (T_PDN + .4, (-.1, 0)), (T_CIN + .1, (-.8, 0)), (en + .15, (-.6, .8))], ti=[(0, -5), (T_PDN + .4, 8), (T_CIN + .15, -7), (en + .15, 6)], be=[(0, -20), (T_CIN + .15, 0)]), oL=dict(k="escoba102", s=.95, r=round(8 * ba, 1) if not stp else 0, y=60) if not stp else None, oR=dict(k="escoba102", s=.9, r=6) if stp else None)
    if not stp: 
        for j in range(3): polvo(s, T_ABR + .5 + .37 * j, [298.4, 0, -13.2], .3, 4, 80 + j, .4, "#c8c4d8", .4)
    if t > en + .24:      # el cinturón sale volando y la cámara lo sigue hasta el cielo
        u = t - en - .24; P = [299.3 - 1.2 * u, 1.9 + 8.5 * u - 3.0 * u * u, -14.10]; s.ch.append(dict(who="gf", svgx=dict(k="obj", o=dict(k="cojin102", s=1.0, r=round(u * 420, 1))), id="vuela", foot=r3(P), H=1.4, pivot=[0, 0], noCast=1, zBias=.5))
    sacude(s, T_ABR + .5, 9, 12); polvo(s, T_ABR + .1, [300.2, 0, -14.3], 1.0, 8, 85, .7, "#d8d4e4", .5)
# ================= 16 y 17 · LOS DOS HERMANOS =================
def hogar(t, s):
    if not visto(t, T_SW3, T_V18 + .55): return
    ab = T_ABZ; hu = visto(t, ab, T_V17); bz = golpe(t, ab, 5, 16); me = math.sin((t - ab) * 7) * hu; so = T_V17 + .56      # abrazo, balanceo y vuelta al sofá
    f, d, v, vx = camino(t, [(T_SW3, -62.6, -3.6), (ab - .02, -61.0, -3.95), (T_V17 - .02, -61.0, -3.95), (T_V17 + .30, -60.5, -3.7), (T_V17 + .68, -59.16, -3.45), (T_V18 + .6, -59.16, -3.45)]); f[0] += round(.05 * bz * (t >= ab) + .03 * me, 4); lg, w, b, k = anda("hm", d, v, vx, 210, 170); L, R = bra(w, .22, .92, .16)
    fr = math.sin((t - so) * 15); ll = T_PLO; fri = visto(t, so, T_PLT); tem = math.sin(t * 90) * visto(t, T_PLO + .10, T_V18A + .3); ne = t > T_LUZ
    pj(s, "hm", "hm17", f, dict(c=[(0, "k_contento"), (ab - .06, "k_susto"), (ab + .18, "k_contento"), (T_V17 + .05, "k_chulo"), (so + .05, "k_aburrido"), (tw(17, "hermano"), "k_sospecha"), (tw(17, "fregado"), "k_rabia"), (T_PLT + .12, "k_susto"), (T_PLO + .08, "k_hierve"), (T_V18A + .55, "k_deadpan"), (T_LUZ + .10, "k_maldad"), (T_DEC + .20, "k_pillo"), (T_V18 + .1, "k_guinio")],
        L=[(0, L), (ab - .3, (-.05, 1.30)), (ab, (.20, 1.02)), (T_V17, L), (so, (-.24, 1.14)), (T_PLT + .1, (-.36, 1.34)), (T_PLO, (-.28, 1.10)), (T_LUZ + .1, (-.16, 1.02)), (T_DEC + .1, (-.18, 1.56)), (T_V18 + .05, L)], R=[(0, R), (ab - .3, (.44, 1.40)), (ab, (.56, 1.16 + .05 * abs(me))), (T_V17, R), (so, (-.10 + .10 * fr, 1.16 + .05 * math.cos((t - so) * 15))), (T_PLT + .1, (.36, 1.36)), (T_PLO, (.28, 1.02)), (T_LUZ + .1, (.22, .92)), (T_DEC + .1, (.20, .80)), (T_V18 + .05, R)],
        le=[(0, 10), (ab, 5 + 2 * me), (T_V17, 8), (so, -4), (tw(17, "fregado"), 3), (T_PLT + .1, 7), (T_PLO, -6), (T_LUZ, 0), (T_DEC + .1, 4), (T_V18, 9)], lk=[(0, (.8, 0)), (ab + .15, (.4, .2)), (T_V17, (.6, 0)), (so, (-.2, -.6)), (tw(17, "hermano"), (-.9, 0)), (T_PLT + .1, (-.5, .9)), (T_PLO, (.2, .8)), (T_PLO + .2, (-.9, .1)), (T_V18A + .5, (-.1, 0)), (T_LUZ + .12, (-.3, .1)), (T_DEC, (.7, 0)), (T_DEC + .3, (0, 0)), (T_V18, (.8, 0))],
        ti=[(0, 0), (ab, -7 + 3 * me), (T_V17, 4), (so, 4), (tw(17, "hermano"), -7), (T_PLT + .1, 7), (T_PLO, -5 + tem * .5), (T_LUZ, 0), (T_DEC + .1, -7)], be=[(0, 26), (ab, 24), (T_V17, 10), (so, -20), (T_PLT, 0), (T_PLO, -40 + tem), (T_LUZ, 0), (T_DEC, 10)], imp=[(ab, -.12), (T_PLO, .09), (T_DEC + .1, .04)]), legs=lg if k > .05 else None, dentro=1, oL=dict(k="plato102", s=1.2) if visto(t, so - .1, T_LUZ + .05) else None, oR=dict(k="estropajo102", s=.95) if visto(t, so - .1, T_LUZ + .05) else None, pared=[60, -6, 1.05, .30] if not ne else None, gobo=gob(f, [(-.5, -.04), (.06, .5)], .42 * (1 - ss(T_LUZ - .1, T_LUZ, t)), .55, .3, 2.2))
    jb = T_V17 + .36; K = [(T_SW3, -59.4, -4.3), (ab - .02, -60.20, -4.05), (T_V17 - .02, -60.20, -4.05), (jb, -61.0, -3.2), (jb + .24, -61.50, -2.72), (T_V18 + .6, -61.50, -2.72)]; f, d, v, vx = camino(t, K); f[0] += round(-.05 * bz * (t >= ab) + .03 * me, 4); lg, w, b, k = anda("br", d, v, vx, 210, 170); L, R = bra(w, .22, .92, .16); st_ = t > jb + .02; pf = 40 * math.sin(t * 6.2); ri = abs(math.sin(t * 13)) * (visto(t, jb + .25, tw(17, "hermano")) or t > T_PLO)
    if st_: q = ss(jb, jb + .22, t); la = visto(t, T_PLT - .24, T_PLT + .3); lg = dict(hip=[0, round(250 * q - 20 * ri, 1)], L=[-10, round((-330 + pf) * q, 1)], R=[70, round((-360 - pf) * q, 1)], rotL=-20, rotR=20, kneeOut=.5)
    pt_ = tw(17, "no")
    c = pj(s, "br", "br16", f, dict(c=[(0, "k_llanto"), (ab - .06, "k_susto"), (ab + .16, "k_llanto"), (T_V17 - .02, "k_contento"), (jb + .2, "k_carcajada"), (tw(17, "hermano"), "k_orgullo"), (pt_ + .1, "k_pillo"), (T_PLT - .05, "k_burla"), (T_PLO + .1, "k_carcajada")], L=[(0, L), (ab - .3, (-.44, 1.42)), (ab, (-.54, 1.12)), (T_V17, L), (jb + .15, (-.36, 1.34)), (tw(17, "hermano"), (-.30, 1.30)), (T_PLT + .3, (-.34, 1.30))], R=[(0, R), (ab - .3, (.10, 1.30)), (ab, (-.18, 1.0 + .06 * abs(me))), (T_V17, R), (jb + .15, (.36, 1.34)), (tw(17, "hermano"), (.30, 1.30)), (T_PLT - .30, (-.20, 1.30)), (T_PLT - .02, (.62, 1.36)), (T_PLT + .4, (.34, 1.30))],
        le=[(0, -10), (ab, -6 - 2 * me), (T_V17, -8), (jb + .1, -4 + 3 * ri), (T_PLT - .3, -11), (T_PLT - .02, 9), (T_PLT + .4, -4 + 3 * ri)], lk=[(0, (-.8, 0)), (ab + .1, (-.3, .2)), (T_V17, (-.7, 0)), (jb + .2, (.2, .2)), (tw(17, "hermano"), (0, .2)), (pt_, (.8, 0)), (T_PLT + .2, (.9, .6)), (T_PLO + .1, (.4, .2))], ti=[(0, 0), (ab, 7 + 3 * me), (jb + .2, -7 + 5 * ri), (tw(17, "hermano"), -4), (pt_, 7), (T_PLT, -7), (T_PLO + .1, 6 + 5 * ri)], be=[(0, -24), (ab, -20), (jb + .1, 0), (T_PLT - .3, -40), (T_PLT, 40), (T_PLT + .4, 0)], imp=[(ab, -.12), (jb + .24, -.12)]), legs=lg, dentro=1, pared=[90, -10, 1.06, .28] if not st_ else None, gobo=gob(f, [(-.52, -.06), (.04, .5)], .38 * (1 - ss(T_LUZ - .1, T_LUZ, t)), .5, .3, 2.2), oR=dict(k="plato102", s=1.1) if visto(t, T_PLT - .5, T_PLT) else None)
    if st_: c["libre"] = [[-61.50, .8, -1.75, .32]]
    if visto(t, T_PLT, T_PLO): u = lin(T_PLT, T_PLO, t); s.ob.append(dict(k="plato", p=r3(arco(t, T_PLT, T_PLO, [-61.0, 1.75, -2.5], [-59.18, 3.42, -4.42], .30)), s=1.35, r=[round(.5 + 1.2 * math.sin(u * 9), 2), round(u * 14, 2), .2]))
    if t >= T_PLO: s.ob.append(dict(k="plato", p=r3([-59.18 + .04 * golpe(t, T_PLO, 5, 22), 3.42 + .10 * abs(golpe(t, T_PLO, 7, 18)), -4.42]), s=1.35, r=[round(.22 * golpe(t, T_PLO, 3, 24), 3), 0, round(.18 * golpe(t, T_PLO + .03, 3, 21), 3)]))
    if fri or t > so: 
        for j in range(4): u = (t * .8 + j * .27) % 1; s.ob.append(dict(k="polvo", p=r3([-58.95 + .3 * math.sin(j * 2 + t * 2), 1.35 + .5 * u, -3.75]), s=round(.10 + .05 * j, 2), o=round(.75 * (1 - u) * (1 - ss(T_LUZ - .1, T_LUZ, t)), 2), c="#ffffff"))
    sacude(s, ab, 7, 12, .35); sacude(s, jb + .24, 5, 12, .3); polvo(s, jb + .24, [-61.4, .75, -2.5], .4, 5, 90, .4, "#ffd8d0"); sacude(s, T_PLO, 4, 8, .25)
    if t > T_LUZ - .05:      # momento especial 2: media cara a oscuras cuando decide volver a salir
        q = ss(T_LUZ - .03, T_LUZ + .03, t) * (1 - ss(T_V18 + .05, T_V18 + .35, t)); x, y, _, _ = pr(CAM, [f[0] * 0 - 59.16, 1.52, -3.45]); s.fx.append(dict(t="mitad", x=round(x + kl(t, [(T_LUZ, 30), (T_DEC, 14), (T_V18, -26)]), 1), y=round(y, 1), ang=-14, a=round(.80 * q, 3)))
# ================= 18 · HACIA EL OTRO LADO =================
H18 = [(T_V18 + .45, -2.2, .35), (T_AGA - .12, -.55, .02), (T_AGA + .1, -.62, .0), (T_TI1, -.64, -.05), (T_TI1 + .18, -.74, -.05), (T_TI2, -.66, -.08), (T_TI2 + .18, -.78, -.08), (T_POP, -.70, -.10), (TOT, -.52, -.16)]
def final(t, s):
    if t < T_V18 + .35: return
    foot, d, v, vx = camino(t, H18); u = t - TOT; vu = t > T_POP; y = 0; P = poste(t); lg, w, b, k = anda("hm", d, v, vx, 190, 140); L, R = bra(w); ti = T_AGA - .05; p1 = visto(t, T_TI1, T_TI1 + .42) or visto(t, T_TI2, T_POP); w1 = math.sin(t * 70) * p1
    if t > ti: e_ = max(eo((t - T_TI1) / .15) * (1 - ss(T_TI1 + .25, T_TI1 + .5, t)), eo((t - T_TI2) / .15)); lg = dict(hip=[round(-60 * e_, 1), round(40 + 70 * e_ + 3 * w1, 1)], L=[round(-90 - 160 * e_, 1), 0], R=[round(110 + 80 * e_, 1), 0], rotL=0, rotR=0, kneeOut=.35)
    if vu: y = max(0, salto_y(u)); lg_ = kl(t, [(T_POP, [-250, 0, 190, 0, 0, 0, 0, .35]), (TOT, [-150, -60, 190, -230, -30, 30, 0, .8])]); lg = dict(hip=[0, lg_[6]], L=lg_[:2], R=lg_[2:4], rotL=lg_[4], rotR=lg_[5], kneeOut=lg_[7])
    g1 = kl(t, [(T_AGA, 1.62), (T_POP, 1.50), (TOT, 1.00)]); g2 = kl(t, [(T_AGA, 2.02), (T_POP, 1.92), (TOT, 1.46)]); hL, hR = [(0, L), (ti, anca(en_poste(*P, g1), 0))] if P else L, [(0, R), (ti - .06, anca(en_poste(*P, g2), 0))] if P else R; f0 = 1 - ss(0, .7, abs(u))
    c = pj(s, "hm", "hmF", foot, dict(c=[(0, "k_pillo"), (T_AGA - .1, "k_sospecha"), (T_AGA + .22, "k_guinio"), (T_TI1 - .06, "k_esfuerzo")], L=hL, R=hR, le=[(0, 9), (ti, 4), (T_TI1 - .12, 6), (T_TI1, -20 + w1), (T_TI1 + .36, -8), (T_TI2, -25 + w1), (T_POP + .02, -12)], lk=[(0, (.8, 0)), (T_AGA - .1, (.9, 0)), (T_AGA + .2, (0, 0)), (T_TI1 - .06, (-.6, .2)), (T_POP, (.3, .3))], ti=[(0, -5), (T_AGA, 8), (T_AGA + .25, -8), (T_TI1, 6), (T_TI2, -6), (T_POP, -4)], be=[(0, 26), (T_AGA, 10), (T_TI1, -40), (T_TI1 + .4, -10), (T_TI2, -46), (T_POP, -10)], imp=[(T_TI1, -.05), (T_TI2, -.06), (T_POP, .02)]), legs=lg, air=y, zBias=0, contra=round(.68 * f0, 3))
    c["libre"] = [x["q"] + [.13] for x in (st(t, hL), st(t, hR)) if isinstance(x, dict)]
    dormilon(t, s, T_V18 + .3, 999); terrones(t, s)
    for a, n in ((T_TI1, 5), (T_TI2, 8)): vuelan(s, a, [.02, .05, .1], [-.3, 2.0, .7], n, 95 + n, .75); polvo(s, a, [0, 0, .1], .5, 5, 97); sacude(s, a, 5, 10, .3)
# ================= CÁMARA =================
F0C = V8([.24, .10, 4.55], [.28, 2.16, 0], 65, 5); F0V = V8([.02, .01, -.10], [.02, -.10, 0], -1, -1.0)
f0c = lambda t: [a + b * t for a, b in zip(F0C, F0V)]      # deriva del fotograma 0: la misma antes de acabar que después de empezar
C2 = V8([-.10, .95, 4.6], [.02, 1.40, 0], 47.5, -3); C3 = V8([7.72, 1.05, 7.0], [7.72, 1.14, 0], 49, 3); C4 = V8([29.25, 1.15, 1.9], [28.98, 1.42, -3.0], 54.5, -4); C5 = V8([31.30, 1.35, 4.9], [31.32, 1.62, -2.6], 51.5, 3); C6 = V8([31.68, 1.42, 2.35], [31.70, 1.40, -2], 52.5, -3); C7 = V8([44.85, 1.95, 2.0], [44.95, 1.36, -1.8], 51.5, 3); C7M = V8([45.05, 1.95, .55], [44.95, .84, -1.45], 46, 1.5)
C8 = V8([60.0, .95, 5.0], [60.55, 1.12, -1.5], 53, 4); C9 = V8([99.75, .62, 4.35], [99.80, 1.24, 0], 53, -4); C10 = V8([99.98, .80, 4.9], [99.86, 1.34, 0], 52.5, 3); C11 = V8([100.85, .82, 4.15], [100.82, 1.02, -.6], 56, -3); CRE = V8([100.42, .34, 1.95], [100.62, .02, .45], 48, -2)
C12 = V8([288.6, 1.62, 1.3], [301, 2.95, -3.9], 46, 4); C12B = V8([297.9, 2.15, -5.0], [301.0, 2.06, -4.35], 50, -3); C12L = V8([298.0, 3.3, -5.0], [101.0, 1.7, .4], 7.0, 0); C13 = V8([303.3, 1.30, .3], [303.0, 1.42, -4.6], 48, 3); C14 = V8([303.5, 1.25, -.7], [303.45, 1.30, -5], 50, -3)
CP0 = V8([304.75, 1.30, -5.55], [305.30, 1.20, -6.74], 50, 0); C15A = V8([298.2, 1.5, -14.25], [301, 1.75, -14.3], 60, 1); C15 = V8([292.6, 1.25, -13.0], [300.6, 2.20, -14.35], 44, 3); C15B = V8([295.0, 1.45, -14.2], [299.0, 1.32, -14.55], 40, 1)
CS1 = V8([294.0, 2.2, -14.2], [294.35, 8.6, -14.25], 50, 0)      # mirando al cielo; al llegar arriba, el mismo cielo ya es el de la casa
def cielo_b(v, dst): return dst
C16A = V8([-60.3, 5.2, 6.6], [-60.3, 11.2, 6.22], 50, 0); C16 = V8([-60.2, 1.35, .9], [-60.55, 1.42, -4.2], 45, 0); C17 = V8([-60.35, 1.50, 2.6], [-60.42, 1.50, -3.5], 54.5, 3); C18A = V8([-59.40, 1.52, -1.35], [-59.22, 1.46, -3.45], 46, 2); C18 = V8([.10, .24, 4.95], [.05, 1.76, 0], 62, 4)
def emp(C, dp, dl_=(0, 0, 0), df=0, dr=0): return [C[0] + dp[0], C[1] + dp[1], C[2] + dp[2], C[3] + dl_[0], C[4] + dl_[1], C[5] + dl_[2], C[6] + df, C[7] + dr]
def planos():
    g2 = V8([.62, .16, 3.7], [.66, 1.34, 0], 59, -5); g3 = V8([-.9, .75, 4.4], [.62, 2.15, -5], 56, 4); g4 = V8([-30, 62, 54], [5, 0, -52], 58, -6); g5 = V8([.40, .86, 2.75], [.52, .34, 0], 55, 3)
    return [(-9, .1, f0c, {}), (.22, .95, dl(g2, emp(g2, (.16, .05, -.35), (.1, .05, 0)), .5, T_TOC), {}), (T_TOC - .22, .52, dl(g3, emp(g3, (-.05, .15, -.35)), T_TOC, T_SKY + .4), {}),
     (T_SKY, .80, dl(g4, emp(g4, (6, -5, -9), (2, 0, -6), -2, 3), T_SKY + .5, T_DIV + .3), dict(log=1)), (T_DIV, .66, dl(g5, emp(g5, (.02, -.12, -.42), (-.12, -.06, 0), -2, -1), T_DIV + .5, T_IDA), dict(log=1)),
     (T_IDA - .06, 1.25, dl(C2, emp(C2, (.04, -.03, -.30), (.02, -.02, 0)), T_IDA + .8, T_CRA), {}), (T_TAZ + .02, .55, dl(emp(C2, (.0, -.42, -1.0), (.08, -.42, 0), 1, 2), emp(C2, (.02, -.38, -1.1), (.10, -.34, 0), 1, 2), T_CRA, T_BUS), {}), (T_BUS - .06, .62, dl(emp(C2, (.42, -.05, -.15), (.38, .04, 0), 2, 1), emp(C2, (.36, 0, -.55), (.18, .02, 0), 1, 2), T_BUS + .4, T_V3 + .3), {}),
     (T_V3, 1.0, dl(C3, emp(C3, (.02, .02, -.6)), T_V3 + .8, T_SEL - .3), dict(ctr=([2.2, 1.0, 6.4], [6.0, 1.0, 7.6]))), (T_SEL - .40, .46, dl(emp(C3, (.42, .10, -3.15), (.38, .06, 0), -4, -2), emp(C3, (.40, .12, -3.4), (.36, .08, 0), -4, -1), T_SEL, T_SEL + .5), {}), (T_SEL + .22, .50, dl(emp(C3, (-.30, -.10, -1.3), (-.32, .0, 0), 0, -1), emp(C3, (-.34, -.1, -1.7), (-.4, .0, 0), 0, -2), T_SEL + .5, T_V4 + .3), {}),
     (T_V4, 1.05, dl(emp(C4, (0, 0, .25)), emp(C4, (.02, -.05, -.18)), T_V4 + .8, T_PAR), dict(ctr=([11, .50, 6.8], [25, .55, 7.2]))), (T_PAR - .30, .42, dl(emp(C4, (.42, .30, -.95), (.62, -.12, 0), -4, 6), emp(C4, (.40, .28, -.75), (.58, -.10, 0), -3, 6), T_PAR, T_PAR + .5), {}), (T_PAR + .42, .75, dl(emp(C4, (-.10, .10, .45), (-.1, 0, 0), 2, 6), emp(C4, (.12, .0, .10), (.16, 0, 0), 0, 7), T_PAR + 1, T_V5 + .3), {}),
     (T_V5, .95, dl(C5, emp(C5, (.05, 0, -.5), (.02, -.06, 0)), T_V5 + .7, T_V6 + .3), {}), (T_V6, .80, dl(C6, emp(C6, (.02, -.02, -.30), (.0, .03, 0), -1, 2), T_V6 + .7, T_CUE), {}),
     (T_V7, 1.0, dl(C7, emp(C7, (.06, -.05, -.22), (.0, 0, 0)), T_V7 + .8, T_MIR), dict(ctr=([34.5, 1.5, 5.6], [42, 1.7, 5.2]))), (T_MIR + .02, .60, dl(C7M, emp(C7M, (-.05, -.10, -.12), (.03, 0, .02)), T_MIR + .5, T_RIS), {}), (T_RIS - .36, .50, dl(emp(C7, (.06, -.22, -.35), (.10, -.06, 0), 0, -5), emp(C7, (.14, -.24, -.62), (.16, -.04, 0), -1, -4), T_RIS, T_QUE), {}), (T_QUE - .15, .55, dl(emp(C7, (.10, -.05, -.10), (-.02, -.04, 0), 0, 1), emp(C7, (.05, -.05, -.45), (-.02, -.02, 0), 0, 0), T_QUE + .3, T_MAP + .2), {}),
     (T_MAP, .62, dl(V8([45.03, 1.10, -.98], [45.027, .726, -1.089], 50, 0), V8([45.03, 1.02, -1.0], [45.027, .726, -1.089], 50, 0), T_MAP + .5, T_SW + .2), {}),
     (T_SW, 0, dl(V8([60, 38, -1.0], [60, 0, -11.0], 50, 0), V8([60, 32, -1.0], [60, 0, -10.0], 50, 0), T_SW, T_SW + .35), {}), (T_SW + .04, .86, dl(C8, emp(C8, (-.10, .0, -.25), (-.12, 0, 0), 0, -1), T_FOC + .4, T_DA), dict(log=1, g=(.12, 1))), (T_DA - .35, .8, dl(emp(C8, (-.05, -.2, -.6), (-.15, .06, 0), 0, -7), emp(C8, (.35, -.15, -.7), (.10, .06, 0), 0, -7), T_DA + .3, T_TO8), {}), (T_TO8 - .1, .75, dl(emp(C8, (.8, .10, .10), (.65, .10, 0), 1, -4), emp(C8, (1.6, .15, .2), (1.45, .10, 0), 1, -5), T_TO8 + .5, T_V9 + .2), {}),
     (T_V9, 1.0, dl(C9, emp(C9, (.02, -.02, -.12)), T_V9 + .9, T_SIE), dict(ctr=([70, 1.3, 6.4], [90, 1.0, 6.2]))), (T_SIE - .22, .50, dl(emp(C9, (.12, -.28, -.75), (.12, -.30, 0), 0, 2), emp(C9, (.10, -.20, -.70), (.10, -.10, 0), 0, 2), T_SIE + .1, T_ENC + .3), {}), (T_ENC + .16, .70, dl(emp(C9, (.02, .10, -.55), (.04, .10, 0), 0, 3), emp(C9, (-.10, .08, -.25), (-.06, .08, 0), 0, 1), T_ENC + .7, T_TUG), {}),
     (T_TUG - .20, .70, dl(emp(C10, (.10, -.10, -.1), (.16, 0, 0), 1, -5), emp(C10, (0, 0, -.35), (.0, 0, 0), 0, -1), T_TUG + .4, T_EXT), {}), (T_EXT - .02, .60, dl(emp(C10, (.28, -.05, -.3), (.36, .02, 0), 1, 0), emp(C10, (.24, 0, -.5), (.32, .0, 0), 0, 0), T_EXT + .5, T_SIL), {}), (T_SIL - .16, .50, dl(emp(C10, (.05, -.34, -1.6), (.10, -.52, 0), 0, -2), emp(C10, (.0, -.30, -1.5), (.05, -.46, 0), 0, -2), T_SIL + .2, T_POL), {}), (T_POL - .12, .70, dl(emp(C10, (-.38, .02, -.25), (-.26, .0, 0), 0, 0), emp(C10, (-.55, .02, -.35), (-.5, .0, 0), 1, 1), T_POL + .5, T_FUE), {}),
     (T_V11 - .06, .95, dl(C11, emp(C11, (.02, .02, -.28), (.02, 0, 0), 0, 1), T_V11 + .8, T_REG), {}), (T_REG, .58, dl(CRE, emp(CRE, (.06, -.05, -.18), (.08, 0, 0), 0, 1), T_REG + .5, T_RUN + .2), {}),
     (T_RUN, 1.62, dl(C12B, emp(C12B, (.40, -.05, .10), (0, .0, 0), -1, 2), T_RUN + 1.4, T_PAN), dict(ctr=([150, -.55, 2.4], [282, -.35, 2.6]), g=(0, .92), fov=16)),
     (T_PAN, .86, dl(C12L, emp(C12L, (0, 0, 0), (0, .1, 0), -.7), T_PAN + .7, T_LAP + .2), dict(vu=-1, g=(0, .86))), (T_LAP - .05, .50, dl(V8([297.9, 2.7, -4.6], [250, 1.2, 1.5], 50, -2), V8([297.6, 2.3, -3.6], [250, 1.6, 2.0], 52, -4), T_LAP + .4, T_V13 + .4), {}),
     (T_V13, .92, dl(C13, emp(C13, (-.02, .02, -.55), (-.05, 0, 0), 0, -1), T_V13 + .8, T_V14), dict(vu=1, ctr=([297.2, 1.9, 1.4], [301.0, 1.5, 2.2]))), (T_V14, .75, dl(C14, emp(C14, (.0, .0, -.35), (.02, .04, 0), -1, 2), T_V14 + .6, T_NEG), {}), (T_NEG - .06, .56, dl(CP0, emp(CP0, (.06, 0, -.14)), T_NEG + .4, T_SW2), {}),
     (T_SW2, 0, dl(C15A, emp(C15A, (-.25, 0, 0)), T_SW2, T_SW2 + .3), {}), (T_ABR - .04, 1.0, dl(C15, emp(C15, (.35, .03, -.12), (0, -.05, 0), 0, -1), T_ABR + .8, T_CIN), {}), (T_CIN - .10, .62, dl(C15B, emp(C15B, (.25, .02, -.02), (.0, .02, .02), 0, 0), T_CIN + .5, T_CIE), {}), (T_CIE, .47, lambda t: CS1, {}),
     (T_SW3, 0, lambda t: C16A, {}), (T_SW3 + .0, .74, dl(C16, emp(C16, (.02, .02, -.35), (.02, .0, 0), -1, 0), T_SW3 + .6, T_V17), {}), (T_V17 - .05, .80, dl(C17, emp(C17, (.02, .0, -.45), (.05, .02, 0), 0, -1), T_V17 + .7, T_PLT), {}), (T_PLT + .02, .55, dl(emp(C17, (.45, .15, -.75), (.60, .42, 0), 0, -4), emp(C17, (.50, .12, -.95), (.66, .36, 0), 0, -4), T_PLO, T_V18A + .2), {}),
     (T_V18A, .62, dl(C18A, emp(C18A, (.02, -.02, -.30), (0, .03, 0), -2, -2), T_V18A + .5, T_V18), {}), (T_V18, 1.05, dl(C18, emp(C18, (.02, -.04, -.18), (-.06, .05, 0), 0, 0), T_V18 + .9, T_TI2), dict(ctr=([-57.2, 1.4, 6.6], [-12, .8, 6.4]))), (T_TI2 - .02, TOT - T_TI2 + .02, lambda t: f0c(t - TOT), {})]
_PL = planos(); assert all(a[0] <= b[0] + 1e-6 for a, b in zip(_PL, _PL[1:])), [(round(a[0], 2), round(b[0], 2)) for a, b in zip(_PL, _PL[1:]) if a[0] > b[0]]
def cam_t(t):
    v = camara(t, _PL); u = t if t < TOT / 2 else t - TOT; k = min(1, abs(u) / 1.0) * (0 if visto(t, T_PAN + .3, T_LAP + .2) else 1); return [v[0] + .016 * N(t * 1.3, 1) * k, v[1] + .012 * N(t * 1.1, 5) * k, v[2]] + [v[3] + .012 * N(t * 1.2, 7) * k, v[4] + .012 * N(t * .9, 9) * k, v[5]] + v[6:]
# ================= UN FOTOGRAMA =================
class S_: pass
def frame(i, t=None):
    global CAM
    t = i / FPS if t is None else t; s = S_(); s.t = t; s.i = i; s.ch, s.fx, s.bg, s.ob, s.ex, s.pos, s.rot, s.sc = [], [], [], [], {}, {}, {}, {}; CAM = cam_t(t); mundo(t, s); terr_ = None
    gancho(t, s); dormilon(t, s, -1, T_DES); amanece(t, s); vaca(t, s); casa(t, s); general(t, s); focos(t, s); guardia(t, s); pasmados(t, s); hermano(t, s); puerta(t, s); hogar(t, s); final(t, s)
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
