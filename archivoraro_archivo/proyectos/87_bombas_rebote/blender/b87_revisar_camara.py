# b87_revisar_camara.py — revisión de cámara del montaje Blender (mismas reglas que scripts/revisar_camara.js, que solo vale para three.js).
# Uso: blender -b escena87.blend --python b87_revisar_camara.py -- <plan87.json> [maxQuieta=1.2] [minMov=6]
# Marca QUIETA (casi parada más de maxQuieta s), LENTA (más de la mitad del plano sin movimiento) y SALTO (tirón de un fotograma).
import bpy, sys, json, math
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]
plan = json.load(open(a[0], encoding='utf8')); MAXQ = float(a[1]) if len(a) > 1 else 1.2; MIN = float(a[2]) if len(a) > 2 else 6
sc = bpy.context.scene; cam = sc.camera; FPS = plan['fps']; NF = plan['frames']
def plano(f):
    n = ''
    for p in plan['planos']:
        if f >= p['f0']: n = p['n']
    return n
F = []
for f in range(1, NF + 1):
    sc.frame_set(f); m = cam.matrix_world; d = (m.to_3x3() @ Vector((0, 0, -1))).normalized()
    F.append((plano(f), *m.translation, *d, math.degrees(cam.data.angle_y)))
DIST = 4
def mov(p, q):
    dp = math.dist(p[1:4], q[1:4]); dot = min(1, sum(p[i] * q[i] for i in (4, 5, 6))); alto = 2 * DIST * math.tan(math.radians(q[7]) / 2)
    return 100 * (dp / alto + math.degrees(math.acos(max(-1, dot))) / q[7] + abs(p[7] - q[7]) / q[7])
paso = [0] + [mov(F[i - 1], F[i]) for i in range(1, len(F))]
planos = []; ini = 0
for i in range(1, len(F) + 1):
    if i == len(F) or F[i][0] != F[i - 1][0]:
        planos.append((ini, i)); ini = i
fallos = 0; V = 12; t = lambda i: '%.2f' % (i / FPS)
for (s, z) in planos:
    s1 = s + (4 if s else 0); v = [mov(F[i], F[i + V]) * FPS / V for i in range(s1, z - V)]
    if not v: continue
    med = sorted(v)[len(v) // 2]; q = sum(1 for x in v if x < MIN); run = best = fin = 0
    for k, x in enumerate(v):
        if x < MIN:
            run += 1
            if run > best: best, fin = run, s1 + k
        else: run = 0
    dur = (best + V) / FPS if best else 0; estado = 'ok'
    if dur > MAXQ: estado = 'QUIETA %.1f s (%s-%s)' % (dur, t(fin - best + 1), t(fin + V)); fallos += 1
    elif q / len(v) > .5 and (z - s) / FPS > 1: estado = 'LENTA'; fallos += 1
    print('REV %s-%s s  %-13s mov. medio %5.1f %%/s  %s' % (t(s), t(z), F[s][0], med, estado))
    for i in range(s + 2, z - 1):
        if paso[i] > 6 and paso[i] > 5 * max(.2, paso[i - 1]) and paso[i] > 5 * max(.2, paso[i + 1]):
            print('REV    SALTO en %s s (%.1f %%)' % (t(i), paso[i])); fallos += 1
# la cámara no baja del agua ni entra en el casco (aviso)
for i, f in enumerate(F):
    if f[3] < .25: print('REV    BAJA DEL AGUA en %s s (z=%.2f)' % (t(i), f[3])); fallos += 1; break
print('REV ' + ('HAY FALLOS DE CÁMARA: %d' % fallos if fallos else 'OK: la cámara se mueve en todos los planos'))
