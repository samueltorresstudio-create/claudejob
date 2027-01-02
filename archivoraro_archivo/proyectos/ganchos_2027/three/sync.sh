#!/bin/bash
# bash sync.sh TALLER → taller del 110 + los decorados, la gente y los objetos de los ganchos (el 110 no se toca)
W=$1; H=$(cd "$(dirname "$0")" && pwd); bash $H/../../110_pin/three/sync.sh $W; cp $H/*.py $H/gan_obj.js $H/carga.js $W/ 2>/dev/null
python3 - "$W" "$H" <<'P'
import sys,re
W,H=sys.argv[1:]; R=lambda f:open(f,encoding='utf8').read()
def cam(f,a,b,n=1):
    s=R(f'{W}/{f}'); assert a in s,(f,a[:60]); open(f'{W}/{f}','w',encoding='utf8').write(s.replace(a,b,n))
g=R(f'{H}/gan_gente.js'); cam('multitud110.js','  const LISTA = {\n',g+'  const LISTA = { ...GAN,\n')
cam('multitud110.js','piel: D.barba','piel: D.antifaz ? antif() : D.barba')
cam('comp110.html','<script src="objetos110_b.js"></script>','<script src="objetos110_b.js"></script><script src="gan_obj.js"></script>')
s=R(f'{W}/escenario110.js'); i=s.rindex(' return G;'); s=s[:i]+R(f'{H}/gan_escena.js')+s[i:]
a='TA=5;'; assert a in s; s=s.replace(a,a+'G.gr=[GA,GB,M];',1); open(f'{W}/escenario110.js','w',encoding='utf8').write(s)
cam('objetos110.js',"pegote(X, 0, 0, k, sd, 0); X.restore(); } continue; }","if (f.col) { X.fillStyle = '#15101a'; X.beginPath(); X.arc(0, 0, k * 1.15, 0, 7); X.fill(); X.fillStyle = f.col; X.beginPath(); X.arc(0, 0, k * .86, 0, 7); X.fill(); X.fillStyle = 'rgba(255,255,255,.75)'; X.beginPath(); X.arc(-k * .3, -k * .3, k * .24, 0, 7); X.fill(); } else pegote(X, 0, 0, k, sd, 0); X.restore(); } continue; }\n      if (f.t === 'zzzG') { for (let i = 0; i < 3; i++) { const u = ((f.u || 0) + i / 3) % 1, P = [f.c[0] + .22 * Math.sin(u * 7) + .35 * u, f.c[1] + 1.0 * u, f.c[2]], p = proj(cam, P), z = (.10 + .22 * u) * cam.pr[5] * 960 / zv(P); X.save(); X.globalAlpha = Math.min(1, u * 6, (1 - u) * 5); X.translate(p[0], p[1]); X.rotate(-.2 + .3 * Math.sin(u * 7)); X.font = '900 ' + z * 1.4 + 'px Inter, Arial Black, sans-serif'; X.textAlign = 'center'; X.textBaseline = 'middle'; X.lineJoin = 'round'; X.lineWidth = z * .30; X.strokeStyle = '#15101a'; X.strokeText('Z', 0, 0); X.fillStyle = '#fff'; X.fillText('Z', 0, 0); X.restore(); } continue; }")
cam('scene110.js','REV.pinta(scene,cam,s,','G.capta&&G.capta(r,s,cam);REV.pinta(scene,cam,s,')
P
