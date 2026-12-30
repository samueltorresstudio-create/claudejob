# prueba_camino109.py — comprueba que camino109.py y escenario109.js dan EXACTAMENTE el mismo suelo y el mismo camión, y escribe camino109.json (tabla cada 0,5 m)
import subprocess, json, os, re, camino109 as c
A = os.path.dirname(os.path.abspath(__file__)); s = open(A + '/escenario109.js').read(); j = s[s.index('export const RU='):s.index('Object.assign(window')].replace('export ', '')
t = open(A + '/salas109.js').read(); m = t[t.index(' const media='):t.index('window.POSA')]
js = j + "const G={},cl=0;" + m + "const o=[];for(let i=0;i<1400;i++){const x=-60+i*.2,z=-240+((i*37)%600);o.push([caminoZ(x),caminoY(x),suelo(x,z),caminoY(x,.9)]);}const q=[];for(let x=-10;x<180;x+=3.3){const c=G.posa({p:x<9?[x,2]:[x]});q.push([...c.p,c.ry,c.cab,c.bal]);}console.log(JSON.stringify([o,q]));"
o, q = json.loads(subprocess.run(['node', '-e', js], capture_output=True, text=True, check=True).stdout); e = 0
for i, r in enumerate(o): x = -60 + i * .2; z = -240 + ((i * 37) % 600); e = max(e, *(abs(a - b) for a, b in zip(r, (c.caminoZ(x), c.caminoY(x), c.suelo(x, z), c.caminoY(x, .9)))))
x = -10; f = 0
for r in q: k = c.camion(x, 2 if x < 9 else None); f = max(f, *(abs(a - b) for a, b in zip(r, k['p'] + [k['ry'], k['cab'], k['bal']]))); x += 3.3
print('suelo: diferencia máxima %.1e m · camión posado: %.1e' % (e, f)); assert e < 1e-9 and f < 2e-4
json.dump(dict(nota='tabla de caminoZ y caminoY (la fórmula está en camino109.py y escenario109.js)', gordos=c.GORDOS, baches=c.BACHES, sacudidas_x=[round(v, 2) for v in c._X0], tabla=[[round(9 + i * .5, 2), round(c.caminoZ(9 + i * .5), 3), round(c.caminoY(9 + i * .5), 3)] for i in range(351)]), open(A + '/camino109.json', 'w'), separators=(',', ':'))
