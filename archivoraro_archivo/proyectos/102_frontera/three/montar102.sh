#!/bin/bash
# bash montar102.sh TALLER [mudo] → fotogramas de TALLER/frames (ya llevan los subtítulos) + sonido → ../video/: completo, _SUBIR, _VER y el clip del momento especial. El WAV ya trae su volumen final: sin loudnorm
set -e; W=$1; H=$(cd "$(dirname "$0")" && pwd); O=$H/../video; mkdir -p "$O"; V=sin_voz; { [ -f "$H/voz102.json" ] || [ -f "$H/voz102_subs.json" ]; } && V=con_voz; N=102_frontera_$V; I="-framerate 30 -i $W/frames/f_%06d.jpg"
if [ "$2" = mudo ]; then ffmpeg -v error -y $I -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -movflags +faststart "$O/102_frontera_mudo.mp4"; ls -la "$O"; exit; fi
python3 "$H/audio102.py" "$W/V.wav" | sed -n 1p
ffmpeg -v error -y $I -i "$W/V.wav" -c:v libx264 -preset medium -crf 18 -maxrate 14M -bufsize 24M -pix_fmt yuv420p -c:a aac -b:a 256k -shortest -movflags +faststart "$O/$N.mp4"
A=$(cd "$H" && python3 -c "import video102 as V;print(round(V.T_TR0-1.5,2),round(V.T_TR1-V.T_TR0+3.2,2))"); set -- $A
ffmpeg -v error -y -i "$O/$N.mp4" -c:v libx264 -preset medium -crf 23 -maxrate 4M -bufsize 8M -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart "$O/${N}_SUBIR.mp4" &
ffmpeg -v error -y -i "$O/$N.mp4" -vf scale=540:-2 -c:v libx264 -preset medium -crf 27 -pix_fmt yuv420p -c:a aac -b:a 96k -movflags +faststart "$O/${N}_VER.mp4" &
ffmpeg -v error -y -ss $1 -i "$O/$N.mp4" -t $2 -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$O/102_frontera_momento_especial.mp4" & wait; ls -la "$O"
