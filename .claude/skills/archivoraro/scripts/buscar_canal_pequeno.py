#!/usr/bin/env python3
# Shorts en inglés con MIN–MAX visitas (miles) de canales con MENOS de SUBS suscriptores (miles):
#   python3 buscar_canal_pequeno.py 900 9000 300 "prison escape" "bank robber" …     (6–8 búsquedas por tanda; una página cada una; YouTube corta con 403 si se pagina o se corre)
import sys,re,json,time,urllib.request,urllib.parse
PAG=4 if '--shorts' in sys.argv else 1; SP='CAMSAhAJ' if '--shorts' in sys.argv else 'CAMSBBABGAE%3D' if '--vistas' in sys.argv else 'EgIQCQ%3D%3D'; sys.argv=[a for a in sys.argv if a not in ('--vistas','--shorts')]      # --vistas = cortos (menos de 4 min) ordenados por más vistos; es la vía que MÁS encuentra
sys.path.insert(0,__file__.rsplit('/',1)[0] if '/' in __file__ else '.'); lo,hi,su=[float(x)*1e3 for x in sys.argv[1:4]]; Q=sys.argv[4:]; sys.argv=['x','--originales']
import buscar_repes as b
from concurrent.futures import ThreadPoolExecutor
def get(u,d=None,t=20):
    h=dict(b.UA); h.update({'Content-Type':'application/json'} if d else {})
    return urllib.request.urlopen(urllib.request.Request(u,data=json.dumps(d).encode() if d else None,headers=h),timeout=t).read().decode('utf8','ignore')
U={'thousand':1e3,'K':1e3,'million':1e6,'M':1e6}
def n(v):
    m=re.search(r'(\d[\d.,]*)\s*(thousand|million|K|M)?(?:\s*(?:views|subscribers)|\s*$)',v or ''); return 0 if not m else float(m.group(1).replace(',','').rstrip('.'))*U.get(m.group(2),1)
def busca(q):
    R=[]
    try:
        h=get('https://www.youtube.com/results?hl=en&gl=US&sp='+SP+'&search_query='+urllib.parse.quote(q)); d=json.JSONDecoder().raw_decode(h,re.search(r'ytInitialData\s*=\s*(?=\{)',h).end())[0]
        ver=re.search(r'"INNERTUBE_CLIENT_VERSION":"([^"]+)"',h).group(1)
        for p in range(PAG):      # --shorts = Shorts por popularidad, 4 páginas: los de millones salen en la 3.ª (máx. 5 búsquedas por tanda)
            b.anda(d,R); m=re.findall(r'"continuationCommand": ?\{"token": ?"([^"]+)"',json.dumps(d))
            if not m or p==PAG-1: break
            time.sleep(1)
            d=json.loads(get('https://www.youtube.com/youtubei/v1/search?prettyPrint=false',{'context':{'client':{'clientName':'WEB','clientVersion':ver,'hl':'en','gl':'US'}},'continuation':m[-1]}))
    except Exception as e: print('!!',q,repr(e)[:90])
    return R
D={}; T=0
with ThreadPoolExecutor(2) as ex:
    for R in ex.map(busca,Q):
        T+=len(R)
        for t,v,d,i in R:
            if lo<=n(v)<=hi: D[i]=(n(v),t)
def o(i):
    try: j=json.loads(get('https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v='+i,t=10)); return j['title'],j['author_url'].rsplit('/',1)[-1]
    except Exception: return None,'?'
def subs(c):      # OJO: la página trae también suscriptores de OTROS canales recomendados; solo vale el de la cabecera
    N=r'([\d.,]+ ?(?:K|M|thousand|million)?) subscribers'
    try:
        h=get('https://www.youtube.com/'+c+'?hl=en&gl=US')
        m=re.search(r'"accessibilityLabel":"'+N+r', [^"]{1,20}videos?"',h,re.I) or re.search(re.escape(c)+r'[^\w"]{1,6}'+N,h,re.I)
        return n(m.group(1)) if m else -1
    except Exception: return -1
with ThreadPoolExecutor(8) as ex: O=dict(zip(D,ex.map(o,D)))
C=sorted({x[1] for x in O.values() if x[1]!='?'})
with ThreadPoolExecutor(3) as ex: SB=dict(zip(C,ex.map(subs,C)))
print(f'({T} Shorts vistos, {len(D)} con esas visitas, {len(C)} canales)')
for i,(v,t) in sorted(D.items(),key=lambda x:-x[1][0]):
    s=SB.get(O[i][1],-1)
    if s<su: print(f'{v/1e6:4.1f}M {"¿?" if s<0 else f"{s/1e3:.0f}k"} subs · {(O[i][0] or t)[:85]} · {O[i][1]} · {i}')
