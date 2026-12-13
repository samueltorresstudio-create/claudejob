# Planos de los bocetos del 85 (genera planos85.json para boc85.js). Coordenadas: x hacia el enemigo, z lateral; nuestra trinchera en x≈-27.
# Reparto: tq = EL BAILARÍN (flaco, boina, pecas, tirita) · sg = sargento (el que se burla) · s1, s2 = compañeros · of = comandante del tanque · al = soldados enemigos
import json
from encuadre85 import encuadre, encuadre_pies as EP
SUN=[0.35,0.45,0.82]
H={'tq':1.62,'sg':1.86,'s1':1.5,'s2':1.42,'of':1.82,'al':1.68}
UP={"L":{"d":[300,-470],"hand":"fist"},"R":{"d":[300,-470],"hand":"fist"}}   # brazos arriba y ABIERTOS (dx>0 = hacia FUERA en los dos brazos; dx<0 cruza el cuerpo y tapa la cara)
JUMP={"hip":[0,60],"L":[-22,0],"R":[22,0],"kneeOut":.5}   # aterriza con los dos pies en la mina, rodillas dobladas
PRIS={"L":{"d":[-90,-560],"hand":"fist","front":1},"R":{"d":[-90,-560],"hand":"fist","prop":"prismaticos","ps":.9,"front":1}}
MINA=.12;AIRE=0
HATCH=lambda x0:(x0+0.55,1.47,-0.36)   # pies del comandante (aprox.) con el tanque en x0 (dir -1)
P=[]
def shot(name,c,chars=(),t=2,sc=None,**k):
    c=dict(c);c.setdefault('sun',SUN);d=dict(name=name,t=t,sc=sc or {"x0":30,"v":0,"dir":-1},chars=list(chars));d.update(c);d.update(k);P.append(d)
shot("e1_escenario",dict(p=[-16,3.2,8.5],l=[4,0.6,0],fov=38,hand=0))
rep=[("tq",-15.6),("sg",-14.5),("s1",-13.4),("s2",-12.5)]
shot("e2_reparto",EP([(x,0,5,H[w]) for w,x in rep],yaw=0,elev=4),[
  dict(who="tq",foot=[-15.6,5],face="k_chulo"),dict(who="sg",foot=[-14.5,5],face="k_rabia"),dict(who="s1",foot=[-13.4,5],face="k_contento"),dict(who="s2",foot=[-12.5,5],face="k_sorpresa")])
shot("e3_enemigos",EP([(18.0,0,4,H['of']),(19.1,0,4,H['al'])],yaw=0,elev=4),[
  dict(who="of",foot=[18.0,4],face="k_contento",pose=PRIS),dict(who="al",foot=[19.1,4],face="k_chulo")])
# b1 GANCHO: en el aire encima de la mina (la mina se ve debajo), el sargento le grita detrás
shot("b1_gancho",EP([(-2.9,MINA,2.6,H['tq'],True),(-4.3,0,2.0,H['sg'])],yaw=20,elev=7),[
  dict(who="tq",foot=[-2.9,2.6],dy=MINA,air=AIRE,face="k_contento",pose=UP,legIK=JUMP),
  dict(who="sg",foot=[-4.3,2.0],face="k_rabia",pose={"L":{"d":[-10,470]},"R":{"d":[470,-180],"hand":"fist"}},flip=True)])
shot("b2_mote",EP([(-1.4,MINA,3.4,H['tq'],True),(-3.2,0,4.2,H['s1']),(-4.0,0,3.5,H['s2'])],yaw=-12,elev=7),[
  dict(who="tq",foot=[-1.4,3.4],dy=MINA,face="k_chulo",pose=UP,legIK={"hip":[0,35],"L":[-28,0],"R":[28,0],"kneeOut":.3}),
  dict(who="s1",foot=[-3.2,4.2],face="k_contento",pose={"L":{"d":[-10,470]},"R":{"d":[470,-160],"hand":"fist"}}),
  dict(who="s2",foot=[-4.0,3.5],face="k_contento")])
shot("b4_comandante",dict(p=[22.4,3.5,5.6],l=[26.3,2.9,-0.2],fov=40,hand=0),[
  dict(who="of",foot="hatch",up=1.25,face="k_contento",pose=PRIS)],sc={"x0":26,"v":0,"dir":-1})
shot("b5_pisan",EP([(6.5,MINA,1.25,H['al']),(8.0,0,0.2,H['al'])],yaw=18,elev=7),[
  dict(who="al",foot=[6.5,1.25],dy=MINA,face="k_sorpresa"),dict(who="al",id="al2",foot=[8.0,0.2],face="k_chulo")],sc={"x0":17,"v":0,"dir":-1})
hx,hy,hz=HATCH(6.2)
shot("b6_avanza",EP([(hx,hy,hz,H['of'])],yaw=-62,elev=4,pies=1100,extra=[(1.5,0,1.25)]),[dict(who="of",foot="hatch",up=1.25,face="k_chulo")],sc={"x0":6.2,"v":0,"dir":-1})
shot("b7_bum",dict(p=[-10,4.2,12],l=[5.0,3.0,0.0],fov=40,hand=0),[dict(who="of",foot="hatch",up=1.25,face="k_sorpresa")],t=2,sc={"x0":5.6,"v":0,"dir":-1,"tilt":-.05},mb=[[4,1.75]])
hx,hy,hz=HATCH(5.6)
shot("b8_final",EP([(-2.9,MINA,2.6,H['sg'],True),(-2.2,0,4.4,H['tq'])],yaw=-65,elev=6,pies=1700,extra=[(hx,hy+2.6,hz),(hx-.6,hy+.2,hz)]),[   # sargento bailando a la izq., comandante en medio al fondo, bailarín a la dcha.
  dict(who="sg",foot=[-2.9,2.6],dy=MINA,air=AIRE,face="k_chulo",pose=UP,legIK=JUMP),
  dict(who="tq",foot=[-2.2,4.4],face="k_contento"),dict(who="of",foot="hatch",up=1.25,face="k_sorpresa")],t=5,sc={"x0":5.6,"v":0,"dir":-1,"tilt":-.05},mb=[[4,1.75]])
json.dump(P,open('planos85.json','w'),indent=0);print(len(P),'planos')
