# de IDs sueltos -> canal, visitas del vídeo, y lo de >=0,9 M del canal
import sys,re,json,os,urllib.request
from concurrent.futures import ThreadPoolExecutor
S='/tmp/claude-0/s/660002313233/scratchpad/'
ids=[i for i in sys.argv[1:]]; sys.argv=['x','--originales'];sys.path.insert(0,'/home/user/claudejob/.claude/skills/archivoraro/scripts')
import buscar_repes as b
P=S+'porid.json';H=json.load(open(P)) if os.path.exists(P) else {}
def a(i):
    try:
        j=json.load(urllib.request.urlopen(urllib.request.Request('https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v='+i,headers=b.UA),timeout=6)); return i,j['author_url'].split('/@')[-1],j['title']
    except Exception: return i,'?',''
def f(c):
    if c in H: return c,H[c]
    try:
        h=urllib.request.urlopen(urllib.request.Request('https://www.youtube.com/@'+c+'/shorts?hl=en',headers=b.UA),timeout=8).read().decode('utf8','ignore')
        m=re.search(r'ytInitialData\s*=\s*(?=\{)',h);R=[];b.anda(json.JSONDecoder().raw_decode(h,m.end())[0],R)
        return c,[(re.findall(r'[\d.,]+\s?(?:K|M|thousand|million)?\s?subscribers',h)[:1] or [''])[0],[(r[1],r[0],r[3]) for r in R]]
    except Exception as e: return c,None
with ThreadPoolExecutor(8) as ex: A=list(ex.map(a,ids))
C=list(dict.fromkeys(c for _,c,_ in A if c!='?'))
with ThreadPoolExecutor(4) as ex:
    for c,v in ex.map(f,C):
        if v: H[c]=v
json.dump(H,open(P,'w'))
for c in C:
    if c not in H: print('??',c); continue
    s,R=H[c]; V={r[2]:r[0] for r in R}
    print('##',c,'|',s,'|',' ; '.join(f'{V.get(i,"(antiguo)")} «{t[:50]}» {i}' for i,cc,t in A if cc==c))
    if 'million' in s: continue
    M=[r for r in R if re.match(r'[\d.]+\s?(million|M)$',r[0]) or re.match(r'9\d\d thousand',r[0])]
    for r in M[:12]: print('     ★',r[0],'|',r[1][:80],'|',r[2])
