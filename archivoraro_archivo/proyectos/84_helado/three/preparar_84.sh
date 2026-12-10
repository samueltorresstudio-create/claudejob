#!/bin/bash
# Deja el espacio de trabajo del 84 listo (fotos y, más adelante, render). Uso: bash preparar_84.sh <carpeta_de_trabajo>
# Necesita Blender como módulo solo si se rehace el decorado: python3 -m pip install --no-cache-dir bpy ; python3 ../blender/trinchera84.py (≈6 min)
set -e
T="$(cd "$(dirname "$0")" && pwd)"; P="$(dirname "$T")"; V82="$P/../82_cabezas_carton/video"; W="${1:?carpeta de trabajo}"; mkdir -p "$W" && cd "$W"
[ -d node_modules/three ] || { npm init -y >/dev/null; npm i three@0.170.0 >/dev/null; }
cp "$V82/page_q.html" "$W"/; cp "$T/scene84.js" "$W"/
python3 -c "import base64,sys;open(sys.argv[2],'w').write('export default \"'+base64.b64encode(open(sys.argv[1],'rb').read()).decode()+'\";')" "$P/blender/trinchera84.glb" "$W/glb84.js"
python3 -c "import sys;open(sys.argv[2],'w').write('export default '+open(sys.argv[1]).read()+';')" "$P/blender/puntos84.json" "$W/puntos84.js"
echo "listo en $W"
echo "fotos: cd $T && SUELO=2.089 node boc84.js $W [claves]   → $W/boc84/c_*.png"
