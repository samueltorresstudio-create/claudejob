#!/bin/bash
# bash personajes92.sh TALLER → prepara el taller con los personajes nuevos y deja TALLER/fP.json (fotogramas ya mejorados). Luego: cd TALLER; WS=$PWD FR=fP.json OUTD=fV node render92.js full 4; bash montar92.sh TALLER 92_lavandero_personajes
set -e; W=$1; H=$(cd "$(dirname "$0")" && pwd); V=$H/../../personajes_v2; bash $H/sync.sh $W; cd $W; cp $V/{aplicar,actuar_v5,mov_v2,tirones,giros,medir_reparto,ojos_hoja,parpadeo_hoja}.js $V/reparto92_v3.js .
python3 $V/poner.py comp92.html reparto92_v3.js; PERSONAJES=1 node hacer_tex92.js   # el ejército del fondo va pintado en texturas
python3 video92.py frames > fV.json; python3 video92.py tiempos > tiempos.json; [ -f reparto.json ] || node medir_reparto.js comp92.html reparto.json; node aplicar.js fV.json fP.json mejoras92.js reparto.json tiempos.json
