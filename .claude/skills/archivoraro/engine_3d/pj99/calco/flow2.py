import cv2,glob,numpy as np,sys
def stats(pat,crop):
    fs=sorted(glob.glob(pat));prev=None;R=[]
    for f in fs:
        g=cv2.cvtColor(cv2.imread(f),cv2.COLOR_BGR2GRAY);h=g.shape[0];g=g[int(h*crop[0]):int(h*crop[1])];g=cv2.resize(g,(192,340))
        if prev is not None:
            c=cv2.compareHist(cv2.calcHist([prev],[0],None,[32],[0,256]),cv2.calcHist([g],[0],None,[32],[0,256]),cv2.HISTCMP_CORREL)
            fl=cv2.calcOpticalFlowFarneback(prev,g,None,.5,3,15,3,5,1.2,0);med=np.median(fl.reshape(-1,2),0)
            res=np.hypot(fl[...,0]-med[0],fl[...,1]-med[1]);H,W=g.shape;yy,xx=np.mgrid[0:H,0:W]
            div=((fl[...,0]*(xx-W/2)+fl[...,1]*(yy-H/2))/((xx-W/2)**2+(yy-H/2)**2+1)).mean()
            R.append([c,np.hypot(*med),np.percentile(res,90),np.hypot(fl[...,0],fl[...,1]).mean(),div])
        prev=g
    A=np.array(R);cut=A[:,0]<.7;B=A[~cut]
    print(pat,'frames',len(A),'cortes',int(cut.sum()),'=> plano medio %.2f s'%(len(A)/30/max(1,cut.sum())))
    print('  mov. local p90 mediana %.2f | casi quietos (p90<1) %.0f%% | cámara mediana %.2f | cámara quieta %.0f%% | zoom activo %.0f%%'%(np.median(B[:,2]),100*(B[:,2]<1).mean(),np.median(B[:,1]),100*(B[:,1]<.15).mean(),100*(np.abs(B[:,4])>.002).mean()))
stats('nat/n_*.jpg',(.07,.89))
stats('our80b/n_*.jpg',(0,1))
