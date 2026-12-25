// escenario97.js — EL TAPÓN: colina cortada como una maqueta. Trinchera A (la nuestra) ARRIBA e inundada, trinchera B (enemiga) ABAJO a la derecha, seca y con salón; debajo, cámara de pólvora y túnel que baja de A a B. Baño de casa del «Verás» en X=200. Sin Blender.
// Ejes: x = hacia el enemigo · z = a lo largo de las trincheras (la cámara mira hacia -z) · el corte de la maqueta está en z = ZC. Medidas en G.K.
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
import {mergeGeometries,mergeVertices} from 'three/addons/utils/BufferGeometryUtils.js';
export function construir({skyU,THREE,scene,MAT,GRAD,inkDe,boxUV,terT,tex,blot,grain,nz,nz2,ss,rnd}){
 const V=(x,y,z)=>new THREE.Vector3(x,y,z);const G={};
 const MADERA=(a,b,c,n)=>tex(256,256,(g,w,h)=>{g.fillStyle=a;g.fillRect(0,0,w,h);grain(g,w,h,n,[b,c],false,.5);},.9);
 const MADERAV=(a,b,c,n)=>tex(256,256,(g,w,h)=>{g.fillStyle=a;g.fillRect(0,0,w,h);grain(g,w,h,n,[b,c],true,.5);},.9);
 Object.assign(MAT,{
  tierra:{map:tex(256,256,(g,w,h)=>{g.fillStyle='#8a6a4c';g.fillRect(0,0,w,h);blot(g,w,h,34,['#7a5c40','#9a7a5a','#6e523a'],10,34,.4);},.6)},seca:{color:0xc9a472},secaO:{color:0xa9835a},tierraO:{color:0x5e4634},tierraC:{color:0xa4835f},barro97:{color:0x6b5a41},
  tronA:{map:MADERA('#a07c52','#84623e','#bc9668',16)},tronB:{map:MADERA('#8a6844','#6e5032','#a68258',16)},poste97:{map:MADERAV('#76583a','#5c4229','#927250',16)},corte:{color:0xd8b27e},
  chapaA:{color:0x7f8f94,side:THREE.DoubleSide},chapaR:{color:0xa9694a,side:THREE.DoubleSide},sac1:{map:MAT.sandbag.map,color:0xcfc09a},sac2:{map:MAT.sandbag2.map,color:0xb8a886},sacE1:{map:MAT.sandbag.map,color:0xc4c8cc},sacE2:{map:MAT.sandbag2.map,color:0xaab0b8},
  tab97:{map:MADERA('#c49a66','#a67c4a','#dcb684',20)},tab97o:{map:MADERA('#8f6c46','#745432','#a88458',20)},duela:{map:MADERAV('#c08648','#9c6832','#d8a468',22)},duelaI:{map:MADERAV('#a87440','#8a5a2e','#c08c56',22)},aro97:{color:0x55585c},
  bota97:{color:0x3a2c26},suela:{color:0x8a6844},cuboA:{color:0x9fb0b4},cuboO:{color:0x5c6a70},
  hormB:{map:tex(256,256,(g,w,h)=>{g.fillStyle='#dcd6c6';g.fillRect(0,0,w,h);blot(g,w,h,20,['#cfc8b6','#e8e2d4'],16,50,.4);},.5)},zocB:{map:MADERAV('#7a4a34','#613826','#925c42',18)},alfB:{color:0x9a3a36},alfO:{color:0xe0b45c},sillB:{color:0x7c3b3c},sillO:{color:0x5a2829},tablaB:{map:MADERA('#b48a5c','#966c40','#cca478',18)},
  laton:{color:0xd8ac48},hierN:{color:0x3c3a3e},toldA:{color:0xb4453c,side:THREE.DoubleSide},toldB:{color:0xf0e4c8,side:THREE.DoubleSide},porc:{color:0xf4f0e6},luzB:{color:0xffe2a0,emissive:0xffc860,emissiveIntensity:1.1},
  polv:{map:MADERAV('#8c5a34','#6e4224','#a87048',20)},polvR:{color:0xc0392e},faro:{color:0xffe6a0,emissive:0xffb840,emissiveIntensity:1.5},mecha97:{color:0xefe2c0},cort97:{color:0x8d8a74,side:THREE.DoubleSide},
  arb:{color:0x4e4038},arbC:{color:0xb08a62},pied97:{color:0x9a8f86},piedO97:{color:0x766c66},huec:{color:0x3a3634},teja:{color:0x86594a},
  azul97:{map:tex(256,256,(g,w,h)=>{g.fillStyle='#e6eeec';g.fillRect(0,0,w,h);g.fillStyle='#c2d6d4';for(let i=0;i<=4;i++){g.fillRect(i*64-2,0,4,h);g.fillRect(0,i*64-2,w,4);}},1.6)},sueB:{map:tex(256,256,(g,w,h)=>{for(let i=0;i<4;i++)for(let j=0;j<4;j++){g.fillStyle=(i+j)%2?'#5f8a92':'#f0ece0';g.fillRect(i*64,j*64,64,64);}},1.1)},esmal:{color:0xfbf7ee},toal:{color:0xe08a5a},patoA:{color:0xffcf3a},patoP:{color:0xf07a2a},tubo:{color:0xb87a48},gom:{color:0x2e2a2c},cadB:{color:0xc8ccd0}});
 function OBJ(name,ink=1,o={}){const by={};const put=(g,m)=>{g=g.index?g.toNonIndexed():g;for(const k of Object.keys(g.attributes))if(k!=='position'&&k!=='normal')g.deleteAttribute(k);(by[m]=by[m]||[]).push(g);};
  const M=(c,r=[0,0,0])=>new THREE.Matrix4().compose(V(...c),new THREE.Quaternion().setFromEuler(new THREE.Euler(...r)),V(1,1,1));
  const A={put,
   box(c,s,m,r,bev=.02){const b=Math.min(bev,Math.min(...s)*.35);put(new RoundedBoxGeometry(s[0],s[1],s[2],2,b).applyMatrix4(M(c,r)),m);return A;},
   bx(c,s,m,r){put(new THREE.BoxGeometry(...s).applyMatrix4(M(c,r)),m);return A;},
   cyl(a,b,r,m,r1=r,seg=14){const p=V(...a),q=V(...b),d=q.clone().sub(p),L=d.length();const g=new THREE.CylinderGeometry(r1,r,L,seg);g.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(V(0,1,0),d.normalize()));const c=p.add(q).multiplyScalar(.5);g.translate(c.x,c.y,c.z);put(g,m);return A;},
   ell(c,s,m,r=[0,0,0],n=12){const g=new THREE.SphereGeometry(1,n,Math.round(n*.7));g.scale(...s);put(g.applyMatrix4(M(c,r)),m);return A;},
   rock(c,s,m,r=[0,0,0]){const g=new THREE.DodecahedronGeometry(1,0);g.scale(...s);put(g.applyMatrix4(M(c,r)),m);return A;},
   tor(c,R,t,m,r=[0,0,0],a=8,b=24){put(new THREE.TorusGeometry(R,t,a,b).applyMatrix4(M(c,r)),m);return A;},
   cono(c,r,h,m,seg=12){const g=new THREE.ConeGeometry(r,h,seg);g.translate(c[0],c[1]+h/2,c[2]);put(g,m);return A;},
   mat(fn){const S={};for(const k in by)S[k]=by[k].length;fn();return S;},
   mueve(S,m4){for(const k in by)for(let i=S[k]||0;i<by[k].length;i++)by[k][i].applyMatrix4(m4);return A;},      // mueve todo lo puesto después de S
   fin(parent=scene,pos){const gr=new THREE.Group();gr.name=name;for(const m in by){const g=mergeGeometries(by[m]);const d=MAT[m]||{color:0xff00ff};if(d.map)boxUV(g,(d.map.userData.rep)||1);
     const mt=new THREE.MeshToonMaterial(Object.assign({color:0xffffff,gradientMap:GRAD},d));const me=new THREE.Mesh(g,mt);me.name=name;me.castShadow=o.sh!==0;me.receiveShadow=true;gr.add(me);
     if(ink&&!/(_t$|^hierba|^tallo|^alamb|^cuerdaD|^red95)/.test(m)){let k=g.clone();['normal','uv'].forEach(a=>k.attributes[a]&&k.deleteAttribute(a));k=mergeVertices(k,1e-3);k.computeVertexNormals();const h=new THREE.Mesh(k,inkDe(d,ink===2));h.name=name+'_t';h.castShadow=h.receiveShadow=false;gr.add(h);}}
    if(pos)gr.position.set(...pos);parent.add(gr);G[name]=gr;return gr;}};return A;}
 const R=(a,b)=>a+(b-a)*rnd(),pick=a=>a[Math.floor(rnd()*a.length)],E3=(x,y,z)=>new THREE.Euler(x,y,z);
 const cartel=(parent,name,txt,w,h,pos,rot,o={})=>{const t=tex(512,Math.round(512*h/w),(g,W,H)=>{g.fillStyle=o.bg||'#d8a870';g.fillRect(0,0,W,H);if(o.bg0!==0)grain(g,W,H,10,[o.v1||'#b98a56',o.v2||'#ecc894'],false,.4);g.textAlign='center';g.textBaseline='middle';const L=txt.split('|');L.forEach((q,i)=>{let f=H*(o.k||.72)/L.length;g.fillStyle=o.col||'#3a2018';const F=()=>g.font=`900 ${f}px ${o.font||'Arial Black, Impact, sans-serif'}`;F();while(g.measureText(q).width>W*.92){f-=3;F();}g.fillText(q,W/2,H*(i+.54)/L.length);});if(o.draw)o.draw(g,W,H);});t.wrapS=t.wrapT=THREE.ClampToEdgeWrapping;const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshToonMaterial({map:t,gradientMap:GRAD}));m.name=name;m.position.set(...pos);if(rot)m.rotation.set(...rot);m.receiveShadow=true;parent.add(m);return m;};
 // ================= MEDIDAS =================
 const K=G.K={ZC:2.2,A:{x0:-1.3,x1:1.3,y:-.95,z0:-5.6,top:1.15},B:{x0:5.6,x1:8.2,y:-4.95,z0:-4.4,top:-2.30},CAM:{x0:-1.25,x1:1.25,y0:-3.95,y1:-1.72},TUN:{z0:-.05,z1:1.35,h:2.15},BAR:[0,0,.75],RB:.665};window.K97=K;const ZC=K.ZC;
 const perfil=x=>1.15-3.45*ss(2.3,5.35,x);
 const tunS=x=>x<K.CAM.x1?K.CAM.y0:K.CAM.y0-.80*ss(K.CAM.x1-.1,K.B.x0+.2,x)*1-.0;           // suelo del túnel
 const tunT=x=>x<K.CAM.x1?K.CAM.y1:Math.min(tunS(x)+K.TUN.h,-1.80);G.tunS=tunS;G.tunT=tunT;window.TUNS=tunS;
 const raw=(x,z)=>{let y=perfil(x);const lej=ss(-6.5,-16,z);y=y*(1-lej)+(-2.0)*lej;y+=(.05*nz(x*.7,z*.7)+.03*nz(x*1.9+3,z*1.7))*(1-.6*ss(2.6,1.6,Math.abs(x)));
  y+=ss(-26,-80,z)*(5.0+3.0*Math.sin(x*.045+1.0)+1.6*Math.sin(x*.12-.6))+ss(16,60,Math.abs(x))*4*ss(-4,-30,z);return y;};
 const hf=(x,z)=>{let y=raw(x,z);const a=ss(1.42,1.30,Math.abs(x))*ss(-5.75,-5.6,z);y=y*(1-a)+(K.A.y+.030*nz2(x*1.3+2,z*1.3)*ss(-5.6,-5.2,z))*a;const b=ss(1.42,1.30,Math.abs(x-6.9))*ss(K.B.z0-.15,K.B.z0,z);y=y*(1-b)+K.B.y*b;return y;};G.HF=hf;window.HF=hf;
 const COLS=(x,y,z,col)=>{const A=new THREE.Color('#7b7a52'),B=new THREE.Color('#8f7f58'),C=new THREE.Color('#6d5a42'),D=new THREE.Color('#8b98a2');col.copy(A).lerp(B,ss(-.6,1.0,nz2(x*.45,z*.45))*.8);const q=Math.max(ss(1.9,1.35,Math.abs(x))*ss(-6.2,-5.6,z),ss(1.9,1.35,Math.abs(x-6.9))*ss(-5,-4.4,z));col.lerp(C,q*.9);col.lerp(D,ss(-24,-75,z)*.8);};
 const suelo=(w,d,nx,nzz,cx,cz,name,hueco)=>{const g=new THREE.PlaneGeometry(w,d,nx,nzz);g.rotateX(-Math.PI/2);g.translate(cx,0,cz);const p=g.attributes.position,c=new Float32Array(p.count*3),col=new THREE.Color();
  for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i);let y=hf(x,z);if(hueco&&hueco(x,z))y-=3;p.setY(i,y);COLS(x,y,z,col);c.set([col.r,col.g,col.b],i*3);}
  {const ix=[],a=g.index.array;for(let i=0;i<a.length;i+=3){let q=0;for(let k=0;k<3;k++){const j=a[i+k];if(Math.hypot(p.getX(j)-K.BAR[0],p.getZ(j)-K.BAR[2])<.56)q++;}if(q<3)ix.push(a[i],a[i+1],a[i+2]);}g.setIndex(ix);}
  g.setAttribute('color',new THREE.BufferAttribute(c,3));g.computeVertexNormals();boxUV(g,.2);const m=new THREE.Mesh(g,new THREE.MeshToonMaterial({map:terT,vertexColors:true,gradientMap:GRAD}));m.receiveShadow=true;m.name=name;scene.add(m);};
 suelo(26,20.2,416,240,3,ZC-10.1,'campo');suelo(300,170,150,100,3,-101+ZC,'campo_l',(x,z)=>Math.abs(x-3)<12.6&&z>-17.4);for(const s of [-1,1])suelo(120,20.2,60,40,3+s*72.9,ZC-10.1,'campo_b');
 // ================= CARA CORTADA (la maqueta): estratos pintados =================
 {const X0=-60,X1=66,Y0=-14;const sh=new THREE.Shape();sh.moveTo(X0,Y0);sh.lineTo(X1,Y0);const BX=K.B.x0,xs=[];for(let x=X1;x>=X0;x-=.06)xs.push(x);let hecho=0;for(const x of xs){if(x<=BX+.02&&!hecho){hecho=1;   // el túnel se abre a la trinchera B: forma parte del contorno
    sh.lineTo(BX+.02,K.B.y);sh.lineTo(BX,tunS(BX));for(let u=BX-.1;u>K.CAM.x0;u-=.1)sh.lineTo(u,tunS(u));sh.lineTo(K.CAM.x0,K.CAM.y0);sh.lineTo(K.CAM.x0,K.CAM.y1);sh.lineTo(K.CAM.x1,K.CAM.y1);for(let u=K.CAM.x1+.1;u<BX;u+=.1)sh.lineTo(u,tunT(u));sh.lineTo(BX,tunT(BX));sh.lineTo(BX-.02,K.B.top-.02);}
   if(x<=BX+.02&&x>BX-.14)continue;sh.lineTo(x,hf(x,ZC));}sh.closePath();
  const hp=new THREE.Path();hp.moveTo(-.53,K.CAM.y1+.09);hp.lineTo(.53,K.CAM.y1+.09);hp.lineTo(.53,K.A.y-.012);hp.lineTo(-.53,K.A.y-.012);hp.closePath();
  const RX0=-7,RX1=15,RY0=-9.5,RY1=1.5,TW=4096,TH=2048;const t=tex(TW,TH,(g,w,h)=>{const px=x=>(x-RX0)/(RX1-RX0)*w,py=y=>(RY1-y)/(RY1-RY0)*h,E=h/(RY1-RY0);
   const capa=(f,c)=>{g.fillStyle=c;g.beginPath();g.moveTo(0,h);for(let i=0;i<=220;i++){const x=RX0+(RX1-RX0)*i/220;g.lineTo(px(x),py(f(x)));}g.lineTo(w,h);g.fill();};
   g.fillStyle='#6c5b3c';g.fillRect(0,0,w,h);const s=x=>perfil(x);const on=(x,a,b)=>a*Math.sin(x*1.1+b)+a*.5*Math.sin(x*2.7+b*2);
   capa(x=>s(x)-.17+on(x,.03,1),'#83653f');capa(x=>s(x)*.85-.62+on(x,.05,2),'#a07a4e');capa(x=>s(x)*.62-1.30+on(x,.06,.5),'#8a6547');capa(x=>s(x)*.42-2.25+on(x,.07,3),'#b08a5e');capa(x=>s(x)*.25-3.25+on(x,.07,4),'#94705a');capa(x=>s(x)*.12-4.45+on(x,.08,5),'#77625c');capa(x=>-5.9+on(x,.10,6),'#5f5458');capa(x=>-7.4+on(x,.12,7),'#4c464c');
   blot(g,w,h,240,['#5c4632','#c09a6c','#6b5442'],8,34,.16);
   // piedras grandes, pocas
   let sd=7;const r=()=>(sd=(sd*16807)%2147483647)/2147483647;for(let i=0;i<70;i++){const x=RX0+r()*(RX1-RX0),y=perfil(x)-.45-r()*6.5;if(x>-1.7&&x<6.1&&y<tunT(x)+.35&&y>tunS(x)-.3)continue;if(Math.abs(x)<1.7&&y>-1.9)continue;const a=(.07+.13*r())*E,b=a*(.6+.3*r()),q=r()*3;g.save();g.translate(px(x),py(y));g.rotate(q);g.fillStyle=['#a89a8a','#8f8478','#c2b299'][i%3];g.strokeStyle='#54402f';g.lineWidth=5;g.beginPath();for(let k=0;k<7;k++){const n=k/7*6.283,m=.82+.3*r();g.lineTo(Math.cos(n)*a*m,Math.sin(n)*b*m);}g.closePath();g.fill();g.stroke();g.globalAlpha=.4;g.fillStyle='#fff';g.beginPath();g.ellipse(-a*.25,-b*.3,a*.35,b*.2,0,0,7);g.fill();g.restore();}
   // caracola fósil
   {const x=px(3.2),y=py(-5.4);g.strokeStyle='#d9c6a2';g.lineWidth=22;g.lineCap='round';g.beginPath();for(let i=0;i<90;i++){const a=i*.17,q=4+i*1.05;g.lineTo(x+Math.cos(a)*q,y+Math.sin(a)*q);}g.stroke();}
   // borde oscuro de los huecos
   g.strokeStyle='#4d3726';g.lineWidth=.07*E;g.lineJoin='round';g.beginPath();g.moveTo(px(K.CAM.x0),py(K.CAM.y0));for(let x=K.CAM.x0;x<=K.B.x0;x+=.1)g.lineTo(px(x),py(tunS(x)));g.moveTo(px(K.CAM.x0),py(K.CAM.y0));g.lineTo(px(K.CAM.x0),py(K.CAM.y1));g.lineTo(px(K.CAM.x1),py(K.CAM.y1));for(let x=K.CAM.x1;x<=K.B.x0;x+=.1)g.lineTo(px(x),py(tunT(x)));g.stroke();});t.wrapS=t.wrapT=THREE.ClampToEdgeWrapping;
  const cara=(s,name,z)=>{const g=new THREE.ShapeGeometry(s);const p=g.attributes.position,uv=g.attributes.uv;for(let i=0;i<p.count;i++)uv.setXY(i,(p.getX(i)-RX0)/(RX1-RX0),(p.getY(i)-RY0)/(RY1-RY0));const m=new THREE.Mesh(g,new THREE.MeshToonMaterial({map:t,gradientMap:GRAD}));m.position.z=z;m.name=name;m.receiveShadow=true;scene.add(m);G[name]=m;return m;};
  const sh1=sh.clone();sh1.holes=[hp];cara(sh1,'corteC',ZC);const tp=new THREE.Shape();tp.moveTo(-.53,K.CAM.y1+.09);tp.lineTo(.53,K.CAM.y1+.09);tp.lineTo(.53,K.A.y-.012);tp.lineTo(-.53,K.A.y-.012);tp.closePath();cara(tp,'tapaS',ZC+.001);
  // paredes del hueco cuando se enseña en corte
  const o=OBJ('pozoC',0);for(const s of [-1,1])o.bx([s*.555,(K.CAM.y1+.09+K.A.y)/2,(ZC+.75)/2],[.05,K.A.y-K.CAM.y1-.09,ZC-.75],'tierraO');o.fin();}

 // ================= piezas =================
 const saco=(o,x,y,z,ry=0,m='sac1',k=1,rz=0,rx=0)=>o.box([x,y,z],[.62*k,.22*k,.36*k],m,[rx,ry,rz],.10);
 const tabla=(o,a,b,w,e,m)=>{const p=V(...a),q=V(...b),d=q.clone().sub(p),L=d.length();const S=o.mat(()=>0);o.box([0,0,0],[L,e,w],m,[0,0,0],.012);const X=d.normalize(),Z=V(0,0,1).sub(X.clone().multiplyScalar(X.z)).normalize(),Y=Z.clone().cross(X);o.mueve(S,new THREE.Matrix4().makeBasis(X,Y,Z).setPosition(p.add(q).multiplyScalar(.5)));};
 // ================= TRINCHERA A =================
 {const o=OBJ('murA');const {x0,x1,y,z0}=K.A;
  // izquierda: troncos tumbados entre estacas
  for(let i=0;i<9;i++){const yy=y+.12+i*.245;for(let z=z0;z<ZC-.05;z+=2.6){const z2=Math.min(ZC-.03,z+2.6);o.cyl([x0+.02+.02*((i*7)%3),yy,z],[x0+.02+.02*((i*5)%3),yy+.012*((i*3)%3-1),z2],.128,i%2?'tronA':'tronB',.122,10);}}
  for(let z=z0+.5;z<ZC;z+=1.45)o.cyl([x0+.20,y-.1,z],[x0+.17,K.A.top+.12,z],.085,'poste97',.075,8);
  // derecha: chapa ondulada con remiendos
  {const n=150;for(let z=z0;z<ZC-.1;z+=1.3){const z2=Math.min(ZC-.02,z+1.32),g=new THREE.PlaneGeometry(z2-z,2.16,n/3|0,1);g.rotateY(-Math.PI/2);const p=g.attributes.position;for(let i=0;i<p.count;i++)p.setX(i,.035*Math.sin(p.getZ(i)*34)*1);g.translate(x1-.05,.13,(z+z2)/2);g.computeVertexNormals();const k=Math.round((z-z0)/1.3);o.put(g,k===2||k===5?'chapaR':'chapaA');}
   for(let z=z0+.4;z<ZC;z+=1.3)o.cyl([x1-.16,y-.1,z],[x1-.14,K.A.top+.10,z],.075,'poste97',.068,8);o.box([x1-.12,.98,(z0+ZC)/2],[.10,.13,ZC-z0-.02],'poste97');}
  o.fin();
  // fondo: tablas con la puerta del refugio medio hundida
  const f=OBJ('fondoA');for(let i=0;i<9;i++)f.box([x0+.15+i*.29,.10,z0+.05],[.275,2.12,.07],i%3===1?'tab97o':'tab97');f.box([0,1.12,z0+.09],[2.6,.14,.12],'poste97');f.box([.66,-.05,z0+.13],[.80,1.70,.05],'huec');f.box([.66,.85,z0+.16],[1.06,.15,.12],'poste97');for(const s of [-.47,.47])f.box([.66+s,-.05,z0+.16],[.13,1.75,.12],'poste97');f.fin();cartel(G.fondoA,'refugio','REFUGIO',.80,.17,[.66,.85,z0+.225],null,{bg:'#d9b27a'});
  const s=OBJ('sacosA');for(let z=z0;z<ZC-.1;z+=.60){const j=Math.round((z-z0)/.6);saco(s,x0-.16,1.24,z+.3,Math.PI/2+.06*Math.sin(j*2),j%2?'sac1':'sac2');saco(s,x1+.14,1.24,z+.3,Math.PI/2-.06*Math.sin(j*3),j%2?'sac2':'sac1');if(j%3!==1)saco(s,x1+.20,1.45,z+.12,Math.PI/2+.1*Math.sin(j*5),j%2?'sac1':'sac2');}for(let i=0;i<5;i++)saco(s,-1.2+i*.6,1.26,z0-.12,.05*i-.1,i%2?'sac2':'sac1');s.fin();
  const e=OBJ('escalaA');for(const z of [-3.05,-2.5])e.cyl([x1-.55,y,z],[x1-.02,1.55,z],.04,'tab97o',.036,8);for(let i=0;i<8;i++){const u=.08+i*.125;e.cyl([x1-.55+.53*u,y+2.5*u,-3.08],[x1-.55+.53*u,y+2.5*u,-2.47],.03,'tab97',.03,7);}e.fin();
  const c=OBJ('letrero');c.box([0,0,0],[.05,.52,1.06],'tab97');c.fin(scene,[-.66,.66,z0+.17]).rotation.set(0,Math.PI/2*3,.04);cartel(G.letrero,'letrero','PROHIBIDO|BAÑARSE',1.0,.46,[-.03,0,0],[0,-Math.PI/2,0],{bg:'#f0e4c6',col:'#a82a22',k:.82});}
 // ================= FLOTADORES: bota, cubo, mesa (se mecen con el agua: s.flota) =================
 {const b=OBJ('botaF');b.cyl([0,-.10,0],[.02,.26,0],.095,'bota97',.115,14);b.ell([.13,-.12,0],[.20,.085,.092],'bota97');b.box([.10,-.205,0],[.36,.035,.17],'suela',[0,0,0],.015);b.tor([.02,.26,0],.112,.018,'suela',[Math.PI/2,0,0],6,18);b.fin(scene,[-.62,0,-2.3]);
  const c=OBJ('cuboF');{c.cyl([0,-.17,0],[0,.17,0],.13,'cuboA',.185,20);c.cyl([0,.165,0],[0,.172,0],.165,'cuboO',.165,20);c.tor([0,.17,0],.185,.016,'cuboO',[Math.PI/2,0,0],6,22);c.tor([0,-.02,0],.157,.010,'cuboO',[Math.PI/2,0,0],6,22);c.tor([0,.17,0],.185,.010,'hierN',[.9,0,0],6,22);}c.fin(scene,[.55,0,-1.9]);
  const m=OBJ('mesaF');m.box([0,-.02,0],[1.05,.06,.68],'tab97');for(const x of [-.44,.44])for(const z of [-.26,.26])m.cyl([x,.0,z],[x*.96,.52,z*.96],.034,'tab97o',.028,8);m.box([0,.03,.26],[.86,.07,.03],'tab97o');m.box([0,.03,-.26],[.86,.07,.03],'tab97o');m.fin(scene,[-.35,0,-3.6]);}
 // ================= BARRIL SIN FONDO (centro en el eje; boca de arriba en y=+.72, de abajo en y=-.72) =================
 {const g=new THREE.Group();g.name='barril';scene.add(g);G.barril=g;const H=.74,R=y=>.615+.085*(1-(y/H)**2),n=20;
  for(const [nm,a0,a1] of [['barrT',Math.PI,2*Math.PI],['barrF',0,Math.PI]]){const o=OBJ(nm);for(let i=0;i<n/2;i++){const a=a0+(i+.5)/(n/2)*Math.PI,w=2*Math.PI/n*.965;const seg=8,ps=[],ix=[];for(let j=0;j<=seg;j++){const y=-H+2*H*j/seg+((i*7+(a0?3:0))%4)*.006*(j===seg?1:0),r=R(y);for(const [rr,q] of [[r,-w/2],[r,w/2],[r-.045,w/2],[r-.045,-w/2]])ps.push(Math.cos(a+q)*rr,y,Math.sin(a+q)*rr);if(j<seg){const b=j*4;for(let k=0;k<4;k++){const c=b+k,d=b+(k+1)%4;ix.push(c,c+4,d,d,c+4,d+4);}}}ix.push(seg*4,seg*4+3,seg*4+1,seg*4+1,seg*4+3,seg*4+2,0,1,3,1,2,3);
     const q=new THREE.BufferGeometry();q.setAttribute('position',new THREE.Float32BufferAttribute(ps,3));q.setIndex(ix);const q2=q.toNonIndexed();q2.computeVertexNormals();o.put(q2,i%3===1?'duelaI':'duela');}
   for(const y of [-.60,-.30,.30,.60]){const t=new THREE.TorusGeometry(R(y)+.004,.024,6,26,Math.PI);t.scale(1,1,1.5);t.rotateX(Math.PI/2);if(a0)t.rotateY(Math.PI);t.translate(0,y,0);o.put(t,'aro97');}
   o.fin(g);}
  g.position.set(0,-60,.75);
  // fondo de tierra seca que él va bajando (disco con terrones) y pozo
  const f=OBJ('fondoB');f.cyl([0,-.04,0],[0,0,0],.64,'seca',.64,28);for(let i=0;i<10;i++){const a=i*.64,r=.50+.04*Math.sin(i*3);f.rock([Math.cos(a)*r,.02,Math.sin(a)*r],[.10,.07,.09],i%2?'seca':'secaO',[i,i*2,0]);}f.fin(scene,[0,-60,.75]).traverse(q=>q.receiveShadow=false);
  const p=OBJ('pozo',0);{for(const [nm,a] of [['T',Math.PI/2],['F',-Math.PI/2]]){const q=new THREE.CylinderGeometry(.56,.56,.78,18,3,true,a,Math.PI);q.scale(1,1,1);q.translate(0,-1.335,.75);const mt=new THREE.Mesh(q,new THREE.MeshToonMaterial({map:MAT.tierra.map,gradientMap:GRAD,side:THREE.DoubleSide}));mt.name='pozo'+nm;scene.add(mt);G['pozo'+nm]=mt;}}
  const s=OBJ('tapaP',0);s.cyl([0,-1.0,.75],[0,K.A.y+.004,.75],.56,'barro97',.56,24);s.fin();}
 // ================= CÁMARA DE PÓLVORA Y TÚNEL =================
 {const {z0,z1}=K.TUN,C=K.CAM,o=OBJ('tun');const X=[];for(let x=C.x0;x<K.B.x0;x+=.42)X.push(x);
  for(const x of X){const x2=Math.min(x+.40,K.B.x0-.01);tabla(o,[x,tunS(x)+.02,(z0+z1)/2],[x2,tunS(x2)+.02,(z0+z1)/2],z1-z0,.05,'tab97o');}
  // pared de detrás: tablas tumbadas siguiendo la cuesta
  for(let r=0;r<7;r++)for(let i=0;i<X.length;i+=3){const x=X[i],x2=Math.min(x+1.24,K.B.x0-.02),y=u=>tunS(u)+(tunT(u)-tunS(u))*(r+.5)/7;tabla(o,[x,y(x),z0+.0],[x2,y(x2),z0+.0],.03,(tunT(x)-tunS(x))/7*.93,(r+i)%2?'tab97':'tronB');}
  // techo del túnel y de la cámara (con el hueco de debajo del barril)
  for(const x of X){const x2=Math.min(x+.40,K.B.x0-.01);if(x2<.62&&x>-.62){continue;}tabla(o,[x,tunT(x)-.02,(z0+z1)/2],[x2,tunT(x2)-.02,(z0+z1)/2],z1-z0,.05,'tab97o');}
  // techo de la cámara alrededor del hueco
  for(const z of [z0+.10,z1-.06])o.box([0,C.y1-.02,z],[1.3,.05,.12],'tab97o');
  {const lb=OBJ('labio',0);for(const x of X){const x2=Math.min(x+.42,K.B.x0);tabla(lb,[x,tunS(x)-.03,(z1+ZC)/2],[x2,tunS(x2)-.03,(z1+ZC)/2],ZC-z1,.06,'tierraC');}for(const x of X){const x2=Math.min(x+.42,K.B.x0);if(x2<.7&&x>-.7)continue;tabla(lb,[x,tunT(x)+.03,(z1+ZC)/2],[x2,tunT(x2)+.03,(z1+ZC)/2],ZC-z1,.06,'tierraO');}for(const s of [-1,1])lb.box([s*.62,C.y1+.03,(z1+ZC)/2],[.2,.06,ZC-z1],'tierraO');lb.fin();}
  // marcos: postes y dintel
  for(const x of [-1.12,1.10,2.05,3.0]){const a=tunS(x),b=tunT(x)-.05;o.box([x,(a+b)/2,z0+.10],[.13,b-a,.13],'poste97');o.box([x,b-.06,(z0+z1)/2],[.14,.13,z1-z0],'poste97');}o.fin();
  const mc=OBJ('marcosT');for(const x of [3.95,4.9,5.5]){const a=tunS(x),b=tunT(x)-.05;mc.box([x,(a+b)/2,z0+.10],[.13,b-a,.13],'poste97');mc.box([x,b-.06,(z0+z1)/2],[.14,.13,z1-z0],'poste97');}mc.fin();
  const d=OBJ('tunP');for(const x of [-1.12,1.10,2.05,3.0,3.95,4.9,5.5]){const a=tunS(x),b=tunT(x)-.05;d.box([x,(a+b)/2,z1-.10],[.13,b-a,.13],'poste97');}d.fin();         // postes de delante (se esconden en el corte)
  const w=OBJ('tunF');for(let r=0;r<7;r++)for(let i=0;i<X.length;i+=3){const x=X[i],x2=Math.min(x+1.24,K.B.x0-.02),y=u=>tunS(u)+(tunT(u)-tunS(u))*(r+.5)/7;tabla(w,[x,y(x),z1],[x2,y(x2),z1],.03,(tunT(x)-tunS(x))/7*.93,(r+i)%2?'tab97':'tronB');}w.box([C.x0-.02,(C.y0+C.y1)/2,(z0+z1)/2],[.05,C.y1-C.y0,1.4],'tierra');w.fin();
  const iz=OBJ('tunI');for(let r=0;r<8;r++)iz.box([C.x0+.01,C.y0+.14+r*.279,(z0+ZC)/2],[.04,.262,ZC-z0],r%2?'tab97':'tronB');iz.fin();
  const l=OBJ('faroles');for(const x of [.86,2.5,4.4]){const y=tunT(x)-.06;l.cyl([x,y,.16],[x,y-.10,.16],.008,'hierN',.008,5);l.cyl([x,y-.10,.16],[x,y-.15,.16],.09,'hierN',.03,12);l.cyl([x,y-.31,.16],[x,y-.15,.16],.058,'faro',.058,12);l.cyl([x,y-.34,.16],[x,y-.31,.16],.075,'hierN',.075,12);}l.fin();
  // las tablas que caben dentro del barril (las rompe)
for(let i=0;i<4;i++){const t=OBJ('tabR'+i);t.box([0,C.y1-.02,.36+i*.26],[1.30,.05,.245],i%2?'tab97':'duela',[0,.02*(i-1.5),0]);t.fin().traverse(q=>q.receiveShadow=false);}
  // barriles de pólvora apilados a la izquierda, con la mecha
  const b=OBJ('polvora');const bar=(x,y,z,k=1)=>{b.cyl([x,y,z],[x,y+.20*k,z],.155*k,'polv',.185*k,16);b.cyl([x,y+.20*k,z],[x,y+.42*k,z],.185*k,'polv',.155*k,16);b.cyl([x,y+.415*k,z],[x,y+.425*k,z],.135*k,'tab97',.135*k,16);for(const q of [.07,.35])b.cyl([x,y+(q-.018)*k,z],[x,y+(q+.018)*k,z],.180*k,'hierN',.180*k,16);b.cyl([x,y+.17*k,z],[x,y+.25*k,z],.192*k,'polvR',.192*k,16);};
  const Y=C.y0+.045;for(const [x,z] of [[-.98,.23],[-.52,.22],[-.98,.70],[-.50,.68],[-.98,1.12]])bar(x,Y,z,1.28);for(const [x,z] of [[-.80,.24],[-.96,.62],[-.70,.60]])bar(x,Y+.55,z,1.28);bar(-.84,Y+1.10,.42,1.28);b.fin();cartel(G.polvora,'polvora','PÓLVORA',.80,.22,[-.76,Y+.84,1.00],null,{bg:'#e6c890',col:'#a82a22',k:.8});
  const mm=OBJ('mechaT',0);{const P=[];for(let i=0;i<=40;i++){const x=-.50+i/40*2.35;P.push(V(x,tunS(x)+.085,.95+.10*Math.sin(x*5)));}mm.put(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(P),90,.022,7),'mecha97');}mm.fin();}
 // ================= TRINCHERA B: el salón del capitán =================
 {const {x0,x1,y,z0,top}=K.B,cx=(x0+x1)/2,o=OBJ('murB');const TZ0=K.TUN.z0-.02,TZ1=K.TUN.z1+.02,ty=tunT(x0);
  const paño=(x,za,zb,ya,yb)=>o.box([x,(ya+yb)/2,(za+zb)/2],[.10,yb-ya,zb-za],'hormB',[0,0,0],.01);paño(x1,z0,ZC-.02,y+.62,top+.05);paño(x0,z0,TZ0,y+.62,top+.05);paño(x0,TZ1,ZC-.02,y+.62,top+.05);paño(x0,TZ0,TZ1,ty-.02,top+.05);
  for(const [x,s] of [[x0+.03,1],[x1-.03,-1]])for(let z=z0;z<ZC-.05;z+=.26){const zc=z+.13;if(s>0&&zc>TZ0-.05&&zc<TZ1+.05)continue;o.box([x,y+.31,zc],[.08,.62,.25],'zocB');}
  for(const [x,za,zb] of [[x1-.05,z0,ZC-.02],[x0+.05,z0,TZ0],[x0+.05,TZ1,ZC-.02]])o.box([x,y+.65,(za+zb)/2],[.12,.07,zb-za],'tablaB');
  // marco de la boca del túnel
  for(const z of [TZ0,TZ1])o.box([x0+.05,(y+ty)/2,z],[.16,ty-y+.06,.12],'poste97');o.box([x0+.05,ty+.02,(TZ0+TZ1)/2],[.16,.14,TZ1-TZ0+.2],'poste97');
  o.box([cx,(y+top)/2+.02,z0],[2.6,top-y+.05,.10],'hormB',[0,0,0],.01);for(let i=0;i<10;i++)o.box([x0+.13+i*.26,y+.31,z0+.07],[.25,.62,.06],'zocB');o.box([cx,y+.65,z0+.09],[2.6,.07,.09],'tablaB');
  for(let i=0;i<12;i++)o.box([cx,y+.02,z0+.30+i*.55],[2.56,.05,.53],'tablaB');o.fin();
  const s=OBJ('sacosB');for(let z=z0;z<ZC-.1;z+=.62){const j=Math.round((z-z0)/.62);saco(s,x0-.12,top+.12,z+.3,Math.PI/2,j%2?'sacE1':'sacE2');saco(s,x1+.16,top+.12,z+.3,Math.PI/2,j%2?'sacE2':'sacE1');}for(let i=0;i<5;i++)saco(s,x0+.12+i*.6,top+.14,z0-.05,0,i%2?'sacE2':'sacE1');s.fin();
  const a=OBJ('alfombra');a.box([cx,y+.055,-.55],[2.0,.03,2.6],'alfB');a.box([cx,y+.060,-.55],[1.72,.03,2.32],'alfO');a.box([cx,y+.065,-.55],[1.56,.03,2.16],'alfB');a.fin();
  // sillón orejero
  const q=OBJ('sillon');q.box([0,.28,.02],[.86,.24,.74],'sillB',[0,0,0],.09);q.box([0,.44,.06],[.62,.14,.64],'sillB',[0,0,0],.07);q.box([0,.86,-.30],[.90,1.10,.22],'sillB',[-.08,0,0],.10);for(const s of [-1,1]){q.box([s*.42,.50,.04],[.20,.40,.74],'sillB',[0,0,0],.09);q.box([s*.42,1.10,-.16],[.13,.52,.34],'sillB',[0,0,0],.06);q.cyl([s*.34,0,.30],[s*.34,.16,.30],.035,'zocB',.05,8);}for(const [x,y0] of [[-.2,1.12],[.2,1.12],[0,.92]])q.ell([x,y0,-.185],[.03,.03,.015],'laton');q.fin(scene,[cx+.05,y+.07,-1.15]);
  // cafetera sobre su mesita
  const m=OBJ('cafetera');m.cyl([0,0,0],[0,.52,0],.04,'zocB',.04,8);m.cyl([0,0,0],[0,.03,0],.2,'zocB',.14,16);m.cyl([0,.52,0],[0,.56,0],.34,'tablaB',.34,24);{const Y=.56;m.cyl([-.06,Y,0],[-.06,Y+.20,0],.125,'laton',.10,18);m.cyl([-.06,Y+.20,0],[-.06,Y+.23,0],.112,'hierN',.112,18);m.cyl([-.06,Y+.23,0],[-.06,Y+.42,0],.10,'laton',.115,18);m.cono([-.06,Y+.42,0],.115,.08,'laton',18);m.ell([-.06,Y+.52,0],[.025,.025,.025],'hierN');m.cyl([.03,Y+.28,0],[.15,Y+.40,0],.028,'laton',.015,8);m.tor([-.19,Y+.31,0],.075,.016,'hierN',[0,0,0],6,16);m.cyl([.17,Y,.08],[.17,Y+.09,.08],.045,'porc',.06,14);}m.fin(scene,[cx-.82,y+.05,-.95]);
  // lámpara de pie
  const l=OBJ('lamparaB');l.cyl([0,0,0],[0,.04,0],.16,'laton',.12,16);l.cyl([0,.04,0],[0,1.42,0],.022,'laton',.022,8);l.cyl([0,1.36,0],[0,1.66,0],.23,'luzB',.13,20);l.fin(scene,[cx+.92,y+.05,-1.5]);
  // toldo a rayas (seco debajo)
  const t=OBJ('toldo');for(let i=0;i<9;i++)t.bx([x0+.05+i*.31,top+.92-.05*Math.abs(i-4)*.4,-1.4],[.312,.035,4.4],i%2?'toldB':'toldA');for(let i=0;i<9;i++)t.bx([x0+.05+i*.31,top+.80-.05*Math.abs(i-4)*.4,.80],[.312,.22,.03],i%2?'toldB':'toldA');for(const x of [x0+.12,x1-.12])for(const z of [-3.4,.70])t.cyl([x,top,z],[x,top+.90,z],.04,'poste97',.04,8);t.fin().traverse(q=>q.receiveShadow=false);
  // cuadro con marco: el capitán retratado
  const c=OBJ('cuadro');c.box([0,0,0],[.62,.74,.06],'laton');c.fin(scene,[cx-.55,y+1.22,z0+.10]);cartel(G.cuadro,'cuadro','',.50,.62,[0,0,.035],null,{bg:'#6f8791',bg0:0,draw:(g,W,H)=>{g.fillStyle='#4c5f78';g.beginPath();g.ellipse(W/2,H*1.0,W*.42,H*.36,0,0,7);g.fill();g.fillStyle='#fdf6e8';g.strokeStyle='#15100e';g.lineWidth=9;g.beginPath();g.arc(W/2,H*.44,W*.25,0,7);g.fill();g.stroke();g.fillStyle='#15100e';g.beginPath();g.ellipse(W*.42,H*.44,10,16,0,0,7);g.ellipse(W*.58,H*.44,10,16,0,0,7);g.fill();g.lineWidth=14;g.beginPath();g.moveTo(W*.36,H*.56);g.quadraticCurveTo(W*.5,H*.50,W*.64,H*.56);g.stroke();g.fillStyle='#3a4a66';g.beginPath();g.ellipse(W/2,H*.26,W*.27,H*.10,0,0,7);g.fill();}});
  // cortina que tapa la boca del túnel
  const k=OBJ('cortB');{const g=new THREE.PlaneGeometry(TZ1-TZ0-.1,ty-y-.04,60,6);g.rotateY(Math.PI/2);const p=g.attributes.position;for(let i=0;i<p.count;i++)p.setX(i,.04*Math.sin(p.getZ(i)*24));g.translate(x0+.12,(y+ty)/2,(TZ0+TZ1)/2);g.computeVertexNormals();k.put(g,'cort97');k.cyl([x0+.13,ty-.02,TZ0-.05],[x0+.13,ty-.02,TZ1+.05],.022,'laton',.022,8);}k.fin();}
 // ================= ÁRBOL DEL FRANCOTIRADOR y paisaje =================
 const arbol=(o,x,z,s,l=0,y0)=>{const y=(y0??hf(x,z))-.2;o.cyl([x,y,z],[x+l*.5*s,y+1.6*s,z],.24*s,'arb',.17*s,10);o.cyl([x+l*.5*s,y+1.55*s,z],[x+l*.8*s,y+2.7*s,z],.17*s,'arb',.10*s,10);o.cono([x+l*.8*s,y+2.65*s,z],.10*s,.35*s,'arbC',6);o.cyl([x+l*.4*s,y+1.2*s,z],[x+(l*.4+.8)*s,y+1.95*s,z+.1],.08*s,'arb',.03*s,7);o.cyl([x+l*.55*s,y+1.75*s,z],[x+(l*.55-.7)*s,y+2.45*s,z],.07*s,'arb',.025*s,7);};
 {const o=OBJ('puesto');const x=2.62,z=-4.55,y=1.02;            // el francotirador, a ras de tierra, en un hoyo detrás de un tocón y sus sacos: solo ve lo que asoma por encima del parapeto
  o.cyl([x-.62,y-.35,z+.34],[x-.60,y+.50,z+.32],.30,'arb',.23,11);for(let i=0;i<7;i++){const a=i*.9;o.cono([x-.60+.15*Math.cos(a),y+.47,z+.32+.15*Math.sin(a)],.07,.13+.10*((i*3)%4)/3,'arbC',5);}o.cyl([x-.60,y+.44,z+.32],[x-.60,y+.50,z+.32],.21,'arbC',.20,11);o.cyl([x-.80,y+.02,z+.55],[x-1.05,y-.10,z+.72],.09,'arb',.04,7);
  for(let i=0;i<3;i++)saco(o,x-.10+i*.50,y+.10,z+.52,.05*i-.05,i%2?'sacE2':'sacE1',.9);for(let i=0;i<2;i++)saco(o,x+.12+i*.50,y+.31,z+.50,-.06*i,i%2?'sacE1':'sacE2',.9);o.fin();
  const a=OBJ('arboles');for(const [x,z,s,l] of [[-4.2,-8.5,1.25,-.2],[-7.5,-13,1.5,.2],[9.8,-8.2,1.3,.25],[12.5,-14,1.6,-.3],[1.2,-22,1.8,.2],[-13,-22,1.9,.2],[18,-24,2.0,.1]])arbol(a,x,z,s,l);a.fin();
  // viaducto roto al fondo del valle
  const v=OBJ('viaducto');for(let i=0;i<9;i++){const X=-20+i*5.2;if(i===5)continue;v.box([X,-3,0],[1.35,15,1.8],'pied97',[0,0,0],.05);v.box([X,3.7,0],[1.75,.35,2.1],'piedO97');if(i<8&&i!==4){const g=new THREE.TorusGeometry(2.05,.42,6,18,Math.PI);g.scale(1,1,2);g.translate(X+2.6,3.8,0);v.put(g,'pied97');v.box([X+2.6,6.55,0],[5.25,1.0,2.0],'pied97',[0,0,0],.05);v.box([X+2.6,7.15,0],[5.25,.28,2.3],'piedO97');}else if(i===4){v.box([X+.9,6.55,0],[2.4,1.0,2.0],'pied97',[0,0,-.06],.05);v.rock([X+2.3,6.3,0],[.6,.6,.9],'piedO97');}}v.fin(scene,[2,hf(2,-62)+2.4,-62]).rotation.y=.10;
  // molino sin aspas en la loma de la izquierda
  const m=OBJ('molino');m.cyl([0,0,0],[0,5,0],1.7,'hormB',1.25,14);m.cono([0,5,0],1.55,1.5,'teja',14);for(const r of [.5,2.07,3.64])m.box([Math.cos(r)*1.5,4.6+Math.sin(r)*1.5,1.45],[2.9,.34,.08],'poste97',[0,0,r]);m.cyl([0,4.6,1.2],[0,4.6,1.6],.2,'hierN',.2,10);m.box([0,.9,1.62],[.8,1.7,.12],'huec');m.fin(scene,[-9.5,hf(-9.5,-24)-.2,-24]);}
 // ================= AGUA =================
 {const VS=`uniform float t,lvl,amp;uniform vec4 rem;uniform vec4 b[10];varying vec3 wp;varying float fz;
  float ola(vec2 p){return amp*(.022*sin(p.x*2.1+t*1.6+p.y*.7)+.018*sin(p.y*2.7-t*1.9+p.x*.5)+.010*sin(p.x*5.3-p.y*3.1+t*2.7));}
  void main(){vec4 q=modelMatrix*vec4(position,1.);q.y=lvl+ola(q.xz);if(rem.w>0.){float d=length(q.xz-rem.xy);q.y-=rem.w*exp(-d*d/(rem.z*rem.z));}wp=q.xyz;vec4 v=viewMatrix*q;fz=-v.z;gl_Position=projectionMatrix*v;}`;
  const FS=`uniform float t,lvl,amp,llu,corteB,soc,zc;uniform vec4 rem;uniform vec4 b[10];uniform vec4 bar;uniform vec3 top,mid,hor,fogC;uniform float casa;varying vec3 wp;varying float fz;
  float h2(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
  void main(){vec2 p=wp.xz;if(p.y>zc)discard;if(bar.w>.5&&length(p-bar.xy)<bar.z)discard;if(corteB>0.&&abs(p.x-bar.x)<bar.z*corteB&&p.y>bar.y)discard;
   // desvío de los dibujos por las ondas de cada cuerpo
   float ring=0.,foam=0.;for(int i=0;i<10;i++){if(b[i].z<=0.)continue;vec2 d=(p-b[i].xy)/vec2(b[i].z,b[i].w);float r=length(d),a=atan(d.y,d.x);float R=(r-1.)*min(b[i].z,b[i].w)*1.6;float w=.018*sin(a*5.+t*2.3+float(i))+.012*sin(a*9.-t*3.1);
     foam=max(foam,smoothstep(.075,.055,abs(R-.045+w)));                                              // espuma pegada al cuerpo
     float q=R-.10;float s=sin(q*26.-t*6.);ring=max(ring,smoothstep(.80,.92,s)*smoothstep(.95,.05,q)*step(0.,q)*(.75+.25*sin(a*3.+t+float(i)*2.)));}
   if(bar.w>.5){float R=length(p-bar.xy)-bar.z,a=atan(p.y-bar.y,p.x-bar.x);float w=.014*sin(a*7.+t*2.);foam=max(foam,smoothstep(.040,.026,abs(R-.055+w)));float q=R-.08;ring=max(ring,smoothstep(.82,.93,sin(q*24.-t*5.))*smoothstep(.7,.05,q)*step(0.,q));}
   // pendiente de las ondas
   vec2 g=amp*vec2(.046*cos(p.x*2.1+t*1.6+p.y*.7)+.053*cos(p.x*5.3-p.y*3.1+t*2.7),.049*cos(p.y*2.7-t*1.9+p.x*.5)-.031*cos(p.x*5.3-p.y*3.1+t*2.7));g+=.030*vec2(sin(p.x*9.+p.y*4.+t*2.),sin(p.y*11.-p.x*3.-t*1.7));
   vec3 n=normalize(vec3(-g.x*1.6,1.,-g.y*1.6)),v=normalize(wp-cameraPosition),r=reflect(v,n);float y=max(r.y,0.);vec3 cielo=mix(hor,mid,smoothstep(0.,.30,y));cielo=mix(cielo,top,smoothstep(.25,.9,y));
   float fr=pow(1.-max(dot(-v,n),0.),2.2);vec3 prof=mix(vec3(.150,.165,.085),vec3(.16,.42,.52),casa),med=mix(vec3(.265,.265,.140),vec3(.34,.64,.72),casa);float ban=smoothstep(-.02,.05,g.x+g.y*.8);vec3 c=mix(prof,med,.35+.45*ban);
   c=mix(c,cielo,clamp(fr*.62+.05,0.,.60));
   // brillos de dibujo: rayas onduladas
   float l=sin(p.y*7.5+1.9*sin(p.x*2.3+t*.8)+t*1.2)+.6*sin(p.x*3.1-p.y*2.+t*.7);float li=smoothstep(1.27,1.33,l)*smoothstep(12.,5.,fz);c=mix(c,vec3(.70,.74,.62),li*.42);float l2=sin(p.y*6.1-1.7*sin(p.x*2.7-t*.6)-t*.9+2.)+.5*sin(p.x*2.3+p.y*1.5);c=mix(c,vec3(.12,.14,.075),smoothstep(1.05,1.16,l2)*.45);
   // gotas de lluvia: aritos
   if(llu>0.){for(int k=0;k<2;k++){vec2 q=p*(k==0?2.6:3.4)+float(k)*7.3;vec2 ce=floor(q);float s=h2(ce+float(k)*3.),u=fract(t*1.15+s*7.);vec2 o=vec2(.3+.4*h2(ce+11.),.3+.4*h2(ce+23.));float d=length(q-ce-o);float a=smoothstep(.030,.010,abs(d-u*.24))*(1.-u)*(1.-u)*step(s,llu);c=mix(c,vec3(.84,.87,.80),a*.70*smoothstep(9.,3.,fz));}}
   if(rem.w>0.){vec2 d=p-rem.xy;float R=length(d),a=atan(d.y,d.x),q=R/rem.z,ho=min(1.,rem.w*1.6);float e=sin(a*3.+R*13.-t*9.+1.8*log(R+.05));
     c*=1.-.45*smoothstep(1.9,.9,q)*ho;                                                              // el embudo se oscurece
     float bra=smoothstep(.70,.76,e)*smoothstep(3.0,1.6,q)*smoothstep(.62,.80,q)*min(1.,rem.w*2.5);c=mix(c,vec3(.86,.86,.72),bra*.85);
     float bor=.86+.05*sin(a*5.-t*7.)+.03*sin(a*9.+t*5.);c=mix(c,vec3(.045,.055,.035),smoothstep(bor,bor-.05,q)*ho);        // garganta honda
     float hil=smoothstep(.80,.86,sin(a*2.+q*9.-t*11.))*smoothstep(bor-.04,bor-.10,q)*smoothstep(.30,.55,q);c=mix(c,vec3(.24,.27,.17),hil*ho);
     c=mix(c,vec3(0.),smoothstep(.55,.30,q)*ho);c=mix(c,vec3(.93,.92,.80),smoothstep(.055,.035,abs(q-bor-.05))*ho*.95);}
   c=mix(c,vec3(.70,.70,.55),ring*.55);c=mix(c,vec3(.90,.89,.76),foam*.92);c=mix(c,fogC,smoothstep(14.,60.,fz)*.6);c*=soc;gl_FragColor=vec4(c,1.);
#include <colorspace_fragment>
}`;
  G.aguas={};const mk=(name,x0,x1,z0,z1,nx,nzz)=>{const g=new THREE.PlaneGeometry(x1-x0,z1-z0,nx,nzz);g.rotateX(-Math.PI/2);g.translate((x0+x1)/2,0,(z0+z1)/2);const mt=new THREE.ShaderMaterial({side:THREE.DoubleSide,uniforms:{t:{value:0},lvl:{value:-60},amp:{value:1},llu:{value:.6},corteB:{value:0},soc:{value:1},zc:{value:99},casa:{value:name==='T'?1:0},rem:{value:new THREE.Vector4()},bar:{value:new THREE.Vector4()},b:{value:Array.from({length:10},()=>new THREE.Vector4())},top:skyU.top,mid:skyU.mid,hor:skyU.hor,fogC:{value:new THREE.Color('#8b98a2')}},vertexShader:VS,fragmentShader:FS});const m=new THREE.Mesh(g,mt);m.name='agua_'+name;m.frustumCulled=false;scene.add(m);G.aguas[name]=m;};
  mk('A',-1.40,1.40,K.A.z0-.02,3.7,110,330);mk('B',K.B.x0-.02,K.B.x1+.02,K.B.z0,3.7,80,170);mk('T',199.2,200.8,-.42,.42,4,4);{const g=new THREE.RingGeometry(.001,1,60,26,Math.PI,Math.PI);g.rotateX(Math.PI/2);g.scale(.815,1,.415);G.aguas.T.geometry=g;G.aguas.T.position.x=200;}
  // cara del agua en el corte (cristal): se escala a la altura del nivel. V=lados, VC=centro (se quita al cortar el barril)
  const mv=(o=.62)=>new THREE.ShaderMaterial({transparent:true,side:THREE.DoubleSide,depthWrite:false,uniforms:{t:{value:0},op:{value:o},alt:{value:1}},vertexShader:'varying vec3 wp;varying vec2 vu;void main(){vu=uv;vec4 q=modelMatrix*vec4(position,1.);wp=q.xyz;gl_Position=projectionMatrix*viewMatrix*q;}',fragmentShader:`uniform float t,op,alt;varying vec3 wp;varying vec2 vu;void main(){float d=(1.-vu.y)*alt;vec3 c=mix(vec3(.38,.42,.24),vec3(.13,.16,.09),smoothstep(0.,1.1,d));float l=smoothstep(.93,.99,sin(wp.x*5.+wp.y*9.+sin(wp.x*3.+t)*1.4+t*.6));c=mix(c,vec3(.62,.64,.44),l*.25);float s=smoothstep(.035,.02,d);c=mix(c,vec3(.88,.88,.74),s);gl_FragColor=vec4(c,mix(op,1.,s));
#include <colorspace_fragment>
}`});
  const cr=(name,x0,x1)=>{const g=new THREE.PlaneGeometry(x1-x0,1);g.translate((x0+x1)/2,.5,0);const m=new THREE.Mesh(g,mv());m.name='cristal_'+name;m.position.set(0,K.A.y,ZC+.002);m.renderOrder=4;scene.add(m);G['cris'+name]=m;return m;};cr('I',K.A.x0,-K.RB);cr('C',-K.RB,K.RB);cr('D',K.RB,K.A.x1);
  for(const s of [-1,1]){const g=new THREE.PlaneGeometry(ZC-.75,1);g.rotateY(Math.PI/2);g.translate(0,.5,0);const m=new THREE.Mesh(g,mv(.5));m.name='cristal_L'+s;m.position.set(s*K.RB,K.A.y,(ZC+.75)/2);m.renderOrder=3;scene.add(m);G['crisL'+(s>0?1:0)]=m;}}
 // ================= BAÑO DE CASA (X=200): bañera cortada por la mitad, con tapón, cadena y tubería =================
 {const X=200,A=v=>.60+.23*Math.pow(v,.7),B=v=>.30+.13*Math.pow(v,.7),Y0=.26,HT=.62;
  const o=OBJ('banera');{const nu=40,nv=14,ps=[],ix=[];for(let j=0;j<=nv;j++){const v=j/nv,q=Math.sin(Math.min(1,v*2.2)*Math.PI/2),a=A(v)*(.55+.45*q),b=B(v)*(.55+.45*q);for(let i=0;i<=nu;i++){const t=Math.PI+i/nu*Math.PI;ps.push(Math.cos(t)*a,Y0+HT*v,Math.sin(t)*b);if(i<nu&&j<nv){const k=j*(nu+1)+i;ix.push(k,k+1,k+nu+1,k+1,k+nu+2,k+nu+1);}}}
    for(const [d,m] of [[0,'esmal'],[.05,'esmal']]){const g=new THREE.BufferGeometry();const P=ps.slice();if(d)for(let i=0;i<P.length;i+=3){P[i]*=1.055;P[i+2]*=1.10;P[i+1]-=.03;}g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setIndex(d?ix.slice().reverse():ix);const q=g.toNonIndexed();q.computeVertexNormals();o.put(q,m);}
    // canto cortado (U) y borde enrollado
    const pr=[];for(let j=0;j<=nv;j++){const v=j/nv,q=Math.sin(Math.min(1,v*2.2)*Math.PI/2);pr.push([A(v)*(.55+.45*q),Y0+HT*v]);}const sh=new THREE.Shape();const L=[...pr.slice().reverse().map(([x,y])=>[-x,y]),...pr],O=[...pr.slice().reverse().map(([x,y])=>[x*1.055+.01,y-.035]),...pr.map(([x,y])=>[-x*1.055-.01,y-.035])];sh.moveTo(...L[0]);L.slice(1).forEach(p=>sh.lineTo(...p));O.forEach(p=>sh.lineTo(...p));sh.closePath();const h=new THREE.Path();h.moveTo(-.055,Y0-.05);h.lineTo(.055,Y0-.05);h.lineTo(.055,Y0+.02);h.lineTo(-.055,Y0+.02);h.closePath();const g=new THREE.ExtrudeGeometry(sh,{depth:.02,bevelEnabled:false});o.put(g,'toal');
    const t=new THREE.TorusGeometry(1,.04,10,40,Math.PI);t.rotateX(-Math.PI/2);const p=t.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i),r=Math.hypot(x,z),a=x/r,b=z/r;p.setX(i,a*(A(1)+.03)+(r-1)*a);p.setZ(i,b*(B(1)+.03)+(r-1)*b);p.setY(i,p.getY(i)+Y0+HT+.01);}t.computeVertexNormals();o.put(t,'esmal');
    for(const s of [-1,1])o.ell([s*.46,.13,-.14],[.09,.14,.09],'laton');
    // tubería cortada que baja y se va hacia la derecha (como el túnel)
    for(const s of [-1,1])o.bx([s*.075,.10,-.01],[.03,.30,.06],'tubo');o.bx([0,.10,-.05],[.13,.30,.02],'huec');o.cyl([.0,-.09,-.03],[1.9,-.30,-.03],.10,'tubo',.10,14);o.ell([0,-.07,-.03],[.12,.12,.10],'tubo');}
  o.fin(scene,[X,0,0]);
  {const pr=[];for(let j=0;j<=14;j++){const v=j/14,q=Math.sin(Math.min(1,v*2.2)*Math.PI/2);pr.push([A(v)*(.55+.45*q),Y0+HT*v]);}const sh=new THREE.Shape();sh.moveTo(-pr[0][0],pr[0][1]);pr.forEach(p=>sh.lineTo(p[0],p[1]));pr.slice().reverse().forEach(p=>sh.lineTo(-p[0],p[1]));const mt=new THREE.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{t:{value:0},lvl:{value:.7},rem:{value:0}},vertexShader:'varying vec3 wp;void main(){vec4 q=modelMatrix*vec4(position,1.);wp=q.xyz;gl_Position=projectionMatrix*viewMatrix*q;}',fragmentShader:`uniform float t,lvl,rem;varying vec3 wp;void main(){float x=wp.x-200.,h=lvl+.008*sin(x*14.+t*3.)-rem*exp(-x*x*60.)*.3;if(wp.y>h)discard;float d=h-wp.y;vec3 c=mix(vec3(.42,.74,.82),vec3(.20,.52,.66),smoothstep(0.,.5,d));float l=smoothstep(.93,.99,sin(x*16.+wp.y*22.+sin(x*9.+t)*1.4+t));c=mix(c,vec3(.8,.95,.98),l*.4);float s=smoothstep(.022,.012,d);gl_FragColor=vec4(mix(c,vec3(.95,.99,1.),s),mix(.62,1.,s));
#include <colorspace_fragment>
}`});const m=new THREE.Mesh(new THREE.ShapeGeometry(sh),mt);m.position.set(X,0,.012);m.name='cristal_T';m.renderOrder=4;scene.add(m);G.crisT=m;}
  const tp=OBJ('tapon');tp.cyl([0,-.035,0],[0,.03,0],.060,'gom',.082,20);tp.tor([0,.05,0],.026,.010,'laton',[0,0,0],6,14);tp.fin(scene,[X,Y0+.02,-.03]);
  const c=OBJ('bano');c.bx([X,1.6,-1.5],[7,4.6,.1],'azul97');c.box([X,1.18,-1.43],[7,.09,.06],'sueB');c.bx([X,-1.6,-.9],[7,2.9,1.5],'zocB');c.bx([X,-.16,-.9],[7,.06,1.6],'sueB');
  c.box([X+.62,2.05,-1.42],[1.0,1.15,.10],'esmal');c.box([X+.62,2.05,-1.38],[.84,1.0,.08],'chapaA');c.box([X+.62,2.05,-1.33],[.06,1.0,.05],'esmal');c.box([X+.62,2.05,-1.33],[.84,.06,.05],'esmal');
  c.cyl([X-1.05,1.62,-1.36],[X-.35,1.62,-1.36],.022,'laton');c.box([X-.70,1.30,-1.34],[.50,.70,.05],'toal',[0,0,0],.02);c.box([X-.70,1.08,-1.31],[.50,.08,.02],'esmal');
  c.cyl([X-.98,-.15,-.42],[X-.98,1.12,-.42],.032,'laton');c.cyl([X-.98,1.10,-.42],[X-.70,1.10,-.34],.032,'laton');c.cyl([X-.70,1.12,-.34],[X-.70,1.00,-.34],.034,'laton');for(const s of [-1,1])c.cyl([X-.98+s*.09,1.0,-.42],[X-.98+s*.09,1.07,-.42],.035,'esmal');c.fin();
  const b=OBJ('barquito');{const g=new THREE.BufferGeometry();const P=[[-.17,.07,0],[.17,.07,0],[0,-.03,.05],[0,-.03,-.05],[-.07,.02,.055],[.07,.02,.055]];const f=(a,b,c)=>[...a,...b,...c];const T=[-.20,.08,0],U=[.20,.08,0],M=[-.09,-.05,.0],N=[.09,-.05,.0],Q=[0,.03,.075],R=[0,.03,-.075],S=[0,.20,0],a=[-.08,.03,.0],d=[.08,.03,0];g.setAttribute('position',new THREE.Float32BufferAttribute([...f(T,M,Q),...f(M,N,Q),...f(N,U,Q),...f(T,R,M),...f(M,R,N),...f(N,R,U),...f(a,Q,S),...f(Q,d,S),...f(a,S,R),...f(R,S,d)],3));g.computeVertexNormals();b.put(g,'esmal');}b.fin(scene,[X+.45,0,-.2]);MAT.esmal.side=THREE.DoubleSide;}
 // ================= PLANTILLAS (obj3) =================
 {const T=(k,fn)=>{const o=OBJ('T_'+k);fn(o);o.fin(scene,[0,-60,0]);};
  T('terr',o=>o.rock([0,0,0],[.055,.045,.05],'tierra',[1,2,0]));T('terrG',o=>{o.rock([0,0,0],[.10,.08,.09],'tierraO',[1,2,0]);o.rock([.05,.03,.04],[.06,.05,.06],'tierra',[0,1,2]);});
  T('astilla',o=>{o.box([0,0,0],[.40,.045,.13],'tab97',[0,0,0],.008);o.cono([.20,-.02,.03],.03,.10,'tab97',4);});T('polv3',o=>{o.cyl([0,-.21,0],[0,0,0],.155,'polv',.185,16);o.cyl([0,0,0],[0,.21,0],.185,'polv',.155,16);for(const q of [-.14,.14])o.cyl([0,q-.018,0],[0,q+.018,0],.180,'hierN',.180,16);o.cyl([0,-.04,0],[0,.04,0],.192,'polvR',.192,16);});}
 return G;}
