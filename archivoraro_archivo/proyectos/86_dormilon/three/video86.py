"""86 · EL DORMILÓN — VÍDEO COMPLETO SIN VOZ (guion v1e). Tiempos PROVISIONALES (≈3 palabras/s) hasta el MP3.
Reglas: máximo 2 cortes (ir a la casa de la mirilla y volver), la cámara viaja SUAVE (camino filtrado, sin tirones ni barridos rápidos),
todo fundido (cada postura entra con transición, nada cambia de golpe), nadie quieto (capa life), lo que dice la voz se ve a la vez.
  python3 video86.py frames 30 > WS/frames86.json      → fotogramas para render86.js (FR=frames86.json)
  python3 video86.py key 5 > WS/key86.json             → 5 por segundo para revisar antes del render
  python3 video86.py words > words86.json              → palabras con tiempos para subs85.py
  python3 video86.py plan                              → tiempos de cada frase"""
import json, math, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
I = json.load(open(os.path.join(HERE, '../blender/trinchera86_info.json')))
PLAN = {s['name']: s for s in json.load(open(os.path.join(HERE, 'planos86.json')))}
AG, PL, POSTE, TRIG, HANDI, MI = I['agujero'], I['plancha'], I['poste'], I['trig'], I['hand'], I['mirilla']

# ================= utilidades =================
def ss(a, b, x): t = max(0, min(1, (x - a) / (b - a))) if b != a else float(x >= a); return t * t * (3 - 2 * t)
def ease(u): u = max(0, min(1, u)); return u * u * (3 - 2 * u)
def mix(a, b, k): return [x + (y - x) * k for x, y in zip(a, b)] if isinstance(a, list) else a + (b - a) * k
def N(x, sd): return (math.sin(x + sd * 1.7) + .6 * math.sin(x * 2.3 + sd * 3.1) + .3 * math.sin(x * 4.1 + sd * .7)) / 1.9
def norm(v): n = math.sqrt(sum(x * x for x in v)) or 1; return [x / n for x in v]
def cr(p0, p1, p2, p3, u): return [.5 * ((2 * b) + (-a + c) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (-a + 3 * b - 3 * c + d) * u ** 3) for a, b, c, d in zip(p0, p1, p2, p3)]
STEP = 200
def walk2(dist, sgn=1, H=1.7, amp=1.0):
    s_m = STEP * H / 2000; p = dist / (2 * s_m); out = {}
    for foot, off in (("L", 0), ("R", .5)):
        u = (p + off) % 1
        if u < .5: x = STEP / 2 - STEP * (u / .5); y = 0; rot = 0
        else: v = (u - .5) / .5; x = -STEP / 2 + STEP * ease(v); y = -95 * math.sin(math.pi * v) * amp; rot = 18 * math.sin(math.pi * v) * sgn
        out[foot] = [sgn * x * amp, y]; out["rot" + foot] = rot
    ph = 2 * math.pi * p * 2; bob = 18 * (1 - abs(math.cos(ph))) * amp; sway = 10 * math.sin(math.pi * 2 * p) * amp
    leg = {"hip": [sway, 26 - bob], "L": out["L"], "R": out["R"], "rotL": out["rotL"], "rotR": out["rotR"], "kneeOut": .35}
    arm = 150 * math.sin(math.pi * 2 * p) * amp
    pose = {"L": {"d": [-20 - arm * sgn * .3, 440 - abs(arm) * .25], "hand": "fist"}, "R": {"d": [-20 + arm * sgn * .3, 440 - abs(arm) * .25], "hand": "fist"}}
    return leg, pose, [0, 6 * (1 - abs(math.cos(ph))), -4 * math.sin(math.pi * 2 * p)]

# ================= posturas =================
def P2(L, R, fl=None, fr=None, **k):
    a = {"L": {"d": L, "hand": "fist"}, "R": {"d": R, "hand": "fist"}}
    if fl: a["L"]["front"] = 1
    if fr: a["R"]["front"] = 1
    for s_, kv in k.items(): a[s_[0].upper()].update(kv)
    return a
QUIETO = P2([-10, 470], [-10, 470]); DORMIDO = P2([-60, 470], [-60, 470])
REACH = P2([430, -380], [330, -400], fr=1); ANT = P2([400, -330], [380, -320], 1, 1); TIRA2 = P2([260, -170], [170, -190], 1, 1)
AJUSTA = P2([420, -360], [360, -300], 1, 1)                     # manos en el fusil
MANOS = P2([160, 120], [200, 100], 1, 1); BOSTEZO = P2([330, -420], [330, -420])
GORRO = P2([120, -380], [120, -380], 1, 1); DEDO = P2([-60, 470], [250, -340], fr=1)   # dedo delante, a la altura de la cara (antes quedaba detrás del gorro)
DCUERDA = P2([-60, 470], [260, 120], fr=1)                      # dormido con la cuerda en la mano
PUNOS = P2([260, 120], [260, 120]); SENALA_ABAJO = P2([200, 300], [450, 160]); GRITA = P2([300, 60], [380, -120])
TAZA = {"L": {"d": [-10, 470]}, "R": {"d": [-60, -330], "hand": "fist", "prop": "taza", "ps": .55, "front": 1}}
CUBRE = P2([120, -380], [120, -380], 1, 1)
CHIST = {"L": {"d": [200, -120], "hand": "fist", "prop": "almohada", "ps": 1.4, "front": 1}, "R": {"d": [170, -400], "front": 1}}   # almohada en una mano, el dedo en los labios
PALA = lambda k: {"L": {"d": [120, 330 - 120 * k], "front": 1}, "R": {"d": [260, 260 - 160 * k], "hand": "fist", "prop": "pala", "ps": .75, "front": 1}}
PRIS = {"L": {"d": [-90, -560], "hand": "fist", "front": 1}, "R": {"d": [-90, -560], "hand": "fist", "prop": "prismaticos", "ps": .9, "front": 1}}
ALMOHADA = {"L": {"d": [200, -120], "hand": "fist", "front": 1}, "R": {"d": [380, -220], "hand": "fist", "prop": "almohada", "ps": .8, "front": 1}}
ALMOHADA_PON = {"L": {"d": [300, 60], "hand": "fist", "front": 1}, "R": {"d": [420, 40], "hand": "fist", "prop": "almohada", "ps": 1.4, "front": 1}}
ABRAZA = {"L": {"d": [170, -330], "hand": "fist", "prop": "almohada", "ps": 1.4, "front": 1}, "R": {"d": [-60, 470]}}              # v10: dormido abrazado a la almohada
ABRAZA_DEDO = {"L": {"d": [170, -330], "hand": "fist", "prop": "almohada", "ps": 1.4, "front": 1}, "R": {"d": [250, -380], "front": 1}}   # …y el dedo, sin abrir los ojos
MANTA = {"L": {"d": [200, -60], "hand": "fist", "front": 1}, "R": {"d": [330, -200], "hand": "fist", "prop": "manta", "ps": .8}}
RODILLAS = P2([70, 340], [70, 340], 1, 1); RISA = {"L": {"d": [-200, 290], "front": 1, "out": "down"}, "R": {"d": [470, -160], "hand": "fist"}}
RELAJA = {"L": {"d": [150, 110], "hand": "fist", "front": 1}, "R": {"d": [-40, -170], "hand": "fist", "prop": "taza", "ps": .55, "front": 1}}   # v14: taza al pecho y mano en la barriga (antes las manos en las mejillas)
RETUERCE = {"L": {"d": [-120, -300], "hand": "fist", "front": 1}, "R": {"d": [-60, -330], "hand": "fist", "prop": "taza", "ps": .55, "front": 1}}
SALUDA = {"L": {"d": [-60, -300], "hand": "fist", "prop": "taza", "ps": .55, "front": 1}, "R": {"d": [330, -430], "hand": "fist"}}
VUELA = P2([330, -420], [330, -420]); UP = P2([300, -470], [300, -470]); EQUILIBRIO = P2([380, -60], [380, -60])
MIRA = P2([120, -300], [160, -260], 1, 1); TIRA_PREP = P2([200, 160], [260, 180], 1, 1); TIRA = P2([-120, 260], [-260, 200], 1, 1)
# piernas
DE_PIE = {"hip": [0, 0], "L": [-30, 0], "R": [30, 0], "kneeOut": .35}
SIENTA = {"hip": [0, 600], "L": [-200, 0], "R": [200, 0], "kneeOut": .5}
SENTADO = {"hip": [0, 520], "L": [-120, 0], "R": [120, 0], "kneeOut": .9}
PATADA_PREP = {"hip": [0, 20], "L": [0, 0], "R": [-90, -150], "kneeOut": .35}; PATADA = {"hip": [0, 0], "L": [0, 0], "R": [140, -200], "kneeOut": .35}
AGACHA = {"hip": [0, 80], "L": [-60, 0], "R": [60, 0], "kneeOut": .7}; RODILLA_L = {"hip": [0, 90], "L": [-30, 0], "R": [30, 0], "kneeOut": .6}
TROPIEZO = {"hip": [0, 40], "L": [0, 0], "R": [-70, -230], "kneeOut": .35}

# ================= sistema de actuación: cada clave ENTRA fundida desde la anterior =================
NUM = ("lean", "squash", "air", "op")
def lerp_pose(a, b, k):
    if not a: return b
    if not b: return a
    o = {}
    for s_ in ("L", "R"):
        A, B = a.get(s_, {"d": [-10, 470]}), b.get(s_, {"d": [-10, 470]})
        d = dict(B if k > .5 else A); d["d"] = mix(A["d"], B["d"], ease(k)); o[s_] = d
    return o
def lerp_leg(a, b, k):
    a = a or DE_PIE; b = b or DE_PIE; o = {}
    for kk in set(a) | set(b):
        va, vb = a.get(kk, DE_PIE.get(kk)), b.get(kk, DE_PIE.get(kk))
        if isinstance(va, list) and isinstance(vb, list): o[kk] = mix(va, vb, k)
        elif isinstance(va, (int, float)) and isinstance(vb, (int, float)): o[kk] = va + (vb - va) * k
        else: o[kk] = vb if k > .5 else va
    return o
def lerp_state(a, b, k):
    if k >= 1: return dict(b)
    o = dict(b if k > .5 else a)
    for kk in ("foot", "head", "look"):
        if kk in a and kk in b: o[kk] = mix(a[kk], b[kk], ease(k))
    for kk in NUM:
        if kk in a or kk in b: o[kk] = mix(a.get(kk, 0), b.get(kk, 0), ease(k))
    o["pose"] = lerp_pose(a.get("pose"), b.get("pose"), k)
    if "legIK" in a or "legIK" in b: o["legIK"] = lerp_leg(a.get("legIK"), b.get("legIK"), ease(k))
    o["face"] = b.get("face") if k > .3 else a.get("face")
    if a.get("who") != b.get("who"): o["who"] = b["who"] if k > .5 else a["who"]
    return o
def act(keys, T, H=1.8):
    """keys: [(t, estado)] ordenadas. estado puede llevar 'bl' (duración del fundido, por defecto .28 s) y 'ruta': [puntos] + 't1' (anda)."""
    if T < keys[0][0]: return None
    i = max(j for j in range(len(keys)) if keys[j][0] <= T)
    t0, cur = keys[i]; cur = dict(cur)
    if "ruta" in cur:   # anda por la ruta entre t0 y t1 (pies clavados)
        pts, t1 = cur.pop("ruta"), cur.pop("t1"); Ls = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:])]; tot = sum(Ls)
        u = min(1, max(0, (T - t0) / (t1 - t0))); d = tot * (u * .55 + ease(u) * .45); dd = d
        for a, b, L in zip(pts, pts[1:], Ls):
            if dd <= L or b is pts[-1]: kk = min(1, dd / L) if L else 1; cur["foot"] = [a[0] + (b[0] - a[0]) * kk, a[1] + (b[1] - a[1]) * kk]; break
            dd -= L
        if 0 < u < 1:
            amp = min(1, u * 6, (1 - u) * 6)
            leg, pose, head = walk2(d, cur.pop("sgn", 1), H, .9 * amp + .1); cur["legIK"] = leg; cur.setdefault("pose", pose); cur["head"] = [h + x for h, x in zip(cur.get("head", [0, 0, 0]), head)]
    if i == 0: return cur
    prev = dict(keys[i - 1][1]); prev.pop("ruta", None); prev.pop("t1", None)
    if "foot" not in prev: prev["foot"] = cur.get("foot")
    if keys[i - 1][1].get("ruta"): prev["foot"] = keys[i - 1][1]["ruta"][-1]
    bl = cur.pop("bl", .28); k = (T - t0) / bl if bl > 0 else 1
    if "ruta" in keys[i][1]: k = 1   # mientras anda manda el paso
    return lerp_state(prev, cur, k) if k < 1 else cur
def life(c, t, i):
    c = dict(c); sd = i * 2.3 + len(c.get("who", "")) * 1.1
    hd = list(c.get("head", [0, 0, 0])); lean = c.get("lean", 0); calm = c.pop("calma", 1)
    hd[0] += N(t * .9, sd) * 4 * calm; hd[1] += (3 * math.sin(t * 1.9 + sd) + N(t * .7, sd + 2) * 2) * calm; hd[2] += N(t * .8, sd + 4) * 4 * calm
    lean += N(t * .5, sd + 6) * 2.5 * calm
    lk = list(c.get("look", [0, 0])); sac = math.floor((t + sd) / 1.3); lk = [lk[0] + 3 * math.sin(sac * 12.9898 + sd), lk[1] + 2 * math.sin(sac * 78.233 + sd)]
    for t0, f in c.pop("sacudes", []):
        x = t - t0
        if 0 <= x < 1.2: e = math.exp(-4 * x) * f; hd[0] += 9 * e * math.sin(x * 47); hd[1] += 16 * e; lean += 7 * e * math.sin(x * 31); hd[2] += 7 * e * math.sin(x * 39)
    if c.pop("risa", 0): b = abs(math.sin(t * 9)); hd[1] -= 10 + 8 * b; hd[2] -= 6; lean -= 3 + 2 * b
    if c.pop("habla", 0): c["talk"] = .3 + .55 * abs(math.sin(t * 11 + i))
    if "pose" in c and not c.pop("fija", 0):
        pz = {s_: dict(v) for s_, v in c["pose"].items()}
        for s_, v in pz.items():
            if "d" in v: v["d"] = [v["d"][0] + 20 * math.sin(t * 2.6 + i + (s_ == "R")) * calm, v["d"][1] + 22 * math.sin(t * 2.0 + i * 2 + (s_ == "R")) * calm]
        c["pose"] = pz
    c["head"] = hd; c["lean"] = lean; c["look"] = lk
    if "blink" not in c: c["blink"] = 1 if ((t + sd * 1.37) % (2.6 + (i % 3) * .7)) < .11 else 0
    return c

# ================= guion y tiempos =================
FR = ["Este soldado ata su fusil a un poste… y se echa a dormir, con un francotirador enemigo cazándolos.",
      "Su sargento le da una patada: «¡Nos están cazando… y tú echándote la siesta!»",
      "Pero él ni abre los ojos. Solo dice: «Cuando se apague la lucecita, despiértame.»",
      "Y se pone más raro. Pasa la tarde moviendo el fusil milímetro a milímetro, mirando un solo punto de la colina.",
      "Luego ata una cuerda al gatillo… y se la enrolla en el dedo.",
      "Los demás ya le llaman «el dormilón». «Dormilón, ¿te traemos la almohada?»",
      "Mientras, en la colina, ese francotirador está tranquilo detrás de una plancha de acero.",
      "Mira y dispara por un agujerito del tamaño de una moneda, y nuestras balas le rebotan.",
      "Y ese agujerito es justo su error.",
      "Verás: es como la mirilla de la puerta de casa.",
      "Si ves luz, no hay nadie al otro lado. Si se pone negra… alguien está mirando.",
      "Y el agujerito tiene el cielo detrás: si el enemigo no mira, se ve una lucecita.",
      "Así que el sargento vigila la lucecita… brilla… brilla… y se apaga.",
      "No despierta al dormilón. Tira él de la cuerda… y la lucecita vuelve a brillar.",
      "¡Zas! En toda la cabeza del dormilón, que se despierta de golpe: «¿Ya se ha apagado… la lucecita?»"]   # v17: la gorra le golpea y rebota; se despierta en el mismo instante   # v11: el final sin voz no se entendía (el usuario): la voz lo cuenta
import re
def letras(w): return len(re.sub(r'[^A-Za-zÁÉÍÓÚáéíóúÑñü]', '', w))
GAP = {9: .7, 11: .25, 14: .65}   # v14: duración 61–71 s (YouTube); antes {9: 1.0, 11: .3, 14: .82}
RATE = (.052, .037, .15, .24, .2)   # v14: voz algo más ágil (antes .06+.042·letras, pausas .2/.3/.25)   # 14: espera a que se cierre la mira y empiece la fiesta   # antes de cada corte: un respiro
import clip86 as _C
# v8 (el usuario: «quiero que se presente en escena al principio al francotirador»): tras dormirse, la cámara gira a la colina,
# acerca hasta la plancha, la rodea y se ve al tirador apuntando por el agujerito; dispara y la cámara SIGUE A LA BALA hasta el saco junto al dormilón.
T_GIRO, T_HILL, T_TELE, T_ACER, T_LADO = 3.55, 4.5, 5.1, 5.75, 6.75
T_DISP1 = 7.15; T_BALA0 = T_DISP1 + .08; T_PING = T_BALA0 + .75
D1 = round(T_PING - 5.5, 3)
D2 = round(D1 - .8, 3)   # v14: la frase 2 entra 0,8 s antes (había 1,7 s sin voz tras el ¡ping!)                         # lo que se corre todo lo que venía detrás del ¡ping! del clip
F1_TAIL = [(3.95, 4.1), (4.13, 4.25), (4.35, 5.05), (5.3, 5.75), (6.5, 7.2)]
def build_words():
    W = [list(w) for w in _C.WORDS]
    for k, (a, b) in zip(range(13, 18), F1_TAIL): W[k][0], W[k][1] = a, b    # «con un francotirador enemigo cazándolos»: se ve al tirador (v8)
    for w in W[18:]: w[0] = round(w[0] + D2, 3); w[1] = round(w[1] + D2, 3)
    T0 = [0.0, W[18][0]]; t = W[-1][1] + .6   # frases 1-2: los tiempos del clip (sus momentos están medidos) + la presentación del tirador
    for li, fr in enumerate(FR):
        if li < 2: continue
        t += GAP.get(li, 0); T0.append(t)
        for w in fr.split():
            d = RATE[0] + RATE[1] * letras(w); W.append([round(t, 3), round(t + d, 3), w, li]); t += d + .03
            if re.search(r'[,:]$', w): t += RATE[2]
            elif re.search(r'[.…?!»]$', w): t += RATE[3]
        t += RATE[4]
    return W, T0
WORDS, T0 = build_words()
_WV = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'audio', 'words86.json')
if os.path.exists(_WV) and not os.environ.get('SINVOZ'):   # v18: tiempos REALES de la voz de ElevenLabs (alinear86.py + recortar86.py)
    WORDS = json.load(open(_WV)); T0 = [min(w[0] for w in WORDS if w[3] == li) for li in range(len(FR))]
    # v18c (el usuario: «hay muchísimas pausas»): la voz va seguida y la presentación del francotirador se ajusta a ELLA:
    # «francotirador» con el zoom a la plancha, «enemigo cazándolos» mientras la rodea, ¡pum! justo al acabar la frase
    _cz = max(w[1] for w in WORDS if w[3] == 0)
    T_DISP1 = round(_cz + .05, 3); T_LADO = T_DISP1 - .3; T_ACER = T_LADO - .85; T_TELE = T_ACER - .6; T_HILL = T_TELE - .3; T_GIRO = T_HILL - .35   # del zoom al acercamiento 0,6 s (con menos se veía solo suelo)
    T_BALA0 = T_DISP1 + .08; T_PING = T_BALA0 + .6
END = WORDS[-1][1]; TOT = round(END + 6.3, 2)
def tw(li, w, n=0, fin=False):
    c = 0; key = re.sub(r'[^a-zñáéíóú]', '', w.lower())
    for x in WORDS:
        if x[3] == li and re.sub(r'[^a-zñáéíóú]', '', x[2].lower()) == key:
            if c == n: return x[1] if fin else x[0]
            c += 1
    raise ValueError(f"{li} {w}")
def fin(li): return max(x[1] for x in WORDS if x[3] == li)
C1, C2 = T0[9] - .02, T0[11] - .02      # los dos cortes (a la casa y de vuelta)

# ================= sitios =================
DM_ATA = [0.92, -0.5]; DMBOX = [0.8, 1.84]
dv = norm([AG[k] - POSTE[k] for k in range(3)])
SCOPE = [0.45, 3.2, -2.6]
RIFLE_MID = [POSTE[k] + dv[k] * .35 for k in range(3)]
BEHIND = [POSTE[0] - dv[0] * 2.5 - .12, POSTE[1] + .9, POSTE[2] - dv[2] * 2.5]
BEH_L = [AG[0], AG[1] - 14.0, AG[2]]
EN = [PL[0] + .8, PL[2] - .6]
SG_RIFLE = [1.25, -0.5]   # un poco a la derecha del fusil: al girar hacia la mira no pasa su cara gigante por el cuadro
CAM_BEH = ([0.3, 3.2, 2.2], [1.45, 2.33, -0.6], 47)   # detrás, mirando a la colina: poste, fusil y quien está al lado
CAM_M3a = ([-0.1, 3.35, 3.4], [1.3, 3.35, -1.0], 50)   # v9 frase 3: él abajo, cielo arriba para el círculo de la mira
CAM_M3b = ([0.05, 3.3, 3.05], [1.3, 3.3, -1.0], 49)
CAM_S12a = ([-0.5, 3.3, 2.6], [1.45, 3.3, -0.6], 50)  # v9 frases 11-12: el sargento abajo
CAM_S12b = ([-0.35, 3.15, 1.65], [1.4, 3.15, -0.6], 47)
CAM_S12c = ([-0.15, 3.05, 1.15], [1.4, 3.05, -0.6], 46)
CAM_DOS = ([0.1, 3.75, 2.95], [1.05, 1.2, 0.3], 52)
CAM_BAY = ([-8.6, 4.75, -0.70], [1.05, 2.30, 1.15], 32)  # la bahía con la caja del dormilón
def P_(name, **ov):
    s = PLAN[name]; return (ov.get('p', s['p']), ov.get('l', s['l']), ov.get('fov', s['fov']))

# ================= tiempos clave =================
T_ATA0, VUELTA, NV = .05, .28, 4   # vueltas más lentas: a 30 fps cada vuelta ya no salta
T_ANT, T_NUDO = T_ATA0 + VUELTA * NV, 1.38
T_BAJA, T_SIENTA, T_GORRO = 2.35, 3.15, 3.35
T_ASOMA = T_LADO - .55                               # el cañón enemigo sale por el agujerito (se ve aún de frente)
T_SG0, T_SG1, T_PREP, T_GOLPE = 6.75 + D2, 7.75 + D2, 7.75 + D2, 8.08 + D2
if os.path.exists(_WV) and not os.environ.get('SINVOZ'):   # v18c: la patada justo en «patada» (la voz real)
    T_GOLPE = tw(1, 'patada') + .1; T_SG0 = T_GOLPE - 1.33; T_SG1 = T_PREP = T_GOLPE - .33
# frase 3: el dedo
T_DEDO = tw(2, "Solo") - .15
# frase 4: se levanta, va al fusil (andando, sin prisa), lo ajusta; la mira salta milímetro a milímetro
T_LEV = T0[3] + .05; T_FUSIL = T_LEV + 1.45   # v14: 1.75 → 1.45 (la frase es más corta)
T_SCOPE_OUT = fin(3) - .4; T_SCOPE_IN = T_FUSIL + .5; T_ZIN = T_SCOPE_IN + .5; T_ZIN1 = min(T_ZIN + 1.8, T_SCOPE_OUT - .5)
SALTOS = [tw(3, "milímetro") + .1, tw(3, "milímetro", 1) + .05, tw(3, "mirando") + .1, tw(3, "solo") + .05, tw(3, "punto") + .05, tw(3, "colina") - .05]
# frase 5: ata la cuerda al gatillo, vuelve a la caja desenrollándola (andando), se sienta y se la enrolla en el dedo
T_GAT = T0[4] + .15; T_VUELVE = tw(4, "gatillo", fin=True) + .15; T_SIENTA2 = T_VUELVE + 1.5; T_CORD_ON = T_SIENTA2 + .9   # hasta aquí la cuerda va en 2D, pegada a la mano
T_TROP = T_SIENTA2 + .7; T_FG0 = T_TROP - 1.5
# frase 6: burla
T_BURLA = T_TROP + .8
T_SG_PRIS0 = min(T_BURLA + .1, T0[6] - 1.4 - 1.8)   # v19: con la voz más seguida el paseo al escalón quedaba en 0,5 s (salto); mínimo 1,8 s, andando y no corriendo
# frase 7: prismáticos → zoom → la cámara se acerca a la plancha (zoom inverso: el encuadre se mantiene)
T_PRIS = T0[6] - .7; T_VUELO0 = tw(6, "colina") - .2; T_PRIS_IN = T_VUELO0; T_PZ1 = T_VUELO0 + .85
T_VUELO1 = tw(6, "plancha") + .1
T_SALUDA = tw(6, "acero") - .2
# frase 8: el cañón asoma y dispara; nuestras balas rebotan
T_ORB0, T_ORB1 = T_VUELO1 + .2, tw(7, "balas") - .2
T_CANON, T_DISP8 = tw(7, "dispara") - .3, tw(7, "dispara") + .2
CHISPAS = [tw(7, "balas"), tw(7, "le") + .05, tw(7, "rebotan") + .15]
# frase 9: al agujerito
T_PUSH9 = T0[8]
# casa (frases 10-11)
T_NEGRA = tw(10, "negra") - .1
# frase 12-13: vuelve con el sargento al fusil, entra en la mira; la lucecita brilla… se apaga
T_TURN12 = C2 + .5; T_IN12 = T_TURN12 + .75; T_IN12b = T_IN12 + 1.7
T_OUT12 = T_IN12b; T_IN13 = tw(12, "brilla") - .45; T_APAGA = tw(12, "apaga")
# frase 14
T_ZOUT14 = T_APAGA + .15; T_BEH14 = T_ZOUT14 + 1.3; T_CB14 = T_BEH14 + .6
T_MIRA_DM = T_ZOUT14 + .3; T_AGARRA = tw(13, "Tira") - .05; T_SG_VA0, T_SG_VA1 = T_BEH14 - .1, T_AGARRA - .05
# v15 · EFECTO ESPECIAL (el usuario: «súper bien animado, ultra, muy exótico, que llame muchísimo la atención, sin bugs»):
# «Tira» carga (cuerda que se tensa, casquillos y piedras que flotan) → «cuerda…» la vibración corre por la cuerda y la cámara baja de golpe
# al gatillo → disparo a cámara lenta → la cámara SIGUE A LA BALA hasta el agujerito → «vuelve» impacto: la gorra del tirador sale volando
# → «a brillar» la lucecita brilla → la cámara sigue a la gorra hasta nuestra trinchera → «¿Y el dormilón?» le cae en la cabeza, ni se entera.
T_CARGA0 = tw(13, "Tira"); T_TIRA14 = tw(13, "cuerda"); T_DISP14 = round(tw(13, "cuerda", fin=True) - .03, 3)
T_SLOW1 = T_DISP14 + .32                       # fin de la cámara lenta del disparo
T_IMPACTO = tw(13, "vuelve"); T_BRILLA = T_IMPACTO + .15
T_IN15 = T_DISP14 + 99; T_ZIN15 = T_ZIN15b = T_IN15   # (la mira a pantalla completa ya no existe)
T_GORRA0 = T_IMPACTO + .04; T_CLONK = tw(14, "Zas") + .05; T_LLEGA = T_CLONK + .02   # v17: vuelo rápido (~1,9 s): le da en la cabeza en «¡Zas!»; la cámara sigue a la gorra y se adelanta justo antes
T_DESP = T_CLONK + .03;
CAP_VUP = 3.2; CAP_GR = 9.8; CAP_Y1 = .1; CAP_Y0 = 2.27   # v17 rebote: hacia arriba · gravedad real · gorra apoyada en el suelo · altura de su cabeza (HEADW[1])
CAP_DR = (CAP_VUP + math.sqrt(CAP_VUP ** 2 + 2 * CAP_GR * (CAP_Y0 - CAP_Y1))) / CAP_GR; T_CAPSUELO = T_CLONK + CAP_DR   # lo que tarda en caer (≈1,07 s)
T_YA = tw(14, "Ya"); T_RIEN = tw(14, "lucecita", fin=True) + .05      # se despierta de golpe · «¿Ya se ha apagado la lucecita?» · se ríen
T_OUT16 = T_IMPACTO + 1.15                     # en la bahía ya celebran (la cámara llega siguiendo a la gorra)
TOT = round(fin(14) + 1.0, 2)          # v10: el final ya no se queda 5 s parado (el usuario: «se queda parado como 9 segundos sin que pase nada»)
T_ZOUT16 = T_OUT16 + 1.5
T_FIESTA = T_OUT16 - .3; T_CALLAN = T_CLONK + .05; T_CHIST = T_CLONK + .3   # celebran… ¡clonk! se quedan de piedra… ¡chsss!
T_CHIST = T_ALMOHADA = T_ACURRUCA = TOT + 99; T_DEDO_FIN = TOT + 99   # v16: ya no vuelve a dormirse (se despierta)   # v11: sin dedo final (no se leía)

# ================= cámara =================
# Regla (queja del 13-12): nada de vuelos rápidos. Pocos movimientos, largos, y la mira es un ZOOM sin moverse (gira primero, luego acerca).
SCP = [-0.45, 3.25, 2.2]                                   # sitio de la mira: un poco a la izquierda, para que su cabeza no asome por el borde
AGd = norm([AG[k] - SCP[k] for k in range(3)])
def lookAt(p, P): return P
SC_W = (SCP, AG, 34)   # misma dirección que la mira: el zoom no se desvía    # mira hacia la colina, abierto
SC_N = (SCP, AG, 2.4)                                                  # dentro de la mira
PLd = norm([PL[k] - [-1.2, 3.4, 1.6][k] for k in range(3)])
PR_W = ([-1.2, 3.4, 1.6], [0.3, 2.3, -0.6], 40)                               # el sargento con los prismáticos, de espaldas
PR_N = ([-1.2, 3.4, 1.6], [PL[0], PL[1] + 1.0, PL[2]], 3.0)   # v8: el centro de la chapa grande
def dz(dist, f0=3.0, d0=None):   # zoom inverso hacia la plancha: misma escala del encuadre
    P0 = PR_N[0]; d0 = math.dist(P0, PL); u = 1 - dist / d0
    P = [P0[k] + (PL[k] - P0[k]) * u for k in range(3)]; P[1] += .9 * u
    f = 2 * math.degrees(math.atan(math.tan(math.radians(f0 / 2)) * d0 / dist))
    return (P, [PL[0], PL[1] + 1.0, PL[2]], f)
C_PL = [PL[0] + .3, PL[1] + .95, PL[2] - .2]   # plancha y el francotirador sentado detrás
def orb(ang, r=7.0, h=2.2, f=34):   # órbita alrededor de la plancha (ang 0 = de frente, desde nuestro lado)
    a = math.radians(ang); return ([C_PL[0] + r * math.sin(a), C_PL[1] + h, C_PL[2] + r * math.cos(a)], C_PL, f)
BAYM = ([-4.4, 3.55, -0.3], [1.0, 1.95, 1.25], 36)
CAM_ESPERA = ([-5.4, 4.3, -0.55], [1.15, 2.55, 0.35], 50)     # v16: de lado y abierto (como BAYW): la gorra entra por arriba a la izquierda y le golpea la cabeza
# ---- v8 · el puesto del francotirador: él sentado DETRÁS de la plancha (de frente no se le ve; de lado, apuntando por el agujerito)
EN_AIM = [PL[0] - .2, PL[2] - .55]           # detrás de la chapa; de lado, el fusil que sale por el agujero le pasa por la mejilla
EN_REL = [PL[0] + .3, PL[2] - .8]            # recostado con su café (frase 7)
C_EN = [PL[0] + .1, AG[1] - .2, PL[2] - .3]  # centro del puesto (chapa + tirador)
PG = [-1.2, 4.05, 1.5]                       # desde la bahía, por encima del parapeto, mirando a la colina
def dzg(dist, P0=PG, tgt=C_EN, f0=3.6):      # se acerca por la línea de la mirada manteniendo el encuadre (zoom inverso)
    d0 = math.dist(P0, tgt); u = 1 - dist / d0
    P = [P0[k] + (tgt[k] - P0[k]) * u for k in range(3)]
    return (P, list(tgt), 2 * math.degrees(math.atan(math.tan(math.radians(f0 / 2)) * d0 / dist)))
def orbE(ang, r, h, f):                      # alrededor del puesto (0 = de frente, desde nuestro lado; 90 = por su derecha)
    a = math.radians(ang); return ([C_EN[0] + r * math.sin(a), C_EN[1] + h, C_EN[2] + r * math.cos(a)], list(C_EN), f)
M0 = [AG[0], AG[1] - .01, AG[2] + .3]; PINGP = [1.45, 2.05, 2.25]   # boca del cañón enemigo → saco junto a la cabeza del dormilón
def bala1(u): return [M0[k] + (PINGP[k] - M0[k]) * u for k in range(3)]
BDIR = norm([PINGP[k] - M0[k] for k in range(3)])
def sigue(u, back, up, side=0.0):           # cámara detrás de la bala, un poco por encima
    b = bala1(u); return [b[0] - BDIR[0] * back + side, b[1] - BDIR[1] * back + up, b[2] - BDIR[2] * back]
BAYW = ([-5.4, 4.3, -0.55], [1.15, 2.2, 0.75], 36)
CLOSE = ([-3.1, 3.05, 0.45], [0.85, 2.05, 1.7], 30)
SEG_A = [  # 0 → C1 (trinchera y colina)
    (0.0, [0.32, 3.2, 2.25], [1.47, 2.35, -0.6], 48),                             # plano medio: él a la izquierda, poste y fusil enteros a la derecha
    (1.4, [0.3, 3.18, 2.15], [1.45, 2.33, -0.6], 47),
    (2.0, [0.15, 3.25, 2.25], [1.3, 2.2, -0.45], 46),
    (3.2, [-2.0, 3.5, 0.9], [1.0, 1.95, 0.9], 40),
    (T_GIRO, [-2.0, 3.55, 0.95], [0.95, 1.95, 1.35], 39),                         # dormido en su caja
    ((T_GIRO + T_HILL) / 2, [-1.6, 3.95, 1.25], [2.0, 5.2, -4.0], 34),           # sube un poco y mira por encima del parapeto (no barre la pared de cerca)
    (T_HILL, PG, C_EN, 30),                                                        # gira a la colina: «con un francotirador…»
    (T_TELE, PG, C_EN, 3.6),                                                       # zoom a la plancha: de frente no se le ve
    (T_TELE + .2, PG, C_EN, 3.6),
    (T_ACER, *dzg(13.0)),                                                          # se acerca manteniendo el encuadre
    (T_ACER + .45, *orbE(46, 9.0, 3.0, 34)),                                       # de 60 a 85° el muro de sacos lo tapa todo: se cruza por ENCIMA
    (T_ACER + .75, *orbE(82, 6.0, 8.0, 40)),
    (T_LADO, *orbE(112, 6.8, 2.3, 36)),                                            # la rodea por fuera de los sacos: el tirador DETRÁS de la chapa, apuntando
    (T_DISP1 + .02, *orbE(118, 6.2, 2.2, 36)),
    (T_DISP1 + .3, orbE(118, 6.2, 2.2, 36)[0], bala1(.22), 44),                   # ¡pum! gira con la bala…
    (T_BALA0 + .5, sigue(.5, 3.0, 1.8, 1.4), bala1(.85), 44),                     # …y la sigue colina abajo
    (T_PING, sigue(.94, 3.2, 1.0, .3), PINGP, 42),                                 # ¡ping! en el saco junto a su cabeza
    (T_PING + .45, [-2.6, 3.9, -0.1], [0.95, 2.0, 1.4], 38),
    (max(T_SG0 + .4, T_PING + .7), [-4.6, 4.1, -0.4], [1.0, 2.05, 1.15], 36),
    (T_GOLPE + .6, [-4.8, 4.15, -0.45], [1.0, 2.1, 1.1], 36),
    (T0[2] + .2, [-4.6, 4.0, -0.3], [1.0, 2.05, 1.25], 35),
    (fin(2) + .2, CLOSE[0], CLOSE[1], CLOSE[2]),                                   # acercamiento lento a su cara (el dedo)
    (T_LEV + 1.0, [-1.7, 3.3, 1.2], [1.0, 2.05, 0.7], 42),                         # le sigue mientras anda (siempre en cuadro)
    (T_FUSIL + .15, CAM_BEH[0], CAM_BEH[1], CAM_BEH[2]),                            # le acompaña al fusil
    (T_SCOPE_IN, *CAM_M3a),                                                        # v9: la cámara se queda con ÉL (abajo) y la mira sale
    (fin(3) + .1, *CAM_M3b),                                                       # en un círculo grande arriba: se ven los dos a la vez
    (T_VUELVE - .15, CAM_BEH[0], [1.4, 2.3, -0.45], 47),
    (T_SIENTA2 - .3, [-2.0, 3.5, 0.9], [0.95, 1.95, 1.35], 40),   # mira hacia la caja: el dormilón entero en «dedo»
    (T_SIENTA2 + .8, BAYM[0], BAYM[1], BAYM[2]),                                   # le acompaña de vuelta a la caja
    (T_BURLA + .6, BAYW[0], BAYW[1], BAYW[2]),
    (T_PRIS - 1.15, [-5.5, 4.3, -0.6], [1.1, 2.2, 0.7], 36),
    (T_PRIS + .05, PR_W[0], PR_W[1], PR_W[2]),                                      # el sargento con los prismáticos
    (T_VUELO0 - .3, PR_W[0], PR_N[1], 34),
    (T_PZ1, PR_N[0], PR_N[1], PR_N[2]),                                            # zoom de prismáticos: la plancha (a él no se le ve: está detrás)
    (T_PZ1 + .15, PR_N[0], PR_N[1], PR_N[2]),
    (T_PZ1 + .45, *dz(30)),                                                         # se acerca manteniendo el encuadre
    (tw(6, "tranquilo"), *dz(11)),
    (tw(6, "detrás") + .05, *orbE(48, 8.5, 3.2, 36)),                              # sube y rodea por fuera de los sacos…
    ((tw(6, "detrás") + tw(6, "una")) / 2 + .08, *orbE(86, 6.0, 8.0, 40)),          # …pasando por encima del muro
    (tw(6, "una") + .1, *orbE(128, 6.0, 2.3, 38)),                                # …por detrás: ahí está, tan tranquilo con su café
    (fin(6), *orbE(140, 5.8, 2.4, 38)),
    (T_DISP8, *orbE(116, 6.2, 2.2, 36)),                                           # «mira y dispara»: de lado, el fusil por el agujerito
    (T_DISP8 + .15, *orbE(114, 6.2, 2.3, 36)),                                     # aguanta el fogonazo de lado
    (T_DISP8 + .42, *orbE(84, 6.0, 7.6, 40)),                                      # vuelve al frente por encima de los sacos
    (T_DISP8 + .65, *orbE(52, 7.5, 3.0, 36)),
    (tw(7, "agujerito") + .35, *orbE(38, 4.8, .9, 34)),                           # de frente: solo se ve el cañón en el agujero
    (T_ORB1, *orbE(28, 4.8, .8, 34)),                                              # nuestras balas rebotan en la chapa
    (T_PUSH9, *orbE(14, 4.6, .55, 30)),
    (C1, P_('09_agujero')[0], [AG[0], AG[1] - .1, AG[2]], 16),
]
SEG_B = [  # v10: el recibidor (con techo): entra, señala la mirilla, mira, explica, vuelve a mirar… ¡negra!, se aparta
    (C1, [-219.0, 1.9, 3.4], [-219.9, 1.55, -2.3], 50),                         # abierto: techo, lámpara, el gato…
    (tw(9, "mirilla") + .2, [-219.3, 1.8, 2.7], [-219.9, 1.5, -2.3], 46),
    (T0[10] - .1, [-219.5, 1.7, 2.2], [-219.9, 1.45, -2.3], 44),
    (tw(10, "Si", 1), [-219.6, 1.68, 1.7], [-219.85, 1.5, -2.35], 40),
    (T_NEGRA + .05, [-220.0, 2.05, 1.8], [-219.95, 1.9, -2.4], 46),              # la mirilla negra y su cara (a 3,5 m: nunca se mete en él)
    (T_NEGRA + .45, [-220.0, 2.05, 1.8], [-219.95, 1.9, -2.4], 46),
    (tw(10, "mirando"), [-219.4, 1.68, 2.0], [-219.85, 1.45, -2.0], 42),         # se aparta asustado
    (C2, [-219.3, 1.7, 2.35], [-219.85, 1.45, -1.9], 44)]
SEG_C = [  # C2 → final
    (C2, [0.36, 3.22, 2.35], [1.47, 2.33, -0.6], 48),                               # el sargento junto al fusil
    (C2 + 1.1, *CAM_S12a),                                                         # v9: baja un poco: él abajo, la mira en el círculo de arriba
    (tw(12, "sargento"), *CAM_S12b),                                               # «el sargento vigila»: se acerca a su cara
    (T_APAGA, *CAM_S12c),                                                          # …brilla… brilla… y se apaga
    (T_APAGA + .35, *CAM_S12c),
    (tw(13, "dormilón") + .2, *CAM_DOS),                                          # v9: retrocede y sube: el dormilón roncando delante,
    (T_AGARRA + .1, CAM_DOS[0], [CAM_DOS[1][0], CAM_DOS[1][1] + .05, CAM_DOS[1][2]], 49),
    (T_CARGA0 + .3, [0.1, 3.75, 2.95], [1.3, 1.9, -0.2], 50),                    # (de aquí a T_LLEGA manda cam_esp: el efecto especial)
    (T_LLEGA - .4, *CAM_ESPERA),                                                   # v16: tras él, la gorra viene desde la colina…
    (T_CLONK, CAM_ESPERA[0], [1.15, 2.4, 0.55], 44),   # …¡clonk! (se acerca un poco)
    (T_CLONK + .25, CAM_ESPERA[0], [1.1, 2.0, 0.65], 46),                          # v17: se despierta de golpe; la gorra rebota y cae al suelo (se ve)
    (T_CAPSUELO + .35, CAM_ESPERA[0], [1.0, 1.75, 0.8], 44),
    (T_YA, BAYM[0], [BAYM[1][0], BAYM[1][1] + .2, BAYM[1][2]], 35),                                                  # «¿Ya se ha apagado la lucecita?»
    (TOT, [-4.0, 3.5, -0.1], [1.0, 2.25, 1.05], 35),                                # se acerca a su cara; todos se ríen
]
def raw_path(keys, T):
    if T <= keys[0][0]: k = keys[0]; return k[1], k[2], k[3]
    if T >= keys[-1][0]: k = keys[-1]; return k[1], k[2], k[3]
    i = max(j for j in range(len(keys) - 1) if keys[j][0] <= T)
    k0, k1 = keys[i], keys[i + 1]; r = (T - k0[0]) / (k1[0] - k0[0]); u = ease(r) * .6 + r * .4
    if k0[1] == k1[1] and k0[2] == k1[2]:   # mismo sitio y misma mirada: quieta (solo cambia el zoom), sin que la curva se pase
        return k0[1], k0[2], math.exp(math.log(k0[3]) + (math.log(k1[3]) - math.log(k0[3])) * ease(r))
    km, k2 = keys[max(0, i - 1)], keys[min(len(keys) - 1, i + 2)]
    def dl(k): d = norm([k[2][j] - k[1][j] for j in range(3)]); return d
    P = cr(km[1], k0[1], k1[1], k2[1], u); D = norm(cr(dl(km), dl(k0), dl(k1), dl(k2), u))
    fov = math.exp(math.log(k0[3]) + (math.log(k1[3]) - math.log(k0[3])) * ease(r))
    return P, [P[j] + D[j] * 10 for j in range(3)], fov
FPS = 30
def build_cam():
    out = {}
    for seg, a, b in ((SEG_A, 0, C1), (SEG_B, C1, C2), (SEG_C, C2, TOT)):
        n0, n1 = int(math.ceil(a * FPS)), int(math.ceil(b * FPS))
        raw = [raw_path(seg, i / FPS) for i in range(n0, n1)]
        sig = .24 * FPS; R = int(sig * 3)
        for idx in range(len(raw)):   # filtro gaussiano: camino suave, sin tirones (no cruza los cortes)
            acc = [0] * 7; ws = 0
            for o in range(-R, R + 1):
                j = min(len(raw) - 1, max(0, idx + o)); w = math.exp(-o * o / (2 * sig * sig)); p, l, f = raw[j]
                d = norm([l[k] - p[k] for k in range(3)]); v = p + d + [math.log(f)]
                acc = [x + w * y for x, y in zip(acc, v)]; ws += w
            acc = [x / ws for x in acc]; P = acc[:3]; D = norm(acc[3:6])
            out[n0 + idx] = (P, [P[k] + D[k] * 10 for k in range(3)], math.exp(acc[6]))
    return out
CAMS = build_cam()
SHAKES = [(T_GOLPE, .05, 9), (T_DISP14 + .02, .05, 5), (T_SLOW1, .06, 7), (T_IMPACTO, .10, 6), (T_CLONK, .03, 9), (T_NUDO, .015, 12)]   # v15: golpes del efecto especial
def camera(i):
    i = max(0, min(max(CAMS), i)); p, l, fov = CAMS[i]; T = i / FPS; p = list(p)
    ce = cam_esp(T)
    if ce: k = ce[3]; p = mix(p, ce[0], k); l = mix(list(l), ce[1], k); fov = math.exp(math.log(fov) + (math.log(ce[2]) - math.log(fov)) * k)
    for t0, a, dec in SHAKES:
        if t0 <= T < t0 + .6: e = math.exp(-(T - t0) * dec); p[1] += a * e * math.sin(T * 70); p[2] += a * e * math.sin(T * 53)
    return p, l, fov

# ================= v15 · EFECTO ESPECIAL: geometría, bala, gorra y cámara =================
MUZ = [POSTE[k] + dv[k] * 1.0 for k in range(3)]          # boca del cañón
LB = math.dist(MUZ, AG)
UPV = [0, 1, 0]; SIDEV = norm([dv[2], 0, -dv[0]])           # «izquierda» de la línea de tiro (x negativas)
def bala_s(T):   # metros recorridos por la bala: cámara lenta al salir, rapidísima por el campo y frena (bullet time) al llegar al agujero
    if T < T_DISP14: return 0.0
    if T < T_SLOW1: u = (T - T_DISP14) / (T_SLOW1 - T_DISP14); return .04 + 1.16 * u ** 1.3
    u = min(1, (T - T_SLOW1) / (T_IMPACTO - T_SLOW1)); f = .82 * ease(u) + .18 * u
    return 1.2 + (LB - 1.2) * f
def bala_p(T): s_ = bala_s(T); return [MUZ[k] + dv[k] * s_ for k in range(3)]
# la gorra del tirador: sale de detrás de la plancha, sube girando, cruza el campo por encima y cae en la cabeza del dormilón
G0 = [EN_AIM[0] + .05, AG[1] + .25, EN_AIM[1] + .05]       # su cabeza (sentado detrás de la plancha, el ojo en el agujero)
HEADW = [0.855, 2.27, 1.56]                                  # cabeza del dormilón (calibrado en el render: ver CAP_DY)
CAP_H = 6.0                                                # cuánto sube por encima de la recta (≈ 12 m de altura máxima: más alto se ve el borde del mundo)
T_CAPOFF = T_CLONK                                         # la gorra 3D cae hasta la cabeza; desde el «clonk» va pegada al dibujo del dormilón
T_CAPA = T_GORRA0 + .3                                     # (solo para el sonido: el silbido empieza aquí)
CAP_G = 20.0                                               # gravedad «de dibujo» (m/s²): parábola real, sin frenazos en el aire
CAP_RAMPA = .12                                            # el avance horizontal arranca suave: primero SUBE por encima de la plancha (no la atraviesa)
def _cap_hor(u):
    a = CAP_RAMPA; f = lambda x: x - a * (1 - math.exp(-x / a)); return f(u) / f(1)
def cap_p(T, h=None):   # sale de su cabeza, sube, cruza el campo en parábola y cae en la cabeza del dormilón justo en «cabeza»
    D = T_CLONK - T_GORRA0; t = max(0, min(D, T - T_GORRA0)); g = _cap_hor(t / D)
    vy = (HEADW[1] - G0[1] + .5 * CAP_G * D * D) / D
    return [G0[0] + (HEADW[0] - G0[0]) * g, G0[1] + vy * t - .5 * CAP_G * t * t, G0[2] + (HEADW[2] - G0[2]) * g]
CAP_SUELO = [0.4, 1.3]                                     # v17: tras el golpe rebota y cae al suelo de la trinchera, delante de él (HGT = 0 ahí)
def cap_rebote(T):   # (pos 3D, giro): sube girando, cae, botecito en el suelo y se queda quieta
    u = T - T_CLONK
    if u < CAP_DR:
        k = u / CAP_DR; y = HEADW[1] + CAP_VUP * u - .5 * CAP_GR * u * u
        return [HEADW[0] + (CAP_SUELO[0] - HEADW[0]) * k, y, HEADW[2] + (CAP_SUELO[1] - HEADW[2]) * k], 12 - 560 * k
    w = u - CAP_DR; b = .12 * abs(math.sin(w * 11)) * math.exp(-w * 6)
    return [CAP_SUELO[0], CAP_Y1 + b, CAP_SUELO[1]], -8 + 14 * math.exp(-w * 5) * math.sin(w * 16)
def cap_rot(T):   # vueltas: rápidas al salir, frena y llega con 12° (la misma inclinación con la que se queda en la cabeza)
    x = max(0, min(1, (T - T_GORRA0) / (T_CLONK - T_GORRA0))); return 12 + 1500 * (1 - x) ** 1.6
def _dirmix(l0, p0, l1, p1, k):
    d0 = norm([l0[j] - p0[j] for j in range(3)]); d1 = norm([l1[j] - p1[j] for j in range(3)]); return norm(mix(d0, d1, k))
def _st(p, l, f): return (list(p), list(l), f)
def _blend(A, B, k):
    if k <= 0: return A
    if k >= 1: return B
    P = mix(A[0], B[0], k); D = _dirmix(A[1], A[0], B[1], B[0], k)
    return (P, [P[j] + D[j] * 10 for j in range(3)], math.exp(math.log(A[2]) + (math.log(B[2]) - math.log(A[2])) * k))
CAM_C0 = ([0.1, 3.75, 2.95], [1.3, 1.9, -0.2], 50)
CAM_W = [2.0, 3.6, 2.5]                                    # punto de paso de la curva (lejos de la cabeza del dormilón, en x 0,8 · z 1,84)
CAM_C1 = ([1.3, 3.05, 1.05], [1.92, 2.3, -0.55], 42)     # carga: se acerca a la cuerda tensa, el fusil y los sacos (casquillos que flotan)
CAM_GAT = ([1.6, 2.64, -0.03], TRIG, 32)                  # bajada relámpago al gatillo
def chase(T, back=1.35, up=.30, side=.22):
    b = bala_p(T); P = [b[j] - dv[j] * back + UPV[j] * up + SIDEV[j] * side for j in range(3)]
    return (P, [b[j] + dv[j] * 7 - UPV[j] * .25 for j in range(3)], 46)
def cap_follow(T):   # de lado (a su izquierda), un poco por encima y mirando hacia abajo: el campo pasa por debajo, el horizonte casi fuera
    c = cap_p(T); return ([c[0] - 4.6, c[1] + 3.6, c[2] - 1.3], [c[0], c[1] - .2, c[2] + .5], 50)
def delante(cam, P, m=.6):   # el punto está delante de la cámara (si no, al proyectarlo sale al revés)
    p, l, f = cam; d = norm([l[j] - p[j] for j in range(3)]); return sum((P[j] - p[j]) * d[j] for j in range(3)) > m
CAM_LADO = ([MUZ[j] + SIDEV[j] * 1.3 + UPV[j] * .28 - dv[j] * .35 for j in range(3)], [MUZ[j] + dv[j] * .55 for j in range(3)], 44)
PR16 = [AG[j] - dv[j] * 5.8 + UPV[j] * 1.1 + SIDEV[j] * .5 for j in range(3)]   # tras el impacto: retrocede y se ve la plancha entera
def cam_esp(T):
    """cámara del efecto especial (de T_CARGA0 a T_LLEGA): (p, l, fov, peso sobre la normal)"""
    if not (T_CARGA0 - .05 <= T < T_LLEGA): return None
    k = ss(T_CARGA0 - .05, T_CARGA0 + .35, T) * (1 - ss(T_LLEGA - .35, T_LLEGA - .05, T))
    S = _st(*CAM_C0)
    e0 = ease(max(0, min(1, (T - T_CARGA0) / (T_TIRA14 - T_CARGA0))))                               # carga: se acerca despacio, por la DERECHA del dormilón (no pasa por encima de él)
    if e0 > 0:
        Pb = [(1 - e0) ** 2 * CAM_C0[0][j] + 2 * e0 * (1 - e0) * CAM_W[j] + e0 * e0 * CAM_C1[0][j] for j in range(3)]
        S = _blend(S, _st(*CAM_C1), e0); S = (Pb, [Pb[j] + (S[1][j] - S[0][j]) for j in range(3)], S[2])
    r = max(0, min(1, (T - T_TIRA14) / (T_DISP14 - .05 - T_TIRA14))); S = _blend(S, _st(*CAM_GAT), r * r * (3 - 2 * r) * .4 + r ** 3 * .6)   # ¡zas! al gatillo
    r2 = max(0, min(1, (T - T_DISP14 + .04) / (T_SLOW1 - .12 - T_DISP14 + .04))); S = _blend(S, CAM_LADO, ease(r2))   # cámara lenta: el fogonazo de perfil, por la izquierda
    if 0 < r2 < 1: S = ([S[0][0], S[0][1] + .3 * math.sin(math.pi * r2), S[0][2]], [S[1][0], S[1][1] + .3 * math.sin(math.pi * r2), S[1][2]], S[2])   # pasa por ENCIMA de los sacos (no los roza)
    S = _blend(S, chase(T_SLOW1), ss(T_SLOW1 - .14, T_SLOW1, T))                                    # se pone detrás de la bala cuando sale
    S = _blend(S, chase(T), ss(T_SLOW1 - .02, T_SLOW1 + .02, T))                                   # sigue a la bala
    if T >= T_IMPACTO - .02:   # impacto: retrocede de golpe y se ve la plancha; luego sigue a la gorra de lado
        e = 1 - math.exp(-max(0, T - T_IMPACTO) * 9)
        S = _blend(S, (PR16, [AG[0], AG[1] + .6, AG[2]], 44), e)
        if T >= T_IMPACTO + .12:   # v17 (vuelo rápido): sigue a la gorra en cuanto sale · se pone a su izquierda, por encima: la gorra cruza la pantalla y debajo pasa el campo (nunca por detrás de la plancha)
            S = _blend(S, cap_follow(T), ss(T_IMPACTO + .12, T_IMPACTO + .6, T))
        if T >= max(T_LLEGA - 1.1, T_IMPACTO + .62):   # v16: sigue pegada a la gorra y se va colocando de lado (a la izquierda del dormilón): llega con ella a su cabeza, sin latigazo
            kb = ss(max(T_LLEGA - 1.1, T_IMPACTO + .62), T_LLEGA - .05, T); c = cap_p(T)
            o = mix([-4.6, 3.6, -1.3], [CAM_ESPERA[0][j] - HEADW[j] for j in range(3)], kb)
            ol = mix([0, -.2, .5], [CAM_ESPERA[1][j] - HEADW[j] for j in range(3)], kb ** 5)   # sigue mirando hacia abajo (no se ve el borde del mundo) hasta el final
            ol[1] -= 1.9 * math.sin(math.pi * kb ** 1.3)   # a mitad del viaje mira aún más abajo: el borde del mundo no entra
            S = ([c[j] + o[j] for j in range(3)], [c[j] + ol[j] for j in range(3)], math.exp(math.log(S[2]) + (math.log(CAM_ESPERA[2]) - math.log(S[2])) * kb))
    p, l, f = S
    tr = .006 * ss(T_CARGA0, T_TIRA14, T) * (T < T_DISP14)                                         # tiembla con la tensión
    p = [p[0] + tr * math.sin(T * 61), p[1] + tr * math.sin(T * 47 + 1), p[2] + tr * math.sin(T * 53 + 2)]
    return (p, l, f, k)

# ================= personajes =================
H = {'dm': 1.92, 'dmT': 1.92, 'dmP': 1.92, 'sg': 1.88, 'pc': 1.80, 'fg': 1.86, 'gr': 1.86, 'tl': 1.80, 'vd': 1.82, 'en': 1.84}
def k_dm():
    K = [(0, dict(who="dm", foot=DM_ATA, face="k_esfuerzo", pose=REACH, lean=2, head=[0, -6, 6], look=[12, -8], zBias=.6, fija=1)),
         (T_ANT, dict(who="dm", foot=DM_ATA, face="k_esfuerzo", pose=ANT, lean=7, head=[0, -6, 6], look=[12, -8], zBias=.6, fija=1, bl=.22)),
         (T_NUDO, dict(who="dm", foot=DM_ATA, face="k_esfuerzo", pose=TIRA2, lean=-6, head=[0, -14, -8], look=[12, -8], zBias=.6, fija=1, bl=.09)),
         (T_NUDO + .3, dict(who="dm", foot=DM_ATA, face="k_contento", pose=TIRA2, lean=-6, head=[0, -8, -4], look=[8, -4], zBias=.6, bl=.25)),
         (1.8, dict(who="dm", foot=DM_ATA, face="k_contento", pose=MANOS, lean=-3, look=[-6, 4], zBias=.6, bl=.2)),
         (2.0, dict(who="dm", foot=DM_ATA, face="k_sorpresa", pose=BOSTEZO, lean=-10, head=[0, -14, -6], blink=1, zBias=.6, bl=.25)),
         (T_BAJA, dict(who="dm", face="k_contento", lean=4, look=[-4, 6], blink=1, ruta=[[0.82, -0.5], [1.0, 0.25], [1.0, 1.2], DMBOX], t1=T_SIENTA - .05)),
         (T_SIENTA, dict(who="dm", foot=DMBOX, face="k_contento", legIK=SIENTA, lean=-8, head=[0, -12, -8], zBias=.5, pose=DORMIDO, blink=1, bl=.3)),
         (T_GORRO, dict(who="dm", foot=DMBOX, face="k_contento", legIK=SIENTA, lean=-6, head=[0, -12, -8], zBias=.5, pose=GORRO, blink=1, bl=.22)),
         (T_GORRO + .2, dict(who="dmT", foot=DMBOX, face="k_contento", legIK=SIENTA, lean=-6, head=[0, -12, -8], zBias=.5, pose=GORRO, bl=.0)),
         (T_GORRO + .5, dict(who="dmT", foot=DMBOX, face="k_contento", legIK=SIENTA, lean=-8, head=[0, -12, -8], zBias=.5, pose=DORMIDO, bl=.35)),
         # frase 3: sin abrir los ojos levanta un dedo y habla
         (T_DEDO, dict(who="dmT", foot=DMBOX, face="k_chulo", legIK=SIENTA, lean=-6, head=[0, -10, -6], zBias=.5, pose=DEDO, habla=1, bl=.3)),
         (fin(2) + .1, dict(who="dmT", foot=DMBOX, face="k_contento", legIK=SIENTA, lean=-8, head=[0, -12, -8], zBias=.5, pose=DORMIDO, bl=.35)),
         # frase 4: se levanta (se sube el gorro), va al fusil y lo ajusta
         (T_LEV, dict(who="dm", foot=DMBOX, face="k_chulo", legIK=DE_PIE, lean=4, look=[-6, -4], zBias=.5, pose=QUIETO, bl=.4)),
         (T_LEV + .4, dict(who="dm", face="k_chulo", lean=4, look=[6, -6], ruta=[DMBOX, [1.0, 1.2], [1.0, 0.25], DM_ATA], t1=T_FUSIL)),
         (T_FUSIL, dict(who="dm", foot=DM_ATA, face="k_chulo", pose=AJUSTA, lean=4, head=[0, -6, 6], look=[12, -10], zBias=.6, fija=1, bl=.3)),
         (T_FUSIL + .55, dict(who="dm", foot=DM_ATA, face="k_esfuerzo", pose=P2([460, -385], [395, -325], 1, 1), lean=7, head=[0, -10, 9], look=[14, -12], zBias=.6, fija=1, bl=.25)),   # v18: se inclina hacia la mira (no se queda quieto)
         (SALTOS[1] - .1, dict(who="dm", foot=DM_ATA, face="k_esfuerzo", pose=AJUSTA, lean=6, head=[0, -8, 8], look=[14, -10], zBias=.6, fija=1, bl=.25)),   # concentrado
         (SALTOS[4] - .05, dict(who="dm", foot=DM_ATA, face="k_chulo", pose=AJUSTA, lean=3, head=[0, -4, 6], look=[14, -12], zBias=.6, fija=1, bl=.25)),     # «un solo punto»: ahí
         (T_SCOPE_OUT + .4, dict(who="dm", foot=DM_ATA, face="k_contento", pose=AJUSTA, lean=2, head=[0, -4, 4], look=[12, -10], zBias=.6, fija=1, bl=.3)),
         # frase 5: ata la cuerda al gatillo
         (T_GAT, dict(who="dm", foot=DM_ATA, face="k_esfuerzo", pose=REACH, lean=4, head=[0, -8, 4], look=[14, -2], zBias=.6, fija=1, bl=.3)),
         (T_VUELVE, dict(who="dm", face="k_chulo", lean=2, look=[-4, 4], ruta=[[0.82, -0.5], [1.0, 0.25], [1.0, 1.2], DMBOX], t1=T_SIENTA2 - .05, pose=DCUERDA)),
         (T_SIENTA2, dict(who="dm", foot=DMBOX, face="k_contento", legIK=SIENTA, lean=-8, head=[0, -12, -8], zBias=.5, pose=DCUERDA, bl=.3)),
         (T_SIENTA2 + .35, dict(who="dmT", foot=DMBOX, face="k_contento", legIK=SIENTA, lean=-8, head=[0, -12, -8], zBias=.5, pose=DCUERDA, bl=.25)),
         # frase 14: ni se entera; al final se acurruca
         (T_DESP, dict(who="dm", foot=DMBOX, face="k_sorpresa", legIK=SIENTA, lean=-14, head=[0, -20, -12], look=[-8, -12], zBias=.5, pose=UP, bl=.05)),   # v16: ¡se despierta de golpe!
         (T_YA - .1, dict(who="dm", foot=DMBOX, face="k_sorpresa", legIK=SIENTA, lean=-4, head=[0, -6, 8], look=[-12, -4], zBias=.5, pose=DEDO, habla=1, bl=.25)),   # «¿Ya se ha apagado la lucecita?» (el dedo de la frase 3)
         (T_RIEN + .1, dict(who="dm", foot=DMBOX, face="k_sorpresa", legIK=SIENTA, lean=-2, head=[0, -2, 10], look=[-14, 2], zBias=.5, pose=DEDO, bl=.3)),
         (T_DEDO_FIN, dict(who="dmT", foot=DMBOX, face="k_chulo", legIK=SIENTA, lean=-10, head=[0, -14, -10], zBias=.5, pose=ABRAZA_DEDO, bl=.25))]   # sin abrir los ojos: el dedo
    return K
K_DM = k_dm()
def dormilon(T):
    if C1 <= T < C2: return None
    c = act(K_DM, T, H['dm'])
    if c is None: return None
    # vueltas de cuerda (frase 1): círculo del brazo con aceleración en cada vuelta (no robótico)
    if T_ATA0 <= T < T_ANT:
        u = (T - T_ATA0) / VUELTA; a = 2 * math.pi * (u - .12 * math.sin(2 * math.pi * u))
        c["pose"] = P2([430 + 55 * math.cos(a), -380 + 55 * math.sin(a)], [330 + 30 * math.cos(a + 1), -400 + 30 * math.sin(a + 1)], fr=1)
        c["lean"] = 2 + 3 * math.sin(a); c["head"] = [0, -6 + 2 * math.sin(a), 6]
    # ajusta el fusil milímetro a milímetro (frase 4): pequeños empujones con las dos manos
    if T_FUSIL + .2 <= T < T_SCOPE_OUT + .4:
        nud = sum(math.exp(-((T - s) / .08) ** 2) for s in SALTOS)
        c["pose"] = P2([420 + 30 * nud, -360 - 10 * nud], [360 + 30 * nud, -300], 1, 1); c["lean"] = 4 + 3 * nud
    # ata al gatillo (frase 5): vueltas pequeñas y un tirón
    if T_GAT + .3 <= T < T_VUELVE - .15:
        a = (T - T_GAT) * 2 * math.pi / .3; c["pose"] = P2([400 + 35 * math.cos(a), -330 + 35 * math.sin(a)], [340, -330], fr=1)
    # se enrolla la cuerda en el dedo (frase 5)
    # sube la mano delante del pecho (que se vea el dedo), da vueltas y la baja despacio a la rodilla
    if T_SIENTA2 - .05 <= T < T_SIENTA2 + .9:
        k = ss(T_SIENTA2 - .05, T_SIENTA2 + .3, T) * (1 - ss(T_SIENTA2 + .55, T_SIENTA2 + .9, T))
        a = (T - T_SIENTA2) * 2 * math.pi / .4; r = 34 * k
        cx, cy = 260 - 30 * k, 120 - 270 * k
        c["pose"] = P2([-60, 470], [cx + r * math.cos(a), cy + r * math.sin(a)], fr=1); c["fija"] = 1
    if T >= T_SIENTA + .5 and c.get("who") == "dmT":   # duerme: respira hondo
        c["head"] = [c["head"][0], c["head"][1] + 4 * math.sin(T * 2.0), c["head"][2]]; c["calma"] = .5
    sac = []
    if T >= T_PING: sac.append((T_PING, .15))
    if T >= T_GOLPE: sac.append((T_GOLPE, .8))
    if T >= T_DISP14: sac.append((T_DISP14, .3))
    if T >= T_CLONK: sac.append((T_CLONK, .45))
    if T >= T_DESP: sac.append((T_DESP, 1.0))
    c["sacudes"] = sac
    if T_DESP <= T < T_DESP + .55: c["air"] = round(.3 * math.sin(math.pi * (T - T_DESP) / .55), 3)   # v16: ¡bote! se despierta de golpe
    g2 = gorra_cabeza(T)
    if g2: c["hat2"] = g2
    return c

def k_sg():
    # v13 (el usuario: «el general aparece de repente atravesando una pared»): antes nacía a T_SG0 en [4.6,1.3], en mitad del plano y pegado
    # al muro del fondo de la bahía. Ahora sale 0.9 s antes desde la trinchera principal (fuera de plano, x≈7) y entra andando por el borde.
    return [(T_SG0 - .9, dict(who="sg", face="k_rabia", lean=8, look=[-12, 8], head=[0, 10, 4], pose=PUNOS, sgn=-1, ruta=[[7.0, 0.1], [5.6, 0.75], [4.6, 1.3], [2.6, 0.6], [1.35, 0.25]], t1=T_SG1)),
            (T_PREP, dict(who="sg", foot=[1.35, 0.25], face="k_rabia", pose=PUNOS, lean=-8, head=[0, -10, -6], look=[12, 10], legIK=PATADA_PREP, bl=.3)),
            (T_GOLPE, dict(who="sg", foot=[1.25, 0.45], face="k_rabia", pose=SENALA_ABAJO, lean=10, head=[0, 16, 8], look=[12, 12], legIK=PATADA, bl=.07)),
            (T_GOLPE + .4, dict(who="sg", foot=[1.3, 0.15], face="k_rabia", pose=GRITA, lean=12, head=[0, 18, 8], look=[14, 12], legIK=DE_PIE, bl=.35)),
            (tw(1, "y") - .05, dict(who="sg", foot=[1.3, 0.15], face="k_rabia", pose=SENALA_ABAJO, lean=14, head=[0, 18, 8], look=[14, 12], bl=.25)),
            (tw(1, "siesta") + .1, dict(who="sg", foot=[1.3, 0.15], face="k_rabia", pose=GRITA, lean=10, head=[0, 16, 6], look=[14, 12], bl=.3)),
            # frase 3: se queda de piedra
            (T_DEDO + .1, dict(who="sg", foot=[1.3, 0.15], face="k_sorpresa", pose=QUIETO, lean=-12, head=[0, -18, -10], look=[12, 12], bl=.25)),
            (fin(2) - .9, dict(who="sg", foot=[1.3, 0.15], face="k_sorpresa", pose=QUIETO, lean=-6, head=[0, -8, -6], look=[-14, 2], bl=.4)),
            # frase 4: se va al fondo negando con la cabeza
            (fin(2) - .4, dict(who="sg", face="k_rabia", lean=4, look=[-10, 4], sgn=-1, ruta=[[1.3, 0.15], [3.0, 1.2], [5.2, 1.6]], t1=T_LEV + 1.0)),
            (T_LEV + 1.0, dict(who="sg", foot=[5.2, 1.6], face="k_chulo", pose=QUIETO, lean=0, look=[-14, 4], bl=.3)),
            # frase 6-7: sube al escalón con los prismáticos
            (T_SG_PRIS0, dict(who="sg", face="k_chulo", lean=2, look=[-8, -6], sgn=-1, ruta=[[5.2, 1.6], [3.4, 1.1], [1.6, -0.1], [0.3, -0.6]], t1=T_PRIS - .7)),
            (T_PRIS - .3, dict(who="sg", foot=[0.3, -0.6], face="k_chulo", pose=PRIS, lean=-4, look=[0, -14], bl=.4)),
            (C1 - 1.5, dict(who="sg", foot=[0.3, -0.6], face="k_chulo", pose=QUIETO, lean=0, look=[0, -14], bl=.4)),
            # frase 12-13: vigila por la mira junto al fusil
            (C2, dict(who="sg", foot=SG_RIFLE, face="k_sorpresa", pose=AJUSTA, lean=6, head=[0, -8, 6], look=[12, -10], zBias=.6, fija=1)),
            (C2 + 1.3, dict(who="sg", foot=SG_RIFLE, face="k_chulo", pose=AJUSTA, lean=4, head=[0, -6, 6], look=[14, -12], zBias=.6, fija=1, bl=.3)),
            (tw(11, "lucecita") - .1, dict(who="sg", foot=SG_RIFLE, face="k_contento", pose=AJUSTA, lean=2, head=[0, -4, 4], look=[14, -12], zBias=.6, fija=1, bl=.25)),
            (tw(12, "vigila"), dict(who="sg", foot=SG_RIFLE, face="k_esfuerzo", pose=AJUSTA, lean=8, head=[0, -10, 8], look=[14, -12], zBias=.6, fija=1, bl=.3)),
            (tw(12, "brilla") - .05, dict(who="sg", foot=SG_RIFLE, face="k_chulo", pose=AJUSTA, lean=5, head=[0, -6, 6], look=[14, -12], zBias=.6, fija=1, bl=.2)),
            (tw(12, "brilla", 1) - .05, dict(who="sg", foot=SG_RIFLE, face="k_esfuerzo", pose=AJUSTA, lean=9, head=[0, -12, 8], look=[14, -12], zBias=.6, fija=1, bl=.2)),
            (T_APAGA, dict(who="sg", foot=SG_RIFLE, face="k_sorpresa", pose=AJUSTA, lean=-10, head=[0, -16, -8], look=[12, -10], zBias=.6, fija=1, bl=.1)),   # ¡se apaga!: respingo
            # frase 14: mira al dormilón… no le despierta: va él a la cuerda
            (T_MIRA_DM, dict(who="sg", foot=SG_RIFLE, face="k_chulo", pose=QUIETO, lean=-4, look=[-14, 6], zBias=.6, bl=.35)),
            (T_SG_VA0, dict(who="sg", face="k_chulo", lean=4, look=[-6, 6], sgn=-1, ruta=[SG_RIFLE, [1.05, 0.2], [0.75, 0.2]], t1=T_SG_VA1)),
            (T_AGARRA, dict(who="sg", foot=[0.75, 0.2], face="k_rabia", pose=TIRA_PREP, legIK=AGACHA, lean=10, head=[0, 12, 6], look=[12, 10], bl=.25)),
            (T_TIRA14, dict(who="sg", foot=[0.75, 0.2], face="k_esfuerzo", pose=TIRA, legIK=AGACHA, lean=-16, head=[0, -18, -8], look=[12, -8], bl=.1)),
            (T_DISP14 + .06, dict(who="sg", foot=[0.75, 0.2], face="k_sorpresa", pose=CUBRE, legIK=AGACHA, lean=8, head=[0, 10, 6], look=[-10, -10], bl=.3)),
            (T_OUT16 - .2, dict(who="sg", foot=[0.4, 0.35], face="k_contento", pose=dict(ALMOHADA, R=dict(ALMOHADA["R"], ps=1.4)), lean=6, head=[0, 10, 6], look=[12, 12], legIK=DE_PIE, bl=.4)),
            (T_CLONK + .02, dict(who="sg", foot=[0.4, 0.35], face="k_sorpresa", pose=dict(ALMOHADA, R=dict(ALMOHADA["R"], ps=1.4)), lean=-10, head=[0, -14, -8], look=[14, 6], legIK=DE_PIE, bl=.1)),
            (T_DESP + .05, dict(who="sg", foot=[0.4, 0.35], face="k_sorpresa", pose=dict(ALMOHADA, R=dict(ALMOHADA["R"], ps=1.4)), lean=-14, head=[0, -18, -10], look=[14, 4], legIK=DE_PIE, bl=.08)),   # v16: ¡se ha despertado!
            (T_RIEN, dict(who="sg", foot=[0.4, 0.35], face="k_contento", pose=dict(ALMOHADA, R=dict(ALMOHADA["R"], ps=1.4)), lean=8, head=[0, 14, 8], look=[14, 8], legIK=DE_PIE, risa=1, bl=.2))]   # se parte de risa
K_SG = k_sg()
def sargento(T):
    if C1 <= T < C2: return None
    c = act(K_SG, T, H['sg'])
    if c is None: return None
    if tw(1, "Nos") - .05 <= T < tw(1, "siesta", fin=True): c["habla"] = 1; c["lean"] = c.get("lean", 0) + 2 * math.sin(T * 6)
    if T_IN13 - .5 <= T < T_APAGA: c["calma"] = .3
    if T_APAGA <= T < T_MIRA_DM + .5: c["sacudes"] = [(T_APAGA, .6)]
    if C2 + .3 <= T < T_APAGA - .1 and c.get("pose") == AJUSTA:   # v15 (comprobador: «sg quieto 1,7 s»): mientras vigila, retoca la puntería a toquecitos
        nud = sum(math.exp(-((T - t_) / .09) ** 2) for t_ in [C2 + .5 + .72 * k for k in range(12)])
        c["pose"] = P2([420 + 34 * nud, -360 - 12 * nud], [360 + 26 * nud, -300 + 8 * nud], 1, 1); c["lean"] = c.get("lean", 0) + 3 * nud
    if C2 <= T < T_CB14: c["noCast"] = True   # v9: con el sol bajo y la cámara a su lado, su sombra salía como un fantasma gris en el cielo
    if C2 <= T < T_IN15: c["zBias"] = 1.0   # v10: con la cámara alta, la cuerda 3D del gatillo (detrás de él) le tapaba el cuerpo
    return c

def extras(T):
    if C1 <= T < C2: return []
    out = []
    # telefonista con su taza (se agacha al oír la bala); en la burla se ríe
    tlk = [(0, dict(who="tl", foot=[4.55, 0.45], face="k_contento", pose=TAZA, look=[-10, 0], lean=-4)),
           (T_PING + .15, dict(who="tl", foot=[4.55, 0.45], face="k_sorpresa", pose=CUBRE, legIK=AGACHA, lean=10, look=[-12, -6], calma=.45, bl=.3)),
           (T0[3], dict(who="tl", foot=[4.55, 0.45], face="k_contento", pose=TAZA, look=[-10, 0], lean=-4, bl=.5)),
           (T_BURLA - 1.0, dict(who="tl", face="k_contento", look=[-10, 4], sgn=-1, ruta=[[4.55, 0.45], [3.6, 0.95], [2.7, 1.25]], t1=T_BURLA - .05)),   # v19: antes se deslizaba 2 m sin andar
           (T_BURLA, dict(who="tl", foot=[2.7, 1.25], face="k_contento", pose=RISA, lean=10, head=[0, 18, 8], look=[-12, 8], risa=1, bl=.3))]
    c = act(tlk, T, H['tl'])
    if T >= T_BURLA: c["risa"] = 1
    if T >= T0[6] - .5: c = dict(c, foot=[4.55, 0.45], pose=TAZA, face="k_contento", risa=0)
    if T >= T_OUT16 - .4:   # v10: ¡le han dado! celebran… el sargento les manda callar
        c = act([(T_OUT16 - .4, dict(who="tl", foot=[2.6, -0.35], face="k_contento", pose=UP, lean=10, head=[0, 16, 8], look=[-12, 8], risa=1)),
                  (T_CALLAN, dict(who="tl", foot=[2.6, -0.35], face="k_sorpresa", pose=CUBRE, lean=-8, head=[0, -12, -6], look=[-12, 4], bl=.15)),
                  (T_RIEN, dict(who="tl", foot=[2.6, -0.35], face="k_contento", pose=RISA, lean=10, head=[0, 16, 8], look=[-12, 8], risa=1, bl=.2))], T, H['tl'])
        if T < T_CALLAN: c["air"] = .12 * abs(math.sin((T - T_FIESTA) * 7.5)) ; c["risa"] = int(T < T_CALLAN)
    out.append(c)
    dig = math.sin(T * 3.2)
    if T < T_OUT16 - .4: out.append(dict(who="vd", foot=[3.55, 1.65], face="k_esfuerzo", pose=PALA(dig), lean=8 + 4 * dig, look=[-8, 6], fija=1))
    else:
        c = act([(T_OUT16 - .4, dict(who="vd", foot=[3.4, 1.0], face="k_contento", pose=VUELA, lean=-8, head=[0, -14, -6], look=[-12, 8], risa=1)),
                 (T_CALLAN + .1, dict(who="vd", foot=[3.4, 1.0], face="k_sorpresa", pose=QUIETO, lean=6, head=[0, 10, 6], look=[-12, 2], bl=.2)),
                 (T_RIEN + .1, dict(who="vd", foot=[3.4, 1.0], face="k_contento", pose=VUELA, lean=-8, head=[0, -14, -6], look=[-12, 8], risa=1, bl=.2))], T, H['vd'])
        if T < T_CALLAN + .1: c["air"] = .1 * abs(math.sin((T - T_FIESTA) * 6.5 + 1))
        out.append(c)
    # frase 5: el flaco pasa leyendo… se engancha en la cuerda: a la pata coja; el fusil ni se mueve
    if T_FG0 - 1.1 <= T < T0[6] - .3:   # v15 (comprobador: «fg aparece de golpe»): entra andando desde la trinchera de la derecha, fuera de cuadro
        fgk = [(T_FG0 - 1.1, dict(who="fg", face="k_contento", pose=TAZA, lean=4, look=[0, -6], sgn=-1, ruta=[[6.4, 0.0], [4.6, 0.1], [3.6, 0.15], [2.3, 0.4], [1.3, 0.55]], t1=T_TROP)),   # viene por el fondo: no tapa al dormilón
               (T_TROP, dict(who="fg", foot=[1.3, 0.55], face="k_sorpresa", pose=EQUILIBRIO, legIK=TROPIEZO, lean=-12, head=[0, -16, 4], look=[0, 14], bl=.12)),
               (T_TROP + .6, dict(who="fg", foot=[1.3, 0.55], face="k_contento", pose=QUIETO, legIK=DE_PIE, lean=0, look=[12, 8], bl=.4)),
               (T_BURLA + .5, dict(who="fg", foot=[1.9, 0.0], face="k_contento", pose=RODILLAS, legIK=RODILLA_L, lean=9, head=[0, 14, 8], look=[12, 10], risa=1, bl=.5))]
        c = act(fgk, T, H['fg']); c["risa"] = int(T >= T_BURLA)
        if T_TROP <= T < T_TROP + .6: c["air"] = .0
        out.append(c)
    # frase 6: el pecoso con la almohada, el grandullón con la manta
    if T_BURLA - .6 <= T < T0[6] - .3:
        pck = [(T_BURLA - .6, dict(who="pc", face="k_contento", pose=ALMOHADA, lean=6, look=[12, 10], ruta=[[-1.5, 0.3], [0.2, 0.35]], t1=T_BURLA + .3)),
               (T_BURLA + .3, dict(who="pc", foot=[0.2, 0.35], face="k_contento", pose=ALMOHADA, lean=8, head=[0, 18, 8], look=[12, 12], habla=0, bl=.3))]
        c = act(pck, T, H['pc'])
        if tw(5, "Dormilón", 0) - .05 <= T < fin(5): c["habla"] = 1
        out.append(c)
        out.append(dict(who="gr", foot=[2.8, -0.6], face="k_contento", pose=MANTA, lean=-8, head=[0, -16, -8], look=[-12, 12], risa=int(T > fin(5) - .4)))
    return out

APUNTA = P2([300, -330], [-120, -300], 1, 1)        # las dos manos hacia el fusil (de lado: hacia la chapa)
LEG_EN = {"hip": [0, 600], "L": [-150, 0], "R": [150, 0], "kneeOut": .9}     # sentado bajo: la gorra queda por debajo del canto de la chapa
def en_aim(T, t_disp):   # el tirador apuntando por el agujerito (mira a la chapa); al disparar, culatazo y sonrisa
    c = dict(who="en", foot=EN_AIM, face="k_chulo", pose=APUNTA, legIK=LEG_EN, lean=-5, head=[0, -8, -6], look=[-16, 2], zBias=.05, fija=1)
    if T >= t_disp: c["sacudes"] = [(t_disp, .7)]
    if T >= t_disp + .3: c.update(face="k_contento", head=[0, -2, -10])
    return c
def enemigo(T):
    if T_TELE - .4 <= T < T_PING + .3: return [en_aim(T, T_DISP1)]      # frase 1: se le presenta apuntando
    if not (T_VUELO0 + .5 <= T < C1): return []
    k = [(T_VUELO0 + .5, dict(who="en", foot=EN_REL, face="k_chulo", pose=TAZA, legIK=LEG_EN, lean=-10, head=[0, -12, -8], look=[-12, 0], zBias=.05)),
         (tw(6, "tranquilo"), dict(who="en", foot=EN_REL, face="k_contento", pose=RELAJA, legIK=LEG_EN, lean=-12, head=[0, -14, -10], look=[-12, 4], zBias=.05, bl=.4)),
         (T_SALUDA, dict(who="en", foot=EN_REL, face="k_contento", pose=SALUDA, legIK=LEG_EN, lean=4, head=[0, 12, 8], look=[-14, -4], zBias=.05, bl=.35)),
         (T0[7] - .1, dict(who="en", foot=EN_AIM, face="k_chulo", pose=APUNTA, legIK=LEG_EN, lean=-5, head=[0, -8, -6], look=[-16, 2], zBias=.05, fija=1, bl=.5))]
    c = act(k, T, H['en'])
    if T >= T0[7] - .1 + .5: c = en_aim(T, T_DISP8)
    rb = [s_ for s_ in CHISPAS if T >= s_]                                # cada bala nuestra que rebota: respingo y se ríe
    if rb and T < T_PUSH9: c["sacudes"] = c.get("sacudes", []) + [(x, .35) for x in rb]
    return [c]
SENALA_UP = P2([-10, 470], [430, -430], fr=1)
def casa(T):   # v10: nunca quieto (el usuario: «el personaje está quieto como 5 segundos»)
    if not (C1 <= T < C2): return []
    PU = [-220.05, -2.0]      # junto a la puerta: al inclinarse, su cabeza queda sobre la mirilla
    k = [(C1, dict(who="dmP", face="k_contento", lean=4, look=[-8, 4], pose=TAZA, ruta=[[-218.3, -1.4], [-219.2, -1.75], PU], t1=tw(9, "mirilla") - .05)),   # entra en zapatillas con su taza
         (tw(9, "mirilla"), dict(who="dmP", foot=PU, face="k_chulo", pose=SENALA_UP, lean=-4, head=[0, -6, 6], look=[14, -8], bl=.25)),     # «la mirilla»: la señala
         (tw(9, "puerta") - .1, dict(who="dmP", foot=PU, face="k_chulo", pose=TAZA, lean=14, head=[0, 16, 8], look=[16, -4], legIK=AGACHA, bl=.3)),       # pega el ojo
         (T0[10] - .05, dict(who="dmP", foot=PU, face="k_contento", pose=DEDO, lean=-6, head=[0, -8, -6], look=[0, 0], legIK=DE_PIE, bl=.3)),           # «si ves luz»: a cámara, el dedo
         (tw(10, "no"), dict(who="dmP", foot=PU, face="k_chulo", pose=MANOS, lean=4, head=[0, 10, 10], look=[-4, 2], legIK=DE_PIE, bl=.25)),            # «no hay nadie»: se encoge de hombros
         (tw(10, "Si", 1) - .1, dict(who="dmP", foot=PU, face="k_chulo", pose=TAZA, lean=14, head=[0, 16, 8], look=[16, -4], legIK=AGACHA, bl=.3)),     # vuelve a mirar…
         (T_NEGRA, dict(who="dmP", foot=[-219.95, -1.8], face="k_sorpresa", pose=UP, lean=-10, head=[0, -14, -8], look=[14, -4], legIK=DE_PIE, bl=.12)),   # ¡negra!: salta atrás
         (tw(10, "alguien"), dict(who="dmP", face="k_sorpresa", pose=CUBRE, lean=-8, look=[14, -6], ruta=[[-219.95, -1.8], [-219.7, -1.4], [-219.45, -1.1]], t1=tw(10, "mirando") + .1)),   # retrocede tapándose la boca
         (tw(10, "mirando") + .1, dict(who="dmP", foot=[-219.45, -1.1], face="k_sorpresa", pose=CUBRE, lean=-4, head=[0, -6, -4], look=[-6, 2], bl=.3))]
    c = act(k, T, H['dmP'])
    if T >= T_NEGRA: c["sacudes"] = [(T_NEGRA, .9)] + ([(tw(10, "mirando") + .2, .35)] if T >= tw(10, "mirando") + .2 else [])
    return [c]

# ================= efectos =================
def visible(cam, P, lim=.55):
    p, l, fov = cam; fwd = [l[k] - p[k] for k in range(3)]; to = [P[k] - p[k] for k in range(3)]
    n = math.sqrt(sum(v * v for v in to)) * math.sqrt(sum(v * v for v in fwd)) or 1
    return sum(a * b for a, b in zip(fwd, to)) / n > lim
ROPE = "#d9bc82"
def tapado(T, cam, P):
    """v10: ¿hay un personaje delante de P (en pantalla y más cerca)? La cuerda 2D se pinta encima de todo: si alguien
    está delante del poste, no se pinta (el usuario vio el cordón atravesándole la gorra al sargento)."""
    from encuadre86 import proyecta
    p, l, fov = cam; q = proyecta(p, l, fov, P)
    if not q: return False
    for c in [x for x in (dormilon(T), sargento(T)) if x]:
        f = c.get("foot")
        if not f or len(f) != 2 or math.dist([p[0], p[2]], f) > math.dist([p[0], p[2]], [P[0], P[2]]) - .15: continue
        gy = .5 if f[1] < 0 else .15      # en el escalón de tiro (junto al parapeto) o en las tablas
        b = proyecta(p, l, fov, (f[0], gy, f[1])); t = proyecta(p, l, fov, (f[0], gy + H.get(c["who"], 1.9) * 1.45, f[1]))   # (la cabeza dibujada es grande)
        if not b or not t: continue
        hgt = b[1] - t[1]; cx = (b[0] + t[0]) / 2
        if t[1] - 20 <= q[1] <= b[1] and abs(q[0] - cx) <= hgt * .3: return True
    return False
def cuerda_poste(T, cam):
    p, l, fov = cam
    if fov < 12 or not visible(cam, POSTE) or C1 <= T < C2: return []
    if C2 <= T < T_CB14 and tapado(T, cam, [POSTE[0], 2.6, POSTE[2]]): return []   # el sargento junto al fusil, delante del poste
    a0 = math.atan2(p[2] - POSTE[2], p[0] - POSTE[0]); out = []
    nv = NV if T >= T_ANT else (int((T - T_ATA0) / VUELTA) if T > T_ATA0 else 0)
    sq = ss(T_NUDO, T_NUDO + .08, T); r = .17 * (1 - .12 * sq)
    for k in range(nv):   # cada vuelta cruza en X por delante, abrazando fusil y poste (amarre), y se aprieta con el tirón
        y0 = 2.56 + k * .035 * (1 - .2 * sq); tilt = (.07 if k % 2 == 0 else -.07) * (1 - .3 * sq)
        out.append(dict(t="cuerda", w=6, col=ROPE, pts=[[POSTE[0] + math.cos(a) * r, y0 + tilt * math.sin(a - a0), POSTE[2] + math.sin(a) * r] for a in [a0 - math.pi / 2 + i * math.pi / 12 for i in range(13)]]))
    front = [POSTE[0] + math.cos(a0) * r, 2.56 + max(0, nv - 1) * .035, POSTE[2] + math.sin(a0) * r]
    hand = {"hand": "dm", "near": POSTE}
    if T_ATA0 < T < T_ANT:   # el cabo da la vuelta al poste y va a su mano, flojo (con comba)
        u = (T - T_ATA0) / VUELTA; a = a0 + 2 * math.pi * (u - .12 * math.sin(2 * math.pi * u)); R = .3
        q = [POSTE[0] + math.cos(a) * R, 2.58 + nv * .035, POSTE[2] + math.sin(a) * R]
        out.append(dict(t="cuerda", w=5, col=ROPE, sag=.06, pts=([front, q, hand] if math.cos(a - a0) > -.2 else [q, hand])))
    elif T_ANT <= T < 1.8:
        out.append(dict(t="cuerda", w=5, col=ROPE, sag=.12 * (1 - ss(T_NUDO - .1, T_NUDO, T)), pts=[front, hand]))   # floja → tensa con el tirón
    elif T >= 1.8:
        out.append(dict(t="cuerda", w=4, col=ROPE, pts=[front, [POSTE[0] + .04, POSTE[1] + .1, POSTE[2] - .05]]))
    return out
CUERDA_GAT = [TRIG, [1.88, 1.6, -0.5], [1.7, 0.62, -0.5], [1.5, 0.36, -0.2], [1.1, 0.36, 0.9], [0.9, 0.4, 1.55]]
def cuerda_gatillo(T, cam):
    if fov_of(cam) < 12 or C1 <= T < C2: return []
    if T_GAT + .3 <= T < T_VUELVE:   # la ata al gatillo: el cabo cuelga de su mano
        return [dict(t="cuerda", w=4, col=ROPE, sag=.15, pts=[TRIG, {"hand": "dm", "near": TRIG}])]
    if T_VUELVE <= T < T_CORD_ON:    # la va desenrollando hasta la caja
        u = ss(T_VUELVE, T_SIENTA2, T); n = 2 + int(u * 3)
        near = [DMBOX[0], 2.4, DMBOX[1]] if T >= T_SIENTA2 + .05 else CUERDA_GAT[min(n, 5)]   # al enrollar: la mano que sube
        return [dict(t="cuerda", w=4, col=ROPE, sag=.05, pts=CUERDA_GAT[:n] + [{"hand": "dm", "near": near}])]
    return []
def fov_of(cam): return cam[2]
B_A, B_B = [780.0, 1500.0], [540.0, 960.0]   # entra por abajo del círculo de la mira → el agujero (centro de la pasada)
def _bpos(T):
    u = max(0, min(1, (T - (T_IN15 + .25)) / (T_IMPACTO - T_IN15 - .25))); k = (1 - u) / (1 + 2.2 * u)   # perspectiva: rápido cerca, lento lejos
    return [B_B[j] + (B_A[j] - B_B[j]) * k for j in range(2)], .1 + 2.1 * k
def bala_tras(T):   # v10: la bala vista desde detrás (antes era un palito que subía)
    (x, y), s_ = _bpos(T); t0 = T_IN15 + .25; rings = []
    tt = t0 + .03
    while tt < T:
        (rx, ry), rs = _bpos(tt); a = T - tt
        if a < .45: rings.append([round(rx, 1), round(ry, 1), round(52 * rs * (1 + a * 2.4), 1), round(.55 * (1 - a / .45), 3)])
        tt += .085
    (tx, ty), _ = _bpos(max(t0, T - .18))
    ang = math.atan2(B_B[1] - B_A[1], B_B[0] - B_A[0])
    return dict(t="balaT", x=round(x, 1), y=round(y, 1), s=round(s_, 3), tx=round(tx, 1), ty=round(ty, 1), ang=round(ang, 3), spin=round(T * 30, 2), rings=rings)
def fx(T, cam):
    f = cuerda_poste(T, cam) + cuerda_gatillo(T, cam); p, l, fov = cam
    if 0 <= T - T_NUDO < .45: f.append(dict(t="polvo", p=[2.0, 2.62, -0.62], r=16 + 60 * (T - T_NUDO), col="230,215,180", a=1 - (T - T_NUDO) / .45))
    # frase 1 (v8): el tirador dispara por el agujerito y la cámara sigue la bala colina abajo
    if 0 <= T - T_DISP1 < .16: f += [dict(t="onda", p=M0, r=60 + 160 * (T - T_DISP1)), dict(t="disparo", p=M0, p2=PINGP, r=60 + 170 * (T - T_DISP1))]
    if T_DISP1 <= T < T_DISP1 + .9 and visible((p, l, fov), M0, .3): u = T - T_DISP1; f.append(dict(t="humoD", p=M0, p2=PINGP, r=18 + 16 * u, n=6, sp=.5 + u, rise=.6 + u, a=1 - u / .9))
    if T_BALA0 <= T < T_PING:
        u = (T - T_BALA0) / (T_PING - T_BALA0); b0, b1 = bala1(max(0, u - .05)), bala1(u)
        if visible((p, l, fov), b1, .4) and visible((p, l, fov), b0, .4): f.append(dict(t="bala", p0=b0, p1=b1, w=16, s=.75))
    if 0 <= T - T_PING < .35: u = T - T_PING; f += [dict(t="chispa", p=[1.45, 2.05, 2.25], r=52 * (1 - u)), dict(t="polvo", p=[1.45, 2.05, 2.25], r=30 + 60 * u, a=1 - u / .35)]
    sg = sargento(T)
    if sg and T_SG0 <= T < tw(1, "siesta", fin=True) + .3:
        f.append(dict(t="vapor", p=[sg["foot"][0], 2.3, sg["foot"][1]], r=28 + 6 * math.sin(T * 9), a=.6 + .4 * abs(math.sin(T * 3))))
    if 0 <= T - T_GOLPE < .3: u = T - T_GOLPE; f += [dict(t="polvo", p=[0.95, 0.3, 1.6], r=26 + 50 * u), dict(t="arco", p=[1.2, 0.9, 0.55], r=120, a0=-.6, a1=.9, a=1 - u / .3)]
    # frase 4: la mira (entra y sale fundida)
    # v9: la mira va en un círculo compuesto aparte (ins86.py); aquí, el temblor del fusil en cada empujoncito
    if T_SCOPE_IN < T < fin(3) + .3:
        for s_ in SALTOS:
            if 0 <= T - s_ < .18: f.append(dict(t="temblor", p=RIFLE_MID, r=46, a=1 - (T - s_) / .18))
    # frase 5: tropiezo
    if 0 <= T - T_TROP < .5: f.append(dict(t="temblor", p=[1.3, 1.4, 0.55], r=70, a=1 - (T - T_TROP) / .5))
    # frase 7: prismáticos (entra y sale fundido)
    if T_VUELO0 - .5 < T < T_ORB0:
        pa = ss(11, 4, fov)
        if pa > .02: f.append(dict(t="prism", a=pa))
    # frase 8: el cañón dispara; nuestras balas rebotan
    if 0 <= T - T_DISP8 < .14: f.append(dict(t="disparo", p=M0, p2=PINGP, r=60 + 220 * (T - T_DISP8)))
    if T_DISP8 <= T < T_DISP8 + .8: u = T - T_DISP8; f.append(dict(t="humoD", p=M0, p2=PINGP, r=24 + 20 * u, n=5, sp=.5 + u, rise=.5 + u, a=1 - u / .8))
    for k, s_ in enumerate(CHISPAS):
        if 0 <= T - s_ < .3:
            u = T - s_; pt = [[PL[0] - .38, PL[1] + .75, PL[2] + .06], [PL[0] + .4, PL[1] + 1.45, PL[2] + .06], [PL[0] - .12, PL[1] + 1.25, PL[2] + .06]][k]
            f += [dict(t="chispa", p=pt, r=50 * (1 - u)), dict(t="polvo", p=pt, r=30 + 40 * u, col="200,200,196", a=1 - u / .3)]
    if T_SALUDA - 1.5 <= T < T_SALUDA + 1 and visible(cam, PL): f.append(dict(t="chispa", p=[PL[0] + .4, PL[1] + .7, PL[2] + .05], r=22, a=float(int(T * 3) % 3 == 0)))
    # casa
    ojo = (tw(9, "puerta") + .1 <= T < T0[10] - .05) or (tw(10, "Si", 1) + .1 <= T < T_NEGRA)   # con el ojo pegado, la luz no se pinta encima de su cara
    if C1 <= T < T_NEGRA and not ojo: f.append(dict(t="brillo", p=MI, r=24 + 3 * math.sin(T * 5)))
    if 0 <= T - T_NEGRA < .6: f.append(dict(t="temblor", p=[-219.95, 1.9, -1.8], r=90, a=1 - (T - T_NEGRA) / .6))
    if tw(10, "mirando") <= T < C2: f.append(dict(t="gota", p=[-219.25, 2.1, -1.1], r=18))
    # frase 12-13: la lucecita (brilla en la mira, late) … se apaga
    luz = (C2 <= T < T_APAGA) or (T >= T_BRILLA)
    if luz and fov < 6:
        if T < T_APAGA:
            on = .35 + .65 * ss(tw(11, "lucecita") - .35, tw(11, "lucecita") + .1, T)          # «se ve una lucecita»: se enciende
            bump = sum(math.exp(-((T - b) / .2) ** 2) for b in (tw(12, "brilla"), tw(12, "brilla", 1)))   # «brilla… brilla…»
            r_ = (30 + 22 * on + 30 * bump) * (1 - .6 * ss(T_APAGA - .25, T_APAGA, T)); a_ = min(1, .4 + .6 * on)
        else:
            k_ = ss(T_BRILLA, T_BRILLA + .25, T); r_ = 30 + 30 * k_ * math.exp(-(T - T_BRILLA) * 1.5) + 10 * k_; a_ = k_
        f.append(dict(t="brillo", px=None, p=AG, r=round(r_, 2), a=round(a_, 3)))
    if T_IN13 - .5 <= T < T_DISP14: f.append(dict(t="latido", a=.2 + .25 * abs(math.sin(T * 7)) + .2 * ss(T_APAGA - .3, T_APAGA, T)))
    if T_OUT12 + .6 <= T < T_IN13 + .2:
        sgc = sargento(T)
        if sgc and fov > 12: f.append(dict(t="gota", p=[sgc["foot"][0] - .25, 2.95, sgc["foot"][1]], r=18))
    # frase 14: v15 → fx_esp (efecto especial)
    if T >= T_ACURRUCA + .2 and fov > 12:   # v10: ronca a gusto
        u = T - T_ACURRUCA - .2; f.append(dict(t="zzz", p=[DMBOX[0] - .1, 2.35, DMBOX[1] + .1], u=round(u, 3)))
    return f

def hat_fly(T):   # el gorro del enemigo sale volando por encima de la plancha (se ve por la mira)
    return []   # v12: en la mira salía un gorro gigante que no se entendía
    u = T - T_IMPACTO
    return [dict(hatOf="en", foot=[AG[0] - .3 - .4 * u, AG[1] + .2 + 1.9 * u - 1.6 * u * u, AG[2]], rot=40 + 400 * u, noCast=True, H=1.84)]

# ================= v9 · la mira en un círculo (segunda pasada desde el fusil, compuesta encima con ins86.py) =================
OFF3 = [(-1.7, .95, 6.5), (-1.2, .6, 5.2), (-.8, .38, 4.3), (-.45, .2, 3.5), (-.18, .07, 2.9), (0, 0, 2.5), (0, 0, 2.3)]   # milímetro a milímetro
def scope_cam(T):
    if T < C1:     # frase 3: salta a saltitos hacia el agujero
        o = list(OFF3[0])
        for k, s_ in enumerate(SALTOS):
            u = ss(s_, s_ + .12, T); o = [o[j] + (OFF3[k + 1][j] - o[j]) * u for j in range(3)]
        return SCP, [AG[0] + o[0], AG[1] + o[1], AG[2]], o[2]
    if T_DISP14 <= T < T_IN15 + .3:   # v12: el culatazo sacude la mira
        e = math.exp(-(T - T_DISP14) * 7); return SCP, [AG[0] + .25 * e * math.sin((T - T_DISP14) * 40), AG[1] + 1.1 * e, AG[2]], 2.4 + 1.5 * e
    if T < T_IN15:  # frases 11-12: la colina → el agujerito (zoom dentro del círculo)
        f_ = math.exp(math.log(16) + (math.log(2.4) - math.log(16)) * ss(C2 + 1.0, C2 + 3.0, T)); return SCP, list(AG), f_
    return SCP, list(AG), 2.4
def ease_back(u):   # sale con un pelín de rebote
    u = max(0, min(1, u)); return 1 + 2.2 * (u - 1) ** 3 + 1.2 * (u - 1) ** 2
INS_TOP, INS_R = (540, 530), 370
def ins(T):
    """círculo de la mira: (cx, cy, r, full) — full = cuánto se ennegrece el resto (1 = mira a pantalla completa)"""
    a3, b3 = T_SCOPE_IN - .1, fin(3) + .15
    if a3 <= T < b3 + .3:
        k = ease_back((T - a3) / .4) * (1 - ss(b3, b3 + .3, T)); return (*INS_TOP, INS_R * k, 0) if k > .01 else None
    a = C2 + .8
    if a <= T < T_ZOUT16:
        k = ease_back((T - a) / .4); cx, cy, r = INS_TOP[0], INS_TOP[1], INS_R * k
        m = ss(T_MIRA_DM, T_MIRA_DM + .6, T) * (1 - ss(T_IN15 - .1, T_IN15 + .2, T))   # mientras va a la cuerda: pequeño arriba a la derecha
        cx -= 230 * m; cy -= 140 * m; r -= 140 * m              # (a la izquierda: a la derecha está el fogonazo de nuestro fusil)
        g = ss(T_IN15, T_IN15 + .55, T) * (1 - ss(T_OUT16, T_OUT16 + .4, T))         # el disparo: a pantalla completa… y vuelve
        cx += (540 - cx) * g; cy += (900 - cy) * g; r += (520 - r) * g
        r *= 1 - ss(T_CARGA0 - .1, T_CARGA0 + .25, T)   # v15: se va al empezar el efecto especial
        full = ss(T_IN15, T_IN15 + .45, T) * (1 - ss(T_OUT16, T_OUT16 + .35, T))   # v14: sale antes (el comprobador: 0,6 s oscuro y vacío)
        return (cx, cy, r, full) if r > 2 or full > .01 else None
    return None


# ================= v15 · EFECTO ESPECIAL: objetos 3D y efectos =================
# casquillos y piedrecitas encima de los sacos del parapeto, junto al fusil (alturas medidas con HGT en la escena)
SUELTOS = [("casq", 1.32, -1.28, 2.606), ("casq", 1.47, -1.33, 2.583), ("casq", 1.93, -1.27, 2.604), ("casq", 2.05, -1.34, 2.587),
           ("casq", 2.42, -1.29, 2.602), ("casq", 2.55, -1.33, 2.602), ("piedra", 1.38, -1.36, 2.596), ("piedra", 1.86, -1.22, 2.596),
           ("piedra", 2.48, -1.37, 2.600), ("piedra", 2.62, -1.24, 2.592), ("piedra", 1.75, -1.30, 2.592), ("piedra", 2.70, -1.30, 2.577)]
def _r(i, k): return (math.sin(i * 12.9898 + k * 78.233) * 43758.5453) % 1.0
def t_lenta(T):   # tiempo «de efecto» tras el disparo: a cámara lenta hasta T_SLOW1 y luego normal
    if T < T_DISP14: return 0.0
    if T < T_SLOW1: return (T - T_DISP14) * .25
    return (T_SLOW1 - T_DISP14) * .25 + (T - T_SLOW1)
def suelto(i, T):
    k_, x0, z0, y0 = SUELTOS[i]; rad = .008 if k_ == "casq" else .018; base = [x0, y0 + rad, z0]
    rot0 = [math.pi / 2, _r(i, 1) * 6, 0] if k_ == "casq" else [_r(i, 2) * 6, _r(i, 3) * 6, _r(i, 4) * 6]
    if T < T_CARGA0: return base, rot0
    if T < T_DISP14:   # tiemblan con la tensión… y empiezan a flotar (como en la referencia: algo enorme va a pasar)
        tr = .003 * ss(T_CARGA0, T_CARGA0 + .4, T); fl = (.04 + .07 * _r(i, 5)) * ss(T_CARGA0 + .35, T_DISP14, T)
        p = [base[0] + tr * math.sin(T * 83 + i), base[1] + fl + tr * math.sin(T * 71 + i * 2), base[2] + tr * math.sin(T * 67 + i * 3)]
        w = ss(T_CARGA0 + .35, T_DISP14, T) * (.6 + _r(i, 6)) * 2
        return p, [rot0[0] + w * (T - T_CARGA0), rot0[1] + w * .7 * (T - T_CARGA0), rot0[2]]
    # ¡pum!: la onda los lanza lejos del cañón
    p0 = [base[0], base[1] + .04 + .07 * _r(i, 5), base[2]]; te = t_lenta(T)
    away = norm([p0[0] - MUZ[0], 0, p0[2] - MUZ[2]]); sp = 2.2 + 1.6 * _r(i, 7)
    v = [away[0] * sp, 2.4 + 2.0 * _r(i, 8), away[2] * sp + .8]
    p = [p0[0] + v[0] * te, p0[1] + v[1] * te - 4.9 * te * te, p0[2] + v[2] * te]
    fy = 2.58 if p[2] > -1.45 else 2.2
    if p[1] < fy: p[1] = fy + rad
    return p, [rot0[0] + 18 * te, rot0[1] + 11 * te, rot0[2] + 7 * te]
HUMO_B = [(14.0, -1.0, .5, 2.6), (24.0, 1.2, .9, 3.0), (33.0, -.8, -.2, 2.4), (45.0, 1.0, .6, 3.2)]   # humo de la batalla que la bala atraviesa
def obj3_esp(T):
    o = []
    if T_CARGA0 - .5 <= T < T_DISP14 + 1.5:
        for i in range(len(SUELTOS)):
            p, r = suelto(i, T); o.append(dict(k=SUELTOS[i][0], p=[round(v, 4) for v in p], r=[round(v, 3) for v in r]))
        if T < T_DISP14:   # motas que suben de los sacos
            for j in range(7):
                u = ((T - T_CARGA0) * .5 + j / 7) % 1; a = ss(T_CARGA0, T_CARGA0 + .4, T)
                o.append(dict(k="polvo3", p=[1.3 + 1.4 * _r(j, 1), 2.62 + .25 * u, -1.25 - .12 * _r(j, 2)], s=round(.05 + .05 * u, 3), o=round(.4 * a * math.sin(math.pi * u), 3)))
    if T_DISP14 <= T < T_DISP14 + 1.2:   # la arena de los sacos revienta con la onda (cámara lenta)
        te = t_lenta(T)
        for j in range(8):
            x0 = 1.75 + .55 * _r(j, 3); p0 = [x0, 2.6, -1.3 - .1 * _r(j, 4)]; v = [(x0 - 2.0) * 3, 3.0 + 2.5 * _r(j, 5), -1.5 - 2 * _r(j, 6)]
            p = [p0[0] + v[0] * te, max(2.2, p0[1] + v[1] * te - 4.9 * te * te), p0[2] + v[2] * te]
            o.append(dict(k="terron", p=[round(v_, 4) for v_ in p], r=[round(8 * te + j, 3), round(5 * te, 3), 0], s=round(.6 + .6 * _r(j, 7), 3)))
        for j in range(6):
            p = [1.8 + .5 * _r(j, 8), 2.7 + .6 * te, -1.35 - .5 * te]
            o.append(dict(k="polvo3", p=[round(v_, 4) for v_ in p], s=round(.25 + 1.4 * te, 3), o=round(.55 * math.exp(-te * 1.6), 3)))
        if T < T_SLOW1 - .05: o.append(dict(k="chispa3", p=[round(v, 4) for v in MUZ], s=round(.55 * (1 - .5 * ((T - T_DISP14) / .42)), 3), o=.9))
    if T_DISP14 <= T < T_IMPACTO:   # la bala (de verdad, en 3D: girando sobre sí misma)
        o.append(dict(k="bala", p=[round(v, 4) for v in bala_p(T)], d=[round(v, 5) for v in dv], spin=round(T * 95, 3), s=1.6))
    if T_SLOW1 - .1 <= T < T_IMPACTO + .6:   # humo que la bala atraviesa: se abre a su paso
        bs = bala_s(T)
        for j, (sj, sx, sy, sz) in enumerate(HUMO_B):
            c = [MUZ[k] + dv[k] * sj for k in range(3)]; age = max(0, (T - T_SLOW1) - (sj / LB) * (T_IMPACTO - T_SLOW1)) if bs > sj else 0
            push = 1 + 4.0 * age
            for q in range(3):
                ang = q * 2.1 + j; off = [math.cos(ang) * .7 * push, math.sin(ang) * .5 * push + sy * .3, 0]
                p = [c[0] + sx * .6 + off[0], c[1] + off[1], c[2] + (q - 1) * .9]
                o.append(dict(k="humo3", p=[round(v, 3) for v in p], s=round(sz * (.8 + .25 * q), 3), o=round(.2 * math.exp(-age * 1.2), 3), spin=round(ang, 2)))
    if T_IMPACTO <= T < T_IMPACTO + .7:   # chispas del impacto, en 3D
        u = T - T_IMPACTO
        for j in range(9):
            a = j / 9 * 2 * math.pi; v = [math.cos(a) * (1.2 + _r(j, 9)), 1.0 + 2.0 * _r(j, 10), 1.2 + 1.5 * _r(j, 11)]
            o.append(dict(k="chispa3", p=[round(AG[0] + v[0] * u, 4), round(AG[1] + v[1] * u - 4.9 * u * u, 4), round(AG[2] + .05 + v[2] * u, 4)], s=round(.14 * (1 - u / .7), 3), o=1))
    return o
def cuerda_vib(T):   # la cuerda del gatillo a la mano del sargento: tensa, tiembla y una VIBRACIÓN corre hasta el gatillo
    ctrl = [TRIG, [1.88, 1.6, -0.5], [1.5, 1.0, -0.4]]
    pts = []
    for i in range(19):
        u = i / 18 * 2; a, b = ctrl[min(1, int(u))], ctrl[min(2, int(u) + 1)]; r = u - int(u) if u < 2 else 1
        pts.append([a[j] + (b[j] - a[j]) * r for j in range(3)])
    tens = ss(T_CARGA0 - .05, T_CARGA0 + .25, T)
    out = []
    for i, p in enumerate(pts):
        s_ = i / 18                                        # 0 = gatillo, 1 = hacia la mano
        d = .004 * tens * math.sin(T * 90 + i * 1.3) * (T < T_DISP14)
        if T_TIRA14 <= T < T_DISP14 + .15:                 # el «twang» que viaja de la mano al gatillo
            c = 1 - (T - T_TIRA14) / (T_DISP14 - T_TIRA14)
            d += .07 * math.exp(-((s_ - c) / .16) ** 2) * math.sin(2 * math.pi * (s_ * 3.5 + (T - T_TIRA14) * 22))
        if T >= T_DISP14: d *= math.exp(-(T - T_DISP14) * 8)
        out.append([round(p[0] + d, 4), round(p[1] + d * .3, 4), round(p[2] + d * .2, 4)])
    return out
def fx_esp(T, cam):
    from encuadre86 import proyecta
    p, l, fov = cam; f = []
    if T_AGARRA <= T < T_DISP14 + .5:   # cuerda del gatillo a su mano (sustituye a la de antes)
        f.append(dict(t="cuerda", w=5, col=ROPE, pts=cuerda_vib(T) + [{"hand": "sg", "near": [0.9, 1.0, 0.3]}]))
        if T_TIRA14 <= T < T_DISP14:
            c = 1 - (T - T_TIRA14) / (T_DISP14 - T_TIRA14); pts = cuerda_vib(T); q = pts[min(18, int(round(c * 18)))]
            f.append(dict(t="tension", p=q, r=26, sd=round(T * 10, 2)))
    if 0 <= T - T_DISP14 < .1: f.append(dict(t="flash", a=round(.3 * (1 - (T - T_DISP14) / .1), 3)))
    if T_DISP14 <= T < T_SLOW1 + .25:   # fogonazo a cámara lenta (crece despacio), onda de aire y humo
        te = t_lenta(T); MUZ2 = [MUZ[k] + dv[k] * 2.0 for k in range(3)]
        if te < .1: f += [dict(t="disparo", p=MUZ, p2=MUZ2, r=round(120 + 800 * te, 1), a=round(.85 * (1 - te / .1), 3)), dict(t="onda", p=MUZ, r=round(160 + 3600 * te, 1), a=round(.6 * (1 - te / .1), 3))]
        f.append(dict(t="humoD", p=MUZ, ang=-.6, r=round(40 + 260 * te, 1), n=9, sp=round(.6 + te * 4, 3), rise=round(.4 + te * 3, 3), a=round(max(0, 1 - te / .45), 3), occ=1))
    if T_DISP14 <= T < T_IMPACTO:   # estela dorada, anillos de aire y rayas de velocidad
        bs = bala_s(T); p0 = [MUZ[k] + dv[k] * max(0, bs - .8) for k in range(3)]
        if delante(cam, p0) and delante(cam, bala_p(T)): f.append(dict(t="bala", p0=p0, p1=bala_p(T), w=14, p=bala_p(T), occ=1))
        tt = T_DISP14 + .02
        while tt < T:
            age = T - tt
            if age < .3 and delante(cam, bala_p(tt), 1.0): f.append(dict(t="aro3", p=bala_p(tt), n=dv, r=round(.03 + .45 * age, 3), w=4, a=round(.6 * (1 - age / .3), 3), occ=1))
            tt += .045
        if T >= T_SLOW1:
            q = proyecta(p, l, fov, AG) or [540, 960]
            f.append(dict(t="tunel", x=round(q[0], 1), y=round(q[1], 1), r0=120, u=round(T * 5, 3), a=round(.8 * ss(T_SLOW1, T_SLOW1 + .08, T) * (1 - ss(T_IMPACTO - .12, T_IMPACTO, T)), 3)))
    if T_IMPACTO <= T < T_IMPACTO + .7:   # ¡clang!: destello, estrella y chispas
        u = T - T_IMPACTO
        if u < .06: f.append(dict(t="flashC", a=round(.35 * (1 - u / .06), 3)))
        if u < .4: f.append(dict(t="estrella", p=AG, r=round(70 + 120 * u, 1), a=round(1 - u / .5, 3)))
        f.append(dict(t="chispasI", p=AG, u=round(u, 3)))
    if T >= T_BRILLA and T < T_LLEGA:   # «…y la lucecita vuelve a brillar»
        k_ = ss(T_BRILLA, T_BRILLA + .2, T); f.append(dict(t="brillo", p=AG, r=round(20 + 26 * k_ + 8 * math.sin(T * 9), 2), a=round(k_, 3)))
    if T_GORRA0 + .1 <= T < T_CAPOFF:   # rastro de aire detrás de la gorra
        c1 = cap_p(T); c0 = cap_p(T - .01); dd = norm([c1[j] - c0[j] for j in range(3)]) if math.dist(c0, c1) > 1e-4 else [0, 1, 0]
        cola = [c1[j] - dd[j] * .22 for j in range(3)]   # la estela acaba justo detrás de la gorra (sin hueco y sin taparla)
        pts = [q for q in [cap_p(max(T_GORRA0, T - k * .025)) for k in range(10, 0, -1)] + [cola] if delante(cam, q, 1.0)]
        if len(pts) > 2: f.append(dict(t="rastro", pts=pts, w=11, a=round(.55 * ss(T_GORRA0 + .1, T_GORRA0 + .35, T) * (1 - ss(T_CLONK - .2, T_CLONK - .03, T)), 3)))
    if 0 <= T - T_CAPSUELO < .35: f.append(dict(t="polvo", p=[CAP_SUELO[0], .0, CAP_SUELO[1]], r=round(18 + 50 * (T - T_CAPSUELO), 1), col="215,190,150", a=round(.8 * (1 - (T - T_CAPSUELO) / .35), 3)))   # cae al suelo: polvillo
    if 0 <= T - T_CLONK < .3: f.append(dict(t="polvo", p=[HEADW[0], HEADW[1] + .25, HEADW[2]], r=round(12 + 40 * (T - T_CLONK), 1), col="235,225,200", a=round(1 - (T - T_CLONK) / .3, 3)))
    return [e for e in f if all(delante(cam, e[k], .3) for k in ("p", "p0", "p1") if isinstance(e.get(k), list) and len(e[k]) == 3)]   # nada proyectado desde detrás de la cámara
def chars_esp(T):
    out = []
    if T_CARGA0 <= T < T_LLEGA:   # (entra cuando aún está fuera de cuadro) el tirador detrás de la plancha: apunta… ¡zas!: sin gorra, cae de espaldas
        if T < T_IMPACTO: out.append(en_aim(T, 99))
        else:
            u = min(1, (T - T_IMPACTO) / .45)
            out.append(dict(who="en", foot=[EN_AIM[0] + .1 * u, EN_AIM[1] - .45 * ease(u)], face="k_sorpresa", pose=UP, legIK=LEG_EN, lean=-10 - 25 * ease(u), head=[0, -20, -10], look=[-10, -14], zBias=.05, noHat=True, sacudes=[(T_IMPACTO, 1.0)]))
    if T_GORRA0 <= T < T_CAPOFF:   # la gorra vuela
        out.append(dict(hatOf="en", foot=[round(v, 3) for v in cap_p(T)], rot=round(cap_rot(T), 1), noCast=True, H=1.92, id="gorraE", zBias=.1))
    if T >= T_CLONK:   # v17: ¡clonk! no se queda en la cabeza: rebota y cae al suelo
        cp, cr = cap_rebote(T); out.append(dict(hatOf="en", foot=[round(v, 3) for v in cp], rot=round(cr, 1), noCast=True, H=1.92, id="gorraE", zBias=.1))
    if os.environ.get("CAPDBG") and T > T_CLONK: out.append(dict(hatOf="en", foot=HEADW, rot=12, noCast=True, H=1.92, id="gorraDBG", zBias=.1))
    return out
CAP_DY = -150                                               # gorra encima del gorro de lana (en unidades del dibujo; calibrado)
def gorra_cabeza(T):   # v17: ya no se queda en su cabeza (rebota: ver cap_rebote)
    return None
    u = T - T_CLONK; b = abs(math.sin(u * 14)) * 220 * math.exp(-u * 7); r = 12 + 10 * math.exp(-u * 5) * math.sin(u * 20)
    if T >= T_DESP:   # al despertarse de golpe la gorra salta y vuelve a caer, más torcida
        w = T - T_DESP; b += abs(math.sin(w * 9)) * 420 * math.exp(-w * 4.5); r += -22 * ss(0, .35, w) + 14 * math.exp(-w * 4) * math.sin(w * 18)
    return dict(of="en", dx=8, dy=round(CAP_DY - b, 1), r=round(r, 1))

def frame(i, scope=False):
    T = i / FPS; p, l, fov = scope_cam(T) if scope else camera(i)
    s = dict(t=round(T, 4), p=[round(v, 4) for v in p], l=[round(v, 4) for v in l], fov=round(fov, 3))
    s["mood"] = "otono" if T < T0[3] + 1 else (["otono", "tarde", round(ss(T0[3] + 1, fin(3), T), 3)] if T < fin(3) else "tarde")
    hide = ["cuerdas_poste"]
    if T < T_CORD_ON: hide = ["cuerda"]          # «cuerda» oculta también las vueltas del GLB (van en 2D); el gatillo aún no tiene cuerda
    if fov < 12: hide = ["fusil", "poste", "cuerda"]
    s["hide"] = hide
    show = []; offs = {}
    ang = abs(math.degrees(math.atan2(p[0] - C_EN[0], p[2] - C_EN[2])))         # 0 = de frente (desde nuestro lado), 90 = de lado
    frente = ang < 62 or math.dist(p, C_EN) > 40
    def canon(t_in, t_disp, t_out):   # sale por el agujerito (antes estaba metido detrás de la chapa), culatazo al disparar, se retira
        k = ss(t_in - .25, t_in + .2, T) * (1 - ss(t_out - .3, t_out, T)); r = math.exp(-max(0, T - t_disp) * 12) * (T >= t_disp)
        offs["ojo_canon"] = [0, 0, round(-.32 * (1 - k) - .08 * r, 3)]
        if k > .02: show.append("ojo_canon")
    if T_ASOMA - .3 <= T < T_BALA0 + .4:
        canon(T_ASOMA, T_DISP1, 99)
        if frente: show.append("ojo_plancha")                              # su ojo en el agujero: se ve negro
    if T0[7] <= T < T_PUSH9:
        canon(T_CANON, T_DISP8, T_PUSH9 - .4)
        if frente and T < T_PUSH9 - .5: show.append("ojo_plancha")
    if T_NEGRA <= T < C2: show.append("ojo_mirilla")
    if T_APAGA <= T < T_IMPACTO: show.append("ojo_plancha")
    if 0 <= T - T_NUDO < .3: e = math.exp(-(T - T_NUDO) * 14); offs["fusil"] = [0, round(.015 * e * math.sin((T - T_NUDO) * 80), 4), 0]
    if 0 <= T - T_DISP14 < .8: te = t_lenta(T); e = math.exp(-te * 10) * min(1, te * 60); offs["fusil"] = [-0.001 * e, -0.008 * e, round(.07 * e, 4)]; s["flash"] = round(3.0 * math.exp(-te * 14), 3)
    if 0 <= T - T_IMPACTO < .9: u = T - T_IMPACTO; offs["plancha"] = [round(.006 * math.exp(-u * 6) * math.sin(u * 70), 4), 0, round(-.03 * math.exp(-u * 6) * math.sin(u * 95), 4)]   # ¡clang!: la chapa vibra
    if show: s["show"] = show
    if offs: s["offs"] = offs
    if scope:   # pasada de la mira: solo la colina, el tirador y lo que se ve por el cristal
        s["idx"] = i; s["chars"] = [life(c, T, k) for k, c in enumerate(enemigo(T))] + hat_fly(T)
        s["fx"] = [f for f in fx(T, (p, l, fov)) if f["t"] not in ("mira", "latido", "gota", "temblor", "prism")]
        return s
    # desenfoque solo si la cámara gira de verdad deprisa
    p2, l2, f2 = camera(i + 1); d1 = norm([l[k] - p[k] for k in range(3)]); d2 = norm([l2[k] - p2[k] for k in range(3)])
    w = math.degrees(math.acos(max(-1, min(1, sum(a * b for a, b in zip(d1, d2)))))) * FPS; z = abs(math.log(f2 / fov)) * FPS
    bl = min(.22, max(0, (w - 70) / 500) + max(0, (z - 1.5) / 12))
    if bl > .03 and abs((i + 1) / FPS - C1) > .05 and abs((i + 1) / FPS - C2) > .05: s["blur"] = round(bl, 3)
    chars = [c for c in [dormilon(T), sargento(T)] if c] + extras(T) + enemigo(T) + casa(T)
    s["chars"] = [life(c, T, k) for k, c in enumerate(chars)] + [life(c, T, 20 + k) if "who" in c else c for k, c in enumerate(chars_esp(T))] + hat_fly(T)
    if T_CARGA0 < T < T_DISP14 + .5:   # la cámara del efecto pasa por ENCIMA del dormilón: su dibujo, a menos de 0,9 m, se proyectaría gigante (fotograma tapado)
        dd = norm([l[j] - p[j] for j in range(3)])
        def _prof(c):
            fo = c.get("foot")
            if not fo: return 99
            fo = fo if len(fo) == 3 else [fo[0], 0.0, fo[1]]
            return sum((fo[j] - p[j]) * dd[j] for j in range(3))
        s["chars"] = [c for c in s["chars"] if _prof(c) > .9]
    s["fx"] = fx(T, (p, l, fov)) + fx_esp(T, (p, l, fov))
    o3 = obj3_esp(T)
    if o3: s["obj3"] = o3
    return s

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "plan"
    if mode == "frames": print(json.dumps([frame(i) for i in range(int(TOT * FPS))]))
    elif mode == "scope": print(json.dumps([frame(i, True) for i in range(int(TOT * FPS)) if ins(i / FPS)]))
    elif mode == "ins": print(json.dumps({i: [round(v, 2) for v in ins(i / FPS)] for i in range(int(TOT * FPS)) if ins(i / FPS)}))
    elif mode == "key":
        r = float(sys.argv[2]) if len(sys.argv) > 2 else 2; n = int(TOT * r)
        print(json.dumps([dict(frame(int(k / r * FPS)), name=f"k{k:03d}") for k in range(n)]))
    elif mode == "words": print(json.dumps(WORDS, ensure_ascii=False))
    else:
        for i, t in enumerate(T0): print(f"frase {i + 1:2d}: {t:6.2f} → {fin(i):6.2f}  {FR[i][:60]}")
        print("cortes", round(C1, 2), round(C2, 2), "· total", TOT)
