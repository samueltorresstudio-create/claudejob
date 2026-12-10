#!/bin/bash
# new_v2.sh <dir_proyecto> : proyecto nuevo con el MÉTODO v2 del 79 (el aprobado). Lee antes references/primera_vez.md.
set -e
K="$(cd "$(dirname "$0")/.." && pwd)"; P="$1"
[ -z "$P" ] && { echo "uso: new_v2.sh <dir_proyecto>"; exit 1; }
mkdir -p "$P"
cp "$K"/engine_3d/{util3d.js,core3d.js,followcam.js} "$P/"
cp "$K"/engine_3d/pj99/{pjt.js,life.js,acting.js,models.js,tendero2d.js} "$P/"
cp "$K"/engine_3d/v2/{three_post.js,render.js,auditar.js,auditar_fotos.py} "$P/"
cp -r "$K"/engine_3d/v2/fonts "$P/"
cp "$K"/engine_3d/v2/index_base.html "$P/index.html"
cp "$K"/engine_3d/v2/sc_head_base.js "$P/sc_head.js"
cp "$K"/scripts/fake_voice.py "$P/" 2>/dev/null || true
echo "Listo: $P"
echo "1) index.html: cambia glb_SITIO.js / world_SITIO.js / models_PROYECTO.js."
echo "2) sc_head.js viene del 79: adapta TINT/RIM/HAZE, BOX, ST, COWS y las ayudas propias del 79."
echo "3) sc.js = cat sc_head.js sc_escenas.js > sc.js"
echo "4) node auditar.js  → 0 BLOQUEA antes de enseñar nada (primera_vez.md)."
