# Shorts (sp=EgIQCQ==) y vídeos por visitas para muchas búsquedas; >=0,9 M
import sys,re,json,urllib.request,urllib.parse
Q=[q for q in open(sys.argv[1]).read().split('\n') if q.strip()]; out=sys.argv[2]
sys.argv=['x','--originales']; sys.path.insert(0,'/home/user/claudejob/.claude/skills/archivoraro/scripts')
import buscar_repes as b
from concurrent.futures import ThreadPoolExecutor
def n(v):
    m=re.search(r'([\d.,]+)\s*(thousand|million|K|M|mil|millones)?\b',v or ''); return 0 if not m else float(m[1].replace(',','').rstrip('.') or 0)*{'thousand':1e3,'K':1e3,'mil':1e3,'million':1e6,'M':1e6,'millones':1e6}.get(m[2],1)
D={}
def q1(a):
    q,sp=a
    try:
        h=urllib.request.urlopen(urllib.request.Request('https://www.youtube.com/results?hl=en&gl=US&sp='+sp+'&search_query='+urllib.parse.quote(q),headers=b.UA),timeout=12).read().decode('utf8','ignore')
        m=re.search(r'ytInitialData\s*=\s*(?=\{)',h); R=[]; b.anda(json.JSONDecoder().raw_decode(h,m.end())[0],R); return R
    except Exception as e: return repr(e)[:50]
with ThreadPoolExecutor(1) as ex:
    for (a,R) in zip([(q,sp) for q in Q for sp in ('EgIQCQ%3D%3D',)], ex.map(q1,[(q,sp) for q in Q for sp in ('EgIQCQ%3D%3D',)])):
        if isinstance(R,str): print('!!',a,R); continue
        for t in R:
            if t[3]: D[t[3]]=(n(t[1]),t[0][:85],t[2])
def a(i):
    try: return i,json.load(urllib.request.urlopen(urllib.request.Request('https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v='+i,headers=b.UA),timeout=8))['author_url'].split('/')[-1]
    except Exception: return i,'?'
G=[i for i in D if D[i][0]>=9e5]
with ThreadPoolExecutor(8) as ex: A=dict(ex.map(a,G))
json.dump({i:[*D[i],A.get(i,'')] for i in D},open(out,'w'))
print(len(D),'vídeos;',len(G),'de >=0,9 M')
for i in sorted(G,key=lambda i:-D[i][0]): print(f'{D[i][0]/1e6:.1f}M | {A[i]} | {D[i][1]} | {i}')
