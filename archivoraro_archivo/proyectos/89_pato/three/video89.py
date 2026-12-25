"""89 · EL HERRERO — VÍDEO COMPLETO SIN VOZ (guion v3). Un solo viaje de cámara con 2 CORTES: al jardín («Verás») y vuelta.
  tramo 1 (0 → CUT1): clip A aprobado (prueba89.stateA) y sigue: otro martillazo · la punta plana · la burla de la espada · se planta y cierra los ojos · los cinco · contestan los cinco · tan juntos
  tramo 2 (CUT1 → CUT2): jardín · tramo 3 (CUT2 → fin): a lo ancho (los perdigones salen y REBOBINAN: era una explicación) · silencio · clip B aprobado (B0 = su segundo 0) · remate
  python3 video89.py frames [a b [paso]] > frames.json · words · plan"""
import json, sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); sys.path.insert(0, HERE)
import prueba89 as V
import vida89 as VI                                                                              # v2: la capa de actuación (todo el mundo hace algo)
from prueba89 import Q, P2, QU, on, rnd, gait, chispas, hojas
from anim89 import *
from encuadre89 import proyecta
FPS = 30; PX = V.PX; EZ, JX = Q.EZ, Q.JX
CUT1, CUT2, B0, TOT = 37.25, 45.05, 52.0, 68.9; CORTES = [CUT1, CUT2]
H6, H7 = 14.60, 68.42
P_ = palabras
WORDS = V.WA + P_("Pero él ni levanta la vista:", 10.62, 12.05, 2) + P_("«Todavía no está bien rota».", 12.2, 13.5, 2) + P_("Y le da otro martillazo.", 13.65, 14.95, 2) \
  + P_("La punta queda plana,", 15.3, 16.35, 3) + P_("como una espátula.", 16.4, 17.4, 3) + P_("«Oye, herrero,", 17.7, 18.4, 4) + P_("¿y la espada para cuándo?»", 18.5, 19.8, 4) \
  + P_("Y se pone más raro.", 20.15, 21.2, 5) + P_("Se planta delante de la selva,", 21.4, 22.8, 5) + P_("sin apuntar a nada…", 22.95, 24.0, 5) + P_("y cierra los ojos.", 24.2, 25.2, 5) \
  + P_("Mientras, tras las hojas,", 25.65, 26.85, 6) + P_("cinco enemigos en fila lo ven todo.", 26.95, 28.75, 6) + P_("De ellos,", 29.0, 29.45, 6) + P_("solo se ve verde.", 29.55, 30.55, 6) \
  + P_("Si disparas y fallas,", 30.95, 32.1, 7) + P_("ya saben dónde estás…", 32.2, 33.25, 7) + P_("y contestan los cinco.", 33.45, 34.6, 7) + P_("Pero estar tan juntos", 34.95, 36.0, 8) + P_("es justo su error.", 36.05, 37.05, 8) \
  + P_("Verás:", 37.4, 37.85, 9) + P_("es como la manguera del jardín.", 37.95, 39.5, 9) + P_("El chorro normal moja a uno.", 39.75, 41.25, 10) + P_("Si aplastas la punta con el dedo…", 41.55, 43.2, 10) + P_("los moja a todos.", 43.5, 44.7, 10) \
  + P_("Y con la escopeta aplastada,", 45.2, 46.65, 11) + P_("los perdigones salen igual:", 46.75, 48.15, 11) + P_("a lo ancho.", 48.35, 49.15, 11) + P_("Silencio.", 49.65, 50.2, 12) + P_("El sargento ni respira.", 50.4, 51.75, 12) \
  + [[round(a + B0, 3), round(b + B0, 3), w, l] for a, b, w, l in V.WB] \
  + P_("El sargento pone su propia escopeta", 61.95, 63.85, 15) + P_("en el tocón…", 63.95, 64.75, 15) + P_("y dice, muy serio:", 65.0, 66.05, 15) + P_("«Herrero…", 66.2, 66.85, 15) + P_("la mía también».", 67.05, 68.15, 15)
def habla(t, a, b, f=13.5):                                                                     # boca abierta solo mientras suena una palabra suya
    return round(.35 + .6 * abs(math.sin(t * f)), 2) if any(w[0] - .02 <= t <= w[1] for w in WORDS if a <= w[0] < b) else 0
# ---------- el martillo y la escopeta del clip A siguen vivos: sexto golpe (guion) y séptimo (remate) ----------
V.HIT += [H6, H7]; V.MD += [1.0, 1.0]; V.LIFT.update({4: 13.28, 5: 67.2}); T_M2, T_IR = 15.05, 20.55; V.MIRA2.append((T_M2, 99))
A_esc, A_pato, A_topo, A_sg = V.escA, V.pato_A, V.topo_A, V.sargento_A; B_esc, B_pato, B_otros = V.escB, V.pato_B, V.otros_B
def anda(c, t, legs, Ls=.40, st=.5, lift=.13, corre=0):
    """legs = [(t0, t1, (x,z), (x,z))…]: anda con el pie de apoyo clavado; corre=1 = zancada larga con vuelo"""
    c['foot'] = [legs[0][2][0], legs[0][2][1]]
    for t0, t1, a, b in legs:
        if t < t0: break
        u = cl((t - t0) / (t1 - t0)); D = math.dist(a, b); k = 1 - (1 - u) ** 1.7 if corre else u * u * (3 - 2 * u); c['foot'] = [round(a[0] + (b[0] - a[0]) * k, 3), round(a[1] + (b[1] - a[1]) * k, 3)]
        if 0 < u < 1:
            d = [(b[0] - a[0]) / D, (b[1] - a[1]) / D]; f = (1 - ss(.82, 1, u)) * ss(0, .1, u); ft, ph = gait(D * k, .5 if corre else Ls, .36 if corre else st, .24 if corre else lift); w = math.sin(ph * 2 * math.pi); g = lambda v: [round(v[0] * f, 3), round(v[1] * f, 3)]
            c['runW'] = dict(d=d, L=g(ft['L']), R=g(ft['R'])); c['legIK'] = {"hip": [0, (18 + (28 if corre else 10) * abs(w)) * f], "kneeOut": .4}; c['air'] = round((.05 if corre else .018) * abs(math.cos(ph * 2 * math.pi)) * f, 3)
            c['lean'] = c.get('lean', 0) + (d[0] * (11 if corre else 5) + 1.5 * w) * f; c['head'] = [0, c['head'][1] + 3 * abs(w) * f, c['head'][2] + 2.5 * w * f]
    return c
def C(who, t, x, z, face, pose=QU, look=(0, 0), head=(0, 0, 0), lean=0, **k): return dict(dict(who=who, id=who, foot=[x, z], pose=pose, look=[round(q, 2) for q in look], head=[round(q, 2) for q in head], lean=round(lean, 2)), **face if isinstance(face, dict) else dict(face=face), **k)
def risas(t, T, a=.05): return sum(bota(t, z, a, .13, .25) for z in T)                            # carcajada: golpes sueltos, no un vaivén
def pest(c, t, T):
    if any(a < t < a + .12 for a in T) and 'sorpresa' not in c['face'] + c.get('faceFrom', ''): c['blink'] = 1          # con los ojos como platos el parpadeo sale negro
    return c
# ============================== TRAMO 1 ==============================
gM, dM = [PX - .45, .84, 1.12], [.80, .40, .30]; T_SOL = 22.35                                  # T_SOL: se planta
g6, d6, U6 = (.24, .66, -.27), (-.72, -.24, -.2), (.1, .5, -.9)                                    # relativa a los pies, mirando a la selva
def pie1(t): return anda(dict(foot=[PX, .35], head=[0, 0, 0]), t, [(T_IR, T_SOL, (PX, .35), (0, -2.35))])['foot']
def esc1(t):
    if t < 20.3: return A_esc(t)
    e = A_esc(20.3); F = pie1(t); r0 = [e['p'][i] - (PX, 0, .35)[i] for i in range(3)]; k1 = back(cl((t - 20.3) / .4), 1.5); k2 = back(cl((t - 22.2) / .45), 1.8)
    r = mix(mix(r0, [.13, .98, .20], k1), list(g6), k2); r[1] += .12 * math.sin(math.pi * cl((t - 22.2) / .45)); d = mix(mix(e['d'], [-.35, .72, -.30], k1), list(d6), k2); u = mix(mix(e['up'], [.3, .5, .8], k1), list(U6), k2)
    d = add(d, [0, .10 * kf([(0, 0), (23.0, 1, .4, 'b'), (23.6, -.5, .5), (24.3, 0, .4)], t) + vib(t, 22.65, .08, 18, 5), 0])
    e.update(p=[round(F[0] + r[0], 4), round(r[1] + .01 * math.sin(t * 2.1), 4), round(F[1] + r[2], 4)], d=[round(q, 4) for q in d], up=[round(q, 4) for q in u], m=1, vib=0, dent=[1, 1]); return e
def pato1(t):
    lv = V.LIFT[4]
    if t < T_IR - .25:
        c = A_pato(t)
        if t < 10.4: return c
        c.update(cara([(0, "k_chulo"), (lv + .35, "k_esfuerzo"), (H6 + .3, "k_chulo"), (16.35, "k_contento"), (17.75, "k_chulo"), (19.3, "k_contento"), (20.0, "k_chulo")], t))
        if t < lv: c['talk'] = habla(t, 12.1, 13.6); c['head'] = [0, 10 + 5 * (c['talk'] > .5), kf([(0, 5), (11.2, -3, .3, 'b'), (12.15, 6, .2, 'b'), (12.9, 1, .25, 'b')], t)]; c['look'] = [6, 20]
        q = ss(T_M2, T_M2 + .35, t)
        if q:
            e = esc1(t); c['lean'] = mix(c['lean'], kf([(0, 3), (16.4, -3, .3, 'b'), (17.8, 2, .3), (19.35, -4, .2, 'b')], t), q); c['head'] = mix(c['head'], [6, 8, kf([(0, 9), (16.4, -5, .3, 'b'), (17.75, 7, .2, 'b'), (18.9, 2, .3), (19.35, -7, .2, 'b')], t)], q)
            c['look'] = mix(c['look'], kf([(0, [14, 12]), (17.75, [16, -4], .12), (18.7, [12, 12], .15), (19.3, [16, -2], .12)], t), q); k = ss(15.35, 15.7, t); c['reach'] = dict(L=mix(c['reach']['L'], on(e['p'], e['d'], -.03, -.05), k), R=mix(c['reach']['R'], on(e['p'], e['d'], .42, -.05), k))
        return pest(c, t, (11.5, 12.75, 15.9, 17.2, 18.5))
    e = esc1(t); L1, L2 = 33.72, 34.12                                                            # dos balas: se aparta un palmo, sin abrir los ojos
    c = C("pt", t, 0, 0, cara([(0, "k_chulo"), (21.0, "k_contento"), (21.9, "k_chulo"), (24.35, "k_contento")], t), P2((60, 200), (60, 200)), kf([(0, [16, -2]), (20.5, [0, 0], .15), (22.95, [-14, -8], .2), (23.55, [14, -10], .2), (24.1, [0, 0], .2)], t),
          [0, kf([(0, 4), (22.3, 10, .2, 'b'), (22.95, -8, .3), (24.3, 8, .35, 'b'), (24.9, -2, .4)], t), kf([(0, -7), (20.6, 3, .3, 'b'), (22.95, -6, .3, 'b'), (23.55, 7, .3, 'b'), (24.3, 0, .4), (24.95, 5, .5), (30.6, -3, .5), (32.1, 4, .4), (L1, -9, .1, 'b'), (L2, 10, .1, 'b'), (34.6, 0, .4)], t)],
          kf([(0, -4), (20.5, 2, .2), (22.4, -3, .2, 'b'), (30.8, 2, .5), (32.2, -2, .5), (L1, -13, .1, 'b'), (L2, 12, .12, 'b'), (34.6, 0, .35, 'b')], t) + 1.0 * N(t, 3), punos=1, legIK={"hip": [0, 12], "L": [-60, 0], "R": [60, 0], "kneeOut": .4}, squash=round(.12 * math.exp(-(t - T_SOL) * 7) if t > T_SOL else 0, 3))
    anda(c, t, [(T_IR, T_SOL, (PX, .35), (0, -2.35))]); c['reach'] = Q.coge(e['p'], e['d']) if t < 22.42 or t > 27 else Q.cogeI(e['p'], e['d']); k = ss(T_IR - .25, T_IR + .1, t)
    if k < 1: c['reach'] = dict(L=mix(on(e['p'], e['d'], -.03, -.05), c['reach']['L'], k), R=mix(on(e['p'], e['d'], .42, -.05), c['reach']['R'], k)); c['reach'] = c['reach'] if k > .5 else dict(L=on(e['p'], e['d'], -.03, -.05), R=on(e['p'], e['d'], .42, -.05))
    if t < 22.42: c['reach'].pop('R' if k <= .5 and t > 20.36 else 'L' if k > .5 else 'x', 0); c['pose']['L']['d'] = [90, 330 + 60 * math.sin(t * 7)]          # al hombro con una mano; la otra acompaña el paso
    return c
def palo(t):                                                                                     # el palo que hace de espada: lo saca del cinturón, estocada, y lo tira
    if not 18.3 < t < 22.6: return None
    a = kf([(0, -100), (18.42, 78, .26, 'b'), (18.95, 34, .14, 'b'), (19.3, 82, .2, 'b'), (19.55, 38, .13, 'b')], t)
    return a
def sg1(t):
    if t < 10.35: return A_sg(t)
    if t > 26.6: return []                                                                       # la cámara ya mira a la selva: se queda fuera de plano
    G = lambda *z: sum(math.exp(-(t - q) * 6) for q in z if t >= q); q6 = math.exp(-(t - H6) * 6) if t >= H6 else 0
    L = kf([(0, [200, 60]), (11.0, [260, 40], .2), (12.25, [-60, -420], .18, 'b'), (13.4, [-110, -240], .2), (15.3, [230, 60], .25, 'b'), (16.6, [-150, 260], .25), (17.7, [430, -90], .18, 'b'), (18.35, [-160, 250], .14), (18.45, [180, -430], .2, 'b'), (18.95, [470, -120], .12, 'b'), (19.3, [200, -400], .18, 'b'), (19.55, [490, -110], .11, 'b'), (20.1, [160, -430], .15, 'b'), (20.4, [300, -330], .2, 'b'), (22.0, [-10, 430], .3), (23.6, [-120, -150], .25, 'b')], t)
    R = kf([(0, [120, 260]), (11.0, [250, 40], .2), (12.25, [-60, -420], .18, 'b'), (13.4, [-110, -240], .2), (15.3, [230, 60], .25, 'b'), (16.6, [-150, 260], .25), (18.4, [-150, 250], .1), (20.35, [300, -330], .2, 'b'), (22.0, [-10, 430], .3), (23.75, [-120, -150], .25, 'b')], t)
    ab = 11.0 < t < 15.2 or 20.3 < t < 22; c = C("sg", t, 1.2, .25, cara([(0, "k_rabia"), (10.95, "k_sorpresa"), (13.35, "k_esfuerzo"), (H6 + .2, "k_sorpresa"), (16.7, "k_chulo"), (17.65, "k_contento"), (18.4, "k_chulo"), (19.85, "k_contento"), (20.45, "k_sorpresa"), (22.1, "k_chulo"), (23.6, "k_sorpresa")], t), P2(L, R, "open" if ab else "point" if 17.65 < t < 18.3 else "fist", "open" if ab else "fist", 1, 1),
        kf([(0, [-14, 14]), (11.0, [-14, 6], .1), (12.3, [-6, -14], .12), (13.0, [-14, 12], .12), (15.3, [-14, 10], .15), (17.7, [-14, 2], .1), (20.4, [-10, 0], .1), (22.9, [6, 0], .2)], t), [0, kf([(0, 6), (11.0, -10, .15, 'b'), (12.3, -16, .15, 'b'), (13.35, 14, .2), (15.2, 12, .3, 'b'), (17.6, -6, .2, 'b'), (18.9, 8, .12, 'b'), (19.3, -8, .15), (19.55, 8, .1, 'b'), (20.2, -8, .2)], t), kf([(0, -5), (11.0, 7, .15, 'b'), (12.3, -8, .15, 'b'), (12.8, 6, .2, 'b'), (15.3, -8, .3), (16.7, 5, .25, 'b'), (17.7, -9, .15, 'b'), (18.5, 6, .2, 'b'), (18.95, -6, .12, 'b'), (19.9, 9, .2, 'b'), (20.45, -4, .2)], t)],
        kf([(0, -5), (10.95, 3, .15, 'b'), (11.5, 2, .3), (12.3, 7, .15, 'b'), (13.4, 10, .3), (15.4, -9, .35, 'b'), (16.7, 2, .3), (17.7, -4, .16, 'b'), (18.4, 7, .2, 'b'), (18.95, -6, .11, 'b'), (19.3, 5, .2), (19.55, -7, .1, 'b'), (19.95, 5, .25, 'b'), (20.45, 8, .15, 'b'), (21.2, 0, .3)], t) + .8 * N(t, 1), squash=round(.14 * q6 + .05 * G(18.98, 19.58), 3), air=round(bota(t, H6 + .03, .14, .22, .25) + risas(t, (19.95, 20.13), .04), 3), legIK={"hip": [0, 14 + 60 * q6 + 40 * ss(13.4, 13.7, t) * (1 - ss(15.0, 15.3, t))], "L": [-60 - 90 * G(18.98, 19.58), 0], "R": [60, 0], "kneeOut": .5})
    if 15.7 < t < 22.1:                                                                          # ya está al otro lado del herrero: todo en espejo
        c['pose'] = dict(L=c['pose']['R'], R=c['pose']['L']); c['lean'] *= -1; c['head'][2] *= -1; c['look'][0] *= -1
    if t < 10.75: c['reach'] = dict(L=mix([.42, .84, 1.10], [.80, 1.0, .7], ss(10.45, 10.75, t)))
    c['talk'] = habla(t, 17.6, 19.9); anda(c, t, [(11.25, 11.95, (1.2, .25), (1.34, -.50)), (14.95, 16.45, (1.34, -.50), (-1.26, -.10)), (22.2, 22.9, (-1.26, -.10), (-1.18, .95))])
    return [pest(c, t, (11.8, 14.1, 16.3, 21.4))]
def tp1(t):
    if t < 16.0: return A_topo(t)
    if t < 16.95 or 26.6 < t < 30.6 or t > 34.6: return []
    if t > 30: return tp8(t)
    J = (18.75, 18.95, 19.12, 19.62, 19.8, 19.97, 20.2); j = risas(t, J, .06); s = ss(18.65, 18.8, t) * (1 - ss(20.4, 20.55, t)); b = kf([(0, [40, 200]), (17.75, [-90, 280], .2, 'b'), (18.65, [-190, 290], .15), (20.45, [330, -400], .16, 'b'), (21.4, [-10, 430], .3)], t); a = kf([(0, [40, 200]), (17.75, [-90, 280], .2), (18.7, [470, -150], .16, 'b'), (19.6, [-190, 290], .2), (20.45, [330, -400], .16, 'b'), (21.4, [-10, 430], .3)], t)
    c = C("tp", t, 1.10, .10, cara([(0, "k_chulo"), (18.6, "k_contento"), (20.45, "k_sorpresa"), (23.6, "k_chulo")], t), P2(a, b, "point" if 18.7 < t < 19.6 else "open", "open"), kf([(0, [-12, 2]), (18.7, [-14, -6], .1), (20.45, [-10, 0], .1)], t), [0, 5 - 60 * j - 8 * s, kf([(0, -4), (17.8, 6, .2, 'b'), (18.7, -10, .15, 'b'), (19.6, 8, .2, 'b'), (20.45, -4, .15, 'b')], t)], kf([(0, 0), (18.7, 9, .18, 'b'), (19.6, -7, .25, 'b'), (20.45, 6, .12, 'b'), (21, 0, .3)], t) + N(t, 2), air=round(j + bota(t, 20.47, .12, .2, .2), 3), squash=round(.05 * s * abs(math.sin(t * 15)), 3))
    if t < 17.75: return [anda(c, t, [(16.95, 17.75, (3.6, .05), (1.10, .10))], corre=1)]
    return [pest(anda(c, t, [(20.6, 21.2, (1.10, .10), (-.72, -.98)), (22.2, 22.9, (-.72, -.98), (-.62, .35))], corre=1), t, (18.2, 21.2, 24))]
def tp8(t):                                                                                       # contestan los cinco: el topo, tapándose la boca, y se tira de cabeza
    sal = t - 33.74; c = C("tp", t, -.98, -1.35, cara([(0, "k_chulo"), (31.32, "k_contento"), (32.35, "k_sorpresa")], t), P2(*[kf([(0, [-10, 330]), (31.35, [230, -330], .16, 'b'), (32.0, [-150, 250], .2), (32.4, [-120, -150], .14, 'b')], t)] * 2, "open", "open"), kf([(0, [12, 0]), (32.35, [4, -4], .1), (32.8, [12, 0], .12), (33.2, [0, -4], .1)], t), [0, 4, kf([(0, 4), (31.35, -7, .15, 'b'), (32.0, 5, .2), (32.4, -6, .12, 'b'), (32.85, 6, .15, 'b')], t)], kf([(0, 0), (31.35, -5, .15, 'b'), (32.4, 6, .12, 'b')], t) + N(t, 2), air=round(risas(t, (31.4, 31.58, 31.98), .05), 3))
    if sal > 0: u = cl(sal / .5); c.update(foot=[round(-.98 - 2.3 * u, 3), -1.35 + .3 * u], air=round(.45 * math.sin(math.pi * u), 3), rot=round(-62 * u, 1), lean=0, legIK={"hip": [0, 60], "L": [-150, -120], "R": [130, -60], "kneeOut": .6}, pose=P2((330, -420), (330, -420), "open", "open", 0, 0))
    else: anda(c, t, [(31.0, 31.5, (-3.2, -1.1), (-.98, -1.35))], corre=1)
    return [pest(c, t, (31.8, 32.9))]
LT = (31.30, 31.92)                                                                               # los dos disparos del largo (y falla)
def fus1(t):
    """fusil del largo: a la espalda → lo saca girando, encara, dispara dos veces"""
    x, z = lg1(t, 1)['foot'][0], lg1(t, 1)['foot'][-1]; k = back(cl((t - 30.75) / .3), 1.6); y = bota(t, 30.72, .18, .3, 0); r = sum(math.exp(-(t - h) * 11) for h in LT if t >= h); sus = ss(32.45, 32.7, t)
    p = [x + .20 - .16 * k + .05 * r, 1.0 + .16 * k + y - .10 * sus, z + .28 + .06 * r]; d = mix([.25, .95, 0], [-.62, .06 + .30 * r - .45 * sus, -.62], k); return p, d
def lg1(t, solo=0):
    if t < 17.0 and not solo: return []
    J = (18.72, 18.9, 19.1, 19.6, 19.76, 19.95); j = risas(t, J, .05); r = sum(math.exp(-(t - h) * 9) for h in LT if t >= h); sal = t - 33.62
    a = kf([(0, [40, 220]), (18.65, [-190, 300], .16, 'b'), (19.55, [60, 330], .15, 'b'), (20.5, [300, -330], .16, 'b'), (21.7, [-10, 430], .3), (23.7, [320, -380], .2, 'b'), (24.8, [-10, 430], .35)], t); b = kf([(0, [40, 220]), (18.65, [-190, 300], .16, 'b'), (20.5, [300, -330], .16, 'b'), (21.7, [-10, 430], .3), (23.8, [200, -200], .2, 'b'), (24.8, [-10, 430], .35)], t)
    c = C("lg", t, .52, -.95, cara([(0, "k_chulo"), (18.6, "k_contento"), (20.5, "k_sorpresa"), (30.6, "k_rabia"), (32.3, "k_sorpresa")], t), P2(a, b, "open", "open"), kf([(0, [-12, 6]), (19.6, [-8, 16], .15), (20.5, [-12, 4], .1), (30.7, [-10, 0], .1), (32.35, [6, 0], .1), (32.75, [-12, 0], .1), (33.1, [0, -6], .1)], t), [0, 4 + 50 * j + 22 * ss(19.55, 19.7, t) * (1 - ss(20.35, 20.5, t)), kf([(0, 5), (18.7, -9, .16, 'b'), (19.6, 6, .2, 'b'), (20.5, 5, .15, 'b'), (30.8, -5, .15, 'b'), (32.35, 9, .12, 'b'), (32.8, -7, .12, 'b')], t)],
          kf([(0, 0), (18.7, 7, .2, 'b'), (19.55, -6, .2, 'b'), (20.45, 6, .15, 'b'), (21, 0, .3), (30.7, -6, .2, 'b'), (32.35, 6, .12, 'b')], t) + 7 * r + N(t, 5), air=round(j, 3), squash=round(.06 * r, 3))
    legs = [(17.05, 17.9, (3.6, -1.1), (.52, -.95)), (20.6, 21.15, (.52, -.95), (-1.35, -1.3)), (22.3, 23.3, (-1.35, -1.3), (1.15, .6))]
    if t < 17.9: anda(c, t, legs[:1], corre=1)
    elif t < 25.9: anda(c, t, legs[1:])
    else: anda(c, t, [(30.55, 31.05, (2.3, -.7), (.92, -1.2))], corre=1)                              # llega corriendo por la derecha
    if solo: return c
    if 26.6 < t < 30.5 or t > 34.6: return []
    if t > 30.5:
        p, d = fus1(t); c['pose'] = P2((40, 60), (90, 30)); c['reach'] = dict(R=[p[0], p[1] - .04, p[2]], L=add(p, d, .40)); c['reach']['L'][1] -= .05
        c.setdefault('legIK', {"hip": [0, 30 + 30 * r], "L": [-90, 0], "R": [90, 0], "kneeOut": .5})
        if sal > 0: u = cl(sal / .55); c.update(foot=[round(.92 + 2.3 * u, 3), -1.2 + .3 * u], air=round(.55 * math.sin(math.pi * u), 3), rot=round(62 * u, 1), lean=0, legIK={"hip": [0, 60], "L": [-150, -120], "R": [130, -60], "kneeOut": .6}, pose=P2((330, -420), (330, -420), "open", "open", 0, 0)); c.pop('reach')
    return [pest(c, t, (18.3, 21.9, 32.6))]
# ---- los cinco: ya están ahí agachados; se abren las hojas y espían; se cierran y solo queda verde; asoman los cañones; hombro con hombro
AB = [(26.45, 26.85), (29.05, 29.40), (34.85, 35.25)]
def abre(t): return round(cl(kf([(0, 0), (26.45, 1, .42, 'b'), (29.05, 0, .36), (34.85, 1, .4, 'b')], t), 0, 1.08), 3)
def cinco1(t):
    if not (25.9 < t < 29.75 or 34.6 < t < CUT1 + .1): return []
    o = []; L9 = t > 32
    for i, (w, x0) in enumerate(Q.FILA):
        up = back(cl((t - 26.72 - .09 * i) / .26), 1.9) * (1 - ss(29.0 + .07 * (i if i != 1 else 5), 29.2 + .07 * (i if i != 1 else 5), t)) if not L9 else back(cl((t - 34.95 - .06 * i) / .24), 1.7); ag = 1 - up
        emp = [35.62 - .0 + .10 * (4 - i)]; q = sum(math.exp(-(t - z) * 5) * math.sin((t - z) * 13) for z in emp if t > z); jn = ss(35.5, 36.1, t); x = x0 * (1 - .10 * jn)              # el pelirrojo empuja y se aprietan en cadena
        air = 0; lean = 1.2 * N(t, i); hd = [0, 0, 3 * N(t * .9, i * 2)]; a = b = [-10, 330]; lk = [0, 4]; ho = "fist"; fr = 1
        if not L9:
            if i == 0: a, b = [-10, 330], kf([(0, [-10, 330]), (27.0, [-60, -330], .2, 'b'), (28.6, [-10, 330], .2)], t); lk = kf([(0, [0, 4]), (27.1, [8, 0], .1), (27.9, [-8, 2], .1), (28.7, [12, 0], .1)], t); hd[2] += kf([(0, 0), (27.1, -7, .2, 'b'), (27.9, 6, .2, 'b')], t)
            if i == 1: a = b = kf([(0, [-10, 330]), (27.4, [-130, -230], .18, 'b'), (28.9, [-10, 330], .2)], t); air = risas(t, (27.6, 27.78, 27.95, 28.4, 28.56), .035); hd[1] = 10; ho = "open"
            if i == 2: air = bota(t, 27.15, .30, .34, .0) + bota(t, 27.75, .36, .38, .0) + bota(t, 28.4, .42, .42, .0); a = b = mix([-10, 330], [250, -120], cl(air * 5)); lk = [0, -8]; ho = "open"                      # el pequeño no llega: salta para ver
            if i == 3: a = kf([(0, [-10, 330]), (27.25, [330, -60], .18, 'b'), (28.1, [150, 200], .2), (28.35, [360, -90], .16, 'b')], t); lk = kf([(0, [0, 4]), (27.6, [12, -2], .1), (28.3, [-4, 4], .1)], t); lean += kf([(0, 0), (27.55, 6, .18, 'b'), (28.3, -2, .2)], t); ho = "point"
            if i == 4: b = kf([(0, [-10, 330]), (27.5, [-150, 250], .2)], t); lean += kf([(0, 0), (27.65, -7, .16, 'b'), (28.2, 3, .25, 'b')], t); lk = [-10, 2]
        else:
            lean += -9 * q - 2 * jn * (i - 2); a = b = kf([(0, [-10, 330]), (35.2 + .08 * i, [160, -40] if i % 2 else [-150, 240], .2, 'b'), (36.3, [-150, 250], .25, 'b')], t); lk = kf([(0, [0, 4]), (35.5, [-12, 0] if i > 2 else [12, 0], .1), (36.35, [0, 0], .12)], t)
            if i == 2: air = .24 * back(cl((t - 36.12) / .16), 2.2) * (t > 36.12); a = b = kf([(0, [-10, 330]), (36.1, [260, -200], .15, 'b')], t); ho = "open"                                  # al pequeño lo estrujan y sale para arriba
        F = {0: [(0, "k_chulo"), (28.6, "k_contento"), (35, "k_contento"), (36.3, "k_chulo")], 1: [(0, "k_chulo"), (27.35, "k_contento"), (35, "k_chulo"), (35.9, "k_contento")], 2: [(0, "k_chulo"), (27.7, "k_contento"), (35, "k_rabia"), (36.12, "k_sorpresa")], 3: [(0, "k_chulo"), (27.6, "k_contento"), (28.4, "k_chulo"), (36, "k_contento")], 4: [(0, "k_contento"), (27.6, "k_chulo"), (35, "k_contento"), (36.2, "k_chulo")]}[i]
        c = C(w, t, round(x, 3), round(EZ + .02 * i, 3), cara(F, t), P2(a, b, ho, ho, fr, fr), lk, hd, lean, air=round(air, 3), squash=round(.05 * max(0, ag) + (.10 * math.exp(-(t - emp[0]) * 7) if L9 and t > emp[0] else 0), 3), legIK={"hip": [0, round(16 + V.HAG[i] * max(0, ag) + (14 if air > .01 else 0), 1)], "L": [-55, 0], "R": [55, 0], "kneeOut": .7})
        hun = ss(29.28 + .04 * i, 29.62 + .02 * i, t) if not L9 else 1 - ss(34.62, 34.9 + .03 * i, t)          # se agachan del todo antes de irse: ninguna punta de gorro desaparece a la vista
        if hun > 0: f_ = c['foot']; c['foot'] = [f_[0], round((f_[1] if len(f_) == 3 else 0) - .75 * hun, 4), f_[-1]]
        o.append(c)
    return o
T_CAN = [32.30 + .17 * i for i in range(5)]; T_FUEGO = [33.50 + .11 * i for i in range(5)] + [34.0 + .10 * i for i in range(5)]
def canon(i, t):                                                                                  # un cañón de fusil que asoma entre las hojas y apunta al largo
    x = Q.FILA[i][1] * 1.02; k = back(cl((t - T_CAN[i]) / .14), 2.4) * (1 - ss(34.62 + .03 * i, 34.8 + .03 * i, t)) if t > T_CAN[i] else 0; r = sum(math.exp(-(t - z) * 16) for z in (T_FUEGO[i], T_FUEGO[5 + i]) if t >= z)
    B = [.55 - .12 * i, 1.15, -1.2]; p = [x, 1.18 + .16 * (i % 2), -7.55 + .85 * k - .12 * r]; d = [B[j] - p[j] for j in range(3)]; n = math.sqrt(sum(q * q for q in d)); return k, p, [q / n for q in d]
K1 = V.KA + [(11.15, (.74, 1.94, 5.0), (.56, 1.11, .3), 51), (12.0, (.66, 1.9, 5.5), (.46, 1.16, .1), 50), (12.75, (.95, 1.92, 5.7), (.56, 1.18, .1), 51), (13.6, (.98, 1.98, 6.5), (.55, 1.22, .1), 51), (14.95, (.60, 2.0, 6.3), (.50, 1.28, .1), 51), (15.7, (.02, 1.68, 4.3), (-.18, 1.12, .5), 46), (16.7, (-.42, 1.70, 4.55), (-.52, 1.27, .5), 48), (17.85, (-.12, 1.93, 6.3), (-.12, 1.20, .1), 50),
      (19.2, (.30, 1.98, 6.6), (-.10, 1.26, .0), 51), (20.35, (.50, 2.0, 6.8), (-.06, 1.22, -.2), 51), (21.2, (2.8, 2.5, 4.0), (-.1, 1.05, -.7), 48), (21.8, (3.95, 2.7, .3), (-.1, 1.0, -1.5), 48), (22.35, (3.75, 2.25, -3.3), (0, 1.05, -2.1), 47), (22.9, (1.95, 1.85, -5.9), (0, 1.08, -2.3), 47), (23.45, (.25, 1.62, -6.5), (0, 1.1, -2.35), 47),
      (24.9, (-.05, 1.48, -5.95), (0, 1.13, -2.35), 42), (25.4, (.35, 1.52, -6.25), (0, 1.1, -2.4), 44), (25.8, (1.95, 1.8, -5.7), (0, 1.1, -2.5), 45), (26.15, (3.6, 2.35, -3.4), (-.02, 1.05, -3.0), 48), (26.45, (3.3, 2.8, -.9), (.0, 1.0, -5.0), 51), (26.75, (1.6, 2.65, -1.0), (.1, 1.05, -7.4), 53), (27.15, (.35, 2.4, -1.75), (0, 1.1, EZ), 53),
      (29.4, (-.25, 2.2, -2.05), (0, 1.12, EZ), 52), (30.4, (-.9, 2.2, -1.7), (-.05, 1.15, -8.2), 51), (30.85, (-1.9, 2.3, -.3), (.1, 1.12, -6), 51), (31.3, (-1.1, 2.15, 2.1), (.12, 1.1, -3.2), 51), (32.2, (.0, 2.02, 4.5), (.22, 1.16, -3), 53), (33.5, (.30, 1.98, 4.5), (.24, 1.16, -3), 53), (34.45, (.40, 1.9, 3.8), (.05, 1.16, -3), 51), (35.0, (-1.0, 2.35, 1.5), (.05, 1.1, -6.3), 51), (35.6, (-1.75, 2.6, -1.6), (-.05, 1.08, EZ), 51), (CUT1 + .05, (-1.35, 2.4, -2.35), (0, 1.12, EZ), 48)]
V.KA = K1; V.escA = lambda t: esc1(t) if t < 60 else esc_sg(t)
V.pato_A = lambda t: pato1(t) if t < 60 else A_pato(t); V.topo_A = lambda t: tp1(t) + lg1(t); V.sargento_A = sg1
def visibles(S):
    p, l = S['p'], S['l']; v = [l[i] - p[i] for i in range(3)]; n = math.dist(l, p); r = []; fuera = ('pt',) if S['name'] == 'A' and 26.75 < S["t"] < 30.72 else ()          # con la cámara delante de él no puede asomar la pluma
    for c in S['chars']:
        f = c['foot']; q = [f[0] - p[0], .9 - p[1], f[-1] - p[2]]
        if c['who'] not in fuera and sum(a * b for a, b in zip(v, q)) / n > 1.1: r.append(c)
    S['chars'] = r; return S
def st1(t):
    S = V.stateA(t)
    if t < 10.35: return S
    o, fx = S['obj3'], S['fx']; S['abre'] = abre(t)
    if 22.3 < t < 26.2: S['hide'] = ["telon", "tallos"]                                           # la cámara está dentro de la selva
    if t > 25.9: S['chars'] += cinco1(t)
    a = palo(t)
    if a is not None:
        c = next(c for c in S['chars'] if c['who'] == 'sg'); x = t - 19.93; H = [c['foot'][0], c['foot'][-1]]
        P = kf([(0, [.10, .82, .30]), (18.42, [.52, 1.62, .92], .22, 'b'), (18.95, [.60, 1.90, .95], .12, 'b'), (19.3, [.50, 1.66, .92], .18, 'b'), (19.55, [.62, 1.92, .95], .11, 'b')], t); th = math.radians(a); D = [math.cos(th), math.sin(th), 0]
        if x < 0: hp = [H[0] + P[0], P[1], H[1] + P[2]]; c['reach'] = dict(R=hp); o.append(dict(k="espada3", p=[round(q, 4) for q in hp], r=[0, 0, round(th, 4)], s=1.0))
        else:
            u = cl(x / .56); A = [-.64, 1.92, .85]; B = [1.02, .80, .98]; o.append(dict(k="espada3", p=[round(q, 4) for q in add(mix(A, B, u), [0, 4 * 1.25 * u * (1 - u), 0])], r=[0, 0, round(mix(math.radians(38), math.radians(-94 - 720), u) + vib(t, 20.49, .22, 34, 5), 4)], s=1.0))      # da dos vueltas en el aire y se clava
    if 16.42 < t < 16.95: e = V.escA(t); u = (t - 16.42) / .5; fx.append(dict(t="brillo", p=on(e['p'], e['d'], .88, .03), r=round(4 + 24 * math.sin(math.pi * cl(u)), 1)))
    x = t - H6                                                                                    # el martillazo gordo: polvo en corona
    if 0 <= x < .7: o += [dict(k="polvo3", p=[.1 + math.cos(k) * (.5 + 1.3 * x), .1 + .2 * x, 1.0 + math.sin(k) * (.5 + 1.3 * x)], s=round(.25 + .8 * x, 3), o=round(.6 * (1 - x / .7), 3)) for k in (0, 1.05, 2.1, 3.14, 4.2, 5.2)]
    for tz, X, Z in ((T_SOL, 0, -2.3), (17.72, 1.10, .15), (17.85, .52, -.9), (31.02, .92, -1.15)):
        x = t - tz
        if 0 <= x < .5: o += [dict(k="polvo3", p=[X + s * (.15 + .7 * x), .08 + .2 * x, Z + .05], s=round(.16 + .5 * x, 3), o=round(.55 * (1 - x / .5), 3)) for s in (-1, 1)]
    if 24.4 < t < 26.4: y = t - 24.4; o.append(dict(k="hojita3", p=[-.5 + .5 * math.sin(y * 2.4), 2.1 - .55 * y, -2.95], r=[1.1 + y, .3 + y, .7 * math.sin(y * 3)], s=.95))
    for ta, X in ((26.45, 0), (29.05, 0), (34.85, 0)): o += hojas(t, ta, 9, [X, 1.5, -6.0], sd=int(ta), w=3.4, dur=1.7)
    if 29.75 < t < 30.9: S['tiembla'] = dict(x=.4, a=round(.16 * math.sin(math.pi * cl((t - 29.75) / 1.1)), 3))
    if t > 30.5 and t < 34.6:
        p, d = fus1(t); s = t - 33.62
        if s > 0: p = [.96 + 1.5 * s, 1.0 + 2.6 * s - 4.6 * s * s, -.95]; d = [math.cos(9 * s + 3.6), math.sin(9 * s + 3.6), .2]      # gira por abajo y hacia fuera: no pasa por la cara del herrero
        if p[1] > .05: o.append(dict(k="fusil3", p=[round(q, 4) for q in p], d=[round(q, 4) for q in d]))
        for i, h in enumerate(LT):                                                                # dispara y falla: solo saltan hojas
            x = t - h; p, d = fus1(h - .001); A = add(p, d, .92); B = [-1.0 + .75 * i, 1.7 - .4 * i, -6.0]
            if 0 <= x < .07: fx.append(dict(t="disparo", p=A, p2=B, r=58 if x < .035 else 36)); S['flash'], S['flashP'] = 1.0, [A[0], A[1] + .3, A[2] + .4]
            if 0 <= x < .1: k = x / .08; fx.append(dict(t="traz", a3=mix(A, B, cl(k)), b3=mix(A, B, cl(k - .5)), w=6))
            o += hojas(t, h + .08, 8, B, sd=70 + i, w=.9, dur=1.6)
        for i in range(5):
            k, q, d = canon(i, t)
            if k > .01: o.append(dict(k="fusil3", p=[round(v, 4) for v in q], d=[round(v, 4) for v in d]))
            if t < T_CAN[i] + 1.2: o += hojas(t, T_CAN[i], 2, [q[0], 1.4, -6.2], sd=80 + i, w=.4, dur=1.2)
        for n, h in enumerate(T_FUEGO):
            i = n % 5; x = t - h; k, q, d = canon(i, h - .001); A = add(q, d, 1.03); B = [[1.7, .02, -.5], [-1.05, 1.6, .5], [1.25, .02, .3], [1.15, 1.75, .5], [.7, .02, -.6], [-.7, .02, -.9], [1.5, .02, .2], [1.25, 1.2, .5], [1.0, .02, -.4], [-.95, 1.9, .5]][n]
            u_ = proyecta(S['p'], S['l'], S['fov'], A); h_ = proyecta(S['p'], S['l'], S['fov'], (0, 1.2, -2.35)); tapa = abs(u_[0] - h_[0]) < 235          # detrás del herrero: que no parezca que le dan en la cara
            if 0 <= x < .08: tapa or fx.append(dict(t="disparo", p=A, p2=B, r=50 if x < .04 else 32)); S['flash'], S['flashP'] = 1.8, [A[0], A[1] + .4, A[2] + .7]
            if 0 <= x < .10 and not tapa: k = x / .08; fx.append(dict(t="traz", a3=mix(A, B, cl(k)), b3=mix(A, B, cl(k - .5)), w=6))
            if B[1] < .1 and .06 <= x < .5: y = x - .06; o += [dict(k="polvo3", p=[B[0], .08 + .7 * y, B[2]], s=round(.12 + .5 * y, 3), o=round(.7 * (1 - y / .44), 3))]; o += chispas(t, h + .06, 5, [B[0], .06, B[2]], 1.4, .045, 100 + n)
    return visibles(S)
# ============================== TRAMO 2 · EL JARDÍN ==============================
XB, BZ = .5, -3.4; J = lambda x: JX + x; T_AGUA, T_UNO, T_DEDO, T_ABAN = 38.75, 40.05, 42.55, 43.42
def boq(t):                                                                                       # punta de la manguera (tiembla con el agua)
    g = [J(-.42), .98 + .012 * math.sin(t * 41) * (t > T_AGUA), 2.70]; g = add(g, kf([(0, [0, -.10, .10]), (38.1, [0, .10, 0], .3, 'b'), (T_AGUA, [0, 0, .08], .08), (T_AGUA + .1, [0, 0, 0], .3, 'b'), (T_ABAN, [0, .03, .10], .07), (T_ABAN + .1, [0, 0, 0], .3, 'b')], t))
    k = ss(37.5, 37.6, t) * (1 - ss(38.5, 38.62, t)); g[1] += .17 * k * math.sin((t - 37.5) * 17); g[0] += .05 * k * math.sin((t - 37.5) * 17 + 1); k = ss(T_DEDO, T_ABAN, t) * (t < T_ABAN); g[1] += .022 * k * math.sin(t * 61); g[0] += .015 * k * math.cos(t * 53)      # la sacude · la presión la hace temblar
    sw = kf([(0, 0), (43.75, -.10, .3), (44.1, .12, .4)], t); return g, [.17 + sw, .16, -1]
def mang(g, t): x, y, z = g; w = .05 * math.sin(t * 9) * math.exp(-max(0, t - T_AGUA) * 2) * (t > T_AGUA); return dict(k="manguera3", pts=[[round(v, 4) for v in p] for p in ([J(-5.4), .82, 1.35], [J(-5.2), .3, 1.8], [J(-4.6), .05, 2.4], [J(-3.4), .05, 3.0 + w], [J(-2.6), .05, 2.3 - w], [J(-3.3), .05, 1.7], [J(-2.0), .05 + abs(w), 2.2 + w], [x - .5, .1 + abs(w), z + .75], [x - .3, .45, z + .5 + w], [x - .1, y - .1, z + .2], [x, y, z])])
def pj2(t):
    g, d = boq(t); k = ss(T_DEDO - .35, T_DEDO, t); th = add(g, d, .20); r = math.exp(-(t - T_ABAN) * 5) if t > T_ABAN else 0
    c = C("pj", t, J(-.82), 2.5, cara([(0, "k_contento"), (38.6, "k_chulo"), (40.3, "k_contento"), (41.6, "k_chulo"), (T_DEDO + .1, "k_contento"), (43.35, "k_chulo"), (44.2, "k_contento")], t), P2((60, 200), (200, 60)), kf([(0, [12, -2]), (38.1, [10, 8], .15), (T_AGUA + .1, [14, -2], .12), (41.5, [12, 12], .15), (43.3, [14, -2], .12)], t),
          [0, kf([(0, 0), (38.1, 8, .2, 'b'), (40.2, -8, .2, 'b'), (41.5, 12, .25, 'b'), (43.4, -8, .12, 'b')], t), kf([(0, -4), (38.0, 6, .25, 'b'), (T_AGUA, -6, .12, 'b'), (40.3, 7, .2, 'b'), (41.5, 3, .25), (43.4, -7, .12, 'b'), (44.1, 5, .3, 'b')], t)], kf([(0, 0), (38.0, -4, .25, 'b'), (T_AGUA, -10, .1, 'b'), (39.4, -3, .4), (41.5, 5, .3), (T_ABAN, -13, .1, 'b'), (44.0, -6, .4)], t) + N(t, 4), punos=1, zBias=.2, squash=round(.08 * r, 3), air=round(risas(t, (40.45, 40.62, 40.8), .04), 3), legIK={"hip": [0, 20 + 30 * r], "L": [-70, 0], "R": [70, 0], "kneeOut": .4})
    c['reach'] = dict(L=add(g, [-.10, -.10, .16]), R=mix(add(g, [0, -.02, .05]), [th[0], th[1] + .075, th[2] + .10], k)); return pest(c, t, (38.3, 39.6, 41.2, 43.0))
def banda(t):
    o = []
    for i, (w, x0) in enumerate(Q.FILA):
        X = J(XB + x0); Z = BZ; b = i == 2; h = T_UNO + .28 if b else 99; H = T_ABAN + .30 + .06 * i; q = math.exp(-(t - h) * 5) if t > h else 0; m = t > H; y = t - H; rs = risas(t, [z + .03 * i for z in (40.6, 40.78, 40.96, 41.4, 41.56)], .05) if not b else 0
        lean = N(t, i) * 1.5; a = b_ = [-10, 330]; lk = [-8, 2]; hd = [0, 0, 3 * N(t, i * 3)]; air = rs; ho = "open"
        if t < 40.3:
            a = kf([(0, [-10, 330]), (37.7 + .12 * i, [[240, -420], [-150, 250], [260, -330], [-190, 290], [200, -380]][i], .22, 'b'), (38.75 + .05 * i, [-10, 330], .25)], t); b_ = kf([(0, [-10, 330]), (38.2 + .1 * i, [240, 40], .2, 'b')], t); air += bota(t, 37.75 + .12 * i, .08, .2, .2)
        elif not b: a = kf([(0, [-10, 330]), (40.45 + .05 * i, [-190, 290], .16, 'b')], t); b_ = kf([(0, [240, 40]), (40.5 + .05 * i, [430, -130] if i < 2 else [-190, 290], .18, 'b')], t); a, b_ = (a, b_) if i < 2 else ([430, -130] if t > 40.7 + .05 * i else a, b_); lean += (-9 if i < 2 else 9) * ss(40.45, 40.65, t) * (1 - ss(41.7, 42.1, t)); lk = [10, 6] if i < 2 else [-10, 6]; hd[1] = -10 * ss(40.45, 40.6, t) * (1 - ss(41.8, 42.1, t))
        if b and t > h: a = b_ = [330, -400]; lean += 10 * math.sin((t - h) * 14) * .4 + 8; air += .05 * abs(math.sin((t - h) * 9)); Z -= .22 * ss(h, h + .3, t); lk = [0, 0]; hd[2] = 9 * math.sin((t - h) * 8)
        if b and t > 41.55: a = b_ = mix([330, -400], [120, 330], ss(41.55, 41.8, t)); hd = [0, 14, 0]; lean = 0; air = 0                    # chorreando y con cara de pocos amigos
        if t > 43.2 and not m: a = b_ = [-10, 330] if not b else a
        if m: a = b_ = [330 + 20 * math.sin(t * 19 + i), -420]; u = ss(H, H + .5, t); Z -= .55 * u; air = bota(t, H, .28, .3, .35) + .05 * abs(math.sin(y * 9 + i)); lean = (7 + 6 * math.sin(y * 11 + i)) * (1 if i > 1 else -1); hd = [0, -6, 8 * math.sin(y * 9 + i)]; lk = [6 * math.sin(y * 7 + i), -4]; X += (x0 * .16) * u
        c = C("b" + w[1], t, round(X, 3), round(Z, 3), cara([(0, "k_contento" if i % 2 else "k_chulo"), (38.4, "k_contento"), (h if b else 39.6, "k_sorpresa" if b else "k_chulo"), (41.6 if b else 40.4, "k_rabia" if b else "k_contento"), (H, "k_sorpresa")], t), P2(a, b_, ho, ho, 0 if m or (b and t > h) else 1, 0 if m or (b and t > h) else 1), lk, hd, lean, air=round(air, 3), squash=round(.10 * q + (.12 * math.exp(-y * 7) if m else 0), 3)); o.append(c)
    return o
K2 = [(CUT1, (J(.02), 3.0, 8.5), (J(.10), 1.0, -1.0), 47), (38.6, (J(-.45), 3.0, 8.0), (J(.05), .95, -1.0), 47), (40.2, (J(.10), 2.85, 7.8), (J(.05), .92, -1.4), 48), (41.45, (J(.20), 2.5, 7.4), (J(-.06), .95, -.2), 48), (42.2, (J(.66), 2.05, 4.75), (J(-.38), 1.20, 2.35), 48), (42.95, (J(.62), 2.0, 4.7), (J(-.43), 1.19, 2.35), 47), (43.2, (J(.35), 2.35, 6.2), (J(-.36), 1.08, 1.2), 48), (43.55, (J(.0), 2.8, 7.7), (J(-.04), .9, -1.0), 48), (CUT2 + .05, (J(-.05), 3.0, 8.0), (J(.05), .85, -1.6), 47)]
def st2(t):
    p, l, f = camara(K2, t); a = .03 * math.exp(-(t - T_ABAN) * 7) if t > T_ABAN else 0; S = dict(name="J", p=[p[0] + .012 * N(t * .6) + a * math.sin(t * 60), p[1] + .01 * N(t * .5, 1) + a * math.cos(t * 53), p[2]], l=l, fov=f, t=t, mood="jardin"); g, d = boq(t); o = [mang([round(v, 4) for v in g], t)]
    m = back(cl((t - T_DEDO) / .16), 2.2) if t > T_DEDO else 0; ap = round(m, 3); o.append(dict(k="punta3", p=[round(v, 4) for v in g], d=[round(v, 4) for v in d], m=ap)); B = add(g, d, .29); hit = [J(XB + .03), .95, BZ + .28]
    if T_AGUA < t < T_ABAN:
        u = lin(T_AGUA, T_UNO + .28, t); lg = u ** .8; to = mix(add(B, d, .2), hit, lg); to[1] = mix(.35, hit[1], ss(.5, 1, lg)) if lg > .1 else B[1]; w = .055
        if t > T_DEDO - .1: k = ss(T_DEDO - .1, T_DEDO + .25, t); to = mix(hit, add(B, [.05, -.55, -.55]), k); w = mix(.055, .022, k)                 # el dedo tapa: el chorro se ahoga y escupe
        o.append(dict(k="chorro3", p=[round(v, 4) for v in B], to=[round(v, 4) for v in to], h=round(.5 * lg * (1 - ss(T_DEDO - .1, T_DEDO + .2, t)) + .02, 3), w=round(w, 4), u=round((t - T_AGUA) * 1.1, 4)))
        if t > T_DEDO: o += chispas(t, T_DEDO + .02, 14, B, 1.5, .0, 7)
    if t > T_UNO + .3: k = ss(T_UNO + .3, T_UNO + 1.5, t); q = ss(T_ABAN + .3, T_ABAN + 1.2, t); o.append(dict(k="charco3", p=[J(XB), .012, BZ + .3], w=round(.1 + .45 * k + 1.35 * q, 3), l=round(.05 + .2 * k + .12 * q, 3)))
    if t >= T_ABAN:
        x = t - T_ABAN; kk = 1 - (1 - cl(x / .32)) ** 2; ab = back(cl(x / .4), 1.6); cx = XB; yA = .48; o.append(dict(k="agua3", p=[round(v, 4) for v in B], a0=[J(cx - 1.75 * ab), yA, BZ + .45], a1=[J(cx + 1.8 * ab), yA, BZ + .45], h=.10, u=round(.4 + x * .9, 4), kk=round(max(.05, kk), 3)))      # baja y tendida sobre el césped: a la altura del pecho la tapaban ellos
        if x < .16: S['flash'], S['flashP'] = round(.6 * (1 - x / .16), 3), [B[0], B[1] + .6, B[2]]
    S['chars'] = [pj2(t)] + banda(t); S['obj3'] = o; S['fx'] = []; return visibles(S)
# ============================== TRAMO 3 · DEL «A LO ANCHO» AL REMATE (b = segundos del clip B) ==============================
g12, d12 = [.16, .74, -2.75], [-.2, -.03, -1]; bS, bR = 46.72 - B0, 49.22 - B0                      # salen los perdigones · rebobinan
PUMP = (45.62, 45.98)
def esc3(b):
    if b > -.2: 
        e = B_esc(b)
        if b < 11.5: return e
        x = b - 12.02; k = ss(11.5, 11.95, b); F = pie3(b); e['p'] = mix(e['p'], [F[0] + .10, .86, F[1] + .42], k); e['d'] = add(mix(e['d'], [.70, .45, .2], k), [0, -1.15 * math.sin(math.pi * k), 0])      # la punta pasa por abajo, no por la cara
        if x > 0:                                                                                 # se la lanza al topo: vuelta en el aire
            u = cl(x / .42); T_ = tpG(b); P = [.10, .86, -1.18]; e['p'] = add(mix(P, T_[0], u), [0, 4 * .75 * u * (1 - u), 0]); an = math.atan2(.45, .70) - 2 * math.pi * u; e['d'] = mix([.73 * math.cos(an), .84 * math.sin(an), .2], T_[1], ss(.7, 1, u)); e['up'] = [.1, .74, .67]
        e['p'] = [round(v, 4) for v in e['p']]; e['d'] = [round(v, 4) for v in e['d']]; e['vib'] = round(vib(b, 12.44, .02, 40, 6), 4); return e
    e = B_esc(0); k = back(cl((b + 2.33) / .42), 1.4); r = math.exp(-(b - bS) * 6) * ss(bS, bS + .04, b); q = math.exp(-(b - bR - .36) * 10) if b > bR + .36 else 0
    p = add(mix(g12, V.gR, k), [0, .02 * r - .02 * q, .10 * r - .05 * q]); d = add(mix(d12, V.dR, k), [0, .12 * r, 0]); bo = kf([(-99, 0), (PUMP[0] - B0, 1, .09, 'b'), (PUMP[1] - B0, 0, .09, 'b')], b); z = sum(vib(b, q - B0, .05, 34, 9) for q in PUMP); p = add(p, [0, .10 * ss(-6.75, -6.5, b) * (1 - ss(-5.75, -5.45, b)) + z, .05 * z]); d = add(d, [0, .28 * ss(-6.75, -6.5, b) * (1 - ss(-5.75, -5.45, b)) + 2 * z, 0]); e.update(p=[round(v, 4) for v in p], d=[round(v, 4) for v in d], up=mix([0, 1, 0], [0, .1, -1], cl(k)), boca=round(r, 3), bomba=round(bo, 3)); return e
def pie3(b): return anda(dict(foot=[0, -1.6], head=[0, 0, 0]), b, [(12.1, 13.25, (0, -1.6), (PX, .35))])['foot']
M0, MC = (66.22, 66.44, 66.94, 67.14), [.40, 1.02, .84]; maza_ = V.maza
def maza2(t):
    g, d, s_, U, sep, k = maza_(t)
    if M0[0] < t < M0[3]:
        q = ss(M0[0], M0[1], t) * (1 - ss(M0[2], M0[3], t)); u = cl((t - M0[1]) / (M0[2] - M0[1])); g = add(mix(g, MC, q), [0, 4 * .95 * u * (1 - u), 0]); an = V.AS + 134 * q + 720 * u; d, U = V.dirM(an)
    return g, d, s_, U, sep, k
V.maza = maza2
def pato3(b):
    t = b + B0
    if b > 13.55: 
        c = A_pato(t); lv = V.LIFT[5]; c.update(cara([(0, "k_chulo"), (66.45, "k_contento"), (lv + .1, "k_esfuerzo"), (H7 + .2, "k_contento")], t)); k = 1 - ss(lv - .1, lv + .2, t)
        c['look'] = mix(c['look'], [-14, -4], k); c['head'] = mix(c['head'], [0, 4, kf([(0, 5), (66.25, -8, .2, 'b'), (67.0, 4, .25, 'b')], t)], k); c['lean'] = mix(c['lean'], kf([(0, 1), (66.3, -5, .25, 'b'), (66.95, 3, .25, 'b')], t), k); q = ss(13.55, 13.85, b)
        if q < 1: c['reach'] = {s: mix(list(m), v, q) for (s, v), m in zip(sorted(c['reach'].items()), ([PX - .25, .70, .55], [PX + .30, .75, .60]))}
        if M0[1] - .02 < t < M0[2]: u = cl((t - M0[1]) / (M0[2] - M0[1])); c['reach']['R'] = [MC[0], round(MC[1] + .10 * math.sin(math.pi * u), 3), MC[2]]; c['look'] = [10, round(4 - 18 * math.sin(math.pi * u), 1)]; c['head'] = [0, round(4 - 14 * math.sin(math.pi * u), 1), 4]
        return pest(c, t, (66.0, 66.7))
    if b > 11.5:
        S_ = 1 - ss(11.5, 11.95, b); c = C("pt", t, 0, -1.6, cara([(0, "k_contento"), (12.0, "k_chulo"), (12.6, "k_contento"), (13.3, "k_chulo")], t), P2(kf([(0, [60, 200]), (12.0, [300, -300], .12, 'b'), (12.5, [30, 330], .25)], b), kf([(0, [60, 200]), (12.0, [340, -330], .12, 'b'), (12.5, [30, 330], .25)], b), "open", "open"), kf([(0, [4, 0]), (11.9, [14, -6], .1), (12.6, [-6, 10], .15)], b), [0, kf([(0, 0), (11.5, 14, .15), (11.8, -6, .2, 'b'), (12.5, 5, .3)], b), kf([(0, 7), (11.95, 8, .15, 'b'), (12.5, -3, .3)], b)], kf([(0, 0), (11.5, 10, .2), (11.85, -4, .2, 'b'), (12.02, 9, .1, 'b'), (12.5, 0, .3)], b), punos=1, legIK={"hip": [0, 470 * S_], "L": [-150 + 90 * (1 - S_), 0], "R": [150 - 90 * (1 - S_), 0], "kneeOut": .4}, squash=round(.08 * math.exp(-(b - 11.95) * 8) if b > 11.95 else 0, 3))
        anda(c, b, [(12.1, 13.25, (0, -1.6), (PX, .35))])
        if b < 12.05: e = esc3(b); c['reach'] = dict(R=on(e['p'], e['d'], -.02, -.10), L=on(e['p'], e['d'], .42, -.13))
        elif b > 13.2: k = ss(13.2, 13.55, b); c['reach'] = dict(L=[PX - .25, .70, .55], R=[PX + .30, .75, .60]) if k > .4 else None; c['reach'] is None and c.pop('reach')
        return c
    c = B_pato(b)
    if b < 0:
        e = esc3(b); r = math.exp(-(b - bS) * 6) * ss(bS, bS + .04, b); k = ss(-2.33, -1.98, b); q = math.exp(-(b - bR - .36) * 8) if b > bR + .36 else 0
        c.update(cara([(-99, "k_chulo"), (-5.0, "k_esfuerzo"), (-4.6, "k_chulo"), (-3.55, "k_contento"), (bR, "k_sorpresa"), (-1.95, "k_contento")], b)); c['look'] = kf([(-99, [-4, 6]), (-5.0, [0, 12], .1), (-3.4, [4, 14], .2), (-2.2, [0, 0], .2)], b); c['lean'] = round(kf([(-99, -3), (-6.2, 3, .3, 'b'), (-5.6, -2, .3), (-2.5, 0, .3)], b) - 6 * r + 5 * q, 2); c['head'] = [0, round(kf([(-99, 6), (-6.1, -4, .3, 'b'), (-5.4, 8, .2, 'b'), (-3.5, 12, .3), (-2.5, 0, .4)], b) - 8 * r, 2), round(kf([(-99, -5), (-6.1, 5, .3, 'b'), (-4.2, -5, .5), (-3.4, 6, .3, 'b'), (-2.4, 4, .4)], b), 2)]
        h = dict(L=on(e['p'], e['d'], -.03, -.05), R=on(e['p'], e['d'], .42 - .13 * e.get('bomba', 0), -.05)); o = [e['p'][0], e['p'][1] - .04, e['p'][2]]
        if k < .5: c['reach'] = h; c['pose'] = P2((60, 200), (60, 200)); c['punos'] = 1
        else: c['reach'] = dict(L=o); c['pose']['R']['d'] = mix([60, 200], [20, -420], ss(-2.15, -1.75, b))
    return c
# ---- el sargento saca SU escopeta de la espalda y la planta en el yunque
SG0, SG1 = (-.86, -2.15), (-1.30, .30); S0, S1, T_PON = 11.05, 12.12, 12.38
def esc_sg(t):
    b = t - B0; c = anda(dict(foot=[0, 0], head=[0, 0, 0]), b, [(S0, S1, SG0, SG1)])['foot']; bk = dict(k="escopeta3", up=[0, .86, .50], m=0, vib=0, dent=[.6, 1], boca=0, bomba=0)
    r = [c[0] + .02, .55, c[1] - .16]; hld = [c[0] - .10, .80, c[1] + .42]; u = cl((b - 10.55) / .46); P = add(mix(r, hld, u), [.25 * math.sin(math.pi * u), 4 * .30 * u * (1 - u), 0]); an = math.pi / 2 - (2 * math.pi + math.pi / 2 - .45) * u; D = [math.cos(an), math.sin(an), .15]
    if b < 10.55: return None
    k = cl((b - 12.14) / (T_PON - 12.14)); G = list(V.G0); G[1] += .015
    if k: P = add(mix(hld, G, k * k), [0, .55 * math.sin(math.pi * k) * (1 - k * .5), 0]); D = mix([math.cos(.45), math.sin(.45), .15], [1, 0, 0], k)
    if b > T_PON: x = b - T_PON; P = [G[0], G[1] + bota(b, T_PON + .01, .08, .2, .3) + bota(t, H7 + .02, .07), G[2]]; D = [1, round(vib(b, T_PON, .07, 26, 6) + vib(t, H7, .06, 26, 6), 4), 0]; bk['vib'] = round(vib(b, T_PON, .015, 50, 7) + vib(t, H7, -.04, 62, 7), 4)
    if t >= H7: bk['m'] = round(.40 * back(cl((t - H7) / .07), 3.2), 4)
    elif b < T_PON: bk['up'] = [.1, .74, .67]
    bk.update(p=[round(v, 4) for v in P], d=[round(v, 4) for v in D]); return bk
def sg3(b):
    if b < 10.55: return [c for c in B_otros(b) if c['who'] == 'sg']
    t = b + B0; e = esc_sg(t); q = math.exp(-(b - T_PON) * 7) if b > T_PON else 0; h = math.exp(-(t - H7) * 6) if t > H7 else 0
    a = kf([(0, [-10, 470]), (10.55, [150, -430], .14, 'b'), (11.0, [60, 200], .1), (12.95, [-150, 260], .25, 'b'), (14.1, [-150, -160], .2, 'b'), (14.45, [-10, 420], .25), (15.0, [60, 260], .2)], b); r = kf([(0, [-10, 470]), (10.55, [150, -430], .14, 'b'), (11.0, [60, 200], .1), (12.95, [-150, 260], .25, 'b')], b)
    c = C("sg", t, 0, 0, cara([(0, "k_chulo"), (11.95, "k_esfuerzo"), (12.75, "k_chulo"), (14.05, "k_chulo"), (H7 - B0 + .06, "k_sorpresa")], b), P2(a, r, "open" if 10.55 < b < 11 else "fist", "open" if 10.55 < b < 11 else "fist"), kf([(0, [4, -14]), (11.0, [10, 4], .1), (12.4, [12, 16], .12), (13.1, [0, 0], .2), (14.1, [14, 4], .15), (15.0, [12, 14], .15), (15.5, [14, 2], .15)], b),
          [0, round(kf([(0, -14), (11.0, 2, .15), (12.35, 14, .08, 'b'), (12.9, -4, .25, 'b'), (14.15, 7, .16, 'b'), (14.7, -3, .25), (15.05, 9, .14, 'b'), (15.6, 0, .25)], b), 2), round(kf([(0, 5), (11.0, -3, .2), (13.0, 0, .2), (13.5, 5, .3, 'b'), (14.15, -5, .2, 'b'), (15.05, 6, .2, 'b')], b), 2)], round(kf([(0, -3), (10.95, 0, .2), (12.15, -8, .1), (12.32, 14, .07), (12.7, -2, .25, 'b'), (14.2, 1, .2, 'b'), (15.0, 3, .2), (15.8, -4, .3)], b) + .7 * N(b, 1), 2), punos=1, zBias=.0, squash=round(.12 * q + .10 * h, 3), air=round(bota(t, H7 + .02, .10, .2, .2), 3), legIK={"hip": [0, 12 + 60 * q + 40 * h], "L": [-70, 0], "R": [70, 0], "kneeOut": .5})
    anda(c, b, [(S0, S1, SG0, SG1)])
    if 10.98 < b < 12.8: k = 1; c['reach'] = dict(L=on(e['p'], e['d'], -.10, -.05), R=on(e['p'], e['d'], .30, -.05) if b < 12.3 else on(e['p'], e['d'], .05, .02))
    if 14.95 < b < 15.6: y = .06 + .14 * abs(math.cos((b - 14.95) * 9.6)); c['reach'] = dict(R=on(e['p'], e['d'], -.18, y))                        # le da dos palmadas a la culata
    c['talk'] = habla(t, 66.1, 68.3, 11); return [pest(c, b, (11.3, 13.3, 14.9))]
def tp_pie(b): return anda(dict(foot=[0, 0], head=[0, 0, 0]), b, [(12.75, 13.75, (.84, -2.05), (.98, -.40))])['foot']
def tpG(b): f = tp_pie(b); return [f[0] - .22, .70 + .02 * math.sin(b * 5), f[1] + .40], [.62, .55, .2]
def tp3(b):
    if b < 11.6: return [c for c in B_otros(b) if c['who'] == 'tp']
    t = b + B0; g, d = tpG(b); q = math.exp(-(b - 12.44) * 7) if b > 12.44 else 0; h = math.exp(-(t - H7) * 6) if t > H7 else 0
    c = C("tp", t, .84, -2.05, cara([(0, "k_contento"), (11.95, "k_sorpresa"), (12.6, "k_contento"), (14.3, "k_sorpresa"), (15.0, "k_contento"), (H7 - B0 + .05, "k_sorpresa")], b), P2(kf([(0, [320, -400]), (12.4, [60, 200], .08)], b), kf([(0, [320, -400]), (12.4, [60, 200], .08)], b), "open", "open"), kf([(0, [-10, 0]), (12.0, [-6, -14], .1), (12.5, [-4, 14], .12), (13.8, [-14, 2], .15)], b), [0, round(kf([(0, 0), (12.0, -12, .12), (12.44, 14, .1, 'b'), (13.0, 2, .3)], b), 2), round(kf([(0, 4), (12.0, -5, .15), (12.5, 6, .2, 'b'), (14.3, -8, .2, 'b'), (15.05, 6, .25, 'b')], b), 2)], round(kf([(0, 0), (12.44, -7, .08, 'b'), (12.8, 0, .25), (14.3, -5, .2, 'b'), (15.0, 3, .25, 'b')], b) + N(b, 2), 2), punos=1, squash=round(.12 * q + .08 * h, 3), air=round(risas(b, (15.2, 15.38, 15.56), .04) + bota(t, H7 + .03, .10, .2, .2), 3))
    anda(c, b, [(12.75, 13.75, (.84, -2.05), (.98, -.40))])
    if b > 12.4: c['reach'] = dict(L=on(g, d, -.02, -.08), R=on(g, d, .42, -.10))
    return [c]
def lg3(b):
    if b < 13.1: return [], []
    t = b + B0; h = math.exp(-(t - H7) * 6) if t > H7 else 0; c = C("lg", t, 0, 0, cara([(0, "k_chulo"), (14.4, "k_contento"), (H7 - B0 + .05, "k_sorpresa")], b), P2((60, 200), (60, 200)), kf([(0, [10, 0]), (14.4, [12, 8], .15)], b), [0, 2, round(kf([(0, 4), (14.1, -6, .2, 'b'), (15.1, 5, .3, 'b')], b), 2)], round(kf([(0, 0), (14.05, 5, .2, 'b'), (15.0, -4, .3)], b) + N(b, 7), 2), punos=1, air=round(bota(t, H7 + .04, .08, .2, .2) + risas(b, (14.6, 14.78), .035), 3), squash=round(.08 * h, 3))
    anda(c, b, [(13.1, 14.05, (3.6, -1.5), (.34, -1.25))], corre=1); f = c['foot']; p = [f[0] + .0, 1.0, f[1] + .34]; d = [.30, .92, .1]; c['reach'] = dict(R=add(p, d, .02), L=add(p, d, .38)); return [c], [dict(k="fusil3", p=[round(v, 4) for v in p], d=d)]     # se pone a la cola con su fusil
V.escB, V.pato_B = esc3, pato3; V.otros_B = lambda b: sg3(b) + tp3(b) + lg3(b)[0]
KB = V.KB
V.KB = [(CUT2 - B0 - .05, (.55, 2.75, -7.3), (.0, 1.0, -2.3), 47), (-5.3, (.85, 2.95, -7.6), (-.04, .98, -2.5), 48), (-4.0, (.45, 3.1, -8.2), (-.10, 1.0, -2.6), 49), (-2.75, (.0, 2.85, -7.6), (-.12, 1.02, -2.4), 49), (-1.75, (-1.15, 1.8, -5.2), (-.98, 1.24, -.9), 45), (-.75, (-1.30, 1.62, -4.7), (-1.05, 1.32, -.8), 44), (.22, (-.35, 1.64, -7.2), (-.16, 1.12, -2.35), 44), (1.3, (.25, 1.6, -6.8), (-.12, 1.14, -2.35), 43)] + [(k[0], (.10, 1.93, -2.35), (.02, 1.06, EZ), 52, 1) if abs(k[0] - V.T_DOM - .92) < .01 else (k[0], (k[1][0], k[1][1] + .05, k[1][2] + .45), (k[2][0], k[2][1] + .10, k[2][2]), *k[3:]) if k[1][2] > 2.7 else k for k in KB[2:-1]] \
     + [(11.25, (.14, 1.84, 3.15), (-.12, .86, -1.35), 47), (11.9, (-.12, 2.05, 5.0), (-.46, 1.0, -.5), 49), (12.6, (-.36, 2.0, 6.2), (-.42, 1.10, .2), 48), (14.2, (-.55, 1.95, 6.5), (-.28, 1.18, .25), 49), (15.6, (.05, 1.95, 6.2), (-.22, 1.24, .3), 50), (17.2, (.20, 2.02, 6.25), (-.18, 1.27, .35), 51)]
def st3(t):
    b = t - B0; S = V.stateB(b); o, fx = S['obj3'], S['fx']
    if b < 3.6 or b > 8.6: g, d, s, U, _, _ = V.maza(t); o.append(dict(k="maza3", p=[round(q, 4) for q in g], d=[round(q, 4) for q in d], up=[round(q, 4) for q in U], L=V.ML))
    if bS < b < bR + .40:                                                                         # salen a cámara lenta, a lo ancho… y vuelven a meterse en el cañón
        e = esc3(b); m = on(g12, d12, .90, .02); r = (.22 + 1.45 * (1 - (1 - cl((b - bS) / 2.3)) ** 1.8)) * (1 - ss(bR, bR + .38, b)) + .05; k = cl((b - bS) / .12)
        o += [dict(k="perdigones3", p=m, d=d12, r=round(r, 3), a=.62, tr=round(.85 * (1 if b < bR else .4), 2), ps=round(.85 * k, 3), hot=.15), dict(k="ondaP3", p=m, d=d12, r=round(r + .18, 3), o=round(.7 * k * (b < bR), 3))]
        x = b - bS
        if x < .12: fx.append(dict(t="disparo", p=m, p2=add(m, d12, .5), r=round(50 - 200 * x, 1)))
        if x < .9: o += [dict(k="humo3", p=[m[0] + .3 * (rnd(i) - .5), m[1] + .10 + .3 * x, m[2] - .2 * rnd(i, 2)], s=round(.12 + .25 * x, 3), o=round(.4 * (1 - x / .9), 3)) for i in range(4)]
    e = esc_sg(t)
    if e: o.append(e)
    o += lg3(b)[1]; x = b - T_PON
    if 0 <= x < .5: o += [dict(k="polvo3", p=[.1 + s * (.4 + .6 * x), .5 - .3 * x, 1.2], s=round(.15 + .5 * x, 3), o=round(.55 * (1 - x / .5), 3)) for s in (-1, -.3, .3, 1)]; S['l'][1] += .02 * math.exp(-x * 9) * math.cos(x * 60)
    x = t - H7
    if x >= 0:
        o += chispas(t, H7, 26, sd=33, v=2.8, s=.08); a = .035 * math.exp(-x * 7); S['p'][0] += a * math.sin(t * 71); S['p'][1] += a * math.cos(t * 63)
        if x < .10: fx.append(dict(t="chispa", p=[.12, .67, 1.16], r=[40, 74, 54, 30][min(3, int(x * 30 + .01))]))
        if x < .16: S['flash'], S['flashP'] = round(1.4 * (1 - x / .16), 3), [.15, 1.0, 1.7]
        if x < .7: o += [dict(k="polvo3", p=[.1 + math.cos(k) * (.5 + 1.3 * x), .1 + .2 * x, 1.0 + math.sin(k) * (.5 + 1.3 * x)], s=round(.25 + .8 * x, 3), o=round(.6 * (1 - x / .7), 3)) for k in (0, 1.05, 2.1, 3.14, 4.2, 5.2)]
    return visibles(S)
def ST(t):
    S = st1(t) if t < CUT1 else st2(t) if t < CUT2 else st3(t)
    return visibles(VI.vida(S, t, sys.modules[__name__]))
if __name__ == '__main__':
    m = sys.argv[1] if len(sys.argv) > 1 else 'plan'
    if m == 'words': json.dump(WORDS, sys.stdout, ensure_ascii=False)
    elif m == 'tiempos':                                                                         # para mejoras89.js (personajes nuevos)
        json.dump(dict(CUT1=CUT1, CUT2=CUT2, B0=B0, H6=H6, H7=H7, IR=T_IR, TIRO=V.T_TIRO, CAE=V.T_CAE, AG=V.T_AG, AGUA=T_AGUA, UNO=T_UNO, DEDO=T_DEDO, ABAN=T_ABAN, BUM=B0 + V.T_BUM, DOM=B0 + V.T_DOM, TOT=TOT), sys.stdout)
    elif m == 'plan':
        g = [(round(b[0] - a[1], 2), a[2], b[2]) for a, b in zip(WORDS, WORDS[1:]) if b[0] - a[1] > .5]; print(len(WORDS), 'palabras', WORDS[-1][1], TOT, 'huecos', g)
    else:
        n = [int(v) for v in sys.argv[2:]]; a, b, st = (n + [0, int(TOT * FPS), 1][len(n):])[:3]; out = []
        for i in range(a, b, st): s = ST(i / FPS); s['idx'] = i; out.append(s)
        json.dump(out, sys.stdout, separators=(',', ':'))
