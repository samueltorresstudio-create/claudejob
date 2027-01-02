#!/bin/bash
# r_b.sh E3,M1 2 → como r.sh, para la 2.ª tanda: taller w111b, boc111_b.py y extra111_b.js metido en la escena y en la composición
export TALLER=${TALLER:-/tmp/claude-0/s/889057456044/scratchpad/w111b}; S=$TALLER; H=$(cd "$(dirname "$0")" && pwd)
bash $H/sync.sh $S; cd $S
grep -q extra111_b escenario111.js || sed -i -e "1i import './extra111_b.js';" -e "s/import {txt} from '.\/acabado110.js';/import {txt,std} from '.\/acabado110.js';/" -e 's/^ return G;}/ EXTRA111B.tres({E,Y,U,std,txt});return G;}/' escenario111.js
grep -q extra111_b comp111.html || sed -i 's#</body>#<script src="extra111_b.js"></script></body>#' comp111.html
python3 $H/boc111_b.py c$$.json $1 2>$S/boc.log || cat $S/boc.log
for i in $(seq 0 $(($2-1))); do (K=$2 I=$i PJN=1 TRAZO=1 timeout 57 node stills.js c$$.json o 2>&1 | grep -v "NOT_FOUND" | cut -c1-260 | head -12) & done; wait; rm -f c$$.json
