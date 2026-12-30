#!/usr/bin/env python3
# Shorts en inglés entre MIN y MAX visitas (en miles) sobre unos temas, con su canal; sin Zack D. Films:
#   python3 buscar_exitos_ingles.py 900 9000 "prison escape story" "bank robber trick" …   (12 búsquedas por tanda, menos de 1 min)
import sys,re,json,urllib.request
sys.path.insert(0,__file__.rsplit('/',1)[0] if '/' in __file__ else '.'); lo,hi=float(sys.argv[1])*1e3,float(sys.argv[2])*1e3; Q=sys.argv[3:]; sys.argv=['x','--originales']
import buscar_repes as b
from concurrent.futures import ThreadPoolExecutor
def n(v):
    m=re.search(r'(\d[\d.,]*)\s*(thousand|million|K|M)?(?:\s*views|\s*$)',v or ''); return 0 if not m else float(m.group(1).replace(',','').rstrip('.'))*{'thousand':1e3,'K':1e3,'million':1e6,'M':1e6}.get(m.group(2),1)
def o(i):
    try: j=json.load(urllib.request.urlopen(urllib.request.Request('https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v='+i,headers=b.UA),timeout=10)); return j['title'],j['author_url'].rsplit('/',1)[-1]
    except Exception: return None,'?'
D={}
with ThreadPoolExecutor(3) as ex:
    for q,r in ex.map(b.busca,Q):
        if isinstance(r,str): print('!! sin datos:',q); continue
        for t,v,d,i in r:
            if d=='Short' and lo<=n(v)<=hi: D[i]=(n(v),t)
with ThreadPoolExecutor(8) as ex: O=dict(zip(D,ex.map(o,D)))
for i,(v,t) in sorted(D.items(),key=lambda x:-x[1][0]):
    if 'zackdfilms' not in O[i][1].lower(): print(f'{v/1e6:4.1f}M {(O[i][0] or t)[:88]} · {O[i][1]} · {i}')
