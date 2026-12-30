#!/bin/bash
# bash montar_clip91.sh TALLER → subtítulos blancos + sonido del clip anime (fotogramas en TALLER/fC) → ../clip/
set -e; W=$1; H=$(cd "$(dirname "$0")" && pwd); O=$H/../clip; mkdir -p $O; cd $H; python3 anim91.py words > $W/wC.json; rm -rf $W/sC
python3 $H/../../85_mina_bailarin/three/subs85.py $W/wC.json $W/fC $W/sC & python3 audio_clip91.py $W/clip.wav & wait
ffmpeg -v error -y -framerate 30 -i $W/sC/f_%06d.jpg -i $W/clip.wav -c:v libx264 -preset medium -crf 19 -maxrate 16M -bufsize 24M -pix_fmt yuv420p -af loudnorm=I=-15:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart $O/91_clip_anime.mp4; ls -la $O
