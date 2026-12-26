#!/bin/bash
# bash ver.sh TALLER nombre… → pinta esas fotos sueltas (nombres de boc102.py) y hace una hoja en TALLER/h.jpg
W=$1; shift; bash "$(dirname "$0")/boc.sh" $W "$(IFS=,; echo "$*")"; cd $W; F=(); for n in "$@"; do F+=($(ls boc | grep "^${n%%_*}_" | sed 's/.jpg//')); done; python3 hoja.py h.jpg ${#F[@]} 540 "${F[@]}"
