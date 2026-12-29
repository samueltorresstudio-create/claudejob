# python3 foto_portada.py TALLER salida.json → estados de las opciones de portada (parte de three/foto_fase1.py)
import json,math,sys
W=sys.argv[1]; pi=math.pi; rad=math.radians; FPS=30
src=open(W+'/motor107.py').read()
def r3(v): return [round(x,4) for x in v]
exec(src[:src.index("# ---------- un personaje")])
def C_(p,l,fov): return p+l+[fov,0]
def per(C,who,foot,L,Rr,**k):
    f=P3(foot); o={}
    for a,q in (('L',L),('R',Rr)):
        d=mano(C,who,f,q[1],a,k.get('lean',0)) if q[0]=='w' else libre(who,q[1],q[2],a); o[a]=dict(d=[round(v,1) for v in d],hand='fist',**({} if q[-1]=='det' else {'front':1}))
    c=dict(who=who,id=k.pop('id',who),H=MD[who][0],foot=f,pose=o,legIK=dict(hip=[0,10],L=[0,0],R=[0,0],kneeOut=.2),zBias=.3,mTono=.22,look=[0,0]); c.update(k); x=pr(C,f); h=pr(C,[f[0],f[1]+MD[who][0],f[2]]); print(who,'x',round(x[0]),'pie',round(x[1]),'alto hasta',round(h[1]),file=sys.stderr); return c
def st(name,p,l,fov,chars,**k):
    d=dict(name=name,t=0,hora=10,p=p,l=l,fov=fov,luzD=[-.5,.78,-.42],hemiI=.96,solI=.95,niebla=3,vin=.55,calor=0,chars=chars); d.update(k); return d
def escena(name,p,l,fov,cara='k_pillo',guardia=(-.95,.80),preso=(-1.15,-.50),bote=True,look=(.55,0),tilt=6,mano_=(-1.10,1.04,-.24),brazoG=(-.46,.80),otro=None,**k):
    print('--',name,file=sys.stderr); C=C_(p,l,fov)
    pr_=per(C,'pr',list(preso),('l',-.25,.74),('w',list(mano_)),face=cara,look=list(look),lean=3,oL=dict(k='bote107',s=.85),oR=dict(k='brocha107',s=.80,r=-104),n=dict(tilt=tilt))
    g=per(C,'g1',list(guardia),('l',*brazoG),('l',.40,.66),nuca=1,rayas=1,lean=-2)
    ch=[pr_,g]
    if otro:
        ch.append(per(C,'g2',list(otro),('l',-.36,1.06),('l',.12,.96),face='k_carcajada',look=[-.6,.1],lean=4,n=dict(tilt=-6,bend=10),oL=dict(k='dedo107',s=.9,r=-96)))
    if bote: ch.append(dict(ob2=dict(k='bote107',suelo=1),id='b1',foot=[-2.0,0,.44],H=1.65,pivot=[0,470],somP=0))
    return st(name,p,l,fov,ch,**k)
V=json.load(open(sys.argv[3])) if len(sys.argv)>3 else {}
json.dump([escena(n,**v) for n,v in V.items()],open(sys.argv[2],'w'))
