#!/bin/bash
# cola4.sh N: pinta lo que falte y SOLO monta si están todos los fotogramas
S=/tmp/claude-0/s/693420336761/scratchpad; P=/home/user/claudejob/archivoraro_archivo/proyectos; N=$1; NV=${2:-3}
export NODE_PATH=/opt/node22/lib/node_modules
D=$(basename $P/${N}_*); W=$S/t$N; cd $W; rm -f $S/hecho$N r.log
for i in 1 2 3; do WS=$W FR=fV.json OUTD=fV node render$N.js full $NV > r.log 2>&1; grep -q FULL_OK r.log && break; done
if ! grep -q FULL_OK r.log; then echo "$N INCOMPLETO, no se monta: $(tail -1 r.log)"; grep -m1 reintenta r.log; exit 1; fi
bash $P/$D/three/montar$N.sh $W > m.log 2>&1 || { echo "$N falla el montaje"; tail -3 m.log; exit 1; }
ffprobe -v error -show_entries format=duration -of csv=p=0 $P/$D/video/${D}_sin_voz.mp4; ls -la $P/$D/video/*.mp4; touch $S/hecho$N; echo "$N COMPLETO $(date +%H:%M)"
