# Búsqueda a fondo de UNA idea (Shorts y largos, títulos ORIGINALES):
#   python3 buscar_a_fondo.py 'palabra|otra|palabra' "forma 1 de decirlo" "forma 2" …   (6–10 formas; solo enseña los que llevan alguna de las palabras)
import sys,re,json,urllib.request
sys.path.insert(0,__file__.rsplit('/',1)[0] if '/' in __file__ else '.'); R=sys.argv[1]; Q=sys.argv[2:]; K=R; sys.argv=['x','--originales']
import buscar_repes as b
from concurrent.futures import ThreadPoolExecutor
D={}
with ThreadPoolExecutor(2) as ex:
    for q,r in ex.map(b.busca,Q):
        if isinstance(r,str): print('!! sin datos:',q); continue
        for t,v,d,i in r: D.setdefault(i,(t,v,d))
def o(i):
    try: j=json.load(urllib.request.urlopen(urllib.request.Request('https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v='+i,headers=b.UA),timeout=12)); return j['title']+' · '+j['author_name']
    except Exception: return None
I=list(D)
with ThreadPoolExecutor(8) as ex: T=list(ex.map(o,I))
def n(v):
    m=re.search(r'(\d[\d.,]*)\s*(thousand|million|K|M)?(?:\s*views|\s*$)',v or ''); return 0 if not m else float(m.group(1).replace(',','').rstrip('.'))*{'thousand':1e3,'K':1e3,'million':1e6,'M':1e6}.get(m.group(2),1)
L=[(n(D[i][1]),D[i][2],t or D[i][0]+' (?)',i) for i,t in zip(I,T) if re.search(R,(t or '')+D[i][0],re.I)]
print('##',K,len(I),'vídeos,',len(L),'con la palabra')
for v,d,t,i in sorted(L,reverse=True)[:14]: print(f'{v/1e3:9.1f}k {d:>7} {t[:112]} [{i}]')
