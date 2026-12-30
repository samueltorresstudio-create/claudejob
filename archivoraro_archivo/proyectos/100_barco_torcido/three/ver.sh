#!/bin/bash
# bash ver.sh TALLER "t1,t2,…" hoja.jpg [columnas] → hoja de fotogramas sueltos (2 navegadores a la vez)
W=$1; H=$(cd "$(dirname "$0")" && pwd); bash $H/sync.sh $W; cd $W; python3 ${PY:-video100.py} key "$2" > stv.json || exit 1; rm -rf sv; mkdir sv
for i in 0 1 2; do I=$i K=3 timeout ${TO:-600} node stills.js stv.json sv | grep -v "ERR_FILE\|carga\|^t" & done; wait
n=$(ls sv | wc -l); c=${4:-5}; ffmpeg -loglevel error -y -pattern_type glob -i 'sv/*.jpg' -vf "scale=${SC:-300}:-2,tile=${c}x$(( (n + c - 1) / c ))" -frames:v 1 $3; echo "$n fotos"
