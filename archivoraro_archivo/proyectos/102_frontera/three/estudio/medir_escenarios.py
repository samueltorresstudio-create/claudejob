import glob,numpy as np
from PIL import Image,ImageFilter
B='/home/user/claudejob/archivoraro_archivo/proyectos/102_frontera/bocetos/v5_sueltos/*.jpg'
def med(f,own):
    im=Image.open(f).convert('RGB')
    if own: w,h=im.size; im=im.crop((int(w*.03),int(h*.06),int(w*.89),int(h*.78)))
    im=im.resize((330,600)); a=np.asarray(im.convert('HSV')).astype(float); s=a[...,1]/255; v=a[...,2]/255
    L=np.asarray(im.convert('L')).astype(float)/255
    k=np.r_[0:380,440:600]  # sin subtitulo
    hue=a[...,0][k][(s[k]>.35)&(v[k]>.25)]*360/255
    hh=np.histogram(hue,12,(0,360))[0]; hh=hh/max(1,hh.sum())
    top=L[:90]; g=np.abs(np.diff(L,axis=1))[:90]
    e=np.abs(np.diff(L,axis=1))[k]
    cor=np.mean([L[:60,:60].mean(),L[:60,-60:].mean(),L[-60:,:60].mean(),L[-60:,-60:].mean()]); cen=L[200:380,80:250].mean()
    return dict(sat=s[k].mean(),luz=L[k].mean(),oscuro=(L[k]<.25).mean(),muy_vivo=((s[k]>.6)&(v[k]>.75)).mean(),dos_tonos=np.sort(hh)[-2:].sum(),tonos=(hh>.08).sum(),detalle_arriba=(g>.04).mean(),detalle=(e>.04).mean(),esq_centro=cor/cen)
def grp(n,fs,own):
    r=[med(f,own) for f in fs]; print(n.ljust(8),len(fs),{k:round(float(np.mean([x[k] for x in r])),2) for k in r[0]})
for v in 'v1 v2 v3 v4 v5'.split(): grp(v,sorted(glob.glob(f'm/{v}_*.png')),0)
grp('SUYOS',glob.glob('m/*.png'),0); grp('NUESTRO',sorted(glob.glob(B)),1)
