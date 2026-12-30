import sys,os
from PIL import Image,ImageDraw,ImageFont
d=sys.argv[1];out=sys.argv[2];cols=int(sys.argv[3]) if len(sys.argv)>3 else 5
fs=sorted(f for f in os.listdir(d) if f.endswith('.jpg'))
w,h=360,640;rows=(len(fs)+cols-1)//cols
im=Image.new('RGB',(cols*(w+8)+8,rows*(h+40)+8),(22,22,26));dr=ImageDraw.Draw(im)
try: F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
except: F=None
for i,f in enumerate(fs):
    x=8+(i%cols)*(w+8);y=8+(i//cols)*(h+40)
    dr.text((x+4,y+6),f[:-4],fill=(255,255,255),font=F);im.paste(Image.open(os.path.join(d,f)).resize((w,h)),(x,y+34))
im.save(out,quality=88)
