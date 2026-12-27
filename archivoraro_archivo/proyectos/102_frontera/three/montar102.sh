#!/bin/bash
# bash montar102.sh TALLER → junta TALLER/frames en ../video/102_frontera_mudo.mp4 (sin sonido, para revisar). Los subtítulos ya van en los fotogramas
set -e; O=$(cd "$(dirname "$0")" && pwd)/../video; mkdir -p "$O"; ffmpeg -v error -y -framerate 30 -i "$1/frames/f_%06d.jpg" -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -movflags +faststart "$O/102_frontera_mudo.mp4"; ls -la "$O/102_frontera_mudo.mp4"
