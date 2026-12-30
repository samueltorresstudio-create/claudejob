import sys,re,json,os,urllib.request
from concurrent.futures import ThreadPoolExecutor
S='/tmp/claude-0/s/660002313233/scratchpad/'
paso=sys.argv[1]; sys.argv=['x','--originales'];sys.path.insert(0,'/home/user/claudejob/.claude/skills/archivoraro/scripts')
import buscar_repes as b
P=S+'herm.json';H=json.load(open(P)) if os.path.exists(P) else {'a':{},'c':{}}
if paso=='a':
    ids=[]
    for f in sorted(os.listdir(S)):
        if re.match(r'(r2|x\d+|v\d+|w\d+)\.json$',f) and f not in('x71.json','x72.json'):
            D=json.load(open(S+f))
            if f=='r2.json': ids+=D['a']; continue
            for k,v in D.items():
                if (v[2]=='Short') and re.search(r"thief|rob|steal|stole|prison|bank|burglar|heist|smuggl|scam|vault|guard|pickpocket|escape|jail",v[1],re.I) and not re.search(r'#movie|gta|roblox|minecraft|news|cctv|bodycam|arrest|police body',v[1],re.I): ids.append(k)
    ids=[i for i in dict.fromkeys(ids) if i not in H['a']]
    def a(i):
        try: return i,json.load(urllib.request.urlopen(urllib.request.Request('https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v='+i,headers=b.UA),timeout=6))['author_url'].split('/@')[-1]
        except Exception: return i,'?'
    with ThreadPoolExecutor(8) as ex: H['a'].update(dict(ex.map(a,ids[:700])))
    print(len(ids),len(set(H['a'].values())))
else:
    C=[c for c in dict.fromkeys(H['a'].values()) if c!='?' and c not in H['c'] and not os.path.exists(S+'ch/@'+c)][:int(paso)]
    def f(c):
        try:
            h=urllib.request.urlopen(urllib.request.Request('https://www.youtube.com/@'+c+'/shorts?hl=en',headers=b.UA),timeout=10).read().decode('utf8','ignore')
            m=re.search(r'ytInitialData\s*=\s*(?=\{)',h);R=[];b.anda(json.JSONDecoder().raw_decode(h,m.end())[0],R)
            return c,(re.findall(r'[\d.,]+\s?(?:K|M|thousand|million)?\s?subscribers',h)[:1] or [''])[0],[(r[1],r[0],r[3]) for r in R]
        except Exception as e: return c,'ERR '+repr(e)[:40],None
    n=0
    with ThreadPoolExecutor(4) as ex:
        for c,s,R in ex.map(f,C):
            if R is None: n+=1; continue
            H['c'][c]=[s,R]
            M=[r for r in R if re.match(r'[\d.]+\s?(million|M)$',r[0])]
            if M and len(M)<20 and 'million' not in s: 
                print('##',c,s,len(R))
                for r in M: print('   ',r[0],'|',r[1][:85],'|',r[2])
    print('hechos',len(C),'fallos',n,'quedan',len([c for c in set(H['a'].values()) if c not in H['c']]))
json.dump(H,open(P,'w'))
