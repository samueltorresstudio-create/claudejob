#!/bin/bash
# rt.sh carpeta fotogramas [cols]: prueba rápida con full17v.json (fotogramas sueltos con subtítulos)
W=/tmp/claude-0/s/076612206983/scratchpad/ws85; S=/home/user/claudejob/archivoraro_archivo/proyectos/85_mina_bailarin/three; cd $W; cp $S/{scene85.js,comp85.html,chars85_2d.js,desierto85.js,render85.js} .
rm -rf $1 $1s; FR=full17v.json OUTD=$1 SEL=$2 node render85.js full 4 | grep -a FULL; python3 -I $S/subs85.py $S/../audio/words85.json $1 $1s 30 >/dev/null; python3 -I hoja.py $1s $1.jpg ${3:-8}
