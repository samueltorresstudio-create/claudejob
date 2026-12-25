#!/bin/bash
# bash sync.sh TALLER → copia el código del 94, lo que usa de otros vídeos y los personajes mejorados
W=$1; H=$(cd "$(dirname "$0")" && pwd); R=$H/../..; mkdir -p $W; cd $W
[ -d node_modules/three ] || { npm init -y >/dev/null; npm i three@0.170.0 >/dev/null; }
cp $R/82_cabezas_carton/video/{page_q.html,caras82.js,chars82.js} $R/83_tanque_cadenas/three/chars83_2d.js $R/85_mina_bailarin/three/chars85_2d.js $R/86_dormilon/three/chars86_2d.js $R/92_lavandero/three/chars92_2d.js $W/
cp $H/*.js $H/*.html $W/; cp $H/*.py $W/ 2>/dev/null || true
cp $R/personajes_v2/repartos_hoja.js $W/; python3 $R/personajes_v2/poner.py $W/comp94.html $W/reparto94_v3.js >/dev/null
cp $H/pj_fijo/*.js $W/   # los personajes mejorados se quedan como en el primer render: así lo repintado casa con lo que ya estaba
