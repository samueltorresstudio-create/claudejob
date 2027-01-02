#!/bin/bash
# cola111.sh TALLER K → obrero K (0…3): va cogiendo el siguiente encargo de TALLER/cola/*.job ("A B") y pinta su parte K de 4. Acaba cuando existe TALLER/cola/FIN y no queda nada
W=$1; K=$2; cd $W; export ESC=${ESC:-.75}
while true; do n=0; for j in $(ls cola/*.job 2>/dev/null | sort); do b=$(basename $j .job); [ -f cola/$b.$K.ok ] && continue; n=1; read A B P I < $j; A=$A B=$B K=${P:-1} I=${I:-0} FR=cola/$b.json node render111.js parte 4 $K 2>&1 | sed "s/^/$b /"; touch cola/$b.$K.ok; done; [ $n = 0 ] && { [ -f cola/FIN ] && break; sleep 3; }; done; echo "obrero $K fin"
