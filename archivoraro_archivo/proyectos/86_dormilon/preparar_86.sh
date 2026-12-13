#!/bin/bash
# Monta el espacio de trabajo de los bocetos del 86 en una sesión nueva. Uso: bash preparar_86.sh [carpeta]
# Luego: cd carpeta && WS=$PWD node boc86.js planos86.json boc86vN [plano1,plano2]  ·  python3 hoja.py boc86vN hoja.jpg 7
set -e
W=${1:-/tmp/ws86}; mkdir -p $W
P=$(cd "$(dirname "$0")" && pwd); R=$P/..
cd $W; [ -d node_modules/three ] || { npm init -y >/dev/null; npm i three@0.170.0 >/dev/null; }
cp $R/82_cabezas_carton/video/{page_q.html,caras82.js,chars82.js} $W/
cp $R/83_tanque_cadenas/three/chars83_2d.js $R/85_mina_bailarin/three/chars85_2d.js $W/
f=$P/blender/trinchera86.glb; [ -f $f ] || { python3 -c "import bpy" 2>/dev/null || python3 -m pip install -q --no-cache-dir bpy; python3 $P/blender/trinchera86.py; }
printf 'export default "' > $W/glb86.js; base64 -w0 $f >> $W/glb86.js; printf '";\n' >> $W/glb86.js
printf 'export default ' > $W/info86.js; cat $P/blender/trinchera86_info.json >> $W/info86.js; printf ';\n' >> $W/info86.js
cd $P/three && python3 planos86.py
cp scene86.js chars86_2d.js boc86.js comp86.html planos86.json hoja.py render86.js $W/
echo "listo en $W"
