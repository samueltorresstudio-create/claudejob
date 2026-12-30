# velocidad de cámara medida en el FONDO: banda de arriba (cielo/mástiles) y de abajo (suelo), con correlación de fase.
# zoom = las dos bandas se separan; pan = lo que se mueven juntas. Cortes = respuesta baja o salto grande.
import cv2,glob,numpy as np
def run(pat,top,bot,speed,fps=30):
    fs=sorted(glob.glob(pat));H=cv2.imread(fs[0],0).shape[0]
    T=(int(H*top[0]),int(H*top[1]));B=(int(H*bot[0]),int(H*bot[1]));dist=((B[0]+B[1])-(T[0]+T[1]))/2
    win=None;prev=None;R=[]
    for f in fs:
        g=cv2.imread(f,0).astype(np.float32);W=g.shape[1]
        if win is None: win=[cv2.createHanningWindow((W,T[1]-T[0]),cv2.CV_32F),cv2.createHanningWindow((W,B[1]-B[0]),cv2.CV_32F)]
        if prev is not None:
            (tx,ty),rt=cv2.phaseCorrelate(prev[T[0]:T[1]],g[T[0]:T[1]],win[0]);(bx,by),rb=cv2.phaseCorrelate(prev[B[0]:B[1]],g[B[0]:B[1]],win[1])
            hc=cv2.compareHist(cv2.calcHist([prev.astype(np.uint8)],[0],None,[32],[0,256]),cv2.calcHist([g.astype(np.uint8)],[0],None,[32],[0,256]),cv2.HISTCMP_CORREL)
            cut=hc<.7 or (max(rt,rb)<.04)
            pan=np.hypot((tx+bx)/2,(ty+by)/2)/W*100; zoom=(by-ty)/dist*100
            R.append([cut,(tx+bx)/2/W*100,zoom,(ty+by)/2/W*100])
        prev=g
    A=np.array(R,float);shots=[];st=0
    for i in range(len(A)+1):
        if i==len(A) or A[i,0]:
            seg=A[st:i]
            if len(seg)>=8:
                # descartar saltos sueltos (barridos/cortes no detectados) para la deriva, contarlos aparte
                T_=len(seg)/fps/speed;nx=seg[:,1].sum();ny=seg[:,3].sum();drift=np.hypot(nx,ny)/T_;zm=seg[:,2].sum()/T_;pk=np.percentile(np.hypot(seg[:,1],seg[:,3]),95)*fps*speed
                shots.append([len(seg)/fps/speed,drift,zm,pk,st])
            st=i+1
    S=np.array(shots);ncut=int(A[:,0].sum());dur=len(A)/fps/speed
    print(f'== {pat}: {dur:.1f} s reales, {ncut} cortes → plano medio {dur/max(1,ncut+1):.2f} s')
    print('  deriva (pan/tilt) %%ancho/s:  mediana %.1f | p25 %.1f | p75 %.1f'%(np.median(S[:,1]),np.percentile(S[:,1],25),np.percentile(S[:,1],75)))
    print('  zoom %%/s (+ = acerca):      mediana %.1f | p25 %.1f | p75 %.1f | acercan %.0f%% | alejan %.0f%%'%(np.median(S[:,2]),np.percentile(S[:,2],25),np.percentile(S[:,2],75),100*(S[:,2]>1).mean(),100*(S[:,2]<-1).mean()))
    print('  picos dentro del plano (p95) %%ancho/s: mediana %.1f'%np.median(S[:,3]))
    print('  planos casi fijos (<1 %%/s y |zoom|<1 %%/s): %.0f%%'%(100*((S[:,1]<1)&(np.abs(S[:,2])<1)).mean()))
    if speed<1:
        for x in S: print('   n%04d  %.2fs  deriva %.1f  zoom %.1f'%(x[4]+1,x[0],x[1],x[2]))
    return S
a=run('nat/n_*.jpg',(.09,.30),(.64,.86),.5)   # grabado a x2: en tiempo real todo va a la mitad
b=run('our80b/n_*.jpg',(.05,.28),(.66,.90),1)
np.save('camvel_ref.npy',a);np.save('camvel_80.npy',b)
