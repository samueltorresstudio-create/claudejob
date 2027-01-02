#!/bin/bash
# latido.sh TALLER → cada 8 min sube a GitHub cómo va el render (video/ESTADO_RENDER.txt), hasta que auto111.sh acaba
W=$1; H=$(cd "$(dirname "$0")" && pwd); mkdir -p $H/../video; while pgrep -f "auto111.sh $W" > /dev/null; do grep -q MONTAJE $W/auto.log && { sleep 20; continue; }
 echo "$(TZ=Europe/Madrid date '+%d-%m-%Y %H:%M') (Madrid) · $(ls $W/frames/*.jpg | wc -l) de 1957 fotogramas pintados · el render sigue vivo" > $H/../video/ESTADO_RENDER.txt; bash $H/subir.sh "111: cómo va el render"; sleep 480; done
