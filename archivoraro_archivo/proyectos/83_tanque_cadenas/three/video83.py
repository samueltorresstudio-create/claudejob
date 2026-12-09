# video83.py — planos del vídeo 83 «El tanque con cadenas» (guion v5).
# Reglas del usuario: planos GENERALES y MEDIOS con el tanque ENTERO (nada pegado a las cadenas), FLUIDEZ (60 fps, cámara que
# se mueve despacio y sin parar con curvas suaves, planos largos), tanque como el Sherman de la referencia.
#   python3 video83.py bocetos > shots/shots_bocetos_v6.json   (un fotograma por plano, en su momento clave)
#   python3 video83.py full 60 > shots/shots_full.json         (todos los fotogramas; tiempos provisionales hasta tener el MP3)
import json, math, sys

FPS = 60
ease = lambda u: u * u * (3 - 2 * u)
lerp = lambda a, b, u: [x + (y - x) * u for x, y in zip(a, b)]
STILL = {"x0": -14, "v": 0, "t0": 0, "spinT": None}          # tanque parado, cadenas colgando
SPIN = {"x0": -14, "v": 0, "t0": 0, "spinT": .5}               # parado con el rotor girando (gancho)
DRIVE = {"x0": -14, "v": 1.2, "t0": .6, "spinT": 0.0, "acc": 1.8}   # entra en el campo
FINAL = {"x0": 36, "v": 1.2, "t0": 0, "spinT": -5, "acc": .01, "cleared": 1}   # llega a la trinchera enemiga (minas ya reventadas)
STOPF = {"x0": 44, "v": 0, "t0": 0, "spinT": -5, "cleared": 1}                # parado encima de la trinchera

def tx(sc, t):
    if sc["v"] <= 0: return sc["x0"]
    u = max(0, t - sc["t0"]); a = sc.get("acc", 1.8); v = sc["v"]
    return sc["x0"] + v * (u * u / (2 * a) if u < a else u - a / 2)

SUN = [.3, .2, .93]
def walkF(ph, amp=1):   # el andar de los personajes 2D (mismo que el 82): piernas con IK, balanceo y cabeceo
    sn, c = math.sin(ph), math.cos(ph)
    return {"legIK": {"hip": [6 * sn * amp, 14 * amp * (1 - abs(c))], "L": [0, -60 * amp * max(0, sn)], "R": [0, -60 * amp * max(0, -sn)], "kneeOut": .25},
            "head": [0, 4 * abs(sn) * amp, -3 * sn * amp]}
def N(x, sd):   # ruido suave (suma de senos) para que nadie esté quieto como una pegatina
    return (math.sin(x * 1.0 + sd * 1.7) + .6 * math.sin(x * 2.3 + sd * 3.1) + .3 * math.sin(x * 4.1 + sd * .7)) / 1.9
def life(c, t, i):
    c = dict(c); sd = i * 2.3 + len(c.get("who", "")) * 1.1
    if "head" not in c: c["head"] = [N(t * .9, sd) * 5, N(t * .7, sd + 2) * 3, N(t * .8, sd + 4) * 5]
    c["lean"] = c.get("lean", 0) + N(t * .5, sd + 6) * 2.5
    if "blink" not in c: c["blink"] = 1 if ((t + sd * 1.37) % (2.6 + (i % 3) * .7)) < .11 else 0
    return c
def W(d, ph, amp=1): d = dict(d); d.update(walkF(ph, amp)); return d
# cada plano: texto (frase de la voz), dur (s, provisional), sc, t0 (tiempo del mundo al empezar), cámara inicio→fin (p, l),
# fov, follow (la cámara acompaña al tanque en x), chars(u, t) → lista, boom, key (u del boceto)
P = []
def plano(**k): P.append(k)

# 01 · GANCHO «Le colgó cuarenta y tres cadenas a un tanque… y las puso a girar.» — general alto 3/4, giro lento alrededor
plano(n="P01_gancho", text="Le colgó cuarenta y tres cadenas a un tanque… y las puso a girar.", dur=4.3, sc=SPIN, t0=0.0,
      p0=[-3.0, 7.8, 12.5], p1=[-5.0, 7.0, 13.5], l0=[-14.6, 1.0, 0], l1=[-14.8, 1.0, .3], fov=40, key=.7,
      chars=lambda u, t: [{"who": "tq", "foot": [-15.8, 1.95, .6], "face": "k_chulo", "look": [12, 0]}])
# 02 · el sargento lo agarra del cuello junto al tanque (tanque entero detrás, en diagonal)
plano(n="P02_cuello", text="[angry] Su sargento lo agarra del cuello y le suelta: «¡Hay un campo de minas ahí delante,", dur=4.6, sc=STILL, t0=1,
      p0=[-6.2, 2.4, 8.6], p1=[-6.8, 2.2, 8.0], l0=[-12.0, 1.3, 1.0], l1=[-12.2, 1.3, 1.2], fov=40, key=.5,
      chars=lambda u, t: [{"who": "tq", "foot": [-11.2, 2.5], "face": "k_chulo", "look": [-14, 4]},
                          {"who": "sg", "foot": [-10.2, 2.95], "face": "k_rabia", "lean": -6, "look": [-16, 0],
                           "pose": {"L": {"d": [-330, -260], "hand": "fist"}, "R": {"d": [160, -380], "hand": "fist"}}}])
# 03 · contraplano por detrás del tanque: el campo de minas con los carteles «ahí delante»
plano(n="P03_campo_delante", text="y tú le estás colgando cadenas al único tanque que nos queda!»", dur=3.6, sc=STILL, t0=2,
      p0=[-27.0, 6.8, -2.4], p1=[-26.0, 7.0, -2.8], l0=[-2, 0, 1.2], l1=[0, 0, 1.2], fov=40, key=.5,
      chars=lambda u, t: [{"who": "sg", "foot": [-11.2, -3.0], "face": "k_rabia",
                           "pose": {"L": {"d": [-10, 470]}, "R": {"d": [420, -260], "hand": "open"}}},
                          {"who": "tq", "foot": [-12.4, -2.4], "face": "k_chulo"}])
# 04 · ni levanta la vista: aprieta un tornillo del brazo del rotor
plano(n="P04_tornillo", text="Pero él ni levanta la vista. Solo aprieta un tornillo… y dice: «Llévame a ese campo».", dur=5.0, sc=STILL, t0=1.6,
      p0=[-5.6, 2.3, 7.4], p1=[-6.2, 2.1, 6.8], l0=[-11.4, 1.2, 1.4], l1=[-11.6, 1.2, 1.4], fov=40, key=.45,
      chars=lambda u, t: [{"who": "tq", "foot": [-10.3, 2.45], "face": "k_esfuerzo", "look": [-6, 4],
                           "pose": {"L": {"d": [-300, 40], "hand": "fist"}, "R": {"d": [-400, -40], "hand": "fist", "prop": "llave", "ps": 1.4, "front": 1}}},
                          {"who": "sg", "foot": [-12.2, 3.4], "face": "k_rabia", "look": [10, 0]}])
# 05 · «todos los que se metieron… no volvieron»: el campo con el tanque quemado y los cráteres
plano(n="P05_no_volvieron", text="El sargento le cuenta que todos los que se metieron en ese campo no volvieron a salir.", dur=5.0, sc=STILL, t0=3,
      p0=[-8.5, 6.0, -1.0], p1=[-6.0, 5.2, -2.5], l0=[14, 0, -9], l1=[14, 0.2, -10], fov=38, key=.6, chars=lambda u, t: [])
# 06 · «Yo no voy a pisar ninguna»: él subido al tanque, el sargento abajo
plano(n="P06_ninguna", text="Y lo único que le contesta es: «Yo no voy a pisar ninguna».", dur=3.6, sc=STILL, t0=4,
      p0=[-7.0, 3.3, 7.8], p1=[-7.5, 3.4, 7.4], l0=[-14.0, 1.6, .6], l1=[-14.2, 1.7, .6], fov=40, key=.6,
      chars=lambda u, t: [{"who": "tq", "foot": [-15.9, 1.95, .7], "face": "k_chulo", "look": [10, 0]},
                          {"who": "sg", "foot": [-11.6, 2.9], "face": "k_sorpresa", "look": [-12, -6]}])
# 07 · bombardean la colina: bajan corriendo de la trinchera
plano(n="P07_bombardeo", text="Pero entonces el enemigo empieza a bombardear la colina donde se esconden, y quedarse quieto es peor que cruzar.", dur=6.0, sc=STILL, t0=5,
      p0=[-16.0, 4.6, 12.5], p1=[-17.0, 4.2, 11.5], l0=[-25, 1.6, 2], l1=[-24, 1.4, 2], fov=40, key=.45,
      boom=[[-28.2, -1.5, 5.2, 2.2], [-29.0, 5.5, 6.9, 2.4], [-27.6, 8.5, 8.0, 2.0], [-29.5, 1.5, 9.6, 2.4]],
      chars=lambda u, t: [W({"who": w, "foot": [-24.6 + 2.6 * u + dx, z], "face": "k_sorpresa", "lean": 10, "look": [12, 0]}, t * 11 + dx)
                          for w, dx, z in (("sg", .8, 2.0), ("s1", -.4, 3.4), ("by", .2, .6), ("s2", -1.0, 1.4))])
# 08 · arrastrándose hasta el borde del campo (tumbados, avanzando hacia la alambrada)
def crawl(u, t):
    out = []
    for w, x, z in (("sg", -12.0, 3.6), ("s1", -14.2, 5.6), ("by", -16.2, 3.4), ("s2", -18.0, 5.4)):
        xx = x + 1.6 * u + .06 * math.sin(t * 5 + x)
        out.append({"who": w, "foot": [xx, .3, z], "face": "k_rabia" if w == "sg" else "k_sorpresa", "rot": 88, "pivot": [595, 1500], "look": [10, 0]})
    return out
plano(n="P08_arrastrandose", text="Así que el sargento lleva a todo el pelotón arrastrándose hasta el borde del campo.", dur=5.0, sc=STILL, t0=6,
      p0=[-21.0, 4.6, 17.0], p1=[-19.5, 4.4, 16.5], l0=[-13.5, .4, 3.0], l1=[-12.5, .4, 3.0], fov=40, key=.5, chars=crawl, footY=True)
# 09 · al otro lado, el enemigo tranquilo con su café
plano(n="P09_enemigo", text="Y al otro lado, el enemigo está teniendo el día más fácil de su guerra.", dur=4.4, sc=STILL, t0=2.5,
      p0=[43.6, 2.8, 9.6], p1=[44.6, 2.4, 8.6], l0=[50.4, 1.3, 1.8], l1=[50.4, 1.25, 2.0], fov=40, key=.5,
      chars=lambda u, t: [{"who": "al", "foot": [50.0, 3.0], "face": "k_contento", "look": [-10, 0],
                           "pose": {"L": {"d": [-10, 470]}, "R": {"d": [140, -300], "hand": "fist", "prop": "mug", "ps": 1, "front": 1}}},
                          {"who": "of", "foot": [50.6, 1.4], "face": "k_chulo",
                           "pose": {"L": {"d": [-170, -330], "hand": "fist", "front": 1}, "R": {"d": [-170, -330], "hand": "fist", "prop": "prismaticos", "ps": .9, "front": 1}}}])
# 10 · solo tiene que esperar: desde su trinchera, todo el campo hasta nuestra colina
plano(n="P10_esperar", text="Solo tiene que esperar a que alguien pise una mina.", dur=3.2, sc=STILL, t0=3,
      p0=[55.2, 2.3, 2.6], p1=[54.8, 2.2, 2.2], l0=[10, 1.6, 0], l1=[8, 1.6, 0], fov=34, key=.5,
      chars=lambda u, t: [{"who": "of", "foot": [49.9, 2.6], "face": "k_chulo", "flip": True,
                           "pose": {"L": {"d": [-170, -330], "hand": "fist", "front": 1}, "R": {"d": [-170, -330], "hand": "fist", "prop": "prismaticos", "ps": .9, "front": 1}}}])
# 11 · el de la bayoneta pincha el suelo junto a la alambrada: tres minas en un metro
plano(n="P11_bayoneta", text="Así que el sargento manda a un soldado a pinchar el suelo con una bayoneta…", dur=4.2, sc=STILL, t0=1,
      p0=[-4.6, 2.1, -8.6], p1=[-5.0, 1.9, -8.0], l0=[-8.8, .6, -3.0], l1=[-8.7, .6, -3.0], fov=40, key=.55,
      chars=lambda u, t: [{"who": "by", "foot": [-8.9, -2.5], "face": "k_sorpresa", "look": [4, 10], "lean": 8,
                           "pose": {"L": {"d": [160, 260], "hand": "fist"}, "R": {"d": [220, 300], "hand": "fist", "prop": "rifle", "ps": 1.2, "front": 1}}},
                          {"who": "sg", "foot": [-11.0, -1.6], "face": "k_chulo", "look": [10, 4]}])
# 12 · vuelve temblando: «tres minas, en un solo metro»
plano(n="P12_tres_minas", text="y vuelve con las manos temblando: tres minas, en un solo metro.", dur=3.8, sc=STILL, t0=2,
      p0=[-6.4, 2.2, 7.6], p1=[-6.8, 2.1, 7.2], l0=[-12.0, 1.3, 1.2], l1=[-12.2, 1.3, 1.2], fov=40, key=.5,
      chars=lambda u, t: [{"who": "by", "foot": [-10.4, 2.4 + .02 * math.sin(t * 40)], "face": "k_sorpresa", "look": [-10, 0],
                           "pose": {"L": {"d": [-260, -380], "hand": "open", "front": 1}, "R": {"d": [260, -380], "hand": "open", "front": 1}}},
                          {"who": "sg", "foot": [-11.6, 3.3], "face": "k_sorpresa", "look": [10, 0]},
                          {"who": "tq", "foot": [-12.8, 2.6], "face": "k_chulo", "look": [10, 0]}])
# 13 · arranca el motor y se mete en el campo (lateral general que lo acompaña)
plano(n="P13_arranca", text="Entonces el de las cadenas arranca el motor, y se mete en el campo.", dur=4.2, sc=DRIVE, t0=.2,
      p0=[-16.5, 3.4, 15.0], p1=[-13.0, 3.6, 15.5], l0=[-11, 1.0, 0], l1=[-9.5, 1.0, 0], fov=40, key=.7, follow=.6, chars=lambda u, t: [])
# 14 · ¡Bum! Y otra. Y otra. (general alto 3/4 por delante, la cámara retrocede con el tanque)
plano(n="P14_bum", text="¡Bum! La primera mina explota… delante del tanque. Y otra. Y otra.", dur=5.0, sc=DRIVE, t0=4.0,
      p0=[1.0, 7.5, 11.0], p1=[3.5, 7.0, 11.5], l0=[-8.5, .8, 0], l1=[-6.5, .8, 0], fov=40, key=.35, follow=.85, chars=lambda u, t: [])
# 15 · «una mina solo explota si alguien la pisa»: las tres minas de la bayoneta
plano(n="P15_mina", text="Verás: una mina solo explota si alguien la pisa.", dur=3.2, sc=STILL, t0=3,
      p0=[-5.6, 2.4, -0.6], p1=[-6.0, 2.1, -1.0], l0=[-8.4, .1, -3.3], l1=[-8.4, .1, -3.35], fov=40, key=.5,
      chars=lambda u, t: [W({"who": "s1", "foot": [-9.6 + .5 * u, -2.6], "face": "k_sorpresa", "look": [6, 8]}, t * 8, .6)])
# 16 · el ciego con el bastón (comparación)
# calle del pueblo (calle83.js): coordenadas locales (lx a lo largo de la calle, lz a lo ancho; acera en lz=±4.3) → mundo
CTH, CX0, CZ0, CY0 = -1.259, -70.0, -70.0, 3.7712
def CW(lx, ly, lz):
    return [CX0 + lx * math.cos(CTH) + lz * math.sin(CTH), CY0 + ly, CZ0 - lx * math.sin(CTH) + lz * math.cos(CTH)]
plano(n="P16_ciego", text="Imagina a un ciego que va dando golpecitos con el bastón para encontrar lo que hay delante, antes de pisarlo.", dur=6.0, sc=STILL, t0=3,
      p0=CW(4.5, 1.9, -1.8), p1=CW(3.8, 1.85, -1.5), l0=CW(-3.6, 1.1, 4.0), l1=CW(-3.0, 1.1, 4.0), fov=40, key=.5, calle=1, sun=[.7, .75, -.1],
      chars=lambda u, t: [W({"who": "ci", "foot": CW(-5.0 + 1.6 * u, .16, 4.3), "face": "k_contento", "look": [-10, 2], "flip": True,
                           "brot": -113 + 9 * math.sin(t * 6), "pose": {"L": {"d": [-10, 470]}, "R": {"d": [240 + 25 * math.sin(t * 6), 285 - 20 * abs(math.sin(t * 6))], "hand": "fist", "prop": "baston", "ps": 1, "front": 1}}}, t * 6, .6)])
# 17 · cuarenta y tres bastones a la vez: el tanque de frente 3/4, entero, golpeando y explotando
plano(n="P17_43_bastones", text="Pues esto es lo mismo, pero con cuarenta y tres bastones a la vez… y lo que encuentran explota.", dur=5.5, sc=DRIVE, t0=8.2,
      p0=[5.5, 6.8, 11.5], p1=[6.5, 7.0, 12.0], l0=[-4.5, .4, 0], l1=[-3.5, .4, 0], fov=40, key=.8, follow=.9, chars=lambda u, t: [])
# 18 · cruza el campo entero y detrás queda un camino limpio (aérea alta; el pelotón camina de pie por el pasillo)
def peloton(u, t, x0):
    return [W({"who": w, "foot": [x0 + dx, z], "face": "k_contento", "look": [10, 0]}, t * 9 + dx)
            for w, dx, z in (("sg", 0, .5), ("s1", -1.4, -.4), ("by", -2.8, .4), ("s2", -4.2, -.3))]
plano(n="P18_camino", text="Así que el tanque cruza el campo entero, y detrás queda un camino limpio.", dur=4.6, sc=DRIVE, t0=26,
      p0=[-6, 16, 9], p1=[-3, 13, 7], l0=[12, 0, 0], l1=[14, 0, 0], fov=42, key=.55, follow=1.0,
      chars=lambda u, t: peloton(u, t, tx(DRIVE, t) - 9))
# 19 · el enemigo se encuentra el tanque encima de su trinchera
plano(n="P19_trinchera", text="Y el enemigo, que solo esperaba oír una pisada… se encuentra el tanque encima de su trinchera.", dur=5.2, sc=FINAL, t0=1.5,
      p0=[57.6, 3.0, 9.8], p1=[56.8, 3.0, 9.2], l0=[48.0, 1.6, 2.4], l1=[48.3, 1.6, 2.6], fov=40, key=.7,
      chars=lambda u, t: [{"who": "al", "foot": [50.5, 4.4], "face": "k_sorpresa", "look": [-10, -6], "flip": True},
                          {"who": "of", "foot": [50.9, 2.9], "face": "k_sorpresa", "look": [-10, -6], "flip": True,
                           "pose": {"L": {"d": [-10, 470]}, "R": {"d": [-10, 470], "hand": "fist", "prop": "prismaticos", "ps": .9}}}])
# 20 · levanta las manos (deadpan)… y nadie ha pisado una sola mina
plano(n="P20_manos", text="[deadpan] Así que levanta las manos…", dur=2.2, sc=STOPF, t0=8.2,
      p0=[56.4, 2.9, 9.0], p1=[56.8, 3.0, 9.4], l0=[49.3, 1.7, 2.5], l1=[49.3, 1.7, 2.5], fov=40, key=.6,
      chars=lambda u, t: [{"who": "al", "foot": [50.5, 4.4], "face": "k_sorpresa", "flip": True,
                           "pose": {"L": {"d": [300, -900], "hand": "open", "front": 1}, "R": {"d": [300, -900], "hand": "open", "front": 1}}},
                          {"who": "of", "foot": [50.9, 2.9], "face": "k_sorpresa", "flip": True,
                           "pose": {"L": {"d": [300, -900], "hand": "open", "front": 1}, "R": {"d": [300, -900], "hand": "open", "front": 1}}}])
plano(n="P21_nadie", text="y nadie ha pisado una sola mina.", dur=3.0, sc=STOPF, t0=10.4,
      p0=[31, 9, 10], p1=[28, 14, 12], l0=[42, 0.5, 0], l1=[40, 0, 0], fov=42, key=.5,
      chars=lambda u, t: peloton(u, t, 35.5))

def frames(pl, fps, only_key=False):
    n = max(2, round(pl["dur"] * fps)); out = []
    ks = [round(pl["key"] * (n - 1))] if only_key else range(n)
    for k in ks:
        u = ease(k / (n - 1)); t = pl["t0"] + k / fps
        p = lerp(pl["p0"], pl["p1"], u); l = lerp(pl["l0"], pl["l1"], u)
        if pl.get("follow"):
            d = (tx(pl["sc"], t) - tx(pl["sc"], pl["t0"])) * pl["follow"]; p[0] += d; l[0] += d
        fv = pl["fov"]
        s = {"name": f'{pl["n"]}_{k:05d}' if not only_key else pl["n"], "t": t, "sc": pl["sc"], "sun": SUN, "fov": fv, "p": p, "l": l,
             "hand": .02, "chars": [life(c, t, i) for i, c in enumerate(pl["chars"](k / (n - 1), t))]}
        if pl.get("boom"): s["boom"] = pl["boom"]
        if pl.get("fill") is not None: s["fill"] = pl["fill"]
        if pl.get("calle"): s["calle"] = 1
        if pl.get("sun"): s["sun"] = pl["sun"]
        out.append(s)
    return out

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "bocetos"
    if mode == "bocetos": S = [f for pl in P for f in frames(pl, FPS, True)]
    elif mode == "plan":
        t = 0
        for pl in P: print(f'{t:6.1f}s  {pl["dur"]:4.1f}s  {pl["n"]:20s} {pl["text"]}'); t += pl["dur"]
        print(f'TOTAL {t:.1f} s'); sys.exit()
    else: S = [f for pl in P for f in frames(pl, int(sys.argv[2]) if len(sys.argv) > 2 else FPS)]
    print(json.dumps(S))
