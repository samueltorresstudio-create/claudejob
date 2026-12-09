#!/bin/bash
# copia el 83 al espacio de trabajo de three.js (el mismo de los vídeos 80/82: node_modules/three 0.170 + page_q.html)
W=${1:-/tmp/claude-0/-home-user-claudejob/8cea376d-f800-5b44-9806-5327cac5d35c/scratchpad/3d}
P=$(cd "$(dirname "$0")/.." && pwd)
cp $P/three/*.js $W/ && cp $P/blender/crab83.glb $P/blender/campo83.glb $P/blender/crab83_info.json $W/
