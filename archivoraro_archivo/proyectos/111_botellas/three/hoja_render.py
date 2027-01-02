# hoja_render.py A B N salida.jpg [columnas ancho] → hoja con N fotogramas ya pintados (carpeta frames/) entre el A y el B
import glob,sys
from PIL import Image,ImageDraw
a,b,n,o=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; C=int(sys.argv[5]) if len(sys.argv)>5 else 8; w=int(sys.argv[6]) if len(sys.argv)>6 else 232
L=[k for k in sorted(glob.glob('frames/*.jpg')) if a<=int(k[-10:-4])<=b]; L=[L[round(i*(len(L)-1)/max(1,n-1))] for i in range(min(n,len(L)))]; h=w*16//9; r=-(-len(L)//C)
S=Image.new('RGB',(C*(w+3),r*(h+3)),'#222')
for i,k in enumerate(L):
    m=Image.open(k).resize((w,h),Image.LANCZOS); d=ImageDraw.Draw(m); f=int(k[-10:-4]); d.rectangle((0,0,70,12),fill='#000'); d.text((2,0),f'{f} {f/30:.1f}',fill='#fff'); S.paste(m,(i%C*(w+3),i//C*(h+3)))
S.save(o,quality=84); print(len(L))
