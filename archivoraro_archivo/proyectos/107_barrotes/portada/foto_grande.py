# python3 foto_grande.py TALLER salida.json grande.json → portada SIN rótulo: cada personaje se coloca en píxeles de pantalla
# (x del pie, y del pie, S = px por unidad del dibujo, d = distancia a la cámara: quien esté más cerca tapa)
import json,math,sys
W=sys.argv[1]; pi=math.pi; rad=math.radians; FPS=30
src=open(W+'/motor107.py').read()
def r3(v): return [round(x,4) for x in v]
exec(src[:src.index("# ---------- un personaje")])
def mundo(C,sx,sy,d):
    p,f,r,u,k,_=ejes(C); return [p[i]+f[i]*d+r[i]*(sx-540)/k*d-u[i]*(sy-960)/k*d for i in range(3)]
def per(C,who,x,y,S,d,L,R,**kw):   # L/R = ('p',sx,sy) punto de pantalla · ('l',dx,dy) libre
    k=ejes(C)[4]; H=S*1700*d/k; MD[who]=(H,)+MD0[who][1:]; foot=mundo(C,x,y,d); o={}
    for a,q in (('L',L),('R',R)):
        v=mano(C,who,foot,mundo(C,q[1],q[2],d),a,kw.get('lean',0)) if q[0]=='p' else libre(who,q[1],q[2],a); o[a]=dict(d=[round(n,1) for n in v],hand='fist',front=1)
    c=dict(who=who,id=who,H=H,foot=r3(foot),pose=o,legIK=dict(hip=[0,10],L=[0,0],R=[0,0],kneeOut=.2),zBias=.3,mTono=.22,look=[0,0],somP=0,noContacto=1); c.update(kw); return c
out=[]
for name,v in json.load(open(sys.argv[3])).items():
    C=v['p']+v['l']+[v['fov'],0]; post=pr(C,[-1.5,1.0,0]); print(name,'barrote en pantalla',[round(n) for n in post[:3]],file=sys.stderr)
    a,b,c=v['pr'],v['g1'],v['g2']
    ch=[per(C,'pr',*a['pos'],('p',*a['L']),('p',*a['R']),face=a['cara'],look=[.5,0],lean=3,oL=dict(k='bote107',s=.85),oR=dict(k='brocha107',s=.80,r=a.get('r',-104)),n=dict(tilt=6)),
        per(C,'g1',*b['pos'],('l',-.30,.52),('l',.40,.66),nuca=1,rayas=1,lean=-2),
        per(C,'g2',*c['pos'],('l',-.36,.92),('p',*c['R']),face='k_carcajada',look=[.6,.3],lean=-4,n=dict(tilt=7,bend=-8),oR=dict(k='dedo107',s=.95,r=c.get('r',120)))]
    out.append(dict(name=name,t=0,hora=10,p=v['p'],l=v['l'],fov=v['fov'],luzD=[-.5,.78,-.42],hemiI=.96,solI=.95,niebla=3,vin=.55,calor=0,chars=ch))
json.dump(out,open(sys.argv[2],'w'))
