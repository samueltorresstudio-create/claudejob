import sys,glob,os
from PIL import Image,ImageDraw
d,o,n,w=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);F=sorted(glob.glob(d+'/f_*.jpg'));
if len(sys.argv)>6: a,b=map(int,sys.argv[5:7]);F=[f for f in F if a<=int(os.path.basename(f)[2:-4])<=b]
h=w*16//9;im=Image.new('RGB',(n*(w+4),((len(F)+n-1)//n)*(h+4)));D=ImageDraw.Draw(im)
for i,f in enumerate(F):
    x,y=i%n*(w+4),i//n*(h+4);im.paste(Image.open(f).resize((w,h)),(x,y));D.text((x+5,y+5),'%.2f'%(int(os.path.basename(f)[2:-4])/30),fill='yellow',stroke_width=2,stroke_fill='black',font_size=22)
im.save(o,quality=85)
