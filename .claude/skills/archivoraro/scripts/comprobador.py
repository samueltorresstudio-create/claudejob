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
  (11-12) SUELO     formas grises lisas en el suelo: algo que se transparenta a través del suelo / sombra rara
          IMAGEN+   franjas negras en los bordes · tirones (fotograma repetido) · manchas negras macizas · imagen borrosa
          PLANOS+   más de 2 cortes de cámara (regla del canal)
          SUBTÍTULOS  tramos sin subtítulo · subtítulos que no son blancos
          SONIDO+   silencios largos en mitad del vídeo
          ENTREGA+  falta el _SUBIR, pesa demasiado o es viejo · duración rara

  (28-12) LUCES+  la luz cambia en un solo fotograma con la misma escena
          --escena  piernas en X · dentro de un vehículo · objeto pegado a la cara sin mano · herramienta fuera de cuadro · objetos ya puestos · vídeo viejo
          PISTAS+   salto = paso aislado, y aparecer solo cuenta si se ve la cabeza (menos falsas alarmas)

Sale con código 1 si hay algún ERROR. Escribe informe.txt y hoja_fallos.jpg (fotogramas de cada fallo).
"""
import sys, os, json, math, subprocess, argparse
import numpy as np
from PIL import Image, ImageDraw

ap = argparse.ArgumentParser(); ap.add_argument('video'); ap.add_argument('--audit'); ap.add_argument('--aprobada'); ap.add_argument('--out')
ap.add_argument('--sin-ligera', action='store_true'); ap.add_argument('--pistas'); ap.add_argument('--revision'); ap.add_argument('--escena', help='fV.json del render (personajes PJN): pruebas_escena.py')
ap.add_argument('--no-duracion', action='store_true', help='solo para bocetos/pruebas sueltas, nunca para el vídeo final'); A = ap.parse_args()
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
# (28-12, 105) lo mismo con la cámara en marcha: el salto de entrada y el de salida son mucho mayores que los de alrededor (la cámara roza una pared o un techo)
for i in range(2, NF - 2):
    a, b, ve = dn[i], dn[i + 1], max(dn[i - 1], dn[i + 2], 3)
    if min(a, b) > 2 * ve and min(a, b) > 20 and d(i - 1, i + 1) < .7 * min(a, b): err(tf(i), tf(i), 'IMAGEN', f'fotograma suelto roto (difiere {min(a, b):.0f} de sus vecinos): ¿la cámara atraviesa algo?')
# relleno: un solo color ocupa casi toda la imagen y apenas hay bordes (cámara metida en un personaje o en una pared)
q = (F[:, mask] // 32).astype(np.int32); code = q[..., 0] * 64 + q[..., 1] * 8 + q[..., 2]
gy = np.abs(np.diff(Y, axis=1)).mean((1, 2)) + np.abs(np.diff(Y, axis=2)).mean((1, 2))
relleno = []
for i in range(NF):
    if tf(i) > DUR - 1.3: break
    dom = np.bincount(code[i], minlength=512).max() / code.shape[1]
    if dom > .62 and gy[i] < 6 and lum[i] > 25: relleno.append(tf(i))
# (28-12, 105) un poste o una pared tapa la cámara UN fotograma al pasar: el detalle se hunde y vuelve
for i in range(2, NF - 2):
    if min(gy[i - 1], gy[i + 1]) > 15 and gy[i] < .45 * min(gy[i - 1], gy[i + 1]): err(tf(i), tf(i), 'IMAGEN', 'fotograma suelto tapado: la cámara pasa pegada a un poste, una pared o un techo')
for t0, t1 in runs(relleno): avi(t0, t1, 'IMAGEN', 'plano «relleno»: casi todo de un color y sin detalle (¿cámara dentro de algo?, ¿plano vacío?)')
# negro fuera del final, congelado
neg = [tf(i) for i in range(NF) if lum[i] < 8 and tf(i) < DUR - 1.3]
for t0, t1 in runs(neg): err(t0, t1, 'IMAGEN', 'imagen en negro fuera del final')
# fotograma en blanco (107: la cámara rozaba el canto de una pared al cambiar de sala y nadie lo veía)
_bl = (Y > 240).reshape(NF, -1).mean(1)
for t0, t1 in runs([tf(i) for i in range(NF) if _bl[i] > .35 and (_bl[i] > 2 * np.median(_bl[max(0, i - 15):i + 16]) + .1)]): err(t0, t1, 'IMAGEN', 'fotograma casi en blanco: la cámara roza una pared o entra en ella')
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

# Q9 (28-12-2026, el usuario: «todos los fallos que corregimos se añaden al comprobador») LUZ QUE CAMBIA EN UN SOLO FOTOGRAMA con la misma
# escena delante (105: al entrar y salir del recuerdo). Un corte cambia el dibujo; esto deja el dibujo y cambia la luz.
def igual(i):
    a, b = Y[i - 1][mask] - lum[i - 1], Y[i][mask] - lum[i]; return float((a * b).sum() / (math.sqrt((a * a).sum() * (b * b).sum()) + 1e-6))
for i in range(2, NF - 2):
    if abs(lum[i] - lum[i - 1]) > 12 and dn[i] > 3 * max(dn[i - 1], dn[i + 1], 2) and igual(i) > .55: err(tf(i), tf(i), 'LUCES', f'la luz cambia de golpe en un solo fotograma ({lum[i - 1]:.0f} → {lum[i]:.0f}) con la misma escena: que tarde 6–8 fotogramas')
# ---------------------------------------------------------------- PRUEBAS NUEVAS (11-12-2026, el usuario: «añade al comprobador todo tipo de errores»)
# SUELO: formas grandes grises, lisas y sombreadas en la mitad de abajo, más oscuras que la nieve/suelo de alrededor → algo que se
# TRANSPARENTA a través del suelo (lección del 84: rocas/colinas gigantes que se veían a través de la nieve) o una sombra/forma rara.
def ghost(y):
    y0 = int(sh * .5); reg = y[y0:]; s0, s1 = int(sh * .62) - y0, int(sh * .76) - y0
    gx = np.zeros_like(reg); gx[:, 1:-1] = np.abs(reg[:, 2:] - reg[:, :-2]) / 2; gz = np.zeros_like(reg); gz[1:-1] = np.abs(reg[2:] - reg[:-2]) / 2
    g = np.maximum(gx, gz); hh = np.bincount(np.clip(reg, 0, 255).astype(int).ravel() // 4, minlength=64); mode = hh.argmax() * 4 + 2
    if mode < 150: return 0, 0
    m = (g < 5) & (reg < mode - 25) & (reg > mode - 140); m[s0:s1] = False
    seen = np.zeros_like(m); best = (0, 0); RR, CC = m.shape
    for r0 in range(RR):
        for c0 in range(CC):
            if m[r0, c0] and not seen[r0, c0]:
                st = [(r0, c0)]; seen[r0, c0] = 1; px = []
                while st:
                    a, b = st.pop(); px.append(reg[a, b])
                    for da, db in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        x, z = a + da, b + db
                        if 0 <= x < RR and 0 <= z < CC and m[x, z] and not seen[x, z]: seen[x, z] = 1; st.append((x, z))
                if len(px) > best[0]: best = (len(px), float(np.ptp(px)))
    return best[0] / (sw * sh), best[1]
stp = max(1, int(round(FPS / 4))); gh = []
for i in range(0, NF, stp):
    a, rg = ghost(Y[i])
    if a > .025 and rg >= 35: gh.append(tf(i))
for t0, t1 in runs(gh, .3):
    if t1 - t0 >= .45: avi(t0, t1, 'SUELO', 'forma grande gris y lisa en el suelo: ¿se TRANSPARENTA algo a través del suelo? ¿sombra o mancha rara? Míralo a tamaño real')
# BORDES: franjas negras en los lados (vídeo mal escalado / encuadre roto)
def _band(y):   # franja negra FINA en algún borde (no la mira ni un fundido: justo dentro del borde hay imagen)
    for e, inn in ((y[:, :2], y[:, 5:12]), (y[:, -2:], y[:, -12:-5]), (y[:2], y[5:12]), (y[-2:], y[-12:-5])):
        if e.mean() < 8 and inn.mean() > 45: return True
    return False
bord = [tf(i) for i in range(NF) if lum[i] > 40 and _band(Y[i])]
for t0, t1 in runs(bord):
    if t1 - t0 >= .3: err(t0, t1, 'IMAGEN', 'franja negra en un borde de la imagen (¿mal escalado o recortado?)')
# TIRÓN: fotograma repetido en mitad de un movimiento (se ve un saltito)
tir = [tf(i) for i in range(2, NF - 1) if dn[i] < .05 and dn[i - 1] > 1.5 and dn[i + 1] > 1.5]
for t0, t1 in runs(tir, .5): avi(t0, t1, 'IMAGEN', 'tirón: fotograma repetido en mitad del movimiento (¿falta un fotograma del render?)')
# AGUJERO NEGRO: mancha negra maciza grande en una escena clara (textura que falta, hueco en el decorado, cámara dentro de algo)
blk = Y[:, :sh // 6 * 6, :sw // 6 * 6].reshape(NF, sh // 6, 6, sw // 6, 6).max((2, 4))   # bloques 6x6 TODO negro puro (no el contorno de tinta, que es #1a1210)
hole = [tf(i) for i in range(NF) if lum[i] > 90 and (blk[i] < 9).mean() > .02 and tf(i) < DUR - 1.3]
for t0, t1 in runs(hole):
    if t1 - t0 >= .2: avi(t0, t1, 'IMAGEN', 'mancha negra maciza en escena clara (¿textura que falta? ¿agujero en el decorado?)')
# BORROSA: mucho menos detalle que el resto del vídeo durante más de 1 s (desenfoque exagerado, cámara pegada a algo)
gmed = float(np.median(gy)); blur = [tf(i) for i in range(NF) if lum[i] > 40 and gy[i] < .3 * gmed and tf(i) < DUR - 1.3]
for t0, t1 in runs(blur):
    if t1 - t0 >= 1.0: avi(t0, t1, 'IMAGEN', 'imagen borrosa / sin detalle más de 1 s')
# CORTES por imagen: regla del canal, máximo 2 (más los que el usuario autorice)
# corte = salto grande entre dos fotogramas quietos (un vuelo rápido cambia mucho en TODOS los fotogramas, un corte solo en uno)
dd2 = lambda a, b: np.abs(Y[a] - Y[b]).mean()
cuts_img = [tf(i) for i in range(2, NF - 1) if dn[i] > 22 and dd2(i, i + 1) < 8 and dd2(i - 1, i - 2) < 8 and lum[i] > 20 and lum[i - 1] > 20]
if len(cuts_img) > 2: avi(0, 0, 'PLANOS', f'{len(cuts_img)} cortes de cámara ({", ".join(f"{t:.1f}" for t in cuts_img)} s): la regla es máximo 2 salvo los que autorice el usuario')
# SUBTÍTULOS: que haya (texto blanco con borde oscuro en la franja) y que sean BLANCOS
band = F[:, SUB[0], :, :]; bY = Y[:, SUB[0], :]; sat = band.max(3) - band.min(3)
white = ((bY > 232) & (sat < 25)).mean((1, 2)); dark = (bY < 45).mean((1, 2)); colr = ((bY > 120) & (sat > 90)).mean((1, 2))
nosub = [tf(i) for i in range(NF) if not (white[i] > .01 and dark[i] > .01) and .5 < tf(i) < DUR - 1.0]
for t0, t1 in runs(nosub, .2):
    if t1 - t0 >= 1.5: avi(t0, t1, 'SUBTÍTULOS', f'{t1 - t0:.1f} s sin subtítulo (¿se ha perdido el texto? ¿la voz habla y no se escribe?)')
colsub = [tf(i) for i in range(NF) if colr[i] > .02 and white[i] < .005]
for t0, t1 in runs(colsub, .2):
    if t1 - t0 >= .5: avi(t0, t1, 'SUBTÍTULOS', 'subtítulo de color: la regla es subtítulos BLANCOS')
# SONIDO: silencios largos en mitad del vídeo (voz que se corta, audio que falta)
if au:
    sd = subprocess.run(['ffmpeg', '-v', 'info', '-i', V, '-af', 'silencedetect=n=-45dB:d=1.0', '-vn', '-f', 'null', '-'], capture_output=True, text=True).stderr
    st_ = [float(x.split('silence_start:')[1].split()[0]) for x in sd.splitlines() if 'silence_start:' in x]
    en_ = [float(x.split('silence_end:')[1].split()[0]) for x in sd.splitlines() if 'silence_end:' in x]
    for a, b in zip(st_, en_ + [DUR] * (len(st_) - len(en_))):
        if a > .3 and b < DUR - .5: avi(a, b, 'SONIDO', f'silencio de {b - a:.1f} s en mitad del vídeo (¿se corta la voz o falta audio?)')
# ENTREGA: los tres archivos (_VER ligero, _SUBIR ≈35 MB, completo), duración razonable
if not V.endswith(('_VER.mp4', '_SUBIR.mp4')):
    sub_ = V.replace('.mp4', '_SUBIR.mp4')
    if not os.path.exists(sub_): avi(0, 0, 'ENTREGA', 'falta el _SUBIR.mp4 (regla: entregar _VER, _SUBIR y el completo)')
    elif os.path.getsize(sub_) / 1e6 > 50: avi(0, 0, 'ENTREGA', f'el _SUBIR pesa {os.path.getsize(sub_) / 1e6:.0f} MB (debe rondar 35)')
    elif os.path.getmtime(sub_) < os.path.getmtime(V): avi(0, 0, 'ENTREGA', 'el _SUBIR es más viejo que el vídeo completo: vuelve a sacarlo')
# ================================================================ QUEJAS DEL USUARIO convertidas en pruebas (15-12-2026,
# el usuario: «cada queja que te di y te dije que corrigieras, añádelas al comprobador para no volver a cometer esos errores»)
# Calibradas con las versiones viejas del 86 que tenían esos fallos (782d49f, e31715a) y con la v14 que está bien.
# Q1 DURACIÓN (02-01-2027: «no pasa nada si un vídeo dura 50 segundos… que dure entre 55-65»; anula la de 61–71 del 14-12)
if not A.no_duracion and not (50.0 <= DUR <= 66.0): err(0, 0, 'ENTREGA', f'dura {DUR:.2f} s: tiene que estar entre 55 y 65 s (50 también vale, regla del usuario)')
# Q2 ESCENA PARADA (86: «al final se queda parado 9 s en la misma escena sin que pase nada», «el personaje está quieto como 5 s»;
#    84: «muy parado, aburrido»): movimiento medio en ventanas de 1 s (sin la franja del subtítulo)
mov = np.convolve(np.array(dn, np.float32), np.ones(int(FPS)) / int(FPS), 'same')
par = [tf(i) for i in range(NF) if mov[i] < .6 and .5 < tf(i) < DUR - .5]
for t0, t1 in runs(par, 2 / FPS):
    if t1 - t0 >= 1.0: err(t0, t1, 'PARADO', f'{t1 - t0:.1f} s casi sin movimiento: escena parada (nada quieto más de 1 s)')
casi = [tf(i) for i in range(NF) if mov[i] < 1.0 and .5 < tf(i) < DUR - .5]
for t0, t1 in runs(casi, 2 / FPS):
    if t1 - t0 >= 2.0: avi(t0, t1, 'PARADO', f'{t1 - t0:.1f} s con muy poco movimiento: ¿hay alguien quieto? ¿pasa algo nuevo cada 2–3 s?')
# Q3 PANTALLA OSCURA (86: mirilla negra a pantalla completa demasiado rato y «la última escena no la entiendo»)
dk = (Y[:, mask] < 30).mean(1)
dkr = [tf(i) for i in range(NF) if dk[i] > .5 and lum[i] >= 8]
for t0, t1 in runs(dkr, 2 / FPS):
    if t1 - t0 >= 2.0: err(t0, t1, 'OSCURO', f'{t1 - t0:.1f} s con media pantalla en negro (mirilla/prismáticos/sombra): máximo 2 s, que se vea la escena')
    elif t1 - t0 >= 1.2: avi(t0, t1, 'OSCURO', f'{t1 - t0:.1f} s con media pantalla en negro: que sea solo lo justo')
# Q4 VOZ Y SUBTÍTULOS (86: hueco sin voz tras el ping, «la última escena que no hay voz ni nada no la entiendo»)
# un hueco sin subtítulo de más de 1,8 s, o un final de más de 2 s sin voz, es ERROR (el aviso de 1,5 s de arriba sigue)
for t0, t1 in runs(nosub, .2):
    if t1 - t0 >= 1.8: err(t0, t1, 'VOZ', f'{t1 - t0:.1f} s sin voz ni subtítulo en mitad del vídeo: nada de huecos')
hay = [i for i in range(NF) if white[i] > .01 and dark[i] > .01]
if hay and DUR - tf(hay[-1]) > 2.0: err(tf(hay[-1]), DUR, 'VOZ', f'los últimos {DUR - tf(hay[-1]):.1f} s no tienen voz: el final se cuenta, no se queda colgado')
# Q5 ESCENARIO POBRE (86: «ese escenario tiene poquísimos detalles, no tiene ni techo»; 86 bocetos: «los campos los veo muy vacíos»)
pob = [tf(i) for i in range(NF) if lum[i] > 40 and gy[i] < .45 * gmed and tf(i) < DUR - 1.3]
for t0, t1 in runs(pob, 2 / FPS):
    if t1 - t0 >= 1.5: avi(t0, t1, 'DETALLE', f'{t1 - t0:.1f} s de imagen con muy poco detalle: ¿escenario vacío, pared lisa, sin techo?')
# Q6 SONIDO «TUCTUCTUC» (85 v12: pulsos regulares molestos en motores/cadenas)
if au:
    ar = subprocess.run(['ffmpeg', '-v', 'error', '-i', V, '-vn', '-ac', '1', '-ar', '8000', '-f', 's16le', '-'], capture_output=True).stdout
    sa = np.frombuffer(ar, np.int16).astype(np.float32); hop = 80                  # envolvente a 100 Hz
    env = np.sqrt(np.convolve(sa ** 2, np.ones(hop) / hop, 'same')[::hop] + 1); env = np.log(env)
    tuc = []
    for k0 in range(0, len(env) - 200, 50):
        w = env[k0:k0 + 200] - np.convolve(env[k0:k0 + 200], np.ones(25) / 25, 'same')
        w = w[12:-12]
        if w.std() < .15: continue
        ac = np.correlate(w, w, 'full')[len(w) - 1:]; ac /= ac[0]
        lag = 8 + int(np.argmax(ac[8:34])); pk = ac[lag]
        if pk > .55 and 2 * lag < len(ac) and ac[2 * lag] > .35: tuc.append(k0 / 100)
    for t0, t1 in runs(tuc, .6):
        avi(t0, t1 + 2, 'SONIDO', 'sonido con pulsos regulares («tuctuctuc»): motores y cadenas = retumbo continuo, sin golpecitos')
# Q7 PISTAS DE LA ESCENA (--pistas, las escribe cada proyecto: 86 → pistas86.py). Lo que el vídeo no deja ver:
#    86: «el general aparece de repente atravesando una pared», «unos personajes, cuando el sargento le da la patada, están como
#    bugeados pasando la trinchera», 85: «algunos personajes traspasan el tanque».
if A.pistas:
    PI = json.load(open(A.pistas)); cortes = PI.get('cortes', []); Z = PI.get('zonas')
    def en_corte(t): return any(abs(t - c) < 1.5 / FPS for c in cortes)
    def borde(b): return b[0] < 25 or b[1] < 25 or b[2] > W - 25 or b[3] > H - 25
    def seg_d(x, z, a, b):
        dx, dz = b[0] - a[0], b[1] - a[1]; L2 = dx * dx + dz * dz or 1; u = max(0, min(1, ((x - a[0]) * dx + (z - a[1]) * dz) / L2))
        return math.hypot(x - a[0] - u * dx, z - a[1] - u * dz)
    def dentro_zona(p):
        x, z = p
        if any(c[0] <= x <= c[1] and c[2] <= z <= c[3] for c in Z.get('cajas', [])): return True
        for pts, hw in Z.get('caminos', []):
            if any(seg_d(x, z, a, b) <= hw for a, b in zip(pts, pts[1:])): return True
        return False
    GP = {'pop': [], 'salto': [], 'pared': [], 'quieto': []}; prev = {}; quieto = {}
    # (28-12) SALTO = un paso AISLADO: correr, volar o ir en un coche da pasos largos en todos los fotogramas y no es un teletransporte (105: 7 falsas alarmas)
    FR = PI['frames']; PIE = [{c['id']: c['pie'] for c in fr['ch'] if c.get('pie')} for fr in FR]
    def paso_(i, k): return math.dist(PIE[i][k], PIE[i - 1][k]) if 0 < i < len(FR) and k in PIE[i] and k in PIE[i - 1] else None
    # (28-12) APARECE solo cuenta si en ese sitio se VE una cabeza blanca: si lo tapa una pared, un furgón u otro personaje, no ha aparecido nada
    def cabeza(i, b):
        i = max(0, min(NF - 1, i)); h = b[3] - b[1]; cx = (b[0] + b[2]) / 2; cy = b[1] + .20 * h; q = .10 * h
        x0, x1, y0, y1 = (int(max(0, v)) for v in ((cx - q) * sw / W, (cx + q) * sw / W + 1, (cy - q) * sh / H, (cy + q) * sh / H + 1)); z = F[i][y0:y1, x0:x1]
        return z.size > 0 and float(((z.min(-1) > 165) & (z.max(-1) - z.min(-1) < 45)).mean()) > .30
    for nf, fr in enumerate(PI['frames']):
        t = fr['t']; iv = int(round(t * FPS)); cur = {c['id']: c for c in fr['ch']}
        for k, c in cur.items():
            o = prev.get(k); vis = c.get('vis', True)
            if vis and not o and t > .05 and not en_corte(t) and c.get('bb') and not borde(c['bb']) and cabeza(iv, c['bb']): GP['pop'].append((t, k, 'aparece'))
            if o and (vis or o.get('vis', True)) and c.get('pie') and o.get('pie') and not en_corte(t):
                dd = math.dist(c['pie'], o['pie']); ve = [v for v in (paso_(nf - 1, k), paso_(nf + 1, k)) if v is not None]
                if dd > PI.get('salto_max', .35) and dd > 2.5 * max(ve or [0]) + .15 and (c.get('bb') is None or cabeza(iv, c['bb']) or cabeza(iv - 1, o['bb'])): GP['salto'].append((t, k))
            if Z and vis and c.get('pie') and k in Z.get('quien', [k]) and not dentro_zona(c['pie']): GP['pared'].append((t, k))
            if vis and c.get('pose') is not None and c.get('bb') and (c['bb'][3] - c['bb'][1]) > .2 * H:
                q = quieto.get(k)
                if q and q[1] == c['pose'] and q[2] == c.get('pie'): GP['quieto'].append((t, k, bool(c.get('extra'))))
            quieto[k] = (t, c.get('pose'), c.get('pie'))
        for k, o in prev.items():
            if k not in cur and o.get('vis', True) and not en_corte(t) and o.get('bb') and not borde(o['bb']) and cabeza(iv - 1, o['bb']): GP['pop'].append((t, k, 'desaparece'))
        prev = cur
    def repP(key, fn, minlen=0.0):
        by = {}
        for x in GP[key]: by.setdefault(x[1:], []).append(x[0])
        for k, ts in by.items():
            for t0, t1 in runs(ts, 2 / FPS):
                if t1 - t0 >= minlen: fn(t0, t1, k)
    repP('pop', lambda a, b, k: err(a, b, 'APARECE', f'{k[0]} {k[1]} de golpe en mitad del plano (que entre andando por un borde o desde detrás de algo)'))
    repP('salto', lambda a, b, k: err(a, b, 'SALTO', f'{k[0]} da un salto de sitio de un fotograma a otro (teletransporte)'))
    repP('pared', lambda a, b, k: err(a, b, 'TRASPASA', f'{k[0]} pisa fuera del sitio por donde se puede andar: atraviesa una pared/trinchera/vehículo'), minlen=1 / FPS)
    repP('quieto', lambda a, b, k: (avi if k[1] else err)(a, b, 'QUIETO', f'{k[0]}{" (figurante)" if k[1] else ""} completamente quieto {b - a:.1f} s (máximo 1 s)'), minlen=1.0)
else:
    avi(0, 0, 'PISTAS', 'sin --pistas: no se ha comprobado si alguien aparece de golpe, se teletransporta o atraviesa paredes')
# Q10 PRUEBAS DE ESCENA (28-12-2026): piernas en X, dentro de un vehículo, objetos sin mano, herramienta fuera de cuadro, cosas que aparecen puestas
if A.escena:
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import pruebas_escena
    SE = json.load(open(A.escena))
    for a, b, nv, k, t in pruebas_escena.pruebas(SE): (err if nv == 'ERROR' else avi)(a, b, k, t)
    if abs(len(SE) - NF) > 2: err(0, 0, 'ENTREGA', f'la escena tiene {len(SE)} fotogramas y el vídeo {NF}: no son la misma versión')
    if os.path.getmtime(A.escena) > os.path.getmtime(V) + 1: err(0, 0, 'ENTREGA', 'la escena es más nueva que el vídeo: falta repintar o montar')
else:
    avi(0, 0, 'ESCENA', 'sin --escena fV.json: no se ha mirado piernas, manos, vehículos ni si la herramienta sale de cuadro')
# Q8 REVISIÓN A MANO OBLIGATORIA: las quejas que un programa no puede ver. Sin --revision con TODO marcado [x] → ERROR.
REV = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'references', 'revision_a_mano.txt')
items = [l.strip() for l in open(REV, encoding='utf-8') if l.strip().startswith('[ ]')]
if not A.revision:
    import shutil; shutil.copy(REV, os.path.join(OUT, 'revision_a_mano.txt'))
    err(0, 0, 'A MANO', f'falta la revisión a mano de las quejas ({len(items)} puntos): rellena {os.path.join(OUT, "revision_a_mano.txt")} marcando [x] y pásala con --revision')
else:
    hechos = open(A.revision, encoding='utf-8').read()
    falta = [it for it in items if '[x] ' + it[4:] not in hechos and '[X] ' + it[4:] not in hechos]
    if falta: err(0, 0, 'A MANO', f'{len(falta)} quejas sin revisar a mano, p. ej.: {falta[0][4:90]}')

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
      '  · ¿he cambiado algo que el usuario ya había visto y no pidió cambiar? → preguntar con antes/después', '  · revision_final.py: mira TODAS las hojas', '  · en cada hoja mira el SUELO y el CIELO: formas fantasma, cosas que se transparentan o flotan, agujeros, dibujos sueltos']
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
