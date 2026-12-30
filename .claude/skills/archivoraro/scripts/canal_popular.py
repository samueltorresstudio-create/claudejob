#!/usr/bin/env python3
# Los Shorts MÁS VISTOS de un canal:  python3 canal_popular.py [páginas] @zackdfilms @RicksClips3000
import sys,json,re,urllib.request
A=sys.argv[1:]; P=int(A.pop(0)) if A and A[0].isdigit() else 4; sys.argv=['x','--originales']
sys.path.insert(0,__file__.rsplit('/',1)[0] if '/' in __file__ else '.')
import buscar_repes as b
def get(u,d=None):
    h=dict(b.UA); 
    if d: h['Content-Type']='application/json'
    return urllib.request.urlopen(urllib.request.Request(u,data=json.dumps(d).encode() if d else None,headers=h),timeout=25).read().decode('utf8','ignore')
def chips(o,R):
    if isinstance(o,dict):
        for k in ('chipViewModel','chipCloudChipRenderer'):
            if k in o: 
                s=json.dumps(o[k]); m=re.search(r'"token": "([^"]+)"',s)
                if m: R.append((s[:300],m.group(1),'Popular' in s))
        for v in o.values(): chips(v,R)
    elif isinstance(o,list):
        for v in o: chips(v,R)
def cont(o):
    m=re.findall(r'"continuationItemRenderer":.*?"token": ?"([^"]+)"',json.dumps(o)); return m[-1] if m else None
for c in A:
    try:
        h=get(f'https://www.youtube.com/{c}/shorts?hl=en'); d=json.JSONDecoder().raw_decode(h,re.search(r'ytInitialData\s*=\s*(?=\{)',h).end())[0]
        ver=re.search(r'"INNERTUBE_CLIENT_VERSION":"([^"]+)"',h).group(1); ch=[]; chips(d,ch); t=next((x[1] for x in ch if x[2]),None); V={}
        print('##',c,'popular' if t else f'SIN ORDEN POPULAR ({len(ch)} filtros)')
        if not t: R=[]; b.anda(d,R); V={i:(v,x) for x,v,_,i in R}
        for _ in range(P):
            if not t: break
            j=json.loads(get('https://www.youtube.com/youtubei/v1/browse?prettyPrint=false',{'context':{'client':{'clientName':'WEB','clientVersion':ver,'hl':'en','gl':'US'}},'continuation':t}))
            R=[]; b.anda(j,R)
            for x,v,_,i in R: V.setdefault(i,(v,x))
            t=cont(j)
        for i,(v,x) in V.items(): print('  ',(re.search(r'[\d.,]+\s*(?:thousand|million|billion|K|M)?(?= views|$)',v.strip()) or [v[-14:]])[0],'|',x[:95],'|',i)
    except Exception as e: print('##',c,'ERROR',repr(e)[:150])
