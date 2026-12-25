#!/bin/bash
# bash ver.sh TALLER "t1,t2,…" hoja.jpg [columnas] [ancho] → hoja de fotogramas sueltos YA pasados por la tubería de movimiento (2 navegadores). SIN=1 no recalcula el movimiento.
W=$1; H=$(cd "$(dirname "$0")" && pwd); bash $H/sync.sh $W; cd $W
[ -n "$SIN" ] || { python3 video97.py frames > fV0.json || exit 1; }
export NODE_PATH=/opt/node22/lib/node_modules; node pasa97.js fV0.json stv.json "$2" || exit 1; rm -rf sv; mkdir sv
for i in 0 1; do I=$i K=2 timeout 500 node stills.js stv.json sv | grep -v "ERR_FILE\|carga\|^t" & done; wait
n=$(ls sv | wc -l); c=${4:-5}; a=${5:-300}; for f in sv/*.jpg; do b=$(basename $f .jpg); ffmpeg -loglevel error -y -i $f -vf "scale=$a:-2,drawtext=text='${b#t}':x=8:y=8:fontsize=26:fontcolor=white:box=1:boxcolor=black@0.6" sv/$b.png; done
ffmpeg -loglevel error -y -pattern_type glob -i 'sv/*.png' -vf "tile=${c}x$(( (n + c - 1) / c ))" -frames:v 1 -q:v 4 $3; echo "$n fotos"
