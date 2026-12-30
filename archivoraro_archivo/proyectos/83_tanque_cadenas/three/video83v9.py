"""83 · v9 (09-12-2026) — TODO el vídeo con las reglas nuevas del usuario:
UNA cámara que viaja de un plano a otro (vuelos con barrido, sin cortes) salvo 2 cortes (entrar y salir de la calle del ciego),
61–70 s, andar con pies clavados (walk2), nadie quieto > 1 s (capa busy: gestos cada ~1 s), cara distinta cada 1–1,5 s,
gancho del clip83 (tanque con cadenas girando y minas reventando) y la escena del cuello del clip83 alargada.
  python3 video83v9.py plan            → tiempos
  python3 video83v9.py full 60 > f.json  (PC)      python3 video83v9.py key > k.json (hoja de revisión)"""
import json, math, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
_a = sys.argv; sys.argv = ['x', '30']
import video83 as V, clip83 as C
sys.argv = _a
ease, spring, mix, faces, walk2, along = V.ease, V.spring, V.mix, C.faces, C.walk2, C.along
WPS = 3.3                                  # palabras por segundo de la voz (provisional hasta el MP3)
FL = 1.0                                   # duración de un vuelo de cámara entre planos
OLD = {p["n"]: p for p in V.P}
NEW = {   # GUION v7: v6 + burla con mote, «Verás:» antes del ciego y remate del sargento (fórmula 80/82)
 "P01_gancho": "Le colgó cuarenta y tres cadenas a un tanque… y las puso a girar.",
 "P02_cuello": "[angry] Su sargento lo agarra del cuello: «¡Ahí delante hay un campo de minas!»",
 "P04_tornillo": "Pero él ni le mira. Aprieta un tornillo y dice: «Llévame a ese campo».",
 "P05_no_volvieron": "Nadie que entra ahí vuelve a salir.",
 "P06_ninguna": "Y él contesta: «Yo no voy a pisar ninguna».",
 "P06b_burla": "[laughs] El pelotón entero se parte de risa: «¡El tanque con fregona!»",
 "P07_bombardeo": "Entonces bombardean la colina: quedarse es peor que cruzar.",
 "P08_arrastrandose": "El pelotón se arrastra hasta el borde del campo.",
 "P09_enemigo": "Al otro lado, el enemigo está tranquilo:",
 "P10_esperar": "solo tiene que esperar a que alguien pise una mina.",
 "P11_bayoneta": "Un soldado pincha el suelo con la bayoneta…",
 "P12_tres_minas": "y vuelve temblando: tres minas en un metro.",
 "P13_arranca": "Entonces él arranca el motor y se mete en el campo.",
 "P14_bum": "¡Bum! Una mina explota delante del tanque. Y otra. Y otra.",
 "P15_mina": "Una mina solo explota si alguien la pisa.",
 "P16_ciego": "Verás: imagina a un ciego tanteando con el bastón antes de pisar.",
 "P17_43_bastones": "Pues son cuarenta y tres bastones a la vez… y lo que encuentran, explota.",
 "P18_camino": "El tanque cruza el campo y deja detrás un camino limpio.",
 "P19_trinchera": "Y el enemigo, que esperaba una pisada… tiene el tanque encima.",
 "P20_manos": "[deadpan] Así que levanta las manos…",
 "P21_nadie": "Y el sargento que se reía… ahora pisa justo detrás del de la fregona."}
def dur_of(text): return max(2.0, round(len(text.replace('[angry]', '').replace('[deadpan]', '').replace('[laughs]', '').split()) / WPS + .15, 2))

# ---------- personajes: capa «nunca quieto» ----------
ALT = {"k_rabia": "k_sorpresa", "k_chulo": "k_contento", "k_sorpresa": "k_rabia", "k_contento": "k_chulo"}
GEST = {   # gestos (brazo L, brazo R) que se alternan cada ~1 s según la cara
    "k_rabia": [([-60, 400], [560, -380]), ([230, -260], [430, -60]), ([-40, 420], [300, -520])],
    "k_chulo": [([200, 120], [200, 120]), ([-40, 420], [380, -420]), ([150, -480], [150, -480])],
    "k_sorpresa": [([260, -380], [260, -380]), ([180, -560], [180, -560]), ([420, -200], [420, -200])],
    "k_contento": [([-40, 420], [360, -600]), ([300, -300], [300, -300]), ([-40, 420], [480, -200])]}
def busy(c, t, i):
    if c.get("quiet"): return c
    c = dict(c); f0 = c.get("face", "k_chulo")
    if not c.get("fixface") and f0 in ALT:      # cara: base 1,4 s, alternativa 0,8 s
        ph = (t + i * .7) % 1.7; c["face"] = f0 if ph < 1.0 else ALT[f0]
    if "legIK" in c: return c
    g = GEST.get(c["face"], GEST["k_chulo"]); P = 1.1 + .15 * (i % 3); n = math.floor((t + i * .4) / P); x = (t + i * .4) / P - n
    a, b = g[n % len(g)], g[(n + 1) % len(g)]; k = spring((x - .3) / .25) if x > .3 else 0
    w = math.sin(t * 7 + i)
    if "pose" not in c:
        c["pose"] = {"L": {"d": mix(a[0], b[0], k), "hand": "open", "front": 1}, "R": {"d": [v + 60 * w for v in mix(a[1], b[1], k)], "hand": "open", "front": 1}}
    else:   # pose fija del plano: se le añade un vaivén claro para que no sea una pegatina
        pz = {s: dict(v) for s, v in c["pose"].items()}
        for s, v in pz.items():
            if "d" in v: v["d"] = [v["d"][0] + 45 * math.sin(t * 3.1 + i + (s == "R")), v["d"][1] + 55 * math.sin(t * 2.3 + i * 2 + (s == "R"))]
        c["pose"] = pz
    c["lean"] = c.get("lean", 0) + 4 * math.sin(t * 2.6 + i)
    if c.get("habla"): c["talk"] = .3 + .55 * abs(math.sin(t * 11 + i))
    return c
def W2(d, dist, amp=1.0, H=1.7):   # andar con pies clavados (dist = metros andados)
    d = dict(d); leg, pose, head = walk2(dist, 1, H, amp); d["legIK"] = leg; d.setdefault("pose", pose); d["head"] = head; return d

# ---------- escena del cuello (P02–P04) y P06: el sargento y el del tanque junto al tanque parado ----------
def pareja(T, ph):   # T = s desde el inicio del bloque; ph = (fin andar, fin zarandeo, fin señalar, fin manos cabeza, fin bloque)
    A, B, Cc, D, E = ph; out = []
    sp, d = along([-13.2, 3.1], [-11.82, 2.75], 0, A, T)
    sg = {"who": "sg", "foot": sp, "look": [14, 0], "armW": 40, "face": "k_rabia"}
    if T < A:
        leg, pose, head = walk2(d, 1); sg.update({"legIK": leg, "pose": pose, "head": head, "lean": -5, "quiet": 0})
    elif T < B:
        k = spring((T - A) / .3); sh = math.sin(T * 17) * min(1, (T - A) * 3)
        sg.update({"lean": -8 + 12 * sh, "habla": 1, "head": [14 * sh, 0, 10 * sh], "face": faces(T, [(0, "k_rabia"), (A + 1.4, "k_sorpresa"), (A + 1.9, "k_rabia")]), "fixface": 1,
                   "pose": {"R": {"d": mix([-20, 440], [430 + 60 * sh, -60 + 70 * sh], k), "hand": "fist", "front": 1, "hs": 1.7}, "L": {"d": mix([-20, 440], [230, -260 + 40 * sh], k), "hand": "fist", "front": 1, "hs": 1.7}}})
    elif T < Cc:
        k = spring((T - B) / .3); sh = math.sin(T * 11); jab = max(0, math.sin((T - B) * 9.5)) ** 2
        sg.update({"lean": 4 + 8 * jab, "habla": 1, "look": mix([-14, 0], [-20, -2], k), "head": [3 * sh, 0, -6],
                   "pose": {"L": {"d": [-60, 380 + 20 * sh], "hand": "fist"}, "R": {"d": mix([430, -60], [560 + 110 * jab, -380 - 60 * jab], k), "hand": "open", "front": 1, "hs": 1.7}}})
    else:
        k = spring((T - Cc) / .35); sh = math.sin(T * 7)
        sg.update({"lean": -3, "head": [0, -6 * k, 8 * sh], "face": faces(T, [(0, "k_sorpresa"), (Cc + 1.0, "k_rabia"), (Cc + 2.0, "k_sorpresa"), (D, "k_rabia"), (D + .9, "k_sorpresa")]), "fixface": 1,
                   "pose": {"L": {"d": mix([-60, 380], [180, -560 + 40 * sh], k), "hand": "open", "front": 1, "hs": 1.7}, "R": {"d": mix([640, -420], [180 + 50 * sh, -560], k), "hand": "open", "front": 1, "hs": 1.7}}})
    tq = {"who": "tq", "foot": [-11.0, 2.25], "look": [-16, 6], "armW": 40, "fixface": 1}
    wr = lambda w: {"L": {"d": [-260, 60], "hand": "fist"}, "R": {"d": [-300 + 90 * w, -40 + 110 * w], "hand": "fist", "prop": "llave", "front": 1}}
    if T < A or B <= T < D:   # apretando el tornillo, ni le mira
        w = math.sin(T * 9); tq.update({"face": faces(T, [(0, "k_esfuerzo"), (B + .6, "k_chulo"), (B + 1.6, "k_esfuerzo"), (B + 2.6, "k_contento"), (B + 3.5, "k_esfuerzo"), (Cc + 1, "k_chulo"), (Cc + 2, "k_esfuerzo")]),
                                         "lean": 6 + 9 * w, "head": [6 * w, 0, 8 * w], "pose": wr(w)})
    elif T < B:               # le agarran del cuello
        sh = math.sin(T * 17) * min(1, (T - A) * 3)
        tq.update({"face": faces(T, [(0, "k_sorpresa"), (A + .8, "k_chulo"), (A + 1.8, "k_contento"), (A + 2.6, "k_chulo")]), "foot": [-11.0 + .05 * sh, 2.25], "head": [8 * sh, -6, 6 * sh], "lean": 6 * sh,
                   "pose": {"L": {"d": [-40, 420 + 20 * sh], "hand": "open"}, "R": {"d": [-40, 420], "hand": "open"}}})
    else:                     # «Llévame a ese campo» / «Yo no voy a pisar ninguna»: se gira y señala el campo con la llave
        k = spring((T - D) / .35); jab = max(0, math.sin((T - D) * 6)) ** 2
        tq.update({"face": faces(T, [(0, "k_chulo"), (D + 1.0, "k_contento"), (D + 1.9, "k_chulo")]), "look": mix([-16, 6], [14, -2], k), "habla": 1, "lean": -2 + 4 * jab,
                   "pose": {"L": {"d": [-40, 420], "hand": "fist"}, "R": {"d": mix([-300, -40], [520 + 80 * jab, -300 - 40 * jab], k), "hand": "fist", "prop": "llave", "front": 1}}})
    for c in (tq, sg): c["fixface"] = 1
    return [tq, sg]
def orbit(keys, chars, T):   # cámara que gira alrededor de los personajes y siempre los encuadra
    cx = sum(c["foot"][0] for c in chars) / len(chars); cz = sum(c["foot"][1] for c in chars) / len(chars)
    ks = [(k[0], [k[1], k[2], k[3]], [0, 0, 0], k[4]) for k in keys]
    (a, d, h), _, fov = C.path(ks, T); a = math.radians(a); g = C.V_HG(cx, cz)
    return [cx + math.sin(a) * d, g + h, cz + math.cos(a) * d], [cx, g + 1.0, cz], fov

# ---------- lista de segmentos ----------
S = []
def seg(n, **k): k["n"] = n; k.setdefault("text", NEW.get(n, "")); k.setdefault("dur", dur_of(k["text"])); S.append(k)
def from_old(n, **k):   # plano antiguo: cámara p0→p1 sin pararse, personajes con walk2 donde andaban
    o = OLD[n]; d = dict(sc=o["sc"], t0=o["t0"], fov=o["fov"], p0=o["p0"], p1=o["p1"], l0=o["l0"], l1=o["l1"], chars=o["chars"])
    for kk in ("boom", "fill", "calle", "sun", "follow"):
        if kk in o: d[kk] = o[kk]
    d.update(k); seg(n, **d)

seg("P01_gancho", sc=V.DRIVE, t0=6.0, hook=1)
B_TXT = [NEW[n] for n in ("P02_cuello", "P04_tornillo")]
dB = [dur_of(x) for x in B_TXT]; PH = (1.3, dB[0] * .6, dB[0] + .4, sum(dB) - 2.0, sum(dB))
seg("P02_P04_cuello", text=" / ".join(B_TXT), dur=sum(dB), sc=V.STILL, t0=1.0,
    orb=[(0, -14, 6.8, 1.4, 42), (1.6, 4, 5.0, 1.45, 40), (3.0, 10, 4.6, 1.55, 40), (4.6, -38, 5.4, 1.8, 42), (6.4, -20, 4.8, 1.5, 40), (sum(dB), 18, 5.8, 1.8, 41)],
    pchars=lambda T: pareja(T, PH))
from_old("P05_no_volvieron", p0=[-9.5, 4.5, 1.0], p1=[-5.0, 6.0, -2.5])
seg("P06_ninguna", sc=V.STILL, t0=4.0, orb=[(0, 30, 6.0, 2.2, 42), (1.5, 10, 5.0, 1.6, 40), (3.6, -8, 4.8, 1.5, 40)],
    pchars=lambda T: [dict(c, fixface=0) for c in pareja(T + 20, (.01, .02, .03, 20, 99))])
def burla(T):   # todos se parten de risa señalando las cadenas; el de las cadenas, chulo, sigue a lo suyo
    tq, sg = [dict(c, fixface=0) for c in pareja(T + 20, (.01, .02, .03, 20, 99))]
    tq.update(face="k_chulo", look=[-16, 6]); sg = {"who": "sg", "foot": [-11.82, 2.75], "face": "k_contento", "risa": 1, "habla": 1, "look": [14, 0], "armW": 40,
                                                   "pose": {"L": {"d": [140, 160], "hand": "fist", "front": 1}, "R": {"d": [520 + 60 * max(0, math.sin(T * 8)), -300], "hand": "fist", "front": 1}}}
    out = [tq, sg]
    for k, (w, x, z) in enumerate((("s1", -13.0, 3.7), ("by", -9.9, 3.5), ("s2", -13.6, 2.3))):
        jab = max(0, math.sin(T * 7 + k)) ** 2
        out.append({"who": w, "foot": [x, z], "face": "k_contento", "risa": 1, "habla": 1, "look": [12 if x < -11 else -12, 0], "lean": -6 + 10 * jab,
                    "pose": {"L": {"d": [120, 180 + 40 * jab], "hand": "fist", "front": 1}, "R": {"d": [480 + 80 * jab, -260 - 60 * jab], "hand": "fist", "front": 1}}})
    return out
seg("P06b_burla", sc=V.STILL, t0=6.0, orb=[(0, -8, 5.8, 1.6, 42), (1.6, -22, 6.2, 1.8, 43), (3.2, -34, 6.4, 2.0, 44)], pchars=burla)
def run07(u, t):
    return [W2({"who": w, "foot": [-24.6 + 3.4 * u + dx, z], "face": "k_sorpresa", "lean": 12, "look": [12, 0], "sacude": [[5.2, 6.9, 8.0, 9.6], 1.0]}, -24.6 + 3.4 * u, 1.25)
            for w, dx, z in (("sg", .8, 2.0), ("s1", -.4, 3.4), ("by", .2, .6), ("s2", -1.0, 1.4))]
from_old("P07_bombardeo", chars=run07)
def crawl9(u, t):
    out = []
    for i, (w, x, z) in enumerate((("sg", -12.4, 3.2), ("s1", -13.8, 4.0), ("by", -15.1, 3.1), ("s2", -16.4, 3.9))):
        d = W2({"who": w, "foot": [x + 1.8 * u, z], "face": "k_rabia" if w == "sg" else "k_sorpresa", "look": [12, 2], "lean": 14}, 1.8 * u + i * .17, .6)
        d["legIK"]["hip"][1] += 70; d["legIK"]["kneeOut"] = .8
        if w == "sg": d["pose"] = {"L": {"d": [-10, 420]}, "R": {"d": [380, -120 + 60 * math.sin(t * 4)], "hand": "open", "front": 1}}; d["habla"] = 1
        out.append(d)
    return out
from_old("P08_arrastrandose", chars=crawl9)
from_old("P09_enemigo")
from_old("P10_esperar")
from_old("P11_bayoneta")
from_old("P12_tres_minas")
from_old("P13_arranca", t0=.2)
from_old("P14_bum")
def mina15(u, t):   # un soldado va a pisar una de las minas de la bayoneta y se frena en seco
    x = -9.6 + .7 * min(u, .55) / .55
    d = W2({"who": "s1", "foot": [x, -2.6], "face": "k_sorpresa", "look": [6, 8]}, x - (-9.6), .8) if u < .55 else \
        {"who": "s1", "foot": [x, -2.6], "face": "k_sorpresa", "look": [6, 10], "lean": -10 * spring((u - .55) * 6),
         "pose": {"L": {"d": [260, -380], "hand": "open", "front": 1}, "R": {"d": [260, -380], "hand": "open", "front": 1}}}
    return [d]
from_old("P15_mina", chars=mina15, sc=V.DRIVE, t0=11.0, p0=[-4.4, 2.6, 1.2], p1=[-4.9, 2.3, .6], l0=[-8.6, .5, -3.0], l1=[-8.6, .4, -3.1])
def ciego(u, t):
    lx = -5.0 + 1.6 * u; ph = (lx + 5) * 6 / .4
    return [W2({"who": "ci", "foot": CWf(lx, .16, 4.3), "face": "k_contento", "look": [-10, 2], "flip": True, "wdir": [math.cos(V.CTH), -math.sin(V.CTH)], "brot": -113 + 9 * math.sin(ph),
                "pose": {"L": {"d": [-10, 470]}, "R": {"d": [240 + 25 * math.sin(ph), 285 - 20 * abs(math.sin(ph))], "hand": "fist", "prop": "baston", "ps": 1, "front": 1}}}, 1.6 * u, .6)]
CWf = V.CW
from_old("P16_ciego", chars=ciego, cut_in=1)
from_old("P17_43_bastones", cut_in=1)
def peloton9(u, t, x0):
    return [W2({"who": w, "foot": [x0 + dx, z], "face": "k_contento", "look": [10, 0], "habla": w == "sg"}, x0 + dx)
            for w, dx, z in (("sg", 0, .7), ("s1", -1.5, -.7), ("by", -2.6, 1.0), ("s2", -4.0, -.2))]
from_old("P18_camino", chars=lambda u, t: peloton9(u, t, V.tx(V.DRIVE, t) - 9))
from_old("P19_trinchera")
def manos20(u, t):   # rendición: manos arriba temblando, se miran entre ellos
    out = []
    for k, c in enumerate(OLD["P20_manos"]["chars"](u, t)):
        c = dict(c, quiet=1, head=[8 * math.sin(t * 5 + k), 0, 16 * math.sin(t * 2.6 + k * 2)], look=[-12 + 14 * math.sin(t * 2.6 + k * 2), -4])
        c["armW"] = 40; c["pose"] = {s: dict(v, hs=1.7, d=[v["d"][0] + 18 * math.sin(t * 31 + k), v["d"][1] + 14 * math.sin(t * 27)]) for s, v in c["pose"].items()}
        c["face"] = "k_sorpresa" if (t + k * .5) % 1.6 < 1.0 else "k_contento"; out.append(c)
    return out
from_old("P20_manos", chars=manos20, p0=[57.0, 2.9, 9.8], p1=[57.4, 3.0, 10.2], l0=[49.6, 3.1, 2.7], l1=[49.6, 3.1, 2.7])
def remate21(u, t):   # el sargento que se reía va el primero, de puntillas, pisando justo en las huellas del tanque
    out = peloton9(u, t, 33.0 + 1.1 * (t - 10.4))
    for c in out:
        if c["who"] == "sg":
            c.update(face="k_sorpresa", look=[8, 12], lean=12, habla=0); c["legIK"] = walk2(c["foot"][0] * .7, 1, 1.7, .55)[0]
            c["pose"] = {"L": {"d": [-200, 120], "hand": "fist", "front": 1}, "R": {"d": [260, 100], "hand": "fist", "front": 1}}
    return out
def cam21(tau, chars):   # a la altura del sargento, de lado y algo por delante, con el tanque al fondo
    sg = next((c for c in chars if c["who"] == "sg"), None); x, z = (sg["foot"][0], sg["foot"][1]) if sg else (36.0, .7)
    g = C.V_HG(x, z); a = tau / 4.4
    return [x + 3.6 - .5 * a, g + 1.4, z + 3.4 - .3 * a], [x - .6, g + 1.0, z - .3], 42
from_old("P21_nadie", chars=remate21, camfn=cam21)

# ---------- tiempos reales de la voz ----------
# Con el MP3 del guion v6: DURS="d1,…,d21" (segundos de cada una de las 21 frases, en orden). La 2.ª y 3.ª frase
# (cuello + tornillo) van en el mismo bloque. Así se resincroniza TODO sin tocar nada más.
import os
if os.environ.get("DURS"):
    d = [float(x) for x in os.environ["DURS"].split(",")]; assert len(d) == 21, "hacen falta 21 duraciones (una por frase del guion v7)"
    d = [d[0], d[1] + d[2]] + d[3:]
    for sg_, x in zip(S, d): sg_["dur"] = x
    dB[:] = [d[1] * 0.5, d[1] * 0.5]; PH = (1.3, d[1] * .3, d[1] * .45, d[1] - 2.0, d[1])
# ---------- tiempos y cámara ----------
T0 = []; acc = 0
for s in S: T0.append(acc); acc += s["dur"]
TOT = acc
def seg_cam(s, tau, chars):
    if s.get("hook"):
        k = 2.25 / s["dur"] * 1.0; keys = [(a / k if a else 0, p, l, f) for a, p, l, f in C.CAM_HOOK]
        keys = [(0.0, [-1.6, .95, 2.6], [-8.2, 1.9, -.2], 48), (s["dur"] * .55, [-1.0, 1.15, 3.2], [-7.2, 1.7, -.1], 46), (s["dur"] + .3, [.2, 2.2, 5.2], [-5.0, 1.0, .4], 50)]
        return C.path(keys, tau)
    if "camfn" in s: return s["camfn"](tau, chars)
    if "orb" in s: return orbit(s["orb"], chars or [{"foot": [-11.5, 2.5]}], tau)
    u = tau / s["dur"]; p = [a + (b - a) * u for a, b in zip(s["p0"], s["p1"])]; l = [a + (b - a) * u for a, b in zip(s["l0"], s["l1"])]
    if s.get("follow"):
        d = (V.tx(s["sc"], s["t0"] + tau) - V.tx(s["sc"], s["t0"])) * s["follow"]; p[0] += d; l[0] += d
    return p, l, s["fov"]
def seg_chars(s, tau):
    t = s["t0"] + tau
    if "pchars" in s: return s["pchars"](tau)
    if "chars" in s: return s["chars"](min(1, max(0, tau / s["dur"])), t)
    return []
def raw(T):   # contenido y cámara de un instante, con los vuelos entre segmentos
    i = max(j for j in range(len(S)) if T0[j] <= T or j == 0); s = S[i]; tau = T - T0[i]
    chars = seg_chars(s, tau); p, l, fov = seg_cam(s, tau, chars)
    # vuelo: en la última mitad de FL antes del cambio y la primera mitad después (salvo cortes)
    for j, side in ((i + 1, -1), (i, +1)):
        if j <= 0 or j >= len(S) or S[j].get("cut_in"): continue
        a, b = S[j - 1], S[j]; tb = T0[j]
        if abs(T - tb) >= FL / 2: continue
        ta, tz = tb - FL / 2, tb + FL / 2
        ca = seg_cam(a, ta - T0[j - 1], seg_chars(a, ta - T0[j - 1])); ca2 = seg_cam(a, ta - T0[j - 1] - .25, seg_chars(a, ta - T0[j - 1] - .25))
        cb = seg_cam(b, FL / 2, seg_chars(b, FL / 2)); cb2 = seg_cam(b, FL / 2 + .25, seg_chars(b, FL / 2 + .25))
        u = ease((T - ta) / FL)
        dist = math.dist(ca[0], cb[0]); arc = max(3.0, min(6, .12 * dist)) * math.sin(math.pi * u)
        p = C.cr(ca2[0], ca[0], cb[0], cb2[0], u); p[1] += arc
        l = C.cr(ca2[1], ca[1], cb[1], cb2[1], u); fov = ca[2] + (cb[2] - ca[2]) * u
        if T < tb: chars = seg_chars(a, T - T0[j - 1])
        break
    return s, i, tau, chars, p, l, fov
def frame(T, fps):
    s, i, tau, chars, p, l, fov = raw(T)
    t = s["t0"] + tau
    if s.get("hook"):
        sh = .06 * math.exp(-max(0, tau - .35) * 3) * math.sin(tau * 60); p = [p[0], p[1] + sh, p[2] + sh * .7]
    dust = 0
    if s.get("hook"): dust = max(0, (tau - (s["dur"] - .45)) / .45)
    if i == 1: dust = max(dust, 1 - tau / .5)
    # barrido: desenfoque según lo rápido que gira la mirada de la cámara
    _, _, _, _, p2, l2, _ = raw(min(TOT, T + 1 / fps))
    f1 = [a - b for a, b in zip(l, p)]; f2 = [a - b for a, b in zip(l2, p2)]
    cosang = sum(a * b for a, b in zip(f1, f2)) / (math.hypot(*f1) * math.hypot(*f2) + 1e-9)
    angv = math.degrees(math.acos(max(-1, min(1, cosang)))) * fps; mv = math.dist(p, p2) * fps
    blur = min(1, max(0, (angv - 40) / 160) + max(0, (mv - 12) / 60))
    sc = s["sc"]
    if s["n"] in ("P20_manos", "P21_nadie"): sc = dict(V.STOPF, spinT=None)
    fr = {"name": f"V_{round(T * fps):06d}", "t": t, "sc": sc, "sun": s.get("sun", [.55, .42, .72]), "fov": fov, "p": p, "l": l, "hand": .02,
          "fill": s.get("fill", .6), "chars": [busy(V.life(c, t, k), t, k) for k, c in enumerate(chars)], "dust": round(dust, 3), "blur": round(blur, 3)}
    # ANDAR según el ángulo de cámara: el dibujo es plano, así que el paso hacia los lados solo vale si anda de lado.
    # De frente → pasos en el sitio (levanta pies, rodillas abiertas), nunca piernas en X; y el paso siempre va hacia donde avanza.
    fv = [l[0] - p[0], l[2] - p[2]]; n = math.hypot(*fv) or 1; rgt = [-fv[1] / n, fv[0] / n]
    for c in fr["chars"]:
        lg = c.get("legIK")
        if not lg or "L" not in lg: continue
        wd = c.get("wdir", [1, 0]); f = (wd[0] * rgt[0] + wd[1] * rgt[1]) * (-1 if c.get("flip") else 1)
        sg_ = 1 if f >= 0 else -1; a = abs(f)
        lg = dict(lg); lg["L"] = [lg["L"][0] * f, lg["L"][1] * (1 + .35 * (1 - a))]; lg["R"] = [lg["R"][0] * f, lg["R"][1] * (1 + .35 * (1 - a))]
        lg["rotL"] = lg.get("rotL", 0) * sg_ * a; lg["rotR"] = lg.get("rotR", 0) * sg_ * a
        lg["kneeOut"] = max(lg.get("kneeOut", .35), .35 + .45 * (1 - a)); c["legIK"] = lg
    for c in fr["chars"]:   # ESTILO: manos = bolas de tinta SIN DEDOS (nunca "open")
        for v in (c.get("pose") or {}).values():
            if isinstance(v, dict) and v.get("hand") == "open": v["hand"] = "fist"
            if isinstance(v, dict) and v.get("hs", 1) > 1.2: v["hs"] = 1.2   # manos no demasiado grandes (usuario, 10-12)
    if s.get("boom"): fr["boom"] = s["boom"]
    if s.get("calle"): fr["calle"] = 1
    return fr

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "plan"
    if mode == "plan":
        for s, t in zip(S, T0): print(f'{t:6.1f}  {s["dur"]:4.1f}  {"CORTE " if s.get("cut_in") else "vuelo "} {s["n"]:18s} {s["text"][:70]}')
        print(f"TOTAL {TOT:.1f} s · cortes: {sum(1 for s in S if s.get('cut_in'))}"); sys.exit()
    fps = int(sys.argv[2]) if len(sys.argv) > 2 else 30
    if mode == "key": Ts = [x * .5 for x in range(int(TOT * 2))]   # 1 cada 0,5 s
    else: Ts = [k / fps for k in range(int(TOT * fps))]
    print(json.dumps([frame(T, fps) for T in Ts]))
