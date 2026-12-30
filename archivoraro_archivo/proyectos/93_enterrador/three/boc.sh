#!/bin/bash
# bash boc.sh TALLER [nombre,nombre] → pinta los bocetos en TALLER/boc y hace la hoja boc.jpg
W=$1; H=$(cd "$(dirname "$0")" && pwd); bash $H/sync.sh $W; cd $W; python3 boc93.py > stb.json || exit 1; mkdir -p boc
if [ -n "$2" ]; then timeout 110 node stills.js stb.json boc $2 | grep -v ERR_FILE; else for i in 0 1 2; do I=$i K=3 timeout 115 node stills.js stb.json boc | grep -v ERR_FILE & done; wait; fi
ffmpeg -loglevel error -y -pattern_type glob -i 'boc/*.jpg' -vf "scale=400:-2,tile=5x3" -frames:v 1 boc.jpg; ls boc | wc -l
