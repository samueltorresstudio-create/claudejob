#!/bin/bash
# auto111.sh TALLER [HORA_TOPE HH:MM de Madrid] → lo hace TODO solo: estados, 4 navegadores, monta, y sube a GitHub. Si se corta, se relanza igual y sigue donde iba.
# Primero pinta los fotogramas pares de todo el vídeo; luego los impares. A la hora tope, los impares que falten se rellenan con el de al lado.
W=$1; TOPE=${2:-99:99}; H=$(cd "$(dirname "$0")" && pwd); export ESC=${ESC:-1}; cd $H; bash sync.sh $W > /dev/null; cp *.py *.js $W/ 2>/dev/null; cp $H/render111.js $H/pinta111.js $W/
python3 video111.py frames sub > $W/fV.json.n && mv $W/fV.json.n $W/fV.json || exit 1; cd $W; NF=$(python3 -c "import json;print(len(json.load(open('fV.json'))))")
ORD=(); [ -n "$PRIMERO" ] && ORD+=($PRIMERO)
pasada() { P=(); for k in 0 1 2 3; do A=0 K=2 I=$1 node render111.js parte 4 $k & P+=($!); done; while [ $(jobs -rp | wc -l) -gt 0 ]; do [[ $(TZ=Europe/Madrid date +%H:%M) > $TOPE && $1 = 1 ]] && { kill "${P[@]}" 2>/dev/null; echo "TOPE: se para la pasada $1"; break; }; sleep 4; done; wait; }
echo "PARES $(date +%T)"; pasada 0; echo "IMPARES $(date +%T)"; pasada 1
for v in 1 2 3 4 5; do [ "$TOPE" = 99:99 ] && [ $(ls frames/*.jpg | wc -l) -lt $NF ] && { echo "REPASO $v"; pasada 1; }; done
python3 - $NF <<'P'
import os,sys,shutil; n=0; f=lambda i: f'frames/f_{i:06d}.jpg'
for i in range(int(sys.argv[1])):
    if not os.path.exists(f(i)):
        v=next((j for d in range(1,40) for j in (i-d,i+d) if os.path.exists(f(j))),None); shutil.copy(f(v),f(i)); n+=1      # relleno (sin .h: si se relanza, se pinta de verdad)
print('RELLENADOS',n)
P
echo "MONTAJE $(date +%T)"; bash $H/montar111.sh $W && echo MONTADO_OK $(date +%T)
bash $H/subir.sh "111 «Las botellas»: vídeo montado (automático)"
