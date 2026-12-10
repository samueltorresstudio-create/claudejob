import sys, numpy as np, soundfile as sf, os
sys.path.insert(0, '/home/user/claudejob/.claude/skills/archivoraro/scripts')
from audio_core import Mix, SR
import musopts as MO
voz = sys.argv[1]
v, sr = sf.read(voz); v = v if v.ndim == 1 else v.mean(1)
if sr != SR: v = np.interp(np.arange(int(len(v) * SR / sr)) / SR, np.arange(len(v)) / sr, v)
D = 16.0; v = v[:int(D * SR)]
for nm in 'ABC':
    m = Mix('.', seed=1); getattr(MO, 'opt' + nm)(m, 0, D)
    bed = m.bed[:int(D * SR)]; vr = np.sqrt(np.mean(v[np.abs(v) > .02] ** 2))
    bed = bed / np.sqrt(np.mean(bed ** 2)) * vr * .25
    out = bed.copy(); out[:len(v), 0] += v * .95; out[:len(v), 1] += v * .95
    fade = np.clip((D - np.arange(len(out)) / SR) / 1.0, 0, 1); out *= fade[:, None]; out /= np.abs(out).max() / .9
    sf.write(f'mus_{nm}.wav', out, SR)
    os.system(f'ffmpeg -y -loglevel error -i mus_{nm}.wav -b:a 160k /home/user/claudejob/archivoraro_archivo/proyectos/82_cabezas_carton/musica_opcion_{nm}.mp3')
    print(nm, 'ok')
