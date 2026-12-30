#!/bin/bash
# bash sync.sh TALLER → copia el código del 91 y lo que usa de otros vídeos
W=$1; H=$(cd "$(dirname "$0")" && pwd); R=$H/../..; mkdir -p $W; cd $W
[ -d node_modules/three ] || { npm init -y >/dev/null; npm i three@0.170.0 >/dev/null; }
cp $R/82_cabezas_carton/video/{page_q.html,caras82.js,chars82.js} $R/83_tanque_cadenas/three/chars83_2d.js $R/85_mina_bailarin/three/chars85_2d.js $R/86_dormilon/three/chars86_2d.js $W/
cp $H/*.js $H/*.html $W/; cp $H/*.py $W/ 2>/dev/null; true
[ -f $H/voz91.json ] && cp $H/voz91.json $W/; true   # sin esto el taller pinta con los tiempos SIN voz (pasó el 25-12)
