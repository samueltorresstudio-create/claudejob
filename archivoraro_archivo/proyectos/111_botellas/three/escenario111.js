import './extra111_b.js';
// escenario111.js — LAS BOTELLAS. 1 unidad = 1 m. DOS SITIOS: la base en la selva (origen) y el bombardero (donde diga estado.avion). Cámara de tierra siempre en +z mirando a −z.
// CLAVES del estado: ../CLAVES_ESCENARIO.md (avion {p,r}, compuertas 0..1, bomba {p,r,cuelga}, cajas, botellas, botella, gotas, faroles, faroles3, selva, base, tapada, boom {t}, antorchas 0..1)
import {ayudas} from './ayudas110.js';
import {cosas} from './cosas111.js';
import {avion} from './avion111.js';
import {selva,costa,CLARO} from './selva111.js';
import {base} from './base111.js';
import {barco} from './barco111.js';
import {txt,std} from './acabado110.js';
export function construir(E){
 const {THREE:T3,scene}=E,Y=ayudas(E),{V,G,PI}=Y;G.RIN.value=0;G.dentro=0;G.BANDERAS=[];G.costa=costa;
 const U=cosas(E,Y);avion(E,Y,U);selva(E,Y);base(E,Y,U);const MARB=barco(E,Y,U);
 G.suelo=(x,z)=>CLARO(x,z)<1.15?0:G.altura(x,z);window.SUELO=G.suelo;
 const AV=G.avion,av=new T3.Vector3(),GR=G.botella();scene.add(GR);G.una=GR;
 // ---------- nubes sueltas: estado.nubesP = [[x,y,z, ancho, opacidad, cuál, color]…]
 const NP=[];G.nubesP=L=>{NP.forEach(q=>q.visible=false);(L||[]).forEach(([x,y,z,w,o=.9,k=0,c='#7f9fe0'],i)=>{if(!NP[i]){NP[i]=new T3.Sprite(new T3.SpriteMaterial({transparent:true,depthWrite:false,fog:false}));NP[i].name='nubeP';NP[i].renderOrder=-5;scene.add(NP[i]);}const q=NP[i];q.visible=true;q.material.map=txt('nube'+(k%4),1,1);q.material.color.set(c).multiplyScalar(1.5);q.material.opacity=o;q.position.set(x,y,z);q.scale.set(w,w/1.7,1);});};
 // ---------- ¡BUM!: bola de fuego, chorros de tierra, humo y cosas volando. estado.boom = {p:[x,y,z], u:0..1}
 const BO=new T3.Group();BO.name='boom';scene.add(BO);const r=(()=>{let s=90210;return()=>(s=(s*16807)%2147483647)/2147483647;})(),ra=(a,b)=>a+(b-a)*r();
 // bultos de coliflor con su luz y su sombra: cada lienzo es un montón de bolas pintadas de atrás adelante
 const i9=a=>Math.round(a/2.4);
 const bultos=(k,P,ab)=>E.tex(512,512,(g,w,h)=>{g.clearRect(0,0,w,h);g.filter='blur(1.6px)';const L=[...Array(64)].map(()=>{const a=r()*6.283,d=Math.sqrt(r());return [256+Math.cos(a)*d*158,256+Math.sin(a)*d*142,(34+58*r())*(1.18-.48*d),d+.35*r()];}).sort((a,b)=>b[3]-a[3]);
  for(const [x,y,R] of L){const q=g.createRadialGradient(x-R*.28,y-R*.34*ab,R*.05,x,y,R);P.forEach((c,i)=>q.addColorStop([0,.40,.74,.94,1][i],c));g.fillStyle=q;g.beginPath();g.arc(x,y,R,0,7);g.fill();}
  g.filter='none';if(ab>0){g.globalCompositeOperation='source-atop';const q=g.createLinearGradient(0,h*.38,0,h*.95);q.addColorStop(0,'rgba(255,120,30,0)');q.addColorStop(1,P[5]||'rgba(255,120,30,.55)');g.fillStyle=q;g.fillRect(0,0,w,h);g.globalCompositeOperation='source-over';}},1);
 const PAL={humo:['#a8969a','#86747c','#655668','#4a3f56','rgba(40,32,48,0)'],oscuro:['#7a5a48','#5c4036','#452f30','#33232a','rgba(28,18,26,0)'],fuego:['#ffe99a','#ffbf3a','#fb8418','#d8480c','rgba(110,24,8,0)'],rojo:['#ffb040','#f57a12','#dc4a0c','#a82a0c','rgba(70,16,10,0)'],nucleo:['#fffbe4','#fff0a4','#ffcf48','#ff9416','rgba(240,110,20,0)']};
 const BT={};for(const k in PAL)BT[k]=[0,1,2].map(i=>bultos(i,PAL[k],k==='humo'||k==='oscuro'?1:-.6));
 // chorro de tierra: cuerpo de polvo y terrones de bordes rotos, con su cara iluminada
 const chorro=i=>E.tex(384,1024,(g,w,h)=>{g.clearRect(0,0,w,h);for(let i=0;i<170;i++){const u=Math.pow(r(),1.15),x=w/2+(r()+r()-1)*w*(.10+.34*u),y=h*(1-u*.84)-20,R=(26+38*r())*(1-.35*u),a=.50*(1-u*.80),q=g.createRadialGradient(x-R*.2,y+R*.2,2,x,y,R),c=['120,76,44','84,52,34','150,98,56'][(r()*3)|0];q.addColorStop(0,`rgba(${c},${a})`);q.addColorStop(1,`rgba(${c},0)`);g.fillStyle=q;g.beginPath();g.arc(x,y,R,0,7);g.fill();}
  for(let i=0;i<95;i++){const u=Math.pow(r(),.7),x=w/2+(r()+r()-1)*w*(.12+.38*u),y=h*(1-u*.94)-30,s=(3+r()*r()*19)*(1-.35*u),n=7+(r()*4|0),a0=r()*6;g.fillStyle=['#2e1c16','#4a2e1e','#6c452a','#3a241a'][(r()*4)|0];g.beginPath();const Q=[...Array(n)].map((_,j)=>{const a=a0+j/n*6.283,k=s*(.65+.5*r());return [x+Math.cos(a)*k,y+Math.sin(a)*k*1.3];});Q.forEach(([X,Y],j)=>{const [A,B]=Q[(j+1)%n];j?g.quadraticCurveTo(X,Y,(X+A)/2,(Y+B)/2):g.moveTo((X+A)/2,(Y+B)/2);});g.quadraticCurveTo(...Q[0],(Q[0][0]+Q[1][0])/2,(Q[0][1]+Q[1][1])/2);g.fill();}
  g.globalCompositeOperation='destination-out';const q=g.createLinearGradient(0,h*.74,0,h*.97);q.addColorStop(0,'rgba(0,0,0,0)');q.addColorStop(1,'#000');g.fillStyle=q;g.fillRect(0,h*.74,w,h*.26);g.globalCompositeOperation='source-over';},1),CH=[0,1,2].map(chorro);
 const polv=E.tex(512,256,(g,w,h)=>{for(let i=0;i<60;i++){const a=r()*3.1416,d=Math.sqrt(r()),x=w/2+Math.cos(a)*d*w*.36,y=h*.86-Math.sin(a)*d*h*.50,R=26+r()*40,q=g.createRadialGradient(x-R*.2,y-R*.2,2,x,y,R),c=['196,140,92','160,108,70','214,160,108'][(r()*3)|0];q.addColorStop(0,`rgba(${c},.50)`);q.addColorStop(1,`rgba(${c},0)`);g.fillStyle=q;g.beginPath();g.arc(x,y,R,0,7);g.fill();}g.globalCompositeOperation='destination-out';const q=g.createLinearGradient(0,h*.55,0,h);q.addColorStop(0,'rgba(0,0,0,0)');q.addColorStop(1,'#000');g.fillStyle=q;g.fillRect(0,h*.55,w,h*.45);},1);
 const sp=(map,c,o,add)=>{const q=new T3.Sprite(new T3.SpriteMaterial({map,color:c,transparent:true,opacity:o,depthWrite:false,fog:false,blending:add?T3.AdditiveBlending:T3.NormalBlending}));q.name='boom';BO.add(q);return q;},PZ=[];
 const mete=(n,t,f)=>{for(let i=0;i<n;i++)PZ.push([f(i),t,i*2.4,(i+.5)/n,r(),r()]);};
 mete(26,'humo',i=>sp(BT.humo[i%3],new T3.Color(['#ffffff','#e8dcf0','#fff0e0'][i%3]),.96));
 mete(18,'rojo',i=>sp(BT.rojo[i%3],'#ffffff',.97));mete(15,'fuego',i=>sp(BT.fuego[i%3],'#ffffff',.97));mete(7,'nucleo',i=>sp(BT.nucleo[i%3],'#ffffff',.96));mete(13,'oscuro',i=>sp(BT.oscuro[i%3],'#ffffff',.93));
 for(let i=0;i<17;i++)PZ.push([sp(CH[i%3],'#ffffff',1),'tierra',-1.30+2.6*i/16+ra(-.07,.07),r(),r(),r()]);
 mete(9,'polvo',i=>sp(polv,'#ffffff',.90));
 const FLA=sp(G.haloT,new T3.Color('#ffb060'),.42,1),CHI=[];for(let i=0;i<60;i++)CHI.push([sp(G.haloT,new T3.Color('#ffb040').multiplyScalar(1.5),1,1),r()*6.28,ra(.15,1.45),ra(2.5,7.5),ra(.07,.22)]);
 // capas, de atrás adelante: humo → fuego rojo → fuego → corazón → humo oscuro que se lo come por los bordes → chorros de tierra → chispas
 G.boom=b=>{BO.visible=!!b;if(!b)return;const [x,y,z]=b.p,u=b.u??.45,e=Math.pow(u,.5),vu=u*.5;BO.position.set(x,y,z);for(const [q,t,a,k,w,v] of PZ){const R=Math.sqrt(k),C=Math.cos(a),S=Math.sin(a);let s;q.material.rotation=(w-.5)*.7+(v-.5)*vu;
   if(t==='humo'){const d=(3.1*R+.3)*e;s=(2.5+2.0*v)*e;q.position.set(C*d*1.05,1.7*e+2.3*e*(.5+.5*w)+S*d*.72,-.9+.4*w);q.renderOrder=3;}
   else if(t==='rojo'){const d=2.05*R*e;s=(1.7+1.1*v)*e;q.position.set(C*d*1.05,1.35+.9*e+S*d*.95,-.2+.2*w);q.renderOrder=4;}
   else if(t==='fuego'){const d=1.35*R*e;s=(1.3+1.0*v)*e;q.position.set(C*d*1.1,1.15+.7*e+S*d*.95,.15+.2*w);q.renderOrder=5;}
   else if(t==='nucleo'){const d=.72*R*e;s=(1.0+.7*v)*e;q.position.set(C*d*1.2,1.05+.65*e+S*d*.9,.45);q.renderOrder=6;}
   else if(t==='oscuro'){const d=(1.25+1.25*v)*e;s=(.9+.8*w)*e;q.position.set(C*d*1.15,1.45+.9*e+S*d*.9,.6);q.renderOrder=7;}
   else if(t==='polvo'){const b=(i9(a)-4)/4;s=(2.2+1.2*w)*e;q.center.set(.5,0);q.material.rotation=0;q.position.set(b*3.6*e,-.03,1.3+.8*v);q.scale.set(s*1.6,s*.62,1);q.renderOrder=9;continue;}
   else{const L=(4.0+3.6*w)*e*(.42+.58*Math.min(1,Math.abs(a)/.55)),an=-a*.80;q.center.set(.5,0);q.material.rotation=an;q.position.set(a*.85,-.10,.75+w*.3);q.scale.set(1.15*e+L*.20,L*(1-.30*Math.abs(a)/1.3),1);q.renderOrder=8;continue;}
   q.scale.set(s*1.15,s,1);if(b.abre&&(t==='humo'||t==='oscuro')){const g=b.abre;q.position.x+=(C>=0?1:-1)*g*(1.2+4.2*w);q.position.y+=g*(.5+1.6*v);q.position.z+=g*.8*v;q.scale.multiplyScalar(1+.15*g);}}   // (C) boom.abre 0..1: el humo se abre a los lados como un telón
  FLA.position.set(0,1.5,.9);FLA.scale.set(10*e,10*e,1);FLA.renderOrder=10;for(const [q,a,el,l,s] of CHI){const d=l*e;q.position.set(Math.cos(a)*Math.cos(el)*d,.6+Math.sin(el)*d*1.1,Math.abs(Math.sin(a))*Math.cos(el)*d*.7+.9);q.scale.set(s*1.6,s*1.6,1);q.renderOrder=11;}
   const A=b.a??1,AF=Math.min(A,b.af??1);for(const [q,t] of [...PZ,[FLA,'rojo'],...CHI.map(c=>[c[0],'rojo'])]){q.userData.o??=q.material.opacity;q.material.opacity=q.userData.o*(t==='rojo'||t==='fuego'||t==='nucleo'?AF:t==='polvo'||t==='tierra'?A*(b.at??1):A);}};   // boom.a = se disipa el humo · boom.af = se apaga el fuego
 G.estado=(s,x)=>{const c=x.cam.position,enAv=!!s.avion,tie=s.selva??(enAv?0:1),ba=s.base??tie;
  AV.visible=enAv;if(enAv){AV.position.set(...s.avion.p);AV.rotation.set(...(s.avion.r||[0,0,0]));AV.updateMatrixWorld(true);}G.puertas(s.compuertas??1);for(const [h,k] of G.helices)h.rotation.z=(s.t||0)*26*k+k;
  const par=(o,m)=>{const p=enAv&&!m?AV:scene;if(o.parent!==p)p.add(o);};
  const b=s.bomba;G.bomba.visible=!!b;if(b){par(G.bomba,b.mundo);G.bomba.position.set(...b.p);G.bomba.rotation.set(...(b.r||[0,0,0]));par(G.cables,b.mundo);G.cuelga(1,b.cuelga);}else G.cuelga(0);
  if(s.cab){const B=G.bomba,p0=B.position.clone(),r0=B.rotation.clone();B.position.set(...s.cab.p);B.rotation.set(...s.cab.r);par(G.cables,0);G.cuelga(1,s.cab.y);B.position.copy(p0);B.rotation.copy(r0);}   // A2: los cables que se quedan al soltar la bomba. estado.cab = {p,r,y}, en medidas del avión
  G.cajas(s.cajas);if(enAv)scene.children.filter(o=>o.name==='caja'&&o.visible).forEach(o=>AV.add(o));G.botellas(s.botellas,c);G.gotas(s.gotas);G.faroles3(s.faroles3);
  GR.visible=!!s.botella;if(s.botella){GR.position.set(...s.botella.p);GR.rotation.set(...(s.botella.r||[0,0,0]));GR.scale.setScalar(s.botella.s||1);GR.pon(s.botella.liq);}
  G.osc.value=s.selvaO||0;G.selva.visible=!!tie;G.base.visible=!!ba;const lejos=c.y>40;scene.traverse(o=>{if(o.name==='palL')o.visible=!!tie;});G.faroles(s.faroles,x.cam,s.farolesO);G.monton.visible=!!s.tapada;G.hoja.forEach((h,i)=>{h.rotation.y=(i?1:-1)*(s.puerta||0);});if(G.marcoP)G.marcoP.visible=(s.puerta||0)<1.2;if(G.somB)G.somB(s.somB);
  MARB(s);   // barco111.js: barcos, bote, flota, fxB, espuma, marA
  G.lampC.position.set(...(s.lampC||[0,0,0]));   // lampC [dx,dy,dz]: aparta la lámpara de la cabina
  const an=s.antorchas??1;for(const [f,a,i] of G.fuego){const k=1+.10*Math.sin((s.t||0)*17+i*2);f.visible=a.visible=an>.02;f.scale.set(.52*an*k,.80*an/k,1);f.material.rotation=.06*Math.sin((s.t||0)*9+i);a.material.opacity=.50*an;}
  if(G.hamaca)G.hamaca.position.set(...(s.hamaca||[0,0,0]));   // B: la hamaca se mece (desplazamiento)
  G.nubesP(s.nubesP);G.matas(s.matas);{const q=s.gramo,k=q?q[3]||1:1;G.gramo.scale.setScalar(k);if(q)G.gramo.position.set(q[0]-2.3*k,q[1]-.56*k,q[2]-1.52*k);else G.gramo.position.set(0,0,0);}G.boom(s.boom);G.marU.uD.value.copy(s.luna?V(s.luna[0],s.luna[1],s.luna[2]):V(0,.3,-1));G.marU.uT.value=s.t||0;G.marU.uN.value=s.marI??1;if(scene.fog)G.marU.uF.value.copy(scene.fog.color);};
 G.luces=(s)=>{const L=[];if(s.avion)G.lamparas.forEach((p,i)=>{av.set(...p);if(i===2&&s.lampC)av.add({x:s.lampC[0],y:s.lampC[1],z:s.lampC[2]});av.applyMatrix4(AV.matrixWorld);L.push({p:av.toArray(),c:'#ffbe82',i:(i<3?6.5:4)*(s.lamp??1),d:11});});
  if(s.avion&&s.azul!==0)for(const [p,i,d] of [[[0,.7,-6.3],9,6],[[0,-2.0,.4],7,5]])L.push({p:av.set(...p).applyMatrix4(AV.matrixWorld).toArray(),c:'#5c9cff',i:i*(s.azul??1),d});
  if(s.avion&&s.lampF)L.push({p:V(...s.lampF).applyMatrix4(AV.matrixWorld).toArray(),c:'#ffae55',i:s.lampFi??14,d:10});
  if(G.base.visible){const an=s.antorchas??1,f=1+.06*Math.sin((s.t||0)*13);for(const [x,z,h] of G.antor)L.push({p:[x,h+.45,z+.25],c:'#ffa050',i:6.5*an*f,d:9});L.push({p:[0,2.45,-5.2],c:'#ffc46a',i:5*(s.lampP??1),d:6});}
  for(const q of s.faroles3||[])L.push({p:[q.p[0],q.p[1]+.2,q.p[2]+.1],c:'#ffae50',i:6,d:6});if(s.boom){const [x,y,z]=s.boom.p;L.push({p:[x,y+1.8,z+1.6],c:'#ff9a3a',i:90*(s.boom.luz??1),d:30});}for(const q of s.focos||[])L.push({p:q[0],c:q[1],i:q[2],d:q[3]||10});return L;};
 EXTRA111B.tres({E,Y,U,std,txt});return G;}
