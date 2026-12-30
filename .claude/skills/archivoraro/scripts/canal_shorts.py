# Shorts recientes de un canal con sus visitas:  python3 canal_shorts.py @zackdfilms @RicksClips3000 @LoadedDiceShorts
import sys,json,re,urllib.request
sys.path.insert(0,__file__.rsplit('/',1)[0] if '/' in __file__ else '.'); sys.argv=[sys.argv[0]]+sys.argv[1:]; C=sys.argv[1:]; sys.argv=sys.argv[:1]
import buscar_repes as b
b.UA=dict(b.UA,**{'Accept-Language':'en-US,en;q=0.9'})
for c in C:
    try:
        h=urllib.request.urlopen(urllib.request.Request(f'https://www.youtube.com/{c}/shorts?hl=en',headers=b.UA),timeout=25).read().decode('utf8','ignore'); m=re.search(r'ytInitialData\s*=\s*(?=\{)',h); R=[]; b.anda(json.JSONDecoder().raw_decode(h,m.end())[0],R); print('##',c,len(R)); [print('  ',v[-34:],'|',t[:95],'|',i) for t,v,d,i in R]
    except Exception as e: print('##',c,'ERROR',e)
