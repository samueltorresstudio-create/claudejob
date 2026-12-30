#!/bin/bash
# bash final92.sh TALLER → video con voz (despues de encaja92.py): subtitulos con los tiempos de la voz, mezcla y los tres archivos → ../video/92_lavandero_con_voz{,_SUBIR,_VER}.mp4
set -e; W=$1; H=$(cd "$(dirname "$0")" && pwd); O=$H/../video; N=${2:-92_lavandero_con_voz}; cd $H; rm -rf $W/sV $W/tr; mkdir -p $W/sV $W/tr/{0,1,2,3}
for f in $W/fV/f_*.jpg; do n=${f##*f_}; n=$((10#${n%.jpg})); ln -s $f $W/tr/$((n%4))/; done
for i in 0 1 2 3; do python3 $H/../../85_mina_bailarin/three/subs85.py $W/wVoz.json $W/tr/$i $W/sV & done
wait; [ -f $W/VOZ.wav ] || { python3 audio92.py $W/V.wav; python3 mezcla92.py $W; }
cd $W; ffmpeg -v error -y -framerate 30 -i sV/f_%06d.jpg -i VOZ.wav -c:v libx264 -preset fast -crf 18 -maxrate 14M -bufsize 24M -pix_fmt yuv420p -af loudnorm=I=-15:TP=-2:LRA=11,alimiter=limit=0.80:level=disabled -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart $O/$N.mp4
ffmpeg -v error -y -i $O/$N.mp4 -vf scale=540:-2 -c:v libx264 -preset fast -crf 27 -pix_fmt yuv420p -c:a aac -b:a 96k -movflags +faststart $O/${N}_VER.mp4 &
ffmpeg -v error -y -i $O/$N.mp4 -c:v libx264 -preset fast -crf 23 -maxrate 4M -bufsize 8M -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart $O/${N}_SUBIR.mp4 & wait; ls -la $O/$N*
