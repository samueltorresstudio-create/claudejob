# IDs -> canal de cada uno -> sus ~48 shorts; visitas de los IDs pedidos y todo lo de MIN o mas
import sys,json,re,time;sys.path.insert(0,'/home/user/claudejob/archivoraro_archivo/radar')
import radar as r
from yavistas import V
from concurrent.futures import ThreadPoolExecutor as T
MIN=float(__import__("os").environ.get("MIN","150e3"));ids=sys.argv[2:];out=sys.argv[1];t0=time.time();st=[]
def o(i):
    try:
        j=json.loads(r.g(f'https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v={i}',8));return i,j['author_url'].rsplit('/',1)[-1],j['title']
    except Exception: return i,None,''
with T(8) as ex: O=list(ex.map(o,ids))
C=sorted({c for _,c,_ in O if c})
def ch(c):
    if st or time.time()-t0>70: return c,None
    try: h=r.g('https://www.youtube.com/'+c+'/shorts?hl=en&gl=US',12)
    except Exception as e:
        if '429' in repr(e): st.append(1)
        return c,None
    L=[]
    for m in re.finditer(r'"shortsLockupViewModel":\{"entityId":"shorts-shelf-item-([\w-]{11})","accessibilityText":"((?:[^"\\]|\\.)*)"',h):
        a=json.loads('"'+m[2]+'"'); k=re.match(r'(.*), ([\d.,]+ ?(?:K|M|thousand|million)?) views',a,re.S)
        if k: L.append((m[1],k[1],r.num(k[2])))
    return c,L
with T(5) as ex: R=dict(ex.map(ch,C))
U=r.usados();A={};
for c,L in R.items():
    for i,t,v in L or []: A[i]=dict(t=t,v=v,c=c)
json.dump(A,open(out,'w'),ensure_ascii=False)
print(len(C),'canales',sum(1 for L in R.values() if L),'leidos',len(A),'videos','429' if st else '',round(time.time()-t0))
S=set(ids)
for i,x in sorted(A.items(),key=lambda z:-z[1]['v']):
    if (x['v']>=MIN or i in S) and not r.espanol(x['t']): print(f"{x['v']/1e6:.2f} {i} {x['c'][:16]} {x['t'][:88]}{' *YA' if i in V or i in U else ''}")
