import sys,os,numpy as np
from PIL import Image
from multiprocessing import Pool
D=sys.argv[1]; F=sorted(os.listdir(D))
def g(f): im=Image.open(os.path.join(D,f)); im.draft('L',(135,240)); return np.asarray(im.convert('L').resize((90,160)),np.float32)
if __name__=='__main__':
    with Pool(4) as p: A=p.map(g,F,32)
    for i in range(1,len(A)-1):
        a,b,c=A[i-1],A[i],A[i+1]; d1=abs(b-a).mean(); d2=abs(c-b).mean(); d3=abs(c-a).mean()
        if min(d1,d2)>6 and d3<.6*min(d1,d2): print('SUELTO',F[i],round(d1,1),round(d2,1),round(d3,1))
        elif d1>28: print('corte',F[i],round(d1,1))
