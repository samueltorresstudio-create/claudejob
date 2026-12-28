#!/usr/bin/env python3
# ¿Ha triunfado en inglés y falta en español?  python3 cruce_ingles_espanol.py ideas.json
# ideas.json: {"nombre": [["búsqueda en inglés", ...], ["búsqueda en español", ...]], ...}  (2 + 2 por idea, 8 ideas por tanda)
import json
import sys,re
F=sys.argv[1]; sys.path.insert(0,__file__.rsplit('/',1)[0] if '/' in __file__ else '.'); sys.argv=['x','--originales']
import buscar_repes as b
from concurrent.futures import ThreadPoolExecutor
def n(v):
    m=re.search(r'(\d[\d.,]*)\s*(thousand|million|K|M)?(?:\s*views|\s*$)',v or '')
    return 0 if not m else float(m.group(1).replace(',','').rstrip('.'))*{'thousand':1e3,'K':1e3,'million':1e6,'M':1e6}.get(m.group(2),1)
ES=re.compile(r'\b(el|la|los|las|que|con|un|una|por|para|su|se|en|del|robó|banco|hombre)\b',re.I); EN=re.compile(r'\b(the|he|his|who|with|for|how|and|of|to|this|was)\b',re.I)
C=json.load(open(F))
def f(q):
    r=b.busca(q)[1]; return [] if isinstance(r,str) else r
qs=[(k,i,q) for k,v in C.items() for i in (0,1) for q in v[i]]
with ThreadPoolExecutor(3) as ex: RR=list(ex.map(lambda x:f(x[2]),qs))
for k in C:
    for i,l in ((0,'EN'),(1,'ES')):
        D={}
        for (kk,ii,q),R in zip(qs,RR):
            if kk==k and ii==i:
                for t,v,d,x in R:
                    if d=='Short' and ((len(ES.findall(t))>len(EN.findall(t)))==(i==1)): D.setdefault(x,(n(v),t))
        print('##',k,l,len(D)); L=list(D.items())[:14]
        for x,(v,t) in sorted(L,key=lambda z:-z[1][0])[:6]: print(f'   {v/1e3:9.1f}k {t[:85]} [{x}]')
