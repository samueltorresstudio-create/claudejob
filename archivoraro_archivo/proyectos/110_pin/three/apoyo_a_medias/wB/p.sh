#!/bin/bash
# p.sh hoja cols ancho rango  → vista rápida (sin sombras de personajes)
W=/tmp/claude-0/s/876868602753/scratchpad/wB; T3=/home/user/claudejob/archivoraro_archivo/proyectos/110_pin/three
bash $T3/sync.sh $W; cd $W; python3 video110.py rango "$4" sub > tp.json || exit 1
[ -n "$FULL" ] || python3 -c "
import json;F=json.load(open('tp.json'));[f.update(somP=0,sil3=0) for f in F];json.dump(F,open('tp.json','w'))"
D=d_${1%.jpg}; rm -rf $D; PJN=1 TRAZO=1 timeout ${TO:-540} node stills.js tp.json $D 2>&1 | grep -v 'ERR_FILE' > tp.log
python3 - "$D" "$1" $2 $3 <<'P'
import sys,glob,os; from PIL import Image,ImageDraw
dd,o,c,w=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); L=sorted(glob.glob(dd+"/*.jpg")); h=w*16//9; r=-(-len(L)//c); S=Image.new('RGB',(c*(w+4),r*(h+4)),'#17181d')
for i,k in enumerate(L):
    m=Image.open(k).resize((w,h),Image.LANCZOS); f=int(os.path.basename(k)[1:7]); d=ImageDraw.Draw(m); d.rectangle((0,0,84,13),fill='#000'); d.text((3,1),f'{f} {f/30:.2f}',fill='#fff'); S.paste(m,(i%c*(w+4),i//c*(h+4)))
S.save(o,quality=88); print(len(L),'fotogramas')
P
tail -3 tp.log
