#!/bin/bash
# bash todo_prueba89.sh TALLER [A B]  → estados, render completo (4 procesos, solo lo que cambia) y montaje. Antes: bash ../preparar_89.sh TALLER. ~45 fotogramas/min: lanzarlo en segundo plano
set -e; W=$1; shift; H=$(cd "$(dirname "$0")" && pwd); cp $H/*.py $H/*.js $H/*.html $W/; cd $W
for P in ${@:-A B}; do python3 prueba89.py $P frames > fr$P.json; python3 prueba89.py $P words > w$P.json; WS=$PWD FR=fr$P.json OUTD=f$P node render89.js full 4; done
bash $H/montar_prueba89.sh $W; python3 saltos.py; python3 destellos.py sA sB
