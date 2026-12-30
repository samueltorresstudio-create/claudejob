#!/bin/bash
# bash ver89.sh TALLER "0-300/15,420-460" hoja.jpg [ancho] [columnas] → pinta en TALLER/fV solo esos fotogramas del vídeo completo (los que ya están al día se reutilizan) y hace la tira
H=$(cd "$(dirname "$0")" && pwd); W=$1; (cd $H && python3 -W ignore hacer_scene89.py >/dev/null) || exit 1; cp $H/*.py $H/*.js $H/*.html $W/; cd $W; mkdir -p fV; python3 video89.py frames > frV.json || exit 1
for i in 0 1 2 3; do python3 - "$2" $i <<'P'
import json,sys
sel,k=sys.argv[1:3];I=set()
for r in sel.split(','):
    r,p=(r.split('/')+['1'])[:2];a,b=r.split('-') if '-' in r else (r,r);I|=set(range(int(a),int(b)+1,int(p)))
S=[s for s in json.load(open('frV.json')) if s['idx'] in I];json.dump(S[int(k)::4],open(f'pV_{k}.json','w'));open('selV.txt','w').write(' '.join(map(str,sorted(I))))
P
WS=$PWD FR=pV_$i.json OUTD=fV timeout ${TO:-560} node render89.js part 1 0 & done; wait
python3 - $3 ${4:-230} ${5:-8} <<'P'
import sys,os
from PIL import Image,ImageDraw
o,w,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);I=[int(x) for x in open('selV.txt').read().split()];F=[(i,f'fV/f_{i:06d}.jpg') for i in I];F=[x for x in F if os.path.exists(x[1])];h=w*16//9;im=Image.new('RGB',(n*(w+4),((len(F)+n-1)//n)*(h+4)));D=ImageDraw.Draw(im)
for k,(i,f) in enumerate(F): x,y=k%n*(w+4),k//n*(h+4);im.paste(Image.open(f).resize((w,h)),(x,y));D.text((x+5,y+5),f'{i/30:.2f}',fill='yellow',stroke_width=2,stroke_fill='black',font_size=20)
im.save(o,quality=85);print(len(I),'pedidos',len(F),'pintados')
P
