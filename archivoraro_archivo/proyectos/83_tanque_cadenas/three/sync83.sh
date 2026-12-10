#!/bin/bash
# copia el 83 al espacio de trabajo de three.js (el mismo de los vídeos 80/82: node_modules/three 0.170 + page_q.html)
# los .glb van como módulos base64 (file:// no deja hacer fetch)
W=${1:-/tmp/claude-0/-home-user-claudejob/8cea376d-f800-5b44-9806-5327cac5d35c/scratchpad/3d}
P=$(cd "$(dirname "$0")/.." && pwd)
cp $P/three/*.js $W/
for n in campo crab; do f=$P/blender/${n}83.glb; o=$W/glb83_$n.js; if [ ! -f $o ] || [ $f -nt $o ]; then printf 'export default "' > $o; base64 -w0 $f >> $o; printf '";\n' >> $o; fi; done
printf 'export default ' > $W/crab83_info.js; cat $P/blender/crab83_info.json >> $W/crab83_info.js; printf ';\n' >> $W/crab83_info.js
cp $P/three/*.html $W/ 2>/dev/null
