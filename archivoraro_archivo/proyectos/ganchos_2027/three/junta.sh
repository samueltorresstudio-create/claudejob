#!/bin/bash
# bash junta.sh → une vídeo mudo y sonido: ../clips/ganchoN_nombre.mp4
W=${W:-/tmp/claude-0/s/185890087868/scratchpad/wg}; H=$(cd "$(dirname "$0")" && pwd); i=0
for x in iguales:casas_iguales salon:furgon_en_el_salon noche:pinto_la_noche borra:borro_su_casa hoyo:precipicio_del_banco; do i=$((i+1)); c=${x%%:*}; n=${x##*:}; [ -f $W/mudo_$c.mp4 ] || continue; D=3.9; [ $c = salon ] && D=3.55
python3 $H/sonido.py $c $W/s_$c.wav; ffmpeg -v error -y -i $W/mudo_$c.mp4 -i $W/s_$c.wav -t $D -af "loudnorm=I=-15:TP=-1.5,afade=t=out:st=$(python3 -c "print($D-.1)"):d=0.1" -ar 48000 -c:v libx264 -crf 18 -preset slow -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart $H/../clips/gancho${i}_$n.mp4; done; ls -la $H/../clips
