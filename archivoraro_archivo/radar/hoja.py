# Hoja de fotogramas: mkdir -p m; python3 hoja.py SALIDA.jpg ID ID…  (3 por vídeo; para elegir mirando)
import sys,os,subprocess
from concurrent.futures import ThreadPoolExecutor as T
from PIL import Image,ImageDraw
out=sys.argv[1];ids=sys.argv[2:];K=['oardefault','oar1','oar2','oar3']
def d(a):
    i,k=a;f=f'm/{i}.{k}.jpg'
    if not os.path.exists(f): subprocess.run(['curl','-sf','-m','10','-o',f,f'https://i.ytimg.com/vi/{i}/{k}.jpg'])
with T(8) as ex: list(ex.map(d,[(i,k) for i in ids for k in K]))
w,h=150,267;per=3;rows=(len(ids)+per-1)//per;W=Image.new('RGB',(per*(3*w+12),rows*(h+16)));D=ImageDraw.Draw(W)
for n,i in enumerate(ids):
    x,y=(n%per)*(3*w+12),(n//per)*(h+16);D.text((x+2,y+2),i,fill='yellow')
    for c,k in enumerate(['oar1','oar2','oar3']):
        f=f'm/{i}.{k}.jpg'
        if os.path.exists(f):
            im=Image.open(f).convert('RGB')
            if im.width>im.height: q=im.height*9//16;im=im.crop(((im.width-q)//2,0,(im.width+q)//2,im.height))
            W.paste(im.resize((w-3,h)),(x+c*w,y+15))
W.save(out)
