#!/bin/bash
# previa rápida: bash previa.sh A|B paso salida  → 4 procesos y hoja de contactos
cd "$(dirname "$0")"; mkdir -p $3; python3 prueba89.py $1 frames $2 > $3.json || exit 1
for i in 0 1 2 3; do python3 -c "import json,sys;S=json.load(open('$3.json'));json.dump(S[$i::4],open('$3_$i.json','w'),separators=(',',':'))"; WS=$PWD FR=$3_$i.json OUTD=$3 timeout 170 node render89.js part 1 0 > $3_$i.log 2>&1 & done; wait; cat $3_?.log | sort | uniq -c | head; ls $3/*.jpg | wc -l
