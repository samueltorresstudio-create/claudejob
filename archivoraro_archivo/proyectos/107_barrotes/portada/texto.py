# python3 texto.py fondo.jpg salida.jpg → pone el rótulo de la portada (dentro de y 240–1680, el recorte 3:4 del perfil)
import sys
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/opentype/inter/Inter-Black.otf'
# se recorta 32 px por lado: el motor deja una franja de color distinto en los bordes de los personajes
im=Image.open(sys.argv[1]).convert('RGB').crop((32,86,1048,1892)).resize((1080,1920),Image.LANCZOS); d=ImageDraw.Draw(im)
SIN=len(sys.argv)>3
for txt,ancho,y,col in (() if SIN else (('TIENE UN',720,262,(255,255,255)),('PLAN',660,392,(255,211,74)))):
    t=100; 
    while d.textlength(txt,font=ImageFont.truetype(F,t+2))<=ancho: t+=2
    f=ImageFont.truetype(F,t); b=d.textbbox((0,0),txt,font=f,stroke_width=16); x=540-(b[2]+b[0])/2
    d.text((x,y-b[1]+9),txt,font=f,fill=(24,16,34),stroke_width=16,stroke_fill=(24,16,34))
    d.text((x,y-b[1]),txt,font=f,fill=col,stroke_width=16,stroke_fill=(24,16,34))
    bb=d.textbbox((x,y-b[1]),txt,font=f,stroke_width=16); print(txt,t,[round(v) for v in bb])
im.save(sys.argv[2],quality=94)
