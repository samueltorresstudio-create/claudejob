#!/bin/bash
# bash personajes91.sh TALLER → prepara el taller con los personajes nuevos y deja TALLER/fP.json (fotogramas ya mejorados). Luego: cd TALLER; WS=$PWD FR=fP.json OUTD=fV node render91.js full 4; bash montar91.sh TALLER 91_barbero_personajes
set -e; W=$1; H=$(cd "$(dirname "$0")" && pwd); V=$H/../../personajes_v2; bash $H/sync.sh $W; cd $W; cp $V/{aplicar,actuar_v5,mov_v2,tirones,giros,medir_reparto,ojos_hoja,parpadeo_hoja}.js .; cp $H/{reparto91_v3,mejoras91}.js .
python3 $V/poner.py comp91.html reparto91_v3.js
python3 video91.py frames > fV.json; python3 video91.py tiempos > tiempos.json; [ -f reparto.json ] || node medir_reparto.js comp91.html reparto.json; node aplicar.js fV.json fP.json mejoras91.js reparto.json tiempos.json
