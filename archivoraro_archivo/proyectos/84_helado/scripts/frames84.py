from PIL import Image, ImageDraw, ImageFont
import textwrap
W='/tmp/claude-0/s/296024512602/scratchpad/w84'
C=lambda f:f'{W}/clip84c/f_{f:05d}.jpg'; B=lambda k:f'{W}/boc84/c_{k}.png'
items=[(C(0),'Gancho 0,0 s: «Este francotirador…» puñado subiendo'),(C(22),'Gancho 0,7 s: ¡ñam! migas'),(C(40),'Gancho 1,3 s: se aleja la cámara, el compañero se gira'),
 (C(67),'Gancho 2,2 s: segundo puñado'),(C(87),'Gancho 2,9 s: cerebro congelado'),(C(111),'Gancho 3,7 s: apunta con la boca llena'),
 (C(150),'Gancho 5,0 s: termómetro a −20 «bajo cero»'),(B('b2'),'«Su compañero le da una colleja… ¿y tú merendando nieve?»'),(B('b1'),'«Traga, coge otro puñado… y vuelve a mirar»'),
 (B('roca'),'«…mirando una sola roca»'),(B('b3'),'«Desde ese día, todos le llaman el helado»'),(B('reparto'),'«Oye, helado, ¿hoy de qué sabor?» (los demás)'),
 (B('b4'),'«El francotirador enemigo… blanco sobre blanco»'),(B('escenario'),'(plano general de la granja en ruinas)'),(B('pueblo'),'«Verás: …humo, como a una chimenea»'),
 (B('granja'),'«…el aliento del helado sale frío y no echa humo»'),(B('b5'),'«…detrás de la roca sube una nubecita blanca»'),(B('b6'),'«Su compañero se mete nieve en la boca… y dispara»')]
try: F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
except: F=ImageFont.load_default()
w,h=360,640
for part in range(2):
    its=items[part*9:part*9+9]; S=Image.new('RGB',(3*w+4*10,3*(h+70)+10),(24,24,28)); d=ImageDraw.Draw(S)
    for i,(f,t) in enumerate(its):
        n=part*9+i+1; x=10+(i%3)*(w+10); y=10+(i//3)*(h+70)
        S.paste(Image.open(f).convert('RGB').resize((w,h)),(x,y+66))
        lines=textwrap.wrap(f'{n}. {t}',30)[:2]
        for k,l in enumerate(lines): d.text((x+2,y+4+k*28),l,fill=(255,255,255),font=F)
    S.save(f'/home/user/claudejob/archivoraro_archivo/proyectos/84_helado/boc/frames84_parte{part+1}.jpg',quality=86)
