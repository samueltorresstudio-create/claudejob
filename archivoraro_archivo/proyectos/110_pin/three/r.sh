#!/bin/bash
# r.sh nombres n → pinta en paralelo
S=/tmp/claude-0/s/605092331491/scratchpad; H=/home/user/claudejob/archivoraro_archivo/proyectos/110_pin/three
bash $H/sync.sh $S/w110; cd $S/w110; python3 $H/boc110.py b.json $1 2>/dev/null
for i in $(seq 0 $(($2-1))); do (K=$2 I=$i PJN=1 TRAZO=1 timeout 58 node stills.js b.json o 2>&1 | grep -v "NOT_FOUND\|carga" | cut -c1-200 | head -8) & done; wait
