#!/bin/bash
# bash sync.sh TALLER → copia al taller el código del 102, lo que usa de otros vídeos y los personajes mejorados
W=$1; H=$(cd "$(dirname "$0")" && pwd); R=$H/../..; mkdir -p $W; cd $W
[ -d node_modules/three ] || { npm init -y >/dev/null; npm i three@0.170.0 >/dev/null; }
cp $R/82_cabezas_carton/video/{page_q.html,caras82.js,chars82.js} $R/83_tanque_cadenas/three/chars83_2d.js $R/85_mina_bailarin/three/chars85_2d.js $R/86_dormilon/three/chars86_2d.js $R/92_lavandero/three/chars92_2d.js $W/
cp $H/voz109.json $W/ 2>/dev/null || true
cp $H/*.js $H/*.html $W/; cp $H/*.py $W/ 2>/dev/null || true
cp $R/personajes_v2/{repartos_hoja.js,caras_frente.js,ojos_hoja.js,parpadeo_hoja.js} $W/; sed -i 's/comp100/comp109/' $W/caras_frente.js; python3 $R/personajes_v2/poner.py $W/comp109.html $W/reparto109_v3.js >/dev/null
# personajes nuevos (pjn.js): siempre los últimos; se encienden con PJN=1
grep -q 'src="pjn.js"' $W/comp109.html || sed -i 's#</body>#<script src="pjn.js"></script></body>#' $W/comp109.html
