# hojas para el móvil: 12 planos por hoja (4x3), en orden. Uso: python3 hojas_movil.py carpeta salida_
import sys,glob,os
from PIL import Image,ImageDraw,ImageFont
d,o=sys.argv[1:3];F=sorted(glob.glob(d+'/*.jpg'));w,h=480,853
try: f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',24)
except OSError: f=ImageFont.load_default()
for k in range(0,len(F),12):
    G=F[k:k+12];im=Image.new('RGB',(4*(w+10)+10,((len(G)+3)//4)*(h+44)+10),(18,18,24));D=ImageDraw.Draw(im)
    for i,p in enumerate(G):
        x,y=10+i%4*(w+10),8+i//4*(h+44);D.text((x+4,y+4),os.path.basename(p)[:-4].replace('_',' '),font=f,fill='white');im.paste(Image.open(p).resize((w,h)),(x,y+36))
    im.save(f'{o}{k//12+1}.jpg',quality=87)
