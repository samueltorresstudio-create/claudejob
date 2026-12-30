#!/bin/bash
# montar87n.sh WS — clip aparte del EFECTO ESPECIAL (49,9–57,6 s): final de WS/p4 + WS/p5, subtítulos y WS/a5.wav → 87_efecto_explosion*.mp4
set -e; WS=${1:?WS}; H=$(cd "$(dirname "$(readlink -f "$0")")" && pwd); cd "$WS"; J=$(mktemp -d "$WS/efecto_XXXX"); mkdir "$J/u"; A=1497
for f in p4/f_*.jpg p5/f_*.jpg; do n=$((10#$(basename $f .jpg | tr -dc 0-9))); [ $n -ge $A ] && ln -s "$WS/$f" "$J/u/"; done
python3 -c "
import sys,json; sys.path.insert(0,'.'); import video87 as V; json.dump([x for x in V.WORDS if 49.8<x[0]<57.6 and x[3]<14],open('$J/w.json','w'))"
python3 "$H/../../85_mina_bailarin/three/subs85.py" "$J/w.json" "$J/u" "$J/us"
N=$(ls "$J/us" | wc -l); T=$(python3 -c "print($N/30)"); O=$H/87_efecto_explosion
ffmpeg -v error -y -framerate 30 -start_number $A -i "$J/us/f_%06d.jpg" -ss $(python3 -c "print($A/30)") -i a5.wav -map 0:v -map 1:a -t $T -af "afade=t=in:d=0.1,afade=t=out:st=$(python3 -c "print($T-.35)"):d=0.33" -c:v libx264 -crf 19 -maxrate 12M -bufsize 20M -preset fast -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart $O.mp4
ffmpeg -v error -y -i $O.mp4 -vf scale=720:-2 -c:v libx264 -preset fast -crf 24 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart ${O}_VER.mp4; ls -la $O*
