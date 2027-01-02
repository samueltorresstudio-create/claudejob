// escenario111.js — LAS BOTELLAS. 1 unidad = 1 m. DOS SITIOS: la base en la selva (origen) y el bombardero (donde diga estado.avion). Cámara de tierra siempre en +z mirando a −z.
// CLAVES del estado: ../CLAVES_ESCENARIO.md (avion {p,r}, compuertas 0..1, bomba {p,r,cuelga}, cajas, botellas, botella, gotas, faroles, faroles3, selva, base, tapada, boom {t}, antorchas 0..1)
import {ayudas} from './ayudas110.js';
import {cosas} from './cosas111.js';
import {avion} from './avion111.js';
import {selva,costa,CLARO} from './selva111.js';
import {base} from './base111.js';
import {txt} from './acabado110.js';
export function construir(E){
 const {THREE:T3,scene}=E,Y=ayudas(E),{V,G,PI}=Y;G.RIN.value=0;G.dentro=0;G.BANDERAS=[];G.costa=costa;
 const U=cosas(E,Y);avion(E,Y,U);selva(E,Y);base(E,Y,U);
 G.suelo=(x,z)=>CLARO(x,z)<1.15?0:G.altura(x,z);window.SUELO=G.suelo;
 const AV=G.avion,av=new T3.Vector3(),GR=G.botella();scene.add(GR);G.una=GR;
 // ---------- nubes sueltas: estado.nubesP = [[x,y,z, ancho, opacidad, cuál, color]…]
 const NP=[];G.nubesP=L=>{NP.forEach(q=>q.visible=false);(L||[]).forEach(([x,y,z,w,o=.9,k=0,c='#7f9fe0'],i)=>{if(!NP[i]){NP[i]=new T3.Sprite(new T3.SpriteMaterial({transparent:true,depthWrite:false,fog:false}));NP[i].name='nubeP';NP[i].renderOrder=-5;scene.add(NP[i]);}const q=NP[i];q.visible=true;q.material.map=txt('nube'+(k%4),1,1);q.material.color.set(c).multiplyScalar(1.5);q.material.opacity=o;q.position.set(x,y,z);q.scale.set(w,w/1.7,1);});};
 // ---------- ¡BUM!: bola de fuego, chorros de tierra, humo y cosas volando. estado.boom = {p:[x,y,z], u:0..1}
 const BO=new T3.Group();BO.name='boom';scene.add(BO);const r=(()=>{let s=90210;return()=>(s=(s*16807)%2147483647)/2147483647;})(),ra=(a,b)=>a+(b-a)*r();
 const chorro=E.tex(256,1024,(g,w,h)=>{g.clearRect(0,0,w,h);for(let i=0;i<300;i++){const u=Math.pow(r(),.8),x=w/2+(r()-.5)*w*(.16+.60*u),y=h*(1-u*.97),s=(3+r()*15)*(1-.45*u);g.globalAlpha=(.95-.6*u)*(.5+.5*r());g.fillStyle=['#6a4226','#8a5a34','#4e3020','#b07a48','#3a2418'][(r()*5)|0];g.beginPath();g.ellipse(x,y,s,s*(1.3+r()*2.2),(x-w/2)*.002,0,7);g.fill();}g.globalAlpha=1;const q=g.createLinearGradient(0,h,0,h*.25);q.addColorStop(0,'rgba(106,66,38,.96)');q.addColorStop(1,'rgba(106,66,38,0)');g.globalCompositeOperation='destination-over';g.fillStyle=q;g.beginPath();g.moveTo(w*.34,h);g.lineTo(w*.14,h*.2);g.lineTo(w*.86,h*.2);g.lineTo(w*.66,h);g.fill();},1);
 const sp=(map,c,o,add)=>{const q=new T3.Sprite(new T3.SpriteMaterial({map,color:c,transparent:true,opacity:o,depthWrite:false,fog:false,blending:add?T3.AdditiveBlending:T3.NormalBlending}));q.name='boom';BO.add(q);return q;},PZ=[];
 for(let i=0;i<30;i++){const a=i*2.4,k=i/30;PZ.push([sp(txt('nube'+i%4,1,1),new T3.Color(['#5a4a5c','#7a5f5c','#3f3a52','#93705c'][i%4]).multiplyScalar(1.1),.92),'humo',a,k,ra(2.2,3.9),r()]);}
 for(let i=0;i<15;i++)PZ.push([sp(chorro,'#ffffff',1),'tierra',-1.25+2.5*i/14+ra(-.06,.06),r(),ra(3.2,6.4),r()]);
 for(let i=0;i<26;i++){const a=i*2.4,k=i/26;PZ.push([sp(txt('nube'+(i+1)%4,1,1),new T3.Color(['#ff6a14','#ffa21f','#ff8418','#e8400c'][i%4]).multiplyScalar(1.9),.95),'fuego',a,k,ra(1.3,2.4),r()]);}
 for(let i=0;i<12;i++)PZ.push([sp(txt('nube'+i%4,1,1),new T3.Color('#ffe27a').multiplyScalar(2.4),.95),'nucleo',i*2.4,i/12,ra(.9,1.5),r()]);
 const FLA=sp(G.haloT,new T3.Color('#ffd28a'),.95,1),CHI=[];for(let i=0;i<46;i++)CHI.push([sp(G.haloT,new T3.Color('#ffb040').multiplyScalar(1.5),1,1),r()*6.28,ra(.15,1.45),ra(2.5,7.5),ra(.10,.26)]);
 G.boom=b=>{BO.visible=!!b;if(!b)return;const [x,y,z]=b.p,u=b.u??.45,e=Math.pow(u,.5);BO.position.set(x,y,z);for(const [q,t,a,k,s,w] of PZ){const R=Math.sqrt(k);if(t==='humo'){const d=2.9*R*e+.3;q.position.set(Math.cos(a)*d*1.15,1.3+2.9*e*(.45+.75*w)+Math.sin(a)*d*.55,-.5+.5*w);q.scale.set(s*1.5*e,s*e,1);q.material.rotation=a;q.renderOrder=3;}
   else if(t==='tierra'){const L=s*1.25*e;q.center.set(.5,0);q.material.rotation=-a*.92;q.position.set(a*.55,-.2,.35+w*.3);q.scale.set(1.5*e+L*.26,L,1);q.renderOrder=5;}
   else if(t==='fuego'){const d=1.7*R*e;q.position.set(Math.cos(a)*d*1.1,1.15+1.1*e+Math.sin(a)*d*.95,.15+.3*w);q.scale.set(s*1.5*e,s*e,1);q.material.rotation=a*1.7;q.renderOrder=4;}
   else{const d=.85*R*e;q.position.set(Math.cos(a)*d,1.0+.7*e+Math.sin(a)*d*.9,.6);q.scale.set(s*1.4*e,s*e,1);q.material.rotation=a;q.renderOrder=6;}}
  FLA.position.set(0,1.5,.9);FLA.scale.set(13*e,13*e,1);FLA.renderOrder=7;for(const [q,a,el,l,s] of CHI){const d=l*e;q.position.set(Math.cos(a)*Math.cos(el)*d,.6+Math.sin(el)*d*1.1,Math.abs(Math.sin(a))*Math.cos(el)*d*.7+.5);q.scale.set(s*1.6,s*1.6,1);q.renderOrder=8;}};
 G.estado=(s,x)=>{const c=x.cam.position,enAv=!!s.avion,tie=s.selva??(enAv?0:1),ba=s.base??tie;
  AV.visible=enAv;if(enAv){AV.position.set(...s.avion.p);AV.rotation.set(...(s.avion.r||[0,0,0]));AV.updateMatrixWorld(true);}G.puertas(s.compuertas??1);for(const [h,k] of G.helices)h.rotation.z=(s.t||0)*26*k+k;
  const par=(o,m)=>{const p=enAv&&!m?AV:scene;if(o.parent!==p)p.add(o);};
  const b=s.bomba;G.bomba.visible=!!b;if(b){par(G.bomba,b.mundo);G.bomba.position.set(...b.p);G.bomba.rotation.set(...(b.r||[0,0,0]));par(G.cables,b.mundo);G.cuelga(1,b.cuelga);}else G.cuelga(0);
  G.cajas(s.cajas);if(enAv)scene.children.filter(o=>o.name==='caja'&&o.visible).forEach(o=>AV.add(o));G.botellas(s.botellas,c);G.gotas(s.gotas);G.faroles3(s.faroles3);
  GR.visible=!!s.botella;if(s.botella){GR.position.set(...s.botella.p);GR.rotation.set(...(s.botella.r||[0,0,0]));GR.scale.setScalar(s.botella.s||1);}
  G.selva.visible=!!tie;G.base.visible=!!ba;const lejos=c.y>40;scene.traverse(o=>{if(o.name==='palL')o.visible=!!tie;});G.faroles(s.faroles,x.cam);G.monton.visible=!!s.tapada;G.hoja.forEach((h,i)=>{h.rotation.y=(i?1:-1)*(s.puerta||0);});
  const an=s.antorchas??1;for(const [f,a,i] of G.fuego){const k=1+.10*Math.sin((s.t||0)*17+i*2);f.visible=a.visible=an>.02;f.scale.set(.52*an*k,.80*an/k,1);f.material.rotation=.06*Math.sin((s.t||0)*9+i);a.material.opacity=.50*an;}
  G.nubesP(s.nubesP);G.matas(s.matas);{const q=s.gramo,k=q?q[3]||1:1;G.gramo.scale.setScalar(k);if(q)G.gramo.position.set(q[0]-2.3*k,q[1]-.56*k,q[2]-1.52*k);else G.gramo.position.set(0,0,0);}G.boom(s.boom);G.marU.uD.value.copy(s.luna?V(s.luna[0],s.luna[1],s.luna[2]):V(0,.3,-1));G.marU.uT.value=s.t||0;G.marU.uN.value=s.marI??1;if(scene.fog)G.marU.uF.value.copy(scene.fog.color);};
 G.luces=(s)=>{const L=[];if(s.avion)G.lamparas.forEach((p,i)=>{av.set(...p).applyMatrix4(AV.matrixWorld);L.push({p:av.toArray(),c:'#ffbe82',i:(i<3?6.5:4)*(s.lamp??1),d:11});});
  if(s.avion&&s.azul!==0)for(const [p,i,d] of [[[0,.7,-6.3],9,6],[[0,-2.0,.4],7,5]])L.push({p:av.set(...p).applyMatrix4(AV.matrixWorld).toArray(),c:'#5c9cff',i:i*(s.azul??1),d});
  if(s.avion&&s.lampF)L.push({p:V(...s.lampF).applyMatrix4(AV.matrixWorld).toArray(),c:'#ffae55',i:s.lampFi??14,d:10});
  if(G.base.visible){const an=s.antorchas??1,f=1+.06*Math.sin((s.t||0)*13);for(const [x,z,h] of G.antor)L.push({p:[x,h+.45,z+.25],c:'#ffa050',i:6.5*an*f,d:9});L.push({p:[0,2.45,-5.2],c:'#ffc46a',i:5*(s.lampP??1),d:6});}
  for(const q of s.faroles3||[])L.push({p:[q.p[0],q.p[1]+.2,q.p[2]+.1],c:'#ffae50',i:6,d:6});if(s.boom){const [x,y,z]=s.boom.p;L.push({p:[x,y+1.8,z+1.6],c:'#ff9a3a',i:90*(s.boom.luz??1),d:30});}for(const q of s.focos||[])L.push({p:q[0],c:q[1],i:q[2],d:q[3]||10});return L;};
 return G;}
