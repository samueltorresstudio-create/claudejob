#!/bin/bash
# t.sh hoja cols ancho rango
W=/tmp/claude-0/s/876868602753/scratchpad/wB; T3=/home/user/claudejob/archivoraro_archivo/proyectos/110_pin/three
bash $T3/sync.sh $W; cd $W; NAV=1 TO=${TO:-115} bash $T3/tira.sh $W $1 $2 $3 "$4"
