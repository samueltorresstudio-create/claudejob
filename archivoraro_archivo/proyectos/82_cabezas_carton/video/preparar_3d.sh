#!/bin/bash
# Deja el espacio de trabajo del 82 EXACTAMENTE como en la sesión original (render, auditoría y comprobador).
# Uso: bash preparar_3d.sh <carpeta_de_trabajo>   (p. ej. el scratchpad/3d de la sesión)
set -e
V="$(cd "$(dirname "$0")" && pwd)"; P="$(dirname "$V")"; SK="$(cd "$V/../../../.." && pwd)/.claude/skills/archivoraro"
W="${1:?carpeta de trabajo}"; mkdir -p "$W" && cd "$W"
[ -d node_modules/three ] || { npm init -y >/dev/null; npm i three@0.170.0 >/dev/null; }      # page_q.html usa importmap → ./node_modules/three
cp "$V"/*.js "$V"/*.html "$W"/
cp "$SK"/engine_3d/pjT/audit_pjT.js "$W"/
# el decorado de Blender embebido en base64 (file:// no deja hacer fetch del .glb)
python3 -c "import base64,sys;open(sys.argv[2],'w').write('export default \"'+base64.b64encode(open(sys.argv[1],'rb').read()).decode()+'\";')" "$P/blender/trinchera82.glb" "$W/glb82.js"
mkdir -p /dev/shm/tmp
echo "listo en $W"
echo "render:     cd $W && FR82=<carpeta_fotogramas> FORCE=1 TMPDIR=/dev/shm/tmp node render82.js full 4 <0..3> [f0 f1]"
echo "auditoría:  cd $W && node audit_pjT.js $W 82 <salida.json> 0.1   (AUD_T0/AUD_T1/AUD_FAST=1 para un tramo)"
