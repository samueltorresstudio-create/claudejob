// escenario92.js — CASTILLO SITIADO (adarve, torres, foso, campamento enemigo) + PATIO DE CASA del «Verás». Sin Blender.
// Ejes: el adarve (por donde se anda) a y=0, a lo largo de x; el enemigo hacia -z; el patio de armas del castillo hacia +z.
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
import {mergeGeometries,mergeVertices} from 'three/addons/utils/BufferGeometryUtils.js';
export function construir({THREE,scene,MAT,GRAD,inkM,inkThin,boxUV,terT,tex,blot,grain,nz,nz2,ss,rnd}){
 const V=(x,y,z)=>new THREE.Vector3(x,y,z);const G={};
 const sillar=(base,cols,junta,rep,fw=64,fh=36)=>({map:tex(512,504,(g,w,h)=>{g.fillStyle=junta;g.fillRect(0,0,w,h);const nf=Math.round(h/fh);for(let y=0;y<nf;y++){let x=-(y%2)*fw*.5-((y*37)%23);while(x<w){const L=fw*(.75+((x*13+y*71)&63)/63*.6);const X=Math.max(0,x);g.fillStyle=cols[Math.abs(Math.floor(x*7+y*13))%cols.length];g.beginPath();g.roundRect(x+2,y*fh+2,L-4,fh-4,5);g.fill();g.globalAlpha=.35;g.fillStyle='#fff6dc';g.fillRect(x+5,y*fh+4,L-12,3);g.globalAlpha=.2;g.fillStyle='#3a2c1c';g.fillRect(x+5,y*fh+fh-7,L-12,3);g.globalAlpha=1;x+=L;}}blot(g,w,h,26,[base,'#8d8468','#cdbf9e'],8,34,.18);},rep)});
 Object.assign(MAT,{
  silla:sillar('#b7a98a',['#b9ab8c','#ad9f80','#c4b798','#b2a383','#a89a7c'],'#7d6f56',.36),silla2:sillar('#a89a7e',['#a7997c','#9c8e72','#b1a386'],'#6f624c',.36),
  losa:{map:tex(512,512,(g,w,h)=>{g.fillStyle='#8a7c62';g.fillRect(0,0,w,h);for(let y=0;y<4;y++)for(let x=-1;x<4;x++){const X=x*150+(y%2)*70,W=142+((x*31+y*17)&7);g.fillStyle=['#c3b595','#b8a988','#ccbfa0','#b0a181'][(x*3+y*5+9)%4];g.beginPath();g.roundRect(X+3,y*128+3,W,121,9);g.fill();}blot(g,w,h,40,['#a99a7a','#d6cab0','#8f9468'],6,30,.25);for(let i=0;i<14;i++){g.strokeStyle='#8a7c62';g.lineWidth=2.5;g.globalAlpha=.6;const x=rnd()*w,y=rnd()*h;g.beginPath();g.moveTo(x,y);g.lineTo(x+rnd()*40-20,y+rnd()*40);g.lineTo(x+rnd()*60-30,y+30+rnd()*40);g.stroke();}g.globalAlpha=1;},.42)},
  coping:{color:0xcfc2a4},hiedra:{color:0x6f8f3e},hiedra2:{color:0x567532},palo:{map:MAT.post.map,color:0xe8d2b0},paloO:{color:0x6b4a2e},teja:{color:0xb0573a},teja2:{color:0x9a4a32},yeso2:{color:0xe4d8bc},viga:{color:0x6a4a30},ventana:{color:0x2c2420},ventL:{color:0xf0c878},
  agua:{color:0x5f94a8},tiendaA:{color:0xb8483c},tiendaB:{color:0xe6dcc0},tiendaC:{color:0x6e4a78},tiendaD:{color:0xcfa14a},banR:{color:0xb02e2a,side:THREE.DoubleSide},banP:{color:0x5a3468,side:THREE.DoubleSide},hierro:{color:0x55585c},acero:{color:0xb4babd},paja:{color:0xd8b862},
  mimbre:{map:MAT.wicker.map,color:0xf4e4c8},telaB:{color:0xf0eada},telaZ:{color:0x7f9fb8},copaA:{color:0x7f9a48},copaB:{color:0x93a954},copaC:{color:0x64813a},tronco:{color:0x6e5036},cespA:{color:0x86b04c},cespB:{color:0x78a244},pared:{color:0xf2ead8},paredB:{color:0xd9cbb0},ladri:{map:tex(256,256,(g,w,h)=>{g.fillStyle='#d2c2a8';g.fillRect(0,0,w,h);for(let y=0;y<8;y++)for(let x=-1;x<4;x++){g.fillStyle=['#b8674a','#c4755a','#aa5c42','#be6e50'][(x*3+y*5+8)%4];g.fillRect(x*64+(y%2)*32+2,y*32+2,60,28);}},.9)},
  crate2:{map:MAT.plank.map,color:0xf0dcb8},cuerdaL:{color:0xd9bc82},quemado:{color:0x3a2a22},brasa:{color:0xf08030,emissive:0xe05010,emissiveIntensity:.7},
  maceta:{color:0xc4704a},flor1:{color:0xe0584e},flor2:{color:0xf0c040},flor3:{color:0xe88ab0},azulC:{color:0x4f7fae},puertaC:{color:0x5f8a86},vidrioC:{color:0x9cc4d4},plastA:{color:0x3f8fc0},plastR:{color:0xd8524a}});
 function OBJ(name,ink=1,o={}){const by={};const put=(g,m)=>{g=g.index?g.toNonIndexed():g;for(const k of Object.keys(g.attributes))if(k!=='position'&&k!=='normal')g.deleteAttribute(k);(by[m]=by[m]||[]).push(g);};
  const M=(c,r=[0,0,0])=>new THREE.Matrix4().compose(V(...c),new THREE.Quaternion().setFromEuler(new THREE.Euler(...r)),V(1,1,1));
  const A={put,
   box(c,s,m,r,bev=.02){const b=Math.min(bev,Math.min(...s)*.35);put(new RoundedBoxGeometry(s[0],s[1],s[2],2,b).applyMatrix4(M(c,r)),m);return A;},
   cyl(a,b,r,m,r1=r,seg=14){const p=V(...a),q=V(...b),d=q.clone().sub(p),L=d.length();const g=new THREE.CylinderGeometry(r1,r,L,seg);g.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(V(0,1,0),d.normalize()));const c=p.add(q).multiplyScalar(.5);g.translate(c.x,c.y,c.z);put(g,m);return A;},
   ell(c,s,m,r=[0,0,0],n=12){const g=new THREE.SphereGeometry(1,n,Math.round(n*.7));g.scale(...s);put(g.applyMatrix4(M(c,r)),m);return A;},
   rock(c,s,m,r=[0,0,0]){const g=new THREE.DodecahedronGeometry(1,0);g.scale(...s);put(g.applyMatrix4(M(c,r)),m);return A;},
   tor(c,R,t,m,r=[0,0,0]){put(new THREE.TorusGeometry(R,t,8,24).applyMatrix4(M(c,r)),m);return A;},
   cono(c,r,h,m,seg=12){const g=new THREE.ConeGeometry(r,h,seg);g.translate(c[0],c[1]+h/2,c[2]);put(g,m);return A;},
   fin(parent=scene,pos){const gr=new THREE.Group();gr.name=name;for(const m in by){const g=mergeGeometries(by[m]);const d=MAT[m]||{color:0xff00ff};if(d.map)boxUV(g,(d.map.userData.rep)||1);
     const mt=new THREE.MeshToonMaterial(Object.assign({color:0xffffff,gradientMap:GRAD},d));const me=new THREE.Mesh(g,mt);me.name=name;me.castShadow=o.sh!==0;me.receiveShadow=true;gr.add(me);
     if(ink){let k=g.clone();['normal','uv'].forEach(a=>k.attributes[a]&&k.deleteAttribute(a));k=mergeVertices(k,1e-3);k.computeVertexNormals();const h=new THREE.Mesh(k,ink===2?inkThin:inkM);h.name=name+'_t';h.castShadow=h.receiveShadow=false;gr.add(h);}}
    if(pos)gr.position.set(...pos);parent.add(gr);G[name]=gr;return gr;}};return A;}
 // ================= ALTURAS DEL CAMPO =================
 const hf=(x,z)=>{let y=-6.6+7.0*ss(-9,-62,z)+.16*nz(x*.5,z*.5);const foso=ss(-3.0,-4.2,z)*(1-ss(-8.6,-10.4,z));y-=1.5*foso;
  y+=ss(-74,-120,z)*(7+6*Math.sin(x*.035+1.2)+3.5*Math.sin(x*.081-.6));y+=ss(34,80,Math.abs(x))*4*ss(-10,-50,z);const cam=Math.exp(-(((x-2.4*Math.sin(z*.07))/2.2)**2));y-=.12*cam*(z<-11?1:0);return y;};
 G.HF=hf;window.HF=hf;
 {const g=new THREE.PlaneGeometry(300,190,220,170);g.rotateX(-Math.PI/2);g.translate(0,0,-96.6);const p=g.attributes.position,c=new Float32Array(p.count*3),col=new THREE.Color();
  const A=new THREE.Color('#a3a65c'),B=new THREE.Color('#b7a868'),C=new THREE.Color('#b59b6c'),D=new THREE.Color('#8d9a52');
  for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i);p.setY(i,hf(x,z));const d=ss(-.6,.9,nz2(x*.6,z*.6));const cam=Math.exp(-(((x-2.4*Math.sin(z*.07))/2.0)**2))*(z<-11?1:0);const pis=ss(-20,-25,z)*(1-ss(-52,-60,z))*(1-ss(26,36,Math.abs(x)));
   col.copy(A).lerp(B,d).lerp(C,Math.max(cam*.95,pis*.6)).lerp(D,ss(-74,-96,z)*.7);if(z>-10.6)col.lerp(C,.6);c.set([col.r,col.g,col.b],i*3);}
  g.setAttribute('color',new THREE.BufferAttribute(c,3));g.computeVertexNormals();boxUV(g,.16);const m=new THREE.Mesh(g,new THREE.MeshToonMaterial({map:terT,vertexColors:true,gradientMap:GRAD}));m.receiveShadow=true;m.name='campo';scene.add(m);
  const w=OBJ('agua',0,{sh:0});w.box([0,-7.35,-6.3],[300,.1,6.2],'agua');w.fin();
  const o=OBJ('orilla',2,{sh:0});for(let i=0;i<120;i++){const x=(rnd()-.5)*60,z=rnd()<.5?-3.3-rnd()*.5:-9.7-rnd()*.8;o.rock([x,hf(x,z)+.05,z],[.18+rnd()*.3,.12+rnd()*.18,.18+rnd()*.25],rnd()<.5?'stone':'coping',[rnd()*3,rnd()*3,0]);}
  for(let i=0;i<90;i++){const x=(rnd()-.5)*60,z=-9.9-rnd()*1.5,h=hf(x,z);for(let k=0;k<4;k++)o.cyl([x+k*.06,h-.05,z],[x+k*.09+(rnd()-.5)*.2,h+.5+rnd()*.5,z+(rnd()-.5)*.2],.018,k%2?'copaA':'copaC',.004,5);}o.fin();}
 // ================= MURALLA =================
 {const o=OBJ('muro');o.box([0,-3.62,.15],[25,7.2,3.4],'silla2',[0,0,0],.04);o.box([0,-6.5,-1.75],[25,1.6,.7],'silla2',[.16,0,0],.05);o.box([0,-.42,-1.62],[25,.2,.2],'coping',[0,0,0],.03);
  for(let x=-10.5;x<11;x+=1.05)o.box([x,-.62,-1.68],[.34,.36,.28],'silla',[0,0,0],.05);o.fin();
  const s=OBJ('suelo',0);s.box([0,-.07,.45],[25,.16,3.4],'losa',[0,0,0],.02);s.fin();
  const p=OBJ('pretil');p.box([0,.33,-1.32],[25,.72,.5],'silla',[0,0,0],.03);p.box([0,.715,-1.32],[25,.07,.6],'coping',[0,0,0],.025);
  for(let i=-6;i<=6;i++){const x=i*2.0;p.box([x,1.06,-1.32],[1.12,.64,.5],'silla',[0,0,0],.04);p.box([x,1.41,-1.32],[1.24,.1,.62],'coping',[0,0,0],.03);p.box([x,1.08,-1.055],[.13,.4,.05],'ventana',[0,0,0],.01);p.box([x,1.08,-1.585],[.13,.4,.05],'ventana',[0,0,0],.01);}p.fin();
  // borde interior del adarve: sin barandilla (tapaba los pies)
  // hiedra y musgo en la cara de fuera
  const h=OBJ('hiedra',2);for(let k=0;k<5;k++){const x0=-8+k*4.1+rnd();for(let i=0;i<60;i++){const u=rnd();h.ell([x0+(rnd()-.5)*(1.7-u*1.1),-5.6+u*4.6,-1.62-rnd()*.08],[.14+rnd()*.1,.1+rnd()*.08,.05],rnd()<.5?'hiedra':'hiedra2',[0,0,rnd()*3],7);}}h.fin();}
 // ================= TORRES =================
 for(const sx of [-1,1]){const o=OBJ(sx<0?'torreI':'torreD');const X=sx*12.6;o.cyl([X,-7.4,.2],[X,3.4,.2],2.9,'silla2',2.75,28);o.cyl([X,3.3,.2],[X,4.0,.2],2.8,'silla',3.15,28);o.cyl([X,4.0,.2],[X,4.2,.2],3.2,'coping',3.2,28);
  for(let k=0;k<12;k++){const a=k/12*6.283;o.box([X+Math.cos(a)*2.9,4.65,.2+Math.sin(a)*2.9],[.5,.95,.85],'silla',[0,-a,0],.04);}
  o.cono([X,4.3,.2],2.5,4.6,'teja',20);o.cyl([X,8.7,.2],[X,10.4,.2],.05,'hierro');for(const [a,y] of [[1.2,1.6],[1.9,-1],[-1.2,1.6],[-1.9,-1.2],[-1.57,2.2]])o.box([X+Math.cos(a)*2.82,y,.2+Math.sin(a)*2.82],[.16,.95,.16],'ventana',[0,-a,0],.02);
  o.box([X-sx*2.75,1.0,.4],[.2,2.0,1.1],'viga',[0,0,0],.05);o.fin();
  const f=OBJ(sx<0?'gallI':'gallD',2);f.cyl([X,10.3,.2],[X,10.3,.2001],.01,'hierro');f.box([X+.62,10.0,.2],[1.2,.55,.03],'azulC',[0,0,.06],.01).box([X+.62,10.0,.2],[1.2,.14,.04],'tiendaD',[0,0,.06],.01);f.fin();}
 // ================= PATIO DE ARMAS (detrás): suelo, casas, torre del homenaje =================
 {const o=OBJ('patioarmas',0);o.box([0,-6.7,30],[90,.3,58],'dirt');o.fin();
  const k=OBJ('homenaje');const T=(x,z,w,d,h,y=-6.6)=>{k.box([x,y+h/2,z],[w,h,d],'silla2',[0,0,0],.06);k.box([x,y+h+.12,z],[w+.5,.3,d+.5],'coping',[0,0,0],.05);for(let i=0;i<Math.round(w/1.3);i++)for(const zz of [z-d/2-.05,z+d/2+.05])k.box([x-w/2+.65+i*1.3,y+h+.65,zz],[.8,.85,.4],'silla',[0,0,0],.04);};
  T(-4.5,19,7,6,16);T(1.4,21,5,5,12.4);k.cono([-4.5,9.9,19],3.4,5.4,'teja',4);for(const [x,y] of [[-6,6.4],[-3,6.4],[-6,3],[-3,3],[-4.5,8.3]]){k.box([x,y,15.95],[.7,1.3,.2],'ventana',[0,0,0],.05);k.box([x,y-.75,15.9],[1.0,.14,.3],'coping');}
  for(const [x,y] of [[.6,4.2],[2.3,4.2],[1.4,2]])k.box([x,y,18.45],[.55,1.0,.2],'ventL',[0,0,0],.05);k.fin();
  const c=OBJ('casas');const casa=(x,z,w,d,h,t,ry=0)=>{const y=-6.55;c.box([x,y+h/2,z],[w,h,d],'yeso2',[0,ry,0],.04);for(const q of [-.48,-.16,.16,.48])c.box([x+Math.cos(ry)*w*q,y+h/2,z-Math.sin(ry)*w*q-d/2-.02],[.16,h,.12],'viga',[0,ry,0]);c.box([x,y+h*.52,z-d/2-.03],[w,.16,.12],'viga',[0,ry,0]);
   const g=new THREE.CylinderGeometry(.01,1,1,4,1);g.rotateY(Math.PI/4);g.scale(w*.83,h*.62,d*.83);g.translate(x,y+h+h*.31,z);c.put(g,t);c.box([x-w*.25,y+h*.72,z-d/2-.05],[.55,.6,.1],'ventana').box([x+w*.27,y+h*.72,z-d/2-.05],[.55,.6,.1],'ventL').box([x,y+h*.24,z-d/2-.05],[.8,h*.46,.1],'viga');c.box([x+w*.25,y+h*1.45,z],[.5,1.2,.5],'silla2');};
  casa(6.5,13,4.6,4,4.4,'teja2');casa(-11,13.5,5,4.2,4.8,'teja');casa(11.5,17,5,4.4,5.6,'teja');casa(-15,20,5,4,5.6,'teja2');casa(9,24,6,5,6.4,'teja2');casa(1.8,10.5,3.4,3,3.2,'teja');casa(-6.8,9.6,3.2,3,3.2,'teja2');c.fin();}
 // ================= COSAS DEL ADARVE: postes del tendedero, cesto, cubos, braseros, piedras =================
 {const o=OBJ('postes');for(const x of [-7.3,-2.45,2.45,7.3]){o.cyl([x,-.02,-.72],[x,2.42,-.72],.055,'palo',.045,10);o.box([x,2.25,-.72],[.09,.09,.42],'paloO');o.cyl([x,.02,-.42],[x,.75,-.70],.035,'paloO');o.tor([x,.62,-.72],.075,.02,'cuerdaL',[1.57,0,0]);o.tor([x,.68,-.72],.075,.02,'cuerdaL',[1.5,0,0]);}o.fin();
  const c=OBJ('cesto');c.cyl([0,0,0],[0,.42,0],.34,'mimbre',.44,20);c.tor([0,.42,0],.44,.035,'mimbre',[1.57,0,0]);c.tor([0,.2,0],.395,.02,'paloO',[1.57,0,0]);c.ell([0,.44,0],[.36,.13,.36],'telaB').ell([.14,.53,.08],[.2,.1,.18],'telaZ').ell([-.15,.52,-.05],[.19,.11,.2],'telaB');for(const s of [-1,1])c.tor([s*.45,.42,0],.09,.022,'paloO',[0,0,0]);c.fin(scene,[-1.35,0,.62]);
  const d=OBJ('barril');d.cyl([0,0,0],[0,.4,0],.3,'palo',.36,18).cyl([0,.4,0],[0,.8,0],.36,'palo',.3,18);for(const y of [.1,.4,.7])d.tor([0,y,0],y===.4?.365:.325,.02,'hierro',[1.57,0,0]);d.cyl([0,.78,0],[0,.805,0],.27,'agua',.27,18);d.fin(scene,[2.0,0,-.26]);
  const k=OBJ('cajon');k.box([0,.17,0],[.62,.34,.5],'crate2',[0,0,0],.02);for(const y of [.05,.29])k.box([0,y,.255],[.64,.06,.03],'paloO').box([0,y,-.255],[.64,.06,.03],'paloO');for(const x of [-.27,.27])k.box([x,.17,.265],[.07,.3,.03],'paloO');k.fin(scene,[-.35,0,-.2]);
  const b=OBJ('brasero');for(const x of [-4.6,5.4]){b.cyl([x,0,.9],[x,.75,.9],.03,'hierro').cyl([x,.75,.9],[x,.95,.9],.16,'hierro',.26,14);for(let k=0;k<6;k++)b.rock([x+Math.cos(k)*.12,.98,.9+Math.sin(k)*.12],[.08,.06,.08],k%2?'quemado':'brasa');for(const a of [0,2.1,4.2])b.cyl([x,.3,.9],[x+Math.cos(a)*.3,0,.9+Math.sin(a)*.3],.025,'hierro');}
  for(const [x,z] of [[-3.4,.2],[4.7,-.6],[-6.2,-.5]])for(let k=0;k<7;k++)b.rock([x+(k%3)*.24-.2,.1+(k>3?.19:0)+(k>5?.17:0),z+((k*7)%3)*.14],[.14,.12,.13],k%2?'stone':'coping',[k,k*2,0]);b.fin();
  // lanzas apoyadas y escudos en el pretil
  const e=OBJ('armas');for(const [x,t] of [[-3.05,.05],[-2.9,-.06],[6.3,.04],[6.45,-.05],[-8.6,.05]]){e.cyl([x,0,-.75],[x+t,2.5,-1.02],.02,'paloO');e.cono([x+t*1.02,2.48,-1.02],.05,.26,'acero',4);}
  for(const [x,m] of [[-4.0,'azulC'],[4.05,'tiendaD'],[8.4,'azulC']]){e.cyl([x,.42,-1.03],[x,.44,-.96],.33,m,.33,22);e.tor([x,.43,-.97],.33,.03,'hierro',[-.1,0,0]);e.ell([x,.44,-.95],[.09,.09,.06],'acero');}e.fin();}
 // ================= CAMPAMENTO ENEMIGO =================
 {const o=OBJ('campamento');const tienda=(x,z,r,m,m2)=>{const y=hf(x,z)-.1;for(let k=0;k<10;k++){const g=new THREE.CylinderGeometry(r*.94,r,1.7,10,1,false,k/10*6.283,6.283/10);g.translate(x,y+.85,z);o.put(g,k%2?m:m2);const q=new THREE.ConeGeometry(r*1.12,r*1.05,10,1,false,k/10*6.283,6.283/10);q.translate(x,y+1.7+r*.52,z);o.put(q,k%2?m2:m);}o.cyl([x,y+1.6+r,z],[x,y+3.1+r,z],.05,'paloO');o.box([x+.55,y+2.75+r,z],[1.1,.5,.04],m);o.box([x,y+.75,z+r*.97],[.8,1.5,.1],'ventana');};
  tienda(-9,-60,2.6,'tiendaA','tiendaB');tienda(8.5,-61,2.6,'tiendaC','tiendaB');tienda(0,-66,3.6,'tiendaA','tiendaD');tienda(-19,-63,2.4,'tiendaC','tiendaB');tienda(19,-64,2.5,'tiendaA','tiendaB');tienda(-28,-67,2.6,'tiendaA','tiendaB');tienda(30,-67,2.6,'tiendaC','tiendaB');tienda(-14,-70,2.4,'tiendaD','tiendaB');tienda(14,-71,2.4,'tiendaD','tiendaB');
  // torre de asedio
  {const x=-14,z=-55,y=hf(x,z);for(const a of [-1,1])for(const b of [-1,1])o.cyl([x+a*1.6,y+.4,z+b*1.4],[x+a*1.1,y+8,z+b*1.0],.14,'paloO');for(let k=0;k<4;k++){const w=3.1-k*.28;o.box([x,y+1.3+k*2.0,z],[w,1.5,w*.88],'palo',[0,0,0],.05);o.box([x,y+2.15+k*2.0,z],[w+.3,.16,w],'viga');for(const q of [-.3,.3])o.box([x+w*q,y+1.4+k*2.0,z+w*.45],[.3,.5,.1],'ventana');}for(const a of [-1,1])for(const b of [-1,1])o.tor([x+a*1.7,y+.5,z+b*1.0],.5,.13,'viga',[0,1.57,0]);}
  // trabuquetes
  for(const [x,z,s] of [[15,-54,1],[-25,-57,.9]]){const y=hf(x,z);for(const a of [-1,1]){o.cyl([x+a*.9*s,y,z-1.4*s],[x+a*.7*s,y+4*s,z],.13,'paloO').cyl([x+a*.9*s,y,z+1.4*s],[x+a*.7*s,y+4*s,z],.13,'paloO');o.box([x+a*.9*s,y+.15,z],[.25,.3,3.8*s],'palo');}o.cyl([x-.9*s,y+4*s,z],[x+.9*s,y+4*s,z],.1,'hierro');o.cyl([x,y+2.6*s,z+1.2*s],[x,y+7.6*s,z-3.4*s],.13,'palo',.07);o.box([x,y+2.0*s,z+1.5*s],[1.1*s,1.2*s,1.0*s],'viga',[0,0,0],.06);}
  // empalizada y estandartes
  for(let x=-34;x<34;x+=.62){const z=-57.5+Math.sin(x*.4)*.5;if(Math.abs(x)<2.2)continue;const y=hf(x,z);o.cyl([x,y-.1,z],[x+.04,y+1.25+.2*Math.sin(x*3),z],.13,x*10%3<1?'palo':'paloO',.03,6);}
  o.fin();
  const e=OBJ('estandartes',2);for(const [x,z,m] of [[-5.4,-23.5,'banR'],[5.4,-23.5,'banR'],[-13,-30,'banP'],[13,-30,'banP'],[-20,-40,'banR'],[20,-40,'banR'],[-3.6,-44,'banP'],[3.6,-44,'banP'],[-28,-34,'banP'],[28,-34,'banP']]){const y=hf(x,z);e.cyl([x,y,z],[x,y+4.4,z],.05,'paloO');e.cyl([x-.55,y+4.2,z],[x+.55,y+4.2,z],.035,'paloO');e.box([x,y+3.35,z+.02],[1.0,1.6,.04],m,[0,0,0],.01);e.box([x,y+3.45,z+.05],[.16,1.0,.03],'tiendaD').box([x,y+3.6,z+.05],[.6,.16,.03],'tiendaD');}e.fin();}
 // ================= ARBOLES, MATAS, PUEBLO LEJANO =================
 {const o=OBJ('bosque',2);const arbol=(x,z,s,k)=>{const y=hf(x,z);o.cyl([x,y-.2,z],[x,y+1.6*s,z],.16*s,'tronco',.11*s,7);const m=['copaA','copaB','copaC'][k%3];if(k%4===0){for(let q=0;q<3;q++)o.cono([x,y+(1.0+q*1.1)*s,z],(1.25-q*.28)*s,1.9*s,'copaC',9);}else{o.ell([x,y+2.6*s,z],[1.2*s,1.15*s,1.15*s],m,[0,0,0],9);o.ell([x+.7*s,y+2.1*s,z+.2],[.8*s,.7*s,.8*s],m,[0,0,0],8);o.ell([x-.7*s,y+2.2*s,z],[.8*s,.75*s,.8*s],['copaB','copaC','copaA'][k%3],[0,0,0],8);}};
  for(let i=0;i<150;i++){const a=rnd(),x=(rnd()-.5)*190,z=-76-rnd()*56;arbol(x,z,1+rnd()*.9,i);}for(let i=0;i<40;i++){const s=rnd()<.5?-1:1;arbol(s*(36+rnd()*28),-16-rnd()*56,.9+rnd()*.7,i);}o.fin();
  const m=OBJ('matas',0,{sh:0});for(let i=0;i<520;i++){const x=(rnd()-.5)*70,z=-11-rnd()*46,h=hf(x,z);for(let k=0;k<3;k++)m.cyl([x+k*.07,h-.03,z],[x+k*.11-.1,h+.16+rnd()*.2,z+(rnd()-.5)*.14],.022,rnd()<.5?'copaA':'copaB',.004,4);}m.fin();
  const r=OBJ('piedras',2);for(let i=0;i<90;i++){const x=(rnd()-.5)*64,z=-11.5-rnd()*44;r.rock([x,hf(x,z)+.03,z],[.12+rnd()*.28,.09+rnd()*.16,.12+rnd()*.24],rnd()<.5?'stone':'coping',[rnd()*3,rnd()*3,0]);}r.fin();}
 // ================= PATIO DE CASA («Verás»): x≈200 =================
 // Casa a la IZQUIERDA con la pared de canto hacia el niño (el balón se ve chocar de lado) y la ropa tendida a la DERECHA.
 {const X=200,o=OBJ('patio_s',0);o.box([X,-.1,-2],[60,.2,38],'cespA');for(let i=0;i<13;i++)o.box([X-24+i*4,-.012,-2],[2,.03,38],'cespB');o.fin();
  const p=OBJ('patio'),wx=X-1.80;p.box([X-3.6,1.25,-1.5],[3.6,2.5,5.2],'pared',[0,0,0],.03);p.box([X-3.6,.2,-1.5],[3.7,.4,5.3],'azulC');p.box([X-3.6,2.55,-1.5],[4.2,.12,5.7],'viga');for(let k=0;k<15;k++)p.cyl([X-3.4,3.25,-4.2+k*.39],[X-1.42,2.60,-4.2+k*.39],.15,k%2?'teja':'teja2');
  p.box([wx,1.5,-2.1],[.1,1.0,1.1],'viga').box([wx+.03,1.5,-2.1],[.1,.84,.94],'vidrioC').box([wx+.06,1.5,-2.1],[.08,.84,.05],'pared').box([wx+.06,1.5,-2.1],[.08,.05,.94],'pared');p.box([wx+.16,.92,-2.1],[.34,.12,1.2],'maceta');for(let k=0;k<9;k++)p.ell([wx+.2,1.06+.06*(k%2),-2.6+k*.125],[.1,.1,.1],['flor1','flor2','flor3'][k%3]);
  p.box([X+3,.55,-5.4],[16,1.1,.24],'ladri',[0,0,0],.02);p.box([X+3,1.14,-5.4],[16.2,.1,.36],'paredB');
  for(const [x,z] of [[X+2.04,1.12],[X-1.15,-2.75],[X+3.3,-2.75]]){p.cyl([x,0,z],[x,2.16,z],.045,'acero');p.box([x,2.12,z],[.5,.08,.08],'acero');}
  for(const [x,z,s] of [[X-1.35,-.95,1],[X+.35,-4.9,1.1],[X+1.9,-4.9,.9],[X-1.0,-4.9,1]]){p.cyl([x,0,z],[x,.36*s,z],.16*s,'maceta',.22*s);p.ell([x,.6*s,z],[.3*s,.28*s,.3*s],'copaA');for(let k=0;k<7;k++)p.ell([x+Math.cos(k*.9)*.24*s,.62*s+.14*Math.sin(k*2.1),z+Math.sin(k*.9)*.22*s],[.07,.07,.07],['flor1','flor2','flor3'][k%3]);}
  p.cyl([X+.95,0,-1.7],[X+.95,.3,-1.7],.28,'plastA',.36,18);p.ell([X+.95,.31,-1.7],[.3,.13,.3],'telaB');p.fin();
  const a=OBJ('patio_a',2);for(const [x,z,s] of [[X-5,-13,1.15],[X-1.4,-15,.95],[X+2.2,-13.5,1.0],[X+5.6,-14.5,1.2],[X+9.5,-13,1.1]]){a.cyl([x,0,z],[x,2*s,z],.18*s,'tronco');a.ell([x,2.6*s,z],[1.0*s,.95*s,.9*s],'copaA').ell([x+.7*s,2.25*s,z],[.65*s,.6*s,.65*s],'copaB').ell([x-.7*s,2.25*s,z],[.65*s,.62*s,.65*s],'copaC');}
  for(const [x,z,rx,ry,m] of [[X-14,-34,16,5.2,'copaC'],[X+8,-38,20,6.4,'copaA'],[X+26,-34,15,5,'copaB']])a.ell([x,-.6,z],[rx,ry,8],m,[0,0,0],26);
  for(const [x,z,c] of [[X+4.2,-17,'yeso2'],[X-3.4,-19,'pared']]){a.box([x,1.3,z],[3.6,2.6,2.6],c);a.box([x,2.75,z],[4.1,.3,3.1],'teja');for(const q of [-.9,.9])a.box([x+q,1.5,z+1.32],[.6,.7,.08],'vidrioC');}
  for(let i=0;i<120;i++){const x=X-1.6+rnd()*6.5,z=-5+rnd()*7.6;if(Math.hypot(x-X-.1,z-.5)<.5)continue;for(let k=0;k<3;k++)a.cyl([x+k*.04,0,z],[x+k*.07-.05,.08+rnd()*.07,z],.012,'copaC',.003,4);if(i%5===0)a.ell([x+.03,.12,z],[.035,.035,.035],['flor2','telaB','flor3'][i%3]);}a.fin();
  // grieta que deja el balón en la pared (solo tras el golpe)
  const c=OBJ('grieta',0,{sh:0}),gy=1.35,gz=.25;for(let k=0;k<9;k++){let an=k*.698+.2,y=gy,z=gz;for(let j=0;j<3;j++){const L=.11+.07*((k*7+j*3)%5)/4,y1=y+Math.sin(an)*L,z1=z+Math.cos(an)*L;c.cyl([wx+.012,y,z],[wx+.012,y1,z1],.017-.005*j,'quemado',.012-.005*j,5);y=y1;z=z1;an+=((k+j)%2?1:-1)*.55;}}c.ell([wx+.004,gy,gz],[.012,.12,.12],'paredB');c.fin();
  const b=OBJ('balon');{const g=new THREE.IcosahedronGeometry(.15,3);b.put(g,'telaB');const ic=new THREE.IcosahedronGeometry(.15,0).attributes.position,vis=new Set();for(let i=0;i<ic.count;i++){const v=V(ic.getX(i),ic.getY(i),ic.getZ(i)),k=v.toArray().map(q=>q.toFixed(2)).join();if(vis.has(k))continue;vis.add(k);const n=v.clone().normalize(),c=new THREE.CylinderGeometry(.052,.056,.02,5);c.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(V(0,1,0),n));c.translate(n.x*.147,n.y*.147,n.z*.147);b.put(c,'quemado');}}b.fin(scene,[X,.15,1]).traverse(q=>q.receiveShadow=false);}
 return G;}
