#!/usr/bin/env python3
# Convierte vídeos conocidos en canales vigilados (canales.json).  python3 sembrar.py [ID ...]   sin IDs: los de ideas_guardadas.md
import sys,re,json,os,time,urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor as T
A=os.path.dirname(os.path.abspath(__file__)); F=A+'/canales.json'
UA={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64) Chrome/130 Safari/537.36","Accept-Language":"en-US","Cookie":"SOCS=CAI"}
FUERA={'@ricksclips3000','@zackdfilms','@archivoraro9'}
g=lambda u:urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=12).read().decode('utf8','ignore')
def autor(v):
    try: j=json.loads(g(f'https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v={v}')); return j['author_url'].rsplit('/',1)[-1],j['author_name']
    except Exception: return None
def cid(a):
    try: h=g('https://www.youtube.com/'+a); return a,re.search(r'"externalId":"(UC[\w-]{22})"',h).group(1)
    except Exception as e: return a,None
C=json.load(open(F)) if os.path.exists(F) else {}
ids=sys.argv[1:] or sorted(set(re.findall(r'\[([\w-]{11})\]',open(A+'/../../.claude/skills/archivoraro/references/ideas_guardadas.md').read())))
with T(8) as ex: R=[r for r in ex.map(autor,ids) if r]
N=Counter(a for a,_ in R); nom=dict(R); nuevos=[a for a,_ in N.most_common() if a not in C and a.lower() not in FUERA]
t=time.time()
with T(3) as ex:
    for a,c in ex.map(lambda a:cid(a) if time.time()-t<38 else (a,None),nuevos):
        if c: C[a]=dict(id=c,nombre=nom[a],vistos=N[a])
json.dump(C,open(F,'w'),ensure_ascii=False,indent=1); print(len(ids),'vídeos ·',len(N),'canales ·',len(C),'guardados · sin id:',[a for a in nuevos if a not in C][:15])
