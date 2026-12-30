#!/bin/bash
# montar87o.sh WS — VÍDEO ENTERO: tramos 1-6 (WS/p1, p2n, p3b, p4, p5, p6 + desenfoque WS/bl), subtítulos y WS/a6.wav → 87_v4_completo*.mp4 (cada vez en una carpeta nueva)
set -e; WS=${1:?WS}; H=$(cd "$(dirname "$(readlink -f "$0")")" && pwd); cd "$WS"; J=$(mktemp -d "$WS/junto_XXXX"); mkdir "$J/u"
for d in p1 p2n p3b p4 p5 p6; do ln -s "$WS"/$d/*.jpg "$J/u/"; done
python3 - "$J" <<'P'
import glob, os, re, json, sys
import numpy as np
from PIL import Image
J = sys.argv[1]; G = {}
for f in glob.glob('bl/f_*.jpg'): n = int(re.findall(r'(\d+)\.jpg', f)[0]); G.setdefault(n // 100, []).append(f)
for n, fs in G.items():
    o = J + '/u/f_%06d.jpg' % n
    if os.path.lexists(o) and len(fs) == 13: im = Image.fromarray((sum(np.asarray(Image.open(f).convert('RGB'), np.float32) for f in fs) / 13).round().astype(np.uint8)); im.save(o + '.b', 'JPEG', quality=93); os.replace(o + '.b', o)
F = sorted(int(re.findall(r'(\d+)\.jpg', f)[0]) for f in glob.glob(J + '/u/f_*.jpg')); assert F == list(range(len(F))), 'faltan fotogramas'
sys.path.insert(0, os.path.dirname(os.path.realpath('video87.py'))); import video87 as V
json.dump([x for x in V.WORDS if x[1] <= len(F) / 30], open(J + '/w.json', 'w')); print(len(F), 'fotogramas'); open(J + '/dur', 'w').write('%.3f' % (len(F) / 30))
P
python3 "$H/../../85_mina_bailarin/three/subs85.py" "$J/w.json" "$J/u" "$J/us"
T=$(cat "$J/dur"); O=$H/87_v4_completo; ffmpeg -v error -y -framerate 30 -i "$J/us/f_%06d.jpg" -i a6.wav -map 0:v -map 1:a -t $T -af "volume=3.3dB,alimiter=limit=0.87:attack=4:release=60:level=disabled,afade=t=out:st=$(python3 -c "print($T-.3)"):d=0.28" -c:v libx264 -crf 20 -maxrate 8M -bufsize 16M -preset fast -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart $O.mp4
ffmpeg -v error -y -i $O.mp4 -vf scale=720:-2 -c:v libx264 -preset fast -crf 26 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart ${O}_VER.mp4; ls -la $O*
