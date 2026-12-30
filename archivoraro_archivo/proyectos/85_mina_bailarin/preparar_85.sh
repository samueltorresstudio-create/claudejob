#!/bin/bash
# Monta el espacio de trabajo del 85 (bocetos/vídeo) en una sesión nueva. Uso: bash preparar_85.sh [carpeta]
# Luego: cd carpeta && WS=$PWD node boc85.js planos85.json boc85vN [plano1,plano2]  ·  python3 hoja.py boc85vN hoja.jpg 5
set -e
W=${1:-/tmp/ws85}; mkdir -p $W
P=$(cd "$(dirname "$0")" && pwd); R=$P/..
cd $W; [ -d node_modules/three ] || { npm init -y >/dev/null; npm i three@0.170.0 >/dev/null; }
cp $R/82_cabezas_carton/video/{page_q.html,caras82.js,chars82.js} $W/
bash $R/83_tanque_cadenas/three/sync83.sh $W
f=$P/blender/tanque85.glb; [ -f $f ] || { python3 -m pip install -q --no-cache-dir bpy && python3 $P/blender/tanque85.py; }
printf 'export default "' > $W/glb85_tanque.js; base64 -w0 $f >> $W/glb85_tanque.js; printf '";\n' >> $W/glb85_tanque.js
printf 'export default ' > $W/tanque85_info.js; cat $P/blender/tanque85_info.json >> $W/tanque85_info.js; printf ';\n' >> $W/tanque85_info.js
cd $P/three && python3 hacer_scene85.py ../../83_tanque_cadenas/three/scene83.js scene85.js && python3 planos85.py
cp scene85.js desierto85.js chars85_2d.js boc85.js comp85.html planos85.json hoja.py $W/
echo "listo en $W"
