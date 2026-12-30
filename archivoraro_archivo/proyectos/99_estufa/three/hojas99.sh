#!/bin/bash
# bash hojas99.sh TALLER → hojas grandes para revisar (g0..g4.jpg, 4 fotos cada una) y la hoja de entrega (99_bocetos.jpg)
cd $1; rm -f g?.jpg; for g in 0 1 2 3 4; do L=$(ls boc/*.jpg | awk -v g=$g 'int((NR-1)/4)==g'); N=$(echo "$L" | wc -l); ffmpeg -loglevel error -y $(for f in $L; do echo -n "-i $f "; done) -filter_complex "$(for ((i=0;i<N;i++)); do echo -n "[$i]scale=700:-2[a$i];"; done)$(for ((i=0;i<N;i++)); do echo -n "[a$i]"; done)hstack=$N" -frames:v 1 -q:v 3 g$g.jpg; done
ffmpeg -loglevel error -y -pattern_type glob -i 'boc/*.jpg' -vf "scale=540:-2,tile=5x4:padding=8" -frames:v 1 -q:v 3 99_bocetos.jpg
