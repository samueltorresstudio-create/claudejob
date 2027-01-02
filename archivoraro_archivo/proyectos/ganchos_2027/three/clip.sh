#!/bin/bash
# bash clip.sh CLIP… → fotogramas y MP4 mudo de cada clip en $W/mudo_CLIP.mp4 (si se corta, se relanza igual)
W=${W:-/tmp/claude-0/s/185890087868/scratchpad/wg}; cd $W
for c in "$@"; do python3 ganchos.py frames $c > f_$c.json; FR=f_$c.json OUTD=fr_$c PJN=1 TRAZO=1 node render110.js full 3 2>&1 | tail -3; ffmpeg -v error -y -framerate 30 -i fr_$c/f_%06d.jpg -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p mudo_$c.mp4 && echo "$c LISTO $(ls fr_$c | wc -l)"; done
