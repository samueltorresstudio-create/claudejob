#!/bin/bash
# bash montar89.sh TALLER → subtítulos + sonido + 89_herrero_sinvoz.mp4 con _SUBIR y _VER (fotogramas en TALLER/fV)
set -e; W=$1; H=$(cd "$(dirname "$0")" && pwd); O=$H/../video; N=${2:-89_herrero_sinvoz}; mkdir -p $O; python3 $H/video89.py words > $W/wV.json
rm -rf $W/sV; python3 $H/../../85_mina_bailarin/three/subs85.py $W/wV.json $W/fV $W/sV; python3 $H/audio89.py $W/aV.wav
ffmpeg -v error -y -framerate 30 -i $W/sV/f_%06d.jpg -i $W/aV.wav -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -af loudnorm=I=-15:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart $O/$N.mp4
ffmpeg -v error -y -i $O/$N.mp4 -c:v libx264 -preset medium -crf 23 -maxrate 4M -bufsize 8M -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart $O/${N}_SUBIR.mp4 &
ffmpeg -v error -y -i $O/$N.mp4 -vf scale=540:-2 -c:v libx264 -preset medium -crf 27 -pix_fmt yuv420p -c:a aac -b:a 96k -movflags +faststart $O/${N}_VER.mp4; wait; ls -la $O | grep $N
