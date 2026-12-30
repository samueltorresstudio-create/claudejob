#!/bin/bash
# montar88.sh — subtítulos + audio + los tres archivos de entrega del 88 y el clip del efecto especial.
# Uso (desde three/): render completo en WS/frames (python3 video88.py frames > WS/frames88.json; FR=frames88.json OUTD=frames node render88.js full 4); luego bash montar88.sh $WS
set -e
WS=${1:?WS}; H=$(cd "$(dirname "$0")" && pwd); OUT=$H/../video; mkdir -p $OUT
python3 "$H/video88.py" words > "$WS/words88s.json"
python3 "$H/../../85_mina_bailarin/three/subs85.py" "$WS/words88s.json" "$WS/frames" "$WS/frames_s"
python3 "$H/audio88.py" "$WS/audio88.wav"
ffmpeg -v error -y -framerate 30 -i "$WS/frames_s/f_%06d.jpg" -i "$WS/audio88.wav" -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p \
  -c:a aac -b:a 192k -shortest -movflags +faststart "$OUT/88_arpista.mp4"
ffmpeg -v error -y -i "$OUT/88_arpista.mp4" -c:v libx264 -preset slow -crf 23 -maxrate 4M -bufsize 8M -pix_fmt yuv420p \
  -c:a aac -b:a 160k -movflags +faststart "$OUT/88_arpista_SUBIR.mp4"
ffmpeg -v error -y -i "$OUT/88_arpista.mp4" -vf scale=540:-2 -c:v libx264 -preset slow -crf 27 -pix_fmt yuv420p \
  -c:a aac -b:a 96k -movflags +faststart "$OUT/88_arpista_VER.mp4"
A=$(python3 -c "import sys;sys.path.insert(0,'$H');import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): import video88 as V
print(round(V.T_GIRA-.6,2), round(V.T_CAE+2.6-(V.T_GIRA-.6),2))")
set -- $A
ffmpeg -v error -y -ss $1 -t $2 -i "$OUT/88_arpista.mp4" -c:v libx264 -crf 20 -preset slow -c:a aac -b:a 160k -movflags +faststart "$OUT/88_efecto_especial_clip.mp4"
ls -la "$OUT"
