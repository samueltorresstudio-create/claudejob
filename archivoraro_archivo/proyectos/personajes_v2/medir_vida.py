# mide lo robotico: % de tiempo que cadera/pies/manos/cabeza/tronco estan casi quietos por personaje
import json,sys
F=json.load(open(sys.argv[1])); F=F if isinstance(F,list) else F['F']
P={}
for n,f in enumerate(F):
    for c in f['chars']:
        P.setdefault(c['id'],[]).append((n,c))
for k,L in P.items():
    if len(L)<60: continue
    q=dict(lean=0,head=0,mano=0,pie=0,legIK=0); m=0; leans=[]
    for (a,x),(b,y) in zip(L,L[1:]):
        if b!=a+1: continue
        m+=1; leans.append(y['lean'])
        q['lean']+=abs(y['lean']-x['lean'])<.08; h,i=(x['head'] or [0]*3),(y['head'] or [0]*3); q['head']+=sum(abs(u-v) for u,v in zip(h,i))<.5
        q['mano']+=max(sum(abs(u-v) for u,v in zip(x['pose'][s]['d'],y['pose'][s]['d'])) for s in 'LR')<2; q['pie']+=sum(abs(u-v) for u,v in zip(x['foot'],y['foot']))<.003; q['legIK']+=bool(y.get('legIK'))
    print(k,m,{a:round(100*v/m) for a,v in q.items()},'lean',round(min(leans),1),round(max(leans),1))
