# Búsqueda a fondo de UNA idea (10 formas de decirla, Shorts y largos, títulos originales): python3 buscar_a_fondo.py dobles   (añadir la idea en Q y sus palabras en R)
import sys,re,json,urllib.request
sys.path.insert(0,__file__.rsplit('/',1)[0] if '/' in __file__ else '.'); K=sys.argv[1]; sys.argv=['x','--originales']
import buscar_repes as b
from concurrent.futures import ThreadPoolExecutor
Q={'dobles':["contrató hombres vestidos igual para robar un banco","Anthony Curcio robo","Anthony Curcio craigslist español","ladrón craigslist chaleco amarillo furgón blindado","robó un camión blindado y escapó en un flotador por el río","anuncio de trabajo falso para robar un banco","el ladrón que contrató clones para robar","robo banco señuelos vestidos iguales policía confundida","D.B. Tuber ladrón","ladrón escapó en una cámara de neumático río banco"],
'gorila':["Jack Woolams gorila","piloto gorila avión secreto segunda guerra mundial","por qué los pilotos llevaban máscara de gorila","gorila pilotando un avión puro sombrero","primer avión a reacción americano gorila","piloto de pruebas se disfrazó de gorila"],
'alcantarilla':["mujer fingió que su hijo cayó en la alcantarilla","mintió que un niño cayó al desagüe para que lo limpiaran","mujer india engañó a la policía para limpiar el drenaje","llamada falsa niño alcantarilla limpiaron","la mentira para limpiar una alcantarilla","engañó al ayuntamiento para limpiar la cloaca"]}[K]
R={'dobles':r'craigslist|curcio|doble|clon|señuelo|decoy|igual|flotador|tub|anuncio|contrat|neum','gorila':r'goril|woolams|mono','alcantarilla':r'alcantar|desag|drenaj|cloaca|drain|sewer'}[K]
D={}
with ThreadPoolExecutor(2) as ex:
    for q,r in ex.map(b.busca,Q):
        if isinstance(r,str): print('!! sin datos:',q); continue
        for t,v,d,i in r: D.setdefault(i,(t,v,d))
def o(i):
    try: j=json.load(urllib.request.urlopen(urllib.request.Request('https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v='+i,headers=b.UA),timeout=12)); return j['title']+' · '+j['author_name']
    except Exception: return None
I=list(D)
with ThreadPoolExecutor(8) as ex: T=list(ex.map(o,I))
def n(v):
    m=re.search(r'(\d[\d.,]*)\s*(thousand|million|K|M)?(?:\s*views|\s*$)',v or ''); return 0 if not m else float(m.group(1).replace(',','').rstrip('.'))*{'thousand':1e3,'K':1e3,'million':1e6,'M':1e6}.get(m.group(2),1)
L=[(n(D[i][1]),D[i][2],t or D[i][0]+' (?)',i) for i,t in zip(I,T) if re.search(R,(t or '')+D[i][0],re.I)]
print('##',K,len(I),'vídeos,',len(L),'con la palabra')
for v,d,t,i in sorted(L,reverse=True)[:32]: print(f'{v/1e3:9.1f}k {d:>7} {t[:112]} [{i}]')
