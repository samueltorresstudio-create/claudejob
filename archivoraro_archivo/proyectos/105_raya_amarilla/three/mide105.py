import numpy as np, json, sys, wave
from scipy.signal import spectrogram, welch, resample_poly
sys.path.insert(0,'/home/user/claudejob/archivoraro_archivo/proyectos/105_raya_amarilla/three'); import video105 as T
B=sys.argv[1]; SR=48000; z=np.load(B+'_pistas.npz'); fx=z['fx'].mean(1); mus=z['mus'].mean(1); amb=z['amb'].mean(1); EV=json.load(open(B+'.json'))
w=wave.open(B+'.wav'); y=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2)/32768
db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
print('dur',len(y)/SR,'pico',np.abs(y).max(),'clips',(np.abs(y)>.999).sum(),'DC',y.mean(0),'corr LR',np.corrcoef(y.T)[0,1])
print('bucle: salto entre última y primera muestra',np.abs(y[0]-y[-1]),'antes',db(y[-2400:]),'después',db(y[:2400]))
h=240; e=np.array([np.sqrt((fx[i*h:(i+1)*h]**2).mean()) for i in range(len(fx)//h)])+1e-6
K=[x for x in EV if x[2]>=.2 and 'MÚSICA' not in x[1] and 'paso' not in x[1]]
mal=0
for t,n,g in K:
    i=round(t*SR/h); a=max(1,i-14); b=min(len(e)-3,i+16); d=[np.log(e[j:j+2].mean()/e[max(0,j-3):j].mean()) for j in range(a,b)]; j=a+int(np.argmax(d)); dt=(j*h/SR-t)*1000
    if abs(dt)>17 or max(d)<.5: mal+=1; print(f'   ojo {t:.2f} {n}: ataque a {dt:+.0f} ms (x{np.exp(max(d)):.1f})')
print(len(K),'golpes,',mal,'dudosos')
print('música / fx / amb por tramos de 2 s'); print(' '.join(f'{k*2}:{db(mus[k*2*SR:(k+1)*2*SR]):.0f}/{db(fx[k*2*SR:(k+1)*2*SR]):.0f}/{db(amb[k*2*SR:(k+1)*2*SR]):.0f}' for k in range(34)))
for nm,x in (('total',y.mean(1)),('mus',mus),('fx',fx)):
    f,p=welch(x,SR,nperseg=8192); print(nm,{f'{a}-{b}':round(100*p[(f>=a)&(f<b)].sum()/p.sum()) for a,b in ((0,80),(80,200),(200,500),(500,1500),(1500,4000),(4000,20000))})
# silencio y momento fuerte
# tuctuctuc del comprobador
s8=resample_poly(y.mean(1),1,6)*32768; ho=80; en=np.log(np.sqrt(np.convolve(s8**2,np.ones(ho)/ho,'same')[::ho]+1)); tu=[]
for k0 in range(0,len(en)-200,50):
    q=en[k0:k0+200]-np.convolve(en[k0:k0+200],np.ones(25)/25,'same'); q=q[12:-12]
    if q.std()<.15: continue
    ac=np.correlate(q,q,'full')[len(q)-1:]; ac/=ac[0]; l=8+int(np.argmax(ac[8:34])); 
    if ac[l]>.55 and 2*l<len(ac) and ac[2*l]>.35: tu.append((k0/100,l,round(ac[l],2)))
print('tuctuctuc',tu)
# parecido entre golpes
seg=[(t,n,fx[int(t*SR):int(t*SR)+int(.12*SR)]) for t,n,g in K if t<66.9]; m=[]
for i in range(len(seg)):
    for j in range(i+1,len(seg)):
        if abs(seg[i][0]-seg[j][0])<.12: continue
        a,b=seg[i][2],seg[j][2]; F=np.fft.irfft(np.fft.rfft(a,16384)*np.conj(np.fft.rfft(b,16384))); m.append((np.abs(F).max()/np.sqrt((a**2).sum()*(b**2).sum()+1e-12),seg[i][:2],seg[j][:2]))
m.sort(reverse=True); print('más parecidos:',m[:4])
# ---- propio del 105 ----
P=T.T_PUM; I=T.T_TIR; print('tramos dB:',' | '.join(f'{n} {db(y[int(a*SR):int(b*SR)]):.1f}' for n,a,b in (('antes del sello',P-1.6,P-.8),('aire contenido',T.T_SEL+.1,P-.10),('vacío sello',P-.06,P+.01),('PUM 0-.4',P+.02,P+.42),('onda .4-1',P+.42,P+1.02),('flotan',P+1.1,T.T_LLA2-.1),('caen',T.T_LLA2,T.T_ARR-.25),('vacío tirón',I-.045,I),('TIRÓN 0-.4',I+.01,I+.41),('espera de la mano',T.tw(4,'paga',fin=True),T.T_MAN-.02))))
w=int(.4*SR); s=int(.02*SR)
import scipy.signal as ssg
def K(x): x=ssg.lfilter([1.53512485958697,-2.69169618940638,1.19839281085285],[1,-1.69065929318241,.73248077421585],x,axis=0); return ssg.lfilter([1,-2,1],[1,-1.99004745483398,.99007225036621],x,axis=0)
c=np.cumsum(np.vstack([np.zeros(2),K(y)**2]),0); M=-.691+10*np.log10(((c[w::s]-c[:-w:s][:len(c[w::s])])/w).sum(1)+1e-12); t=np.arange(len(M))*s/SR
L=[]; m=M.copy()
for _ in range(12): i=int(np.argmax(m)); L.append((round(t[i],2),round(float(m[i]),1))); m[max(0,i-40):i+40]=-99
print('momentos más fuertes (ventana 0,4 s, LUFS):',L)
r=np.array([db(y[i:i+960]) for i in range(0,len(y)-960,960)])
for u in (-35,-45,-60):
    g=[];
    for i,v in enumerate(r):
        if v<u:
            if g and i-g[-1][1]<=1: g[-1][1]=i
            else: g.append([i,i])
    print(f'huecos por debajo de {u} dB:',[(round(a*.02,2),round((b-a+1)*.02,2)) for a,b in g if b-a>=(3 if u>-60 else 0)])
print('LUFS por segundo:',' '.join(f'{int(k)}:{M[int(k*50):int(k*50)+50].mean():.0f}' for k in range(66)))

from scipy.signal import butter as bt, sosfiltfilt as sf
hp=sf(bt(4,300,'high',fs=SR,output='sos'),y,axis=0); c=np.cumsum(np.vstack([np.zeros(2),hp**2]),0); q=10*np.log10(((c[w::s]-c[:-w:s][:len(c[w::s])])/w).sum(1)+1e-12); L=[]
for _ in range(8): i=int(np.argmax(q)); L.append((round(float(t[i]),2),round(float(q[i]),1))); q[max(0,i-30):i+30]=-99
print('por encima de 300 Hz, momentos más fuertes (0,4 s):',L)
f,p=welch(mus,SR,nperseg=8192); print('música por encima de 500 Hz: %.0f %%'%(100*p[f>=500].sum()/p.sum()))
