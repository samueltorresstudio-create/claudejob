#!/bin/bash
# bash personajes90.sh TALLER → prepara el taller con los personajes nuevos y deja TALLER/fP.json (fotogramas ya mejorados). Luego: cd TALLER; WS=$PWD FR=fP.json OUTD=fV node render90.js 4; bash montar90.sh TALLER 90_canon_medio_pintar_personajes
set -e; W=$1; H=$(cd "$(dirname "$0")" && pwd); V=$H/../../personajes_v2; bash $H/sync90.sh $W; cd $W; cp $V/{aplicar,actuar_v5,mov_v2,tirones,giros,medir_reparto,ojos_hoja,parpadeo_hoja}.js .
[ -f page_q.html ] || cp $H/../../82_cabezas_carton/video/page_q.html .
python3 $V/poner.py comp90.html reparto90_v3.js
PERSONAJES=1 python3 video90.py frames > fV.json; python3 video90.py tiempos > tiempos.json; [ -f reparto.json ] || node medir_reparto.js comp90.html reparto.json; node resolver90.js fV.json fR.json; node aplicar.js fR.json fP.json mejoras90.js reparto.json tiempos.json
