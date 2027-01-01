#!/usr/bin/env python3
"""De vídeos sueltos a sus canales enteros: python3 minar.py ID ID… → página /shorts de cada canal y lo que tenga MIN visitas o más, no usado y no español. Con 429, para."""
import sys,json,re,time,urllib.error,radar as r
from concurrent.futures import ThreadPoolExecutor as T
MIN=300e3;t0=time.time();parar=[]
def can(i):
    try: return json.loads(r.g(f'https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v={i}'))['author_url'].rsplit('/',1)[-1]
    except Exception: return None
def sh(c):
    if parar or time.time()-t0>70: return c,None
    try: h=r.g(f'https://www.youtube.com/{c}/shorts',14)
    except urllib.error.HTTPError as e:
        if e.code==429: parar.append(1)
        return c,None
    except Exception: return c,None
    o=[]
    for m in re.finditer(r'"accessibilityText":"((?:[^"\\]|\\.)*)"',h):
        a=json.loads('"'+m.group(1)+'"');k=re.match(r'(.*), ([\d.,]+ ?(?:K|M|thousand|million)?) views',a);i=re.search(r'"videoId":"([\w-]{11})"',h[m.end():m.end()+3000])
        if k and i: o.append((i.group(1),k.group(1),r.num(k.group(2))))
    return c,o
A=sys.argv[1:];
with T(6) as ex: C=[a for a in A if a[0]=='@']+[c for c in ex.map(can,[a for a in A if a[0]!='@']) if c]
C=[c for c in dict.fromkeys(C) if c.lower() not in r.FUERA]
with T(4) as ex: R=list(ex.map(sh,C))
U=r.usados();P=r.lee('pesca',{});S=[]
for c,o in R:
    for pos,(i,t,v) in enumerate(o or []):
        if v>=MIN and i not in U and not r.espanol(t): S.append((v,i,c,pos,t)); P[i]=dict(t=t,v=v,c=c,pos=pos)
r.pon('pesca',P);print(len(C),'canales ·',sum(o is not None for _,o in R),'leídos ·',sum(len(o or []) for _,o in R),'vídeos',('· 429, PARADO' if parar else ''))
for v,i,c,pos,t in sorted(S,reverse=True): print(f'{v/1e6:6.2f} {i} {c[:22]:22} n.º{pos:<3} {t[:95]}')
