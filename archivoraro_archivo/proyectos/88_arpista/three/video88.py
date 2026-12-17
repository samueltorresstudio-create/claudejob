"""88 · EL ARPISTA — VÍDEO COMPLETO con la voz recortada (audio/voz88_recortada.mp3, 64,9 s).
Método del 86: cada plano de los bocetos v4/v5 (planos88.py) es una parada de la cámara; entre plano y plano la cámara VIAJA sin cortar
(arco por encima si el salto es largo, desenfoque de movimiento a mitad de viaje). Solo 2 CORTES: prismáticos → recarga (31,3 s) y capitán → «Verás» (37,0 s).
Todo se anima por fotograma: enemigos que corren hacia la trinchera, martillazos, golpe del sargento, el dedo púa a púa, los 25 disparos uno tras
otro, el dominó con kepis volando, bocas que hablan con la voz, respiración (nadie quieto).
  python3 video88.py frames > WS/frames88.json      → para render88.js (FR=frames88.json)
  python3 video88.py key 2 > WS/key88.json          → 2 por segundo, para revisar
  python3 video88.py words > WS/words88s.json       → palabras para subs85.py
  python3 video88.py plan                           → tiempos de cada plano"""
import json, math, sys, os, copy, random, io, contextlib
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); sys.path.insert(0, HERE)
with contextlib.redirect_stdout(io.StringIO()): import planos88 as Q      # reutiliza posturas, enjambres, caídas y fogonazos
PLAN = {s['name']: s for s in Q.P}
WORDS = json.load(open(os.path.join(HERE, '../audio/words88.json')))
FPS = 30
def tw(li, w, n=0, fin=False):
    xs = [x for x in WORDS if x[3] == li and w.lower() in x[2].lower()]; x = xs[n]; return x[1] if fin else x[0]
def t0(li): return min(x[0] for x in WORDS if x[3] == li)
def t1(li): return max(x[1] for x in WORDS if x[3] == li)
def ss(a, b, x): t = max(0, min(1, (x - a) / (b - a))) if b != a else float(x >= a); return t * t * (3 - 2 * t)
def mix(a, b, k): return [x + (y - x) * k for x, y in zip(a, b)]
def dist(a, b): return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))
AX, AY, AZ = Q.AX, Q.AY, Q.AZ
END = WORDS[-1][1]; TOT = round(END + 1.1, 2)

# ================= LÍNEA DE TIEMPO (plano, comienzo, viaje de entrada) =================
# viaje: segundos de transición de cámara al entrar (0 = CORTE; 'f' = fundido, para el peine dibujado)
T_GIRA = tw(13, "Gira"); T_RUGE = tw(13, "ruge"); T_CAE = t0(14)
T_G0 = T_RUGE - .12; T_G1 = T_G0 + 1.05           # los 25 disparos (≈ 24 por segundo, glissando)
SEG = [
    ("01a_gancho_canones_vuelan", 0.0, 0),
    ("01b_gancho_clavados", tw(0, "cañones") + .1, .45),
    ("01c_gancho_manivela", tw(0, "le") - .1, .45),
    ("02a_sargento_golpe", t0(1) - .1, .5),
    ("02b_sargento_grita", tw(1, "Cada") - .05, .35),
    ("03_que_vengan", t0(2) - .05, .5),
    ("04a_tuerce_prep", t0(3) - .05, .5),
    ("04b_tuerce_clong", tw(3, "tuerce") - .1, .3),
    ("05_mote", t0(4) - .05, .55),
    ("06a_capitan_cafe", t0(5) - .1, 1.0),         # vuela por encima del campo hasta la colina
    ("06b_capitan_prismaticos", tw(6, "esa") + .3, .6),   # v2: máximo 2 s de prismáticos (comprobador: media pantalla negra)
    ("07_recargan", tw(6, "cuando") - .15, 0),       # CORTE 1 (de los prismáticos a la trinchera)
    ("09d_espera_colina", t0(7) - .1, .9),           # vuela otra vez a la colina: la fila agachada esperando
    ("06a_capitan_error", t0(8) - .1, .5),
    ("08a_peine", tw(9, "Verás") - .05, 0),          # CORTE 2 («Verás»)
    ("08b_peine_dedo_1", tw(9, "como") - .1, 'f'),
    ("00c_la_tabla_lado", t0(10) - .05, 'f'),
    ("01c_un_giro", tw(10, "veinticinco") - .05, .5),
    ("07_disparan", t0(11) - .05, .5),
    ("09a_ataque_campo", tw(11, "enemigo") - .1, .5),
    ("09c_ataque_de_frente", tw(11, "suelo") - .1, .5),
    ("10a_espera", tw(11, "arpista") - .25, .6),
    ("10b_blanco_ojos", t0(12) - .05, .5),
    ("11a_aviso_manivela", T_GIRA - .1, .4),
    ("11b_aviso_ras", T_RUGE - .55, .3),
    ("11c_golpe", T_G0, .2),
    ("11g_retroceso_sargento", T_G1, .25),
    ("12_domino", T_CAE - .1, .35),
    ("13a_silencio_campo", t1(14) + .1, .45),
    ("13b_toca_otra", tw(15, "sargento") + .5, .55),
]
SEG = [(n, round(t, 3), v) for n, t, v in SEG]
CORTES = [s[1] for s in SEG[1:] if s[2] == 0]
assert len(CORTES) <= 2, CORTES
def seg_at(t):
    i = max(k for k, s in enumerate(SEG) if s[1] <= t + 1e-9); return i
def seg_end(i): return SEG[i + 1][1] if i + 1 < len(SEG) else TOT

# ================= VOCES (quién habla y cuándo: la boca se mueve con la voz) =================
TALK = [("sg", tw(1, "Cada"), t1(1)), ("ar", tw(2, "Que"), t1(2)), ("bo", tw(4, "Oye"), t1(4)), ("sg", tw(15, "Arpista"), t1(15))]
def talking(who, t):
    for w, a, b in TALK:
        if w == who and a <= t <= b:
            on = [x for x in WORDS if x[0] <= t <= x[1]]
            return 1 if on and math.sin(t * 34) > -.3 else 0
    return 0
SHAKES = []   # (t, amplitud, frecuencia)

# ================= ANIMACIÓN DE PERSONAJES =================
def life(c, t, k):
    """capa de vida: respira, se balancea, mira; la boca con la voz"""
    if c.get('hatOf'): return c
    c = dict(c); sd = (sum(map(ord, c.get('id', c['who']))) % 17) * .7 + k
    if 'rot' not in c or abs(c.get('rot', 0)) < 30:
        c['lean'] = c.get('lean', 0) + 1.6 * math.sin(t * 2.1 + sd)
        if c.get('look'): c['look'] = [c['look'][0] + 2 * math.sin(t * .9 + sd), c['look'][1] + 1.5 * math.sin(t * 1.3 + sd)]
    if c['who'] in [x[0] for x in TALK]: c['talk'] = talking(c['who'], t)
    return c
CORRE_A = Q.CORRE; CORRE_B = dict(Q.CORRE, L=[90, -40], R=[-100, 0], knee="R")
def corren(chars, t, tseg, v=3.2, zmax=None):
    """los enemigos cargan hacia la trinchera: avanzan, zancada alterna, cabeceo"""
    out = []
    for k, c in enumerate(chars):
        c = dict(c)
        if (c.get('legIK') or {}).get('knee') in ('L', 'R') and 'rot' not in c:
            sd = (sum(map(ord, c['id'])) % 13) * .41; vv = v * (.85 + .3 * ((k * 7) % 5) / 4)
            z = c['foot'][1] + vv * (t - tseg)
            if zmax is not None: z = min(z, zmax)
            ph = t * 5.2 + sd; c['foot'] = [c['foot'][0] + .3 * math.sin(t * .7 + sd), round(z, 3)]
            c['legIK'] = CORRE_A if int(ph) % 2 == 0 else CORRE_B
            c['air'] = round(.07 * abs(math.sin(ph * math.pi)), 3); c['lean'] = c.get('lean', 10) + 3 * math.sin(ph * math.pi)
        out.append(c)
    return out

# ================= CÁMARA =================
def base_cam(name):
    s = PLAN[name]; return [list(s['p']), list(s['l']), s['fov']]
def drift(cam, u, push=.05, rise=0.0, side=0.0):
    p, l, f = cam; d = [b - a for a, b in zip(p, l)]
    p2 = [p[i] + d[i] * push * u for i in range(3)]; p2[1] += rise * u; p2[0] += side * u
    return [p2, l, f * (1 - .02 * u)]

# ================= CADA PLANO, ANIMADO =================
G1 = Q.G1; G2 = Q.G2
G09C = Q.enjambre(30, -34, -14, x0=-12, x1=16, seed=5, pref="f"); G10 = Q.enjambre(14, -12.5, -20, x0=-2, x1=8, seed=9, pref="b")   # v2: más lejos (cabezas cortadas por arriba)
G09D = [dict(c, legIK=Q.AGACHA, pose=Q.ASALTO if k % 2 else Q.BAYONETA, face="k_chulo" if k % 3 else "k_rabia", lean=14) for k, c in enumerate(Q.enjambre(30, -62, -42, x0=-20, x1=26, seed=7, pref="c"))]
def fusil_vuela(t, i, tl):
    """los cañones salen volando de la caja y se clavan (entrada extravagante)"""
    tgt = [[190, 430], [420, 330], [690, 250], [880, 360]][i]; ang = [-.9, -.5, .2, .5][i]; ta = .12 + .32 * i; u = ss(ta, ta + .38, tl)
    if tl < ta: return []
    x = tgt[0] + (1 - u) * 700; y = tgt[1] - (1 - u) * 1100 + (1 - u) * u * 300; a = ang + (1 - u) * 7
    f = [dict(t="fusil", px=[x, y], ang=a, s=.8)]
    if 0 < tl - (ta + .38) < .14: f += [dict(t="chispa", px=tgt, r=40), dict(t="polvo", px=[tgt[0], tgt[1] + 30], r=30, col="230,215,180", a=.8)]
    return f
def martillo(t, tl, per=.42, off=0):
    ph = ((tl + off) / per) % 1; return ph, (ph < .18)
def frame(t):
    i = seg_at(t); name, ts, vj = SEG[i]; te = seg_end(i); tl = t - ts; u = (t - ts) / max(.01, te - ts)
    key = name
    alias = {"09d_espera_colina": "09d_ataque_colina", "06a_capitan_error": "06a_capitan_cafe", "01c_un_giro": "01c_gancho_manivela",
             "07_disparan": "07_recargan", "11c_golpe": "11c_golpe_1", "12_domino": "12a_domino_1"}
    s = copy.deepcopy(PLAN[alias.get(name, name)]); s['name'] = name
    cam = base_cam(alias.get(name, name)); chars = s.get('chars', []); fx = list(s.get('fx') or []); o3 = list(s.get('obj3', []))
    if name == "01a_gancho_canones_vuelan":
        fx = [f for f in fx if f['t'] != 'fusil' and f['t'] != 'polvo']
        for k in range(4): fx += fusil_vuela(t, k, tl)
        cam = drift(cam, u, .08)
        chars = [dict(c, pose=Q.CLAVA if (tl % .5) < .25 else Q.MARTILLO) for c in chars]
    elif name == "01b_gancho_clavados":
        ph, hit = martillo(t, tl); chars = [dict(c, pose=Q.CLAVA if hit or ph > .7 else Q.MARTILLO) for c in chars]
        fx = [f for f in fx if hit] ; cam = drift(cam, u, .06)
    elif name in ("01c_gancho_manivela", "01c_un_giro"):
        fx = [f for f in fx if tl < .25] if name == "01c_gancho_manivela" else []
        if name == "01c_un_giro":
            tg = tw(10, "giro") - .05
            if tg - .1 < t < tg + .5: fx.append(dict(t="arco", p=[AX + 1.6, AY - .3, AZ + .8], r=90, a0=-3.0 + 3.5 * ss(tg - .1, tg + .3, t), a1=-1.0 + 3.5 * ss(tg - .1, tg + .3, t), a=1 - ss(tg + .3, tg + .5, t)))
        cam = drift(cam, u, .07)
    elif name == "02a_sargento_golpe":
        th = tw(1, "golpea") + .05
        if t < th:
            chars = [chars[0], dict(chars[1], pose={"L": {"d": [260, -360], "hand": "fist", "front": 1}, "R": {"d": [300, -470], "hand": "fist", "front": 1}}, lean=-4)]
            fx = []
        else: fx = [f for f in fx if t - th < .45]
        cam = drift(cam, u, .04)
    elif name == "02b_sargento_grita": cam = drift(cam, u, .06)
    elif name == "03_que_vengan": cam = drift(cam, u, .1)
    elif name == "04a_tuerce_prep":
        cam = drift(cam, u, .05); chars = [dict(c, pose=Q.MARTILLO) for c in chars]
    elif name == "04b_tuerce_clong":
        ph, hit = martillo(t, tl, .5); chars = [dict(c, pose=Q.CLAVA if hit or ph > .75 else Q.MARTILLO, face="k_chulo" if hit else "k_esfuerzo") for c in chars]
        n = int(tl / .5); x = AX - 1.0 + .22 * (n % 9)
        fx = [dict(t="chispa", p=[x, AY + .08, AZ - .1], r=44), dict(t="vibra", p=[x, AY + .1, AZ - .4], r=26)] if hit else [dict(t="vibra", p=[x, AY + .1, AZ - .4], r=22, a=.6)]
        cam = drift(cam, u, .05)
    elif name == "05_mote":
        chars = [dict(c, lean=c.get('lean', 0) + (6 * math.sin(t * 14) if c['who'] in ('bo', 'gr') else 0)) for c in chars]; cam = drift(cam, u, .06)
    elif name in ("06a_capitan_cafe", "06a_capitan_error"):
        cam = drift(cam, u, .12 if name == "06a_capitan_cafe" else .28)
        if name == "06a_capitan_error": chars = [dict(c, face="k_contento") for c in chars]
    elif name == "06b_capitan_prismaticos":
        cam = [cam[0], [cam[1][0] - 1.2 + 2.4 * ss(0, 1, u), cam[1][1] + .3 * math.sin(tl * 2.2), cam[1][2]], cam[2] * (1 - .25 * u)]
        fx = [dict(f, r=430) if f['t'] == 'prism' else f for f in fx]
    elif name in ("07_recargan", "07_disparan"):
        if name == "07_disparan":
            tf = [tw(11, "fusiles") + .05, tw(11, "disparan") + .1, tw(11, "disparan") + .3]
            for k, tt in enumerate(tf):
                if 0 <= t - tt < .1: fx += [dict(t="brillo", p=[-4.0 + 1.4 * j, 2.3, -0.1], r=60) for j in range(3)]   # v2: sin destello de pantalla entera (contaba como corte)
            chars = [dict(c, pose=Q.BAYONETA, face="k_rabia", legIK=None) for c in chars]
            fx += [dict(t="humoD", p=[-2.6 + k * 1.4, 2.4, -0.6], ang=-1.5, r=36, n=5, sp=.4, rise=.6) for k in range(-1, 2)]
        cam = drift(cam, u, .06)
    elif name == "09d_espera_colina":
        s['p'], s['l'], s['fov'] = [-3.0, 5.0, -36], [AX, 7.4, -64], 44; cam = drift([s['p'], s['l'], 44], u, .1); chars = G09D
    elif name == "08a_peine":
        cam = drift(cam, u, .35)
    elif name == "08b_peine_dedo_1":
        k = -5 + 30 * ss(tw(9, "pasar"), tw(9, "dientes", fin=True), t)
        fx = [dict(t="peineD", k=round(k, 2), z=1 + .12 * u, a=ss(ts, ts + .3, t))]
    elif name == "00c_la_tabla_lado":
        cam = drift(cam, u, .12)
        if tl < .7: fx = [dict(t="peineD", k=25, z=1.12, a=1 - ss(0, .7, tl))]   # v2: fundido más largo (el de .35 s contaba como corte)
    elif name == "09a_ataque_campo":
        chars = corren(G1, t, ts - 1.0); cam = drift(cam, u, .05)
    elif name == "09c_ataque_de_frente":
        chars = corren(G09C, t, ts - .5); fx = [dict(t="polvo", px=[160 + 260 * k, 1700 - 60 * (k % 2)], r=26 + 8 * (k % 3), col="200,175,130", a=.5 + .4 * abs(math.sin(t * 9 + k))) for k in range(4)]
        cam = drift(cam, u, .08)
    elif name == "10a_espera":
        cam = drift(cam, u, .14); fx = [dict(t="gota", p=[Q.XA + .12, Q.FA[1] + 1.65 - .25 * ((tl * .9) % 1), Q.FA[2] + .1], r=18)]
    elif name == "10b_blanco_ojos":
        chars = corren(G10, t, ts, v=.9, zmax=-10.5); cam = drift(cam, u, .06)
    elif name == "11a_aviso_manivela":
        cam = drift(cam, u, .12); fx = [dict(f, r=f.get('r', 40) * (1 + .15 * math.sin(t * 40))) for f in fx]
    elif name == "11b_aviso_ras":
        cam = drift(cam, u, .1)
    elif name == "11c_golpe":
        h = (t - T_G0) / (T_G1 - T_G0) * 27; hi = int(h)
        o3, fx, nm = Q.fogon(hi); fr = h - hi
        s['flash'] = 4.0 * (1 - fr) if hi <= 24 else 1.5 * (1 - ss(24, 27, h)); s['flashP'] = nm
        s['offs'] = {"arpa": [0, 0, .035 * (1 - fr) if hi <= 24 else 0]}
        cam = [mix(Q.CAML['p'], [AX + 1.9, AY + .9, AZ - 3.7], u), mix(Q.CAML['l'], [AX + .2, AY + .1, AZ - .8], u), 50 + 8 * u]
        s['p'], s['l'], s['fov'] = cam
    elif name == "11f_golpe_anillos":
        o3f, fxf, _ = Q.fogon(28 + int(tl / .08)); o3 = o3f + [o for o in o3 if o['k'] == 'caja3']; fx = fxf; cam = drift(cam, u, .1)
    elif name == "11g_retroceso_sargento":
        v = ss(0, .35, tl); sg = chars[1]
        chars = [chars[0], dict(sg, foot=[Q.XS + .08 - .5 * v, .95, .3 + .3 * v], rot=16 + 30 * v, air=.35 + .25 * math.sin(math.pi * min(1, tl / .5)))]
        cam = drift(cam, u, .05)
    elif name == "12_domino":
        dur = T_CAE + 2.3 - ts; h = 36 * ss(ts + .05, ts + dur, t) ** .9; hi = int(h)
        A, B, C = PLAN["12a_domino_1"], PLAN["12b_domino_2"], PLAN["12c_domino_3"]
        w = ss(0, 1, u);
        def sp(a, b, c): return [a[k] * (1 - w) ** 2 + 2 * b[k] * w * (1 - w) + c[k] * w * w for k in range(3)]
        cam = [sp(A['p'], B['p'], C['p']), sp(A['l'], B['l'], C['l']), A['fov'] * (1 - w) ** 2 + 2 * B['fov'] * w * (1 - w) + C['fov'] * w * w]
        chars = Q.cae(G2, hi) + kepis_vuelan(t, ts, dur)
    elif name == "13a_silencio_campo":
        cam = drift(cam, u, .06, rise=.3); chars = Q.cae(G2, 36) + [kepi_gira(t)]
    elif name == "13b_toca_otra":
        cam = drift(cam, u, .1); chars = [dict(c, skin=['#9a948a', '#8a8278', '#7a7268', '#625a50']) if c['who'] == 'sg' else c for c in chars]   # cara negra de humo
    s['p'], s['l'], s['fov'] = cam; s['chars'] = [life(c, t, k) for k, c in enumerate(chars)]; s['fx'] = fx; s['obj3'] = o3
    return i, s

def kepis_vuelan(t, ts, dur):
    g = Q.orden(G2); hs = []
    for i, c in enumerate(g):
        if i % 2: continue
        tf = ts + .05 + dur * (i / 36) ** (1 / .9); d = t - tf
        if d <= 0: continue
        y = 2.0 + 4.2 * d - 4.9 * d * d; ys = max(y, .1)
        hs.append(dict(hatOf=c["who"], id=f"h{i}", foot=[c["foot"][0] + .9 * min(d, 1.2), ys, c["foot"][1] - .5 * min(d, 1.2)], rot=(40 + i * 25 + 520 * min(d, 1.0)) % 360 if y > .1 else 80, noCast=True))
    return hs
def kepi_gira(t):
    return dict(hatOf="e1", id="hk", foot=[AX + .4, .12, -14.0], rot=(t * 300) % 360, noCast=True)

# ================= COMPOSICIÓN: viajes entre planos, temblores =================
def shake_cam(cam, t):
    p, l, f = cam; a = 0
    for (tt, amp, fq) in SH:
        if 0 <= t - tt < .5: a += amp * math.exp(-(t - tt) * 7)
    if a:
        a *= .7; dx = a * math.sin(t * 38 + 1); dy = a * math.cos(t * 29)   # v2: antes sin(t·91) a 30 fps daba saltos (fotograma «roto» en el comprobador); p = [p[0] + dx, p[1] + dy, p[2]]; l = [l[0] + dx * .6, l[1] + dy * .6, l[2]]
    return [p, l, f]
SH = [(tw(1, "golpea") + .05, .05, 0), (T_GIRA, .02, 0), (T_RUGE - .2, .015, 0)] + [(T_G0 + k * .12, .045, 0) for k in range(9)] + [(T_G1 + .1, .05, 0), (tw(11, "tiembla") - .2, .035, 0), (tw(11, "tiembla") + .1, .035, 0)]
def state(t):
    i, s = frame(t); name, ts, vj = SEG[i]
    if i > 0 and isinstance(vj, (int, float)) and vj > 0 and t < ts + vj:
        v = (t - ts) / vj; e = v * v * (3 - 2 * v)
        _, sp = frame(ts - 1e-3); c0 = [sp['p'], sp['l'], sp['fov']]; c1 = [s['p'], s['l'], s['fov']]
        d = dist(c0[0], c1[0]); lift = (min(d * .22, 9.0) if d > 8 else max(.5, d * .06)) * math.sin(math.pi * e)
        p = mix(c0[0], c1[0], e); p[1] += lift; l = mix(c0[1], c1[1], e); f = c0[2] + (c1[2] - c0[2]) * e
        if v < .5: _, s = frame(ts - 1e-3)      # primera mitad: lo que se veía; segunda: lo nuevo (oculto por el desenfoque)
        s = dict(s); s['p'], s['l'], s['fov'] = p, l, f
        sp_ = (d + dist(c0[1], c1[1]) * .3) / vj; s['blur'] = round(min(.35, sp_ * .012) * math.sin(math.pi * v), 3)
    p, l, f = shake_cam([s['p'], s['l'], s['fov']], t); s['p'], s['l'], s['fov'] = p, l, f
    s['t_'] = round(t, 3)
    return s

if __name__ == '__main__':
    m = sys.argv[1] if len(sys.argv) > 1 else 'plan'
    if m == 'plan':
        for k, (n, ts, v) in enumerate(SEG): print(f'{ts:6.2f}-{seg_end(k):6.2f} {n:28s} viaje={v}')
        print('TOT', TOT, 'cortes', CORTES)
    elif m in ('frames', 'key'):
        step = 1 / FPS if m == 'frames' else 1 / float(sys.argv[2] if len(sys.argv) > 2 else 2)
        n = int(TOT / step); out = []
        for k in range(n):
            s = state(k * step); s['idx'] = k; out.append(s)
        json.dump(out, sys.stdout, separators=(',', ':'))
    elif m == 'words': json.dump(WORDS, sys.stdout, ensure_ascii=False)
