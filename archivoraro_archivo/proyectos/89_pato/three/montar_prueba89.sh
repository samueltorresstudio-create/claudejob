#!/bin/bash
# bash montar_prueba89.sh taller  → subtítulos + sonido + 89_prueba_v1_A.mp4 y 89_disparo_v1.mp4 (con _VER ligera)
set -e; W=$1; H=$(cd "$(dirname "$0")" && pwd); O=$H/../video; mkdir -p $O
for P in A B; do N=$([ $P = A ] && echo 89_prueba_v1 || echo 89_disparo_v1)
 rm -rf $W/s$P; python3 $H/../../85_mina_bailarin/three/subs85.py $W/w$P.json $W/f$P $W/s$P; python3 $H/audio_prueba89.py $P $W/a$P.wav
 ffmpeg -v error -y -framerate 30 -i $W/s$P/f_%06d.jpg -i $W/a$P.wav -c:v libx264 -preset medium -crf 19 -pix_fmt yuv420p -af loudnorm=I=-15:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart $O/$N.mp4
 ffmpeg -v error -y -i $O/$N.mp4 -vf scale=540:-2 -c:v libx264 -crf 26 -c:a aac -b:a 96k -movflags +faststart $O/${N}_VER.mp4; done; ls -la $O
