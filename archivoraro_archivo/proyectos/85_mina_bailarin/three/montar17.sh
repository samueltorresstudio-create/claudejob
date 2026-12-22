#!/bin/bash
# montar17.sh carpeta_fotogramas: subtítulos + voz + música → render/v17/85_bailarin_v17{,_VER,_SUBIR}.mp4
set -e
P=/home/user/claudejob/archivoraro_archivo/proyectos/85_mina_bailarin; W=/tmp/claude-0/s/076612206983/scratchpad/ws85; . $W/env17.sh; F=$1; cd $P/three
n=$(ls $F/*.jpg | wc -l); [ $n = 2056 ] || { echo "faltan fotogramas: $n"; exit 1; }
rm -rf $W/sub17; python3 -I subs85.py ../audio/words85.json $F $W/sub17 30
python3 -B audio85.py ../audio/voz85.wav ../audio/words85.json $W/full17v.json ../audio/audio85.wav
A=$P/audio/audio85.wav; O=$P/render/v17; mkdir -p $O; N=$O/85_bailarin_v17
ffmpeg -y -v error -framerate 30 -i $W/sub17/f_%06d.jpg -i $A -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart $N.mp4
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $N.mp4); VB=$(python3 -c "print(int(33*8*1024*1024/$D/1000-200))")
ffmpeg -y -v error -i $N.mp4 -vf scale=540:-2 -c:v libx264 -preset medium -crf 28 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart ${N}_VER.mp4
ffmpeg -y -v error -i $N.mp4 -c:v libx264 -preset medium -b:v ${VB}k -pass 1 -passlogfile $W/p2 -an -f null /dev/null
ffmpeg -y -v error -i $N.mp4 -c:v libx264 -preset medium -b:v ${VB}k -pass 2 -passlogfile $W/p2 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart ${N}_SUBIR.mp4
echo "MONTADO $D"; ls -la $O
