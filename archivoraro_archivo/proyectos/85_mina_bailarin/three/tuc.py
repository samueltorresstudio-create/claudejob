import subprocess,sys,numpy as np
for V in sys.argv[1:]:
    ar=subprocess.run(['ffmpeg','-v','error','-i',V,'-vn','-ac','1','-ar','8000','-f','s16le','-'],capture_output=True).stdout
    sa=np.frombuffer(ar,np.int16).astype(np.float32);hop=80
    env=np.log(np.sqrt(np.convolve(sa**2,np.ones(hop)/hop,'same')[::hop]+1)); r=[]
    for k0 in range(0,len(env)-200,50):
        w=env[k0:k0+200]-np.convolve(env[k0:k0+200],np.ones(25)/25,'same');w=w[12:-12]
        if w.std()<.15: continue
        ac=np.correlate(w,w,'full')[len(w)-1:];ac/=ac[0];lag=8+int(np.argmax(ac[8:34]))
        if ac[lag]>.4: r.append((k0/100,lag,round(float(ac[lag]),2),round(float(ac[2*lag]),2)))
    print(V.split('/')[-1],r)
