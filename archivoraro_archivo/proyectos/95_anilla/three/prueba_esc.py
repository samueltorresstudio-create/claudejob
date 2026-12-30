# fotos del escenario sin personajes, para mirarlo: python3 prueba_esc.py > stp.json
import json
S=[]
def E(n,p,l,f,m='tarde95',**k): S.append(dict(name=n,p=p,l=l,fov=f,t=2.0,mood=m,chars=[],**k))
N=[1.2,.8,-9.4]
E('a_gancho',[.25,1.15,3.6],[.15,.80,-1],42)
E('b_alto',[0,5,7],[.5,0,-6],50)
E('c_nido',[1.5,2.1,-4.9],[1.25,1.75,-9.4],46)
E('d_caja',[2.3,2.35,-6.9],[2.2,1.45,-9.2],44,rot=dict(tapaN=[-1.9,0,0]))
E('e_rendija',[2.35,1.75,-7.0],[2.2,1.38,-8.9],38)
E('f_reves',[1.2,2.6,-12.5],[.4,.5,0],50)
E('g_terraza',[199.8,1.45,3.9],[200,1.0,-1.5],46,'noche95')
E('h_tumbado',[-.1,1.0,3.3],[-.1,.35,-.6],44)
print(json.dumps(S))
