# Encuadre automático: proyecta cajas de personajes con la misma cámara que three.js (1080x1920) y aleja la cámara
# hasta que TODOS caben (nadie cortado, caras por encima del subtítulo y≈1460).
import math
def _n(v):l=math.sqrt(sum(a*a for a in v));return [a/l for a in v]
def _c(a,b):return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
def _d(a,b):return sum(x*y for x,y in zip(a,b))
def proyecta(p,l,fov,P,W=1080,Hh=1920):
    f=_n([l[i]-p[i] for i in range(3)]);r=_n(_c(f,[0,1,0]));u=_c(r,f);v=[P[i]-p[i] for i in range(3)]
    z=_d(v,f)
    if z<=.05:return None
    t=math.tan(math.radians(fov/2));return ((_d(v,r)/(z*t*W/Hh))*.5+.5)*W,(1-(_d(v,u)/(z*t)*.5+.5))*Hh
def caja(c):
    """c=(x,yPies,z,H,brazosArriba) → esquinas aproximadas del dibujo (cabeza grande + casco)."""
    x,y,z,H=c[:4];up=c[4] if len(c)>4 else False;top=y+H*(1.18+(.3 if up else 0));w=H*.36
    return [(x+dx,yy,z+dz) for yy in (y,top) for dx in (-w,w) for dz in (-w*.3,w*.3)],(x,y+H*.85,z)
def encuadre(chars,yaw=0,elev=6,fov=40,ycen=.5,sun=None,margen=(50,90,1030,1860),cara_max=1400,lookx=0,lookz=0,dmin=2.0):
    cx=sum(c[0] for c in chars)/len(chars)+lookx;cz=sum(c[2] for c in chars)/len(chars)+lookz
    y0=min(c[1] for c in chars);y1=max(c[1]+c[3]*1.2 for c in chars);ly=y0+(y1-y0)*ycen
    a=math.radians(yaw);e=math.radians(elev);l=[cx,ly,cz]
    d=dmin
    while d<60:
        p=[cx+math.sin(a)*d*math.cos(e),ly+d*math.sin(e),cz+math.cos(a)*d*math.cos(e)];ok=True
        for c in chars:
            pts,cara=caja(c)
            for q in pts:
                s=proyecta(p,l,fov,q)
                if s is None or not(margen[0]<=s[0]<=margen[2] and margen[1]<=s[1]<=margen[3]):ok=False;break
            if not ok:break
            s=proyecta(p,l,fov,cara)
            if s[1]>cara_max:ok=False;break
        if ok:break
        d+=.1
    r=dict(p=[round(v,3) for v in p],l=[round(v,3) for v in l],fov=fov,hand=0)
    if sun:r['sun']=sun
    return r

def encuadre_pies(chars,yaw=0,elev=5,fov=40,pies=1740,sun=None,top=110,lados=(45,1035),cara_max=1440,lookx=0,lookz=0,extra=()):
    """Pone los pies más bajos en y=pies (personajes abajo, sin media pantalla de suelo vacío) y busca la cámara más cercana
    en la que todos caben enteros; si además las caras quedan por encima del subtítulo, mejor (si no, la primera que cabe)."""
    cx=sum(c[0] for c in chars)/len(chars)+lookx;cz=sum(c[2] for c in chars)/len(chars)+lookz
    a=math.radians(yaw);e=math.radians(elev);first=None
    d=2.0
    while d<60:
        lo,hi=-2.0,8.0
        for _ in range(40):
            ly=(lo+hi)/2;l=[cx,ly,cz];p=[cx+math.sin(a)*d*math.cos(e),ly+d*math.sin(e),cz+math.cos(a)*d*math.cos(e)]
            ys=[proyecta(p,l,fov,(c[0],c[1],c[2])) for c in chars];ymax=max(s_[1] for s_ in ys if s_)
            if ymax>pies:hi=ly
            else:lo=ly
        fit=p[1]>.5
        for c in chars:
            pts,cara=caja(c)
            for q in pts:
                s_=proyecta(p,l,fov,q)
                if s_ is None or not(lados[0]<=s_[0]<=lados[1] and top<=s_[1]<=1900):fit=False;break
        for q in extra:
            s_=proyecta(p,l,fov,q)
            if s_ is None or not(lados[0]<=s_[0]<=lados[1] and top<=s_[1]<=1900):fit=False
        if fit:
            caras=all(proyecta(p,l,fov,caja(c)[1])[1]<=cara_max for c in chars)
            if first is None:first=(p,l)
            if caras:break
            if d>first_d+3 if (first_d:=locals().get('first_d')) else False:p,l=first;break
            if 'first_d' not in locals() or locals()['first_d'] is None:first_d=d
        d+=.1
    if d>=60 and first:p,l=first
    r=dict(p=[round(v,3) for v in p],l=[round(v,3) for v in l],fov=fov,hand=0)
    if sun:r['sun']=sun
    return r
