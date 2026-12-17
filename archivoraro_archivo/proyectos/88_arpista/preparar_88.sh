#!/bin/bash
# Monta el espacio de trabajo de los bocetos del 86 en una sesión nueva. Uso: bash preparar_88.sh [carpeta]
# Luego: cd carpeta && WS=$PWD node boc88.js planos88.json boc88vN [plano1,plano2]  ·  python3 hoja.py boc88vN hoja.jpg 7
set -e
W=${1:-/tmp/ws88}; mkdir -p $W
P=$(cd "$(dirname "$0")" && pwd); R=$P/..
cd $W; [ -d node_modules/three ] || { npm init -y >/dev/null; npm i three@0.170.0 >/dev/null; }
cp $R/82_cabezas_carton/video/{page_q.html,caras82.js,chars82.js} $W/
cp $R/83_tanque_cadenas/three/chars83_2d.js $R/85_mina_bailarin/three/chars85_2d.js $W/
f=$P/blender/trinchera88.glb; [ -f $f ] || { python3 -c "import bpy" 2>/dev/null || python3 -m pip install -q --no-cache-dir bpy; python3 $P/blender/trinchera88.py; }
printf 'export default "' > $W/glb88.js; base64 -w0 $f >> $W/glb88.js; printf '";\n' >> $W/glb88.js
printf 'export default ' > $W/info88.js; cat $P/blender/trinchera88_info.json >> $W/info88.js; printf ';\n' >> $W/info88.js
cd $P/three && python3 planos88.py
cp scene88.js chars88_2d.js boc88.js comp88.html planos88.json hoja.py render88.js $W/
echo "listo en $W"
