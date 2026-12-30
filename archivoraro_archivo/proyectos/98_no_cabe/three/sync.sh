#!/bin/bash
# bash sync.sh TALLER → copia el código del 98, lo que usa de otros vídeos y los personajes mejorados
W=$1; H=$(cd "$(dirname "$0")" && pwd); R=$H/../..; mkdir -p $W; cd $W
[ -d node_modules/three ] || { npm init -y >/dev/null; npm i three@0.170.0 >/dev/null; }
cp $R/82_cabezas_carton/video/{page_q.html,caras82.js,chars82.js} $R/83_tanque_cadenas/three/chars83_2d.js $R/85_mina_bailarin/three/chars85_2d.js $R/86_dormilon/three/chars86_2d.js $R/92_lavandero/three/chars92_2d.js $W/
cp $H/*.js $H/*.html $W/; cp $H/*.py $W/ 2>/dev/null || true
cp $R/personajes_v2/repartos_hoja.js $W/; python3 $R/personajes_v2/poner.py $W/comp98.html $W/reparto98_v3.js >/dev/null
python3 - $W/comp98.html <<'P'
import sys
p=sys.argv[1]; s=open(p).read(); t='<script src="ojosg98.js"></script>'; s=s.replace(t,''); i=s.rindex('</body>'); open(p,'w').write(s[:i]+t+s[i:])
P
