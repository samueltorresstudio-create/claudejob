#!/usr/bin/env python3
"""Muchas búsquedas del nicho de una vez. python3 pescar.py frases.txt [mínimo] → originales que no están usados, de más visitas a menos (con canal y, si se puede, fecha). Con 429, para."""
import sys,time,json,re,urllib.error,radar as r
from concurrent.futures import ThreadPoolExecutor as T
Q=[l.strip() for l in open(sys.argv[1]) if l.strip() and l[0]!='#'];MIN=float(sys.argv[2]) if len(sys.argv)>2 else 500e3;t0=time.time();parar=[];V={}
def b(q):
    if parar or time.time()-t0>75: return q,None
    try: L=r.busca(q); time.sleep(1); return q,L
    except urllib.error.HTTPError as e:
        if e.code==429: parar.append(1)
        return q,None
    except Exception as e: return q,None
with T(4) as ex: R=list(ex.map(b,Q))
n=0
for q,L in R:
    if L is None: continue
    n+=1
    for x in L:
        if x['v']>=MIN and not (x['s'] and x['s']>130): V.setdefault(x['id'],dict(x,q=q))
U=r.usados();V={i:x for i,x in V.items() if i not in U and not r.espanol(x['t'])}
def can(i):
    try: j=json.loads(r.g(f'https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v={i}')); return i,j['author_url'].rsplit('/',1)[-1],j['title']
    except Exception: return i,'?',None
with T(6) as ex:
    for i,c,t in ex.map(can,list(V)): V[i]['c']=c; V[i]['t']=t or V[i]['t']
P=r.lee('pesca',{});nue=[i for i in V if i not in P];P.update({i:dict(t=x['t'],v=x['v'],c=x['c'],q=x['q']) for i,x in V.items()});r.pon('pesca',P)
print(n,'de',len(Q),'búsquedas ·',len(V),'vídeos ·',len(nue),'nuevos',('· 429, PARADO' if parar else ''))
for x in sorted(V.values(),key=lambda x:-x['v']): print(f"{x['v']/1e6:6.2f} {x['id']} {x['c'][:22]:22} {x['t'][:90]} {x.get('f') or ''}")
