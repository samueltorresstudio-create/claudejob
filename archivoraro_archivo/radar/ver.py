#!/usr/bin/env python3
"""Gemini ve vídeos sueltos y los pasa por el filtro. python3 ver.py ID ID...  (se guarda en analisis.json; repetir si falta alguno)"""
import sys,time,radar
from concurrent.futures import ThreadPoolExecutor as T
M=radar.lee('analisis',{}); H=radar.lee('hondo',{}); D=radar.lee('datos',{}); ids=list(dict.fromkeys(sys.argv[1:])); F=[i for i in ids if i not in M]; t0=time.time()
def f(i):
    if time.time()-t0>25: return i,{'error':'sin tiempo'}
    a=radar.gem([{"file_data":{"file_uri":"https://www.youtube.com/watch?v="+i}},{"text":radar.PV}],35); return i,a[0] if isinstance(a,list) else a
with T(5) as ex: R=dict(ex.map(f,F))
M.update({i:a for i,a in R.items() if 'error' not in a}); X=[dict(id=i,a=M[i]) for i in ids if i in M]; radar.nicho(X); radar.pon('analisis',M)
for x in X:
    a=x['a']; d=H.get(x['id']) or D.get(x['id'],{}); print(f"\n{x['id']} {d.get('v',0)/1e6:.2f}M {a.get('segundos')}s {d.get('t','')[:70]} | tema {a.get('tema')} irreal {a.get('irreal')} tontería {a.get('tonteria')} | {', '.join(radar.juzga(a)) or 'CUMPLE'}\n   {a['historia']}")
print('\nfaltan:',[i for i in ids if i not in M],[a['error'][:60] for a in R.values() if 'error' in a][:2])
