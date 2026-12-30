# python3 hoja.py salida.jpg columnas ancho nombre… → hoja de contacto de TALLER/boc
import sys; from PIL import Image
o,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); n=sys.argv[4:]; h=w*16//9; r=-(-len(n)//c); W=Image.new('RGB',(c*(w+8)+8,r*(h+8)+8),'#17181d')
for i,k in enumerate(n): W.paste(Image.open(f'boc/{k}.jpg').resize((w,h),Image.LANCZOS),(8+i%c*(w+8),8+i//c*(h+8)))
W.save(o,quality=90)
