import sys; from PIL import Image,ImageDraw
o,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); L=sys.argv[4:]; h=w*16//9; r=-(-len(L)//c); S=Image.new('RGB',(c*(w+4),r*(h+4)))
import os
for i,k in enumerate(L):
    m=Image.open(k).resize((w,h),Image.LANCZOS); d=ImageDraw.Draw(m); n=os.path.basename(k)[:-4]; n=n if not n[1:].isdigit() else '%d %.2f'%(int(n[1:]),int(n[1:])/30); d.rectangle((0,0,86,13),fill='#000'); d.text((3,1),n,fill='#fff'); S.paste(m,(i%c*(w+4),i//c*(h+4)))
S.save(o,quality=88)
