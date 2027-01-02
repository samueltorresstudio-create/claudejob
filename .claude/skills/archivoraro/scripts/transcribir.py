"""transcribir.py → comprueba de VERDAD que un MP3 de ElevenLabs dice el guion (sin huggingface). Uso:
  mkdir asr && cd asr && python3 -m venv v && v/bin/pip install sherpa-onnx numpy
  curl -L -o m.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2   # 640 MB, 10 s
  mkdir m && tar xjf m.tar.bz2 -C m; ffmpeg -i voz.mp3 -ac 1 -ar 16000 -f f32le v.f32
  v/bin/python transcribir.py RUTA/audio/tiemposNN.json     # 30 s. Diferencias normales: 300 por trescientos, Silva por silba, amaca, clink
"""
import sys, sherpa_onnx as so, numpy as np, glob, re, json, difflib, unicodedata
D=glob.glob('m/*')[0]; g=lambda p:sorted(glob.glob(D+'/'+p))[0]
r=so.OfflineRecognizer.from_whisper(encoder=g('*encoder.int8.onnx'),decoder=g('*decoder.int8.onnx'),tokens=g('*tokens.txt'),language='es',task='transcribe',num_threads=2)
a=np.fromfile('v.f32',np.float32); J=json.load(open(sys.argv[1])); F=J['frases'] if isinstance(J,dict) else J
L=[(f['ini'],f['fin'],f['texto']) for f in F]
def n(t): t=unicodedata.normalize('NFD',t.lower()); t=''.join(c for c in t if unicodedata.category(c)!='Mn'); return re.findall(r'\w+',t)
tot=ok=0
for i,(x,y,t) in enumerate(L,1):
    s=r.create_stream(); s.accept_waveform(16000,np.concatenate([np.zeros(3200,np.float32),a[int(max(0,x-.1)*16000):int((y+.12)*16000)],np.zeros(4800,np.float32)])); r.decode_stream(s); o=s.result.text.strip()
    A,B=n(t),n(o); m=sum(b.size for b in difflib.SequenceMatcher(None,A,B,autojunk=False).get_matching_blocks()); tot+=len(A); ok+=m; print(i,f'{m}/{len(A)}',o)
print('palabras',ok,'de',tot)
