# python3 copias_idioma.py "frase en español"… → copias en español; [ES] = título original en español, [TRADUCIDO] = vídeo de fuera con el título traducido por YouTube (no cuenta como copia). Lanzar desde esta carpeta.
import sys,time,json
sys.path.insert(0,'.')
import radar as r
from concurrent.futures import ThreadPoolExecutor as T
def num(x):
    try: return int(x)
    except Exception: return 0
def f(q):
    err='?'
    for k in range(3):
        try: return q,[x for x in r.busca(q,'','es','ES') if r.espanol(x['t'])]
        except Exception as e: err=repr(e)[:60]; time.sleep(2+k*3)
    return q,err
def o(i):
    try: return json.loads(r.g(f'https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v={i}'))['title']
    except Exception: return None
with T(3) as ex: R=list(ex.map(f,sys.argv[1:]))
ids={x['id'] for q,L in R if isinstance(L,list) for x in L[:8] if num(x['v'])>=8000}
with T(6) as ex: O=dict(zip(ids,ex.map(o,ids)))
for q,L in R:
    print('\n#',q)
    if isinstance(L,str): print('  FALLO',L); continue
    for x in L[:8]:
        t=O.get(x['id']); m='' if x['id'] not in O else (' ?' if t is None else (' [ES]' if t[:25]==x['t'][:25] else ' [TRADUCIDO] '+t[:45]))
        print(f"  {num(x['v']):>10,} {x['id']} {x['t'][:72]}{m}")
