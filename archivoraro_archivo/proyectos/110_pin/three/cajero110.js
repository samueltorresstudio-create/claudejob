// cajero110.js — EL BANCO Y SU CAJERO, en su punto (31-12-2026: ni caja lisa ni lleno de cosas): letrero, pantalla con UNA frase, teclado de números, ranura de tarjeta con luz verde y salida de billetes; pared de piedra, columnas y letrero BANCO.
// Billetes: de mentira («BANCO RARO»). Estados: cajeroTxt [líneas] · saca 0..1 (billetes asomando) · vuelan [[x,y,z,rx,ry,rz,(escala)],…] (billetes por el aire)
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
export function banco({T3,scene,tex,G,OBJ,ventana,mat,z=7,cj=-17}){
 const PI=Math.PI,B=new T3.Group();B.name='banco';scene.add(B);const ph=o=>new T3.MeshPhysicalMaterial(o),F='Inter, Arial Black, sans-serif';
 let s0=7;const rn=()=>(s0=(s0*16807)%2147483647)/2147483647,ra=(a,b)=>a+(b-a)*rn();
 const cep=(c,k)=>tex(512,512,(g,w,h)=>{g.fillStyle=c;g.fillRect(0,0,w,h);for(let i=0;i<900;i++){g.globalAlpha=ra(.02,.09);g.fillStyle=rn()<.5?'#fff':'#39424f';g.fillRect(k?0:rn()*w,k?rn()*h:0,k?w:ra(.6,2),k?ra(.6,2):h);}g.globalAlpha=1;},1);
 const ace=ph({color:'#dfe5ee',map:cep('#e6ebf2',1),metalness:.55,roughness:.34,envMapIntensity:1.2}),aceO=ph({color:'#8d97a6',map:cep('#dfe4ec',1),metalness:.6,roughness:.42}),azul=ph({color:'#1a55c8',roughness:.28,clearcoat:1,clearcoatRoughness:.10}),azO=ph({color:'#0d2c70',roughness:.35,clearcoat:.8}),neg=ph({color:'#14151c',roughness:.45}),negB=ph({color:'#0b0c12',roughness:.10,clearcoat:1}),bla=ph({color:'#ffffff',roughness:.5}),verL=ph({color:'#1fe07a',emissive:'#12ff7a',emissiveIntensity:1.6}),luz=ph({color:'#ffffff',emissive:'#dff0ff',emissiveIntensity:1.6}),ama=ph({color:'#ffc21a',roughness:.4,clearcoat:.6}),goma=ph({color:'#22232b',roughness:.8});
 const add=(g,m,p=[0,0,0],r=[0,0,0],par=B)=>{const q=new T3.Mesh(g,m);q.position.set(...p);q.rotation.set(...r);q.castShadow=q.receiveShadow=true;q.name='banco';par.add(q);return q;};
 const cb=(p,s,m,r=.02,rot)=>add(new RoundedBoxGeometry(...s,4,Math.min(r,Math.min(...s)*.45)),m,p,rot),ci=(p,r,l,m,rot=[PI/2,0,0],r1=r)=>add(new T3.CylinderGeometry(r,r1,l,28),m,p,rot);
 const car=(w,h,W,H,f,p,o={})=>{const t=tex(W,H,f,1);t.wrapS=t.wrapT=T3.ClampToEdgeWrapping;t.anisotropy=8;const m=o.luz?ph({color:'#000',emissive:'#fff',emissiveMap:t,emissiveIntensity:o.luz,roughness:.3}):ph({map:t,roughness:o.ru??.55,clearcoat:o.cc||0,transparent:!!o.tr,alphaTest:o.tr?.4:0,side:o.dob?T3.DoubleSide:T3.FrontSide});return add(o.g||new T3.PlaneGeometry(w,h),m,p,o.r);};
 const rr=(g,x,y,w,h,r)=>{g.beginPath();g.roundRect(x,y,w,h,r);},tx=(g,t,x,y,f,c,al='center',mw)=>{g.fillStyle=c;g.font=`900 ${f}px ${F}`;g.textAlign=al;g.textBaseline='middle';g.fillText(t,x,y,mw);};
 const casita=(g,x,y,k,c)=>{g.fillStyle=c;g.beginPath();g.moveTo(x-k,y-k*.30);g.lineTo(x,y-k);g.lineTo(x+k,y-k*.30);g.closePath();g.fill();for(const i of [-.68,-.23,.23,.68])g.fillRect(x+i*k-k*.10,y-k*.16,k*.20,k*.72);g.fillRect(x-k,y+k*.64,2*k,k*.24);};
 // ---------- FACHADA
 {const o=OBJ('bancoM',2),x=-19.5,x1=x+6;o.caja([x,3.0,z-4.6],[12,6,9],'ace');
  const pie=ph({map:tex(1024,1024,(g,w,h)=>{g.fillStyle='#a7a094';g.fillRect(0,0,w,h);const N=6,A=h/N;for(let j=0;j<N;j++)for(let i=-1;i<3;i++){const X=i*w/2+(j%2)*w/4,c=['#efe8db','#e7dfd0','#f4eee3','#e2d9c9'][(rn()*4)|0];g.fillStyle=c;g.fillRect(X+4,j*A+4,w/2-8,A-8);g.save();g.beginPath();g.rect(X+4,j*A+4,w/2-8,A-8);g.clip();for(let k=0;k<220;k++){g.globalAlpha=ra(.05,.22);g.fillStyle=rn()<.5?'#fff':'#a8987e';g.beginPath();g.ellipse(X+rn()*w/2,j*A+rn()*A,ra(1,9),ra(1,4),rn()*3,0,7);g.fill();}g.globalAlpha=.8;g.fillStyle='#fffdf7';g.fillRect(X+4,j*A+4,w/2-8,7);g.fillStyle='#b9ad99';g.fillRect(X+4,j*A+A-12,w/2-8,8);g.restore();}},1),roughness:.85});pie.map.wrapS=pie.map.wrapT=T3.RepeatWrapping;pie.map.repeat.set(12/3.2,6/3.2);pie.bumpMap=pie.map;pie.bumpScale=1.2;
  add(new T3.PlaneGeometry(12,6),pie,[x,3,z-.05]);{const m=pie.clone();m.map=pie.map.clone();m.map.repeat.set(9/3.2,6/3.2);m.map.needsUpdate=true;m.bumpMap=m.map;add(new T3.PlaneGeometry(9,6),m,[x+6.012,3,z-4.6],[0,PI/2,0]);}
  // ----- el edificio (01-01-2027, «mejora la estructura del banco»): zócalo, columnas, cornisa, frontón y tejado a dos aguas; por el lado, pilastras y ventanales en arco
  const cal=ph({color:'#f7f1e4',roughness:.62}),calS=ph({color:'#e4dac8',roughness:.7}),zoc=ph({color:'#8f8a88',roughness:.75}),cri=ph({color:'#3f7fae',roughness:.06,metalness:.25,clearcoat:1,envMapIntensity:1.7}),teja=ph({color:'#1d56c4',roughness:.42,metalness:.15,clearcoat:.35,clearcoatRoughness:.3}),oro=ph({color:'#ffc53a',roughness:.28,metalness:.75});
  const zc=z-4.6,YC=5.62,HF=2.25,AN=12.9;   // YC: donde acaban las columnas · HF: alto del frontón
  const tri=(w,h,d,m,p)=>{const f=new T3.Shape();f.moveTo(-w/2,0);f.lineTo(w/2,0);f.lineTo(0,h);f.closePath();return add(new T3.ExtrudeGeometry(f,{depth:d,bevelEnabled:false}),m,p);};
  cb([x,.34,z+.06],[12.3,.68,.28],zoc,.03);cb([x,.71,z+.08],[12.36,.09,.36],cal,.03);
  // friso, dentículos y cornisa, que dan la vuelta al lado
  for(const [y,h,v,m] of [[YC+.16,.32,.16,cal],[YC+.47,.34,.10,calS],[YC+.86,.16,.42,cal],[YC+1.0,.14,.54,cal]])cb([x,y,zc],[12+2*v,h,9+2*v],m,.03);
  for(let i=0;i<31;i++)cb([x-6+i*.4,YC+.71,z+.14],[.20,.16,.24],cal,.015);for(let i=0;i<23;i++)cb([x1+.14,YC+.71,z-.25-i*.4],[.24,.16,.20],cal,.015);
  // frontón con su moneda
  const Y0=YC+1.07,an=Math.atan2(HF,AN/2),La=Math.hypot(AN/2,HF);tri(AN-.5,HF-.10,.3,calS,[x,Y0,z-.22]);
  for(const q of [-1,1]){cb([x+q*AN/4,Y0+HF/2+.04,z+.16],[La+.12,.24,.72],cal,.04,[0,0,-q*an]);cb([x+q*AN/4,Y0+HF/2+.20,zc-.02],[La+.20,.12,10.2],teja,.03,[0,0,-q*an]);
   for(let i=0;i<15;i++){const w=new T3.Vector3(x+q*AN/4,Y0+HF/2+.29,z+.42-i*.69);cb([w.x,w.y,w.z],[La+.14,.09,.07],teja,.02,[0,0,-q*an]);}}
  for(const q of [-1,1])cb([x+q*6.12,Y0+.09,zc-.05],[.52,.26,9.5],cal,.03);   // tapa la rendija entre el tejado y la cornisa
  cb([x,Y0+HF+.30,zc-.02],[.34,.16,10.3],teja,.05);
  ci([x,Y0+.92,z+.12],.66,.16,oro);car(1.1,1.1,512,512,(g,w,h)=>{g.fillStyle='#f0a91e';g.fillRect(0,0,w,h);g.strokeStyle='#ffe28a';g.lineWidth=18;g.beginPath();g.arc(w/2,h/2,w*.43,0,7);g.stroke();tx(g,'€',w/2+8,h/2+20,360,'#b06a08');tx(g,'€',w/2,h/2+10,360,'#fff3c4');},[x,Y0+.92,z+.205],{g:new T3.CircleGeometry(.56,40),ru:.35,cc:.6});
  // columnas redondas de la fachada
  for(const q of [-13.86,-19.64,-22.82,-25.16]){cb([q,.42,z+.16],[.66,.84,.62],cal,.04);ci([q,.91,z+.16],.30,.14,cal,[0,0,0]);ci([q,3.1,z+.16],.215,4.4,cal,[0,0,0],.25);
   for(let k=-2;k<=2;k++){const A=k*.56;cb([q+Math.sin(A)*.225,3.1,z+.16+Math.cos(A)*.225],[.045,4.0,.035],calS,.012,[0,A,0]);}ci([q,5.28,z+.16],.30,.12,cal,[0,0,0],.22);cb([q,5.46,z+.16],[.64,.28,.60],cal,.04);}
  // ventanal en arco: marco, cristal, cruceta, clave y repisa
  const arco=(w,h)=>{const f=new T3.Shape(),r=w/2;f.moveTo(-r,0);f.lineTo(r,0);f.lineTo(r,h-r);f.absarc(0,h-r,r,0,PI,false);f.closePath();return f;};
  const vent=(p,ry,w,h)=>{const g=new T3.Group();g.position.set(...p);g.rotation.y=ry;B.add(g);const f=arco(w+.36,h+.18);const k=arco(w,h);f.holes.push(k);add(new T3.ExtrudeGeometry(f,{depth:.17,bevelEnabled:false,curveSegments:20}),cal,[0,0,0],[0,0,0],g);add(new T3.ShapeGeometry(k,20),cri,[0,0,.03],[0,0,0],g);
   const bx=(q,s,m=cal)=>add(new RoundedBoxGeometry(...s,2,.02),m,q,[0,0,0],g);bx([0,h/2,.07],[.07,h,.08]);bx([0,h-w/2,.07],[w,.08,.08]);bx([0,(h-w/2)/2,.07],[w,.06,.08]);bx([0,h+.08,.12],[.24,.40,.24]);bx([0,-.08,.14],[w+.62,.16,.34]);};
  // lado de la calle: zócalo, pilastras y cuatro ventanales
  cb([x1+.06,.34,zc],[.28,.68,9.1],zoc,.03);cb([x1+.08,.71,zc],[.36,.09,9.2],cal,.03);
  for(let i=0;i<5;i++){const q=z-.32-i*2.14;cb([x1+.10,3.1,q],[.22,4.9,.50],cal,.03);cb([x1+.14,.42,q],[.34,.84,.66],cal,.03);cb([x1+.14,5.46,q],[.34,.28,.66],cal,.03);if(i<4)vent([x1+.01,1.55,q-1.07],PI/2,1.05,2.95);}
  o.caja([x,-.045,z+1.8],[13.6,.10,3.7],'ace');
  // puerta de cristal y ventana
  for(const q of [-21.2]){o.box([q,1.55,z+.06],[2.6,3.1,.2],'ace3',undefined,.03);add(new T3.PlaneGeometry(2.3,2.9),ph({color:'#6fb2d8',roughness:.05,metalness:.2,clearcoat:1,envMapIntensity:1.8}),[q,1.5,z+.17]);o.caja([q,1.5,z+.18],[.08,2.9,.03],'ace3');for(const s of [-1,1])o.cyl([q+s*.14,1.05,z+.28],[q+s*.14,1.95,z+.28],.03,'ace2');}
  cb([-21.2,3.24,z+.16],[3.0,.26,.44],cal,.04);cb([-21.2,3.42,z+.20],[3.2,.12,.56],cal,.03);vent([-24,1.45,z+.01],0,1.15,3.0);
  o.fin();}
 // ---------- LETRAS «BANCO» en relieve sobre placa azul, con su dibujo
 cb([-17,4.72,z+.10],[4.55,1.22,.22],azul,.08);cb([-17,4.72,z+.06],[4.70,1.37,.16],ace,.08);car(4.3,1.04,1720,416,(g,w,h)=>{const q=g.createLinearGradient(0,0,0,h);q.addColorStop(0,'#2a6ce6');q.addColorStop(1,'#143f9e');g.fillStyle=q;g.fillRect(0,0,w,h);g.strokeStyle='#ffc93a';g.lineWidth=9;rr(g,22,22,w-44,h-44,40);g.stroke();for(const [d,c] of [[12,'#0a2360'],[0,'#ffffff']]){casita(g,235+d*.7,212+d,118,c==='#ffffff'?'#ffc93a':c);tx(g,'BANCO',1030+d*.8,222+d,300,c);}},[-17,4.72,z+.225],{cc:1,ru:.3});
 // ---------- EL CAJERO
 const n0=B.children.length;   // de aquí a la salida de billetes, el mueble entero va en G.cajeroM (pivote en el suelo): estado sc/rot/pos {cajeroM:[…]} para que tiemble y se hinche
 const P=z+.30;cb([cj,1.62,z+.10],[2.30,3.10,.34],ace,.10);cb([cj,1.64,z+.17],[2.10,2.90,.28],azul,.08);cb([cj,.20,z+.20],[2.22,.40,.44],aceO,.03);
 // rótulo luminoso
 cb([cj,2.80,P+.02],[1.96,.42,.16],neg,.05);car(1.86,.33,1488,264,(g,w,h)=>{const q=g.createLinearGradient(0,0,0,h);q.addColorStop(0,'#ffe07a');q.addColorStop(1,'#ffb21c');g.fillStyle=q;g.fillRect(0,0,w,h);tx(g,'CAJERO',w/2,142,232,'#123a86','center',w-120);},[cj,2.80,P+.103],{luz:.92});
 // visera con luz
 {const g=new T3.Shape();g.moveTo(0,0);g.lineTo(.62,-.10);g.lineTo(.64,-.02);g.lineTo(0,.16);const e=new T3.ExtrudeGeometry(g,{depth:2.36,bevelEnabled:true,bevelSize:.012,bevelThickness:.012,bevelSegments:2});add(e,azO,[cj+1.18,3.12,z+.06],[0,-PI/2,0]);cb([cj,3.055,z+.42],[1.9,.03,.10],luz,.01,[.16,0,0]);}
 // pantalla: marco hundido, cuatro botones a cada lado
 cb([cj-.17,1.99,P-.01],[1.46,1.08,.10],ace,.06);cb([cj-.17,1.99,P+.02],[1.30,.94,.09],negB,.04);const c=document.createElement('canvas');c.width=1000;c.height=720;const g=c.getContext('2d'),ct=new T3.CanvasTexture(c);ct.colorSpace=T3.SRGBColorSpace;ct.anisotropy=8;const pm=new T3.Mesh(new T3.PlaneGeometry(1.17,.84),new T3.MeshBasicMaterial({map:ct}));pm.position.set(cj-.17,1.99,P+.068);pm.name='pantalla';B.add(pm);
 let ult='';G.pant=(l,hh='22:47')=>{const k=hh+JSON.stringify(l);if(k===ult)return;ult=k;const W=1000,H=720,q=g.createLinearGradient(0,0,0,H);q.addColorStop(0,'#1c62d8');q.addColorStop(1,'#0a2468');g.fillStyle=q;g.fillRect(0,0,W,H);g.globalAlpha=.10;g.fillStyle='#fff';for(const [x,y,r] of [[860,250,280],[90,640,240]]){g.beginPath();g.arc(x,y,r,0,7);g.fill();}g.globalAlpha=1;l.forEach(([t,f,co],i)=>tx(g,t,W/2,H*(i+.52)/l.length,Math.min(f*1.65,310),co||'#fff','center',W-120));g.save();g.globalAlpha=.07;g.fillStyle='#fff';g.beginPath();g.moveTo(560,0);g.lineTo(820,0);g.lineTo(420,H);g.lineTo(160,H);g.fill();g.restore();ct.needsUpdate=true;};G.CJ=[cj,z];
 // ranura de tarjeta con luz verde
 const mx=cj+.80;
 cb([mx,1.99,P+.02],[.40,.26,.10],verL,.05);cb([mx,1.99,P+.045],[.34,.20,.10],neg,.04);cb([mx,1.99,P+.095],[.27,.034,.012],negB,.004);
 // repisa inclinada con teclado y visera del PIN
 {const R=.42,rp=new T3.Group();rp.position.set(cj,1.20,P+.20);rp.rotation.x=R;B.add(rp);const cc=(p,s,m,r=.02)=>add(new RoundedBoxGeometry(...s,4,Math.min(r,Math.min(...s)*.45)),m,p,[0,0,0],rp);cc([0,-.02,0],[2.08,.14,.56],ace,.05);cc([0,.055,.02],[1.96,.02,.46],aceO,.008);cc([0,.07,.02],[1.02,.03,.46],neg,.012);
  const tec=(t,col,x,zz,w)=>{cc([x,.095,zz],[w,.04,.090],col,.016);const te=tex(160,96,(g,W,H)=>{g.clearRect(0,0,W,H);tx(g,t,W/2,H*.54,96,col===ace?'#1c2230':'#fff','center',W-14);},1);const m=add(new T3.PlaneGeometry(w*.80,.082),ph({map:te,transparent:true,alphaTest:.35,roughness:.5}),[x,.1165,zz],[-PI/2,0,0],rp);m.castShadow=false;};
  const roj=ph({color:'#d8232a',roughness:.4}),nar=ph({color:'#e58a00',roughness:.4}),ver=ph({color:'#119a4e',roughness:.4});['1','2','3','4','5','6','7','8','9','','0',''].forEach((t,i)=>tec(t,ace,-.36+(i%3)*.19,-.145+((i/3)|0)*.110,.165));[roj,nar,ver].forEach((m,i)=>tec('',m,.30,-.145+i*.110,.24));}
 // salida de billetes, con los billetes asomando
 cb([cj,.76,P+.02],[1.30,.30,.12],ace,.05);cb([cj,.76,P+.07],[1.12,.17,.08],verL,.04);cb([cj,.76,P+.085],[1.07,.13,.09],neg,.03);
 // ---------- BILLETES de mentira
 const bT=tex(1024,560,(g,w,h)=>{const q=g.createLinearGradient(0,0,w,h);q.addColorStop(0,'#ffc27a');q.addColorStop(.5,'#ffe3b8');q.addColorStop(1,'#f79a3c');g.fillStyle=q;g.fillRect(0,0,w,h);g.strokeStyle='#d9731a';for(let k=0;k<26;k++){g.globalAlpha=.32;g.lineWidth=2.5;g.beginPath();for(let x=0;x<=w;x+=8){const y=h/2+Math.sin(x*.012+k*.24)*(40+k*8)*Math.cos(k*.5+x*.004);x?g.lineTo(x,y):g.moveTo(x,y);}g.stroke();}g.globalAlpha=1;g.strokeStyle='#b4540c';g.lineWidth=12;g.strokeRect(22,22,w-44,h-44);g.lineWidth=3;g.strokeRect(38,38,w-76,h-76);g.fillStyle='rgba(180,84,12,.22)';g.beginPath();g.arc(610,300,185,0,7);g.fill();g.fillStyle='#b4540c';g.save();g.translate(610,300);casita(g,0,0,128,'#a4480a');g.restore();tx(g,'50',235,190,220,'#a4480a');tx(g,'50',890,455,120,'#a4480a');tx(g,'BANCO RARO',235,455,56,'#a4480a','center',330);const s=g.createLinearGradient(0,0,0,h);['#dfe9f2','#ffd0e6','#cfe8ff','#d8ffe0','#fff3c0','#dfe9f2'].forEach((c,i)=>s.addColorStop(i/5,c));g.fillStyle=s;g.fillRect(800,40,62,h-80);g.fillStyle='rgba(120,120,150,.6)';for(let i=0;i<6;i++){g.beginPath();g.arc(831,90+i*76,17,0,7);g.fill();}},1);
 const bM=ph({map:bT,roughness:.7,side:T3.DoubleSide}),bG=(k,l=.46)=>{const e=new T3.PlaneGeometry(l,l*.547,16,6),p=e.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i)/l,y=p.getY(i)/l;p.setZ(i,l*(k*Math.sin(x*5)+k*.6*y*x*4));}e.computeVertexNormals();return e;};G.billete={bM,bG};
 const sa=new T3.Group();sa.name='saca';sa.position.set(cj,.765,P+.14);B.add(sa);for(let i=0;i<7;i++){const m=add(bG(.02+.012*(i%3),.62),bM,[-.10+i*.030,-.03+i*.012,.10+.02*(i%2)],[-PI/2+.30+(i-3)*.03,0,(i-3)*.07],sa);m.name='saca';}G.saca=sa;
 {const M=new T3.Group();M.name='bancoCaj';M.position.set(cj,0,z);for(const q of B.children.slice(n0)){q.position.x-=cj;q.position.z-=z;M.add(q);}B.add(M);G.cajeroM=M;}
 const vu=new T3.Group();vu.name='vuelan';scene.add(vu);G.vuelan=L=>{vu.clear();(L||[]).forEach(([x,y,zz,a,b,d,k=1],i)=>{const m=new T3.Mesh(bG(.05+.03*(i%3),.40),bM);m.position.set(x,y,zz);m.rotation.set(a,b,d);m.scale.setScalar(k);m.castShadow=true;m.name='vuelan';vu.add(m);});};
 return B;}
