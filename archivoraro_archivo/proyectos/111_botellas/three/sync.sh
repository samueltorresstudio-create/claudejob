#!/bin/bash
# bash sync.sh TALLER → copia al taller lo del 111 y TODO lo común, que se coge del 110 (no se guarda dos veces)
W=$1; H=$(cd "$(dirname "$0")" && pwd); R=$H/../..; D=$R/110_pin/three; mkdir -p $W; cd $W
[ -d node_modules/three ] || { npm init -y >/dev/null; npm i three@0.170.0 >/dev/null; }
cp $R/82_cabezas_carton/video/{page_q.html,caras82.js,chars82.js} $R/83_tanque_cadenas/three/chars83_2d.js $R/85_mina_bailarin/three/chars85_2d.js $R/86_dormilon/three/chars86_2d.js $R/92_lavandero/three/chars92_2d.js $W/
cp $R/109_garbanzos/three/tex109.js $W/tex110.js
cp $D/{acabado110.js,ayudas110.js,pjn.js,cuerpo_v1.js,fx91.js,fx91b.js,fx110.js,chars110_2d.js,objetos110.js} $W/
sed -i "s/w === 'ge'/w === 'ge_110'/g" $W/pjn.js   # en pjn.js «ge» llevaba monóculo de fábrica: el general del 111 no lleva
sed -i 's/vec3 g=mix(vec3(.56,.36,.17),vec3(.33,.36,.12),smoothstep(-.5,-.12,y));/vec3 g=mix(vec3(.03,.10,.13),vec3(.05,.20,.22),smoothstep(-.5,-.12,y));/' $W/acabado110.js   # suelo del reflejo: selva de noche, no tierra de día
cp $H/voz111.json $W/; cp $H/*.js $H/*.html $W/; cp $H/*.py $W/ 2>/dev/null || true
python3 $H/multitud111.py $D/multitud110.js $H/soldados111.js $W/multitud111.js   # piezas del 110 + lista de soldados del 111
cp $R/personajes_v2/{repartos_hoja.js,caras_frente.js,ojos_hoja.js,parpadeo_hoja.js} $W/; sed -i 's/comp100/comp111/' $W/caras_frente.js; python3 $R/personajes_v2/poner.py $W/comp111.html $W/reparto111_v3.js >/dev/null
grep -q 'src="pjn.js"' $W/comp111.html || sed -i 's#</body>#<script src="pjn.js"></script></body>#' $W/comp111.html
# extra111_b.js usa lo de pjn.js: tiene que cargarse el último (si no, no hay farolL, brillo, velo, antifaz ni ojeras)
sed -i 's#<script src="extra111_b.js"></script>##; s#</body>#<script src="extra111_b.js"></script></body>#' $W/comp111.html
# marineros111.js (A): marineros de «nos hunden los barcos»; necesita pjn.js y va detrás
sed -i 's#<script src="extra111_b.js"></script></body>#<script src="marineros111.js"></script><script src="extra111_b.js"></script></body>#' $W/comp111.html
# (C) cara aplastada contra un tronco: n.apl = [lado, 0..1] (APL111 está en extra111_b.js)
sed -i 's/CAB = `${CABt}${c}<\/g>`/CAB = `${CABt}${X.apl \&\& X.apl[1] > .01 ? APL111(c, X.apl) : c}<\/g>`/' $W/pjn.js
# (A) gorra que se aplasta: n.gor = 0..1 (gorraCa, en chars111_2d.js)
sed -i 's/window.__NUCA = !!ch.nuca;/window.__NUCA = !!ch.nuca; window.__GOR = (ch.n || {}).gor || 0;/' $W/pjn.js
# (A) parpadeo y cambio de cara: cerrados del todo = una línea gruesa, nunca los ojos aplastados en dos rayitas
python3 - $W/pjn.js <<'PARP'
import sys; p = sys.argv[1]; s = open(p).read()
for a, b in (("t = ch.blink > .5 ? '-'", "t = ch.blink > .5 || (E.ab ?? 1) < .3 ? '-'"), ("${r1((E.ab ?? 1) * 100) / 100})${/[DSR]/", "${t === '-' ? 1 : r1((E.ab ?? 1) * 100) / 100})${/[DSR]/"), ("""`<path d="M-60,4 H60" ${L}/>`""", """`<path d="M-62,2 Q0,15 62,2" ${L.replace('"21"', '"30"')}/>`""")):
    assert s.count(a) == 1, a; s = s.replace(a, b)
open(p, 'w').write(s)
PARP
# la campanilla del «alarido» va DETRÁS de los dientes y cuelga en el hueco de la boca (encima de ellos parecía una mancha roja)
python3 - $W/chars110_2d.js <<'CAMP'
import sys
p = sys.argv[1]; t = open(p).read(); u = '<path d="M0,-24 V6" stroke="${LEN}" stroke-width="15" stroke-linecap="round"/>'; d = '<path d="M-74,-38 Q0,-62 74,-38 L70,-10 Q0,-30 -70,-10Z" fill="#fff"/>'
if u in t:
    assert t.count(u) == 1 and t.count(d) == 1; t = t.replace(u, '').replace(d, '<path d="M0,-24 V20" stroke="${LEN}" stroke-width="17" stroke-linecap="round"/>' + d); open(p, 'w').write(t)
CAMP
