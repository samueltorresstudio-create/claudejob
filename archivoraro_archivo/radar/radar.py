#!/usr/bin/env python3
"""RADAR: busca cada día historias en inglés que están explotando en YouTube y propone cómo hacerlas nuestras.
  python3 radar.py mirar      1) visitas de los canales vigilados + unas pocas búsquedas; elige candidatos
  python3 radar.py analizar   2) Gemini VE los mejores candidatos y los pasa por las normas (repetir si dice «quedan»)
  python3 radar.py copias     3) busca si ya están en español
  python3 radar.py informe    4) escribe informes/AAAA-MM-DD.md
Cada paso tarda menos de 1 minuto. Si YouTube contesta 429 («demasiadas peticiones») se para: no insistir."""
import sys,re,json,os,time,math,html,urllib.request,urllib.parse,urllib.error,datetime as dt
from statistics import median
from concurrent.futures import ThreadPoolExecutor as T
A=os.path.dirname(os.path.abspath(__file__)); R=A+'/../..'; HOY=dt.date.today().isoformat(); AHORA=dt.datetime.now(dt.timezone.utc)
UA={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64) Chrome/130 Safari/537.36","Accept-Language":"en-US","Cookie":"SOCS=CAI"}
FUERA={'@ricksclips3000','@zackdfilms','@archivoraro9','@onca_yt','@andyyjiang','@espa%c3%b1oluniversolabz'}  # nunca mirar estos
MODELOS=["gemini-3.5-flash-lite"]  # el otro solo da 20 al día gratis
def lee(n,d): p=f'{A}/{n}.json'; return json.load(open(p)) if os.path.exists(p) else d
def pon(n,o): json.dump(o,open(f'{A}/{n}.json','w'),ensure_ascii=False,indent=0)
def g(u,t=12): return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=t).read().decode('utf8','ignore')
def gem(partes,t=50):
    d={"contents":[{"parts":partes}],"generationConfig":{"temperature":0,"responseMimeType":"application/json"}}; e=''
    for m in MODELOS*3:
        try:
            r=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",data=json.dumps(d).encode(),headers={"Content-Type":"application/json","x-goog-api-key":"AIzaDummy"})
            j=json.load(urllib.request.urlopen(r,timeout=t)); return json.loads("".join(p.get("text","") for p in j["candidates"][0]["content"]["parts"]))
        except Exception as x:
            e=repr(x)[:100]
            if '503' not in e: break
            time.sleep(2)
    return {'error':e}
ESP=re.compile(r"[ñ¿¡]|\b(el|los|las|una|que|para|pero|del|con|por|así|cómo|qué|robó|pintó|hombre|su|más|cada|siempre|un|y|toda|todos|noche|ladrón|escapó|preso|cárcel|banco|se)\b",re.I)
def espanol(t):  # en español, o en otro alfabeto (ruso, árabe, hindi...)
    L=[c for c in t if c.isalpha()]; return len(ESP.findall(t))>=2 or sum(ord(c)>0x24f and ord(c)<0x1d000 for c in L)>len(L)*.3
def usados():
    s=''
    for f in [R+'/.claude/skills/archivoraro/references/ideas_guardadas.md',R+'/archivoraro_archivo/CONTEXTO.md']: s+=open(f).read()
    return s
def num(s):
    m=re.search(r'([\d.,]+)\s*(K|M|B|thousand|million)?',s or ''); 
    return 0 if not m else int(float(m.group(1).replace(',','').rstrip('.') or 0)*{'K':1e3,'thousand':1e3,'M':1e6,'million':1e6,'B':1e9}.get(m.group(2),1))
def busca(q,sp='',hl='en',gl='US'):
    h=g('https://www.youtube.com/results?'+urllib.parse.urlencode(dict(search_query=q,hl=hl,gl=gl,**({'sp':sp} if sp else {}))),15)
    d=json.JSONDecoder().raw_decode(h,re.search(r'ytInitialData\s*=\s*(?=\{)',h).end())[0]; o=[]
    def w(x):
        if isinstance(x,dict):
            v=x.get('videoRenderer')
            if v:
                l=[int(n) for n in (v.get('lengthText',{}).get('simpleText') or '0').split(':')]; seg=sum(n*60**i for i,n in enumerate(l[::-1]))
                can=re.search(r'"canonicalBaseUrl": "/(@[^"]+)"',json.dumps(v)); o.append(dict(id=v['videoId'],t=''.join(r['text'] for r in v['title']['runs']),v=num(v.get('viewCountText',{}).get('simpleText')),s=seg,c=can and can.group(1),f=v.get('publishedTimeText',{}).get('simpleText','')))
            v=x.get('shortsLockupViewModel')
            if v:
                a=v.get('accessibilityText',''); m=re.match(r'(.*), ([\d.,]+ ?(?:K|M|mil|thousand|million|millones)?[^,]*(?:views|visualizaciones))',a); o.append(dict(id=re.search(r'"videoId": "(.*?)"',json.dumps(v)).group(1),t=m.group(1) if m else a,v=num(m.group(2)) if m else 0,vt=m.group(2) if m else '',s=60,c=None,f=''))
            for y in x.values(): w(y)
        elif isinstance(x,list):
            for y in x: w(y)
    w(d); return o

def mirar():
    C=lee('canales',{}); D=lee('datos',{}); fallos=[]
    def rss(a):
        try: return a,g('https://www.youtube.com/feeds/videos.xml?channel_id='+C[a]['id'])
        except Exception as e: return a,repr(e)[:50]
    with T(8) as ex: L=list(ex.map(rss,C))
    for a,x in L:
        E=x.split('<entry>')[1:]
        if not E: fallos.append(a); continue
        for e in E:
            i=re.search('<yt:videoId>(.*?)<',e).group(1); vis=re.search(r'views="(\d+)"',e); 
            if not vis: continue
            d=D.setdefault(i,dict(c=a,h={})); d.update(t=html.unescape(re.search('<title>(.*?)</title>',e).group(1)),p=re.search('<published>(.*?)<',e).group(1),v=int(vis.group(1)),corto='/shorts/' in e); d['h'][HOY]=d['v']
        vs=[D[i]['v'] for i in D if D[i]['c']==a and D[i].get('p')]; C[a]['mediana']=int(median(vs)) if vs else 0
    # descubrir: 5 búsquedas al día, distintas cada vez, despacio
    B=[l.strip() for l in open(A+'/busquedas.txt') if l.strip() and l[0]!='#']; k=dt.date.today().toordinal()*5; nuevos={}
    for n in range(5):
        if os.environ.get("SIN_BUSCAR"): break
        q=B[(k+n)%len(B)]
        try:
            for v in busca(q):
                if v['s'] and v['s']<=130 and v['v']>=300e3 and not espanol(v['t']): nuevos[v['id']]=v
        except urllib.error.HTTPError as e:
            print('búsqueda parada:',e.code); break
        except Exception as e: print('búsqueda fallida:',q,repr(e)[:60])
        time.sleep(3)
    def quien(i):
        try: j=json.loads(g(f'https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v={i}')); return i,j['author_url'].rsplit('/',1)[-1],j['title']
        except Exception: return i,None,None
    with T(6) as ex:
        for i,c,t in ex.map(quien,list(nuevos)):
            if not c or c.lower() in FUERA: nuevos.pop(i); continue
            nuevos[i].update(c=c,t=t)
    if nuevos: json.dump(sorted(i for i,v in nuevos.items() if v['c'] not in C),open(A+'/por_sembrar.json','w'))
    for i,v in nuevos.items(): D.setdefault(i,dict(c=v['c'],h={},f=v['f'],corto=True)).update(t=v['t'],v=v['v'])
    # puntuar
    U=usados(); V=lee('vistos',{}); K=[]
    for i,d in D.items():
        if i in U or i in V or d['c'].lower() in FUERA or not d.get('corto') or espanol(d['t']): continue
        if d.get('p'):
            dias=max(.25,(AHORA-dt.datetime.fromisoformat(d['p'])).total_seconds()/86400); ritmo=d['v']/dias; ant=[(f,n) for f,n in d['h'].items() if f<HOY]
            if ant: f,n=max(ant); ritmo=(d['v']-n)/max(1,(dt.date.today()-dt.date.fromisoformat(f)).days)
            veces=d['v']/max(1,C.get(d['c'],{}).get('mediana') or 1)
            if not (d['v']>=500e3 or (dias<=5 and d['v']>=100e3 and ritmo>=60e3)): continue
        else: dias,ritmo,veces=None,0,1
        K.append(dict(id=i,t=d['t'],c=d['c'],v=d['v'],dias=dias and round(dias,1),ritmo=int(ritmo),veces=round(veces,1),pt=math.log10(d['v'])+.6*math.log10(max(1,ritmo/1e4))+.5*math.log10(max(1,min(veces,50)))))
    K.sort(key=lambda x:-x['pt']); pon('canales',C); pon('datos',D)
    # primer filtro, solo con los títulos (barato)
    P=("Channel: short narrated animated videos, in the third person, about ONE character doing something absurd but physically possible, whose main subject is one of: "+NICHO+". "
       "For each YouTube title give a score 0-10 of how likely the video is that kind of story IN ENGLISH. Score at most 3 when it is about neighbours, jobs, shops or curiosities. Score 0 when the title is not in English or it is gaming, Roblox, Minecraft, Lego, movie or series clip, kids content, animals, music, sport, news, documentary, 'If you...' or 'What if' or a list. Reply as JSON: {id: score}.\n")
    N={}; H=[K[j:j+60] for j in range(0,min(len(K),240),60)]
    with T(4) as ex:
        for r in ex.map(lambda h:gem([{"text":P+"\n".join(f"{x['id']} | {x['c']} | {x['t']}" for x in h)}],40),H):
            if isinstance(r,dict) and 'error' not in r: N.update(r)
            else: print('filtro de títulos fallido',str(r)[:100])
    for x in K: x['enc']=N.get(x['id'],0) if isinstance(N.get(x['id'],0),(int,float)) else 0
    for x in K: x['can']=C.get(x['c'],{}).get('enc',5)
    S=sorted([x for x in K if x['enc']>=5 and x['enc']+x['can']>=11],key=lambda x:-(x['pt']+x['enc']*.12+x['can']*.2)); N2={}; Z=[]
    for x in S:  # como mucho 3 por canal
        N2[x['c']]=N2.get(x['c'],0)+1
        if N2[x['c']]<=3: Z.append(x)
    S=Z; M=lee('analisis',{})
    for x in S:
        if x['id'] in M: x['a']=M[x['id']]
    pon('candidatos',S[:24])
    print(len(C),'canales ·',len(fallos),'sin respuesta ·',len(D),'vídeos ·',len(nuevos),'de búsquedas ·',len(K),'con visitas ·',len(S),'encajan por título')
    for x in S[:24]: print(f"{x['v']/1e6:5.2f}M {str(x['dias']):>5} días x{x['veces']:<5} {x['enc']} {x['t'][:70]} {x['c']} {x['id']}")

PV='''Watch and listen to this whole video. Reply ONLY with JSON:
{"idioma":"en/es/other","segundos":int,"animado":bool,"narrado":bool,"persona":"third/second/first","un_protagonista":bool,"delito_o_trampa":bool,"posible":0-10 (0 = magic, monsters or impossible physics; 5 = very unlikely but physically possible with real objects; 10 = could easily happen; cartoon exaggeration does NOT lower it),"para_ninos_pequenos":bool,"protagonista_animal":bool,"juego":"name of the game ONLY if the images are really recorded in or imitate Roblox, Minecraft, Lego or GTA; otherwise empty string. Ordinary 3D or stickman animation is NOT a game","clip_de_pelicula_o_serie":bool,"caso_real_con_nombres_o_fechas":bool,"frase_inicial":"first sentence literally, in its language","primer_plano":"what is seen in the first second, in Spanish","historia":"the whole story step by step in Spanish, max 90 words, including the ending","truco":"the key trick in one Spanish sentence","absurdo_visible":0-10 (is there an odd action you can understand with the sound off in 2 seconds?),"giro_final":0-10,
"nuestra_version":"in Spanish, max 70 words: the same core trick but with a different place, objects, character and a different ending joke, plausible in real life, male characters","titulo":"Spanish title, one short simple sentence in past tense, no ellipsis","buscar_es":["3 short Spanish search queries, 3 to 6 words, to find copies of this story"]}
Do not add facts that are not in the video.'''
def canales():
    """Puntúa de 0 a 10 cuánto se parece cada canal vigilado al nuestro (solo los que no tienen nota)."""
    C=lee('canales',{}); D=lee('datos',{}); P='''For each YouTube channel, from its latest titles, score 0-10 how much it makes: short NARRATED ANIMATED stories in English about one character with an absurd clever trick, crime, prison, police, thieves, spies or scams. 0 = gaming, Roblox, film clips, kids, news, real footage, or not in English. JSON {channel: score}.\n'''
    X=[a for a in C if 'enc' not in C[a]]; B=[X[j:j+35] for j in range(0,len(X),35)]
    def f(b): return gem([{"text":P+"\n".join(a+' || '+' | '.join(d['t'][:60] for d in [d for d in D.values() if d['c']==a][:9]) for a in b)}],45)
    with T(4) as ex:
        for r in ex.map(f,B):
            for a,n in (r.items() if 'error' not in r else []):
                if a in C and isinstance(n,(int,float)): C[a]['enc']=n
    pon('canales',C); O=sorted(C.items(),key=lambda x:-x[1].get('enc',-1)); print(len(X),'por puntuar; con 5 o más:',sum(c.get('enc',0)>=5 for c in C.values()))
    for a,c in O[:45]: print(c.get('enc'),a,c.get('mediana'),max([d['v'] for d in D.values() if d['c']==a] or [0]))

NICHO="""prison (prisoners, guards, escapes), bank or armored truck robbery, heist (jewels, museum, casino, safe), police against thief, smuggling or border, kidnapping, bomb, war, soldiers or spies"""
def nicho(K):
    """De que tema es cada historia. Solo valen los del canal; robos entre vecinos, oficinas, tiendas y curiosidades, no."""
    X=[x for x in K if x.get('a',{}).get('historia') and 'irreal' not in x['a']]
    if not X: return
    r=gem([{"text":"""Classify each story. Reply ONLY with a JSON array of objects {"id":...,"tema":...,"irreal":...,"tonteria":...,"molde_tu":...}, one per story, same ids.
tema: the MAIN subject, one of: carcel, atraco, robo de joyas o museo, estafa, policia contra ladron, contrabando, secuestro, bomba, guerra o espias, otro. estafa means a con artist or a gang tricking victims out of money, never contracts, salaries or office politics. Use otro for neighbours, offices, jobs, shops, barbers, pranks, revenge between ordinary people, science or history of objects. BUT if the story is about robbing or protecting a bank, an ATM, a safe or an armored truck, use atraco even when the main character is an employee, a handyman or a shop owner.
irreal: true ONLY if the story needs magic, superpowers, monsters, talking or trained animals, an imaginary law or rule of the world, or legendary kings. A trick done with ordinary objects (paint, tools, vehicles, food, cement) is false even when it is exaggerated, very unlikely or would fail in real life.
tonteria: 0-10, how much the plot turns on somebody doing something that looks stupid or senseless to the others and turns out to be a clever plan.
molde_tu: true if it is told as advice or a hypothesis to the viewer ("if you...", "how X becomes Y") instead of the story of one character.
"""+"\n".join(f"{x['id']} | {x['a']['historia']}" for x in X)}],45)
    if not isinstance(r,list): print('tema sin mirar:',str(r)[:120]); return
    r={d.get('id'):d for d in r if isinstance(d,dict)}
    for x in X:
        d=r.get(x['id'])
        if d and 'irreal' in d: x['a'].update(tema='' if d.get('tema')=='otro' else d.get('tema',''),irreal=bool(d['irreal']),tonteria=d.get('tonteria') or 0,molde_tu=bool(d.get('molde_tu')))

def juzga(a):
    """Motivos para descartar una historia ya vista por Gemini. Lista vacía = cumple."""
    return [m for m,c in [('no es de nuestro nicho',a.get('tema')==''),('no es inglés',a.get('idioma')!='en'),('no es animado',not a.get('animado')),('sin narrador',not a.get('narrado')),('habla de «tú»',a.get('persona')=='second' or a.get('molde_tu')),('mágica o imposible',a.get('irreal')),('animal de protagonista',a.get('protagonista_animal')),('videojuego',re.search('roblox|minecraft|lego|gta|grand',str(a.get('juego') or ''),re.I)),('película o serie',a.get('clip_de_pelicula_o_serie')),('caso real',a.get('caso_real_con_nombres_o_fechas')),('muy largo',(a.get('segundos') or 0)>130)] if c]

def probar():
    """Pasa por el filtro ejemplos que el usuario ya juzgó (ejemplos.json: id -> [debe pasar, qué es]). Repetir hasta que no falte ninguno."""
    E=lee('ejemplos',{}); M=lee('analisis_ejemplos',{}); F=[i for i in E if i not in M][:5]
    def f(i):
        a=gem([{"file_data":{"file_uri":"https://www.youtube.com/watch?v="+i}},{"text":PV}],40); return i,a[0] if isinstance(a,list) else a
    with T(5) as ex: R=dict(ex.map(f,F))
    for i,a in R.items():
        if 'error' in a: print('sin ver',i,a['error'])
    M.update({i:a for i,a in R.items() if 'error' not in a}); nicho([dict(id=i,a=a) for i,a in M.items()]); pon('analisis_ejemplos',M); mal=0
    for i,(debe,que) in E.items():
        if i not in M: continue
        a=M[i]; no=juzga(a); ok=(not no)==debe; mal+=not ok
        print('bien' if ok else 'MAL ',i,que,'| tema',a.get('tema'),'| irreal',a.get('irreal'),'| tontería',a.get('tonteria'),'|',', '.join(no) or 'CUMPLE')
    print('mal:',mal,'· faltan por ver:',sum(i not in M for i in E))

def analizar():
    K=lee('candidatos',[]); t=time.time()
    for x in K:
        if isinstance(x.get('a'),list): x['a']={}
    P=[x for x in K if not x.get('a') or 'error' in x['a']][:5]  # 5 por tanda: gratis hay pocas por minuto
    def f(x):
        x['a']=gem([{"file_data":{"file_uri":"https://www.youtube.com/watch?v="+x['id']}},{"text":PV}],28)
        if isinstance(x['a'],list): x['a']=x['a'][0]
    with T(4) as ex: list(ex.map(f,P))
    nicho(K)
    for x in K:
        a=x.get('a') or {}; 
        if not a or 'error' in a: continue
        no=juzga(a)
        x['no']=no; x['nota']=round(x['pt']+.12*a.get('tonteria',0)+.08*a.get('absurdo_visible',0)+.1*a.get('giro_final',0)-.9*len(no)+.05*(a.get('posible') or 0),2)
    C=lee('canales',{})
    for x in P:  # aprende: el canal que da vídeos que no valen baja puesto
        if any(m in x.get('no',[]) for m in ('no es inglés','no es animado','videojuego','película o serie','infantil')) and x['c'] in C: C[x['c']]['enc']=max(0,C[x['c']].get('enc',5)-1.5)
        elif x.get('no')==[] and x['c'] in C: C[x['c']]['enc']=min(10,C[x['c']].get('enc',5)+.5)
    pon('canales',C)
    M=lee('analisis',{}); M.update({x['id']:x['a'] for x in K if x.get('a') and 'error' not in x['a']}); pon('analisis',M)
    pon('candidatos',K); q=[x['id'] for x in K if not x.get('a') or 'error' in x['a']]
    print('analizados',len(K)-len(q),'· quedan',len(q),q[:4],[x['a'].get('error') for x in K if x.get('a') and 'error' in x['a']][:2])
    for x in K:
        if 'no' in x: print(x['nota'],x['id'],x['t'][:50],'|',', '.join(x['no']) or 'CUMPLE')

def copias():
    D=lee('datos',{})
    K=[x for x in lee('candidatos',[]) if x.get('no')==[]]; K.sort(key=lambda x:-x['nota']); t=time.time()
    for x in K[:4]:
        if 'es' in x: continue
        o={}
        for q in x['a'].get('buscar_es',[])[:2]:
            if time.time()-t>22: break
            try:
                for v in busca(q,'','es','ES')[:12]: o[v['id']]=v
            except urllib.error.HTTPError as e: print('parada:',e.code); t=0; break
            except Exception as e: print(q,repr(e)[:60])
            time.sleep(2.5)
        for i,d in D.items():
            if espanol(d['t']): o.setdefault(i,dict(t=d['t'],v=d['v']))
        r=gem([{"text":"Story: "+x['a']['historia']+"\nWhich of these YouTube titles in Spanish could tell the SAME story (same trick)? Be strict. JSON: {\"iguales\":[ids]}\n"+"\n".join(f"{i} | {v['t']}" for i,v in o.items())}],25)
        x['es']=[dict(id=i,t=o[i]['t'],v=o[i].get('vt') or o[i]['v']) for i in r.get('iguales',[]) if i in o]; x['mirados']=len(o); x['buscado']=t>0
    K0=lee('candidatos',[]); m={x['id']:x for x in K}; pon('candidatos',[m.get(x['id'],x) for x in K0])
    for x in K[:4]: print(x['nota'],x['t'][:60],'| parecidos en español:',x.get('es','SIN MIRAR'))

def informe():
    K=lee('candidatos',[]); V=lee('vistos',{})
    for x in K:  # las copias en español restan: por cuántas hay y por las visitas que tienen
        E=x.get('es') or []; tot=sum(e['v'] if isinstance(e['v'],int) else num(e['v']) for e in E); x['copias']=(len(E),tot); x['final']=x.get('nota',0)-.25*min(len(E),12)-(.5*math.log10(tot/1e4) if tot>1e4 else 0)
    B=sorted([x for x in K if x.get('no')==[] and x['copias'][0]<8],key=lambda x:-x['final']); Q=[x for x in K if x.get('no')==[] and x['copias'][0]>=8]; L=[f'# Radar {HOY}','']
    for n,x in enumerate(B[:3],1):
        a=x['a']; L+=[f"## {n}. {a.get('titulo')}",f"- Original: https://www.youtube.com/shorts/{x['id']} · {x['c']} · {x['v']:,} visitas".replace(',','.')+(f" · {x['dias']} días · {x['veces']} veces lo normal de su canal" if x['dias'] else ''),f"- Empieza: «{a.get('frase_inicial')}» · se ve: {a.get('primer_plano')}",f"- Historia: {a.get('historia')}",f"- **Lo nuestro distinto:** {a.get('nuestra_version')}",'- En español: '+('SIN MIRAR' if 'es' not in x else '; '.join(f"{e['t']} ({e['v']}) https://www.youtube.com/shorts/{e['id']}" for e in sorted(x['es'],key=lambda e:-(e['v'] if isinstance(e['v'],int) else num(e['v'])))[:3]) or f"ninguno igual entre {x['mirados']} títulos mirados"),'']
    if not B: L+=['Hoy no hay ninguna que cumpla todas las normas.','']
    L+=['## Descartadas']+[f"- {x['t'][:80]} https://www.youtube.com/shorts/{x['id']}: ya hay {x['copias'][0]} parecidas en español" for x in Q]+[f"- {x['t'][:80]} ({x['v']/1e6:.1f} M) https://www.youtube.com/shorts/{x['id']}: {', '.join(x['no'])}" for x in K if x.get('no')]
    os.makedirs(A+'/informes',exist_ok=True); open(f'{A}/informes/{HOY}.md','w').write('\n'.join(L)+'\n')
    for x in K:
        if x.get('no') or x in B[:3] or x in Q: V[x['id']]=HOY
    pon('vistos',V); print('\n'.join(L))
if __name__=='__main__': {'mirar':mirar,'canales':canales,'analizar':analizar,'copias':copias,'informe':informe,'probar':probar}[sys.argv[1]]()
