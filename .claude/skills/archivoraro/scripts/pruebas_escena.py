#!/usr/bin/env python3
"""PRUEBAS DE ESCENA (28-12-2026; el usuario: «todos los fallos que corregimos se añaden y actualizan al comprobador para hacerlo aún más preciso»).
Lee la lista de estados del render (fV.json, personajes PJN: chars con pose, legIK, oL/oR, ob2) y ve lo que el vídeo no enseña.
Las usa comprobador.py con --escena fV.json. También sola, ANTES de renderizar (segundos): python3 pruebas_escena.py fV.json
Cada prueba lleva el fallo real que la originó y está calibrada con la versión mala y la buena de ese vídeo.
Marcas que puede poner el proyecto: personaje `noContacto` o `dentro` = va sentado dentro del vehículo · objeto `apoyo` = herramienta en uso · `ok:['MANO',…]` = excepción
buscada · estado `cajas:[[x,z,ry,mitad_largo,mitad_ancho,y_alto],…]` = bultos macizos (si no hay, usa furgon/grua)."""
import sys, json, math
FPS = 30; W, H = 1080, 1920; SUBY = 1410
VEH = dict(furgon=(3.0, .85, 2.6), grua=(2.4, .95, 2.4))      # mitad del largo, mitad del ancho y alto, algo menores que el dibujo para no avisar por un roce

VEH_CAM = dict(furgon=(3.2, 1.24, 3.08))

def ejes(s):
    p, l = s['p'], s['l']; f = [l[i] - p[i] for i in range(3)]; n = math.hypot(*f) or 1; f = [a / n for a in f]
    r = [-f[2], 0, f[0]]; n = math.hypot(*r) or 1; r = [a / n for a in r]; u = [r[1] * f[2] - r[2] * f[1], r[2] * f[0] - r[0] * f[2], r[0] * f[1] - r[1] * f[0]]
    a = math.radians(s.get('roll', 0) or 0); c, q = math.cos(a), math.sin(a)      # el giro solo afecta un poco: basta para saber si algo está en cuadro
    return p, f, [r[i] * c + u[i] * q for i in range(3)], [u[i] * c - r[i] * q for i in range(3)], 960 / math.tan(math.radians(s['fov']) / 2)
def pr(E, q):
    p, f, r, u, k = E; d = [q[i] - p[i] for i in range(3)]; z = sum(d[i] * f[i] for i in range(3))
    if z < .15: return None
    return 540 + k * sum(d[i] * r[i] for i in range(3)) / z, 960 - k * sum(d[i] * u[i] for i in range(3)) / z, k / z
def P3(c): f = c['foot']; return [f[0], (f[1] if len(f) == 3 else 0) + (c.get('air') or 0), f[-1]]
def caja(E, c):      # (centro x, y de los pies, alto en píxeles)
    a = pr(E, P3(c)); return (a[0], a[1], a[2] * c.get('H', 1.6)) if a else None
GESTO = ('dedo', 'dos', 'puno', 'palma')      # manos dibujadas aparte: no son objetos
base = lambda k: ''.join(q for q in str(k or '') if not q.isdigit()).rstrip('ABCD')
def ok(c, k): return k in (c.get('ok') or [])

def pruebas(S):
    """→ lista de (t0, t1, 'ERROR'|'AVISO', tipo, texto)"""
    out = []; ev = {}; mano = []
    def pon(i, *k): ev.setdefault(k, []).append(i)
    def cierra(nivel, tipo, txt, minimo, hueco=2, clave=None):
        for k, L in ev.items():
            if k[0] != clave: continue
            r = []
            for i in sorted(set(L)):
                if r and i - r[-1][1] <= hueco: r[-1][1] = i
                else: r.append([i, i])
            for a, b in r:
                if b - a + 1 >= minimo: out.append((a / FPS, b / FPS, nivel, tipo, txt.format(*k[1:], s=f'{(b - a + 1) / FPS:.1f}')))
    VIS = []; prev = {}; tiene = []      # tiene[i] = {objeto: cuántos} a la vista en el fotograma i (manos, sueltos): si solo cambia de dueño, no es un fallo
    for s in S:
        n = {}
        for c in s['chars']:
            for q in (c.get('oL'), c.get('oR'), c.get('ob2')):
                if isinstance(q, dict): n[base(q.get('k'))] = n.get(base(q.get('k')), 0) + 1
            for f in ('tel', 'prism'):
                if c.get(f): n[f] = n.get(f, 0) + 1
        tiene.append(n)
    def cambia_dueno(i, k): return max(tiene[j].get(base(k), 0) for j in range(max(0, i - 4), i)) >= 1 and max(tiene[j].get(base(k), 0) for j in range(i, min(len(S), i + 4))) >= 1
    for i, s in enumerate(S):
        E = ejes(s); C = {c['id']: c for c in s['chars'] if 'id' in c}; barre = bool(i) and (math.dist(s['p'], S[i - 1]['p']) > .5 or math.dist(s['l'], S[i - 1]['l']) > 1.2)
        gente = {k: c for k, c in C.items() if 'pose' in c}; B = {k: caja(E, c) for k, c in C.items()}
        for k, c in gente.items():
            b = B[k]; o = prev.get(k)
            if not b: continue
            enc = -.3 * b[2] < b[0] < W + .3 * b[2] and b[1] - 1.5 * b[2] < H and b[1] > 0
            # P1 PIERNAS EN X estando parado (105, guardia grande, 3 s; 86: «piernas en X»)
            l = c.get('legIK') or {}
            if enc and b[2] > 300 and 'L' in l and 'R' in l and l['L'][0] > l['R'][0] + 24 and o and math.dist(P3(c), P3(o)) < .012 and not ok(c, 'PIERNAS'):
                if b[1] < H + .25 * b[2]: pon(i, 'x', k)
            # P2 DENTRO DE UN VEHÍCULO sin ir sentado en él (105, el gruista; 85: «algunos personajes traspasan el tanque»)
            cj = [(q[0], q[1], q[2], q[3], q[4], q[5] if len(q) > 5 else 2.4, 'un bulto') for q in s.get('cajas') or [] if isinstance(q, (list, tuple))]      # en el 111 «cajas» son las de madera ({p,r}), otra cosa: no cuentan como bultos
            if not cj:
                for n, (hl, ha, al) in VEH.items():
                    v = s.get(n)
                    if isinstance(v, dict) and v.get('p'): cj.append((v['p'][0], v['p'][2], v.get('ry') or 0, hl, ha, al, 'el ' + n if n != 'grua' else 'la grúa'))
            f = P3(c)
            for x, z, ry, hl, ha, al, nom in cj:
                dx, dz = f[0] - x, f[2] - z; a, q = dx * math.cos(ry) - dz * math.sin(ry), dx * math.sin(ry) + dz * math.cos(ry)
                if enc and abs(a) < hl and abs(q) < ha and f[1] < al and not (c.get('noContacto') or c.get('dentro') or c.get('sinpisa') and nom == 'el furgon' or ok(c, 'DENTRO')): pon(i, 'v', k, nom)
            # P3 OBJETO PEGADO A LA CARA sin mano que lo sujete (105, móvil 1 s; 84: «objetos sujetos con una mano que se ve»)
            for ob, nom in (('tel', 'el móvil'), ('prism', 'los prismáticos')):
                if c.get(ob) and enc and b[2] > 300 and min(c['pose']['L']['d'][1], c['pose']['R']['d'][1]) > -100 and not ok(c, 'MANO'): pon(i, 'm', k, nom)
                if o and o.get(ob) and not c.get(ob) and enc and b[2] > 300 and not (c.get('oL') and not o.get('oL') or c.get('oR') and not o.get('oR')) and not ok(c, 'MANO'): pon(i, 'mf', k, nom)
            # P4 OBJETO QUE SALE O SE VA DE LA MANO en un fotograma (105: fajo, multa): hay que ver de dónde sale
            if o and enc and b[2] > 420 and not barre and not ok(c, 'MANO'):
                for la in ('oL', 'oR'):
                    x, y = (o.get(la) or {}).get('k'), (c.get(la) or {}).get('k')
                    if x != y and not (x and y) and base(x or y) not in GESTO and not cambia_dueno(i, x or y): mano.append((i / FPS, base(x or y), k, 'sale' if y else 'se va'))
            # P5 CARA BAJO EL SUBTÍTULO (varios vídeos)
            if s.get('sub') and b[2] > 400 and abs(b[1] - 1.17 * b[2] - SUBY) < .17 * b[2] + 45 and abs(b[0] - 540) < 420 and not barre: pon(i, 's', k)
        # P9 LA CÁMARA SE METE EN UN VEHÍCULO (105, 28-12: un fotograma negro al rozar el techo del furgón). Dentro a propósito solo si alguien va sentado allí
        for n, (hl, ha, al) in VEH_CAM.items():
            v = s.get(n)
            if not (isinstance(v, dict) and v.get('p')): continue
            def en(q, m=0):
                dx, dz = q[0] - v['p'][0], q[2] - v['p'][2]; ry = v.get('ry') or 0
                return abs(dx * math.cos(ry) - dz * math.sin(ry)) < hl + m and abs(dx * math.sin(ry) + dz * math.cos(ry)) < ha + m and v['p'][1] - .3 < q[1] < v['p'][1] + al + m
            if en(s['p']) and not any(en(P3(c), .3) for c in gente.values()): pon(i, 'c', 'el furgón' if n == 'furgon' else 'la grúa')
        # P6 LA HERRAMIENTA EN USO SE SALE DE CUADRO (105, gancho: «la acción de pintar es mejorable»; la brocha fuera justo al decir «pintó una raya»)
        for k, c in C.items():
            q = c.get('ob2')
            if not (isinstance(q, dict) and q.get('apoyo')) or ok(c, 'CUADRO'): continue
            due = next((g for g in gente if k.endswith('_' + g)), None); b = B[k]; g = B.get(due) if due else None
            if g and -.05 * g[2] < g[0] < W + .05 * g[2] and g[2] > 260 and (not b or b[0] < 70 or b[0] > W - 70): pon(i, 'h', c['ob2'].get('k', k), due)
        # P7 OBJETO GRANDE QUE APARECE YA PUESTO (105: brocha de la señora, charco)
        if i and not barre:
            for k, c in C.items():
                b = B[k]
                if 'ob2' in c and k not in prev and b and b[2] > 330 and 60 < b[0] < W - 60 and 0 < b[1] < H and 'puno' not in str(c['ob2']) and not ok(c, 'APARECE') and not (isinstance(c['ob2'], dict) and cambia_dueno(i, c['ob2'].get('k'))): pon(i, 'p', c['ob2'].get('k', k) if isinstance(c['ob2'], dict) else k)
        # P10 DESTELLO: alguien se ve un solo fotograma (105, 28-12: el novio cruzaba la pantalla al recolocarlo «fuera de plano»)
        VIS.append({k for k, c in gente.items() if B[k] and B[k][2] > 200 and -.10 * B[k][2] < B[k][0] < W + .10 * B[k][2] and B[k][1] - .75 * B[k][2] < H * .95 and B[k][1] > .15 * H})
        if i > 1 and not barre:
            for k in VIS[i - 1] - VIS[i] - VIS[i - 2]:
                f0, f1 = (next((P3(c) for c in S[j]['chars'] if c.get('id') == k), None) for j in (i - 2, i - 1)); f2 = P3(gente[k]) if k in gente else None
                if not f0 or not f2 or max(math.dist(f0, f1), math.dist(f1, f2)) > .3: pon(i - 1, 'd', k)
        prev = C
    # P11 CÁMARA SUELTA: un corte que cae entre dos fotogramas deja UNO en otro sitio (105, 28-12: al cambiar los tiempos por la voz, un fotograma en la calle en mitad de «pagaba»)
    # P12 DE PIE DE GOLPE: la cadera cambia mucho en un solo fotograma (107, 43,2 s: el preso pasaba de agachado a de pie)
    hc = lambda c: ((c.get('legIK') or {}).get('hip') or [0, 0])[1]
    for i in range(1, len(S)):
        if math.dist(S[i]['p'], S[i - 1]['p']) > 1: continue
        A = {c['id']: c for c in S[i - 1]['chars'] if 'pose' in c and c.get('id')}
        for c in S[i]['chars']:
            k = c.get('id')
            if 'pose' in c and not c.get('soloB') and k in A and abs(hc(c) - hc(A[k])) > 100: pon(i, 'ag', k)
    cierra('ERROR', 'SALTO', '{0} se agacha o se levanta en un solo fotograma: repartirlo en 6 o más', 1, clave='ag')
    dc = [0] + [math.dist(S[i]['p'], S[i - 1]['p']) for i in range(1, len(S))]
    for i in range(2, len(S) - 2):
        if min(dc[i], dc[i + 1]) > 2.5 and max(dc[i - 1], dc[i + 2]) < .4 * min(dc[i], dc[i + 1]): out.append((i / FPS, i / FPS, 'ERROR', 'CÁMARA', 'un fotograma suelto con la cámara en otro sitio: el corte cae entre dos fotogramas (usar ceil, no round)'))
    cierra('ERROR', 'DESTELLO', '{0} se ve un solo fotograma: se le cambia de sitio a la vista; moverlo cuando no esté en plano y de una vez', 1, clave='d')
    cierra('ERROR', 'PIERNAS', '{0} está parado con las piernas en X {s} s: rodillas juntas o piernas abiertas, nunca trenzadas', 12, clave='x')
    cierra('ERROR', 'TRASPASA', '{0} está metido dentro de {1} {s} s sin ir sentado: que se asome a la ventanilla o que se aparte', 4, clave='v')
    cierra('ERROR', 'CÁMARA', 'la cámara se mete dentro de {0}: sale un fotograma negro o se ve el hueco por dentro', 1, clave='c')
    cierra('ERROR', 'MANO', '{0} lleva {1} pegado a la cara {s} s y ninguna mano lo sujeta', 6, clave='m')
    cierra('ERROR', 'MANO', 'a {0} le desaparece {1} de golpe: que lo baje con la mano', 1, clave='mf')
    # P8 PRISAS (105, 28-12: «el personaje se mueve súper rápido y la cámara igual; es raro y no engancha»: cámara 7,7 m/s, personaje 5,2 m/s y 6 acciones en 3 s)
    n = min(len(S), int(3.2 * FPS)); q = {}
    for i in range(1, n):
        q.setdefault('cam', []).append(math.dist(S[i]['p'], S[i - 1]['p']) * FPS); A = {c['id']: c for c in S[i - 1]['chars'] if 'pose' in c}
        for c in S[i]['chars']:
            if c.get('id') in A: q.setdefault(c.get('who') or c['id'], []).append(math.dist(P3(c), P3(A[c['id']])) * FPS)
    for k, L in q.items():
        m = sum(L) / len(L)
        if len(L) > 45 and m > (4 if k == 'cam' else 3): out.append((0, n / FPS, 'ERROR', 'PRISAS', f'en el gancho {"la cámara" if k == "cam" else k} va a {m:.1f} m/s de media (máximo {4 if k == "cam" else 3}): una sola acción, clara y con calma'))
    if mano: out.append((mano[0][0], mano[0][0], 'AVISO', 'MANO', 'objetos que entran o salen de una mano en un fotograma (¿se ve de dónde salen y dónde se quedan?): ' + ' · '.join(f'{t:.1f} s {o} {q} ({k})' for t, o, k, q in mano)))
    cierra('AVISO', 'SUBTÍTULOS', 'el subtítulo pisa la cara de {0} {s} s', 4, clave='s')
    cierra('ERROR', 'ACCIÓN', 'la herramienta ({0}) se sale de cuadro {s} s mientras {1} la usa: la acción que cuenta la frase tiene que verse', 6, 4, clave='h')
    cierra('AVISO', 'APARECE', '{0} aparece ya puesto en un fotograma: que caiga, crezca o salga de algún sitio', 1, clave='p')
    return sorted(out)
if __name__ == '__main__':
    R = pruebas(json.load(open(sys.argv[1]))); n = sum(r[2] == 'ERROR' for r in R); print(f'{n} errores · {len(R) - n} avisos')
    for a, b, nv, k, t in R: print(f'{a:6.2f}–{b:5.2f} s  {nv:5} [{k}] {t}')
    sys.exit(1 if n else 0)
