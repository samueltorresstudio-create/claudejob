#!/bin/bash
# preparar87.sh WS — crea la carpeta de trabajo del 87 v3 (enlaces a los archivos del repo + three de npm)
set -e
WS=${1:?carpeta de trabajo}; H=$(cd "$(dirname "$0")" && pwd); P=$(cd "$H/../.." && pwd); mkdir -p "$WS"
for f in scene87.js scene87b.js comp87.html render87.js bg.js video87.py audio87.py pistas87.py montar87.sh; do ln -sfn "$H/$f" "$WS/$f"; done
for f in 82_cabezas_carton/video/caras82.js 82_cabezas_carton/video/chars82.js 82_cabezas_carton/video/page_q.html 83_tanque_cadenas/three/chars83_2d.js 85_mina_bailarin/three/chars85_2d.js 86_dormilon/three/chars86_2d.js 87_bombas_rebote/three/chars87_2d.js; do cp "$P/$f" "$WS/"; done
[ -d "$WS/node_modules/three" ] || (cd "$WS" && npm init -y >/dev/null && npm i --silent three@${THREE_V:-0.170.0})
echo "listo: $WS"
