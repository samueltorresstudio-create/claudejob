# búsqueda con varias páginas (Shorts, por fecha): python3 hondo.py fichero_q salida.json SP páginas
import sys,re,json,urllib.request,urllib.parse
qf,out,SP,NP=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4])
Q=[q for q in open(qf).read().split('\n') if q.strip()]
sys.argv=['x','--originales']; sys.path.insert(0,'/home/user/claudejob/.claude/skills/archivoraro/scripts')
import buscar_repes as b
from concurrent.futures import ThreadPoolExecutor
CTX={"client":{"clientName":"WEB","clientVersion":"2.20260101.00.00","hl":"en","gl":"US"}}
def n(v):
    m=re.search(r'([\d.,]+)\s*(thousand|million|K|M)?\b',v or ''); return 0 if not m else float(m[1].replace(',','').rstrip('.') or 0)*{'thousand':1e3,'K':1e3,'million':1e6,'M':1e6}.get(m[2],1)
def post(d):
    r=urllib.request.Request('https://www.youtube.com/youtubei/v1/search?prettyPrint=false',data=json.dumps({"context":CTX,**d}).encode(),headers={**b.UA,"Content-Type":"application/json"})
    return json.loads(urllib.request.urlopen(r,timeout=12).read())
def tok(o):
    if isinstance(o,dict):
        if 'continuationItemRenderer' in o:
            t=re.search(r'"token": "([^"]+)"',json.dumps(o)); 
            if t: return t[1]
        for x in o.values():
            t=tok(x)
            if t: return t
    elif isinstance(o,list):
        for x in o:
            t=tok(x)
            if t: return t
D={}
def f(q):
    try:
        d={"query":q}; 
        if SP!='-': d["params"]=SP
        j=post(d)
        for p in range(NP):
            R=[]; b.anda(j,R)
            for t in R:
                if t[3]: D[t[3]]=(n(t[1]),t[0][:85],t[2],q)
            k=tok(j)
            if not k or p==NP-1: break
            j=post({"continuation":k})
        return q,'ok'
    except Exception as e: return q,repr(e)[:70]
with ThreadPoolExecutor(2) as ex:
    for q,r in ex.map(f,Q):
        if r!='ok': print('!!',q,r)
def a(i):
    try: return i,json.load(urllib.request.urlopen(urllib.request.Request('https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v='+i,headers=b.UA),timeout=6))['author_url'].split('/')[-1]
    except Exception: return i,'?'
G=[i for i in D if D[i][0]>=9.5e5]
with ThreadPoolExecutor(8) as ex: A=dict(ex.map(a,G))
json.dump({i:[*D[i],A.get(i,'')] for i in D},open(out,'w'))
print(len(D),'vídeos;',len(G),'>=0,95 M')
for i in sorted(G,key=lambda i:-D[i][0]): print(f'{D[i][0]/1e6:.1f}M | {A[i]} | {D[i][1]} | {i}')
