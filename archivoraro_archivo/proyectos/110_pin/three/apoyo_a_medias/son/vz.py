import sys,subprocess,numpy as np,math
sys.path.insert(0,'/home/user/claudejob/archivoraro_archivo/proyectos/110_pin/three')
import video110 as V
SR=48000
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','../audio/voz110_original.mp3' if 0 else '/home/user/claudejob/archivoraro_archivo/proyectos/110_pin/audio/voz110_original.mp3','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32)
print(len(x)/SR, np.abs(x).max())
d=lambda y:20*math.log10(np.sqrt((y**2).mean())+1e-9)
for l in range(18):
    a,b=V.T0[l],V.ult(l+1); y=x[int(a*SR):int(b*SR)]; h=480; f=np.sqrt((y[:len(y)//h*h].reshape(-1,h)**2).mean(1)); f=f[f>f.max()*.08]; print(l+1, round(a,2), round(b,2), 'rms hablado %.1f'%(10*math.log10((f**2).mean())), 'pico %.2f'%np.abs(y).max())
for a,b in((43.4,44.6),(48.7,49.1),(56.2,56.6),(64.5,64.84)):
    print(a,[round(d(x[int(q*SR):int((q+.05)*SR)])) for q in np.arange(a,b,.05)])
