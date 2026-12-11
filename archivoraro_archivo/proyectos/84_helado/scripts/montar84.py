# montar84.py — genera three/clip84v_def.js (vídeo entero del 84) = clips aprobados envueltos (SRC.c gancho, SRC.b comer nieve,
# SRC.d cazador) + three/clip84v_main.js. Uso: python3 scripts/montar84.py ; luego DEF=clip84v_def.js node clip84.js $W full 4 w
import os
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'three')
out = ['// GENERADO por scripts/montar84.py — no editar a mano (editar clip84v_main.js o los clips)', 'const SRC = {};']
for key, f in [('c', 'clip84c_def.js'), ('b', 'clip84b_def.js'), ('d', 'clip84d_def.js')]:
    out.append(f'(function (window) {{\n{open(os.path.join(T, f)).read()}\n}})(SRC.{key} = {{}});')
out.append(open(os.path.join(T, 'clip84v_main.js')).read())
open(os.path.join(T, 'clip84v_def.js'), 'w').write('\n'.join(out))
print('ok')
