#!/bin/bash
# junta fotogramas corregidos, pone subtítulos y saca los tres archivos
set -e; export DURS=$(cat /home/user/claudejob/archivoraro_archivo/proyectos/85_mina_bailarin/audio/durs.txt)
W=/tmp/claude-0/s/076612206983/scratchpad/ws85; P=/home/user/claudejob/archivoraro_archivo/proyectos/85_mina_bailarin; cd $P/three
cp -f --remove-destination $W/f16s/*.jpg $W/f16u/*.jpg $W/fin16/; cp -f --remove-destination $W/f16v/*.jpg $W/fin16/; cp -f --remove-destination $W/f16w/*.jpg $W/fin16/
[ $(ls $W/fin16 | wc -l) = 1910 ]
rm -rf $W/sub16; python3 -I subs85.py ../audio/words85.json $W/fin16 $W/sub16 30
[ $(ls $W/sub16/*.jpg | wc -l) = 1910 ]
SINVOZ=1 python3 -B audio85.py ../audio/voz85.wav ../audio/words85.json $W/full16f.json ../audio/audio85_SIN_VOZ.wav
A=$P/audio/audio85_SIN_VOZ.wav; O=$P/render/v16; mkdir -p $O; N=$O/85_bailarin_v16
ffmpeg -y -v error -framerate 30 -i $W/sub16/f_%06d.jpg -i $A -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart $N.mp4
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $N.mp4)
VB=$(python3 -c "print(int(33*8*1024*1024/$D/1000-200))")
ffmpeg -y -v error -i $N.mp4 -vf scale=540:-2 -c:v libx264 -preset medium -crf 28 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart ${N}_VER.mp4
ffmpeg -y -v error -i $N.mp4 -c:v libx264 -preset medium -b:v ${VB}k -pass 1 -passlogfile $W/p2 -an -f null /dev/null
ffmpeg -y -v error -i $N.mp4 -c:v libx264 -preset medium -b:v ${VB}k -pass 2 -passlogfile $W/p2 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart ${N}_SUBIR.mp4
echo "MONTADO $D s"; ls -la $O
