#!/bin/bash
# ver.sh CLIPS t1,t2,… → fotos sueltas y hoja de contacto (bash ver.sh noche+borra 0,1,2,3.5)
W=${W:-/tmp/claude-0/s/185890087868/scratchpad/wg}; H=$(cd "$(dirname "$0")" && pwd); bash $H/sync.sh $W >/dev/null; cd $W; python3 ganchos.py key $1 $2 > b.json || exit 1; rm -rf o; N=${N:-3}
for i in $(seq 0 $((N-1))); do (K=$N I=$i PJN=1 TRAZO=1 timeout 110 node stills.js b.json o 2>&1 | grep -v "NOT_FOUND\|carga" | cut -c1-260 | sort | uniq -c | head -12) & done; wait
python3 - $W "$1" <<'P'
import sys,json
from PIL import Image
W=sys.argv[1]; n=[s['name'] for s in json.load(open(W+'/b.json'))]; c=len(n)//len(sys.argv[2].split('+')); f=len(sys.argv[2].split('+')); w=400; h=711; S=Image.new('RGB',(c*w,f*h))
for i,k in enumerate(n):
    try: S.paste(Image.open(f'{W}/o/{k}.jpg').resize((w-4,h-4)),((i%c)*w,(i//c)*h))
    except Exception as e: print('falta',k)
S.save(W+'/hoja.jpg',quality=88)
P
