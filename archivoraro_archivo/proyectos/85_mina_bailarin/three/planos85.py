# Planos de los bocetos del 85 (genera planos85.json para boc85.js) · DESIERTO 1942 (desierto85.js) y REPARTO NUEVO (chars85_2d.js).
# Coordenadas: x hacia el enemigo, z lateral. Alambre de nuestro lado en x = -10; campamento detrás (x < -12, sobre todo z < 0 para que salga al fondo).
# Reparto: bl = EL BAILARÍN (altísimo, salacot, pañuelo rojo) · sx = sargento (bajito y ancho, quepis, bigote pelirrojo) · sk = el sij (turbante, barba)
#          gd = el gordito (pañuelo y gafas de moto) · ce = comandante enemigo (gorra tropical con gafas, puro, cicatriz) · ea / eb = soldados enemigos
# Fondo:   cn = centinela con prismáticos · ca / cb = los que llenan sacos · co = cocinero · rd = radiotelegrafista
import json
from encuadre85 import encuadre_pies as EP
SUN=[0.35,0.45,0.82]
H={'bl':1.94,'sx':1.84,'sk':1.82,'gd':1.74,'ce':1.82,'ea':1.86,'eb':1.78,'cn':1.8,'ca':1.78,'cb':1.78,'co':1.76,'rd':1.82}   # 13-12: nadie bajito (el usuario)
UP={"L":{"d":[300,-470],"hand":"fist"},"R":{"d":[300,-470],"hand":"fist"}}   # brazos arriba y ABIERTOS (dx>0 = hacia FUERA en los dos brazos)
JUMP={"hip":[0,60],"L":[-22,0],"R":[22,0],"kneeOut":.5}                      # cae con los dos pies en la mina
PRISB={"L":{"d":[-10,470]},"R":{"d":[260,-120],"hand":"fist","prop":"prismaticos","ps":.9}}   # prismáticos BAJADOS (nada delante de la cara)
PRIS={"L":{"d":[-90,-560],"hand":"fist","front":1},"R":{"d":[-90,-560],"hand":"fist","prop":"prismaticos","ps":.9,"front":1}}
SENALA={"L":{"d":[-10,470]},"R":{"d":[470,-180],"hand":"fist"}}
RISA={"L":{"d":[-200,290],"front":1,"out":"down"},"R":{"d":[470,-160],"hand":"fist"}}
PALA={"L":{"d":[120,330],"front":1},"R":{"d":[260,260],"hand":"fist","prop":"pala","ps":.75,"front":1}}
SACO={"L":{"d":[-10,470]},"R":{"d":[60,-200],"out":"down","prop":"saco","ps":1.0,"front":1}}
REMUEVE={"L":{"d":[-10,470]},"R":{"d":[380,80],"hand":"fist","prop":"cucharon","ps":.8,"front":1}}
OREJA={"L":{"d":[-10,470]},"R":{"d":[40,-440],"hand":"fist","out":"out"}}
MINA=.12
# --- MOVIMIENTO copiado de la referencia del pincho (13-12): el cuerpo se inclina, la cabeza se ladea, todos MIRAN a lo que pasa ---
RISAESC={"L":{"d":[120,430],"hand":"fist"},"R":{"d":[330,-430],"hand":"fist"}}    # oficial en la escotilla: se agarra al borde con una mano y agita la otra
EQUILIBRIO={"L":{"d":[380,-60],"hand":"fist"},"R":{"d":[380,-60],"hand":"fist"}} # pisa con miedo: brazos abiertos para no caerse
VOLANDO={"L":{"d":[330,-420],"hand":"fist"},"R":{"d":[330,-420],"hand":"fist"}}
HATCH=lambda x0:(x0+0.55,1.47,-0.36)
P=[]
def shot(name,c,chars=(),t=2,sc=None,**k):
    c=dict(c);c.setdefault('sun',SUN);d=dict(name=name,t=t,sc=sc or {"x0":70,"v":0,"dir":-1},chars=list(chars));d.update(c);d.update(k);P.append(d)
FONDO=[dict(who="cn",foot=[-14.6,-6.2],face="k_chulo",pose=PRISB),dict(who="ca",foot=[-13.0,-10.2],face="k_esfuerzo",pose=PALA),dict(who="cb",foot=[-14.4,-10.9],face="k_contento",pose=SACO),
       dict(who="co",foot=[-18.6,-1.6],face="k_contento",pose=REMUEVE),dict(who="rd",foot=[-22.4,-6.0],face="k_chulo",pose=OREJA)]
# ---------- escenario y reparto ----------
shot("e1_escenario",dict(p=[-6,9,16],l=[-20,0.5,-6],fov=42,hand=0),FONDO,sc={"x0":56,"v":0,"dir":-1})
shot("e1b_campo",dict(p=[-30,8,16],l=[6,0,-2],fov=42,hand=0),sc={"x0":56,"v":0,"dir":-1})
shot("e2_reparto",EP([(-14.6,0,6,H['bl']),(-13.6,0,6,H['sx']),(-12.6,0,6,H['sk']),(-11.7,0,6,H['gd'])],yaw=0,elev=4),[
  dict(who="bl",foot=[-14.6,6],face="k_contento"),dict(who="sx",foot=[-13.6,6],face="k_rabia"),dict(who="sk",foot=[-12.6,6],face="k_chulo"),dict(who="gd",foot=[-11.7,6],face="k_sorpresa")])
shot("e3_enemigos",EP([(55.0,2.6,2.5,H['ce']),(56.0,2.6,2.5,H['ea']),(56.9,2.6,2.5,H['eb'])],yaw=0,elev=4),[
  dict(who="ce",foot=[55.0,2.5],face="k_contento"),dict(who="ea",foot=[56.0,2.5],face="k_chulo"),dict(who="eb",foot=[56.9,2.5],face="k_sorpresa")],sc={"x0":59,"v":0,"dir":-1})
shot("e4_fondo",EP([(x,0,1.6,H[w]) for w,x in [("co",-24.6),("rd",-23.7),("ca",-22.8),("cb",-21.9),("cn",-21.0)]],yaw=0,elev=4),[
  dict(who="co",foot=[-24.6,1.6],face="k_contento"),dict(who="rd",foot=[-23.7,1.6],face="k_chulo"),dict(who="ca",foot=[-22.8,1.6],face="k_esfuerzo"),dict(who="cb",foot=[-21.9,1.6],face="k_contento"),dict(who="cn",foot=[-21.0,1.6],face="k_chulo")])
# ---------- historia ----------
# b1 GANCHO: el bailarín cae con los dos pies en la mina; el sargento le grita desde detrás del alambre; al fondo el campamento trabajando
shot("b1_gancho",EP([(-7.4,MINA,3.4,H['bl'],True),(-10.8,0,4.8,H['sx'])],yaw=45,elev=6),[
  dict(who="bl",foot=[-7.4,3.4],dy=MINA,face="k_contento",pose=UP,legIK=JUMP),
  dict(who="sx",foot=[-10.8,4.8],face="k_rabia",pose=SENALA,lean=7,head=[0,10,6],look=[14,0])]+FONDO)
# b2 MOTE: baila en otra mina; el sij y el gordito se ríen detrás del alambre; al fondo el cocinero y el de la radio
shot("b2_mote",EP([(-5.9,MINA,2.7,H['bl'],True),(-10.6,0,3.9,H['sk']),(-11.0,0,2.7,H['gd'])],yaw=40,elev=6),[
  dict(who="bl",foot=[-5.9,2.7],dy=MINA,face="k_chulo",pose=UP,legIK={"hip":[0,35],"L":[-28,0],"R":[28,0],"kneeOut":.3}),
  dict(who="sk",foot=[-10.6,3.9],face="k_contento",pose=SENALA,lean=-5,head=[0,-10,-8],look=[14,0]),dict(who="gd",foot=[-11.0,2.7],face="k_contento",pose=RISA,lean=10,head=[0,24,8],look=[-12,0])]+FONDO)
# b4 COMANDANTE: en la escotilla, tras su duna, mirando con prismáticos (y el puro); dos de sus soldados al lado
hx,hy,hz=HATCH(56)
shot("b4_comandante",dict(p=[48.6,3.9,9.0],l=[56.8,4.4,0.6],fov=38,hand=0),[
  dict(who="ce",foot="hatch",up=1.0,face="k_contento",pose=RISAESC,lean=-10,head=[0,-20,-12]),dict(who="ea",foot=[58.0,0.9],dy=1.42,face="k_contento",pose=RISA,lean=8,head=[0,16,8],look=[-16,-6],flip=True),dict(who="eb",foot=[53.6,3.5],face="k_contento",pose=RISA,lean=-7,head=[0,-14,-10],look=[-16,-10],flip=True)],sc={"x0":56,"v":0,"dir":-1})
# b5 PISAN: el soldado enemigo pisa una mina… y nada; el otro detrás; el tanque esperando
shot("b5_pisan",EP([(6.5,MINA,1.25,H['ea']),(8.0,0,0.2,H['eb'])],yaw=18,elev=7),[
  dict(who="ea",foot=[6.5,1.25],dy=MINA,face="k_sorpresa",pose=EQUILIBRIO,legIK={"hip":[0,70],"L":[-40,0],"R":[40,0],"kneeOut":.6},look=[0,14],head=[0,14,4]),dict(who="eb",foot=[8.0,0.2],face="k_chulo",walk={"ph":.25},look=[-14,6])],sc={"x0":17,"v":0,"dir":-1})
# b6 AVANZA: el tanque por el mismo camino; el comandante chulo con su puro; sus soldados detrás
hx,hy,hz=HATCH(6.2)
shot("b6_avanza",EP([(hx,hy,hz,H['ce'])],yaw=-62,elev=4,pies=1100,extra=[(1.5,0,1.25)]),[dict(who="ce",foot="hatch",up=1.25,face="k_chulo",pose=SENALA,lean=6,head=[0,0,5]),
  dict(who="ea",foot=[12.6,1.6],face="k_chulo"),dict(who="eb",foot=[13.4,-.6],face="k_contento")],sc={"x0":6.2,"v":0,"dir":-1})
# b7 BUM
shot("b7_bum",dict(p=[-10,4.2,12],l=[5.0,3.0,0.0],fov=40,hand=0),[dict(who="ce",foot="hatch",up=1.25,face="k_sorpresa",pose=VOLANDO,lean=-12,head=[0,-20,-10])],t=2,sc={"x0":5.6,"v":0,"dir":-1,"tilt":-.05},mb=[[4,1.75]])
# b8 FINAL: el sargento baila en la mina de al lado; el bailarín sonríe en la suya; el sij y el gordito detrás del alambre; el comandante al fondo
hx,hy,hz=HATCH(5.6)
shot("b8_final",EP([(-7.4,MINA,3.4,H['sx'],True),(-5.9,MINA,2.7,H['bl'])],yaw=40,elev=6,pies=1720),[
  dict(who="sx",foot=[-7.4,3.4],dy=MINA,face="k_chulo",pose=UP,legIK=JUMP),dict(who="bl",foot=[-5.9,2.7],dy=MINA,face="k_contento"),
  dict(who="sk",foot=[-11.5,-2.0],face="k_contento",pose=RISA,lean=-8,head=[0,-16,-10],look=[14,0]),
  dict(who="ce",foot="hatch",up=1.25,face="k_sorpresa")],t=5,sc={"x0":5.6,"v":0,"dir":-1,"tilt":-.05},mb=[[4,1.75]])
json.dump(P,open('planos85.json','w'),indent=0);print(len(P),'planos')
