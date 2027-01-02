#!/bin/bash
# r.sh F0,E1 2 → pinta esos planos con 2 navegadores a la vez (salen en TALLER/o). Cambiar S si cambia la sesión
S=${TALLER:-/tmp/claude-0/s/889057456044/scratchpad/w111}; H=$(cd "$(dirname "$0")" && pwd)
bash $H/sync.sh $S; cd $S; python3 $H/boc111.py b$$.json $1 2>$S/boc.log
for i in $(seq 0 $(($2-1))); do (K=$2 I=$i PJN=1 TRAZO=1 timeout 57 node stills.js b$$.json o 2>&1 | grep -v "NOT_FOUND\|carga" | cut -c1-260 | head -8) & done; wait; rm -f b$$.json
