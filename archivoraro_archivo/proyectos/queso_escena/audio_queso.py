import numpy as np, soundfile as sf
SR=44100;D=6.6;N=int(SR*D);out=np.zeros((N,2));rng=np.random.default_rng(3)
def add(sig,t,g=1.0,pan=0.0):
    i=int(t*SR);sig=sig[:max(0,N-i)];l=np.sqrt(.5*(1-pan));r=np.sqrt(.5*(1+pan));out[i:i+len(sig),0]+=sig*g*l;out[i:i+len(sig),1]+=sig*g*r
def env(n,a=.005,d=.2):
    t=np.arange(n)/SR;return np.minimum(1,t/a)*np.exp(-t/d)
def lp(x,k):
    y=np.zeros_like(x);a=np.broadcast_to(np.asarray(k,float),x.shape);acc=0.0
    for i in range(len(x)):acc+=a[i]*(x[i]-acc);y[i]=acc
    return y
def noise(n):return rng.standard_normal(n)
# mar de fondo
n=N;w=lp(noise(n),.02);w*=.5+.5*np.sin(np.arange(n)/SR*2*np.pi*.25)**2;add(w*.5,0,.35)
# música: punteo alegre tipo ukelele (Do mayor), 132 bpm
notes=[60,64,67,72,67,64,62,65,69,74,69,65,64,67,72,76,72,67,62,67,71,74,71,67];beat=60/132/2
for k in range(int(D/beat)):
    f=440*2**((notes[k%len(notes)]-69)/12);L=int(SR*.35);t=np.arange(L)/SR
    s=(np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t)+.15*np.sin(6*np.pi*f*t))*env(L,.003,.12)
    add(s,k*beat,.09,(-.3 if k%2 else .3))
    if k%4==0:fb=440*2**((notes[k%len(notes)]-12-69-12)/12);Lb=int(SR*.3);tb=np.arange(Lb)/SR;add(np.sin(2*np.pi*fb*tb)*env(Lb,.005,.2),k*beat,.18)
# portazo y salida del queso
add(lp(noise(int(SR*.4)),.15)*env(int(SR*.4),.001,.07),0.0,1.1,-.4)
# rodar: retumbo con golpecitos a cada vuelta (velocidad de la rueda)
def vel(t):
    e=lambda x:0 if x<0 else 1 if x>1 else x*x*(3-2*x);l=lambda a,b,x:a+(b-a)*x
    return 3.1 if t<1.1 else l(3.1,1.55,e((t-1.1)/.8)) if t<1.9 else 1.55 if t<3.8 else l(1.55,.85,e((t-3.8)/.65)) if t<4.45 else .85 if t<4.6 else l(.85,0,e((t-4.6)/1.3))
tt=np.arange(N)/SR;v=np.array([vel(x) for x in tt[::100]]);v=np.repeat(v,100)[:N]
rum=lp(noise(N),.01)*3*v/3.1;ph=np.cumsum(v/(2*np.pi*.52)/SR);thump=np.exp(-((ph%1)*40))*np.sin(2*np.pi*70*tt)
on=(tt<6.4).astype(float);add((rum*.6+thump*.5*v/3.1)*on,0,.7)
# crujidos de madera
for tc in [1.2,3.05,5.25]:
    L=int(SR*.35);t=np.arange(L)/SR;f=180+60*np.sin(2*np.pi*7*t);add(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*env(L,.05,.12)*.25*lp(noise(L)+1,.3),tc,.35,.2)
# gaviotas
for tg,pan in [(.35,.6),(2.9,-.5),(5.9,.4)]:
    for j in range(2):
        L=int(SR*.22);t=np.arange(L)/SR;f=1400-500*t/.22;add(np.sin(2*np.pi*np.cumsum(f)/SR)*env(L,.01,.1),tg+j*.25,.12,pan)
# «¡uoh!» del tambaleo: silbido que sube y baja
L=int(SR*.5);t=np.arange(L)/SR;add(lp(noise(L),.25)*np.sin(np.pi*t/.5)*.6,2.5,.5)
# agacharse (roce de ropa), salto (whoosh), vueltas (whoosh), caída (golpe) y ta-da
L=int(SR*.25);add(lp(noise(L),.4)*np.sin(np.pi*np.arange(L)/L)*.4,4.05,.4)
L=int(SR*.8);t=np.arange(L)/SR;add(lp(noise(L),.08+.5*t)*np.sin(np.pi*t/.8)**2,4.42,.9)
L=int(SR*.45);t=np.arange(L)/SR;add(lp(noise(L),.5)*np.sin(np.pi*t/.45)*(.5+.5*np.sin(2*np.pi*9*t)),4.65,.5,.3)
L=int(SR*.5);t=np.arange(L)/SR;add((np.sin(2*np.pi*(60-30*t)*t)*1.2+lp(noise(L),.2))*env(L,.001,.09),5.18,1.2)
for k,(m,dt) in enumerate([(72,0),(79,.13),(84,.26)]):
    f=440*2**((m-69)/12);L=int(SR*(.25 if k<2 else .7));t=np.arange(L)/SR;s=sum(np.sin(2*np.pi*f*h*t)/h for h in range(1,7))*env(L,.01,.18 if k<2 else .5);add(s,5.35+dt,.22)
# el queso cae de lado al final
L=int(SR*.35);add((lp(noise(L),.1)+np.sin(2*np.pi*55*np.arange(L)/SR))*env(L,.002,.08),6.42,.8,-.2)
out/=max(1e-9,np.abs(out).max())/.89;sf.write('queso.wav',out,SR);print('ok')
