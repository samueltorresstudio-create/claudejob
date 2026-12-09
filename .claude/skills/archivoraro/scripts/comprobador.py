#!/usr/bin/env python3
"""COMPROBADOR OBLIGATORIO antes de entregar cualquier vídeo (regla del usuario, dic-2026).

Uso:
  python3 -I comprobador.py VIDEO.mp4 [--audit auditN.json] [--aprobada audit_aprobada.json] [--out carpeta]

  --audit     datos de planos de engine_3d/pjT/audit_pjT.js (cámara, personajes, caras). Sin él solo se
              hacen las pruebas de imagen y sonido.
  --aprobada  el audit de la versión que el usuario YA aprobó: lista cada tramo donde la cámara ha cambiado.
              Esos cambios NO se entregan sin preguntarle antes (lección del 82).

Qué mira (ERROR = no se entrega; AVISO = míralo y decide):
  IMAGEN   fotogramas sueltos rotos · fotogramas «relleno» (cámara dentro de algo, pared en la cara) ·
           negro fuera del final · imagen congelada
  LUCES    demasiado oscuro · quemado · parpadeos de luz sin corte · personaje sin la luz del sitio
  PLANOS   cámara que atraviesa un personaje / personaje transparente · cabeza o casco cortados ·
           planos vacíos · nadie reconocible · cámara quieta > 3 s · cortes demasiado seguidos
  SUPERPUESTOS  personajes metidos uno dentro de otro · cara del que habla tapada por otro o por un objeto
  BUGS     errores de página · NaN · personajes que se teletransportan · que aparecen/desaparecen sin corte
  LÓGICA   el mismo personaje dos veces · habla alguien que no se ve · salto de eje (izquierda/derecha
           cambiada entre planos) · objetos que flotan sin que nadie los sujete o con la mano tapada ·
           varilla/línea que no pasa por su agujero · personajes flotando o hundidos (raycast al decorado 3D)
  CARAS    cara que se rompe al hablar · transición entre caras rota
  CÁMARA   cambios respecto a la versión aprobada
  ENTREGA  duración, resolución, fps, sonido (sin audio, saturado, muy bajo), peso → versión ligera _VER.mp4

Sale con código 1 si hay algún ERROR. Escribe informe.txt y hoja_fallos.jpg (fotogramas de cada fallo).
"""
import sys, os, json, math, subprocess, argparse
import numpy as np
from PIL import Image, ImageDraw

ap = argparse.ArgumentParser(); ap.add_argument('video'); ap.add_argument('--audit'); ap.add_argument('--aprobada'); ap.add_argument('--out')
ap.add_argument('--sin-ligera', action='store_true'); A = ap.parse_args()
V = A.video; OUT = A.out or os.path.join(os.path.dirname(os.path.abspath(V)), 'comprobador'); os.makedirs(OUT, exist_ok=True)
W, H = 1080, 1920; ERR, AVI = [], []   # (t0, t1, tipo, texto)
def err(t0, t1, k, s): ERR.append((t0, t1, k, s))
def avi(t0, t1, k, s): AVI.append((t0, t1, k, s))
def runs(ts, gap=.12):
    """agrupa instantes en tramos [t0, t1]"""
    out = []
    for t in sorted(ts):
        if out and t - out[-1][1] <= gap: out[-1][1] = t
        else: out.append([t, t])
    return out

# ---------------------------------------------------------------- ENTREGA: datos del archivo
pr = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', V], capture_output=True, text=True).stdout)
vs = [s for s in pr['streams'] if s['codec_type'] == 'video']; au = [s for s in pr['streams'] if s['codec_type'] == 'audio']
DUR = float(pr['format']['duration']); MB = os.path.getsize(V) / 1e6
v0 = vs[0]; FPS = eval(v0['r_frame_rate']); VW, VH = int(v0['width']), int(v0['height'])
if (VW, VH) != (W, H): err(0, 0, 'ENTREGA', f'resolución {VW}x{VH} (debe ser 1080x1920)')
if min(abs(FPS - 30), abs(FPS - 60)) > .01: avi(0, 0, 'ENTREGA', f'{FPS:.2f} fps (lo normal es 30, o 60 si el usuario lo pidió)')
if not au: err(0, 0, 'ENTREGA', 'el vídeo NO tiene sonido')
else:
    vd = subprocess.run(['ffmpeg', '-v', 'info', '-i', V, '-af', 'volumedetect', '-vn', '-f', 'null', '-'], capture_output=True, text=True).stderr
    mx = float(vd.split('max_volume:')[1].split('dB')[0]); mean = float(vd.split('mean_volume:')[1].split('dB')[0])
    if mx > -0.3: avi(0, 0, 'SONIDO', f'pico a {mx:.1f} dB: puede saturar')
    if mean < -30: avi(0, 0, 'SONIDO', f'volumen medio muy bajo ({mean:.1f} dB)')
    ad = float(au[0].get('duration', DUR))
    if abs(ad - DUR) > .3: avi(0, 0, 'SONIDO', f'el audio dura {ad:.2f} s y el vídeo {DUR:.2f} s')

# ---------------------------------------------------------------- IMAGEN y LUCES (todos los fotogramas, en pequeño)
sw, sh = 108, 192
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', V, '-vf', f'scale={sw}:{sh}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, sh, sw, 3).astype(np.float32); NF = len(F)
Y = F @ np.array([.299, .587, .114], np.float32)                     # luminancia
SUB = (slice(int(sh * .62), int(sh * .74)), slice(None))              # franja del subtítulo (se ignora en algunas pruebas)
mask = np.ones((sh, sw), bool); mask[SUB] = False
tf = lambda i: i / FPS
lum = Y[:, mask].mean(1)
d = lambda a, b: np.abs(Y[a][mask] - Y[b][mask]).mean()
dn = [0] + [d(i - 1, i) for i in range(1, NF)]                       # diferencia con el anterior
CUT = set(i for i in range(1, NF) if dn[i] > 22)                      # cortes (aprox.) por imagen
# fotograma suelto: no se parece ni al anterior ni al siguiente, pero esos dos sí entre sí
for i in range(1, NF - 1):
    a, b, c = dn[i], dn[i + 1], d(i - 1, i + 1)
    if min(a, b) > 3.0 * max(c, 2.0) and min(a, b) > 8: err(tf(i), tf(i), 'IMAGEN', f'fotograma suelto roto (difiere {min(a, b):.0f} de sus vecinos)')
# relleno: un solo color ocupa casi toda la imagen y apenas hay bordes (cámara metida en un personaje o en una pared)
q = (F[:, mask] // 32).astype(np.int32); code = q[..., 0] * 64 + q[..., 1] * 8 + q[..., 2]
gy = np.abs(np.diff(Y, axis=1)).mean((1, 2)) + np.abs(np.diff(Y, axis=2)).mean((1, 2))
relleno = []
for i in range(NF):
    if tf(i) > DUR - 1.3: break
    dom = np.bincount(code[i], minlength=512).max() / code.shape[1]
    if dom > .62 and gy[i] < 6 and lum[i] > 25: relleno.append(tf(i))
for t0, t1 in runs(relleno): avi(t0, t1, 'IMAGEN', 'plano «relleno»: casi todo de un color y sin detalle (¿cámara dentro de algo?, ¿plano vacío?)')
# negro fuera del final, congelado
neg = [tf(i) for i in range(NF) if lum[i] < 8 and tf(i) < DUR - 1.3]
for t0, t1 in runs(neg): err(t0, t1, 'IMAGEN', 'imagen en negro fuera del final')
frz = [tf(i) for i in range(1, NF) if dn[i] < .05]
for t0, t1 in runs(frz, 1.5 / FPS):
    if t1 - t0 >= 1.0: avi(t0, t1, 'IMAGEN', f'imagen congelada {t1 - t0:.1f} s (¿render atascado?)')
# luces
osc = [tf(i) for i in range(NF) if 8 <= lum[i] < 30 and tf(i) < DUR - 1.3]
for t0, t1 in runs(osc):
    if t1 - t0 >= .5: avi(t0, t1, 'LUCES', 'demasiado oscuro: no se distingue bien')
burn = (Y[:, mask] >= 250).mean(1)
for t0, t1 in runs([tf(i) for i in range(NF) if burn[i] > .08]):
    if t1 - t0 >= .2: avi(t0, t1, 'LUCES', 'zona quemada (blanco puro) grande; si no es un fogonazo, baja la luz')
flick = []
for i in range(1, NF - 1):
    if i in CUT or i + 1 in CUT: continue
    j = abs(lum[i] - lum[i - 1])
    struct = np.abs((Y[i][mask] - lum[i]) - (Y[i - 1][mask] - lum[i - 1])).mean()
    if j > 10 and struct < j * .6: flick.append(tf(i))
for t0, t1 in runs(flick): avi(t0, t1, 'LUCES', 'salto de luz sin corte (parpadeo); si no es un fogonazo buscado, es un fallo')

# ---------------------------------------------------------------- PLANOS / SUPERPUESTOS / BUGS / LÓGICA / CARAS (con audit)
SHOT_T = []
if A.audit:
    D = json.load(open(A.audit)); R = [r for r in D['rows']]; ST = D['step']
    for e in D.get('pageErrors', []): err(0, 0, 'BUGS', 'error de página: ' + e[:160])
    for r in R:
        if 'err' in r: err(r['tn'], r['tn'], 'BUGS', 'la escena da error: ' + r['err'][:120])
        if any(isinstance(v, float) and math.isnan(v) for v in r['cam']): err(r['tn'], r['tn'], 'BUGS', 'cámara con NaN')
    vis = lambda b: b and b[2] > 0 and b[0] < W and b[3] > 0 and b[1] < H
    def frac(b):   # fracción de la caja dentro de la pantalla
        if not b: return 0
        a = max(1, (b[2] - b[0]) * (b[3] - b[1])); return max(0, min(b[2], W) - max(b[0], 0)) * max(0, min(b[3], H) - max(b[1], 0)) / a
    def inter(a, b):
        return max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(0, min(a[3], b[3]) - max(a[1], b[1]))
    # cortes de cámara (salto de posición o de mirada en un paso)
    cuts = []   # corte = salto mucho mayor que el movimiento de los pasos vecinos (un vuelo rápido no es un corte)
    mvv = [0] + [math.dist(R[i - 1]['cam'][:3], R[i]['cam'][:3]) + .3 * math.dist(R[i - 1]['cam'][3:6], R[i]['cam'][3:6]) for i in range(1, len(R))]
    for i in range(1, len(R)):
        nb = max(mvv[i - 1] if i > 1 else 0, mvv[i + 1] if i + 1 < len(R) else 0)
        if mvv[i] > .3 and mvv[i] > 4 * nb: cuts.append(R[i]['tn'])
    SHOT_T = cuts
    for a, b in zip(cuts, cuts[1:]):
        if b - a < .45: avi(a, b, 'PLANOS', f'dos cortes en {b - a:.2f} s: plano demasiado corto (parece un salto)')
    G = {k: [] for k in ['fant', 'cab', 'lado', 'vacio', 'lejos', 'dentro', 'tapa', 'tapa2', 'dos', 'off', 'tele', 'pop']}
    for i, r in enumerate(R):
        t = r['tn']; on = [c for c in r['ch'] if vis(c.get('hb')) and frac(c['hb']) > .25 and not c.get('prop')]
        for c in r['ch']:
            if not vis(c.get('bb')): continue
            if c['op'] < .95 or c['d'] < .9: G['fant'].append((t, c['who']))
            hb = c.get('hb')
            if hb and vis(hb) and not c.get('prop'):
                hh = hb[3] - hb[1]
                if hb[1] < -.04 * hh and hb[3] > .06 * H and hh > .05 * H: G['cab'].append((t, c['who']))
                fx = frac(hb)
                if .12 < fx < .8 and (hb[0] < 0 or hb[2] > W) and hb[1] >= 0: G['lado'].append((t, c['who'], c['talk']))
        fxo = [b for b in r['fx'] if vis(b)]
        if not on and not [b for b in fxo if (b[2] - b[0]) * (b[3] - b[1]) > .02 * W * H]: G['vacio'].append(t)
        elif on and max(c['hb'][3] - c['hb'][1] for c in on) < .03 * H and not fxo: G['lejos'].append(t)
        whos = [c['who'] for c in r['ch'] if vis(c.get('bb'))]
        for w in set(whos):
            if whos.count(w) > 1 and w not in ('extra', '?'): G['dos'].append((t, w))
        for a in r['ch']:
            for b in r['ch']:
                if a is b or 'f' not in a or 'f' not in b: continue
                if a.get('prop') or b.get('prop'): continue
                if a['who'] < b['who'] and math.dist([a['f'][0], a['f'][2]], [b['f'][0], b['f'][2]]) < .32 and abs(a['f'][1] - b['f'][1]) < .5 and vis(a.get('bb')) and vis(b.get('bb')):
                    G['dentro'].append((t, a['who'] + '+' + b['who']))
            hb = a.get('hb')
            if a.get('prop') or not (hb and vis(hb)): continue
            ah = max(1, (hb[2] - hb[0]) * (hb[3] - hb[1]))
            front = [b.get('bb') for b in r['ch'] if b is not a and b.get('bb') and b['z'] < a['z'] - .05] + [b.get('hb') for b in r['ch'] if b is not a and b.get('hb') and b['z'] < a['z'] - .05]
            cov = max([inter(hb, f) / ah for f in front if f] + [0]); covfx = max([inter(hb, f) / ah for f in fxo] + [0])
            if a['talk'] and (covfx > .35 or cov > .6): G['tapa'].append((t, a['who'], 'un objeto' if covfx >= cov else 'otro personaje'))
            elif a['talk'] and cov > .35: G['tapa2'].append((t, a['who']))
            elif covfx > .5: G['tapa2'].append((t, a['who']))
            if a['talk'] and not vis(hb): G['off'].append((t, a['who']))
        if i:   # teletransporte / aparecer-desaparecer sin corte
            p = {c['id']: c for c in R[i - 1]['ch']}; cut = t in cuts
            for c in r['ch']:
                o = p.get(c['id'])
                if o and 'f' in c and 'f' in o and not cut and math.dist(c['f'], o['f']) > .6 * ST * 30 and vis(c.get('bb')): G['tele'].append((t, c['who']))
            if not cut:
                inside = lambda c: c.get('bb') and c['bb'][0] > 20 and c['bb'][2] < W - 20 and c['bb'][1] > 20 and c['bb'][3] < H - 20 and c['op'] > .9
                now = {c['id']: c for c in r['ch'] if c.get('bb')}; was = {c['id']: c for c in R[i - 1]['ch'] if c.get('bb')}
                for w in set(now) ^ set(was):
                    c = now.get(w) or was.get(w)
                    if inside(c): G['pop'].append((t, w))
    def rep(key, fn, minlen=0.0, gap=.12):
        by = {}
        for x in G[key]:
            if isinstance(x, tuple): by.setdefault(x[1:], []).append(x[0])
            else: by.setdefault((), []).append(x)
        for k, ts in by.items():
            for t0, t1 in runs(ts, gap):
                if t1 - t0 + ST >= minlen: fn(t0, t1, k)
    rep('fant', lambda a, b, k: err(a, b, 'PLANOS', f'la cámara atraviesa a {k[0]} (sale transparente/fantasma)'))
    rep('cab', lambda a, b, k: err(a, b, 'PLANOS', f'cabeza/casco de {k[0]} cortado por arriba'), minlen=2 / 30)
    rep('lado', lambda a, b, k: (err if k[1] else avi)(a, b, 'PLANOS', f'cara de {k[0]} cortada por el lado' + (' MIENTRAS HABLA' if k[1] else '')), minlen=.25)
    rep('vacio', lambda a, b, k: err(a, b, 'PLANOS', f'plano vacío {b - a + ST:.1f} s (no se ve a nadie)'), minlen=1.0)
    rep('lejos', lambda a, b, k: avi(a, b, 'PLANOS', f'{b - a + ST:.1f} s sin nadie reconocible (todos diminutos)'), minlen=1.5)
    rep('dentro', lambda a, b, k: err(a, b, 'SUPERPUESTOS', f'{k[0]}: uno metido dentro del otro'), minlen=.1)
    rep('tapa', lambda a, b, k: err(a, b, 'SUPERPUESTOS', f'la cara de {k[0]} queda tapada por {k[1]} mientras habla'), minlen=.2)
    rep('tapa2', lambda a, b, k: avi(a, b, 'SUPERPUESTOS', f'la cara de {k[0]} queda medio tapada'), minlen=.3)
    rep('dos', lambda a, b, k: err(a, b, 'LÓGICA', f'{k[0]} sale DOS veces a la vez'))
    rep('off', lambda a, b, k: avi(a, b, 'LÓGICA', f'{k[0]} habla y no se le ve (¿a propósito?)'), minlen=.7)
    rep('tele', lambda a, b, k: err(a, b, 'BUGS', f'{k[0]} se teletransporta sin corte'))
    rep('pop', lambda a, b, k: err(a, b, 'BUGS', f'{k[0]} aparece/desaparece de golpe en mitad del plano'))
    # ---- LÓGICA física: objetos sujetos, varilla por el agujero, pies en el suelo (marcas data-held / data-rod / data-hole y raycast) ----
    G2 = {'flota': [], 'mano': [], 'aguj': [], 'aire': [], 'aire2': [], 'hund': [], 'sub': [], 'sube': [], 'encima': []}
    for r in R:
        t = r['tn']
        for h in r.get('held', []):
            who, x, y, dd, hr, hv = (h + [0, 0, 0, 0])[:6]
            if not (0 <= x <= W and 0 <= y <= H): continue
            if len(h) >= 9 and h[6] >= 0:   # auditoría nueva: mano contra el contorno del objeto
                db, hr2, hv2 = h[6:9]
                if db > max(1.0 * hr2, 12): G2['flota'].append((t, who))
                elif hv2 < .3: G2['mano'].append((t, who))
                continue
            if dd < 0 or dd > max(2.2 * hr, 25): G2['flota'].append((t, who))
            elif hv < .3: G2['mano'].append((t, who))
        for rod in r.get('rods', []):
            name, ax, ay, bx, by, grp = rod
            L2 = math.hypot(bx - ax, by - ay) or 1
            for hn, hx, hy, hrr, hg in r.get('holes', []):
                if hg != grp or not (0 <= hx <= W and 0 <= hy <= H): continue
                dist = abs((bx - ax) * (ay - hy) - (ax - hx) * (by - ay)) / L2
                if dist > max(1.3 * hrr, 6): G2['aguj'].append((t, name, hn))
        if D.get('ground'):
            props = [c for c in r['ch'] if c.get('prop') and c.get('f')]
            for c in r['ch']:
                if c.get('prop') or c.get('gy') is None or not vis(c.get('bb')) or frac(c['bb']) < .3: continue
                gap = c['f'][1] - c['gy']
                under = [p for p in props if math.dist([p['f'][0], p['f'][2]], [c['f'][0], c['f'][2]]) < .4 and p['f'][1] < c['f'][1] + .05]
                bb = c['bb']; hgt = bb[3] - bb[1]; pies = bb[3] < H - 4   # pies dentro del encuadre
                pb = under[0].get('bb') if under else None
                # en pantalla: los pies quedan claramente por encima de la cara de arriba del objeto que pisa (aunque el 3D diga otra cosa)
                if under and pies and pb and bb[3] < pb[1] - max(8, .03 * hgt): G2['sube'].append((t, c['who'], under[0]['who']))
                elif gap > .06 and under: G2['sub'].append((t, c['who'], under[0]['who']))
                elif gap > .06: G2['aire' if pies else 'aire2'].append((t, c['who']))
                elif -.30 < gap < -.10: G2['hund'].append((t, c['who']))   # < -.30: el rayo dio en algo de encima (banco, saco), no es el suelo
        # personaje que en pantalla parece estar de pie ENCIMA de otro (sus pies caen sobre la cabeza/cuerpo del que está delante)
        cs = [c for c in r['ch'] if not c.get('prop') and c.get('bb') and c.get('hb') and vis(c['bb'])]
        for PA in cs:
            ax, ay = (PA['hb'][0] + PA['hb'][2]) / 2, PA['bb'][3]     # x de las piernas = centro de la cabeza (el bb incluye brazos y objetos)
            if ay >= H - 4: continue
            for PB in cs:
                if PB is PA or PA['z'] > PB['z'] + 1.0: continue   # si está mucho más lejos queda tapado detrás; si no, en pantalla parece que lo pisa
                x0, y0, x1, y1 = PB['bb']; hy0 = PB['hb'][1]
                if x0 + .15 * (x1 - x0) < ax < x1 - .15 * (x1 - x0) and hy0 - .08 * (y1 - y0) < ay < (hy0 + y1) / 2: G2['encima'].append((t, PA['who'], PB['who']))
    G.update(G2)
    rep('flota', lambda a, b, k: err(a, b, 'LÓGICA', f'lo que sujeta {k[0]} está lejos de su mano: FLOTA sin que nadie lo sujete'), minlen=.1)
    rep('mano', lambda a, b, k: err(a, b, 'LÓGICA', f'{k[0]} sujeta algo con una mano que NO se ve (tapada): parece que flota'), minlen=.2)
    rep('aguj', lambda a, b, k: err(a, b, 'LÓGICA', f'{k[0]} no pasa por el agujero de la {k[1]}: entra por otro sitio'), minlen=.1)
    rep('aire', lambda a, b, k: err(a, b, 'LÓGICA', f'{k[0]} FLOTA: tiene los pies en el aire'), minlen=.2)
    rep('encima', lambda a, b, k: err(a, b, 'LÓGICA', f'{k[0]} parece estar de pie ENCIMA de {k[1]} (sus pies caen sobre él en pantalla)'), minlen=.3)
    rep('aire2', lambda a, b, k: avi(a, b, 'LÓGICA', f'{k[0]} está más alto que el suelo (pies fuera de plano): comprueba que pisa algo'), minlen=.3)
    rep('sube', lambda a, b, k: err(a, b, 'LÓGICA', f'{k[0]} FLOTA por encima de «{k[1]}»: los pies no tocan el objeto'), minlen=.2)
    rep('hund', lambda a, b, k: avi(a, b, 'LÓGICA', f'{k[0]} tiene los pies hundidos en el suelo/objeto'), minlen=.3)
    rep('sub', lambda a, b, k: avi(a, b, 'LÓGICA', f'{k[0]} está por encima del suelo sobre «{k[1]}» (dibujo 2D): comprueba que lo pisa de verdad'), minlen=.3)
    # cámara quieta > 3 s
    still = []
    for i in range(len(R)):
        j = i + int(round(3 / ST))
        if j >= len(R): break
        a, b = R[i]['cam'], R[j]['cam']
        if math.dist(a[:3], b[:3]) < .12 and math.dist(a[3:6], b[3:6]) < .25 and abs(a[6] - b[6]) < 1.5: still.append(R[i]['tn'])
    for t0, t1 in runs(still, ST * 1.5): avi(t0, t1 + 3, 'PLANOS', 'cámara quieta más de 3 s (regla: nada quieto más de 3 s)')
    # salto de eje: mismos dos personajes en planos seguidos con el orden izquierda/derecha cambiado
    def order(r):
        cs = sorted([c for c in r['ch'] if vis(c.get('hb')) and frac(c['hb']) > .5], key=lambda c: (c['hb'][0] + c['hb'][2]) / 2)
        return [c['who'] for c in cs]
    bounds = [0] + cuts + [D['total']]
    for k in range(1, len(bounds) - 1):
        ra = [r for r in R if bounds[k - 1] <= r['tn'] < bounds[k]]; rb = [r for r in R if bounds[k] <= r['tn'] < bounds[k + 1]]
        if not ra or not rb: continue
        oa, ob = order(ra[-1]), order(rb[0]); com = [w for w in oa if w in ob]
        if len(com) >= 2 and [w for w in ob if w in com] != com: avi(bounds[k], bounds[k], 'LÓGICA', f'salto de eje: {com[0]} y {com[1]} cambian de lado en el corte')
    # caras: quieta vs hablando (la parte de los ojos no debe cambiar) y transición a mitad
    def img(p, n=96):
        try: return np.asarray(Image.open(p).convert('L').resize((n, n)), np.float32)
        except Exception: return None
    for s in D.get('faceShots', []):
        I = [img(p) for p in s['imgs']]
        if any(x is None for x in I[:2]): continue
        eyes = slice(15, 55)
        if '|habla' in s['k'] and '|de:' not in s['k']:
            dd = np.abs(I[0][eyes] - I[1][eyes]).mean()
            if dd > 9: err(s['ts'][0], s['ts'][0], 'CARAS', f'la cara {s["k"].split("|")[0]} cambia los OJOS al hablar (se rompe): {dd:.0f}')
        if '|de:' in s['k'] and len(I) > 2 and I[2] is not None:
            a, m, b = I[0][eyes], I[1][eyes], I[2][eyes]; ab = np.abs(a - b).mean()
            if min(np.abs(m - a).mean(), np.abs(m - b).mean()) > ab * .9 + 8: err(s['ts'][0], s['ts'][0], 'CARAS', f'transición {s["k"]} rota a mitad')
    # hoja de caras: cada cara usada, quieta | hablando o a mitad de transición | cara de origen → mírala entera
    FS = D.get('faceShots', [])
    if FS:
        cw = 150; cols = 4; rows = math.ceil(len(FS) / cols); C = Image.new('RGB', (cols * (3 * cw + 20), rows * (cw + 28)), 'white'); dr = ImageDraw.Draw(C)
        for n, s in enumerate(FS):
            x, y = (n % cols) * (3 * cw + 20), (n // cols) * (cw + 28); dr.text((x + 3, y + 2), (s['k'] + f"  {s['ts'][0]}s")[:60], fill='black')
            for j, p in enumerate(s['imgs'][:3]):
                try: C.paste(Image.open(p).convert('RGB').resize((cw, cw)), (x + j * cw, y + 26))
                except Exception: pass
        C.save(os.path.join(OUT, 'hoja_caras.jpg'), quality=85)
    # personaje sin la luz del sitio: cabeza mucho más clara que lo que la rodea en escena oscura
    lz = []
    for r in R:
        i = int(round(r['tn'] * FPS))
        if i >= NF: break
        for c in r['ch']:
            hb = c.get('hb')
            if c.get('prop') or not (hb and frac(hb) > .8 and (hb[3] - hb[1]) > .04 * H): continue
            x0, y0, x1, y1 = [int(v * sw / W) if k % 2 == 0 else int(v * sh / H) for k, v in enumerate(hb)]
            x0, x1, y0, y1 = max(0, x0), min(sw, x1), max(0, y0), min(sh, y1)
            if x1 - x0 < 3 or y1 - y0 < 3: continue
            head = Y[i, y0:y1, x0:x1].mean(); pad = max(3, (x1 - x0) // 2)
            ring = Y[i, max(0, y0 - pad):min(sh, y1 + pad), max(0, x0 - pad):min(sw, x1 + pad)]
            bg = (ring.sum() - Y[i, y0:y1, x0:x1].sum()) / max(1, ring.size - (y1 - y0) * (x1 - x0))
            if bg < 55 and head > 2.6 * max(bg, 12): lz.append((r['tn'], c['who']))
    G['luz'] = lz; rep('luz', lambda a, b, k: avi(a, b, 'LUCES', f'{k[0]} brilla mucho más que el sitio (¿sin la luz de la escena?)'), minlen=.5, gap=.3)
    # cambios respecto a la versión aprobada
    if A.aprobada:
        P = json.load(open(A.aprobada)); pm = {round(r['tn'], 2): r['cam'] for r in P['rows']}; ch = []
        for r in R:
            o = pm.get(round(r['tn'], 2))
            if o and (math.dist(o[:3], r['cam'][:3]) > .15 or math.dist(o[3:6], r['cam'][3:6]) > .4 or abs(o[6] - r['cam'][6]) > 2): ch.append(r['tn'])
        for t0, t1 in runs(ch, ST * 2): err(t0, t1, 'CÁMARA', 'la cámara es distinta de la versión APROBADA: no se entrega sin preguntar al usuario')

# ---------------------------------------------------------------- versión ligera para el móvil
LIG = None
if not A.sin_ligera:
    LIG = V.replace('.mp4', '_VER.mp4') if not V.endswith('_VER.mp4') else None
    if LIG and (not os.path.exists(LIG) or os.path.getmtime(LIG) < os.path.getmtime(V)):
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', V, '-vf', 'scale=720:1280', '-c:v', 'libx264', '-b:v', '2000k', '-maxrate', '2500k', '-bufsize', '5000k',
                        '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', LIG], check=True)

# ---------------------------------------------------------------- informe y hoja de fallos
ERR.sort(); AVI.sort()
L = [f'COMPROBADOR · {os.path.basename(V)} · {DUR:.2f} s · {VW}x{VH} · {FPS:.0f} fps · {MB:.0f} MB' + (f' · ligera: {os.path.basename(LIG)}' if LIG else ''),
     f'{len(ERR)} ERRORES · {len(AVI)} AVISOS', '']
for name, X in (('ERRORES (no se entrega así)', ERR), ('AVISOS (míralos uno a uno)', AVI)):
    L.append(name + ':')
    for t0, t1, k, s in X: L.append(f'  {t0:6.2f}' + (f'–{t1:6.2f}' if t1 - t0 > .05 else '        ') + f' s  [{k}] {s}')
    L.append('')
L += ['A MANO (lo que el programa no puede saber):', '  · ¿lo que dice la voz se ve a la vez? (cada palabra fuerte, literal)', '  · ¿la historia tiene lógica? quién ve a quién, dónde está cada objeto, que no se contradiga',
      '  · ¿he cambiado algo que el usuario ya había visto y no pidió cambiar? → preguntar con antes/después', '  · revision_final.py: mira TODAS las hojas']
open(os.path.join(OUT, 'informe.txt'), 'w').write('\n'.join(L)); print('\n'.join(L))
marks = [(a, k, s) for a, b, k, s in ERR + AVI if a > 0 or b > 0][:48]
if marks:
    tw, th = 216, 384; cols = 8; rows = math.ceil(len(marks) / cols); C = Image.new('RGB', (cols * tw, rows * (th + 30)), 'white'); dr = ImageDraw.Draw(C)
    for n, (t, k, s) in enumerate(marks):
        fn = os.path.join(OUT, '_f.jpg'); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{t:.3f}', '-i', V, '-frames:v', '1', '-vf', f'scale={tw}:{th}', fn])
        x, y = (n % cols) * tw, (n // cols) * (th + 30)
        try: C.paste(Image.open(fn), (x, y + 30))
        except Exception: pass
        dr.text((x + 3, y + 2), f'{t:.2f}s {k}', fill='red' if any(e[0] == t and e[2] == k for e in ERR) else 'black'); dr.text((x + 3, y + 15), s[:34], fill='black')
    C.save(os.path.join(OUT, 'hoja_fallos.jpg'), quality=85); os.path.exists(os.path.join(OUT, '_f.jpg')) and os.remove(os.path.join(OUT, '_f.jpg'))
sys.exit(1 if ERR else 0)
