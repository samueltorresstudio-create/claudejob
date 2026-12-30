// escenario91.js — BARBERÍA EN RUINAS pegada a la trinchera + campo + molino del francotirador (todo hecho aquí, sin Blender).
// Ejes: el sillón en (0,0,0); el enemigo hacia -z; la calle hacia +z. Se inserta dentro de scene91.js (usa THREE, MAT, GRAD, inkM, inkThin, boxUV, tex...).
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
import {mergeGeometries,mergeVertices} from 'three/addons/utils/BufferGeometryUtils.js';
import {construirB} from './escenario91b.js';
export function construir({THREE,scene,MAT,GRAD,inkM,inkThin,boxUV,terT,tex,blot,grain,nz,nz2,ss,rnd}){
 const V=(x,y,z)=>new THREE.Vector3(x,y,z);
 const G={};
 // colores propios (naturales y apagados)
 Object.assign(MAT,{
  baldA:{color:0xd9cdb2},baldB:{color:0x6d5a4c},yeso:{map:MAT.wall.map,color:0xd8d2bc},papel:{color:0x9fb0a0},papel2:{color:0x8a9c8e},ladr:{map:tex(256,256,(g,w,h)=>{g.fillStyle='#c9b8a0';g.fillRect(0,0,w,h);for(let y=0;y<8;y++)for(let x=-1;x<4;x++){g.fillStyle=['#a5583c','#b4664a','#97503a','#ad6040'][(x*3+y*5+8)%4];g.fillRect(x*64+(y%2)*32+2,y*32+2,60,28);}},1.1)},
  madera:{map:MAT.post.map,color:0xf0dcc0},maderaO:{color:0x5c3b26},cuero:{color:0x9a3528},cueroO:{color:0x74261d},cromo:{color:0xc9ced2},cromoO:{color:0x8c9298},blanco:{color:0xe9e4d8},rojo:{color:0xb03a2c},azul:{color:0x35588c},
  frA:{color:0x7fae98,transparent:true,opacity:.92},frB:{color:0xc98a3a},frC:{color:0x7d9cb8},frD:{color:0xb4614e},toalla:{color:0xe6e0d2},toalla2:{color:0xb9c6cc},espejoF:{color:0xb58b42},vidrio:{color:0xb9cfd6,emissive:0x5a7078,emissiveIntensity:.35},
  muroM:{color:0xe3d8c0},tejaM:{color:0xa85a3c},aspa:{color:0x7a5a3c},tela:{color:0xd9ccb0},quem:{color:0x453930},escom:{color:0xb3a48c},cobre:{color:0xb87b4a},cuerdaN:{color:0xd9bc82},papelC:{color:0xe8dcbc},colina:{color:0x8f9560},colina2:{color:0xa9a673},esp:{color:0xf6f4ee}});
 function OBJ(name,ink=1,o={}){const by={};const put=(g,m)=>{g=g.index?g.toNonIndexed():g;for(const k of Object.keys(g.attributes))if(k!=='position'&&k!=='normal')g.deleteAttribute(k);(by[m]=by[m]||[]).push(g);};
  const M=(c,r=[0,0,0])=>new THREE.Matrix4().compose(V(...c),new THREE.Quaternion().setFromEuler(new THREE.Euler(...r)),V(1,1,1));
  const A={
   box(c,s,m,r,bev=.02){const b=Math.min(bev,Math.min(...s)*.35);put(new RoundedBoxGeometry(s[0],s[1],s[2],2,b).applyMatrix4(M(c,r)),m);return A;},
   cyl(a,b,r,m,r1=r,seg=14){const p=V(...a),q=V(...b),d=q.clone().sub(p),L=d.length();const g=new THREE.CylinderGeometry(r1,r,L,seg);g.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(V(0,1,0),d.normalize()));const c=p.add(q).multiplyScalar(.5);g.translate(c.x,c.y,c.z);put(g,m);return A;},
   ell(c,s,m,r=[0,0,0],n=12){const g=new THREE.SphereGeometry(1,n,Math.round(n*.7));g.scale(...s);put(g.applyMatrix4(M(c,r)),m);return A;},
   rock(c,s,m,r=[0,0,0]){const g=new THREE.DodecahedronGeometry(1,0);g.scale(...s);put(g.applyMatrix4(M(c,r)),m);return A;},
   tor(c,R,t,m,r=[0,0,0]){put(new THREE.TorusGeometry(R,t,8,24).applyMatrix4(M(c,r)),m);return A;},
   saco(c,ry=0,m='sandbag',k=1){const g=new THREE.SphereGeometry(1,14,10);const p=g.attributes.position;for(let i=0;i<p.count;i++){const f=v=>Math.sign(v)*Math.pow(Math.abs(v),.55);p.setXYZ(i,f(p.getX(i))*.3*k,f(p.getY(i))*.105*k,f(p.getZ(i))*.17*k);}g.computeVertexNormals();put(g.applyMatrix4(M(c,[(rnd()-.5)*.12,ry+(rnd()-.5)*.2,(rnd()-.5)*.1])),m);return A;},
   fin(parent=scene,pos){const gr=new THREE.Group();gr.name=name;for(const m in by){const g=mergeGeometries(by[m]);const d=MAT[m]||{color:0xff00ff};if(d.map)boxUV(g,(d.map.userData.rep)||1);
     const mt=new THREE.MeshToonMaterial(Object.assign({color:0xffffff,gradientMap:GRAD},d));const me=new THREE.Mesh(g,mt);me.name=name;me.castShadow=o.sh!==0;me.receiveShadow=true;gr.add(me);
     if(ink){let k=g.clone();['normal','uv'].forEach(a=>k.attributes[a]&&k.deleteAttribute(a));k=mergeVertices(k,1e-3);k.computeVertexNormals();const h=new THREE.Mesh(k,ink===2?inkThin:inkM);h.name=name+'_t';h.castShadow=h.receiveShadow=false;gr.add(h);}}
    if(pos)gr.position.set(...pos);parent.add(gr);G[name]=gr;return gr;}};return A;}
 // ---- alturas ----
 const hf=(x,z)=>{if(z>-2.15)return 0;const e=ss(-2.15,-3.1,z);let y=.62*e+e*.13*nz(x,z)+6.0*Math.exp(-((z+47)**2)/(2*8.5**2)-(x/34)**2)+3.2*Math.exp(-((z+80)**2)/300)*(1+.4*Math.sin(x*.07));
  for(const [cx,cz,r] of CRAT){const d=Math.hypot(x-cx,z-cz)/r;if(d<1.5)y+=d<1?-.5*r*.3*(1-d*d):.12*r*.3*(1-Math.abs(d-1.2)/.3);}return y;};
 const CRAT=[[-4.5,-8,1.8],[3.6,-11,2.2],[-1.5,-16,1.7],[7.5,-7,1.6],[-9,-13,2.4],[10,-17,2.6],[-6,-23,2.2],[4,-25,1.9],[14,-26,2.4],[-15,-24,2.6]];
 // ---- terreno ----
 {const g=new THREE.PlaneGeometry(240,150,240,190);g.rotateX(-Math.PI/2);g.translate(0,0,-77.1);const p=g.attributes.position,c=new Float32Array(p.count*3),col=new THREE.Color();
  const CG=new THREE.Color('#9c9a58'),CD=new THREE.Color('#9c8258'),CM=new THREE.Color('#6f5a42'),CS=new THREE.Color('#b8a878');
  for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i);p.setY(i,hf(x,z));let d=ss(-.6,.8,nz2(x,z)),mud=0;for(const [cx,cz,r] of CRAT)mud=Math.max(mud,1-ss(r*.5,r*1.3,Math.hypot(x-cx,z-cz)));
   col.copy(CG).lerp(CD,Math.max(d*.85,z>-9?.8:0)).lerp(CM,mud*.8).lerp(CS,ss(-30,-46,z)*.35);c.set([col.r,col.g,col.b],i*3);}
  g.setAttribute('color',new THREE.BufferAttribute(c,3));g.computeVertexNormals();boxUV(g,.2);const m=new THREE.Mesh(g,new THREE.MeshToonMaterial({map:terT,vertexColors:true,gradientMap:GRAD}));m.receiveShadow=true;m.name='campo';scene.add(m);}
 // ---- suelo: baldosas de la barbería y calle de tierra/adoquín ----
 {const o=OBJ('suelo',0);for(let i=-9;i<9;i++)for(let j=-5;j<11;j++){const x=i*.42+.21,z=j*.42+.02;if(rnd()<.05)continue;const roto=rnd()<.12;o.box([x,-.03+(roto?-.015:0),z],[.405,.06,.405],(i+j)&1?'baldA':'baldB',[roto?(rnd()-.5)*.08:0,roto?(rnd()-.5)*.3:0,0],.012);}o.fin();
  const c=OBJ('calle',0);c.box([0,-.16,20],[90,.2,46],'dirt');c.fin();
  const q=OBJ('adoquin',2,{sh:0});for(let i=0;i<260;i++){const x=-13+rnd()*26,z=5.3+rnd()*7;q.box([x,-.055,z],[.26+rnd()*.1,.06,.2+rnd()*.06],rnd()<.5?'escom':'stone',[0,rnd()*.4,0],.025);}q.fin();}
 // ---- pared al frente (rota): zócalo de ladrillo + sacos (el parapeto). Altura 1,30: por encima asoman la nuca y el fusil ----
 {const o=OBJ('parapeto');for(let x=-11;x<11;x+=.5){const hh=(x>-4&&x<4)?.62:.78+.3*Math.sin(x*1.9);o.box([x+.25,hh/2-.02,-2.05],[.5,hh,.34],'ladr',[0,0,0],.015);}
  for(let f=0;f<5;f++)for(let x=-11;x<11;x+=.56){const lat=Math.abs(x)>4.2;const y=.72+f*.185;if(lat&&f>3&&rnd()<.5)continue;if(!lat&&f>2&&Math.abs(x)<.55)continue;if(f===4&&rnd()<.35)continue;o.saco([x+(f%2)*.28+.1,y,-2.06+(f%2)*.03],0,(f+Math.round(x*2))%3?'sandbag':'sandbag2');}
  for(let x=-10;x<10;x+=1.1)o.saco([x+rnd()*.4,.12,-1.72],.2,'sandbag2');o.fin();}
 // ---- paredes laterales de la barbería, rotas en escalera, con zócalo de madera, papel pintado y molduras ----
 const lado=(sx,name)=>{const o=OBJ(name);const X=sx*3.75;for(let i=0;i<13;i++){const z=-1.85+i*.5,h=[1.5,1.9,2.5,2.75,3.1,3.3,3.0,3.35,3.4,3.1,2.6,2.9,3.2][(i+(sx>0?3:0))%13];
   o.box([X+sx*.12,h/2,z],[.24,h,.5],'ladr',[0,0,0],.01);o.box([X-sx*.02,1.05+(h-1.1)/2,z],[.05,Math.max(.1,h-1.1-rnd()*.15),.5],i%2?'papel':'papel2',[0,0,0],.004);
   o.box([X-sx*.05,.5,z],[.07,1.0,.47],'madera',[0,0,0],.02);o.box([X-sx*.075,.5,z],[.05,.62,.3],'maderaO',[0,0,0],.015);}
   o.box([X-sx*.07,1.04,1.2],[.12,.09,6.4],'maderaO');o.box([X-sx*.07,.06,1.2],[.1,.13,6.4],'maderaO');
   for(let i=0;i<9;i++)o.rock([X-sx*(.25+rnd()*.35),.08,-1.6+rnd()*6],[.09+rnd()*.1,.07+rnd()*.08,.1+rnd()*.08],'ladr',[rnd()*3,rnd()*3,0]);o.fin();};lado(-1,'paredI');lado(1,'paredD');
 // estantes con frascos, brochas, peines y toallas
 const frasco=(o,x,y,z,k=0)=>{const c=['frA','frB','frC','frD','blanco'][k%5],h=.14+(k%3)*.05;if(k%2){o.cyl([x,y,z],[x,y+h,z],.042,c,.036);o.cyl([x,y+h,z],[x,y+h+.05,z],.014,c);o.ell([x,y+h+.07,z],[.022,.026,.022],'cromo');}else{o.box([x,y+h/2,z],[.085,h,.06],c,[0,rnd(),0],.018);o.cyl([x,y+h,z],[x,y+h+.045,z],.016,'maderaO');}o.box([x,y+h*.45,z+.036],[.055,h*.4,.01],'papelC',[0,0,0],.002);};
 {const o=OBJ('estantes');for(const sx of [-1,1])for(const [y,z0,z1] of [[1.35,-.9,1.5],[1.8,-.6,1.5]]){const X=sx*3.58;o.box([X,y,(z0+z1)/2],[.26,.05,z1-z0],'maderaO');for(let z=z0+.12,k=0;z<z1-.1;z+=.17+rnd()*.05,k++){if(rnd()<.1)continue;const F=(kk)=>{const c=['frA','frB','frC','frD','blanco'][kk%5],h=.15+(kk%3)*.05;o.cyl([X,y+.03,z],[X,y+.03+h,z],.045,c,.036);o.cyl([X,y+.03+h,z],[X,y+.09+h,z],.014,c);o.ell([X,y+.1+h,z],[.024,.028,.024],'cromo');};F(k+(sx>0?2:0));}}
  // tocador con palangana y casco lleno de espuma (a la izquierda del sillón)
  o.box([-1.75,.42,.15],[.9,.84,.5],'madera',[0,.12,0]).box([-1.75,.87,.15],[1.02,.07,.6],'muroM',[0,.12,0]);for(let k=0;k<3;k++)o.box([-1.75,.2+k*.25,.42],[.74,.2,.03],'maderaO',[0,.12,0]).ell([-1.75,.2+k*.25,.46],[.03,.03,.03],'espejoF');
  frasco(o,-2.1,.905,.05,1);frasco(o,-1.98,.905,.2,2);frasco(o,-1.42,.905,.0,3);
  o.ell([-1.72,.97,.2],[.17,.085,.17],'cromoO').ell([-1.72,1.03,.2],[.14,.09,.14],'esp').ell([-1.66,1.1,.22],[.07,.06,.07],'esp');
  // mesa baja derecha con toallas, silla caída, radio y cajones
  o.box([2.05,.36,-.35],[.8,.72,.5],'crate',[0,-.2,0]);for(let k=0;k<4;k++)o.box([2.05,.76+k*.07,-.35],[.46,.065,.34],k%2?'toalla2':'toalla',[0,-.2+k*.06,0],.03);
  o.box([2.55,.2,.9],[.6,.4,.5],'crate',[0,.4,0]);o.cyl([2.5,.4,.95],[2.5,.62,.95],.1,'frA',.08).cyl([2.62,.4,.8],[2.62,.58,.8],.07,'cobre');
  o.fin();}
 // carteles y espejo de pared
 {const o=OBJ('cuadros');o.box([-3.66,2.3,2.4],[.06,1.0,.8],'espejoF',[0,0,0],.03).box([-3.62,2.3,2.4],[.03,.84,.64],'vidrio');o.box([3.66,2.25,2.5],[.05,.95,.75],'maderaO').box([3.62,2.25,2.5],[.03,.85,.65],'papelC');
  o.box([3.64,1.5,3.6],[.06,.08,1.2],'maderaO');for(let k=0;k<4;k++)o.cyl([3.6,1.5,3.15+k*.3],[3.48,1.54,3.15+k*.3],.016,'espejoF');o.box([3.45,1.2,3.45],[.1,.6,.3],'canvas',[0,.1,.08],.05);o.fin();}
 // POSTE DE BARBERO (rayas): se corta y cae → dos grupos
 {const POS=[.3,0,4.15];const b=OBJ('poste_b');b.cyl([0,0,0],[0,.1,0],.2,'cromoO').cyl([0,.1,0],[0,.55,0],.055,'cromo').ell([0,.62,0],[.15,.1,.15],'espejoF');b.fin(scene,POS);
  const t=OBJ('poste_t');t.ell([0,1.36,0],[.15,.1,.15],'espejoF').ell([0,1.5,0],[.09,.09,.09],'espejoF');const gr=t.fin(scene,[POS[0],.62,POS[2]]);gr.children.forEach(c=>c.position.y=-.62+.0);
  const tx=tex(256,256,(g,w,h)=>{g.fillStyle='#ece6d8';g.fillRect(0,0,w,h);g.lineWidth=34;for(let i=-3;i<6;i++){g.strokeStyle=i%2?'#b03a2c':'#35588c';g.beginPath();g.moveTo(-10,i*64+138);g.lineTo(w+10,i*64-10);g.stroke();}});
  const c=new THREE.Mesh(new THREE.CylinderGeometry(.115,.115,.68,20),new THREE.MeshToonMaterial({map:tx,gradientMap:GRAD}));c.position.y=.36;c.name='poste_t';c.castShadow=true;gr.add(c);const ck=new THREE.Mesh(c.geometry,inkM);ck.position.copy(c.position);gr.add(ck);}
 // SILLÓN DE BARBERO: base fija + parte que gira
 {const b=OBJ('sillon_base');b.cyl([0,0,0],[0,.06,0],.36,'cromoO',.33,24).cyl([0,.06,0],[0,.42,0],.085,'cromo',.075).cyl([0,.42,0],[0,.5,0],.17,'cromoO').cyl([.12,.22,0],[.42,.36,.05],.018,'cromo').ell([.44,.37,.05],[.035,.035,.035],'cueroO');b.fin();
  const s=OBJ('sillon');s.box([0,.62,0],[.62,.16,.58],'cuero',[0,0,0],.06).box([0,.53,0],[.56,.06,.5],'cromoO');s.box([0,.95,-.29],[.54,.42,.11],'cuero',[-.08,0,0],.05).box([0,.95,-.35],[.46,.36,.04],'cueroO',[-.08,0,0],.02);
  for(const k of [-1,1])s.box([k*.37,.86,0],[.1,.07,.46],'cueroO',[0,0,0],.03).cyl([k*.37,.6,.16],[k*.37,.84,.16],.022,'cromo').cyl([k*.37,.6,-.16],[k*.37,.84,-.16],.022,'cromo').cyl([k*.2,.5,.26],[k*.2,.2,.5],.02,'cromo');
  s.box([0,.2,.52],[.5,.045,.24],'cromo',[.15,0,0],.015);for(let k=0;k<4;k++)s.ell([-.2+k*.133,.95,-.232],[.017,.017,.01],'cueroO');s.fin();}
 // FUSIL atado a la espalda (gira con el sillón). Origen en el sillón; cañón hacia -z, un poco hacia arriba
 {const f=OBJ('fusilE');const y=1.38,a=Math.atan((hf(0,-46)+4.35-1.38)/42.7);G.ang=a;const up=z=>y+(-z-.2)*Math.tan(a);const L=(z0,z1,r,m,r1)=>f.cyl([.1,up(z0),z0],[.1,up(z1),z1],r,m,r1);
  f.box([.1,up(-.02),-.02],[.055,.13,.34],'riflew',[a,0,0],.02);L(-.12,-.86,.034,'riflew',.027);L(-.3,-1.28,.0165,'rifle');L(-.34,-.62,.03,'rifle');f.cyl([.1,up(-.34)+.075,-.3],[.1,up(-.62)+.075,-.62],.026,'steel').cyl([.1,up(-.4)+.03,-.4],[.1,up(-.4)+.07,-.4],.012,'steel').cyl([.1,up(-.55)+.03,-.55],[.1,up(-.55)+.07,-.55],.012,'steel');
  f.cyl([.1,up(-.4),-.4],[.19,up(-.4)+.03,-.4],.012,'steel').ell([.2,up(-.4)+.03,-.4],[.02,.02,.02],'steel');f.tor([.1,up(-.3)-.055,-.3],.035,.007,'rifle',[0,Math.PI/2,0]);L(-1.22,-1.25,.024,'rifle');
  for(const z of [-.72,-.84])L(z,z-.02,.036,'steel');f.fin();
  // gatillo aparte (gira al tirar) con la cuerda anudada: solo se enseña en el primer plano del «clic»
  const g=OBJ('gatillo',2);g.tor([0,-.034,.002],.062,.0065,'rifle',[0,Math.PI/2,0]);g.fin(scene,[.1,up(-.3)-.022,-.3]);}   // guardamonte grande, solo en el primer plano; el gatillo y el nudo se dibujan en fx91 (gatillo2)
 // ESPEJO en su pie, delante del soldado (a su derecha en pantalla)
 {const o=OBJ('espejo');o.cyl([0,0,0],[0,.05,0],.2,'cromoO').cyl([0,.05,0],[0,1.42,0],.022,'cromo');const e=OBJ('espejo_m');void e;
  o.tor([0,1.8,0],.34,.038,'espejoF').cyl([0,1.8,.0],[0,1.8,.02],.335,'maderaO',.335,28);const g=o.fin(scene,[-.85,0,1.25]);g.rotation.y=Math.atan2(.35,-2.0);}
 // alambrada, estacas, árboles quemados, ruedas, cascos, cráteres con barro
 {const o=OBJ('campo_det',2);for(let r=0;r<3;r++){const z=-5.6-r*5.5;for(let x=-14;x<14;x+=2.1){const X=x+rnd()*.5,Z=z+(rnd()-.5)*.8,h=hf(X,Z);if(Math.abs(X)<.8)continue;o.cyl([X,h-.1,Z],[X+(rnd()-.5)*.25,h+.95,Z],.045,'stake',.035,7);if(x<11.5&&!(X<.8&&X+2.1>-.8))for(const y of [.35,.65,.9]){const X2=x+2.3,Z2=z,h2=hf(X2,Z2);o.cyl([X,h+y,Z],[X2,h2+y-.06,Z2],.011,'barb',.011,4);}}}
  for(let i=0;i<70;i++){const x=(rnd()-.5)*46,z=-4-rnd()*36;if(Math.abs(x)<1)continue;o.rock([x,hf(x,z)+.03,z],[.1+rnd()*.2,.07+rnd()*.12,.1+rnd()*.2],rnd()<.5?'stone':'mudwall',[rnd()*3,rnd()*3,0]);}
  o.fin();
  const t=OBJ('arboles');for(const [x,z,s] of [[-5.2,-19,1.1],[6.2,-15,.9],[-11,-29,1.3],[11.5,-31,1.2],[-8,-10.5,.8],[16,-22,1.2],[-18,-20,1.2],[7.5,-36,1.0],[-6.5,-37,1.0]]){const y=hf(x,z);t.cyl([x,y-.2,z],[x+.25*s,y+2.2*s,z],.17*s,'quem',.1*s,8).cyl([x+.25*s,y+2.2*s,z],[x+.05*s,y+3.6*s,z+.1],.1*s,'quem',.03*s,7);for(let k=0;k<4;k++){const a=k*1.9+x,yy=y+(1.5+k*.45)*s;t.cyl([x+.2*s,yy,z],[x+.2*s+Math.cos(a)*.9*s,yy+.55*s,z+Math.sin(a)*.6*s],.05*s,'quem',.012*s,6);}}t.fin();}
 // MOLINO con balcón y sacos: ahí está el francotirador (0, Y0+3.3, -43.2)
 const MY=hf(0,-46);{const o=OBJ('molino');o.cyl([0,MY-1,-46.4],[0,MY+7.2,-46.4],2.35,'muroM',1.55,18).cyl([0,MY+7.1,-46.4],[0,MY+7.35,-46.4],1.75,'maderaO',1.75,18).cyl([0,MY+7.3,-46.4],[0,MY+9.2,-46.4],1.72,'tejaM',.12,18);
  o.box([0,MY+4.3,-44.55],[1.0,1.7,.3],'dark').box([0,MY+5.22,-44.5],[1.3,.16,.36],'maderaO').box([-.6,MY+4.3,-44.5],[.14,1.8,.36],'maderaO').box([.6,MY+4.3,-44.5],[.14,1.8,.36],'maderaO');
  o.box([0,MY+3.3,-43.8],[3.0,.14,1.7],'madera');for(const x of [-1.2,1.2])o.cyl([x,MY+3.25,-43.1],[x*.9,MY+2.0,-44.6],.07,'maderaO');for(let f=0;f<3;f++)for(let x=-1.4;x<1.4;x+=.5)if(!(f===2&&Math.abs(x)<.35))o.saco([x+(f%2)*.2,MY+3.48+f*.19,-43.1],0,f%2?'sandbag':'sandbag2',.95);
  for(const [x,y] of [[-1.35,1.6],[1.4,2.4],[-1.1,6.2],[1.0,.9]])o.box([x,MY+y,-44.6+Math.abs(x)*.12],[.55,.4,.16],'ladr',[0,x*.5,0]);
  o.box([0,MY+.9,-44.05],[1.0,1.9,.25],'door');for(let i=0;i<16;i++)o.rock([(rnd()-.5)*7,hf(0,-43)+.05,-43.5+rnd()*2],[.2+rnd()*.25,.15+rnd()*.15,.2+rnd()*.2],'ladr',[rnd()*3,rnd()*3,0]);
  o.cyl([0,MY+7.0,-45],[0,MY+7.0,-42.6],.16,'maderaO');o.fin();
  const a=OBJ('aspas');a.cyl([0,0,-.2],[0,0,.25],.3,'maderaO');for(let k=0;k<4;k++){const an=k*Math.PI/2+Math.PI/4,c=Math.cos(an),s=Math.sin(an),n=[-s,c];a.cyl([0,0,0],[c*4.3,s*4.3,0],.09,'aspa',.05,8);const lim=k===2?2.4:4.2;for(let r=1.0;r<lim;r+=.42)a.cyl([c*r,s*r,0],[c*r+n[0]*.95,s*r+n[1]*.95,0],.03,'aspa',.03,6);a.cyl([c*1+n[0]*.95,s*1+n[1]*.95,0],[c*lim+n[0]*.95,s*lim+n[1]*.95,0],.03,'aspa',.03,6);
   if(k!==2)a.box([c*(1+lim)/2+n[0]*.5,s*(1+lim)/2+n[1]*.5,-.04],[lim-1.15,.78,.025],'tela',[0,0,an],.008);}a.fin(scene,[0,MY+7.0,-42.5]);}
 // colinas lejanas, casas del pueblo, iglesia
 {const c=OBJ('colinas',0,{sh:0});for(const [x,z,r,h] of [[-70,-120,46,16],[-10,-140,60,20],[60,-125,48,17],[110,-90,40,13],[-120,-90,44,13]])c.ell([x,-1,z],[r,h,r*.6],x%20?'colina':'colina2',[0,0,0],26);c.fin();
  const casa=(o,x,z,w,h,d,ry,roto)=>{const C=Math.cos(ry),S=Math.sin(ry),P=(u,v)=>[x+u*C+v*S,z-u*S+v*C];const B=(u,y,v,s,m)=>{const [X,Z]=P(u,v);o.box([X,y,Z],s,m,[0,ry,0],.02);};
   B(0,h/2,0,[w,h,d],'yeso');B(0,.35,0,[w+.1,.7,d+.1],'stone');B(0,h+.05,0,[w+.3,.18,d+.3],'maderaO');
   for(let u=-w/2+.9;u<w/2-.4;u+=1.5)for(const y of h>4?[1.7,3.9]:[1.7])for(const v of [d/2,-d/2]){B(u,y,v,[.8,1.15,.1],'dark');B(u,y-.66,v,[1.0,.12,.24],'stone');B(u-.5,y,v,[.14,1.2,.14],'maderaO');B(u+.5,y,v,[.14,1.2,.14],'maderaO');B(u,y,v,[.05,1.1,.14],'maderaO');}
   const n=roto?4:7;for(let k=0;k<n;k++){const u=-w/2+(k+.5)*w/7;for(const sd of [-1,1]){const [X,Z]=P(u,sd*d*.26);o.box([X,h+.6,Z],[w/7+.02,.12,d*.66],'tejaM',[sd*.72*C,ry,sd*.72*S*-1],.02);}}
   for(let k=0;k<8;k++){const [X,Z]=P((rnd()-.5)*w*1.1,d/2+rnd()*.8);o.rock([X,.1,Z],[.18+rnd()*.2,.12+rnd()*.12,.18+rnd()*.2],rnd()<.5?'ladr':'escom',[rnd()*3,rnd()*3,0]);}};
  const o=OBJ('pueblo');casa(o,-9.2,2.2,6,3.6,4.5,0,1);casa(o,9.4,2.6,6.4,4.9,4.6,0,0);casa(o,-10,14.5,7,5.2,4.5,0,0);casa(o,-1.6,15.2,6.5,3.8,4.5,0,1);casa(o,7.5,14.6,7.5,5.4,4.5,0,1);casa(o,18,9,6,4,5,.2,0);casa(o,-19,8,6,4.6,5,-.2,1);
  o.box([2.2,5,23],[3.2,10,3.2],'yeso').box([2.2,10.2,23],[3.6,.3,3.6],'stone').cyl([2.2,10.3,23],[2.2,14.5,23],2.1,'tejaM',.05,4).box([2.2,8.2,21.35],[1.1,1.6,.1],'dark');o.fin();
  // fachada de la barbería (hacia la calle): marco, escaparate roto y rótulo
  const f=OBJ('fachada');f.box([-2.6,1.6,4.75],[2.3,3.2,.25],'yeso').box([2.9,1.5,4.75],[1.7,3.0,.25],'yeso').box([-1.35,1.35,4.75],[.16,2.7,.3],'madera').box([-.2,1.35,4.75],[.16,2.7,.3],'madera').box([2.05,1.35,4.75],[.16,2.7,.3],'madera').box([.9,.35,4.75],[2.1,.7,.26],'madera').box([.4,2.78,4.75],[3.6,.2,.34],'maderaO');f.fin();
  const l=OBJ('vigas');l.cyl([-3.7,3.1,3.6],[3.7,3.3,3.5],.09,'maderaO').cyl([-3.7,3.2,2.3],[.6,2.95,2.35],.08,'maderaO',.07);l.fin();}
 construirB({OBJ,THREE,scene,G,MAT,GRAD,tex,inkM});
 G.hf=hf;G.MY=MY;return G;}
