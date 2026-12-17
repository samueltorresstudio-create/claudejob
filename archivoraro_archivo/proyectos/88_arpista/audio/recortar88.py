# Recorta las pausas del audio ElevenLabs del 88: cada pausa >0,3 s (silencedetect -35 dB) se deja en 0,15 s, sin atempo.
# Uso: ffmpeg -i voz88_original_72s.mp3 -af silencedetect=noise=-35dB:d=0.3 -f null - (→ sil.txt «inicio fin» por línea)
#      ffmpeg -i voz88_original_72s.mp3 -ac 1 -ar 44100 orig.wav && python3 recortar88.py   → voz88_recortada.wav (64,82 s) y cortes88.json
import numpy as np, wave, json, sys
KEEP = float(sys.argv[1]) if len(sys.argv) > 1 else .15
w = wave.open('orig.wav'); sr = w.getframerate(); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32)
sil = [tuple(map(float, l.split())) for l in open('sil.txt')]
fade = int(.01 * sr); out = []; pos = 0; mapa = []
for s, e in sil:
    c0 = s + KEEP / 2; c1 = e - KEEP / 2; out.append(a[int(pos * sr):int(c0 * sr)]); mapa.append((c0, c1)); pos = c1
out.append(a[int(pos * sr):]); res = out[0]
for seg in out[1:]:
    r = np.linspace(0, 1, fade); res = np.concatenate([res[:-fade], res[-fade:] * (1 - r) + seg[:fade] * r, seg[fade:]])
res = np.clip(res, -32768, 32767).astype(np.int16)
o = wave.open('voz88_recortada.wav', 'wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr); o.writeframes(res.tobytes()); o.close()
json.dump(mapa, open('cortes88.json', 'w')); print(len(res) / sr, 's')
