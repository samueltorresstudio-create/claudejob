cd "$(dirname "$0")"
node boc83.js shots_clip83v4.json clip83v4 > clip83v4.log 2>&1
for c in c1 c2 c3; do ffmpeg -loglevel error -y -framerate 30 -pattern_type glob -i "clip83v4/${c}_*.jpg" -c:v libx264 -pix_fmt yuv420p -crf 20 clip83v4/$c.mp4; done
printf "file 'c1.mp4'\nfile 'c2.mp4'\nfile 'c3.mp4'\n" > clip83v4/l.txt; ffmpeg -loglevel error -y -f concat -safe 0 -i clip83v4/l.txt -c copy clip83v4/prueba_movimiento_v4.mp4
ffmpeg -loglevel error -y -i clip83v4/prueba_movimiento_v4.mp4 -vf scale=540:-2 -c:v libx264 -crf 28 clip83v4/prueba_movimiento_v4_VER.mp4
echo CLIPV4_OK >> clip83v4.log
