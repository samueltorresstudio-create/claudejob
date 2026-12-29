# hojas numeradas de los 17 bocetos para el usuario: python3 three/hojas_usuario.py (desde 108_cajero)
import glob
from PIL import Image, ImageDraw, ImageFont
P=[['01_','02_','03_','04a','04b','05_'],['05b','06_','07a','07b','07c','08_'],['09_','10a','10b','11_','12_']]
W,H,g=720,1280,16;n=0;fo=ImageFont.truetype(glob.glob('/usr/share/fonts/truetype/*/*Bold.ttf')[0],64)
for k,L in enumerate(P):
    S=Image.new('RGB',(3*W+4*g,2*H+3*g),'white');d=ImageDraw.Draw(S)
    for i,s in enumerate(L):
        m=glob.glob('bocetos/c_'+s+'*');assert len(m)==1;n+=1;x=g+(i%3)*(W+g);y=g+(i//3)*(H+g)
        S.paste(Image.open(m[0]).convert('RGB').resize((W,H),Image.LANCZOS),(x,y));d.rectangle((x,y,x+100,y+86),fill='black');d.text((x+50,y+43),str(n),font=fo,fill='#ffc83c',anchor='mm')
    S.save(f'bocetos/c_usuario_{k+1}.jpg',quality=88)
