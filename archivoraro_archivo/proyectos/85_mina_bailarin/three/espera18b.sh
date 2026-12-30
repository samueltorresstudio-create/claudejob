#!/bin/bash
W=/tmp/claude-0/s/076612206983/scratchpad/ws85; l=-1; k=0
while :; do n=$(ls $W/f18b | wc -l); [ $n = 2098 ] && break; [ $n = $l ] && k=$((k+1)) || k=0; l=$n; [ $k -ge 16 ] && { echo "RENDER PARADO en $n"; exit 1; }; sleep 15; done; sleep 5
echo "COMPLETO $(ls $W/f18b | wc -l)"; find $W/f18b -name '*.jpg' -size -90k; python3 -I $W/saltos.py $W/f18b | grep SUELTO || echo "sin saltos sueltos"
