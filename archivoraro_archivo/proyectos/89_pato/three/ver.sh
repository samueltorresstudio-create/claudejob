#!/bin/bash
# bash ver.sh TALLER A|B salida "20-40,45,60-90/2" [ancho] [columnas]  → pinta solo esos fotogramas (4 procesos) y hace la tira salida.jpg
H=$(cd "$(dirname "$0")" && pwd); W=$1; (cd $H && python3 -W ignore hacer_scene89.py >/dev/null); cp $H/*.py $H/*.js $H/*.html $W/; cd $W; mkdir -p $3; rm -f $3/*
python3 prueba89.py $2 frames > $3.json || exit 1
for i in 0 1 2 3; do python3 - $3 "$4" $i <<'P'
import json,sys
o,sel,k=sys.argv[1:4];I=set()
for r in sel.split(','):
    r,p=(r.split('/')+['1'])[:2];a,b=(r.split('-')+[r])[:2] if '-' in r else (r,r);I|=set(range(int(a),int(b)+1,int(p)))
S=[s for s in json.load(open(o+'.json')) if s['idx'] in I];json.dump(S[int(k)::4],open(f'{o}_{k}.json','w'))
P
WS=$PWD FR=$3_$i.json OUTD=$3 timeout 280 node render89.js part 1 0 & done; wait
python3 tira.py $3 $3.jpg ${6:-8} ${5:-230}; ls $3/*.jpg | wc -l
