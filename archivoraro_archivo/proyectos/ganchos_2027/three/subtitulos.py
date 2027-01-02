#!/usr/bin/env python3
# subtitulos.py [clip…] — pone los subtítulos (estilo SUBT del 110: Inter 900 blanca, borde negro) encima de los fotogramas ya pintados, sin repintar.
# Sale ../clips/ganchoN_nombre_subtitulos.mp4 con el sonido de ../clips/ganchoN_nombre.mp4, y una hoja de cada uno en $W/sub_CLIP.jpg
import json, os, subprocess, sys
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); W = os.environ.get('W', '/tmp/claude-0/s/185890087868/scratchpad/wg'); AB, AR = 1560, 300
# (desde, hasta, texto, altura): abajo durante el plano corto; arriba, en el cielo, cuando la cámara ya ha salido (abajo taparía caras)
T = dict(
 iguales=('gancho1_casas_iguales', 3.9, [(0, .55, 'Pintó todas', AB), (.55, 1.5, 'las casas iguales…', AB), (1.6, 2.3, 'y la policía', AR), (2.3, 2.95, 'no encuentra', AR), (2.95, 3.9, 'la suya.', AR)]),
 salon=('gancho2_furgon_en_el_salon', 3.55, [(0, .6, 'Robó un furgón', AB), (.6, 1.4, 'blindado…', AB), (1.55, 2.25, 'y le construyó', AR), (2.25, 2.85, 'una casa', AR), (2.85, 3.55, 'encima.', AR)]),
 noche=('gancho3_pinto_la_noche', 3.9, [(0, .7, 'Pintó la noche', AB), (.7, 1.35, 'en la ventana…', AB), (1.6, 2.5, 'y los guardias', AR), (2.5, 3.9, 'no despiertan.', AR)]),
 borra=('gancho4_borro_su_casa', 3.9, [(0, .6, 'Borró su casa', AB), (.6, 1.4, 'con una brocha…', AB), (1.7, 2.35, 'y la policía', AR), (2.35, 3.9, 'no la encuentra.', AR)]),
 hoyo=('gancho5_precipicio_del_banco', 3.9, [(0, .65, 'Pintó un precipicio', 250), (.65, 1.45, 'delante del banco…', 250), (1.6, 2.2, 'y la policía', 250), (2.2, 2.85, 'no se atreve', 250), (2.85, 3.9, 'a cruzar.', 250)]))
q = sys.argv[1:] or list(T); txt = sorted({(x[2], x[3]) for c in q for x in T[c][2]}); D = W + '/subs'; os.makedirs(D, exist_ok=True)
js = """const {chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch(),p=await b.newPage();await p.goto('file://'+process.cwd()+'/comp110.html');await p.evaluate(()=>document.fonts.load('900 92px Inter'));const L=%s;for(let i=0;i<L.length;i++){const d=await p.evaluate(([t,y])=>{const c=document.getElementById('C'),X=c.getContext('2d');c.width=1080;c.height=1920;X.translate(0,y-1452);X.wordSpacing='16px';SUBT(t);return [c.toDataURL('image/png').split(',')[1],document.fonts.check('900 92px Inter')];},L[i]);if(!i)console.log('Inter',d[1]);fs.writeFileSync('subs/'+i+'.png',Buffer.from(d[0],'base64'));}await b.close();})();""" % json.dumps(txt)
open(W + '/subs.js', 'w').write(js); subprocess.run(['node', 'subs.js'], cwd=W, check=True); P = {k: Image.open(f'{D}/{i}.png').convert('RGBA') for i, k in enumerate(txt)}
for c in q:
    n, dur, L = T[c]; o = f'{H}/../clips/{n}'
    f = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', '30', '-i', '-', '-i', o + '.mp4', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', o + '_subtitulos.mp4'], stdin=subprocess.PIPE); S = []
    for i in range(round(dur * 30)):
        m = Image.open(f'{W}/fr_{c}/f_{i:06d}.jpg').convert('RGB'); s = next((x for x in L if x[0] - .001 <= i / 30 < x[1] - .001), None)
        if s: m.paste(P[s[2:]], (0, 0), P[s[2:]])
        f.stdin.write(m.tobytes())
        if i % 8 == 4: S.append(m.resize((240, 427)))
    f.stdin.close(); assert f.wait() == 0; h = Image.new('RGB', (240 * 8, 427 * -(-len(S) // 8))); [h.paste(m, (k % 8 * 240, k // 8 * 427)) for k, m in enumerate(S)]; h.save(f'{W}/sub_{c}.jpg', quality=86); print(n, 'LISTO')
