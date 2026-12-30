#!/bin/bash
# bocetos en 3 procesos a la vez: bash boc.sh salida [plano1,plano2]
cd "$(dirname "$0")"; O=$1; python3 - "$2" <<'P'
import json,sys
S=json.load(open('planos89.json'));o=sys.argv[1].split(',') if sys.argv[1] else None
S=[s for s in S if not o or any(s['name'].startswith(k) for k in o)]
for i in range(3): json.dump(S[i::3],open(f'_p{i}.json','w'))
P
for i in 0 1 2; do WS=$PWD timeout 280 node boc89.js _p$i.json $O > _l$i.txt 2>&1 & done; wait; grep -hE "FLOTA|ERROR|Error|PROHI" _l*.txt | grep -v ERR_FILE | cut -c1-240; ls $O | wc -l
