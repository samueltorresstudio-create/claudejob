#!/usr/bin/env python3
"""Visitas, duración, fecha, canal, idioma hablado y descripción de vídeos sueltos (p. ej. los que salen con WebSearch en youtube.com). python3 mirar_id.py ID ID...
Suma a hondo.json. Con 429, para."""
import sys,re,time,html,urllib.error,radar
from concurrent.futures import ThreadPoolExecutor as T
H=radar.lee('hondo',{}); U=radar.usados(); parar=[]; t0=time.time()
def f(i):
    if parar or time.time()-t0>45: return i,None
    try: h=radar.g('https://www.youtube.com/shorts/'+i,14)
    except urllib.error.HTTPError as e:
        if e.code==429: parar.append(1); print('429, paro')
        return i,None
    except Exception as e: return i,None
    b=lambda r: (re.findall(r,h) or [''])[0]
    return i,dict(t=html.unescape(b(r'<title>(.*?)</title>')).replace(' - YouTube',''),v=int(b(r'"viewCount":"?(\d+)') or 0),s=int(b(r'"lengthSeconds":"(\d+)') or 0),p=b(r'"publishDate":"(.*?)"')[:10],c=b(r'"ownerProfileUrl":"http://www.youtube.com/(.*?)"'),l=b(r'"vssId":"a\.([a-z]+)'),d=b(r'"shortDescription":"(.*?)(?<!\\)"').replace('\\n',' ')[:330])
L=[i for i in dict.fromkeys(sys.argv[1:]) if not H.get(i,{}).get('l')]
with T(5) as ex: R=[(i,d) for i,d in ex.map(f,L) if d and d['c']]
for i,d in R: H[i]=d
radar.pon('hondo',H); print(len(L),'pedidos ·',len(R),'leídos')
for i,d in sorted(R,key=lambda x:-x[1]['v']): print(f"{d['v']:>10,} {i} {d['p']} {d['s']}s {d['c'][:20]} {d['t'][:80]}\n             [{d['l']}] {d['d'][:260]}")
