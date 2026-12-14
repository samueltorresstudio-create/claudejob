#!/bin/bash
# montar86.sh — subtítulos + audio + los tres archivos de entrega del 86.
# Uso (desde three/, con el render completo en WS/frames): bash montar86.sh $WS
set -e
WS=${1:?WS}; H=$(cd "$(dirname "$0")" && pwd); OUT=$H/../video
python3 "$H/video86.py" words > "$WS/words86.json"
python3 "$H/../../85_mina_bailarin/three/subs85.py" "$WS/words86.json" "$WS/frames" "$WS/frames_s"
python3 "$H/audio86.py" "$WS/audio86.wav"
ffmpeg -v error -y -framerate 30 -i "$WS/frames_s/f_%06d.jpg" -i "$WS/audio86.wav" -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p \
  -c:a aac -b:a 192k -shortest -movflags +faststart "$OUT/86_dormilon.mp4"
ffmpeg -v error -y -i "$OUT/86_dormilon.mp4" -c:v libx264 -preset slow -crf 23 -maxrate 4M -bufsize 8M -pix_fmt yuv420p \
  -c:a aac -b:a 160k -movflags +faststart "$OUT/86_dormilon_SUBIR.mp4"
ffmpeg -v error -y -i "$OUT/86_dormilon.mp4" -vf scale=540:-2 -c:v libx264 -preset slow -crf 27 -pix_fmt yuv420p \
  -c:a aac -b:a 96k -movflags +faststart "$OUT/86_dormilon_VER.mp4"
ls -la "$OUT"
