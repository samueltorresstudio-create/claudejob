#!/bin/bash
# bash entrega90.sh TALLER [revision_a_mano.txt] → render de lo cambiado + montaje + comprobador + hojas de revisión
H=$(cd "$(dirname "$0")/.." && pwd); W=$1; S=$H/../../../.claude/skills/archivoraro/scripts; N=90_canon_medio_pintar_sinvoz; R=${2:+--revision $2}
bash $H/three/sync90.sh $W; cd $W; python3 $H/three/video90.py frames > frV.json; WS=$W FR=frV.json OUTD=fV node render90.js 4 > rV.log 2>&1; cat rV.log; grep -q TODO_OK rV.log || exit 1
bash $H/three/montar90.sh $W > mV.log 2>&1; tail -3 mV.log; cd $H/three; python3 pistas90.py $W $W/pistas.json
python3 -I $S/comprobador.py $H/video/$N.mp4 --pistas $W/pistas.json --out $W/comp $R > $W/comp.log 2>&1 & python3 -I $S/revision_final.py $H/video/${N}_VER.mp4 $W/rev 3 & wait; cut -c1-230 $W/comp.log
