#!/bin/bash
# bash montar99.sh TALLER [nombre] → subtítulos, sonido y los tres archivos del vídeo entero (fotogramas en TALLER/fV) → ../video/
set -e; W=$1; H=$(cd "$(dirname "$0")" && pwd); O=$H/../video; N=${2:-99_estufa_sin_voz}; mkdir -p $O; cd $H; python3 video99.py words > $W/wV.json; rm -rf $W/sV
python3 $H/../../85_mina_bailarin/three/subs85.py $W/wV.json $W/fV $W/sV & S=$!; python3 audio99.py $W/V.wav; wait $S
cd $W; ffmpeg -v error -y -framerate 30 -i sV/f_%06d.jpg -i V.wav -c:v libx264 -preset medium -crf 18 -maxrate 14M -bufsize 24M -pix_fmt yuv420p -af loudnorm=I=-15:TP=-2:LRA=11,aresample=48000,alimiter=limit=0.70:attack=2:release=60:level=disabled -ar 48000 -c:a aac -b:a 256k -shortest -movflags +faststart $O/$N.mp4
ffmpeg -v error -y -i $O/$N.mp4 -c:v libx264 -preset medium -crf 23 -maxrate 4M -bufsize 8M -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart $O/${N}_SUBIR.mp4 & A=$!
ffmpeg -v error -y -i $O/$N.mp4 -vf scale=540:-2 -c:v libx264 -preset medium -crf 27 -pix_fmt yuv420p -c:a aac -b:a 99k -movflags +faststart $O/${N}_VER.mp4 & B=$!; wait $A; wait $B; ls -la $O
