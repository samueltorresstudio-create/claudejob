#!/usr/bin/env python3
# Vídeos cortos que cuentan algo parecido, con su canal, por visitas (≥150 mil):  python3 exitos_parecidos.py "why he painted stickman" "robbers laughed at him stickman" …   → sirve para descubrir canales; luego canal_popular.py 2 @canal
import sys,json,re,time,urllib.request,urllib.parse
Q=sys.argv[1:]; sys.argv=['x','--originales']; sys.path.insert(0,'.'); import buscar_repes as b
from concurrent.futures import ThreadPoolExecutor
D={}
for q in Q:
    try:
        h=urllib.request.urlopen(urllib.request.Request('https://www.youtube.com/results?hl=en&gl=US&sp=EgIQCQ%3D%3D&search_query='+urllib.parse.quote(q),headers=b.UA),timeout=20).read().decode('utf8','ignore'); R=[]; b.anda(json.JSONDecoder().raw_decode(h,re.search(r'ytInitialData\s*=\s*(?=\{)',h).end())[0],R)
        for t,v,d,i in R[:18]: D[i]=(t,v)
    except Exception as e: print('!!',q,e)
    time.sleep(1.2)
def o(i):
    try: j=json.load(urllib.request.urlopen(urllib.request.Request('https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v='+i,headers=b.UA),timeout=10)); return j['author_url'].rsplit('/',1)[-1]
    except Exception: return '?'
with ThreadPoolExecutor(5) as ex: A=dict(zip(D,ex.map(o,D)))

import re as r_
def n(v):
    m=r_.match(r'([\d.,]+) ?(million|thousand|M|K)?$',(v or '').strip()); return float(m.group(1).replace(',',''))*{'million':1e6,'M':1e6,'thousand':1e3,'K':1e3}.get(m.group(2),1) if m else 0
print(len(D),'vistos')
for i in sorted(D,key=lambda i:-n(D[i][1])):
    if n(D[i][1])>=150e3: print(D[i][1],'|',D[i][0][:75],'|',A[i],'|',i)
