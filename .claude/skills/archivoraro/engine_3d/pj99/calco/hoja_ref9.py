# Hoja final: referencia (filas 1 y 3) y nuestras caras en el motor (filas 2 y 4)
import re, cv2, numpy as np
src=open('trace_ref9.py').read(); F=eval(re.search(r'F = (\{.*?\n\})', src, re.S).group(1))
D='/dev/shm/ref9/nat'; M=cv2.imread('/dev/shm/ref9/hoja_motor.png'); refs=[]; ours=[]
for i,(n,(t,cx,cy,r,lo,hi)) in enumerate(F.items()):
    im=cv2.imread(f'{D}/f_{t}.png'); pad=cv2.copyMakeBorder(im,400,400,400,400,cv2.BORDER_REPLICATE)
    s=int(1.15*r); refs.append(cv2.resize(pad[int(cy)-s+400:int(cy)+s+400,int(cx)-s+400:int(cx)+s+400],(400,400),interpolation=cv2.INTER_CUBIC))
    x,y=(i%7)*400,(i//7)*470; ours.append(M[y:y+470,x:x+400])
rows=[]
for k in range(2): rows.append(np.hstack(refs[k*7:k*7+7])); rows.append(np.hstack([o[:400] for o in ours[k*7:k*7+7]]))
out=np.vstack(rows); cv2.imwrite('/home/user/claudejob/archivoraro_archivo/proyectos/ref9_caras/caras_ref9_calco.jpg',cv2.resize(out,(2240,int(out.shape[0]*2240/out.shape[1]))),[cv2.IMWRITE_JPEG_QUALITY,82])
