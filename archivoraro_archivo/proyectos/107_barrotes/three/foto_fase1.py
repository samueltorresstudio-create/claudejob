# python3 foto_fase1.py fase1.json → estado del fotograma de presentación (reparto en la reja); luego PJN=1 TRAZO=1 node stills.js fase1.json carpeta
import json,math,sys,os; AQUI=os.path.dirname(os.path.abspath(__file__))
pi=math.pi; rad=math.radians; FPS=30
src=open(AQUI+'/motor107.py').read()
def r3(v): return [round(x,4) for x in v]
exec(src[:src.index("# ---------- un personaje")])
def C_(p,l,fov): return p+l+[fov,0]
def per(C,who,foot,L,Rr,**k):   # L/Rr = ('w',[x,y,z]) punto del mundo · ('l',dx,dy) libre
    f=P3(foot); o={}
    for a,q in (('L',L),('R',Rr)):
        d=mano(C,who,f,q[1],a,k.get('lean',0)) if q[0]=='w' else libre(who,q[1],q[2],a); o[a]=dict(d=[round(v,1) for v in d],hand='fist',**({} if q[-1]=='det' else {'front':1}))
    c=dict(who=who,id=k.pop('id',who),H=MD[who][0],foot=f,pose=o,legIK=dict(hip=[0,10],L=[0,0],R=[0,0],kneeOut=.2),zBias=.3,mTono=.22,look=[0,0]); c.update(k); x=pr(C,f); print(who,'x',round(x[0]),'pie',round(x[1]),'cab px',round(750*1*MD[who][0]/1700*x[3]),file=sys.stderr); return c
def st(name,p,l,fov,chars,**k):
    d=dict(name=name,t=0,hora=10,p=p,l=l,fov=fov,luzD=[-.5,.78,-.42],hemiI=.92,solI=.92,niebla=3,vin=.5,calor=0,chars=chars); d.update(k); return d
p=[-4.46,1.5,-1.45]; l=[-.36,1.36,.76]; fov=60; C=C_(p,l,fov)
ch=[per(C,'pr',[-1.15,-.50],('l',-.25,.74),('w',[-1.10,1.04,-.24]),face='k_contento',look=[.5,.1],lean=3,oL=dict(k='bote107',s=.85),oR=dict(k='brocha107',s=.74,r=-104),n=dict(tilt=5)),
 per(C,'g1',[-.95,.80],('l',-.46,.80),('l',.40,.66),nuca=1,rayas=1,lean=-2),
 per(C,'g2',[-1.27,1.265],('l',-.36,1.06),('l',.12,.96),face='k_carcajada',look=[-.6,.1],lean=4,n=dict(tilt=-6,bend=10),oL=dict(k='dedo107',s=.9,r=-96)),
 dict(ob2=dict(k='bote107',suelo=1),id='b1',foot=[-2.0,0,.44],H=1.65,pivot=[0,470],somP=0)]
json.dump([st('107_personajes_y_carcel',p,l,fov,ch)],open(sys.argv[1] if len(sys.argv)>1 else 'fase1.json','w'))
