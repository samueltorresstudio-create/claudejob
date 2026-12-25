#!/bin/bash
# bash montar91.sh TALLER → subtítulos, sonido y los tres archivos del vídeo entero (fotogramas en TALLER/fV) → ../video/
set -e; W=$1; H=$(cd "$(dirname "$0")" && pwd); O=$H/../video; N=${2:-91_barbero_sin_voz}; mkdir -p $O; cd $H; python3 video91.py words > $W/wV.json; rm -rf $W/sV
python3 -c "import json, video91 as X; n = len(json.load(open('$W/fP.json'))); m = round(X.TOT * 30); assert n == m, f'fotogramas pintados {n}, la voz pide {m}: repintar'"
[ -f $W/clip.wav ] && [ ! -f voz91.json ] || python3 audio_clip91.py $W/clip.wav   # el sonido aprobado del clip va dentro del vídeo entero
python3 $H/../../85_mina_bailarin/three/subs85.py $W/wV.json $W/fV $W/sV & python3 audio91.py $W/V.wav $W/clip.wav & wait
A=V.wav; if [ -f voz91.json ] && [ -z "$SIN_VOZ" ]; then python3 mezcla91.py $W; A=VOZ.wav; fi      # con la voz (voz91.py TALLER antes)
cd $W; ffmpeg -v error -y -framerate 30 -i sV/f_%06d.jpg -i $A -c:v libx264 -preset medium -crf 18 -maxrate 14M -bufsize 24M -pix_fmt yuv420p -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart $O/$N.mp4
ffmpeg -v error -y -i $O/$N.mp4 -c:v libx264 -preset medium -crf 23 -maxrate 4M -bufsize 8M -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart $O/${N}_SUBIR.mp4 &
ffmpeg -v error -y -i $O/$N.mp4 -vf scale=540:-2 -c:v libx264 -preset medium -crf 27 -pix_fmt yuv420p -c:a aac -b:a 96k -movflags +faststart $O/${N}_VER.mp4 & wait; ls -la $O
