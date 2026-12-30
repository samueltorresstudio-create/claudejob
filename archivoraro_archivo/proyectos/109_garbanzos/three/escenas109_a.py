# escenas109_a.py — (lo carga escenas109.py con exec) PARTE A, frases 1-8, de 0 s a T_C1, UNA sola toma: el control de carretera. Rellena FA y PLA. Todo nombre propio acaba en _a.
# Recorrido: el camión sale de la barrera (x −1), pasa, se para ante los conos (x 10,3) y gira por el camino viejo. El sargento va paseando de la barrera al último cono; el compañero, de la barrera a la caja y a los conos.
import camino109 as c_a
# ================= MOMENTOS =================
ESC_a, SAB_a, LLE_a, JOY_a, BAJ_a, DIE_a, KIL_a, PAT_a, F1_a = tw(1, "escapar"), tw(1, "sabiendo"), tw(1, "llevaba"), tw(1, "joyas"), tw(1, "bajo"), tw(1, "diez"), tw(1, "kilos"), tw(1, "patatas"), ult(1)
V2_a, COM_a, TIE_a, PAL_a, MAN_a, F2_a = ini(2), tw(2, "compañero"), tw(2, "tiene"), tw(2, "pala"), tw(2, "mano"), ult(2)
V3_a, QUE3_a, VA3_a, F3_a = ini(3), tw(3, "que"), tw(3, "va"), ult(3)
V4_a, SAR4_a, CON4_a, HEL_a, F4_a = ini(4), tw(4, "sargento"), tw(4, "con"), tw(4, "helado"), ult(4)
V5_a, FTR_a, QUE5_a, SAC_a, EL5_a, F5_a = ini(5), tw(5, "tranquilo", 0, True), tw(5, "que"), tw(5, "saca"), tw(5, "él"), ult(5)
V6_a, JO6_a, DEL_a, SCR_a, PA6_a, SON_a, DOS_a, DIA_a, F6_a = ini(6), tw(6, "joyas"), tw(6, "delito"), tw(6, "sacarlas"), tw(6, "pala"), tw(6, "son"), tw(6, "dos"), tw(6, "días"), ult(6)
V7_a, COR_a, AUT_a, FAU_a, Y7_a, MDA_a, CAM_a, VIE_a, F7_a = ini(7), tw(7, "corta"), tw(7, "autovía"), tw(7, "autovía", 0, True), tw(7, "y"), tw(7, "manda"), tw(7, "camino"), tw(7, "viejo"), ult(7)
V8_a, TOC_a, CLA_a, FCL_a, SE8_a, LLO_a, RIS_a, F8_a = ini(8), tw(8, "toca"), tw(8, "claxon"), tw(8, "claxon", 0, True), tw(8, "se"), tw(8, "llorando"), tw(8, "risa"), ult(8)
T_CRI_a, T_MAD_a = LLE_a - .10, PAT_a + .10      # el costado se hace cristal · vuelve a ser madera
T_PLA_a = MAN_a + .02      # la pala, clavada en el suelo: ¡clonc!
T_CAE_a = EL5_a + .32      # se le cae la pala
T_COG_a = max(T_CAE_a + .55, V6_a + .42)      # la recoge
T_CON_a = AUT_a + .30      # el último cono, en su sitio
T_SAL_a = Y7_a + .12       # el camión arranca hacia el camino viejo
T_PAL_a = max(PA6_a + .06, SCR_a + .74)      # la palada entra en las patatas
SO2_a, FI5_a, GES_a = max(SON_a, T_PAL_a + .38), max(F5_a, T_CAE_a + .12), max(MDA_a, Y7_a + .42)      # por si la voz definitiva va más deprisa: nunca se pisan dos gestos
T_BOT_a = KIL_a - .16; T_POC_a = T_BOT_a + .50      # él: «del 4 al 6 van muy lento, haz algo pequeño»: el camión pega un bote por el peso y una patata le rebota al sargento en la calva
P_a = lambda x, z, y=0: [round(x, 4), round(c_a.suelo(x, z) + y, 4), round(z, 4)]
def va_a(who, t, K, A=150, B=110, cru=1): f, lg, w, k = va(who, t, K, A, B, cru); return P_a(*f), lg, w, k
def boca_a(*Q): return [(a, b) for a, b in Q]
# ================= EL CAMIÓN =================
X_a = [(-1.6, -4.2), (0, -3.0), (JOY_a, 1.75), (DIE_a + .2, 2.95), (PAT_a, 4.9), (MAN_a, 7.3), (F3_a, 9.2), (HEL_a, 10.3), (T_SAL_a, 10.3), (CAM_a, 11.9), (V8_a, 14.6), (CLA_a, 18.4), (LLO_a, 22.4), (F8_a, 26.0), (T_C1 + 1.2, 30.0)]
def cam_a(t):
    x = kl(t, X_a); v = (kl(t + .05, X_a) - kl(t - .05, X_a)) / .1; ac = (kl(t + .10, X_a) - 2 * kl(t, X_a) + kl(t - .10, X_a)) / .01; w = .5 + .5 * min(1, v / 2)
    return c_a.camion(x, cab=max(-.03, min(.03, .010 * ac)) - .022 * golpe(t, HEL_a - .25, 4.5, 13) + .026 * golpe(t, T_SAL_a + .1, 4, 13) + .040 * golpe(t, T_BOT_a, 4.5, 13), bal=.0035 * math.sin(t * 13) * w, susp=round(.007 * math.sin(t * 31) + .02 * golpe(t, T_PAL_a, 6, 20) + .13 * golpe(t, T_BOT_a, 4.5, 15), 4),
        polvo=round(min(1.3, .25 + .3 * v), 2) if v > .4 else 0, giro=round(-.42 * ss(T_SAL_a - .5, T_SAL_a + .2, t) * (1 - ss(CLA_a, LLO_a, t)), 3), maleta=0, corte=round(ss(T_CRI_a, T_CRI_a + .45, t) * (1 - ss(T_MAD_a, T_MAD_a + .5, t)), 3))
def salta_a(t):
    for a, d in ((.05, .6), (T_BOT_a, .7), (HEL_a - .30, .6), (T_SAL_a, .6), (V8_a, .55), (CLA_a, .55), (LLO_a - .1, .55), (LLO_a + .5, .55), (F8_a - .1, .5)):
        if a <= t < a + d: return round((t - a) / d, 3)
    return 0
def mundo_a(t, s):
    k = cam_a(t); k["salta"] = salta_a(t); s.ex["camion"] = k; s.k_a = k
    s.ex["barrera"] = round(bar_a(t), 4); s.ex["conos"] = round(ss(T_CON_a - .30, T_CON_a, t), 4) if t < T_CON_a else 1; s.ex["viento"] = .6
    s.ex["patrulla"] = dict(luces=1)
    if t < D_PIC: d = math.dist(pica_a(t, vista_a(t))[:3], c_a.punto(k, [0, 1.3, 0])); s.ex["foco"] = [round(max(17, d * 1.3), 2), round(max(90, d * 3.2), 2), 4.6]      # desde el cielo, el camión nítido
    if visto(t, T_CRI_a + .2, T_MAD_a + .2):      # dos destellos en la maleta
        hal = ss(T_CRI_a + .12, T_CRI_a + .50, t) * (1 - ss(T_MAD_a - .10, T_MAD_a + .25, t))
        # centro exacto de la maleta en el camión: BXC -1,20 · BY 1,12 + 0,375 · cara de delante z 1,0 (salas109.js)
        if hal > .01: s.fx.append(dict(t="halo109", q=[r3(c_a.punto(k, [-1.20 + a * .612, 1.495 + b * .412, 1.0])) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], a=round(hal * (.80 + .20 * math.sin((t - T_CRI_a) * 7.5)), 3)))
        for t0, dx, dy in ((JOY_a - .08, .30, .30), (BAJ_a + .30, -.34, .12), (DIE_a + .35, .10, .34)):
            u = (t - t0) / .55
            if 0 < u < 1: s.ob.append(dict(k="brillo", p=c_a.punto(k, [-1.20 + dx, 1.495 + dy, 1.02]), s=round(.75 * hop(u) + .01, 3), o=round(.85 * hop(u), 3), c="#fff3c0"))
    pat_a(t, s)
def pat_a(t, s):      # la patata que le da en la calva, y otras tres que caen a la carretera
    h = va_a("sa", T_POC_a, KS_a, 215, 95)[0]; h[0] += .16; hy = h[1] + CALVA_a; k0 = cam_a(T_BOT_a + .06); a0 = c_a.punto(k0, [.45, 2.75, .9]); y = t - T_BOT_a - .06; d = T_POC_a - T_BOT_a - .06
    if 0 <= y < 2.6:
        if y < d: u = y / d; p = [lerp(a0[0], h[0], u), lerp(a0[1], hy, u) + .85 * 4 * u * (1 - u), lerp(a0[2], h[2] + .12, u)]
        else:
            z = y - d; tf = 1.06; vy = (4.9 * tf * tf - (hy - .06 - c_a.suelo(h[0] - .9, 7.6))) / tf; q = min(z, tf); p = [h[0] - 1.0 * q, hy + vy * q - 4.9 * q * q, h[2] + .12 + 1.3 * q]
            if z > tf: w = z - tf; p = [p[0] - .5 * eo(w / .7), c_a.suelo(p[0], p[2]) + .06 + .22 * abs(math.sin(min(w, .56) / .28 * pi)) * math.exp(-w * 5), p[2] + .35 * eo(w / .7)]
        s.ob.append(dict(k="patata", p=r3(p), s=2.3, r=[round(min(y, 1.9) * 8, 2), round(min(y, 1.9) * 5, 2), 0]))
    for j, (x0, dt) in enumerate(((-1.7, 0), (-.4, .05), (-2.4, .09))):
        y = t - T_BOT_a - .08 - dt; a = c_a.punto(k0, [x0, 2.7, .95])
        if 0 <= y < 2.4: tf = 1.02; q = min(y, tf); g = c_a.suelo(a[0], 4.6) + .06; vy = (4.9 * tf * tf - (a[1] - g)) / tf; w = max(0, y - tf); s.ob.append(dict(k="patata", p=r3([a[0] + (.5 + .3 * j) * q + .4 * eo(w / .6), a[1] + vy * q - 4.9 * q * q if y < tf else g + .18 * abs(math.sin(min(w, .5) / .25 * pi)) * math.exp(-w * 5), a[2] + (4.55 - a[2]) * q / tf]), s=1.8, r=[round(min(y, 1.6) * 9 + j, 2), round(min(y, 1.6) * 6, 2), 0]))
    sacude(s, T_BOT_a, 0, 9, .35)
CALVA_a = 1.76      # alto de la coronilla sobre los pies
# ================= LA BARRERA =================
def bar_a(t): return kl(t, [(-.5, .22), (0, .38), (.62, .62), (1.45, .985), (99, .985)]) + .035 * golpe(t, 1.45, 4, 15)
def pesa_a(t, q=.86): a = rad(78 * bar_a(t)); return [6.17, 1.05 - q * math.sin(a) + .13 * math.cos(a), 5.0 + q * math.cos(a) + .13 * math.sin(a)]
# ================= EL SARGENTO (el helado, siempre en la mano izquierda de la pantalla) =================
KS_a = [(-1, 5.44, 6.24), (DIE_a + .10, 5.44, 6.24), (V3_a - .45, 9.70, 6.55), (EL5_a + .06, 9.70, 6.55), (AUT_a - .15, 16.90, 5.45), (T_CON_a + .12, 16.90, 5.42), (Y7_a + .60, 17.35, 3.75), (CLA_a + .25, 17.35, 3.75), (LLO_a + .75, 17.3, 5.95), (T_C1 + 1, 17.3, 6.0)]
SU_a = .62      # suelta el contrapeso: la barrera sigue subiendo sola
def mor_a(a): return [(a - .16, (-.20, .92)), (a + .36, (-.54, 1.04))]      # un bocado o un lametón
def sarg_a(t, s):
    f, lg, w, k = va_a("sa", t, KS_a, 215, 95); L, R = bra(w, .46, .80); M_ = [SAB_a + .20, HEL_a + .02, SCR_a + .10]; adi = LLO_a - .25
    L_ = [(0, (-.56, 1.06)), (1.0, (-.54, 1.12))] + mor_a(M_[0]) + [(LLE_a + .5, (-.58, 1.10)), (DIE_a + .15, (-.55, 1.02)), (V3_a - .3, (-.60, 1.12)), (CON4_a - .05, (-.62, 1.18))] + mor_a(M_[1]) + [(V5_a + .30, (-.60, 1.10)), (F5_a + .2, (-.56, 1.04))] + mor_a(M_[2]) + [(T_CON_a, (-.68, 1.22)), (T_CON_a + .4, (-.56, 1.04)), (V8_a, (-.58, 1.10))] + [(adi + .36 * j, (-.58 - .24 * (j % 2), 1.50 + .08 * (j % 2))) for j in range(12)]
    R_ = [(0, anca(pesa_a(t))), (SU_a, (.80, .60)), (SU_a + .28, (.62, 1.16)), (1.35, (.70, 1.52)), (SAB_a, (.62, 1.20)), (LLE_a + .2, (.48, .84)), (JOY_a + .1, (.72, 1.18)), (BAJ_a + .2, (.60, .96)), (DIE_a + .1, R), (V3_a - .40, (.50, .82)), (QUE3_a, (.58, .98)), (V4_a + .1, (.48, .80)), (V5_a - .05, (.66, 1.16)), (V5_a + .36, (.74, .94)), (FTR_a, (.62, 1.06)), (SAC_a - .12, (.80, 1.36)), (EL5_a + .14, (.86, 1.24)), (F5_a + .15, R), (AUT_a - .1, (.62, 1.10)), (T_CON_a + .02, (.72, 1.32)), (T_CON_a + .30, (.52, .86)), (Y7_a + .34, (.62, 1.40)), (GES_a + .04, (.90, 1.16)), (CAM_a, (.94, 1.04)), (V8_a + .1, (.52, .82)), (CLA_a + .2, R), (LLO_a + .3, (.50, .84))]
    r = kl(t, [(0, -6)] + [q for a in M_ for q in ((a - .20, -6), (a, 24), (a + .26, 24), (a + .48, -6))] + [(99, -6)]) + 14 * math.sin((t - adi) * 8.7) * ss(adi, adi + .2, t)
    if t < 1.0: h = 34 + 150 * ss(0, .5, t) * (1 - ss(.66, 1.0, t)); lg = dict(hip=[round(40 * (1 - ss(.6, 1.0, t)), 1), round(h, 1)], L=[-58, 0], R=[62, 0], rotL=0, rotR=0, kneeOut=.6)
    if lg is None and visto(t, T_CON_a - .62, T_CON_a + .34):      # el pie empuja el último cono
        u = ss(T_CON_a - .62, T_CON_a - .36, t); v = eo(lin(T_CON_a - .34, T_CON_a - .04, t)); z = 1 - ss(T_CON_a + .02, T_CON_a + .14, t); lg = dict(hip=[round(34 * u * z, 1), round(16 + 12 * u, 1)], L=[round((-20 + 70 * u - 230 * v) * z, 1), round((-70 * u - 50 * v) * z, 1)], R=[round(24 * u * z, 1), 0], rotL=round((14 * u - 34 * v) * z, 1), rotR=0, kneeOut=.3)
    de = 78 if visto(t, SAC_a - .10, F5_a + .10) else 104 if visto(t, GES_a - .10, V8_a) else None
    pj(s, "sa", "sa", f, dict(rap=1.05, c=[(0, "k_tranquila")] + [q for a in M_ for q in ((a - .02, "k_come"), (a + .46, "k_tranquila"))] + [(LLE_a + .40, "k_pille"), (BAJ_a + .25, "k_contento"), (DIE_a + .2, "k_tranquila")] * (t < V3_a) + [(F5_a + .05, "k_pille")] * visto(t, F5_a + .05, SCR_a + .08) + [(T_CON_a + .04, "k_contento"), (Y7_a + .2, "k_tranquila"), (VIE_a, "k_pille"), (LLO_a - .2, "k_contento")] * (t > T_CON_a),
        L=L_, R=R_, le=[(0, 9), (SU_a, 3), (1.0, -5), (SAB_a + .1, -2), (LLE_a + .1, 6), (JOY_a + .1, -4), (DIE_a, 5), (V3_a - .4, -4), (QUE3_a, 3), (HEL_a - .1, -5), (HEL_a + .4, 5), (V5_a + .1, -4), (FTR_a, 3), (SAC_a - .1, 7), (F5_a + .2, 5), (AUT_a - .1, 9), (T_CON_a - .06, -8), (T_CON_a + .35, 3), (GES_a, 8), (V8_a + .1, -3), (CLA_a + .2, 5), (LLO_a + .2, -4)],
        lk=[(0, (.6, -.4)), (.55, (.4, .3)), (1.0, (-.6, .15)), (SAB_a + .05, (-.2, 0)), (SAB_a + .65, (-.8, .1)), (LLE_a + .40, (0, 0)), (JOY_a + .1, (-.8, 0)), (BAJ_a + .25, (0, 0)), (DIE_a + .1, (.7, 0)), (T_POC_a - .02, (.5, 0)), (T_POC_a + .14, (0, .9)), (T_POC_a + .55, (-.4, .7)), (T_POC_a + .85, (-.5, -.8)), (T_POC_a + 1.25, (0, 0)), (V3_a - .3, (0, .1)), (V3_a + .25, (-.7, .3)), (QUE3_a + .1, (.6, .1)), (V4_a + .1, (-.6, -.2)), (HEL_a + .45, (0, 0)), (V5_a, (-.7, .3)), (FTR_a, (0, 0)), (SAC_a - .1, (.8, .2)), (EL5_a + .15, (-.6, .2)), (F5_a + .2, (.7, 0)), (SCR_a, (-.2, 0)), (SCR_a + .5, (.8, 0)), (AUT_a - .2, (-.4, -.7)), (T_CON_a + .1, (0, 0)), (Y7_a + .25, (-.8, .1)), (GES_a, (.7, -.1)), (CAM_a + .1, (-.7, 0)), (V8_a + .2, (.4, 0)), (LLO_a, (.2, 0))],
        ti=[(0, 7), (SU_a, -4), (1.15, 5), (SAB_a + .1, -6), (SAB_a + .6, 6), (LLE_a + .35, -5), (JOY_a + .1, 6), (DIE_a + .1, -4), (T_POC_a - .02, -3), (T_POC_a + .10, 9), (T_POC_a + .55, -7), (T_POC_a + 1.0, -4), (V3_a - .3, 5), (QUE3_a + .1, -6), (V4_a + .1, 4), (HEL_a - .1, 4), (HEL_a + .42, -8), (V5_a, -7), (FTR_a, 5), (SAC_a - .1, 9), (EL5_a + .15, -4), (F5_a + .2, 5), (SCR_a, 5), (SCR_a + .5, -4), (AUT_a - .1, -8), (T_CON_a, 7), (Y7_a + .3, -6), (GES_a, 7), (V8_a + .3, -6), (LLO_a, 6), (LLO_a + .6, -5)],
        be=[(0, -14), (SU_a, 4), (1.2, -6), (DIE_a, 0), (HEL_a, -8), (V5_a, -6), (SAC_a, -10), (T_CON_a, -8), (GES_a, 8)], imp=[(SU_a + .05, .05), (1.48, -.03), (T_POC_a, -.13), (T_POC_a + .16, .05), (M_[0] + .02, -.05), (JOY_a + .1, .04), (M_[1] + .02, -.05), (SAC_a - .08, .05), (T_CON_a - .02, -.05), (GES_a + .02, .04)], b=[(V5_a, FTR_a - .10), (QUE5_a, F5_a - .03)]),
        legs=lg, gaf=round(9 * math.sin(t * 5.2) * (.3 + .7 * k), 1), oL=O("helado", .85, round(r, 1), est=0 if t < M_[1] + .05 else 1), oR=dict(k="dedo109", s=1, r=de) if de else None)
    polvo(s, T_CON_a, P_a(16.1, 3.45), .32, 7, 21, .7, "#dccdb4", .55)
# ================= EL COMPAÑERO Y SU PALA =================
XC_a, ZC_a = 8.10, 6.45
T_I_a = PAT_a + .22      # entra corriendo antes de que lo nombren: que no haya un rato lento
KC2_a = [(T_I_a, 2.7, 6.35), (V2_a + .30, 6.5, 6.40), (PAL_a - .02, XC_a - .06, ZC_a), (F5_a + .10, XC_a, ZC_a), (T_COG_a - .04, XC_a - .62, ZC_a - .05), (T_COG_a + .14, XC_a - .62, ZC_a - .05), (SCR_a - .02, 8.75, 4.62), (F6_a + .05, 8.75, 4.62), (T_CON_a + .1, 12.0, 7.35), (V8_a - .15, 12.1, 7.35), (CLA_a + .60, 16.15, 7.25), (T_C1 + 1, 16.4, 7.3)]
KP_a = [(0, [158, .74, 420]), (PAL_a - .30, [158, .74, 420]), (T_PLA_a - .13, [24, .95, 430]), (T_PLA_a - .02, [0, 1, 1110]), (T_CAE_a, [0, 1, 1110]), (T_COG_a - .02, [-90, 1, 1330]), (T_COG_a, [-90, 1, 1330]), (T_COG_a + .42, [-62, .95, 900]), (SCR_a + .34, [-62, .95, 900]), (T_PAL_a - .30, [-150, .95, 1000]), (T_PAL_a - .02, [-168, .95, 1080]), (T_PAL_a + .22, [-160, .95, 1080]), (SO2_a + .30, [-58, .92, 800]), (F6_a, [-58, .92, 800]), (V7_a + .4, [-200, .74, 420]), (99, [-200, .74, 420])]
def comp_a(t, s):
    if t < T_I_a: return
    f, lg, w, k = va_a("co", t, KC2_a, 235 if t < V3_a else 190, 150 if t < V3_a else 100); L, R = bra(w, .30, .92); r, sc, ag = kl(t, KP_a); en = not visto(t, T_CAE_a - .10, T_COG_a)
    PL = lambda h, m: (lambda d: (h[0] + d[0], h[1] + d[1]))([-math.sin(rad(r)) * m, -math.cos(rad(r)) * m])
    hop3 = 0
    for a, d, h in ((V3_a - .02, .32, .22), (V3_a + .40, .30, .16), (VA3_a - .06, .34, .26)): hop3 = max(hop3, h * hop(lin(a, a + d, t)))
    q = math.sin(t * 38); pan = visto(t, V3_a - .05, F3_a + .10)
    nu = visto(t, SCR_a - .20, T_PAL_a + .34); hL = (-.44, 1.30); hs = (-.26, 1.06); dig = (-.02, 1.52 + .10 * hop(lin(T_PAL_a - .1, T_PAL_a + .3, t)), 0)
    pal_suelo = anca([P0_a[0] - 1.12, P0_a[1] + .12, P0_a[2] + .05])
    pj(s, "co", "co", f, dict(rap=1.12, c=[(0, "k_histerico"), (F3_a + .32, "k_preocupado"), (HEL_a - .1, "k_histerico"), (V5_a + .1, "k_preocupado"), (EL5_a - .05, "k_sorpresa"), (T_COG_a - .1, "k_preocupado"), (T_PAL_a + .40, "k_histerico"), (SO2_a + .30, "k_preocupado"), (V7_a + .2, "k_preocupado"), (T_CON_a + .3, "k_sorpresa"), (VIE_a, "k_preocupado")],
        L=[(0, hs), (PAL_a - .34, (-.62, 1.42)), (T_PLA_a - .16, (-.50, 1.62)), (T_PLA_a - .06, hL), (T_CAE_a - .12, (-.52, 1.44)), (T_CAE_a + .20, (-.40, 1.52)), (FI5_a + .2, L), (T_COG_a - .22, pal_suelo), (T_COG_a + .16, (-.32, 1.10)), (SCR_a - .1, (-.34, 1.02)), (T_PAL_a - .36, dig), (T_PAL_a + .22, (-.10, 1.36, 0)), (T_PAL_a + .36, (-.24, 1.20)), (SO2_a + .06, (-.30, 1.12)), (V7_a + .1, (-.22, 1.10))],
        R=[(0, R), (PAL_a - .05, (.44, 1.30)), (T_PLA_a - .20, (.10, 1.12)), (T_PLA_a - .04, (-.40, .92)), (V3_a - .32, (.10, 1.12)), (V3_a - .16, (.42, 1.45)), (V3_a - .02, (.62, 1.86)), (V3_a + .22, (.44, 2.12)), (V3_a + .44, (.70, 1.86)), (QUE3_a - .04, (.62, 1.90)), (VA3_a + .16, (.70, 1.82)), (F3_a + .10, (.62, 1.18)), (V4_a + .2, (.40, 1.72)), (SAR4_a + .3, (.58, 1.24)), (HEL_a - .05, (.46, 1.66)), (V5_a + .15, (.50, 1.06)), (QUE5_a + .1, (.44, .96)), (T_CAE_a - .1, (.52, 1.44)), (T_CAE_a + .22, (.38, 1.56)), (FI5_a + .25, R), (T_COG_a - .2, (.10, .70)), (T_COG_a + .3, PL((-.32, 1.10), .52)), (SCR_a - .14, (.44, 1.30)), (SCR_a + .04, (.36, 1.86)), (SCR_a + .24, (.26, 1.96)), (T_PAL_a - .38, (.46, 1.40, 0)), (T_PAL_a - .24, (.14, 1.04, 0)), (T_PAL_a + .22, (.12, .98, 0)), (T_PAL_a + .34, (.46, 1.40)), (T_PAL_a + .50, (.44, 1.96)), (SO2_a + .42, (.52, 1.60)), (SO2_a + .56, (.40, 1.22)), (SO2_a + .72, PL((-.30, 1.12), .52)), (V7_a + .1, R), (T_CON_a + .2, (.52, 1.06)), (VIE_a, (.40, 1.60)), (V8_a, R), (LLO_a, (.40, .80))],
        le=[(0, 13), (PAL_a - .05, -9), (T_PLA_a, 6), (V3_a - .1, -8), (V3_a + .2, 9), (V3_a + .42, -5), (QUE3_a, 11), (F3_a + .1, 3), (V4_a + .2, 9), (HEL_a - .1, -5), (V5_a + .2, 5), (T_CAE_a - .1, -8), (FI5_a + .2, 4), (T_COG_a - .22, -20), (T_COG_a + .16, 2), (SCR_a, -7), (T_PAL_a - .34, 5), (T_PAL_a - .06, -5), (T_PAL_a + .32, 9), (SO2_a + .30, 8), (V7_a + .1, 7), (T_CON_a + .2, -4), (V8_a, 6), (LLO_a, 9)],
        lk=[(0, (.8, 0)), (T_PLA_a, (.4, -.5)), (T_PLA_a + .28, (.9, 0)), (V3_a + .24, (.9, -.2)), (QUE3_a, (.6, .1)), (VA3_a + .1, (.8, .1)), (F3_a + .2, (.9, -.4)), (SAR4_a + .3, (0, 0)), (HEL_a - .1, (.9, -.4)), (V5_a + .1, (.8, -.4)), (QUE5_a, (.9, -.3)), (T_CAE_a - .04, (0, 0)), (T_CAE_a + .22, (-.7, -.8)), (T_COG_a + .1, (.6, .2)), (SCR_a, (.2, 1)), (T_PAL_a + .38, (0, .8)), (SO2_a + .30, (.7, -.8)), (DIA_a, (0, 0)), (V7_a + .1, (.8, 0)), (VIE_a, (.9, .1)), (V8_a, (.7, 0))],
        ti=[(0, 5), (T_PLA_a, -7), (V3_a - .1, -10), (V3_a + .2, 9), (V3_a + .42, -8), (QUE3_a, 9), (F3_a + .1, -6), (SAR4_a + .3, 7), (HEL_a - .05, -10), (V5_a + .2, 7), (QUE5_a + .1, -6), (T_CAE_a - .1, 10), (T_CAE_a + .25, -9), (T_COG_a + .2, 4), (SCR_a, -9), (SCR_a + .35, 8), (T_PAL_a + .34, -10), (T_PAL_a + .62, 9), (SO2_a + .32, 7), (DIA_a, -8), (V7_a + .2, 6), (T_CON_a + .3, -7), (VIE_a, 8), (V8_a, 5), (LLO_a, -9)],
        be=[(0, 14), (PAL_a - .05, -16), (T_PLA_a, 14), (V3_a, -14), (QUE3_a, 12), (F3_a + .2, 0), (HEL_a, -12), (V5_a + .2, 14), (T_CAE_a - .1, -12), (T_COG_a - .22, -22), (T_COG_a + .2, 6), (SCR_a, -20), (T_PAL_a - .3, 12), (T_PAL_a, -10), (T_PAL_a + .34, 16), (V7_a, 18), (V8_a, 22)],
        imp=[(T_PLA_a + .02, -.06), (V3_a - .02, .07), (V3_a + .32, -.06), (V3_a + .72, -.05), (VA3_a + .30, -.07), (T_CAE_a, .06), (T_CAE_a + .30, -.04), (T_PAL_a + .36, -.09), (T_PAL_a + .52, -.07), (T_PAL_a + .68, -.06)], b=[(V3_a, tw(3, "sargento", 0, True)), (QUE3_a, F3_a - .02)]),
        legs=lg_a(t, lg, hop3), air=hop3, nuca=1 if nu else None, nuez=round(math.sin((t - F3_a) * 9) * ss(F3_a + .3, F3_a + .4, t) * (1 - ss(V4_a + .3, V4_a + .5, t)), 2),
        oL=O("pala", round(sc, 3), round(r + (2.5 * q if pan else 0), 1), ag=round(ag), pat=3 if visto(t, T_PAL_a + .02, V7_a + .3) else 0) if en else None, oR=dict(k="dedo109", s=1, r=66) if visto(t, QUE3_a - .02, F3_a + .06) else None)
    if not en:      # la pala, suelta: se vence hacia la izquierda, golpea y rebota
        y = t - T_CAE_a + .10; u = min(1, y / .40); a = 90 * u ** 2.2; b = t - T_CAE_a - .30
        if b > 0: a = 90 - 9 * hop(lin(0, .17, b)) - 3 * hop(lin(.17, .27, b))
        s.ch.append(ob("pala_a", "pala", P0_a, MD["co"][0], rot=-a, pivot=(0, 1590 - 0), ag=1110))
    polvo(s, T_PLA_a, [P0_a[0], P0_a[1], P0_a[2] + .1], .34, 7, 5, .6, "#d8c08a", .5); polvo(s, T_CAE_a + .30, [P0_a[0] - 1.3, P0_a[1], P0_a[2] + .1], .55, 9, 9, .7, "#d8c08a", .55); sacude(s, T_CAE_a + .30, 0, 6, .3)
    # las tres patatas que se caen (y unas pocas más que ruedan)
    c0 = P_a(8.75, 4.62); top = [c0[0] + .10, 2.78, 4.25]
    for j, (t0, dx) in enumerate(((T_PAL_a + .06, .02), (T_PAL_a + .22, -.10), (T_PAL_a + .38, .10))):
        y = t - t0
        if 0 <= y < 1.5:
            yh = c0[1] + 2.30; tc = math.sqrt(2 * (top[1] - yh) / 9.8) if top[1] > yh else .2; sg = 1 if j % 2 else -1
            if y < tc: p = [top[0] + dx * y / tc, top[1] - 4.9 * y * y, lerp(top[2], 4.85, y / tc)]
            else: z = y - tc; tf = .92; zz = min(z, tf); p = [top[0] + dx + sg * 1.0 * zz + sg * .25 * eo((z - tf) / .4 if z > tf else 0), max(c0[1] + .05, yh + 2.0 * zz - 4.9 * zz * zz * 1.05), 4.85 + .5 * zz]
            s.ob.append(dict(k="patata", p=r3(p), s=1.5, r=[round(y * 9, 2), round(y * 6 + j, 2), 0]))
P0_a = P_a(XC_a - .44, ZC_a)
def lg_a(t, lg, h):
    if h > .01: u = min(1, h / .18); return dict(hip=[0, round(-10 * u, 1)], L=[round(-46 * u, 1), round(-70 * u, 1)], R=[round(40 * u, 1), round(-110 * u, 1)], rotL=round(12 * u, 1), rotR=round(20 * u, 1), kneeOut=.4)
    g = 290 * ss(T_COG_a - .34, T_COG_a - .06, t) * (1 - ss(T_COG_a + .06, T_COG_a + .34, t))
    if g > 3: return hunde(lg, g) if lg else ago(g, sep=40)
    return lg
# ================= EL LADRÓN =================
def ladr_a(t, s):      # al asomarse, primero se pone de pie y luego sale: así no atraviesa la puerta
    k = s.k_a; cab = math.degrees(k["cab"]); out = ss(FCL_a + .10, FCL_a + .40, t); cl = 0
    for a in (TOC_a - .02, CLA_a + .02, CLA_a + .30): cl = max(cl, hop(lin(a, a + .24, t)))
    E = 1.46 / 1.22; g = lambda x, y, f_=1: (x * E, y * E) if f_ else (x * E, y * E, 0)
    q = math.sin(t * 23); ria = ss(CLA_a, CLA_a + .2, t); bob = .025 * abs(math.sin(t * 9.5)) * ria
    f = c_a.punto(k, [1.80, lerp(.67, .88, ss(FCL_a + .02, FCL_a + .34, t)) + bob, lerp(.80, 1.12, out)]); H_ = lerp(1.22, 1.34, out); fu = t > FCL_a + .02      # sale POR la ventanilla: la puerta le tapa de la cintura para abajo (él: «en el segundo 22 el conductor se bugea con la puerta»)
    slap = [(FCL_a + .40 + .30 * j, (-.46 - .04 * (j % 2), .52 if j % 2 else .86)) for j in range(12)]
    K = dict(rap=1.3, c=[(0, "k_guapo"), (1.2, "k_contento"), (SAB_a + .7, "k_chulo"), (JOY_a + .1, "k_guapo"), (T_BOT_a + .04, "k_sorpresa"), (T_POC_a + .06, "k_carcajada"), (V2_a + .6, "k_chulo"), (V3_a, "k_guapo"), (V6_a, "k_chulo"), (SCR_a, "k_contento"), (SON_a, "k_guapo"), (V7_a, "k_chulo"), (Y7_a + .3, "k_guapo"), (TOC_a - .1, "k_contento"), (CLA_a, "k_carcajada")],
        L=[(0, g(-.40, .92)), (1.1, g(-.52, 1.40)), (1.45, g(-.62, 1.58)), (1.8, g(-.50, 1.40)), (2.3, g(-.40, .88)), (JOY_a, g(-.46, .84)), (JOY_a + .5, g(-.40, .92)), (DIE_a, g(-.46, .84)), (DIE_a + .5, g(-.40, .92)), (V3_a, g(-.44, .84)), (V6_a, g(-.36, .92)), (SCR_a, g(-.46, .86)), (Y7_a + .2, g(-.12, 1.0)), (FCL_a + .12, (-.60, 1.40))] + slap,
        R=[(0, g(.36, 1.02, 0)), (.9, g(.32, 1.10, 0)), (LLE_a, g(.38, .98, 0)), (V2_a, g(.32, 1.08, 0)), (V6_a, g(.38, 1.0, 0)), (Y7_a, g(.30, 1.12, 0)), (TOC_a - .3, g(.42, 1.52, 0)), (FCL_a + .05, (.66, 1.50)), (LLO_a, (.30, 1.32)), (LLO_a + .45, (.72, 1.70)), (F8_a - .1, (.60, 1.46))],
        le=[(0, 2), (1.1, -6), (2.2, 2), (JOY_a, 4), (V3_a, -3), (V6_a, 3), (V7_a, -3), (TOC_a - .1, 5), (CLA_a, -5), (FCL_a, 0), (FCL_a + .24, -12), (LLO_a, 5), (LLO_a + .4, -13), (F8_a - .2, 0)],
        lk=[(0, (.5, 0)), (1.0, (.5, -.4)), (2.1, (.7, 0)), (JOY_a, (-.7, 0)), (BAJ_a + .2, (.6, 0)), (V2_a, (-.7, -.1)), (V3_a + .3, (.7, 0)), (V6_a, (-.6, -.3)), (SCR_a + .3, (0, 0)), (SON_a, (-.7, -.2)), (V7_a, (.8, -.1)), (Y7_a, (.4, -.3)), (CLA_a, (0, 0)), (LLO_a, (-.3, .2)), (LLO_a + .5, (0, 0))],
        ti=[(0, 4), (1.1, -7), (2.0, 5), (JOY_a, -6), (BAJ_a + .2, 5), (T_BOT_a + .1, -10), (T_POC_a + .1, 9), (T_POC_a + .45, -8), (V2_a, -5), (V3_a + .3, 6), (V6_a, -6), (SCR_a, 6), (V7_a, -4), (Y7_a, 6), (TOC_a - .1, -6), (CLA_a, 8), (FCL_a + .1, -8), (LLO_a, 9), (LLO_a + .4, -10), (F8_a - .2, 6)],
        be=[(0, 0), (TOC_a, 10), (CLA_a, -8), (FCL_a, -14), (LLO_a, 18), (LLO_a + .4, -18), (F8_a - .2, 8)], imp=[(TOC_a, -.05), (CLA_a, -.06), (CLA_a + .30, -.05), (FCL_a + .2, .08)] + [(LLO_a - .2 + .27 * j, -.04) for j in range(6)])
    ex = dict(rot=round(cab, 2), sinP=1, somP=0, noContacto=1, cad=round(18 * math.sin(t * 8.5) * (.3 + .7 * ria), 1))
    c = pj(s, "la", "la", f, K, **ex); c["H"] = round(H_, 4); c["zBias"] = 0 if not fu else .42
    if fu: c["corteP"] = [r3(c_a.punto(k, [x, 1.712, 1.10])) for x in (1.2, 2.4)]; c["sinSil"] = 1; encima(s, c, "L", .6, .02); s.ch[-1].pop("corteP")      # la mano que golpea la puerta va por fuera
    if visto(t, TOC_a - .45, FCL_a + .05): c["oR"] = O("claxon", .8, 0, l=170 + 60 * cl)
FA += [mundo_a, sarg_a, comp_a, ladr_a]
# ================= CÁMARA: una sola lista de llaves =================
def kY_a(t, p, l, fov): d = [l[i] - p[i] for i in range(3)]; return t, list(p) + [math.degrees(math.atan2(d[0], -d[2])), math.degrees(math.atan2(d[1], math.hypot(d[0], d[2]))), fov]
def tr_a(t, a, l, y): k = cam_a(t); p = c_a.punto(k, [a, 0, l]); return [p[0], c_a.suelo(p[0], p[2]) + y, p[2]]      # sitio respecto al camión: a metros por delante, l hacia la ventanilla
KC_a = [(-1.0, [9.35, 3.5, 6.7, -66, -20.4, 59]), (0, [9.15, 3.3, 7.0, -64.5, -19.8, 58.5]), (1.25, [9.0, 2.98, 8.0, -57.5, -16.6, 57.5]), (LLE_a - .20, [7.8, 2.2, 10.9, -35, -8.2, 54]), kY_a(JOY_a + .20, (5.8, 1.8, 13.1), (3.3, 1.55, 4.4), 52), kY_a(DIE_a + .2, (5.1, 1.6, 13.2), (3.9, 1.55, 4.0), 52),
    kY_a(PAL_a, (8.2, 1.45, 12.5), (8.3, 1.62, 6.0), 52), kY_a(F3_a, (8.9, 1.35, 12.3), (8.85, 1.60, 6.4), 52), kY_a(V5_a + .2, (9.0, 1.35, 11.9), (8.92, 1.58, 6.4), 52), kY_a(QUE5_a + .10, (9.62, 1.50, 9.95), (9.62, 1.52, 6.5), 50), kY_a(EL5_a - .08, (9.60, 1.50, 9.85), (9.60, 1.52, 6.5), 50), kY_a(T_CAE_a + .05, (8.75, 1.42, 12.0), (8.55, 1.58, 6.3), 52), kY_a(T_COG_a + .1, (8.15, 1.42, 11.8), (7.75, 1.62, 6.2), 52),
    kY_a(SCR_a, (9.2, 1.5, 11.2), (8.7, 1.95, 4.6), 52), kY_a(DIA_a + .05, (10.0, 1.65, 11.4), (9.5, 1.85, 4.6), 53), kY_a(COR_a + .12, (14.6, 2.0, 12.6), (15.0, 1.6, 4.0), 54), kY_a(FAU_a, (15.5, 3.6, 13.7), (15.9, 1.2, 3.6), 54),
    kY_a(CAM_a, (15.9, 6.4, 16.6), (16.2, .8, 3.0), 56), kY_a(V8_a + .2, (17.2, 5.0, 18.2), (16.9, 1.0, 5.2), 54), kY_a(CLA_a + .25, tr_a(CLA_a + .25, 6.2, 6.4, 2.6), tr_a(CLA_a + .25, -.2, .4, 1.7), 53), kY_a(LLO_a - .05, tr_a(LLO_a - .05, 6.6, 5.6, 2.0), tr_a(LLO_a - .05, .4, .5, 2.15), 53), kY_a(LLO_a + .62, tr_a(LLO_a + .62, 4.35, 4.05, 2.35), tr_a(LLO_a + .62, 1.45, 1.05, 2.42), 50), kY_a(T_C1, tr_a(T_C1, 4.15, 3.85, 2.35), tr_a(T_C1, 1.45, 1.05, 2.42), 50), kY_a(T_C1 + .7, tr_a(T_C1 + .7, 4.1, 3.8, 2.35), tr_a(T_C1 + .7, 1.45, 1.05, 2.42), 50)]
D_PIC, ALTO_a, LEJ_a = 1.42, 46.0, (15.0, 34.0)      # EL PICADO (él: «Hazlo así», gancho del original): empieza en el cielo y cae junto al sargento en una sola toma
def pica_a(t, v):
    if t >= D_PIC: return v
    u = max(0, t) / D_PIC; w = u * 1.30 if u < .54 else 1 - 1.30 / (2 * .46) * (1 - u) ** 2 * .9983; w = min(1, w)      # la altura baja por proporción: el camión crece cada vez más deprisa y frena al final
    h1 = 2.98; q = (h1 * (ALTO_a / h1) ** (1 - w) - h1) / (ALTO_a - h1); p = [v[0] + (LEJ_a[0] - v[0]) * q, v[1] + (ALTO_a - h1) * q, v[2] + (LEJ_a[1] - v[2]) * q]
    y1, q1 = ang(v)[1:3]; ob = (2.2, 1.2, 3.4); y0, q0 = ang(p + list(ob) + [50, 0])[1:3]; e = sua(lin(.42, 1, u)); y, c = y0 + (y1 - y0) * e, q0 + (q1 - q0) * e
    return p + [p[0] + math.sin(y) * math.cos(c) * 5, p[1] + math.sin(c) * 5, p[2] - math.cos(y) * math.cos(c) * 5] + [48 + (v[6] - 48) * e, 0]
def vista_a(t):
    G = [math.exp(-(j / 3.4) ** 2) for j in range(-7, 8)]; Q = [kl(t + .06 * j, KC_a) for j in range(-7, 8)]; k = [sum(g * q[i] for g, q in zip(G, Q)) / sum(G) for i in range(6)]; y, q = rad(k[3]), rad(k[4]); p = k[:3]
    return p + [p[0] + math.sin(y) * math.cos(q) * 5, p[1] + math.sin(q) * 5, p[2] - math.cos(y) * math.cos(q) * 5] + [k[5], 0]
PLA += [(0, 0, lambda t: pica_a(t, vista_a(t)), {})]
