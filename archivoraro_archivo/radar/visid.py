#!/usr/bin/env python3
"""python3 visid.py ID… → canal, título real y visitas de cada vídeo (por la página /shorts del canal) y lo demás del canal con 450 mil o más. Quita lo ya visto (yavistas)."""
import sys,json,re,radar as r
from concurrent.futures import ThreadPoolExecutor as T
from yavistas import V as YA
def num(s):
    m=re.search(r'([\d.,]+)\s*(K|M|B|thousand|million)?',s or '')
    return float(m[1].replace(',',''))*{'K':1e3,'thousand':1e3,'M':1e6,'million':1e6,'B':1e9}.get(m[2] or '',1) if m else 0
def o(i):
    try: j=json.loads(r.g(f'https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v={i}')); return i,j['author_url'].rsplit('/',1)[-1],j['title']
    except Exception: return i,'?',''
def sh(c):
    try: h=r.g(f'https://www.youtube.com/{c}/shorts?hl=en')
    except Exception as e: return c,None
    R={}
    for m in re.finditer(r'"shortsLockupViewModel":\{"entityId":"shorts-shelf-item-([\w-]{11})","accessibilityText":"((?:[^"\\]|\\.)*)"',h):
        t=json.loads('"'+m[2]+'"'); q=re.search(r'^(.*), ([\d.,]+ ?(?:thousand|million|K|M|B)?) views',t,re.S)
        if q: R[m[1]]=(num(q[2]),q[1])
    return c,R
if __name__=='__main__':
    ids=[i for i in dict.fromkeys(sys.argv[1:]) if i not in YA]
    with T(8) as ex: A=list(ex.map(o,ids))
    with T(5) as ex: C=dict(ex.map(sh,{c for _,c,_ in A if c!='?'}))
    F=[((C.get(c) or {}).get(i,(-1,))[0],i,c,t) for i,c,t in A]
    for v,i,c,t in sorted(F,reverse=True): print(f"{v/1e6:6.2f} {i} {c[:20]:20} {t[:85]}")
    print('--- lo demás de esos canales')
    X=[(v,k,c,t) for c,R in C.items() if R for k,(v,t) in R.items() if v>=450e3 and k not in YA and k not in ids]
    for v,k,c,t in sorted(X,reverse=True): print(f"{v/1e6:6.2f} {k} {c[:20]:20} {t[:85]}")
