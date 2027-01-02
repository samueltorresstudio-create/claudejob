#!/bin/bash
# reanudar.sh [TALLER] → UNA SOLA ORDEN para seguir pintando el 111 en un chat nuevo por donde se quedó (render_parcial/ = fotogramas ya pintados). Vuelve enseguida: pinta, monta y sube solo, en segundo plano.
H=$(cd "$(dirname "$0")" && pwd); R=$(cd $H/../../../.. && pwd); W=${1:-/tmp/taller111}; mkdir -p $W/frames; cd $R
n=0; while read -r f; do [ -n "$f" ] && [ ! -s "$f" ] && { mkdir -p "$(dirname "$f")"; git show "HEAD:$f" > "$f" && n=$((n+1)); }; done < $H/motor_archivos.txt; echo "archivos del motor repuestos: $n"
command -v ffmpeg > /dev/null || { echo "FALTA ffmpeg: apt-get install -y ffmpeg"; exit 1; }; python3 -c "import numpy,PIL" || pip install -q numpy pillow
bash $H/sync.sh $W > /dev/null
if [ -f $H/../render_parcial/parcial.mp4 ] && [ $(ls $W/frames | wc -l) -lt 10 ]; then rm -rf $W/pq; mkdir -p $W/pq; ffmpeg -v error -i $H/../render_parcial/parcial.mp4 -qmin 1 -q:v 1 $W/pq/%05d.jpg
python3 - $W $H/../render_parcial/parcial.json <<'P'
import json,os,sys
W=sys.argv[1]; L=json.load(open(sys.argv[2])); n=0
for i,(f,h) in enumerate(L):
    a=f'{W}/pq/{i+1:05d}.jpg'
    if os.path.exists(a): os.replace(a,f'{W}/frames/f_{f:06d}.jpg'); open(f'{W}/frames/f_{f:06d}.h','w').write(h); n+=1
print('fotogramas recuperados:',n)
P
fi
[ -n "$SOLO_PREPARAR" ] && exit 0
nohup setsid bash $H/auto111.sh $W ${2:-99:99} > $W/auto.log 2>&1 &
sleep 2; nohup setsid bash $H/latido.sh $W > $W/latido.log 2>&1 &
echo "PINTANDO en $W · ver cómo va: ls $W/frames/*.jpg | wc -l ; cat $W/auto.log"
