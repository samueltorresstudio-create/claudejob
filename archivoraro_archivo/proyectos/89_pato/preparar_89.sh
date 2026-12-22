#!/bin/bash
# Monta el taller del 89 en una sesión nueva. Uso: bash preparar_89.sh [carpeta]
# Luego: cd carpeta && WS=$PWD node boc89.js planos89.json bocN [plano1,plano2]  ·  python3 hoja.py bocN hoja.jpg 7
set -e
W=${1:-/tmp/ws89}; mkdir -p $W; P=$(cd "$(dirname "$0")" && pwd); R=$P/..
cd $W; [ -d node_modules/three ] || { npm init -y >/dev/null; npm i three@0.170.0 >/dev/null; }
cp $R/82_cabezas_carton/video/{page_q.html,caras82.js,chars82.js} $R/83_tanque_cadenas/three/chars83_2d.js $R/85_mina_bailarin/three/chars85_2d.js $W/
cd $P/three && python3 -W ignore hacer_scene89.py && { [ ! -f planos89.py ] || python3 planos89.py; }
cp *.js *.html *.py *.json $W/ 2>/dev/null || true
echo "listo en $W"
