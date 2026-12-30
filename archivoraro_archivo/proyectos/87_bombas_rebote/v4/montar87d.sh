#!/bin/bash
# montar87d.sh WS — une tramo 1 (WS/p1) + tramo 2 (WS/p2, con el desenfoque de WS/bl), subtítulos y sonido → 87_tramos_1_2*.mp4
set -e; WS=${1:?WS}; H=$(cd "$(dirname "$(readlink -f "$0")")" && pwd); cd "$WS"; rm -rf u us; mkdir u
ln -s "$WS"/p1/*.jpg u/; ln -s "$WS"/p2/*.jpg u/
python3 - <<'P'
import glob, os, re
import numpy as np
from PIL import Image
G = {}
for f in glob.glob('bl/f_*.jpg'): n = int(re.findall(r'(\d+)\.jpg', f)[0]); G.setdefault(n // 100, []).append(f)
for n, fs in G.items():
    o = 'u/f_%06d.jpg' % n
    if os.path.lexists(o) and len(fs) == 13: os.remove(o); Image.fromarray((sum(np.asarray(Image.open(f).convert('RGB'), np.float32) for f in fs) / 13).round().astype(np.uint8)).save(o, quality=93)
print('desenfoque', len(G), 'fotogramas')
P
python3 "$H/../../85_mina_bailarin/three/subs85.py" words_2.json u us
O=$H/87_tramos_1_2; ffmpeg -v error -y -framerate 30 -i us/f_%06d.jpg -i a2.wav -map 0:v -map 1:a -t 24.83 -af "afade=t=out:st=24.45:d=0.38" -c:v libx264 -crf 20 -maxrate 9M -bufsize 18M -preset fast -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart $O.mp4
ffmpeg -v error -y -i $O.mp4 -vf scale=720:-2 -c:v libx264 -preset fast -crf 25 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart ${O}_VER.mp4; ls -la $O*
