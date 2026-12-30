# mide por segundo: movimiento de cámara y de cada personaje (en pantalla, px/fotograma, de cabeza y manos) → dónde está parado
import json,math,sys
sys.path.insert(0,'.')
from encuadre89 import proyecta
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'frV.json'))
def act(a,b):
    f=lambda c:[*(c['foot'] if len(c['foot'])==3 else [c['foot'][0],0,c['foot'][1]])]
    d=math.dist(f(a),f(b))*220+abs((a.get('air')or 0)-(b.get('air')or 0))*220
    n=lambda v:v if isinstance(v,(int,float)) else 0
    d+=abs(n(a.get('lean'))-n(b.get('lean')))*3.5+abs(n(a.get('rot'))-n(b.get('rot')))*4
    for i in range(3): d+=abs(a['head'][i]-b['head'][i])*(.9 if i==2 else 1) if a.get('head') and b.get('head') else 0
    pa,pb=json.dumps(a.get('pose')),json.dumps(b.get('pose'))
    if pa!=pb:
        import re;x=[float(v) for v in re.findall(r'-?\d+\.?\d*',pa)];y=[float(v) for v in re.findall(r'-?\d+\.?\d*',pb)]
        if len(x)==len(y): d+=max(abs(p-q) for p,q in zip(x,y))*.5
    ra,rb=a.get('reach'),b.get('reach')
    if ra and rb: d+=max([math.dist(ra[k],rb[k])*220 for k in ra if k in rb and ra[k] and rb[k]] or [0])
    return d
for s in range(0,69):
    cam=[];A={}
    for i in range(s*30+1,min((s+1)*30,len(S))):
        a,b=S[i-1],S[i]; cam.append(math.dist(a['p'],b['p'])*100+math.dist(a['l'],b['l'])*100)
        B={c['id']:c for c in a['chars']}
        for c in b['chars']:
            if c['id'] in B: A.setdefault(c['id'],[]).append(act(B[c['id']],c))
    print(s,'cam %.1f'%(sum(cam)/max(1,len(cam))),' '.join(f"{k}:{sum(v)/len(v):.1f}" for k,v in sorted(A.items(),key=lambda x:x[0])))
