#!/usr/bin/env python3
"""BÚSQUEDA A FONDO: lee la página de Shorts (unos 48) de los canales vigilados con buena nota, no solo los 15 últimos.
  python3 hondo.py [nota mínima, 6]   guarda en hondo.json: id -> {t, v, c}. Se puede repetir: sigue por donde iba. Si sale 429, para."""
import sys,json,re,time,urllib.error,radar
from concurrent.futures import ThreadPoolExecutor as T
MIN=float(sys.argv[1]) if len(sys.argv)>1 else 6
C=radar.lee('canales',{}); H=radar.lee('hondo',{}); hechos={d['c'] for d in H.values() if not d.get('p')}; t0=time.time(); parar=[]
def f(a):
    if parar or time.time()-t0>45: return a,None
    try: h=radar.g('https://www.youtube.com/'+a+'/shorts?hl=en&gl=US',12)
    except urllib.error.HTTPError as e:
        if e.code==429: parar.append(1); print('429, paro')
        return a,None
    except Exception as e: return a,None
    o=[]
    def w(x):
        if isinstance(x,dict):
            v=x.get('shortsLockupViewModel')
            if v:
                i=re.search(r'"videoId": "(.*?)"',json.dumps(v)).group(1); m=re.match(r'(.*), ([\d.,]+ ?(?:thousand|million|billion|K|M)?) views',v.get('accessibilityText',''),re.S)
                if m: o.append((i,m.group(1),radar.num(m.group(2))))
            for y in x.values(): w(y)
        elif isinstance(x,list):
            for y in x: w(y)
    try: w(json.JSONDecoder().raw_decode(h,re.search(r'ytInitialData\s*=\s*(?=\{)',h).end())[0])
    except Exception as e: print(a,repr(e)[:60])
    return a,o
P=[a for a in sorted(C,key=lambda a:-C[a].get('enc',0)) if C[a].get('enc',0)>=MIN and a not in hechos and a.lower() not in radar.FUERA]
n=0
with T(4) as ex:
    for a,o in ex.map(f,P):
        if o: n+=1; [H.setdefault(i,dict(t=t,v=v,c=a)) for i,t,v in o]
radar.pon('hondo',H); print(len(P),'por mirar ·',n,'mirados ahora ·',len(H),'vídeos · con 500 mil o más:',sum(d['v']>=5e5 for d in H.values()))
