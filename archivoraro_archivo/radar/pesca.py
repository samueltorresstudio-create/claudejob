#!/usr/bin/env python3
"""De vídeos sueltos (WebSearch) a éxitos de sus canales, en un paso. python3 pesca.py ID ID...
Saca el canal de cada uno, lo añade a canales.json (nota 8), lee sus ~48 Shorts y enseña los nuevos de 400 mil o más.
[ES] = canal español con título traducido: no vale, ya está en español."""
import sys,json,re,time,subprocess,radar
from concurrent.futures import ThreadPoolExecutor as T
C=radar.lee('canales',{}); U=radar.usados(); antes=set(radar.lee('hondo',{}))
def q(i):
    try: j=json.loads(radar.g(f'https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v={i}',8)); return i,j['author_url'].rsplit('/',1)[-1],j['title']
    except Exception: return i,None,None
with T(6) as ex: R=[r for r in ex.map(q,dict.fromkeys(sys.argv[1:])) if r[1]]
esp={a for _,a,t in R if radar.espanol(t)}; nuevos=[i for i,a,t in R if a not in C and a not in esp and a.lower() not in radar.FUERA]
if nuevos: print(subprocess.run(['python3','sembrar.py',*nuevos],capture_output=True,text=True).stdout.strip()[:200])
C=radar.lee('canales',{}); n=[a for a in C if 'enc' not in C[a]]
for a in n: C[a]['enc']=8
radar.pon('canales',C); print(len(n),'canales nuevos'); print(subprocess.run(['python3','hondo.py','8'],capture_output=True,text=True).stdout.strip()[-200:])
H=radar.lee('hondo',{})
for i,d in sorted(H.items(),key=lambda x:-x[1]['v']):
    if i not in antes and d['v']>=4e5 and i not in U and not radar.espanol(d['t']): print(f"{d['v']/1e6:.2f} {i} {d['c'][:18]} {d['t'][:85]}")
