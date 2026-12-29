#!/bin/bash
# bash monta_todo.sh TALLER → repinta lo que falte, monta y pasa el comprobador
set -e; W=$1; H=$(cd "$(dirname "$0")" && pwd); cp $H/*.py $W/; cd $W; python3 video108.py frames sub > fV.json; python3 pistas108.py fV.json > pistas108.json 2>pistas.txt
node render108.js full 4 > render.log 2>&1; tail -1 render.log; [ -n "$SOLO" ] && exit; bash $H/montar108.sh $W; echo MONTADO
V=$H/../video/108_barrotes_con_voz.mp4; [ -f $V ] && python3 -I $H/../../../../.claude/skills/archivoraro/scripts/comprobador.py $V --pistas pistas108.json --escena fV.json --out $W/comp $([ -f $H/../REVISION_CON_VOZ.txt ] && echo --revision $H/../REVISION_CON_VOZ.txt) | tail -60
