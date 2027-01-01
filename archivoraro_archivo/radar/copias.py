#!/usr/bin/env python3
"""python3 copias.py 'frase en español' … → los 10 primeros resultados en español de cada una"""
import sys,time,radar as r
for q in sys.argv[1:]:
    try: L=[x for x in r.busca(q,'','es','ES') if r.espanol(x['t'])]
    except Exception as e: print(q,repr(e)[:80]); break
    print('\n#',q)
    for x in L[:9]: print(f"  {x['v']:>10,} {x['id']} {x['t'][:95]} {x.get('f') or ''}")
    time.sleep(1)
