import cv2,numpy as np,sys
SH={'diálogo capitán (plano medio)':(196,219),'carga el queso enfadado':(338,347),'marinero hambriento (dos personajes)':(436,463),
 'primer plano paraguas':(605,630),'empuje al protagonista':(723,737),'barco enemigo acercándose':(744,766),'marineros levantan el queso':(838,858),
 'cañón de costado':(976,987),'queso volando por el cielo':(998,1014),'bandera pirata':(1100,1130),'tripulación enemiga':(1137,1152)}
def load(n,pat):
    g=cv2.imread(pat%n,0);return g
def pairT(a,b,sub):
    H,W=a.shape;mk=np.full(a.shape,255,np.uint8);mk[int(H*sub[0]):int(H*sub[1])]=0;mk[int(H*.88):]=0;mk[:int(H*.06)]=0
    p0=cv2.goodFeaturesToTrack(a,400,.01,5,mask=mk)
    p1,st,_=cv2.calcOpticalFlowPyrLK(a,b,p0,None,winSize=(21,21),maxLevel=3);ok=st.ravel()==1
    M,inl=cv2.estimateAffinePartial2D(p0[ok],p1[ok],method=cv2.LMEDS)
    return M
def shot(a,b,pat='nat/n_%04d.jpg',sub=(.36,.56),speed=.5):
    W=384;sc=1.0;tx=ty=0;rot=0;steps=[]
    for n in range(a,b):
        M=pairT(load(n,pat),load(n+1,pat),sub);s=np.hypot(M[0,0],M[1,0])
        # traslación del centro de la imagen
        c=np.array([W/2,416]);c2=M[:,:2]@c+M[:,2];d=c2-c
        tx+=d[0];ty+=d[1];sc*=s;rot+=np.degrees(np.arctan2(M[1,0],M[0,0]));steps.append(np.hypot(*d))
    T=(b-a)/30/speed
    return T,np.hypot(tx,ty)/W*100/T,(sc**(1/T)-1)*100,rot/T,np.percentile(steps,90)/W*100*30*speed
print('%-38s %6s %10s %9s %8s %10s'%('plano','s real','deriva%/s','zoom%/s','giro°/s','pico%/s'))
R=[]
for k,(a,b) in SH.items():
    r=shot(a,b);R.append(r);print('%-38s %6.2f %10.1f %9.1f %8.1f %10.1f'%((k,)+r))
R=np.array(R);print('MEDIANA %-29s %6.2f %10.1f %9.1f %8.1f %10.1f'%(('',)+tuple(np.median(np.abs(R),0))))
