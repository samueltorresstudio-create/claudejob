#!/usr/bin/env python3
# Busca CANALES (no vídeos) y dice cuántos suscriptores tienen, en una sola página por búsqueda:  python3 canales_pequenos.py 300 "animated stories shorts" "stickman stories" …   → luego canal_popular.py 1 @canal …
import sys,re,json,time,urllib.request,urllib.parse
UA={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36","Accept-Language":"en-US,en;q=0.9","Cookie":"SOCS=CAI"}
mx=float(sys.argv[1])*1e3; V={}
def anda(o):
    if isinstance(o,dict):
        c=o.get('channelRenderer')
        if c:
            s=json.dumps(c); m=re.search(r'([\d.,]+) ?(K|M|thousand|million)? subscribers',s); a=re.search(r'"canonicalBaseUrl": "/(@[^"]+)"',s)
            n=float(m.group(1).replace(',',''))*{'K':1e3,'thousand':1e3,'M':1e6,'million':1e6}.get(m.group(2),1) if m else -1
            d=''.join(r.get('text','') for r in c.get('descriptionSnippet',{}).get('runs',[])); a and V.setdefault(a.group(1),(n,d[:90]))
        for x in o.values(): anda(x)
    elif isinstance(o,list):
        for x in o: anda(x)
for q in sys.argv[2:]:
    try: h=urllib.request.urlopen(urllib.request.Request('https://www.youtube.com/results?hl=en&gl=US&sp=EgIQAg%3D%3D&search_query='+urllib.parse.quote(q),headers=UA),timeout=20).read().decode('utf8','ignore'); anda(json.JSONDecoder().raw_decode(h,re.search(r'ytInitialData\s*=\s*(?=\{)',h).end())[0])
    except Exception as e: print('!!',q,repr(e)[:90]); break
    time.sleep(1.5)
for a,(n,d) in sorted(V.items(),key=lambda x:-x[1][0]):
    if n<mx: print(f'{n/1e3:7.1f}k {a} · {d}')
