#!/usr/bin/env python3
"""python3 poner.py compNN.html [repartoNN_v3.js] → mete en ese vídeo los personajes mejorados (caras, luz, uso, movimiento). Se puede repetir sin duplicar nada.
Copia los archivos junto al html. El movimiento va aparte: en renderNN.js, `require('./mov_v2.js').vivir(F, 30)` sobre la lista de fotogramas (30 fps)."""
import sys, re, shutil, pathlib
aqui = pathlib.Path(__file__).resolve().parent; h = pathlib.Path(sys.argv[1]).resolve(); rep = sys.argv[2:3]
CARAS = ['k_carcajada', 'k_triste', 'k_preocupado', 'k_miedo', 'k_malvado', 'k_dolor', 'k_guino', 'k_orgullo']
s = re.sub(r'<!--pj-->.*?<!--/pj-->', '', h.read_text(), flags=re.S)
m = re.search(r'<script src="[^"]*caras82\.js"></script>', s); assert m, 'no encuentro caras82.js en ' + h.name
s = s[:m.start()] + '<!--pj--><script src="caras_v4.js"></script><!--/pj-->' + m.group(0) + '<!--pj--><script src="ojos_v5.js"></script><script src="ojos_v6.js"></script><!--/pj-->' + s[m.end():]
# tumbados (golpes de actuar_v5.js): sin el degradado oscuro de los pies, que los ennegrecía enteros, y con su sombra en el suelo
if 'ch.tumba' not in s:
    n = 0
    for a, c in [("ox.fillStyle=gr;ox.fillRect(0,0,1080,1920);", "ox.fillStyle=gr;ox.globalAlpha=1-Math.abs(ch.tumba||0);ox.fillRect(0,0,1080,1920);ox.globalAlpha=1;"),
                 ("if(!ch.svgx)ox.fillRect(0,0,1080,1920);", "ox.globalAlpha=1-Math.abs(ch.tumba||0);if(!ch.svgx)ox.fillRect(0,0,1080,1920);ox.globalAlpha=1;"),
                 ("  // --- luz de la escena sobre el personaje ---", "  if(Math.abs(ch.tumba||0)>.08&&!ch.noCast){const y=ch.suelo??0,Hp=(ch.H||(CAST82[ch.who]&&CAST82[ch.who].H)||1.6),a=proj(cam,[ch.foot[0],y,ch.foot[2]]),z=proj(cam,[ch.foot[0]+ch.tumba*Hp*1.12,y,ch.foot[2]]);X.save();X.filter='blur(9px)';X.globalAlpha=.46*Math.abs(ch.tumba);X.fillStyle='#1c1208';X.beginPath();X.ellipse((a[0]+z[0])/2,a[1]+4,Math.abs(z[0]-a[0])/2,G.pxw*.075,0,0,7);X.fill();X.restore();}\n  // --- luz de la escena sobre el personaje ---")]:
        n += s.count(a); s = s.replace(a, c)
    if n != 3: print('AVISO: no he podido arreglar la luz de los tumbados en este html (', n, 'de 3 ): mirarlo a mano')
capa = ['<script>CARAS_OK83.push(' + ','.join(repr(c) for c in CARAS) + ')</script>'] + [f'<script src="{f}"></script>' for f in ['pj_v2.js', 'pj_v3.js', *[pathlib.Path(r).name for r in rep], 'pj_v4.js', 'pj_v5.js']]
i = s.rindex('</body>'); h.write_text(s[:i] + '<!--pj-->' + ''.join(capa) + '<!--/pj-->' + s[i:])
for f in ['caras_v4.js', 'ojos_v5.js', 'ojos_v6.js', 'pj_v2.js', 'pj_v3.js', 'pj_v4.js', 'pj_v5.js', 'mov_v2.js', 'actuar_v5.js']:
    if aqui != h.parent: shutil.copy(aqui / f, h.parent / f)
print('puesto en', h.name)
