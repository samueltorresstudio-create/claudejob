# escenas109_c.py — (lo carga escenas109.py) MITAD C: frases 18-22, una sola toma. El viaje se rebobina, se repite con el costado de cristal (12 baches, 12 sacudidas) y acaba en el puesto. Todo atado a la voz; nombres globales en _c.
import camino109 as c9
W_c = lambda l, w, k=0, fin=False: tw(l, w, k, fin)
mz_c = lambda a, b, u: a + (b - a) * u
# ================= MOMENTOS =================
T_VER_c = W_c(18, "verdad"); T_CRI_c = T_C2 + .16      # el costado se hace cristal
T_R0_c = T_C2 + .34; T_BAC_c = W_c(19, "bache") + .03; T_R1_c = min(ini(19) + .24, T_BAC_c - .40)      # el viaje se rebobina entre estos dos
T_PAT_c = W_c(19, "patatas"); T_COL_c = W_c(19, "colaban"); T_DEB_c = W_c(19, "debajo"); T_MAL_c = W_c(19, "maleta"); T_SUB_c = W_c(19, "subiendo"); T_CUA_c = ini(20); T_COR_c = W_c(20, "corría"); T_DES_c = W_c(20, "desenterraba"); T_F20_c = ult(20)
H_c = [T_BAC_c, W_c(19, "patatas") + .12, W_c(19, "colaban", 0, True) - .10, W_c(19, "maleta") - .10, W_c(19, "maleta") + .56, T_SUB_c + .02]      # hora de cada sacudida: las seis primeras, casi una a una
_a, _b = H_c[-1], T_DES_c + .30; H_c += [_a + (_b - _a) * f for f in (.215, .405, .575, .73, .87, 1.0)]      # las seis últimas, cada vez más seguidas
T_PARA_c = T_F20_c + .34      # el camión, quieto en el puesto
T_CIE_c = T_PARA_c - .10      # el costado se cierra
T_V21_c = ini(21); T_BA2_c = W_c(21, "baches"); T_SAR_c = W_c(21, "sargento"); T_F21_c = ult(21); T_V22_c = ini(22); T_HAB_c = W_c(22, "hablar"); T_SON_c = W_c(22, "son"); T_MEJ_c = W_c(22, "mejores"); T_AGE_c = W_c(22, "agentes"); T_F22_c = ult(22)
# ================= EL CAMIÓN =================
XP_c = 146.0
_off = lambda k: 1.95 + .55 - (1.95 + 2.42) * ss(5, 10, k)      # al principio manda la rueda de atrás (la que se ve debajo de la maleta); al final, con el camión entero, la de delante
XB_c = [g + _off(k) for k, g in enumerate(c9.GORDOS)]
KX_c = [(H_c[0], XB_c[0])] + list(zip(H_c[1:], XB_c[1:])) + [(T_PARA_c, XP_c)]
X0_c = XB_c[0] - 2.6
def suav7_c(u): u = max(0, min(1, u)); return u * u * u * (u * (6 * u - 15) + 10)
def xc_c(t):
    if t <= T_R0_c: return XP_c
    if t < T_R1_c: return mz_c(XP_c, X0_c, mz_c(suav7_c(lin(T_R0_c, T_R1_c, t)), ss(T_R0_c, T_R1_c, t), .7))
    return kl(t, [(T_R1_c, X0_c)] + KX_c)
vx_c = lambda t: (xc_c(t + .02) - xc_c(t - .02)) / .04
def u_c(t):      # altura de la maleta: 0 fondo … 1 arriba
    if t < T_R0_c: return 1.0
    if t < H_c[0]: return round(max(0, 1 - lin(T_R0_c + .02, T_R1_c - .06, t) ** .9), 4)
    k = max(j for j in range(12) if H_c[j] <= t); D = min(.92, (H_c[k + 1] - H_c[k]) if k < 11 else .52); return round((k + lin(H_c[k], H_c[k] + D, t)) / 12, 4)
def bote_c(t):      # (susp, dy, cabeceo) de más en cada bache: se hunde, salta y se asienta
    su = dy = ca = 0
    for k, h in enumerate(H_c):
        q = t - h; f = .8 + .05 * k
        if -.12 < q < 0: su -= .06 * f * math.sin(pi * (q + .12) / .24) ** 2
        elif 0 <= q < 1.2: e = math.exp(-5.5 * q); su += f * (.10 * math.sin(13.5 * q) - .06 * math.cos(13.5 * q)) * e; ca += f * (-.055 if k < 7 else .045) * math.sin(12 * q) * math.exp(-5 * q)
    fr = lin(T_PARA_c - .60, T_PARA_c - .15, t); ca -= .055 * ss(0, 1, fr) * (1 - ss(T_PARA_c - .06, T_PARA_c + .14, t)); q = t - T_PARA_c
    if q > .05: ca += .035 * math.exp(-5 * (q - .05)) * math.sin(13 * (q - .05))
    return max(-.08, min(.10, su)), dy, ca
def ysm_c(x, r=9): return sum(c9.caminoY(x + i * r / 9) for i in range(-9, 10, 1)) / 19
reb_c = lambda t: ss(T_R0_c, T_R0_c + .12, t) * (1 - ss(T_R1_c - .16, T_R1_c + .12, t))      # 1 mientras se rebobina
def ycam_c(t): x = xc_c(t); w = reb_c(t); return ysm_c(x) * (1 - w) + (ysm_c(x, 27) * w if w > 0 else 0)
def camion_c(t):
    x = xc_c(t); su, dy, ca = bote_c(t); w = reb_c(t); k = c9.camion(x, dy=dy, cab=ca)
    if w > 0: q = c9.camion(x, suave=9); k["cab"] = round(mz_c(k["cab"], .5 * q["cab"], w), 5); k["bal"] = round(mz_c(k["bal"], .5 * q["bal"], w), 5); k["p"][1] = round(mz_c(k["p"][1], ysm_c(x, 27), w), 4)      # al rebobinar va como por un raíl: a esa velocidad los baches solo serían un tembleque
    k["susp"] = round(su, 4); return k
def mundo_c(t, s):
    k = camion_c(t); v = vx_c(t); e = s.ex; u = u_c(t)
    k["corte"] = round(ss(T_CRI_c, T_CRI_c + .30, t) * (1 - ss(T_CIE_c, T_CIE_c + .45, t)), 3); k["maleta"] = u; e["carga"] = dict(u=u)
    k["polvo"] = round(min(2, abs(v) / 11 + 1.1 * hop(lin(T_PARA_c - .5, T_PARA_c + .5, t))), 3)
    for h in H_c:
        if h <= t < h + .55: k["salta"] = round(lin(h, h + .55, t), 3)
    e.update(camion=k, patrulla=dict(p=[156.6, -.03, 15.4], ry=1.5708, luces=1), puesto=1, conos=1, barrera=1, sinBalas=1, ovejas=1, sabana=1)
    if t > T_V22_c + .1: x2 = kl(t, [(T_V22_c, 96), (T_SON_c, 108), (TOT, 130.5)]); c2 = c9.camion(x2); c2["polvo"] = 1; e["camion2"] = c2
    s.cam9 = k
FC.append(mundo_c)
# ================= CÁMARA: siempre atada al camión =================
try: _f0 = vista_a(0); _s0 = KS_a[0][1:]      # el primer plano del vídeo, tal como esté: el último acaba en el mismo sitio respecto al sargento
except Exception: _f0 = [9.6, 4.7, 13.4, 4.0, 1.1, 4.4, 54]; _s0 = (5.1, 6.3)
SG_c = (149.15, 18.95); SF_c = (151.25, 20.05)      # el sargento junto al morro y donde da el alto
_az = c9.caminoZ(XP_c)
_d0 = [_f0[3 + j] - _f0[j] for j in range(3)]; _n0 = 9 / math.sqrt(sum(v * v for v in _d0)); _pf = [_f0[0] - _s0[0] + SF_c[0] - XP_c - .32, _f0[1] + .03, _f0[2] - _s0[1] + SF_c[1] - _az + .20]
FIN_c = tuple(_pf + [_pf[j] + _d0[j] * _n0 for j in range(3)] + [_f0[6]])
KR_c = [      # hora, sitio y mirada respecto al camión (x, alto sobre el suelo, z), lente
    (T_C2 - .3, (.35, 1.70, 9.6, .30, 1.62, 1.2, 48)),
    (T_R0_c + .02, (.20, 1.70, 9.5, .16, 1.58, 1.2, 48)),
    (T_R1_c, (-.90, 1.80, 9.6, -.95, 1.25, 1.0, 48)),
    (H_c[1] - .15, (-1.10, 1.62, 7.7, -1.10, 1.08, 1.0, 47)),
    (H_c[2] + .30, (-1.12, 1.62, 7.7, -1.10, 1.08, 1.0, 47)),
    (H_c[5], (-.30, 1.90, 10.2, -.90, 1.40, 1.0, 48)),
    (T_COR_c, (6.2, 1.75, 12.4, .05, 1.95, .3, 48)),
    (T_DES_c + .30, (5.4, 2.05, 10.0, -.25, 2.12, .3, 48)),
    (T_PARA_c + .35, (5.2, 1.45, 10.4, 1.50, 1.48, 2.2, 48)),
    (T_V22_c + .1, (5.4, 1.52, 10.4, 1.62, 1.50, 2.2, 48)),
    (T_SON_c - .05, (5.9, 1.75, 10.6, 1.90, 1.50, 2.2, 48)),
    (TOT + .25, FIN_c)]
def kick_c(t): return sum((.030 + .004 * k) * math.exp(-8 * (t - h)) * math.sin(24 * (t - h)) for k, h in enumerate(H_c) if 0 <= t - h < .7)
def cam_c(t):
    q = kl(t, KR_c); x = xc_c(t); y = ycam_c(t); z = c9.caminoZ(x); k = kick_c(t)
    return V8((x + q[0], y + q[1] + k, z + q[2]), (x + q[3], y + q[4] + .55 * k, z + q[5]), q[6], .5 * k)
PLC.append((T_C2, 0, cam_c, {}))
def dentro_c(p, m=.25): a = pr(CAM, [p[0], p[1] + 1, p[2]]); return a[2] > 1 and -m * 1080 - a[3] < a[0] < 1080 * (1 + m) + a[3]
# ================= EL LADRÓN: señala el fondo, conduce cantando, sale despedido y acaba sentado en el escalón =================
T_SAL_c = T_PARA_c - .14; T_SEN_c = T_SAL_c + .46; T_GOL_c = T_SEN_c + .62      # sale, se sienta, y una patata le cae en la cabeza
def ladron_c(t, s):
    k = s.cam9; A = T_SEN_c
    if t < T_SAL_c:
        f = c9.punto(k, [1.80, .67, .80])
        if not dentro_c(f): return
        ca = vaiv(t, H_c[4], T_PARA_c - .42, (1, -1), .25)
        c = pj(s, "la", "la_c", f, dict(rap=1.3, c=[(0, "k_espanto"), (T_R1_c, "k_guapo"), (H_c[6] - .1, "k_carcajada"), (T_PARA_c - .42, "k_espanto")],
            L=[(0, (-.62, 1.40, 0)), (T_C2 + .06, (-.86, 1.02, 0)), (T_C2 + .24, (-.78, 1.12, 0)), (T_C2 + .36, (-.90, .98, 0)), (T_R1_c, (-.46, 1.05)), (H_c[5], (-.72, 1.62, 0)), (H_c[6] + .1, (-.78, 1.30, 0)), (H_c[7] + .1, (-.70, 1.74, 0)), (H_c[8] + .1, (-.80, 1.28, 0)), (H_c[9] + .1, (-.68, 1.80, 0)), (T_PARA_c - .42, (-.50, 1.20))],
            R=[(0, (.40, 1.12)), (T_R1_c, (.40, 1.02)), (H_c[7], (.76, 1.56, 0)), (H_c[8], (.42, 1.06)), (H_c[10], (.72, 1.66, 0)), (T_PARA_c - .42, (.42, 1.10))],
            le=[(0, -3), (T_C2 + .05, -10), (T_R1_c, 0)] + [(a, 6 * q) for a, q in ca] + [(T_PARA_c - .42, 14)], lk=[(0, (-.3, -.2)), (T_C2 + .05, (-.8, -.6)), (T_R1_c, (.3, 0)), (H_c[6], (0, 0)), (T_PARA_c - .42, (.9, 0))], ti=[(0, 0), (T_C2 + .05, -8), (T_R1_c, 0)] + [(a, -9 * q) for a, q in ca] + [(T_PARA_c - .42, 10)], imp=[(h, .06) for h in H_c] + [(T_C2 + .36, -.04)]),
            legs=dict(hip=[0, 0], L=[0, 0], R=[0, 0], kneeOut=.2), H=1.22, sinP=1, somP=0, noContacto=1, rot=round(math.degrees(k["cab"]), 2), zBias=0, gs=-1 if t < T_R1_c else 1, cad=round(24 * math.sin(t * 9), 1), oL=O("dedo", 1, 236) if t < T_R0_c + .3 else None)
        encima(s, c, "L", .6, .02); return
    u = lin(T_SAL_c, T_SEN_c, t); esc = c9.punto(k, [1.44, 0, 1.42]); a = c9.punto(k, [1.80, .67, .80]); q = ss(0, 1, u)
    f = [mz_c(a[0], esc[0], q), mz_c(a[1], c9.suelo(esc[0], esc[2]), u ** 1.7) + .60 * 4 * u * (1 - u), mz_c(a[2], esc[2], eo(u, 2))]; se = sent("la", .50); r = N(t * 1.3, 3); rb = golpe(t, A, 7, 20)
    lg = dict(hip=[round(8 * r * ss(.9, 1, u), 1), round(mz_c(-30, se["hip"][1], ss(.45, 1, u)) + 26 * rb, 1)], L=[round(mz_c(-150, -30, u), 1), round(mz_c(-190, 0, u), 1)], R=[round(mz_c(150, 30, u), 1), round(mz_c(-120, 0, u), 1)], rotL=round(mz_c(30, -8, u), 1), rotR=round(mz_c(-30, 8, u), 1), kneeOut=.55)
    G = T_GOL_c
    c = pj(s, "la", "la_c", f, dict(rap=1.3, c=[(0, "k_espanto"), (A + .14, "k_triste"), (T_HAB_c + .1, "k_preocupado"), (T_SON_c + .1, "k_triste")], L=[(0, (-.62, 1.65)), (A - .06, (-.52, .60)), (A + .30, (-.28, .56)), (G + .03, (-.56, 1.08)), (G + .13, (-.42, 1.62)), (G + .62, (-.52, 1.05)), (G + .74, (-.28, .56)), (T_V22_c + .3, (-.20, .90)), (T_SON_c + .3, (-.28, .56))], R=[(0, (.62, 1.60)), (A - .06, (.52, .60)), (A + .34, (.28, .56)), (T_SON_c + .1, (.18, .92))],
        le=[(0, 9), (A, -7), (A + .22, 2), (G, 5), (G + .3, -3), (T_V22_c, 4), (T_SON_c, -4)], lk=[(0, (.6, -.3)), (A + .2, (0, -.5)), (G + .10, (-.3, .5)), (T_BA2_c + .35, (-.8, .3)), (T_V22_c + .05, (.8, .3)), (T_SON_c + .2, (0, -.6))], ti=[(0, -10), (A, 8), (A + .3, -5), (G, 9), (G + .28, -5), (T_BA2_c + .35, -8), (T_V22_c + .1, 7), (T_SON_c + .3, -8)], imp=[(A, -.14), (G, -.10), (T_SON_c + .3, -.05)]),
        legs=lg, H=round(mz_c(1.22, 1.46, ss(0, .5, u)), 3), rot=round(-14 * hop(u), 1), somP=0 if u < .8 else None, noContacto=1 if u < 1 else None, zBias=round(mz_c(.42, .30, ss(.4, .8, u)), 3), corte=round(mz_c(c9.punto(k, [1.79, 1.712, 1.08])[1], -.6, ss(.12, .50, u)), 4) if u < .5 else None, gs=-1, cad=round(26 * math.sin((t - T_SAL_c) * 11) * math.exp(-(t - T_SAL_c) * 1.5), 1))
    # las gafas de sol salen volando con el frenazo
    y = t - T_SAL_c; w = min(y, .75); s.ch.append(ob("gaf_c", "gafasol", [a[0] + .20 + .45 * w, max(.04, 2.05 + 2.0 * w - 5.6 * w * w), 17.6 + 2.0 * w], 1.46, 490 * w, pat=0))
FC.append(ladron_c)
# ================= EL FRENAZO: polvo y patatas que saltan de la caja, ruedan y se quedan delante =================
PAT_c = [(-.9, 19.6, 146.4), (-.2, 21.6, 147.4), (.3, 19.5, 146.9), (-1.6, 23.0, 149.0), (.6, 22.6, 150.2), (.1, 23.7, 149.7), (-.6, 20.6, 146.3), (.7, 20.3, 148.9), (.4, 24.2, 150.6), (-1.2, 23.4, 148.1)]
def frena_c(t, s):
    for j, (lx, z1, x1) in enumerate(PAT_c):
        t0 = T_PARA_c - .34 + .035 * j; y = t - t0
        if y < 0: continue
        z0 = 17.2; x0 = xc_c(t0) + lx; tc = .74 + .05 * (j % 3); vy = (.05 - 2.75 + 4.9 * tc * tc) / tc; k = min(1, y / tc); r = eo(lin(tc, tc + .85, y), 2); xa, za = mz_c(x0, x1, .72), mz_c(z0, z1, .70)
        h = 2.75 + vy * y - 4.9 * y * y if y < tc else .05 + .22 * (1 - .2 * (j % 3)) * hop(lin(tc, tc + .30, y)) + .05 * hop(lin(tc + .30, tc + .44, y)); p = [mz_c(x0, xa, k) + (x1 - xa) * r, h, mz_c(z0, za, k) + (z1 - za) * r]
        s.ch.append(ob("pat%d_c" % j, "patata", [p[0], p[1] - .03, p[2]], 2.3, (520 * k + 700 * r) * (1 if x1 > x0 else -1) + 40 * j, v=j % 4)); polvo(s, t0 + tc, [xa, .0, za], .16, 4, 60 + j, .4, "#e2c79c", .5)
    y = t - T_GOL_c + .42      # la última: rueda por el techo de la cabina y le cae en la cabeza
    if y > 0:
        hx, hz = 147.44, 17.62
        if y < .42: p = [hx - .10 + .10 * y / .42, 2.95 - .95 * (y / .42) ** 2, hz]
        else: w = y - .42; v = min(w, .80); p = [hx + .95 * v, max(.05, 2.0 + 2.1 * v - 4.9 * v * v) if w < .8 else .05, hz + 1.3 * v + .25 * eo(lin(.8, 1.4, w))]; p[0] += .35 * eo(lin(.8, 1.4, w))
        s.ch.append(ob("patC_c", "patata", [p[0], p[1] - .03, p[2]], 2.3, 700 * y if y < 1.8 else 1260, v=2, zBias=.6))
    b = []      # la polvareda del frenazo
    for j in range(16):
        t0 = T_PARA_c - .62 + .045 * j; y = t - t0; d = 1.15
        if 0 <= y < d: u = y / d; q = H(j, 71); x = xc_c(t0) + (-1.95 if j % 2 else 2.42) - .4 + 1.3 * eo(u) * (.4 + q); b.append([round(x, 3), round(.15 + .75 * eo(u) * (.5 + H(j, 72)), 3), round((15.0 if j % 4 < 2 else 17.0) + .3 * q, 3), round(.35 + 1.0 * eo(u), 3), round(.55 * min(1, u * 6) * (1 - u) ** 1.4, 3)])
    if b: s.fx.append(dict(t="vapor92", b=b, col="238,214,172", col2="222,192,146"))
FC.append(frena_c)
# ================= SARGENTO: ni se inmuta =================
KS_c = [(0,) + SG_c, (T_MEJ_c - .05,) + SG_c, (T_F22_c + .12,) + SF_c, (99,) + SF_c]
def sargento_c(t, s):
    f, d, v, vx = camino(t, KS_c) 
    if t < T_R1_c or not dentro_c(P3(f)): return
    A = T_SEN_c; est = 3; com = visto(t, T_BA2_c + .10, T_F21_c + .04); lg, w, b, k = anda("sa", d, v, vx, 200, 90); lg = lg if k > .08 else None; alto = T_F22_c - .16
    pj(s, "sa", "sa_c", P3(f), dict(rap=1.15, c=[(0, "k_tranquila"), (T_C2 + .30, "k_pille"), (H_c[3], "k_tranquila"), (T_BA2_c + .06, "k_come"), (T_F21_c + .06, "k_tranquila"), (T_F22_c, "k_pille")], b=[(T_V22_c, T_HAB_c + .34), (T_SON_c, T_F22_c)],
        L=[(0, (-.44, .78)), (T_C2 + .1, (-.60, 1.10)), (H_c[3], (-.44, .76)), (A + .1, (-.50, .82)), (T_V22_c + .02, (-.60, 1.10)), (T_HAB_c + .18, (-.46, .80)), (T_SON_c + .02, (-.70, 1.14)), (T_MEJ_c + .10, (-.50, .84)), (alto - .12, (-.46, 1.00)), (alto, (-.60, 1.74, 0))], R=[(0, (.52, .94)), (T_BA2_c + .06, (.20, .92)), (T_F21_c + .06, (.54, .94)), (T_HAB_c, (.56, 1.02)), (T_SON_c, (.50, .88))],
        le=[(0, 2), (T_PARA_c - .2, -3), (T_BA2_c, 3), (T_V22_c, -2), (T_SON_c, -6), (T_MEJ_c, 3), (alto, -5)], lk=[(0, (-.5, 0)), (T_C2 + .2, (-.7, -.2)), (H_c[3], (-.8, 0)), (T_PARA_c + .3, (0, .1)), (T_BA2_c + .06, (.2, 0)), (T_F21_c + .06, (-.7, .1)), (T_HAB_c + .1, (0, 0)), (T_SON_c - .1, (-.95, .1)), (T_MEJ_c + .25, (0, 0)), (alto, (-.7, .3))],
        ti=[(0, 3), (T_C2 + .3, -4), (T_PARA_c - .2, 3), (T_V22_c, -7), (T_V22_c + .20, 7), (T_HAB_c, -6), (T_HAB_c + .22, 0), (T_SON_c, 5), (T_MEJ_c, -4), (alto, 5)], imp=[(T_PARA_c, .02), (T_V22_c + .05, -.03), (alto + .04, .05)]),
        legs=lg, gaf=round(7 * math.sin(t * 5.5) * (.4 + .6 * math.exp(-max(0, t - T_PARA_c) * 1.2)), 1), oR=O("helado", .95, -24 if com else 6, est=est))
FC.append(sargento_c)
# ================= COMPAÑERO: la pala al hombro =================
def companero_c(t, s):
    K9 = [(0, 146.10, 18.15), (T_PARA_c - .42, 146.10, 18.15), (T_PARA_c - .05, 145.85, 18.50), (T_V21_c + .35, 145.85, 18.50), (T_V21_c + .85, 146.15, 18.40), (99, 146.15, 18.40)]; f, d, v, vx = camino(t, K9)
    if t < T_R1_c or not dentro_c(P3(f)): return
    lg, w, b, k = anda("co", d, v, vx, 150, 110); lg = lg if k > .08 else None
    pj(s, "co", "co_c", P3(f), dict(rap=1.2, c=[(0, "k_sorpresa"), (T_PARA_c - .4, "k_histerico"), (T_PARA_c + .15, "k_preocupado"), (T_V22_c + .3, "k_sorpresa"), (T_SON_c + .2, "k_admira")], b=[(T_V21_c, T_F21_c)],
        L=[(0, (-.24, 1.02)), (T_PARA_c - .4, (-.28, 1.14)), (T_PARA_c + .1, (-.24, 1.00)), (T_SAR_c, (-.25, 1.05))], R=[(0, (.28, .80)), (T_PARA_c - .4, (.58, 1.50)), (T_PARA_c + .15, (.46, 1.00)), (T_V21_c + .30, (.62, 1.36)), (T_V21_c + .62, (.40, .96)), (T_BA2_c, (.66, 1.20)), (T_SAR_c + .05, (.42, .86)), (T_V22_c + .3, (.36, .78)), (T_SON_c + .3, (.24, 1.12))],
        le=[(0, 0), (T_PARA_c - .4, 10), (T_PARA_c + .1, 0), (T_V21_c + .3, -5), (T_BA2_c, -8), (T_SAR_c, -3), (T_V22_c + .3, 3), (T_SON_c + .3, -4)], lk=[(0, (.5, 0)), (T_PARA_c - .1, (.8, 0)), (T_V21_c + .15, (-.9, -.1)), (T_SAR_c - .05, (.9, -.2)), (T_SON_c + .4, (-.9, .1))],
        ti=[(0, 0), (T_PARA_c - .4, 9), (T_V21_c, -5), (T_BA2_c, -9), (T_SAR_c, 7), (T_V22_c + .3, -4), (T_SON_c + .3, 6)], imp=[(T_PARA_c - .38, .06), (T_V21_c + .02, -.04), (T_BA2_c, -.04), (T_V22_c + .32, .04)]),
        legs=lg, nuez=round(math.sin(t * 7), 2) if visto(t, T_V22_c, T_SON_c) else None, oL=O("pala", .74, 160, ag=420), somP=None)
FC.append(companero_c)
