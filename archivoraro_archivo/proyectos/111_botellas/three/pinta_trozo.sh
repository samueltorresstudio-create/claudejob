#!/bin/bash
# pinta_trozo.sh TALLER A B N → repinta a calidad completa los fotogramas A–B en TALLER/frames con N navegadores (los borra antes: el motor no repinta si solo cambia el dibujo)
W=$1; A=$2; B=$3; N=${4:-2}; H=$(cd "$(dirname "$0")" && pwd); cd "$H"; mkdir -p "$W/frames"; bash sync.sh "$W" > /dev/null; cp *.py *.js "$W"/
python3 video111.py frames sub > "$W/fV.$A.json" || exit 1; cd "$W"; for f in $(seq -f %06g $A $B); do rm -f frames/f_$f.*; done
for k in $(seq 0 $((N-1))); do FR=fV.$A.json ESC=1 A=$A B=$B node render111.js parte $N $k & done; wait; echo FIN_OK $A $B
