#!/bin/bash
# bash pega.sh CARPETA carpeta_video NOMBRE → mezcla CARPETA/voz.wav con CARPETA/V.wav (efectos y música del audioNN.py) y la pega en NOMBRE_sin_voz{,_SUBIR,_VER}.mp4 → NOMBRE_con_voz*.mp4.
# La imagen se COPIA (-c:v copy): ni un píxel cambia. Regla del usuario (27-12-2026): «No edites nada visualmente. Solo pones la voz».
set -e; W=$1; O=$2; N=$3; H=$(cd "$(dirname "$0")" && pwd); python3 $H/../92_lavandero/three/mezcla92.py $W
M=$(ffmpeg -hide_banner -i $W/VOZ.wav -af loudnorm=I=-15:TP=-2:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
g=$(python3 -c "import json,sys;m=json.loads(sys.argv[1]);print(round(-15-float(m['input_i']),2))" "$M")
ffmpeg -v error -y -i $W/VOZ.wav -af "volume=${g}dB,alimiter=limit=0.76:attack=3:release=80:level=disabled" -ar 48000 -c:a aac -b:a 192k $W/mezcla.m4a
for s in "" _SUBIR _VER; do [ -f $O/${N}_sin_voz$s.mp4 ] || continue; ffmpeg -v error -y -i $O/${N}_sin_voz$s.mp4 -i $W/mezcla.m4a -map 0:v -map 1:a -c copy -movflags +faststart $O/${N}_con_voz$s.mp4; done
echo "ganancia $g dB"; ffmpeg -hide_banner -i $W/mezcla.m4a -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:|LRA:" | tail -4; ls -la $O/${N}_con_voz*
