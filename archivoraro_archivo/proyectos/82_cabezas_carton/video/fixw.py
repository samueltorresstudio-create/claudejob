# Whisper alarga la 1.ª palabra tras una pausa (empieza en el silencio): se recorta a una duración razonable por letras
import json,re
L=json.load(open('words82.json'))
for ln in L:
    for w in ln['w']:
        n=len(re.sub(r'[^\wáéíóúñ]','',w[2])); mx=.12+.07*n
        if w[1]-w[0]>mx+.15: w[0]=round(w[1]-mx,3)
    ln['t0']=ln['w'][0][0]
json.dump(L,open('words82.json','w'),ensure_ascii=False)
open('voice82.js','w').write('window.LINES='+json.dumps(L,ensure_ascii=False)+';window.TOTAL='+str(round(L[-1]['t1']+1.2,2))+';\n')
for i,l in enumerate(L): print(i,l['t0'],l['t1'])
