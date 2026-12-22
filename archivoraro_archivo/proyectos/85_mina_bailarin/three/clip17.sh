#!/bin/bash
# clip de la primera escena (fotogramas 0-134) con subtítulos y sonido
W=/tmp/claude-0/s/076612206983/scratchpad/ws85; S=/home/user/claudejob/archivoraro_archivo/proyectos/85_mina_bailarin/three; export DURS=$(cat $S/../audio/durs.txt)
cd $S; SINVOZ=1 python3 -B audio85.py ../audio/voz85.wav ../audio/words85.json $W/full17.json $W/a17.wav &
cd $W; rm -rf g17 s17; FR=full17.json OUTD=g17 SEL=$(seq -s, 0 134) node render85.js full 4 > g17.log 2>&1; wait
cd $S; python3 -I subs85.py ../audio/words85.json $W/g17 $W/s17 30; mkdir -p ../render/v17; O=../render/v17/85_escena1_v17.mp4
ffmpeg -y -v error -framerate 30 -i $W/s17/f_%06d.jpg -i $W/a17.wav -t 4.4 -c:v libx264 -preset medium -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart $O
ls $W/g17 | wc -l; find $W/g17 -size -100k; ffprobe -v error -show_entries format=duration,size -of csv=p=0 $O; ffmpeg -i $O -af volumedetect -vn -f null - 2>&1 | grep -o "m[a-z]*_volume.*"; cd $W; python3 -I saltos.py g17 | grep SUELTO
