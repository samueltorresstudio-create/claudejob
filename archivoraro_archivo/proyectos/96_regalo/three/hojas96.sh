#!/bin/bash
# bash hojas96.sh TALLER → dos hojas grandes para revisar (g0.jpg y g1.jpg) y la hoja de entrega (96_bocetos.jpg)
cd $1; for g in 0 1; do ls boc/*.jpg | awk -v g=$g 'int((NR-1)/8)==g' > l; ffmpeg -loglevel error -y $(sed 's/^/-i /' l | tr '\n' ' ') -filter_complex "$(for i in 0 1 2 3 4 5 6 7; do echo -n "[$i]scale=500:-2[a$i];"; done)[a0][a1][a2][a3][a4][a5][a6][a7]xstack=inputs=8:layout=0_0|500_0|1000_0|1500_0|0_889|500_889|1000_889|1500_889" -frames:v 1 g$g.jpg; done
ffmpeg -loglevel error -y -pattern_type glob -i 'boc/*.jpg' -vf "scale=540:-2,tile=4x4:padding=8" -frames:v 1 -q:v 3 96_bocetos.jpg
