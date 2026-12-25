#!/bin/bash
# bash ver.sh TALLER "t1,t2,…" hoja.jpg [columnas] [ancho] → hoja de fotogramas sueltos (2 navegadores a la vez)
W=$1; H=$(cd "$(dirname "$0")" && pwd); bash $H/sync.sh $W; cd $W; python3 $H/video99.py key "$2" > stv.json || exit 1; rm -rf sv; mkdir sv
for i in 0 1; do I=$i K=2 timeout 115 node stills.js stv.json sv | grep -v "ERR_FILE\|carga\|^t" & done; wait
n=$(ls sv | wc -l); c=${4:-5}; ffmpeg -loglevel error -y -pattern_type glob -i 'sv/*.jpg' -vf "scale=${5:-360}:-2,tile=${c}x$(( (n + c - 1) / c ))" -frames:v 1 $3; echo "$n fotos"
