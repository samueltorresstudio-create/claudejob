#!/bin/bash
# bash sync90.sh TALLER → prepara/actualiza la carpeta de trabajo del 90 (node_modules/three tiene que estar en TALLER)
H=$(cd "$(dirname "$0")" && pwd); W=$1; P=$H/../..; mkdir -p $W; (cd $H && python3 -W ignore hacer_scene90.py) || exit 1
[ -f $H/glb90.js ] || (cd $H && python3 -c "import base64;open('glb90.js','w').write('export default \"'+base64.b64encode(open('../blender/tanques90.glb','rb').read()).decode()+'\";\n')")
cp $P/82_cabezas_carton/video/{caras82,chars82}.js $P/83_tanque_cadenas/three/chars83_2d.js $P/85_mina_bailarin/three/chars85_2d.js $P/89_pato/three/chars89_2d.js $P/80_canon_curvo/video/caras_calco.js $W/
cp $H/*.js $H/*.html $H/*.py $W/
