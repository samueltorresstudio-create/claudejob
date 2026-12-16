# timeline87.py — LÍNEA DE TIEMPO MAESTRA del 87 (fuente única: Blender, secuencias de personajes, subtítulos y sonido).
# Sin voz todavía: tiempos provisionales (≈3 palabras/s). Cuando llegue el MP3 se cambian aquí LINEAS (inicio/fin) y todo lo demás se recalcula.
# 24 fps. Segundos → fotograma: F(t) = round(t*24)+1.
# Uso: python timeline87.py <salida_dir>  → escribe tracks87.json (estados por fotograma de cada personaje, para anim87.js),
#      subs87.json (trozos de subtítulo) y plan87.json (planos, efectos y ventanas de cada objeto, para b87_montaje.py).
import json, math, random, sys, os

FPS = 24
def F(t): return int(round(t * FPS)) + 1

# --- guion v4 (16 frases) con tiempos provisionales -----------------------------------------------------------------
LINEAS = [
    (0.15, 4.90, "Este piloto vuela hacia el barco más grande del enemigo tan bajo que las hélices levantan espuma."),
    (5.10, 7.50, "El copiloto grita: «¡Sube, que nos matamos!»"),
    (7.70, 9.20, "Pero él apunta al agua."),
    (9.40, 12.00, "Y la bomba de debajo empieza a girar hacia atrás."),
    (12.30, 15.70, "El copiloto se lleva las manos a la cabeza: «¿Vas a bombardear a los peces?»"),
    (15.90, 18.90, "Él solo contesta: «Una piedra plana no se hunde.»"),
    (19.20, 21.20, "Y suelta la bomba a cien metros."),
    (21.50, 24.80, "Toca el agua… y en vez de hundirse, sale disparada."),
    (25.10, 30.80, "Verás: es como tirar una piedra plana al río. Rasante y girando hacia atrás, al tocar el agua se levanta."),
    (31.10, 33.60, "Mientras, el capitán enemigo desayuna tranquilo."),
    (33.90, 38.40, "Tiene redes de acero bajo el agua: los torpedos se quedan enredados como sardinas."),
    (38.70, 40.80, "Y las bombas desde arriba caen al mar."),
    (41.10, 44.40, "Ve la bomba saltando y se ríe: «Se hundirá antes de llegar.»"),
    (44.60, 50.60, "Pero rebota una, dos, tres veces… por encima de las redes. El capitán se pone tan nervioso que hasta se le cae la taza."),
    (51.00, 56.80, "Choca contra el costado, el giro la pega al casco… y explota bajo el agua, donde no hay blindaje."),
    (57.30, 60.20, "El capitán acaba en el agua, buscando su taza."),
    (60.50, 63.80, "Y el copiloto, muy serio: «Bueno… los peces están a salvo.»"),
]
TOTAL = 65.2

# --- planos: (nombre, inicio, fin, plano de cámara de b87_camaras o propio) ------------------------------------------
# Entre planos la cámara VIAJA (barrido de 6 fotogramas con desenfoque de movimiento): ningún corte seco.
PLANOS = [
    ('S01_gancho',   0.00,  5.00),
    ('S02_cabina',   5.00,  9.30),
    ('S03_bomba',    9.30, 12.20),
    ('S04_cabina',  12.20, 19.10),
    ('S05_suelta',  19.10, 21.40),
    ('S06_bote',    21.40, 25.00),
    ('S07_veras',   25.00, 31.00),
    ('S08_capitan', 31.00, 33.80),
    ('S09_redes',   33.80, 38.60),
    ('S10_bombas',  38.60, 41.00),
    ('S11_rebotes', 41.00, 50.80),
    ('S12_clank',   50.80, 53.40),
    ('S13_hongo',   53.40, 57.20),
    ('S14_agua',    57.20, 60.40),
    ('S15_copiloto', 60.40, TOTAL),
]
# momentos clave (segundos)
T = dict(
    suelta=20.4,          # la bomba se separa del avión
    toque1=22.0,          # primer toque en el agua (pico del rebote ×2)
    veras_congela=25.0,   # el tiempo se para con la bomba en el aire
    rebote1=44.9, rebote2=46.4, rebote3=47.8,   # rebotes sobre la red (S11)
    taza=49.2,            # se le cae la taza
    clank=51.6,           # golpe contra el casco
    explota=53.75,        # destello del hongo
)

# --- palabras con tiempo (reparto uniforme por sílabas dentro de cada línea) -------------------------------------------
def silabas(w):
    v = sum(1 for i, c in enumerate(w.lower()) if c in 'aeiouáéíóúü' and (i == 0 or w.lower()[i - 1] not in 'aeiouáéíóúü'))
    return max(1, v)

def palabras():
    out = []
    for i, (a, b, txt) in enumerate(LINEAS):
        ws = txt.split(); s = [silabas(w) for w in ws]; tot = sum(s) + 0.6 * (len(ws) - 1); t = a
        for w, k in zip(ws, s):
            d = (b - a) * k / tot; out.append(dict(l=i, w=w, t0=round(t, 3), t1=round(t + d, 3))); t += d + (b - a) * 0.6 / tot
    return out

def subtitulos(ws):
    # trozos de 1–3 palabras, nunca cruzan una coma/punto ni una línea; cada trozo dura hasta el siguiente (sin huecos dentro de la línea)
    subs = []; cur = []
    for k, w in enumerate(ws):
        cur.append(w); fin = w['w'][-1] in ',.:;!?…»' or len(cur) == 3 or k == len(ws) - 1 or ws[k + 1]['l'] != w['l']
        if len(cur) == 2 and len(''.join(x['w'] for x in cur)) > 13: fin = True
        if fin:
            subs.append(dict(t0=cur[0]['t0'], t1=cur[-1]['t1'], txt=' '.join(x['w'] for x in cur), l=w['l'])); cur = []
    for a, b in zip(subs, subs[1:]):
        if a['l'] == b['l']: a['t1'] = b['t0']
        else: a['t1'] = min(b['t0'], a['t1'] + 0.25)
    return subs

# --- actuación: cada personaje en cada plano ---------------------------------------------------------------------------
# claves: (t, {face, pose, lean, head, look}) → se mantiene hasta la siguiente; 'habla': lista de (t0, t1) con boca que se mueve;
# 'risa': (t0, t1) cuerpo que se sacude con boca abierta. Parpadeo y respiración automáticos.
REP = dict(L={'d': [-10, 470]}, R={'d': [-10, 470]})
PALANCA = {'d': [200, -120], 'hand': 'fist', 'prop': 'palanca', 'ps': 0.9, 'front': 1}
# OJO signos (pjT): x>0 = hacia FUERA en los dos brazos; x<0 cruza el cuerpo/la cara. 'front': 1 = brazo por delante del cuerpo.
BRAZOS_ARRIBA = dict(L={'d': [250, -420], 'hand': 'fist', 'out': 'out', 'front': 1}, R={'d': [250, -420], 'hand': 'fist', 'out': 'out', 'front': 1})
MANOS_CABEZA = dict(L={'d': [90, -600], 'hand': 'fist', 'out': 'out', 'front': 1}, R={'d': [90, -600], 'hand': 'fist', 'out': 'out', 'front': 1})
TAZA_MANO = {'d': [170, -120], 'hand': 'fist', 'prop': 'taza', 'ps': 1.2, 'front': 1}
TAZA_BOCA = {'d': [-120, -250], 'hand': 'fist', 'prop': 'taza', 'ps': 1.2, 'front': 1}   # mano cruzada: la taza mira hacia la boca
MANO_VACIA = {'d': [300, -60], 'hand': 'fist'}

def l(i, frac0=0, frac1=1):     # tramo de la línea i
    a, b, _ = LINEAS[i]; return (a + (b - a) * frac0, a + (b - a) * frac1)

ACT = {
    # --- pilotos sentados (pi = piloto, cp = copiloto): pies/cortes como b87_cupula, se recortan las piernas en Blender
    'pi': dict(who='pi', planos=['S01_gancho', 'S02_cabina', 'S03_bomba', 'S04_cabina', 'S05_suelta', 'S06_bote', 'S13_hongo', 'S15_copiloto'],
               claves=[(0, dict(face='k_chulo', pose=dict(L={'d': [-10, 470]}, R=PALANCA), look=[10, 0])),
                       (l(2)[0], dict(face='k_chulo', pose=dict(L={'d': [320, 100], 'hand': 'fist', 'out': 'out', 'front': 1}, R=PALANCA), look=[20, 10])),
                       (l(2)[1] + .3, dict(face='k_chulo', pose=dict(L={'d': [-10, 470]}, R=PALANCA), look=[10, 0])),
                       (l(4)[0] + .5, dict(face='k_chulo', look=[-20, 0])),                 # mira al copiloto que se queja
                       (l(5)[0], dict(face='k_chulo', look=[-25, 0], head=[0, 0, -6])),
                       (l(5)[1] + .2, dict(face='k_contento', look=[10, 0], head=[0, 0, 0])),
                       (T['suelta'] - .3, dict(face='k_esfuerzo', pose=dict(L={'d': [-10, 470]}, R={'d': [160, -60], 'hand': 'fist', 'prop': 'palanca', 'ps': 0.9, 'front': 1}))),
                       (T['suelta'] + .3, dict(face='k_chulo', pose=dict(L={'d': [-10, 470]}, R=PALANCA))),
                       (l(16)[0], dict(face='k_chulo', look=[-25, 0])),
                       (l(16)[1] + .1, dict(face='k_contento', look=[-15, 0]))],
               habla=[(l(2)[0] + .2, l(2)[1]), (l(5, .35)[0], l(5)[1])],
               risa=[(l(16)[1] + .2, TOTAL)]),
    'cp': dict(who='cp', planos=['S01_gancho', 'S02_cabina', 'S03_bomba', 'S04_cabina', 'S05_suelta', 'S06_bote', 'S13_hongo', 'S15_copiloto'],
               claves=[(0, dict(face='k_sorpresa', pose=REP, look=[-10, 0])),
                       (l(1)[0], dict(face='k_rabia', pose=BRAZOS_ARRIBA, look=[-25, 0])),
                       (l(1)[1] + .2, dict(face='k_sorpresa', pose=REP, look=[-20, 0])),
                       (l(4)[0] + .3, dict(face='k_sorpresa', pose=MANOS_CABEZA, look=[-20, 0])),
                       (l(5)[0], dict(face='k_sorpresa', pose=REP, look=[-25, 0])),
                       (T['suelta'], dict(face='k_sorpresa', pose=BRAZOS_ARRIBA, look=[0, 20])),
                       (T['suelta'] + 1.2, dict(face='k_sorpresa', pose=REP, look=[0, 0])),
                       (l(16)[0] - .3, dict(face='k_chulo', pose=REP, look=[0, 0], head=[0, 0, 0])),   # muy serio
                       (l(16)[1] + .5, dict(face='k_chulo', look=[-20, 0]))],
               habla=[(l(1)[0] + .5, l(1)[1]), (l(4, .55)[0], l(4)[1]), (l(16, .4)[0], l(16)[1])]),
    # --- capitán enemigo (de pie) en cubierta / en el agua
    'ca7': dict(who='ca7', planos=['S08_capitan', 'S10_bombas', 'S11_rebotes', 'S14_agua'],
                claves=[(31.0, dict(face='k_contento', pose=dict(L={'d': [-10, 470]}, R=TAZA_MANO), look=[0, 0])),
                        (31.9, dict(pose=dict(L={'d': [-10, 470]}, R=TAZA_BOCA), face='k_chulo')),
                        (33.0, dict(pose=dict(L={'d': [-10, 470]}, R=TAZA_MANO), face='k_contento')),
                        (38.6, dict(face='k_chulo', pose=dict(L={'d': [-10, 470]}, R=TAZA_MANO), look=[-15, 0])),
                        (39.6, dict(pose=dict(L={'d': [-10, 470]}, R=TAZA_BOCA))),
                        (40.4, dict(pose=dict(L={'d': [-10, 470]}, R=TAZA_MANO), face='k_contento')),
                        (l(12)[0], dict(face='k_contento', lean=-6, look=[-20, 0])),
                        (l(12, .45)[0], dict(face='k_chulo', lean=0, pose=dict(L={'d': [220, 40], 'hand': 'fist', 'out': 'out', 'front': 1}, R=TAZA_MANO))),
                        (T['rebote1'], dict(face='k_chulo', pose=dict(L={'d': [-10, 470]}, R=TAZA_MANO), look=[-20, 0])),
                        (T['rebote2'], dict(face='k_sorpresa', look=[-20, 0])),
                        (T['rebote3'], dict(face='k_sorpresa', lean=4, look=[-25, -5])),
                        (T['taza'] - .25, dict(face='k_sorpresa', pose=dict(L={'d': [-10, 470]}, R={'d': [220, 40], 'hand': 'fist', 'prop': 'taza', 'ps': 1.2, 'front': 1}))),
                        (T['taza'], dict(face='k_sorpresa', pose=dict(L={'d': [260, -380], 'hand': 'fist', 'out': 'out', 'front': 1}, R={'d': [260, -380], 'hand': 'fist', 'out': 'out', 'front': 1}), lean=0)),
                        (57.2, dict(face='k_sorpresa', pose=dict(L={'d': [280, -200], 'hand': 'fist', 'out': 'out', 'front': 1}, R={'d': [280, -200], 'hand': 'fist', 'out': 'out', 'front': 1}), look=[-25, 0], lean=0)),
                        (58.4, dict(face='k_rabia', look=[25, 0])),
                        (59.4, dict(face='k_rabia', look=[-25, 5])),
                        (60.0, dict(face='k_sorpresa', look=[0, 0]))],
                habla=[(l(12, .45)[0], l(12)[1])],
                risa=[(l(12)[0] + .1, l(12, .42)[0])]),
    # --- marinero enemigo (17-12): en una balsa junto a las boyas, enseña la red y se ríe de los torpedos enredados (personajes ≥70 %)
    'mr': dict(who='mr', planos=['S09_redes'],
               claves=[(33.8, dict(face='k_chulo', pose=dict(L={'d': [-10, 470]}, R={'d': [300, 160], 'hand': 'fist', 'out': 'out', 'front': 1}), look=[20, 10])),
                       (l(10, .45)[0], dict(face='k_contento', pose=dict(L={'d': [-10, 470]}, R={'d': [260, 220], 'hand': 'fist', 'out': 'out', 'front': 1}), look=[25, 15]))],
               risa=[(l(10, .5)[0], 38.6)]),
    # EL MONTAÑERO (S07, «Verás»): en la orilla de un lago de montaña tira una piedra plana que rebota (corte seco de ida y vuelta)
    'mo': dict(who='mo', planos=['S07_veras'],
               claves=[(25.0, dict(face='k_contento', pose=dict(L={'d': [-10, 470]}, R={'d': [130, 230], 'hand': 'fist', 'out': 'down', 'front': 1}), look=[0, 0])),
                       (25.6, dict(face='k_esfuerzo', pose=dict(L={'d': [90, 300], 'hand': 'fist', 'out': 'out', 'front': 1}, R={'d': [-300, 60], 'hand': 'fist', 'out': 'out'}), look=[10, 10], lean=-9, head=[0, 0, -5])),
                       (26.15, dict(face='k_esfuerzo', pose=dict(L={'d': [-10, 470]}, R={'d': [330, 60], 'hand': 'fist', 'out': 'out', 'front': 1}), look=[20, 10], lean=12, head=[0, 0, 6])),
                       (26.8, dict(face='k_sorpresa', pose=dict(L={'d': [-10, 470]}, R={'d': [300, -40], 'hand': 'fist', 'out': 'out', 'front': 1}), look=[15, -15], lean=4, head=[0, 0, 0])),
                       (27.7, dict(face='k_sorpresa', pose=dict(L={'d': [250, -420], 'hand': 'fist', 'out': 'out', 'front': 1}, R={'d': [250, -420], 'hand': 'fist', 'out': 'out', 'front': 1}), look=[10, -20], lean=0)),
                       (28.8, dict(face='k_contento', pose=dict(L={'d': [250, -420], 'hand': 'fist', 'out': 'out', 'front': 1}, R={'d': [250, -420], 'hand': 'fist', 'out': 'out', 'front': 1}), look=[0, -10])),
                       (29.7, dict(face='k_chulo', pose=dict(L={'d': [-10, 470]}, R={'d': [280, -300], 'hand': 'fist', 'out': 'out', 'front': 1}), look=[15, -15], head=[0, 0, 5])),
                       (30.5, dict(face='k_contento', pose=dict(L={'d': [-10, 470]}, R={'d': [-10, 470]}), look=[0, 0], head=[0, 0, 0]))],
               risa=[(28.8, 29.6)]),
}
ESTADO_PIE = {'noShadow': True}

def estados(nombre):
    A = ACT[nombre]; rnd = random.Random(hash(nombre) % 1000)
    rango = [(a, b) for (n, a, b) in PLANOS if n in A['planos']]
    blinks = []; t = 0.6 + rnd.random()
    while t < TOTAL: blinks.append(t); t += 1.8 + rnd.random() * 2.2
    out = []; st = {}
    claves = sorted(A['claves'], key=lambda c: c[0]); ci = 0
    for f in range(1, F(TOTAL) + 1):
        t = (f - 1) / FPS
        if not any(a - .3 <= t <= b + .3 for a, b in rango): continue
        while ci < len(claves) and claves[ci][0] <= t: st.update(claves[ci][1]); ci += 1
        if not st: st.update(claves[0][1])
        ch = dict(who=A['who'], face=st.get('face', 'k_chulo'), look=list(st.get('look', [0, 0])), pose=st.get('pose', REP),
                  lean=st.get('lean', 0), noShadow=True)
        hd = list(st.get('head', [0, 0, 0]))
        # dibujos a 12 fps (de dos en dos, como la referencia): el estado cambia cada 2 fotogramas
        tq = (f - 1) // 2 * 2 / FPS
        # respiración / balanceo vivo (nunca quieto)
        ch['lean'] = round(ch['lean'] + 1.6 * math.sin(tq * 2.1 + len(nombre)), 1)
        hd[2] = round(hd[2] + 1.8 * math.sin(tq * 1.7 + 1.3 * len(nombre)), 1); hd[1] = round(hd[1] + 4 * math.sin(tq * 2.6), 1)
        for a, b in A.get('habla', []):
            if a <= tq <= b:
                ch['talk'] = round([0.15, 0.9, 0.5, 1.0, 0.3, 0.75][int(tq * 12) % 6] * (0.85 + 0.15 * math.sin(tq * 7)), 2)
                hd[2] = round(hd[2] + 3 * math.sin(tq * 9), 1)
        for a, b in A.get('risa', []):
            if a <= tq <= b:
                ch['face'] = 'k_contento'; ch['talk'] = round(0.7 + 0.3 * math.sin(tq * 30), 2)
                ch['lean'] = round(ch['lean'] - 6 + 3 * math.sin(tq * 24), 1); hd[1] = round(hd[1] - 10 * abs(math.sin(tq * 12)), 1)
        if any(b0 <= t < b0 + 0.1 for b0 in blinks) and ch['face'] not in ('k_esfuerzo',): ch['blink'] = 1
        ch['head'] = hd
        out.append(dict(f=f, ch=ch))
    return out

def plan():
    return dict(fps=FPS, total=TOTAL, frames=F(TOTAL), planos=[dict(n=n, f0=F(a), f1=F(b), t0=a, t1=b) for n, a, b in PLANOS],
                T={k: dict(t=v, f=F(v)) for k, v in T.items()})

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
    ws = palabras(); subs = subtitulos(ws)
    json.dump(dict(tracks={k: estados(k) for k in ACT}), open(os.path.join(out, 'tracks87.json'), 'w', encoding='utf8'), ensure_ascii=False)
    json.dump(dict(palabras=ws, subs=subs), open(os.path.join(out, 'subs87.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=0)
    json.dump(plan(), open(os.path.join(out, 'plan87.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('frames', F(TOTAL), 'subs', len(subs), {k: len(estados(k)) for k in ACT})
