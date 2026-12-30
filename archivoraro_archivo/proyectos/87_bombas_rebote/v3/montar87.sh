#!/bin/bash
# montar87.sh WS — subtítulos + audio + _VER, _SUBIR, completo y clip del efecto (WS/full = fotogramas de render87.js)
set -e
WS=${1:?WS}; H=$(cd "$(dirname "$(readlink -f "$0")")" && pwd); O=$H/../video; mkdir -p "$O"; cd "$WS"
python3 "$H/video87.py" words > w.json & python3 "$H/audio87.py" "$WS/audio87.wav" & wait
rm -rf full_s; python3 "$H/../../85_mina_bailarin/three/subs85.py" w.json ${2:-full} full_s
ffmpeg -v error -y -framerate 30 -i full_s/f_%06d.jpg -i audio87.wav -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart "$O/87_bombas_rebote.mp4"
ffmpeg -v error -y -i "$O/87_bombas_rebote.mp4" -c:v libx264 -preset medium -crf 23 -maxrate 4M -bufsize 8M -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart "$O/87_bombas_rebote_SUBIR.mp4" &
ffmpeg -v error -y -i "$O/87_bombas_rebote.mp4" -vf scale=540:-2 -c:v libx264 -preset medium -crf 27 -pix_fmt yuv420p -c:a aac -b:a 96k -movflags +faststart "$O/87_bombas_rebote_VER.mp4" &
wait; A=$(python3 -c "import sys;sys.path.insert(0,'$H');import video87 as V;print(round(V.T_BOOM-1.4,2))"); ffmpeg -v error -y -ss $A -t 5 -i "$O/87_bombas_rebote.mp4" -c:v libx264 -crf 20 -c:a aac -b:a 160k -movflags +faststart "$O/87_efecto_especial_clip.mp4"; ls -la "$O"
