#!/bin/bash
# bash boc.sh TALLER [nombre,nombre] → pinta los bocetos en TALLER/boc (2 navegadores) y hace la hoja boc.jpg
W=$1; H=$(cd "$(dirname "$0")" && pwd); bash $H/sync.sh $W; cd $W; python3 boc100.py > stb.json || exit 1; mkdir -p boc
if [ -n "$2" ]; then python3 - "$2" <<'P'
import json,sys
q=sys.argv[1].split(',');json.dump([s for s in json.load(open('stb.json')) if s['name'].split('_')[0] in q or s['name'] in q],open('stb1.json','w'))
P
F=stb1.json; else F=stb.json; fi
for i in 0 1 2; do I=$i K=3 timeout 115 node stills.js $F boc | grep -v ERR_FILE & done; wait
ffmpeg -loglevel error -y -pattern_type glob -i 'boc/*.jpg' -vf "scale=400:-2,tile=6x3" -frames:v 1 boc.jpg; ls boc | wc -l
