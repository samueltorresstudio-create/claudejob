cd "$(dirname "$0")"
node boc83.js shots_clip83.json clip83v2 > clip83v2.log 2>&1
ffmpeg -loglevel error -y -framerate 30 -pattern_type glob -i 'clip83v2/c1_*.jpg' -c:v libx264 -pix_fmt yuv420p -crf 20 clip83v2/a.mp4
ffmpeg -loglevel error -y -framerate 30 -pattern_type glob -i 'clip83v2/c2_*.jpg' -c:v libx264 -pix_fmt yuv420p -crf 20 clip83v2/b.mp4
printf "file 'a.mp4'\nfile 'b.mp4'\n" > clip83v2/l.txt; ffmpeg -loglevel error -y -f concat -safe 0 -i clip83v2/l.txt -c copy clip83v2/prueba_movimiento_v2.mp4
ffmpeg -loglevel error -y -i clip83v2/prueba_movimiento_v2.mp4 -vf scale=540:-2 -c:v libx264 -crf 28 clip83v2/prueba_movimiento_v2_VER.mp4
echo CLIPV2_OK >> clip83v2.log
