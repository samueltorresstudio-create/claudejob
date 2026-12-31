#!/bin/bash
# bash monta_todo.sh TALLER → repinta lo que falte, monta y pasa el comprobador
set -e; W=$1; H=$(cd "$(dirname "$0")" && pwd); cp $H/*.py $W/; cd $W; python3 video110.py frames sub > fV.json; python3 pistas110.py fV.json > pistas110.json 2>pistas.txt
node render110.js full 4 > render.log 2>&1; tail -1 render.log; [ -n "$SOLO" ] && exit; bash $H/montar110.sh $W; echo MONTADO
V=$H/../video/110_pin_con_voz.mp4; [ -f $V ] && python3 -I $H/../../../../.claude/skills/archivoraro/scripts/comprobador.py $V --pistas pistas110.json --escena fV.json --out $W/comp $([ -f $H/../REVISION_CON_VOZ.txt ] && echo --revision $H/../REVISION_CON_VOZ.txt) | tail -60
