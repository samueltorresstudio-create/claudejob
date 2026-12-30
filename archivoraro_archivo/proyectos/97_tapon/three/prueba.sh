#!/bin/bash
# bash prueba.sh TALLER → fotos de comprobación del agua y de los sitios (pr.jpg)
W=$1; H=$(cd "$(dirname "$0")" && pwd); bash $H/sync.sh $W; cd $W; export NODE_PATH=/opt/node22/lib/node_modules; python3 boc97.py prueba > stp.json || exit 1; for i in 0 1; do I=$i K=2 timeout 115 node stills.js stp.json pr $2 | grep -v "carga\|^t" & done; wait; ffmpeg -loglevel error -y -pattern_type glob -i 'pr/t*.jpg' -vf "scale=640:-2,tile=3x2" -frames:v 1 pr.jpg
