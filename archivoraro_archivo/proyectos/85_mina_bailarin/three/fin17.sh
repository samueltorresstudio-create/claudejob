#!/bin/bash
# espera al render completo (o a que se pare) y monta
W=/tmp/claude-0/s/076612206983/scratchpad/ws85; l=-1; k=0
while ! grep -q FULL_OK $W/f17.log; do n=$(ls $W/f17 | wc -l); [ $n = $l ] && k=$((k+1)) || k=0; l=$n; [ $k -ge 12 ] && { echo "RENDER PARADO en $n"; exit 1; }; sleep 15; done
ls $W/f17 | wc -l; find $W/f17 -name '*.jpg' -size -60k; python3 -I $W/saltos.py $W/f17 | grep SUELTO || echo "sin saltos sueltos"
/home/user/claudejob/archivoraro_archivo/proyectos/85_mina_bailarin/three/montar17.sh $W/f17
