import sys,numpy as np
from PIL import Image
import glob
for P in 'AB':
    F=sorted(glob.glob(f's{P}/f_*.jpg'));L=None;d=[]
    for f in F:
        a=np.asarray(Image.open(f).convert('L').resize((135,240)),dtype=float);d.append(0 if L is None else abs(a-L).mean());L=a
    d=np.array(d);m=np.median(d);pic=[(i,round(d[i],1)) for i in range(2,len(d)-1) if d[i]>3*m and d[i]>2.2*max(d[i-1],d[i+1])];print(P,len(F),'mediana',round(m,2),'quietos',int((d[1:]<.4).sum()),'saltos',pic,'max',round(d.max(),1),int(d.argmax()))
