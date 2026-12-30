# reconocer87.py: transcribe la voz con tiempos (sherpa-onnx de pip + modelo sherpa-onnx-nemo-fast-conformer-ctc-en-de-es-fr-14288-int8 de github.com/k2-fsa/sherpa-onnx/releases, tag asr-models) → asr87.json
import sherpa_onnx, soundfile as sf, json, sys, glob
d=glob.glob('/tmp/asr87m/sherpa*/')[0]
r=sherpa_onnx.OfflineRecognizer.from_nemo_ctc(model=glob.glob(d+'*.onnx')[0],tokens=d+'tokens.txt',num_threads=4)
a,sr=sf.read('/tmp/asr87/voz16.wav',dtype='float32')
# trozos cortados en pausas
import numpy as np
h=160; e=np.array([np.sqrt((a[i:i+h]**2).mean()) for i in range(0,len(a)-h,h)]); cuts=[0]
sil=e<e.max()*.012; i=0
while i<len(sil):
    if sil[i]:
        j=i
        while j<len(sil) and sil[j]: j+=1
        if j-i>=20 and (i+j)/200-cuts[-1]>6: cuts.append((i+j)/200)
        i=j
    else: i+=1
cuts.append(len(a)/sr); W=[]
for c0,c1 in zip(cuts,cuts[1:]):
    s=r.create_stream(); s.accept_waveform(sr,a[int(c0*sr):int(c1*sr)]); r.decode_stream(s); R=s.result
    for t,k in zip(R.timestamps,R.tokens):
        if k.startswith((' ','▁')) or not W: W.append([round(c0+t,3),k.strip(' ▁')])
        else: W[-1][1]+=k
        if len(W[-1])==2: W[-1].append(0)
        W[-1][2]=round(c0+t,3)
json.dump(W,open('/tmp/asr87/asr.json','w'),ensure_ascii=False); print(len(W)); print(' '.join('%s@%.2f'%(w[1],w[0]) for w in W))
