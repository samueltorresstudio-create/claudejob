#!/bin/bash
# bash sync.sh TALLER → copia el código del 92 y lo que usa de otros vídeos
W=$1; H=$(cd "$(dirname "$0")" && pwd); R=$H/../..; mkdir -p $W; cd $W
[ -d node_modules/three ] || { npm init -y >/dev/null; npm i three@0.170.0 >/dev/null; }
cp $R/82_cabezas_carton/video/{page_q.html,caras82.js,chars82.js} $R/83_tanque_cadenas/three/chars83_2d.js $R/85_mina_bailarin/three/chars85_2d.js $R/86_dormilon/three/chars86_2d.js $W/
cp $H/*.js $H/*.html $H/*.py $W/
[ -f $W/tex92.js ] && [ $W/tex92.js -nt $H/chars92_2d.js ] || node hacer_tex92.js
