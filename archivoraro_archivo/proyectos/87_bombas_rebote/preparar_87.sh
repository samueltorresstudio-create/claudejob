#!/bin/bash
# Monta el espacio de trabajo de los bocetos del 87 en una sesión nueva. Uso: bash preparar_87.sh [carpeta]
# Luego: cd carpeta && WS=$PWD node boc87.js planos87.json salida [plano1,plano2]
set -e
W=${1:-/tmp/ws87}; mkdir -p $W
P=$(cd "$(dirname "$0")" && pwd); R=$P/..
cd $W; [ -d node_modules/three ] || { npm init -y >/dev/null; npm i three@0.170.0 >/dev/null; }
cp $R/82_cabezas_carton/video/{page_q.html,caras82.js,chars82.js} $W/
cp $R/83_tanque_cadenas/three/chars83_2d.js $R/85_mina_bailarin/three/chars85_2d.js $R/86_dormilon/three/chars86_2d.js $W/
f=$P/blender/mar87.glb; [ -f $f ] || { python3 -c "import bpy" 2>/dev/null || python3 -m pip install -q --no-cache-dir bpy; python3 $P/blender/mar87.py; }
printf 'export default "' > $W/glb87.js; base64 -w0 $f >> $W/glb87.js; printf '";\n' >> $W/glb87.js
printf 'export default ' > $W/info87.js; cat $P/blender/mar87_info.json >> $W/info87.js; printf ';\n' >> $W/info87.js
S=$R/86_dormilon/three/scene86.js; a=$(grep -n '^function logoCanvas' $S | cut -d: -f1); b=$(grep -n '^const flagT=' $S | cut -d: -f1)
{ cat $P/three/scene87_main.js; sed -n "${a},$((b-1))p" $S; } > $W/scene87.js
cp $P/three/*.js $P/three/*.html $P/three/*.json $W/ 2>/dev/null || true
echo "listo en $W"
