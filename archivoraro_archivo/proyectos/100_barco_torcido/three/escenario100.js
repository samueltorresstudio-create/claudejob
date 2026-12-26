import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
import {mergeGeometries,mergeVertices} from 'three/addons/utils/BufferGeometryUtils.js';
// escenario100.js — EL BARCO TORCIDO. UN solo mundo: nuestro barco (G.barco, cortado por z=0 como una casa de muñecas; la cámara mira hacia -z), el mar (y=0) y,
// a unos 150 m, el acorazado enemigo (G.enemigo). Aparte, X2=1000: los dos jardines del «Verás».
// COORDENADAS DEL BARCO: origen en la línea de flotación; x a la derecha (enemigo), y arriba, z hacia la cámara. TODO lo del barco cuelga de G.barco, que gira en z.
//   bodega: suelo y=-1.55, techo 1.35 (pared de hierro en x=.35) · sala: suelo 1.50, techo 3.80 · cubierta: y=3.95 · fondo de las salas z=-3.2
// estado: escora (grados, baja la izquierda) · hunde (m) · agua (altura del agua de la bodega, en el MUNDO; null = seca) · raya 0..1 · lamp (balanceo, grados) · canon (elevación, grados)
//   retro (m) · chim 1/0 · pared 0/1 (rota por el piano) · rueda (rad) · puerta (grados) · entero 1 = barco cerrado, para verlo desde fuera · corte 0 = mar entero también delante
//   curv (curva del mar) · mesa 0/1 (rota) · agujero 0/1 · partido (grados de cada mitad) · hundeE (m)
export function construir({THREE,scene,MAT,GRAD,inkM,inkThin,inkDe,boxUV,terT,tex,blot,grain,nz,nz2,ss,rnd}){
 const V=(x,y,z)=>new THREE.Vector3(x,y,z),G={},sm=ss,PI=Math.PI,X2=1000,RAD=PI/180;G.X2=X2;
 const maderaT=(cols,vet)=>tex(512,512,(g,w,h)=>{g.fillStyle=cols[0];g.fillRect(0,0,w,h);grain(g,w,h,20,cols.slice(1),false,vet);},.7);
 // tablas pintadas: juntas verticales u horizontales limpias
 const tablasT=(base,junta,luz,n,vert,rep)=>tex(512,512,(g,w,h)=>{g.fillStyle=base;g.fillRect(0,0,w,h);for(let i=0;i<n;i++){const a=i*w/n;g.fillStyle=i%3===1?luz:base;if(vert)g.fillRect(a,0,w/n,h);else g.fillRect(0,a,w,h/n);}grain(g,w,h,10,[junta],vert,.16);g.fillStyle=junta;for(let i=0;i<n;i++){const a=i*w/n;if(vert)g.fillRect(a,0,5,h);else g.fillRect(0,a,w,5);}},rep);
 const chapaT=(base,osc,luz,rep=.5)=>tex(512,512,(g,w,h)=>{g.fillStyle=base;g.fillRect(0,0,w,h);blot(g,w,h,9,[osc,luz],40,110,.13);g.strokeStyle=osc;g.lineWidth=5;g.globalAlpha=.75;for(const y of [2,258]){g.beginPath();g.moveTo(0,y);g.lineTo(w,y);g.stroke();}for(const [x,y] of [[2,0],[258,256]]){g.beginPath();g.moveTo(x,y);g.lineTo(x,y+256);g.stroke();}g.globalAlpha=1;for(const y of [22,234,278,490])for(let x=30;x<w;x+=64){g.fillStyle=osc;g.beginPath();g.arc(x,y+2,6,0,7);g.fill();g.fillStyle=luz;g.beginPath();g.arc(x-1,y,4.4,0,7);g.fill();}},rep);
 Object.assign(MAT,{
  casR:{map:chapaT('#a8513d','#7c3829','#c26d56')},casB:{map:chapaT('#e2d3b0','#b39f78','#f3e8cc')},corR:{color:0x8a3d2e},corB:{color:0xc9b083},bod:{map:chapaT('#a3b1a2','#7b8b7e','#bccabb')},bodS:{map:chapaT('#b3b092','#8c8a6e','#cac7a9')},mamp:{map:chapaT('#86999b','#62757a','#a5b6b7')},
  sueB:{map:tablasT('#8a6a48','#5e452c','#9a7852',5,false,.6)},sueS:{map:tablasT('#b07a48','#7c5230','#bf8a56',6,false,.6)},cub:{map:tablasT('#cda671','#96734a','#dab784',7,false,.6)},corM:{color:0x9c6a3c},corC:{color:0xb98f5a},
  parS:{map:tablasT('#86a89c','#648579','#91b2a6',8,true,.62)},zoc:{map:tablasT('#8a5a3a','#5f3a24','#97673f',8,true,.62)},list:{color:0x6d4329},cre:{color:0xf0e4c6},
  roj:{color:0xd0392c,emissive:0x3a0804,emissiveIntensity:.35},rojO:{color:0x9c2a20},hie:{color:0x565c60},hieC:{color:0x858d90},hieO:{color:0x33373a},lat:{color:0xd9a441},latO:{color:0xa87628},cob:{color:0xb8703f},neg:{color:0x1b1a1f},gom:{color:0x2c2a2e},carb:{color:0x2b2a31},carb2:{color:0x3d3c46},
  can:{color:0x7d9390},canC:{color:0x97aca6},canO:{color:0x566a69},chi:{color:0xd99a3c},chiB:{color:0xf0e4c6},chiN:{color:0x2f2c30},mad:{map:maderaT(['#a06a3e','#7c4d2a','#b88050'],.5)},madO:{map:maderaT(['#6e4427','#4f2e18','#855634'],.5)},pia:{color:0x4a2a1c},piaC:{color:0x6b3f2a},tec:{color:0xf6f0dc},sal:{color:0xe5633a},cuerda:{color:0xd9bd84},cri:{color:0xbfe0e6,emissive:0x3a6a78,emissiveIntensity:.35},luz1:{color:0xfff0b8,emissive:0xffc458,emissiveIntensity:1.3},pan:{color:0x2f7f7a},panC:{color:0x47a096},blan:{color:0xe4ecf4,emissive:0xdfe8f2,emissiveIntensity:.8},colr:{color:0xb9d0d8},colr2:{color:0xc85a4a},
  eC:{map:chapaT('#66798c','#4a5b6d','#8093a5',.22)},eR:{color:0x3b3440},eT:{color:0x73879a},eT2:{color:0x5a6d80},eO:{color:0x44566a},eL:{color:0x93a5b5},eD:{map:tablasT('#c9c2b0','#9f9885','#d6d0c0',10,false,.4)},eNeg:{color:0x20252e},eVen:{color:0xffe9a8,emissive:0xffc860,emissiveIntensity:.7},ePuro:{color:0xe9edf0},
  mant:{color:0xfdfaf2,emissive:0x44423c,emissiveIntensity:.35,side:THREE.DoubleSide},rosa:{color:0xe58a9a},nata:{color:0xfff3dc},choc:{color:0x7a4a30},porc:{color:0xf7f7f2},porA:{color:0x5a83b4},somR:{color:0xd8483a,side:THREE.DoubleSide},somB:{color:0xfbf3e0,side:THREE.DoubleSide},
  bro:{color:0xd19a45},broO:{color:0x9c6a26},acP:{color:0x5e666d},acPC:{color:0x8d979d},espP:{color:0xf4fbf8},
  cesp:{map:tex(512,512,(g,w,h)=>{for(let i=0;i<4;i++){g.fillStyle=i%2?'#86a850':'#93b45b';g.fillRect(i*w/4,0,w/4,h);}for(let i=0;i<260;i++){g.strokeStyle=i%2?'#749644':'#a3c26c';g.globalAlpha=.6;g.lineWidth=2.5;const x=rnd()*w,y=rnd()*h;g.beginPath();g.moveTo(x,y);g.lineTo(x+rnd()*6-3,y-9);g.stroke();}g.globalAlpha=1;},.25)},seto1:{color:0x5f8f48},seto2b:{color:0x78a558},val:{color:0xfaf5e6},casV1:{color:0xf0c98a},casV2:{color:0x9cc0c4},tej1:{color:0xb4553e},tej2:{color:0x5d6f86},pue1:{color:0x3f7a72},ven1:{color:0x8fb9cc},flo1:{color:0xe4574a},flo2:{color:0xf4c24a},tier:{color:0x85603f},tumR:{color:0xe0704a},tron1:{color:0x7a5236}});
 function OBJ(name,ink=1,o={}){const by={};const put=(g,m)=>{g=g.index?g.toNonIndexed():g;for(const k of Object.keys(g.attributes))if(k!=='position'&&k!=='normal')g.deleteAttribute(k);(by[m]=by[m]||[]).push(g);return A;};
  const M=(c,r=[0,0,0])=>new THREE.Matrix4().compose(V(...c),new THREE.Quaternion().setFromEuler(new THREE.Euler(...r)),V(1,1,1));
  const A={put,
   box(c,s,m,r,bev=.02){const b=Math.min(bev,Math.min(...s)*.35);return put(new RoundedBoxGeometry(s[0],s[1],s[2],2,b).applyMatrix4(M(c,r)),m);},
   cyl(a,b,r,m,r1=r,seg=14){const p=V(...a),q=V(...b),d=q.clone().sub(p),L=d.length();const g=new THREE.CylinderGeometry(r1,r,L,seg);g.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(V(0,1,0),d.normalize()));const c=p.add(q).multiplyScalar(.5);g.translate(c.x,c.y,c.z);return put(g,m);},
   ell(c,s,m,r=[0,0,0],n=12){const g=new THREE.SphereGeometry(1,n,Math.round(n*.7));g.scale(...s);return put(g.applyMatrix4(M(c,r)),m);},
   rock(c,s,m,r=[0,0,0]){const g=new THREE.DodecahedronGeometry(1,0);g.scale(...s);return put(g.applyMatrix4(M(c,r)),m);},
   tor(c,R,t,m,r=[0,0,0],arc=6.2832,seg=28){return put(new THREE.TorusGeometry(R,t,8,seg,arc).applyMatrix4(M(c,r)),m);},
   cono(c,r,h,m,seg=12){const g=new THREE.ConeGeometry(r,h,seg);g.translate(c[0],c[1]+h/2,c[2]);return put(g,m);},
   pris(P,d,c,m,r=[0,0,0],H=[]){const sh=new THREE.Shape();P.forEach(([x,y],i)=>i?sh.lineTo(x,y):sh.moveTo(x,y));sh.closePath();for(const h of H){const q=new THREE.Path();h.forEach(([x,y],i)=>i?q.lineTo(x,y):q.moveTo(x,y));q.closePath();sh.holes.push(q);}const g=new THREE.ExtrudeGeometry(sh,{depth:d,bevelEnabled:false});g.translate(0,0,-d/2);return put(g.applyMatrix4(M(c,r)),m);},
   torno(P,c,m,r=[0,0,0],seg=20){const g=new THREE.LatheGeometry(P.map(([x,y])=>new THREE.Vector2(x,y)),seg);return put(g.applyMatrix4(M(c,r)),m);},
   tubo(P,r,m,seg=40){return put(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(P.map(p=>V(...p))),seg,r,8),m);},
   fin(parent=scene,pos){const gr=new THREE.Group();gr.name=name;for(const m in by){const g=mergeGeometries(by[m]);const d=MAT[m]||(console.error('MAT?',m),{color:0xff00ff});if(d.map)boxUV(g,(d.map.userData.rep)||1);
     const mt=new THREE.MeshToonMaterial(Object.assign({color:0xffffff,gradientMap:GRAD},d));const me=new THREE.Mesh(g,mt);me.name=name;me.castShadow=o.sh!==0;me.receiveShadow=true;gr.add(me);
     if(ink){let k=g.clone();['normal','uv'].forEach(a=>k.attributes[a]&&k.deleteAttribute(a));k=mergeVertices(k,1e-3);k.computeVertexNormals();const h=new THREE.Mesh(k,inkDe(d,ink===2));h.name=name+'_t';h.castShadow=h.receiveShadow=false;gr.add(h);}}
    if(pos)gr.position.set(...pos);parent.add(gr);G[name]=gr;return gr;}};return A;}

 // ================= NUESTRO BARCO =================
 const B=new THREE.Group();B.name='barco';scene.add(B);G.barco=B;
 const hw=y=>y>-.55?3.62+.03*(y+.55):2.5+1.12*Math.sqrt(Math.max(0,1-((-.55-y)/1.25)**2)),TH=.20,ZF=-3.3;G.hw=hw;
 const lado=(s,y0,y1,n,off)=>[...Array(n+1)].map((_,i)=>{const y=y0+(y1-y0)*i/n;return [s*(hw(y)-off),y];});
 const PR=(o,P,m,mc,z0=ZF,z1=0,H=[])=>{o.pris(P,z1-z0,[0,0,(z0+z1)/2],m,[0,0,0],H);if(mc)o.pris(P,.03,[0,0,z1+.016],mc,[0,0,0],H);};   // pieza del casco + su cara cortada
 {const h=OBJ('casco');
  const U=[...lado(-1,0,-1.8,14,0),...lado(1,-1.8,0,14,0),...lado(1,0,-1.55,12,TH),...lado(-1,-1.55,0,12,TH)];PR(h,U,'casR','corR');
  for(const s of [-1,1])PR(h,[[s*hw(0),0],[s*hw(1.52),1.52],[s*(hw(1.52)-TH),1.52],[s*(hw(0)-TH),0]],'casB','corB');
  PR(h,[[hw(1.52),1.52],[hw(3.95),3.95],[hw(3.95)-TH,3.95],[hw(1.52)-TH,1.52]],'casB','corB');
  PR(h,[[-hw(3.34),3.34],[-hw(3.95),3.95],[-hw(3.95)+TH,3.95],[-hw(3.34)+TH,3.34]],'casB','corB');PR(h,[[-hw(1.52),1.52],[-hw(3.34),3.34],[-hw(3.34)+TH,3.34],[-hw(1.52)+TH,1.52]],'casB',null,ZF,-2.5);
  // suelos
  h.box([0,-1.50,-1.62],[6.5,.10,3.2],'sueB');h.box([0,-1.50,.005],[6.45,.10,.05],'corM');
  h.box([.55,1.425,-1.62],[5.75,.15,3.24],'sueS');h.box([-2.87,1.425,-.95],[1.16,.15,1.90],'sueS');h.box([-3.32,1.425,-2.5],[.24,.15,1.4],'sueS');h.box([0,1.425,.01],[6.86,.15,.05],'corM');
  h.box([0,3.875,-1.65],[7.12,.15,3.3],'cub');h.box([0,3.875,.01],[7.12,.15,.05],'corC');for(const s of [-1,1])h.box([s*3.70,3.98,-1.65],[.16,.12,3.34],'list');
  for(const x of [-2.6,-1.0,.6,2.2])h.box([x,3.72,-1.6],[.14,.16,3.1],'madO');for(const x of [-1.0,1.0,2.4])h.box([x,1.28,-1.6],[.12,.15,3.1],'hie');
  // remiendos remachados del casco: se ven en la cara cortada y desde fuera
  h.fin(B);}
 {const p=OBJ('pan_i');PR(p,[[-hw(1.52),1.52],[-hw(3.34),3.34],[-hw(3.34)+TH,3.34],[-hw(1.52)+TH,1.52]],'casB','corB',-2.5,0);p.fin(B);
  const r=OBJ('pan_r');const S=[[1.50,.18],[1.50,.34],[1.5,.10],[1.5,.42],[1.5,.2]];for(let i=0;i<5;i++){const z=-.25-i*.5,a=S[i][1],b=[.30,.12,.36,.16,.28][i];for(const [y0,k] of [[1.50,a],[3.36,-b]]){r.pris([[-.12,0],[.12,0],[.05,k*.6],[-.02,k],[-.09,k*.5]],.5,[-hw(y0)+.1,y0,z],'casB');}}
  for(const [y,z,a] of [[1.95,-2.42,.5],[2.4,-2.40,-.3],[2.9,-2.42,.4]])r.box([-hw(y)+.1,y,z],[.12,.40,.34],'casB',[a,0,0]);r.fin(B);}
 // mamparo del fondo de la bodega, con el boquete de un cañonazo por el que se ve el mar
 const BO=[-.54,.50],boq=[...Array(26)].map((_,i)=>{const a=i/26*2*PI,r=(i%2?.66:.57)*(1+.08*Math.sin(i*2.7)+.04*Math.sin(i*5));return [Math.min(.27,BO[0]+Math.cos(a)*r*1.22),BO[1]+Math.sin(a)*r*.98];});G.boq=boq;G.BO=BO;
 {const m=OBJ('fondo_b'),dent=[...lado(-1,1.35,-1.5,14,.1),...lado(1,-1.5,1.35,14,.1)];
  m.pris(dent.map(([x,y])=>[Math.min(x,.35),y]),.10,[0,0,-3.24],'bod',[0,0,0],[boq]);m.pris([[.35,1.35],[.35,-1.5],...lado(1,-1.5,1.35,14,.1)],.10,[0,0,-3.24],'bodS');
  {const g=k=>boq.map(([x,y],i)=>[Math.min(.28,BO[0]+(x-BO[0])*k*(1+(i%2?.05:.0))),BO[1]+(y-BO[1])*k*(1+(i%2?.05:.0))]);m.pris(g(1.15),.035,[0,0,-3.175],'hieC',[0,0,0],[boq]);}   // chapa reventada alrededor del boquete
  for(const x of [-3.0,-1.9,1.4,2.6])m.box([x,-.1,-3.14],[.13,2.8,.12],'hie');
  // pared de hierro con su puerta cerrada
  m.box([.35,-.08,-1.62],[.12,2.86,3.22],'mamp');m.box([.35,-.08,.01],[.13,2.86,.05],'hieO');
  m.box([.27,-.50,-1.75],[.09,1.95,1.05],'hieC',undefined,.12);m.box([.23,-.50,-1.75],[.06,1.70,.82],'pan',undefined,.12);m.tor([.16,-.45,-1.75],.21,.035,'lat',[0,PI/2,0]);for(let i=0;i<3;i++)m.cyl([.16,-.45+.2*Math.cos(i*2.09),-1.75+.2*Math.sin(i*2.09)],[.16,-.45-.02,-1.75],.025,'lat');
  for(const y of [-1.2,.2])for(const z of [-2.3,-1.2])m.box([.20,y,z],[.08,.10,.22],'hieO');
  m.fin(B);}
 // tubería con llave: la rueda roja enorme (gira: estado.rueda) y la boca por donde entra el mar
 {const t=OBJ('tuberia');const x=-1.55,z=-2.45;t.cyl([-3.5,-.72,z],[x-.18,-.72,z],.24,'cob',.24,20);t.cyl([x-.28,-.72,z],[x+.28,-.72,z],.36,'hie',.36,22);for(const s of [-1,1])t.cyl([x+s*.30,-.72,z],[x+s*.40,-.72,z],.42,'hieC',.42,22);for(const s of [-1,1])for(let i=0;i<8;i++){const a=i/8*2*PI;t.ell([x+s*.41,-.72+.35*Math.cos(a),z+.35*Math.sin(a)],[.035,.045,.045],'latO');}
  t.cyl([x+.38,-.72,z],[x+.60,-.72,z],.24,'cob',.24,20);t.tubo([[x+.56,-.72,z],[x+.90,-.72,z],[x+1.10,-.72,z+.12],[x+1.16,-.72,z+.36],[x+1.16,-.72,z+.62]],.235,'cob',26);t.cyl([-3.1,-.72,z],[-3.0,-.72,z],.40,'hieC',.40,20);
  t.cyl([x+1.16,-.72,z+.58],[x+1.16,-.72,z+.74],.35,'hieC',.35,24);t.cyl([x+1.16,-.72,z+.74],[x+1.16,-.72,z+.755],.245,'neg',.245,24);t.tor([x+1.16,-.72,z+.745],.265,.035,'latO');for(let i=0;i<8;i++){const a=i/8*2*PI+.39;t.ell([x+1.16+.31*Math.cos(a),-.72+.31*Math.sin(a),z+.745],[.03,.03,.02],'latO');}G.TUB=[x+1.16,-.72,z+.76];
  t.cyl([x,-.72,z],[x,-.72,z+.75],.075,'hieC');t.cyl([x,-.72,z+.30],[x,-.72,z+.52],.16,'lat',.12,16);t.fin(B);
  const r=OBJ('rueda');r.tor([0,0,0],.62,.075,'roj',[0,0,0],6.2832,40);r.tor([0,0,0],.17,.05,'roj');r.cyl([0,0,-.09],[0,0,.10],.12,'rojO',.10,16);r.ell([0,0,.11],[.07,.07,.05],'lat');for(let i=0;i<5;i++){const a=i/5*2*PI+.3;r.cyl([Math.cos(a)*.13,Math.sin(a)*.13,0],[Math.cos(a)*.60,Math.sin(a)*.60,0],.045,'roj');}
  r.tor([0,0,.028],.62,.05,'tumR',[0,0,0],6.2832,40);r.fin(B,[x,-.72,z+.78]);G.RUE=[x,-.72,z+.78,.62];
  const k=OBJ('rueda_rota');k.tor([0,0,0],.62,.075,'roj',[0,0,.2],4.9,34);k.tor([0,0,0],.17,.05,'roj');k.cyl([0,0,-.09],[0,0,.10],.12,'rojO',.10,16);for(let i=0;i<5;i++){const a=i/5*2*PI+.3,l=i===4?.34:.60;k.cyl([Math.cos(a)*.13,Math.sin(a)*.13,0],[Math.cos(a)*l,Math.sin(a)*l,0],.045,'roj');}k.fin(scene,[0,-60,0]);}
 // escalera de barco: del suelo de la bodega a la escotilla (x -2.05…-3.0, al fondo)
 {const e=OBJ('escala');for(const s of [-1,1])e.box([-2.52+s*.40,-.04,-2.45],[.07,3.35,.14],'mad',[-.36,0,0]);for(let i=0;i<9;i++){const u=(i+.6)/9;e.box([-2.52,-1.5+3.0*u,-1.85-1.12*u],[.78,.05,.22],'mad');}e.fin(B);
  const c=OBJ('escotilla');for(const [x,z,a,b] of [[-2.52,-1.86,1.12,.08],[-2.52,-3.10,1.12,.08],[-1.98,-2.48,.08,1.3],[-3.06,-2.48,.08,1.3]])c.box([x,1.54,z],[a,.12,b],'list');c.fin(B);}
 // bodega seca: proyectiles en su estante y el carbón tras un tablón
 {const p=OBJ('municion');for(let j=0;j<2;j++)for(let i=0;i<4;i++){const x=.85+i*.44+(j?.2:0),z=-2.75+j*.5;p.cyl([x,-1.45,z],[x,-.62,z],.19,'lat',.19,18);p.torno([[.19,0],[.18,.16],[.13,.36],[.05,.52],[0,.55]],[x,-.62,z],'hie',[0,0,0],18);p.tor([x,-1.05,z],.19,.02,'latO',[PI/2,0,0]);p.tor([x,-.64,z],.19,.022,'roj',[PI/2,0,0]);}
  for(const z of [-2.02])p.box([1.55,-1.02,z],[2.15,.12,.07],'madO');for(const x of [.52,2.62])p.box([x,-1.12,-2.35],[.08,.80,.75],'madO');
  p.box([2.05,-1.22,-.55],[1.9,.52,.07],'madO');for(let i=0;i<34;i++){const a=(i*.618)%1,b=(i*.377)%1,x=1.25+1.55*a,z=-1.35+.72*b;p.rock([x,-1.36+.44*Math.sin(PI*a)*(1-.3*b)+.05*(i%3),z],[.17,.13,.16],i%3?'carb':'carb2',[i,i*2,i*.7]);}
  p.fin(B);
  const f=OBJ('farol_b');f.cyl([0,0,0],[0,-.18,0],.015,'hieO');f.cyl([0,-.18,0],[0,-.24,0],.11,'hieO',.06,14);f.cyl([0,-.24,0],[0,-.46,0],.085,'luz1',.085,14);f.cyl([0,-.46,0],[0,-.51,0],.11,'hieO',.11,14);f.fin(B,[1.75,1.22,-1.9]);}
 // sala de oficiales
 {const w=OBJ('fondo_s'),yb=[2.95],OJ=[-2.45,2.78,.36],circ=(r,n=28)=>[...Array(n)].map((_,i)=>[OJ[0]+Math.cos(i/n*2*PI)*r,OJ[1]+Math.sin(i/n*2*PI)*r]);G.OJ=OJ;
  w.pris([[-3.5,2.32],[3.5,2.32],[3.5,3.80],[-3.5,3.80]],.10,[0,0,-3.24],'parS',[0,0,0],[circ(OJ[2])]);w.pris([[-3.5,1.5],[3.5,1.5],[3.5,2.32],[-3.5,2.32]],.12,[0,0,-3.23],'zoc');w.box([0,2.34,-3.15],[6.95,.09,.08],'list');w.box([0,1.57,-3.15],[6.95,.14,.06],'list');w.box([0,3.74,-3.16],[6.95,.10,.06],'list');
  w.tor([OJ[0],OJ[1],-3.17],OJ[2]+.03,.065,'lat',[0,0,0],6.2832,32);for(let i=0;i<8;i++){const a=i/8*2*PI;w.ell([OJ[0]+Math.cos(a)*.40,OJ[1]+Math.sin(a)*.40,-3.10],[.03,.03,.03],'latO');}
  // cuadro torcido con un barquito y salvavidas
  w.box([2.55,3.12,-3.14],[.95,.66,.05],'latO');w.box([2.55,3.12,-3.11],[.80,.52,.03],'colr');w.pris([[-.26,0],[.26,0],[.18,-.11],[-.18,-.11]],.02,[2.55,3.06,-3.085],'tej1');w.pris([[-.02,.02],[.2,.02],[-.02,.24]],.02,[2.55,3.06,-3.085],'cre');
  // marco de la puerta
  for(const s of [-1,1])w.box([1.42+s*.47,2.42,-3.13],[.11,1.86,.12],'list');w.box([1.42,3.36,-3.13],[1.08,.12,.13],'list');w.box([1.42,2.42,-3.17],[.84,1.80,.03],'hieO');w.fin(B);
  const d=OBJ('puerta');d.box([.42,0,0],[.82,1.78,.07],'mad',undefined,.02);d.box([.42,.42,.04],[.56,.62,.03],'madO',undefined,.02);d.box([.42,-.44,.04],[.56,.72,.03],'madO',undefined,.02);d.ell([.72,.10,.10],[.075,.075,.075],'lat');d.cyl([.72,.10,.03],[.72,.10,.10],.025,'lat');d.fin(B,[1.00,2.42,-3.08]);
  // la raya: brochazo blanco con goterones
  const r=OBJ('raya',0,{sh:0});const P=[],N=24;for(let i=0;i<=N;i++){const u=i/N;P.push([-.065-.012*Math.sin(i*2.1)-.008*Math.sin(i*5),-1.62*u]);}for(let i=N;i>=0;i--){const u=i/N;P.push([.062+.012*Math.sin(i*1.7+1)+.008*Math.sin(i*4.3),-1.62*u]);}r.pris(P,.012,[0,0,0],'blan');for(const [x,y,l] of [[-.05,-1.58,.14],[.02,-1.60,.24],[.055,-1.58,.08]]){r.cyl([x,y,0],[x,y-l,0],.014,'blan');r.ell([x,y-l,0],[.021,.03,.012],'blan');}G.XR=-.612;r.fin(B,[G.XR,3.40,-3.095]);
  // lámpara: cable, pantalla verde y bombilla; el origen es el gancho del techo
  const l=OBJ('lampara');l.cyl([0,.02,0],[0,-.05,0],.07,'lat',.05,14);l.cyl([0,0,0],[0,-1.10,0],.022,'neg');l.torno([[.05,.20],[.075,.16],[.23,.0],[.245,-.02],[.21,-.02],[.06,.13],[0,.13]],[0,-1.28,0],'pan',[0,0,0],28);l.tor([0,-1.30,0],.235,.02,'lat',[PI/2,0,0]);l.ell([0,-1.32,0],[.105,.12,.105],'luz1');l.fin(B,[.15,3.78,-2.88]);G.LAM=[.15,3.78,-2.88,1.30,.245];
  G.lampara.traverse(o=>{if(o.isMesh)o.castShadow=false;});}
 // muebles sueltos de la sala (van colgados del barco: su sitio es en coordenadas del barco; el origen, en el suelo)
 {const p=OBJ('piano');p.box([0,.62,-.08],[1.55,1.05,.52],'pia',undefined,.03);p.box([0,1.18,-.08],[1.62,.07,.60],'piaC');p.box([0,.63,.30],[1.55,.10,.36],'piaC');p.box([0,.70,.33],[1.36,.04,.25],'tec');for(let i=0;i<14;i++){if(i%7===2||i%7===6)continue;p.box([-.60+i*.094,.73,.27],[.045,.04,.14],'neg');}
  p.box([0,.96,.20],[1.0,.32,.03],'piaC');p.box([0,.98,.225],[.46,.30,.02],'tec',[-.1,0,0]);for(const s of [-1,1]){p.box([s*.70,.32,.34],[.10,.56,.10],'pia');p.cyl([s*.62,.06,.32],[s*.62,.06,.38],.06,'lat');p.cyl([s*.62,.06,-.25],[s*.62,.06,-.19],.06,'lat');p.cyl([s*.60,.96,.22],[s*.60,.96,.30],.02,'lat');p.ell([s*.60,1.04,.30],[.035,.07,.035],'cre');}for(const s of [-1,0,1])p.box([s*.09,.17,.24],[.05,.03,.16],'lat');p.fin(B,[2.45,1.50,-2.65]);
  const m=OBJ('mesa');m.box([0,.70,0],[1.25,.07,.75],'mad');for(const a of [-1,1])for(const b of [-1,1])m.cyl([a*.52,0,b*.28],[a*.50,.68,b*.26],.045,'madO');m.fin(B,[-1.55,1.50,-1.25]);
  const s=n=>{const q=OBJ(n);q.box([0,.44,0],[.46,.06,.44],'mad');for(const a of [-1,1])for(const b of [-1,1])q.cyl([a*.20,0,b*.18],[a*.19,.42,b*.18],.032,'madO');for(const a of [-1,1])q.cyl([a*.20,.44,-.19],[a*.21,1.02,-.24],.032,'madO');for(const y of [.70,.93])q.box([0,y,-.215],[.44,.13,.04],'mad');q.fin(B,[0,-60,0]);};s('silla1');s('silla2');
  const t=n=>{const q=OBJ(n);q.torno([[.0,.0],[.055,.0],[.085,.05],[.09,.13],[.075,.13],[.07,.05],[0,.03]],[0,0,0],'porc',[0,0,0],18);q.tor([.105,.07,0],.04,.013,'porc');q.cyl([0,.10,0],[0,.105,0],.075,'choc',.075,16);q.tor([0,.125,0],.082,.010,'porA',[PI/2,0,0]);q.fin(B,[0,-60,0]);};t('taza1');t('taza2');
  const l=OBJ('lapiz');l.cyl([-.16,.02,0],[.12,.02,0],.02,'lat',.02,6);l.cyl([.12,.02,0],[.17,.02,0],.02,'cre',.003,6);l.cyl([-.19,.02,0],[-.16,.02,0],.021,'rosa',.021,8);l.fin(B,[0,-60,0]);
  const o=OBJ('olla');o.torno([[0,0],[.40,0],[.45,.05],[.46,.62],[.50,.64],[.50,.67],[.42,.67],[.41,.10],[0,.08]],[0,0,0],'hieC',[0,0,0],30);for(const a of [-1,1])o.tor([a*.50,.48,0],.10,.028,'hieO',[0,0,a*-PI/2],PI);o.cyl([0,.55,0],[0,.56,0],.42,'tumR',.42,26);for(let i=0;i<6;i++)o.ell([.25*Math.sin(i*2.4),.575,.25*Math.cos(i*2.4)],[.07,.035,.06],i%2?'nata':'seto2b');o.fin(B,[0,-60,0]);
  const c=OBJ('cama');c.box([0,.42,0],[1.75,.20,.80],'cre',undefined,.07);for(let i=0;i<5;i++)c.box([-.66+i*.33,.425,0],[.12,.21,.81],'porA',undefined,.05);c.box([.62,.58,0],[.36,.15,.58],'tec',undefined,.06);c.box([0,.30,0],[1.8,.05,.82],'hieO');for(const a of [-1,1]){for(const b of [-1,1])c.cyl([a*.90,.06,b*.38],[a*.90,a>0?1.02:.78,b*.38],.035,'hie');c.cyl([a*.90,a>0?1.0:.76,-.38],[a*.90,a>0?1.0:.76,.38],.035,'hie');for(let k=-1;k<2;k++)c.cyl([a*.90,.40,k*.19],[a*.90,a>0?1.0:.76,k*.19],.018,'hie');}for(const a of [-1,1])for(const b of [-1,1])c.cyl([a*.90,.05,b*.38-.03],[a*.90,.05,b*.38+.03],.055,'neg');c.fin(B,[0,-60,0]);
  const g=OBJ('gorra_f');g.torno([[0,0],[.20,0],[.20,.04],[.27,.09],[.22,.125],[0,.13]],[0,0,0],'cre',[0,0,0],24);g.tor([0,.02,0],.20,.022,'neg',[PI/2,0,0]);g.ell([0,.0,.21],[.15,.02,.09],'neg');g.ell([0,.07,.23],[.04,.04,.02],'lat');g.fin(scene,[0,-60,0]);
  const b=OBJ('bota_f');MAT.bota={color:0x8a4f26};MAT.botaC={color:0xc98a4a};b.cyl([-.02,.06,0],[0,.52,0],.105,'bota',.125,18);b.ell([.02,.09,0],[.14,.11,.115],'bota');b.box([.17,.055,0],[.30,.13,.20],'bota',undefined,.06);b.ell([.31,.05,0],[.13,.095,.112],'bota');b.box([.16,-.045,0],[.56,.055,.25],'neg',undefined,.02);b.box([-.05,-.095,0],[.15,.07,.23],'neg',undefined,.015);b.tor([0,.52,0],.125,.028,'botaC',[PI/2,0,0]);b.cyl([0,.50,0],[0,.525,0],.115,'neg',.115,18);b.box([.115,.40,0],[.02,.14,.06],'botaC');b.fin(scene,[0,-60,0]);}
 // cubierta: cañón que apunta al enemigo (derecha), puente, chimenea, barandilla, manga de aire
 {const b=OBJ('puente'),X=-.35,Z=-2.55,Y=3.95;b.box([X,Y+.95,Z],[2.05,1.9,1.25],'casB',undefined,.05);b.box([X,Y+1.98,Z],[2.35,.14,1.55],'cub',undefined,.03);b.box([X,Y+1.42,Z+.625],[1.76,.52,.05],'hieO');for(let i=0;i<3;i++)b.box([X-.56+i*.56,Y+1.42,Z+.645],[.46,.42,.05],'cri');b.box([X,Y+.15,Z+.05],[2.10,.14,1.25],'tej1');
  b.box([X-.55,Y+.60,Z+.64],[.55,1.10,.04],'pan',undefined,.06);b.ell([X-.36,Y+.58,Z+.68],[.035,.035,.03],'lat');b.tor([X+.50,Y+.62,Z+.66],.25,.07,'cre',[0,0,0],6.2832,28);for(let i=0;i<4;i++)b.tor([X+.50,Y+.62,Z+.66],.25,.076,'roj',[0,0,i*PI/2+.55],.45,8);
  b.cyl([X+.2,Y+2.0,Z-.2],[X+.2,Y+4.75,Z-.2],.065,'mad',.04,10);b.cyl([X-.42,Y+3.55,Z-.2],[X+.82,Y+3.55,Z-.2],.035,'mad');G.MAS=[X+.2,Y+4.6,Z-.2];b.cyl([X+.65,Y+2.05,Z+.1],[X+.65,Y+2.35,Z+.1],.05,'hie');b.cyl([X+.65,Y+2.42,Z-.02],[X+.65,Y+2.42,Z+.30],.17,'hie',.20,18);b.cyl([X+.65,Y+2.42,Z+.29],[X+.65,Y+2.42,Z+.31],.17,'luz1',.17,18);
  b.box([X-.85,Y+.98,Z+.64],[.30,.34,.03],'casR',[0,0,.12]);b.fin(B);
  const s=OBJ('munon');s.cyl([-2.25,Y,-2.35],[-2.25,Y+.12,-2.35],.60,'hieO',.60,24);s.cyl([-2.25,Y+.1,-2.35],[-2.25,Y+.32,-2.35],.47,'chi',.47,24);for(let i=0;i<12;i++){const a=i/12*2*PI;s.pris([[-.12,0],[.12,0],[.03,.10+.12*((i*5)%3)/2]],.03,[-2.25+Math.sin(a)*.46,Y+.31,-2.35+Math.cos(a)*.46],'chi',[0,a,0]);}s.cyl([-2.25,Y+.30,-2.35],[-2.25,Y+.31,-2.35],.44,'neg',.44,20);s.fin(B);
  const c=OBJ('chimenea');c.cyl([0,0,0],[0,2.55,0],.50,'chi',.46,26);c.cyl([0,1.70,0],[0,2.10,0],.505,'chiB',.50,26);c.cyl([0,2.10,0],[0,2.62,0],.49,'chiN',.49,26);c.tor([0,2.62,0],.46,.05,'chiN',[PI/2,0,0]);c.cyl([0,2.60,0],[0,2.625,0],.42,'neg',.42,22);c.box([.12,.95,.46],[.42,.46,.06],'casR',[0,.2,.14]);for(const a of [-1,1])for(const q of [-1,1])c.ell([.12+a*.15,.95+q*.17,.50],[.03,.03,.02],'latO');c.fin(B,[-2.25,Y+.06,-2.35]);
  const g=OBJ('canon_b');g.cyl([0,0,0],[0,.16,0],.78,'canO',.74,28);for(let i=0;i<14;i++){const a=i/14*2*PI;g.ell([Math.cos(a)*.67,.17,Math.sin(a)*.67],[.045,.035,.045],'latO');}g.fin(B,[1.95,Y,-1.45]);
  const T=new THREE.Group();T.name='torre';T.position.set(1.95,Y,-1.45);B.add(T);G.torre=T;T.rotation.y=.20;
  const t=OBJ('torre_t');t.pris([[-.72,.16],[.66,.16],[.66,.52],[.30,1.28],[-.52,1.28],[-.72,.95]],1.10,[0,0,0],'can');t.box([-.10,1.30,0],[.86,.06,1.14],'canC');for(const z of [-.57,.57]){for(const [x,y] of [[-.62,.28],[.55,.28],[-.62,.85],[-.42,1.16],[.24,1.16]])t.ell([x,y,z],[.035,.035,.025],'canO');}
  t.box([-.12,.66,.565],[.55,.44,.03],'canC',undefined,.03);t.pris([[.16,.52],[.64,.24],[.70,.34],[.30,1.16],[.16,1.12]],.46,[.02,.03,0],'canO');
  // tope de hierro rojo: aquí choca la caña y no sube más
  for(const z of [-.36,.36])t.box([.42,1.32,z],[.12,.72,.12],'roj',[0,0,-.18]);t.box([.505,1.66,0],[.17,.17,.86],'roj',[0,0,-.18],.03);t.fin(T);
  const k=OBJ('cana');k.cyl([-.30,0,0],[.62,0,0],.29,'canO',.27,22);k.cyl([.55,0,0],[2.95,0,0],.205,'canC',.165,22);k.cyl([2.82,0,0],[3.22,0,0],.235,'canO',.235,22);k.cyl([3.21,0,0],[3.235,0,0],.15,'neg',.15,18);for(const x of [.62,2.84,3.18])k.tor([x,0,0],x<1?.27:.235,.025,'latO',[0,PI/2,0]);k.fin(T,[.24,.76,0]);
  const r=OBJ('barand');const post=(x,z)=>{r.cyl([x,Y,z],[x,Y+.88,z],.035,'cre',.03,8);r.ell([x,Y+.90,z],[.05,.05,.05],'lat');};for(const z of [-3.1,-2.1,-1.1,-.1])post(-3.62,z);for(const x of [-2.9,1.1,2.1,3.1])post(x,-3.18);for(const y of [.46,.82]){r.cyl([-3.62,Y+y,-3.18],[-3.62,Y+y,.0],.024,'cuerda',.024,8);r.cyl([-3.62,Y+y,-3.18],[-1.4,Y+y,-3.18],.024,'cuerda',.024,8);r.cyl([.75,Y+y,-3.18],[3.62,Y+y,-3.18],.024,'cuerda',.024,8);}r.fin(B);
  const a=OBJ('manga');a.cyl([0,0,0],[0,.62,0],.17,'casB',.17,18);a.tubo([[0,.6,0],[0,.82,0],[.06,.98,.05],[.22,1.02,.12]],.19,'casB',14);a.cyl([.18,1.02,.10],[.34,1.03,.18],.24,'casB',.30,20);a.cyl([.335,1.03,.178],[.345,1.03,.183],.27,'roj',.27,20);a.fin(B,[-1.62,Y,-.55]);G.manga.rotation.y=-.5;}
 // cerrado: proa y popa, solo para verlo entero desde fuera
 const loft=(o,X0,X1,n,b,yt,yb,m,md,mf,eje)=>{const P=[],I=[],D=[],DI=[],K=6;for(let i=0;i<=n;i++){const u=i/n,x=X0+(X1-X0)*u,w=b(u),t=yt(u);for(const s of [-1,1])for(let k=0;k<=K;k++){const v=k/K,y=yb+(t-yb)*v,ww=w*(v<.45?.62+.38*Math.sin(v/.45*PI/2):1);P.push(eje==='x'?[x,y,s*ww]:[s*ww,y,x]);}D.push(eje==='x'?[x,t,-w]:[-w,t,x],eje==='x'?[x,t,w]:[w,t,x]);}
  const R=2*(K+1);for(let i=0;i<n;i++){for(const s of [0,1])for(let k=0;k<K;k++){const a=i*R+s*(K+1)+k,c=a+R;I.push(a,a+1,c,c,a+1,c+1);}DI.push(i*2,i*2+1,i*2+2,i*2+2,i*2+1,i*2+3);}
  const mk=(P,I,m)=>{const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P.flat(),3));g.setIndex(I.concat([...Array(I.length/3)].flatMap((_,j)=>[I[j*3],I[j*3+2],I[j*3+1]])));g.computeVertexNormals();return g;};
  // caras de una en una (con su normal hacia fuera) para que el contorno no se líe
  const cara=(P,I,m,fuera)=>{const J=[];for(let j=0;j<I.length;j+=3){const [a,b2,c]=[I[j],I[j+1],I[j+2]].map(q=>V(...P[q])),nn=b2.clone().sub(a).cross(c.clone().sub(a));const ce=a.clone().add(b2).add(c).multiplyScalar(1/3);J.push(...(nn.dot(fuera(ce))>=0?[I[j],I[j+1],I[j+2]]:[I[j],I[j+2],I[j+1]]));}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P.flat(),3));g.setIndex(J);g.computeVertexNormals();o.put(g,m);};
  cara(P,I,m,c=>eje==='x'?V(0,.0,c.z):V(c.x,0,0));cara(D,DI,md,()=>V(0,1,0));
  if(mf)for(const [i,s] of [[0,-1],[n,1]]){const Q=[],J=[];const x=X0+(X1-X0)*i/n;for(let k=0;k<=K;k++)Q.push(P[i*R+k],P[i*R+K+1+k]);for(let k=0;k<K;k++)J.push(k*2,k*2+1,k*2+2,k*2+2,k*2+1,k*2+3);cara(Q,J,mf,()=>eje==='x'?V(s*Math.sign(X1-X0),0,0):V(0,0,s*Math.sign(X1-X0)));}};
 {const c=OBJ('cerrado');loft(c,-3.25,-10.5,10,u=>3.72*Math.sqrt(Math.max(.0004,1-u**2.2)),u=>3.95+.9*u*u,-1.8,'casB','cub',null,'z');loft(c,0,5.2,8,u=>3.72*Math.sqrt(Math.max(.05,1-u**3)),u=>3.95+.35*u*u,-1.8,'casB','cub','casB','z');
  c.box([0,4.4,-6.2],[1.5,.8,1.5],'tej1');c.fin(B);}

 // ================= EL MAR =================
 const HWG='float hw(float y){if(y<-1.8)return -9.;return y>-.55?3.62+.03*(y+.55):2.5+1.12*sqrt(max(0.,1.-pow((-.55-y)/1.25,2.)));}';
 const U={uE:{value:0},uDy:{value:0},uEnt:{value:0},uT:{value:0},uCurv:{value:0},uLuz:{value:1},uO:{value:new THREE.Vector4(0,0,1,0)},uSol:{value:new THREE.Color('#ffd9a0')},fc:{value:new THREE.Color()},fn:{value:100},ff:{value:600}};G.U=U;
 const RUI=`float h1(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}`;
 const DEN=`uniform float uE,uDy,uEnt;${HWG}
 float fuera(vec3 p){float c=cos(uE),s=sin(uE),y=p.y-uDy;vec2 l=vec2(c*p.x+s*y,-s*p.x+c*y);float w=hw(l.y);float z0=-3.19,z1=.5;if(uEnt>.5){if(p.z<-3.25){float u=(-3.25-p.z)/7.25;w*=sqrt(max(0.,1.-pow(clamp(u,0.,1.),2.2)));z0=-10.5;}else if(p.z>0.){float u=p.z/5.2;w*=sqrt(max(.05,1.-pow(clamp(u,0.,1.),3.)));}z1=5.2;}
  float dx=abs(l.x)-w+.04,dz=max(z0-p.z,p.z-z1);return max(max(dx,dz),l.y-4.2);}`;
 const marM=new THREE.ShaderMaterial({side:THREE.DoubleSide,polygonOffset:true,polygonOffsetFactor:2,polygonOffsetUnits:1,uniforms:U,vertexShader:'varying vec3 vP;varying float vZ;uniform float uCurv;void main(){vec4 w=modelMatrix*vec4(position,1.);vP=w.xyz;float d=distance(w.xz,cameraPosition.xz);w.y-=uCurv*max(0.,d-60.)*max(0.,d-60.);vec4 m=viewMatrix*w;vZ=-m.z;gl_Position=projectionMatrix*m;}',
  fragmentShader:`varying vec3 vP;varying float vZ;uniform float uT,uLuz,fn,ff;uniform vec4 uO;uniform vec3 uSol,fc;${RUI}${DEN}
  void main(){float f=fuera(vP);if(f<0.)discard;float d=distance(vP,cameraPosition);if(!(d<ff*1.05)||!(abs(f)<1e6)||!(abs(vP.y)<200.))discard;
   vec2 q=vP.xz*vec2(.16,.42)+vec2(uT*.10,uT*.05);float a=ns(q)+.5*ns(q*2.3+7.);vec3 c=vec3(.247,.545,.565);c=mix(c,vec3(.196,.462,.498),step(.86,a));c=mix(c,vec3(.318,.627,.627),step(a,.52));
   float k=smoothstep(190.,30.,d);vec2 e=vP.xz*vec2(.55,2.6)+vec2(uT*.35+2.*ns(vP.xz*.3),uT*.2);float w=ns(e);float cr=smoothstep(.80,.83,w)*smoothstep(.45,.6,ns(vP.xz*.21+uT*.05));c=mix(c,vec3(.86,.95,.93),cr*k*.85);
   vec2 g=vP.xz*vec2(.05,.5);float b=step(.72,ns(g+uT*.12));c=mix(c,uSol,b*.22*smoothstep(25.,120.,d));
   float fo=smoothstep(.42+.16*ns(vP.xz*3.+uT),.30,f);c=mix(c,vec3(.93,.98,.96),fo);
   if(uO.w>0.){float rr=distance(vP.xz,uO.xy),an=atan(vP.z-uO.y,vP.x-uO.x),wv=.35*ns(vec2(an*6.,uT*3.))*uO.z*.35;float ri=smoothstep(uO.z*.22+.5,0.,abs(rr-uO.z-wv));float den=step(rr,uO.z);float st=step(.62,ns(vec2(an*26.,rr*.25-uT*6.)))*den;c=mix(c,vec3(.55,.80,.80),den*.45*uO.w);c=mix(c,vec3(.95,.99,.97),max(step(.45,ri),st*.75)*uO.w);}
   c=mix(c,pow(fc,vec3(.4545)),smoothstep(fn,ff,vZ));gl_FragColor=vec4(c*uLuz,1.);gl_FragColor.rgb=pow(gl_FragColor.rgb,vec3(2.2));
#include <colorspace_fragment>
  }`});
 {const g1=new THREE.PlaneGeometry(1200,900,160,120);g1.rotateX(-PI/2);g1.translate(0,0,-450);const m=new THREE.Mesh(g1,marM);m.name='mar';m.frustumCulled=false;scene.add(m);G.mar=m;const g2=new THREE.PlaneGeometry(1200,500,120,60);g2.rotateX(-PI/2);g2.translate(0,0,250);const n=new THREE.Mesh(g2,marM);n.name='mar_del';n.frustumCulled=false;scene.add(n);G.mar_del=n;
  const mf=new THREE.Mesh(new THREE.PlaneGeometry(7,3),new THREE.MeshBasicMaterial({color:0x2f7680}));mf.name='mar_fondo';mf.position.set(0,-1.52,-3.32);scene.add(mf);G.mar_fondo=mf;   // lo que se ve por el boquete por debajo del agua
  // cara del mar cortada (z=0): degradado, rayos de luz, burbujas y borde de espuma
  const c=new THREE.Mesh(new THREE.PlaneGeometry(400,60),new THREE.ShaderMaterial({side:THREE.DoubleSide,uniforms:U,vertexShader:'varying vec3 vP;void main(){vec4 w=modelMatrix*vec4(position,1.);vP=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}',fragmentShader:`varying vec3 vP;uniform float uT,uLuz;${RUI}${DEN}
   void main(){float f=fuera(vec3(vP.xy,-.02));if(f<0.)discard;float y=-vP.y;vec3 c=mix(vec3(.27,.58,.60),vec3(.10,.27,.36),smoothstep(0.,7.5,y));float r=ns(vec2((vP.x+y*.45)*.55+uT*.03,3.));c+=vec3(.07,.10,.09)*step(.62,r)*smoothstep(5.5,0.,y);
    float o=.045+.03*sin(vP.x*3.1+uT*1.6)+.018*sin(vP.x*7.3-uT*2.);c=mix(c,vec3(.93,.98,.96),step(y,.085+o));c=mix(c,vec3(.45,.74,.74),step(.085+o,y)*step(y,.20+o));
    vec2 g=vP.xy*1.3+vec2(0.,-uT*.5);vec2 i=floor(g),j=fract(g)-.5;float hh=h1(i);if(hh>.86){float R=.05+.09*h1(i+3.);float D=length(j-vec2(h1(i+9.)-.5,h1(i+5.)-.5)*.6);c=mix(c,vec3(.62,.85,.85),step(D,R)*step(R*.62,D)*.8);}
    c=mix(c,vec3(.12,.27,.33),smoothstep(.16,.0,f)*.55);gl_FragColor=vec4(c*uLuz,1.);gl_FragColor.rgb=pow(gl_FragColor.rgb,vec3(2.2));
#include <colorspace_fragment>
   }`}));c.name='mar_cara';c.position.set(0,-30,-.004);c.frustumCulled=false;scene.add(c);G.mar_cara=c;}
 // agua de la bodega: superficie y cara cortada, siempre horizontales, recortadas por el compartimento de la izquierda (no salen en la profundidad: los cuerpos se tiñen en DRAW2)
 const COMP=[...lado(-1,1.35,-1.45,12,TH+.005),[.29,-1.45],[.29,1.35]];G.COMP=COMP;
 {const aS=new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:THREE.DoubleSide,uniforms:Object.assign({xa:{value:0},xb:{value:1}},U),vertexShader:'varying vec3 vP;void main(){vec4 w=modelMatrix*vec4(position,1.);vP=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}',fragmentShader:`varying vec3 vP;uniform float uT,uLuz,xa,xb;${RUI}
   void main(){float a=ns(vP.xz*vec2(1.6,3.)+uT*.5);vec3 c=mix(vec3(.36,.70,.72),vec3(.50,.80,.80),step(.55,a));float b=min(min(vP.x-xa,xb-vP.x),min(vP.z+3.2,99.));float n=.05*ns(vP.xz*7.+uT*1.5);c=mix(c,vec3(.95,.99,.97),step(b,.05+n));float r=ns(vP.xz*vec2(2.6,6.)-uT*.8);c=mix(c,vec3(.93,.98,.97),smoothstep(.78,.80,r));gl_FragColor=vec4(c*uLuz,.80);gl_FragColor.rgb=pow(gl_FragColor.rgb,vec3(2.2));
#include <colorspace_fragment>
   }`}),aC=new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:THREE.DoubleSide,uniforms:Object.assign({niv:{value:0}},U),vertexShader:'varying vec3 vP;void main(){vec4 w=modelMatrix*vec4(position,1.);vP=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}',fragmentShader:`varying vec3 vP;uniform float uT,uLuz,niv;${RUI}
   void main(){float y=niv-vP.y;vec3 c=mix(vec3(.38,.72,.74),vec3(.17,.43,.50),smoothstep(0.,1.6,y));float o=.028*sin(vP.x*5.+uT*3.)+.016*sin(vP.x*11.-uT*4.);float e=step(y,.075+o);c=mix(c,vec3(.95,.99,.97),e);c=mix(c,vec3(.58,.85,.84),step(.075+o,y)*step(y,.14+o));gl_FragColor=vec4(c*uLuz,mix(.60,1.,e));gl_FragColor.rgb=pow(gl_FragColor.rgb,vec3(2.2));
#include <colorspace_fragment>
   }`});
  const s=new THREE.Mesh(new THREE.BufferGeometry(),aS),c=new THREE.Mesh(new THREE.BufferGeometry(),aC);s.name='bil_sup';c.name='bil_cara';s.renderOrder=2;c.renderOrder=3;s.frustumCulled=c.frustumCulled=false;scene.add(s,c);G.bil_sup=s;G.bil_cara=c;
  let ult='';G.sentina=(niv,e,dy)=>{const k=niv+'|'+e+'|'+dy;s.visible=c.visible=niv!=null;if(niv==null||k===ult)return;ult=k;const C=Math.cos(e),S=Math.sin(e),P=COMP.map(([x,y])=>[x*C-y*S,x*S+y*C+dy]),Q=[];for(let i=0;i<P.length;i++){const a=P[i],b=P[(i+1)%P.length],ia=a[1]<=niv,ib=b[1]<=niv;if(ia)Q.push(a);if(ia!==ib){const t=(niv-a[1])/(b[1]-a[1]);Q.push([a[0]+(b[0]-a[0])*t,niv]);}}
   if(Q.length<3){s.visible=c.visible=false;return;}const X=Q.filter(q=>Math.abs(q[1]-niv)<1e-6).map(q=>q[0]),xa=Math.min(...X),xb=Math.max(...X);G.BX=[xa,xb];aS.uniforms.xa.value=xa;aS.uniforms.xb.value=xb;aC.uniforms.niv.value=niv;
   s.geometry.dispose();const g=new THREE.PlaneGeometry(xb-xa,3.19);g.rotateX(-PI/2);g.translate((xa+xb)/2,niv,-1.6);s.geometry=g;c.geometry.dispose();const sh=new THREE.Shape();Q.forEach(([x,y],i)=>i?sh.lineTo(x,y):sh.moveTo(x,y));const h=new THREE.ShapeGeometry(sh);h.translate(0,0,.0);c.geometry=h;};}

 // ================= EL ACORAZADO =================
 // coordenadas suyas: x a lo largo (proa en -x), y=0 el mar, cubierta y=5; dos mitades que se parten por x=7.2
 const E=new THREE.Group();E.name='enemigo';scene.add(E);G.enemigo=E;E.position.set(50,0,-138);E.rotation.y=.30;
 const EA=new THREE.Group(),EB=new THREE.Group();EA.name='en_a';EB.name='en_b';EA.position.set(7.2,2.2,0);EB.position.set(7.2,2.2,0);E.add(EA,EB);G.en_a=EA;G.en_b=EB;
 const eo=[-7.2,-2.2,0];   // las piezas se dibujan en coordenadas del acorazado y se corren al eje de rotura
 const bE=x=>{const u=(x+24)/48;return 4.3*Math.min(1,Math.pow(Math.max(.0002,u/.30),.62))*(x>17?Math.sqrt(Math.max(.12,1-((x-17)/7.5)**2)):1);},yE=x=>5+(x<-8?.012*(x+8)**2*.6:0);
 {const a=OBJ('en_cascoA'),b=OBJ('en_cascoB');loft(a,-24,7.2,22,u=>bE(-24+31.2*u),u=>yE(-24+31.2*u),-3.2,'eC','eD','eNeg','x');loft(b,7.2,24,12,u=>bE(7.2+16.8*u),u=>yE(7.2+16.8*u),-3.2,'eC','eD','eNeg','x');
  for(const [o,x0,x1] of [[a,-22,6.8],[b,7.6,22.5]]){for(let x=x0;x<=x1;x+=1.9)for(const s of [-1,1]){if(s>0&&x>1.5&&x<9)continue;const w=bE(x)-.15;o.cyl([x,yE(x),s*w],[x,yE(x)+1.0,s*w],.045,'eL',.04,6);const x2=Math.min(x1,x+1.9),w2=bE(x2)-.15;if(x2>x)for(const y of [.55,.98])o.cyl([x,yE(x)+y,s*w],[x2,yE(x2)+y,s*w2],.03,'eL',.03,5);}
   for(let x=x0+2;x<x1;x+=3.1)for(const s of [-1,1]){o.ell([x,3.3,s*(bE(x)+.01)],[.28,.28,.05],'eNeg',[0,s>0?0:PI,0]);}}
  a.fin(EA,eo);b.fin(EB,eo);
  G.TOR=[];const torreta=(n,P,x,y,s,sc=1)=>{const o=OBJ(n);o.cyl([0,-1.2,0],[0,.3,0],2.25*sc,'eT2',2.25*sc,26);o.pris([[-2.6*sc,.3],[2.4*sc,.3],[2.4*sc,2.1*sc],[-1.3*sc,2.35*sc],[-2.6*sc,1.2*sc]],3.7*sc,[0,0,0],'eT');o.box([.6*sc,2.35*sc,0],[2.4*sc,.16,3.0*sc],'eL');for(const z of [-1.15,0,1.15]){o.cyl([-2.2*sc,1.15*sc,z*sc],[-3.1*sc,1.35*sc,z*sc],.46*sc,'eO',.42*sc,16);o.cyl([-2.9*sc,1.3*sc,z*sc],[-7.6*sc,2.55*sc,z*sc],.33*sc,'eT2',.27*sc,16);o.cyl([-7.3*sc,2.47*sc,z*sc],[-7.95*sc,2.64*sc,z*sc],.37*sc,'eO',.37*sc,16);o.ell([-7.96*sc,2.645*sc,z*sc],[.03,.24*sc,.24*sc],'eNeg',[0,0,-.26]);}
   for(const z of [-1.86,1.86])for(let i=0;i<5;i++)o.ell([(-1.6+i*.9)*sc,.6*sc,z*sc],[.09,.09,.05],'eO');const g=o.fin(P,[x+eo[0],y+eo[1],0]);if(s<0)g.rotation.y=PI;G.TOR.push([g,s<0?PI:0,s<0?1.45:1.02]);return g;};
  torreta('en_t1',EA,-13.6,5.4,1);torreta('en_t2',EA,-8.1,7.4,1);torreta('en_t3',EB,15.6,5.3,-1);
  const s=OBJ('en_torre');s.box([-3.0,6.3,0],[6.6,2.6,6.4],'eT',undefined,.15);s.box([-2.8,8.6,0],[4.6,2.2,5.0],'eT2',undefined,.12);s.box([-2.7,10.4,0],[3.4,1.6,3.6],'eT',undefined,.1);s.cyl([-2.6,11.0,0],[-2.6,15.6,0],1.15,'eT2',.95,20);s.box([-2.8,12.4,0],[3.6,.35,3.9],'eL');s.box([-2.8,14.0,0],[3.0,1.1,3.2],'eT',undefined,.1);s.box([-2.8,14.75,0],[3.8,.3,4.2],'eL');s.cyl([-2.6,15.0,0],[-2.6,16.6,0],1.0,'eT',.85,20);s.cyl([-2.6,16.6,-2.3],[-2.6,16.6,2.3],.34,'eO',.34,14);s.cyl([-2.3,16.6,0],[-2.1,21.0,0],.13,'eO',.06,8);s.cyl([-2.2,19.0,-1.9],[-2.2,19.0,1.9],.06,'eO');
   for(const [y,w,z] of [[8.9,4.4,2.52],[10.6,3.2,1.82],[14.1,2.8,1.62]])for(let i=0;i<4;i++)for(const q of [-1,1])s.box([-2.75-w/2+w*(i+.5)/4,y,q*z],[w/4*.62,.55,.06],'eVen');for(let i=0;i<4;i++)s.box([-5.12,8.9,-1.6+i*1.07],[.06,.6,.7],'eVen');
   s.cyl([2.4,5,0],[2.8,12.2,0],1.75,'eT2',1.55,26);s.cyl([2.72,10.9,0],[2.80,12.5,0],1.62,'eNeg',1.60,26);s.cyl([2.53,7.6,0],[2.56,8.2,0],1.74,'eL',1.72,26);s.box([2.4,5.6,0],[4.6,1.2,4.6],'eT',undefined,.1);
   for(const q of [-1,1]){s.cyl([-.2,6.2,q*3.4],[-.2,6.9,q*3.4],.7,'eT2',.6,16);s.cyl([-.4,6.75,q*3.5],[-1.9,7.6,q*4.6],.11,'eO',.09,8);}
   s.box([-6.6,6.0,0],[1.2,2.0,4.6],'eT2');s.fin(EA,eo);}
 // la merienda: mesita con mantel, té, pasteles y sombrilla (en x=4.9, junto a la borda que nos mira)
 const ME=[5.5,5,2.75];G.ME=ME;
 {const M=new THREE.Group();M.name='merienda';M.position.set(ME[0]+eo[0],ME[1]+eo[1],ME[2]);EA.add(M);G.merienda=M;
  const m=OBJ('mesa_en');m.cyl([0,0,0],[0,.76,0],.05,'lat');m.torno([[.62,.80],[.64,.79],[.66,.52],[.72,.44],[.60,.52],[.58,.78],[0,.78],[0,.80]],[0,0,0],'mant',[0,0,0],40);m.cyl([0,0,0],[0,.04,0],.28,'lat',.2,18);m.fin(M);
  const t=OBJ('te_en');t.ell([-.30,.96,-.10],[.155,.145,.155],'porc');t.tubo([[-.16,.93,-.06],[-.06,.98,-.02],[-.02,1.08,0]],.028,'porc',10);t.tor([-.45,.97,-.14],.08,.02,'porc');t.ell([-.30,1.11,-.10],[.05,.035,.05],'porA');t.tor([-.30,.95,-.10],.157,.014,'porA',[PI/2,0,0]);
   t.cyl([.18,.80,.22],[.18,.815,.22],.15,'porc',.15,20);t.torno([[0,.0],[.05,.0],[.085,.05],[.092,.12],[.078,.12],[.07,.05],[0,.03]],[.18,.815,.22],'porc');t.cyl([.18,.915,.22],[.18,.92,.22],.075,'choc');
   t.cyl([.26,.80,-.22],[.26,.98,-.22],.03,'porc');for(const [y,r] of [[.83,.26],[1.04,.17]]){t.cyl([.26,y,-.22],[.26,y+.02,-.22],r,'porc',r,24);const n=y<1?7:4;for(let i=0;i<n;i++){const a=i/n*2*PI+.3;t.ell([.26+Math.sin(a)*r*.68,y+.06,-.22+Math.cos(a)*r*.68],[.055,.05,.055],i%3?'rosa':'choc');t.ell([.26+Math.sin(a)*r*.68,y+.105,-.22+Math.cos(a)*r*.68],[.032,.03,.032],'nata');}}t.ell([.26,1.16,-.22],[.03,.03,.03],'flo1');t.fin(M);
  const s=OBJ('sombrilla');s.cyl([0,0,0],[0,2.55,0],.035,'mad',.03,10);const N=10;for(let i=0;i<N;i++){const a0=i/N*2*PI,a1=(i+1)/N*2*PI,P=[],I=[],K=5;for(let k=0;k<=K;k++)for(let j=0;j<=3;j++){const u=k/K,a=a0+(a1-a0)*j/3,r=1.35*u*(1-.035*Math.sin(j/3*PI)*u*2),y=2.52-.62*Math.pow(u,1.6);P.push([Math.cos(a)*r,y,Math.sin(a)*r]);}for(let k=0;k<K;k++)for(let j=0;j<3;j++){const q=k*4+j;I.push(q,q+1,q+4,q+4,q+1,q+5);}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P.flat(),3));g.setIndex(I);g.computeVertexNormals();s.put(g,i%2?'somR':'somB');}s.ell([0,2.56,0],[.06,.07,.06],'lat');s.fin(M,[.10,0,-.95]);
  const r=OBJ('silla_en');r.box([0,.46,0],[.62,.08,.56],'colr2',undefined,.04);for(const a of [-1,1])for(const b of [-1,1])r.cyl([a*.26,0,b*.22],[a*.26,.46,b*.22],.03,'lat');r.fin(scene,[0,-60,0]);
  // agujero redondo y hondo: canto de madera al fondo, negro corrido hacia la cámara y seis astillas dobladas hacia arriba
  const h=OBJ('agujero');const disco=(r,z,n,q)=>[...Array(n)].map((_,i)=>{const a=i/n*2*PI,k=r*(1+(i%2?q:-q));return [Math.cos(a)*k,Math.sin(a)*k-z];});h.pris(disco(.60,0,28,.035),.012,[0,.010,0],'madO',[-PI/2,0,0]);h.pris(disco(.555,0,28,.02),.012,[0,.018,0],'eD',[-PI/2,0,0]);h.pris(disco(.50,.055,28,.015),.012,[0,.026,0],'neg',[-PI/2,0,0]);
  for(let i=0;i<7;i++){const a=i/7*2*PI+.5;h.pris([[-.10,0],[.10,0],[.02,.20+.05*(i%2)]],.035,[Math.cos(a)*.55,.02,Math.sin(a)*.55],'eD',[.55*Math.sin(a),-a+PI/2,0]);}h.fin(M);
  for(const [n,s] of [['mesa_rI',-1],['mesa_rD',1]]){const q=OBJ(n);const g=new THREE.LatheGeometry([[0,.80],[.62,.80],[.64,.79],[.66,.52],[.72,.44]].map(([x,y])=>new THREE.Vector2(x,y)),22,s>0?0:PI,PI);g.translate(0,-.80,0);q.put(g,'mant');const Z=[];for(let i=0;i<=10;i++)Z.push([-.62+i*.124,i%2?-.05:-.13]);Z.push([.62,.0],[-.62,.0]);q.pris(Z,.05,[s*.02,0,0],'mad',[0,PI/2,0]);q.box([s*.28,-.20,0],[.06,.38,.06],'lat');q.fin(M);}
}


 // ================= EL PROYECTIL (gigante de cerca) =================
 {const p=OBJ('proyectil');p.cyl([0,-.75,0],[0,.25,0],.30,'acP',.30,30);p.torno([[.30,0],[.29,.18],[.24,.45],[.15,.72],[.05,.92],[0,.96]],[0,.25,0],'bro',[0,0,0],30);p.cyl([0,-.56,0],[0,-.42,0],.325,'bro',.325,30);p.cyl([0,.02,0],[0,.10,0],.308,'roj',.308,30);p.cyl([0,-.79,0],[0,-.74,0],.27,'hieO',.30,28);p.cyl([0,-.80,0],[0,-.785,0],.13,'broO',.13,20);for(let i=0;i<8;i++){const a=i/8*2*PI;p.ell([Math.sin(a)*.21,-.79,Math.cos(a)*.21],[.03,.02,.03],'hieC');}p.fin(scene,[0,-60,0]);}

 // ================= «VERÁS»: dos jardines y una valla (X2) =================
 {const X=X2,c=OBJ('v_suelo',0);c.box([X,-.25,-2],[90,.5,40],'cesp');c.fin();
  const f=OBJ('v_valla');for(let i=0;i<17;i++){const z=-4.6+i*.42;f.pris([[-.15,0],[.15,0],[.15,1.02],[0,1.18],[-.15,1.02]],.06,[X+.15,0,z],'val',[0,PI/2,0]);}for(const y of [.32,.82])f.box([X+.10,y,-1.2],[.05,.10,7.1],'val');f.fin();
  const casa=(o,x,z,an,al,col,ti,pu)=>{o.box([x,al/2,z],[an,al,3.2],col,undefined,.03);o.pris([[-an/2-.35,0],[an/2+.35,0],[0,1.75]],3.6,[x,al,z],ti);o.box([x,.18,z+1.62],[an,.36,.06],'cre');o.box([x-an*.24,1.05,z+1.62],[1.05,2.1,.08],'cre');o.box([x-an*.24,1.02,z+1.66],[.85,1.95,.08],pu);o.ell([x-an*.24+.28,1.0,z+1.73],[.05,.05,.04],'lat');o.box([x+an*.22,1.55,z+1.62],[1.5,1.25,.08],'cre');o.box([x+an*.22,1.55,z+1.66],[1.28,1.03,.08],'ven1');o.box([x+an*.22,1.55,z+1.71],[.07,1.03,.04],'cre');o.box([x+an*.22,1.55,z+1.71],[1.28,.07,.04],'cre');};
  const h=OBJ('v_casas');casa(h,X-4.4,-7.4,5.4,2.9,'casV1','tej1','pue1');casa(h,X+4.6,-7.6,5.6,2.9,'casV2','tej2','colr2');h.fin();
  const j=OBJ('v_verde');for(let i=0;i<13;i++)j.ell([X-13+i*2.1,.75+.12*Math.sin(i*2),-10.2],[1.35,1.0+.15*(i%3),.7],i%2?'seto1':'seto2b');for(const [x,z,s] of [[-9.3,-7,1],[10.2,-7.5,1.15],[.2,-9.6,.95]]){j.cyl([X+x,0,z],[X+x,2.1*s,z],.17,'tron1',.12,10);for(const [a,b,r] of [[0,3.1,1.2],[-.75,2.6,.85],[.75,2.7,.9]])j.ell([X+x+a*s,b*s,z],[r*s,r*.9*s,r*.8*s],a?'seto1':'seto2b');}j.fin();
  // cuadro de flores del niño (donde cae el chorro recto) 
  const q=OBJ('v_flores');q.box([X-.75,.05,-.35],[.95,.12,.85],'tier',undefined,.05);for(let i=0;i<7;i++){const x=X-1.08+(i%4)*.22+(i>3?.1:0),z=i>3?-.10:-.55;q.cyl([x,.05,z],[x,.42,z],.018,'seto1');q.ell([x,.48,z],[.085,.085,.05],i%2?'flo1':'flo2');q.ell([x,.48,z+.045],[.035,.035,.02],i%2?'flo2':'choc');}q.fin();
  const t=OBJ('v_tumbona');for(const s of [-1,1]){t.cyl([X+1.55,.40,-.65+s*.36],[X+2.75,.52,-.65+s*.36],.04,'mad');t.cyl([X+1.65,0,-.65+s*.36],[X+1.70,.42,-.65+s*.36],.035,'mad');t.cyl([X+2.65,0,-.65+s*.36],[X+2.60,.5,-.65+s*.36],.035,'mad');}for(let i=0;i<6;i++)t.box([X+1.64+i*.2,.45+i*.018,-.65],[.18,.04,.70],i%2?'somR':'somB',[0,0,.09]);t.fin();}

 G.estado=s=>{const e=(s.escora||0)*RAD,dy=-(s.hunde||0);B.rotation.z=e;B.position.set(0,dy,0);U.uE.value=e;U.uDy.value=dy;U.uEnt.value=s.entero?1:0;U.uT.value=s.t||0;U.uO.value.set(...(s.ondaM||[0,0,1,0]));U.uCurv.value=s.curv||0;U.uLuz.value=1-.45*(window.__night||0);
  G.mar_del.visible=!!(s.entero||s.corte===0);G.mar_cara.visible=!G.mar_del.visible;G.cerrado.visible=!!s.entero;G.sentina(s.agua??null,e,dy);
  G.lampara.rotation.z=-e+(s.lamp||0)*RAD;G.raya.visible=(s.raya??1)>.01;G.raya.scale.y=Math.max(.01,s.raya??1);G.rueda.rotation.z=s.rueda||0;G.puerta.rotation.y=-(s.puerta||0)*RAD;
  G.cana.rotation.z=(s.canon??13)*RAD;{const a=(s.canon??13)*RAD,r=s.retro||0;G.cana.position.set(.24-Math.cos(a)*r,.76-Math.sin(a)*r,0);}G.chimenea.visible=(s.chim??1)>0||!!(s.pos&&s.pos.chimenea);G.pan_i.visible=!s.pared;G.pan_r.visible=!!s.pared;
  G.mesa_en.visible=G.te_en.visible=!s.mesa;for(const [n,k] of [['mesa_rI',-1],['mesa_rD',1]]){const g=G[n],u=s.mesa||0;g.visible=u>0;g.position.set(k*(.10+1.05*u),.80-.36*u+.55*Math.sin(PI*u)*(u<1?1:0),-.75*u);g.rotation.set(0,0,k*.80*u);}G.agujero.visible=!!s.agujero;for(const [g,b,k] of G.TOR)g.rotation.y=b+k*(s.apunta??1);{const q=(s.pos&&s.pos.enemigo)||[50,0,-138],k=(s.sc&&s.sc.enemigo||[1])[0],c=Math.cos(.30),z=Math.sin(.30);window.__HE=[q[0]+2.8*c*k,q[1]+12.6*k-(s.hundeE||0),q[2]-2.8*z*k];window.__HK=[k,s.humoE??1,s.humoT??(s.t||0)];}{const p=(s.partido||0)*RAD;EA.rotation.z=-p;EB.rotation.z=p;EA.position.y=EB.position.y=2.2-(s.hundeE||0);}
  const v=Math.abs(s.p?s.p[0]:0)>500;if(v)['mar','mar_del','mar_cara'].forEach(k=>G[k].visible=false);else G.mar.visible=true;G.mar_fondo.visible=!v&&!s.entero;};
 G.estado({});return G;}
