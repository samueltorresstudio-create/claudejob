#!/bin/bash
# bash tira.sh TALLER hoja.jpg columnas ancho "f0-f1/paso,f0-f1/paso…" → tiras de fotogramas del vídeo, con subtítulo (2 navegadores). NAV=1 para uno solo
W=$1; O=$2; cp "$(dirname "$0")/voz111.json" $W/; C=$3; A=$4; R=$5; H=$(cd "$(dirname "$0")" && pwd); cp $H/*.py $H/pinta111.js $H/stills.js $W/; cd $W
python3 video111.py rango "$R" sub > tira.json || exit 1; rm -rf tira; N=${NAV:-2}
for i in $(seq 0 $((N-1))); do I=$i K=$N PJN=1 TRAZO=1 timeout ${TO:-600} node stills.js tira.json tira 2>&1 | grep -v 'ERR_FILE\|^f0\|^carga' & done; wait
python3 - "$O" $C $A <<'P'
import sys,glob,os; from PIL import Image,ImageDraw
o,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); L=sorted(glob.glob('tira/*.jpg')); h=w*16//9; r=-(-len(L)//c); S=Image.new('RGB',(c*(w+4),r*(h+4)),'#17181d')
for i,k in enumerate(L):
    m=Image.open(k).resize((w,h),Image.LANCZOS); f=int(os.path.basename(k)[1:7]); d=ImageDraw.Draw(m); d.rectangle((0,0,84,13),fill='#000'); d.text((3,1),f'{f} {f/30:.2f}',fill='#fff'); S.paste(m,(i%c*(w+4),i//c*(h+4)))
S.save(o,quality=88); print(len(L),'fotogramas')
P
