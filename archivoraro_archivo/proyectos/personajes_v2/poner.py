#!/usr/bin/env python3
"""python3 poner.py compNN.html [repartoNN_v3.js] → mete en ese vídeo los personajes mejorados (caras, luz, uso, movimiento). Se puede repetir sin duplicar nada.
Copia los archivos junto al html. El movimiento va aparte: en renderNN.js, `require('./mov_v2.js').vivir(F, 30)` sobre la lista de fotogramas (30 fps)."""
import sys, re, shutil, pathlib
aqui = pathlib.Path(__file__).resolve().parent; h = pathlib.Path(sys.argv[1]).resolve(); rep = sys.argv[2:3]
CARAS = ['k_carcajada', 'k_triste', 'k_preocupado', 'k_miedo', 'k_malvado', 'k_dolor', 'k_guino', 'k_orgullo']
s = re.sub(r'<!--pj-->.*?<!--/pj-->', '', h.read_text(), flags=re.S)
m = re.search(r'<script src="[^"]*caras82\.js"></script>', s); assert m, 'no encuentro caras82.js en ' + h.name
s = s[:m.start()] + '<!--pj--><script src="caras_v4.js"></script><!--/pj-->' + s[m.start():]
capa = ['<script>CARAS_OK83.push(' + ','.join(repr(c) for c in CARAS) + ')</script>'] + [f'<script src="{f}"></script>' for f in ['pj_v2.js', 'pj_v3.js', *[pathlib.Path(r).name for r in rep], 'pj_v4.js']]
i = s.rindex('</body>'); h.write_text(s[:i] + '<!--pj-->' + ''.join(capa) + '<!--/pj-->' + s[i:])
for f in ['caras_v4.js', 'pj_v2.js', 'pj_v3.js', 'pj_v4.js', 'mov_v2.js']:
    if aqui != h.parent: shutil.copy(aqui / f, h.parent / f)
print('puesto en', h.name)
