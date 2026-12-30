#!/bin/bash
# espera a la última tanda, repite el arranque y monta
W=/tmp/claude-0/s/076612206983/scratchpad/ws85; cd $W
while pgrep -f "render85.js full" >/dev/null; do sleep 2; done
t=$(tr ',' '\n' < sel2.txt | wc -l); FR=full16d.json OUTD=f16s SEL=$(cat sel2.txt) node render85.js full 4 > f16s2.log 2>&1
[ $(ls f16s | wc -l) = $t ] || { echo "FALTAN fotogramas"; exit 1; }
rm -rf f16u; FR=full16d.json OUTD=f16u SEL=$(cat sel3.txt) node render85.js full 4 > f16u.log 2>&1
./montar.sh
