#!/bin/bash
# bash personajes89.sh TALLER → prepara el taller con los personajes nuevos y deja TALLER/fP.json (fotogramas ya mejorados). Luego: cd TALLER; WS=$PWD FR=fP.json OUTD=fV node render89.js full 4; bash montar89.sh TALLER 89_herrero_personajes
set -e; W=$1; H=$(cd "$(dirname "$0")" && pwd); V=$H/../../personajes_v2; bash $H/../preparar_89.sh $W; cd $W; cp $V/{aplicar,actuar_v5,mov_v2,tirones,giros,medir_reparto,medir_tope,ojos_hoja,parpadeo_hoja}.js .
python3 $V/poner.py comp89.html reparto89_v3.js
PERSONAJES=1 python3 $H/video89.py frames > fV.json; python3 $H/video89.py tiempos > tiempos.json; [ -f reparto.json ] || node medir_reparto.js comp89.html reparto.json; node resolver89.js fV.json fR.json; node aplicar.js fR.json fP.json mejoras89.js reparto.json tiempos.json
