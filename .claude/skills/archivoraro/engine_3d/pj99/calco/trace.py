import json,cv2,numpy as np
H=json.load(open('heads.json'))
# limites verticales de rasgos (en radios) por fotograma: excluir pelo/gorra arriba y rótulos/botón abajo
LIM={"6":(-.55,.12),"25":(-.5,.6),"40":(-.42,.6),"41":(-.33,.55),"44":(-.36,.55),"45":(-.42,.5),
     "47":(-.4,.55),"56":(-.33,.6),"83":(-.48,.1),"39":(-.3,.55),"110":(-.3,.6)}
TH=int(__import__('os').environ.get('TH','70'))
out={};dbg=[]
for n,(lo,hi) in LIM.items():
    cx,cy,r=H[n];im=cv2.imread(f'p{n}.png');S=6
    x0,y0=int(cx-1.3*r),int(cy-1.3*r);w=int(2.6*r)
    pad=cv2.copyMakeBorder(im,400,400,400,400,cv2.BORDER_REPLICATE)
    cr=pad[y0+400:y0+400+w,x0+400:x0+400+w]
    big=cv2.resize(cr,(w*S,w*S),interpolation=cv2.INTER_CUBIC)
    hsv=cv2.cvtColor(big,cv2.COLOR_BGR2HSV);v=cv2.GaussianBlur(hsv[...,2],(0,0),S*.6)
    bh=cv2.morphologyEx(v,cv2.MORPH_BLACKHAT,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(S*r*.35)|1,)*2))
    m=((bh>TH)&(v<150)).astype(np.uint8)*255
    yy,xx=np.mgrid[0:w*S,0:w*S]/S-1.3*r
    xx,yy=np.mgrid[0:w*S,0:w*S][::-1]/S-1.3*r
    keep=(xx**2+yy**2<(0.86*r)**2)&(yy>lo*r)&(yy<hi*r)
    m[~keep]=0
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((S*2,S*2),np.uint8))
    cs,hier=cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
    paths=[]
    for c in cs:
        a=cv2.contourArea(c)
        X=c[:,0,0]/S-1.3*r;Yc=c[:,0,1]/S-1.3*r
        if (X**2+Yc**2).max()>(0.84*r)**2 or abs(X.mean())>0.6*r: continue
        if a<(S*r*.05)**2: continue
        c=cv2.approxPolyDP(c,S*.35,True).reshape(-1,2).astype(float)
        p=[(590+(x/S-1.3*r)/r*375,775+(y/S-1.3*r)/r*375) for x,y in c]
        paths.append('M'+'L'.join(f'{x:.1f},{y:.1f}' for x,y in p)+'Z')
    out[n]=' '.join(paths)
    dbg.append(cv2.resize(cv2.cvtColor(m,cv2.COLOR_GRAY2BGR)//2+big//2,(300,300)))
json.dump(out,open('calco.json','w'))
cv2.imwrite('dbg.jpg',np.vstack([np.hstack(dbg[:6]),np.hstack(dbg[6:]+[np.zeros_like(dbg[0])])]))
print({k:len(v) for k,v in out.items()})
