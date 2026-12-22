// selva89.js — 89 · EL PATO: decorado hecho entero en three.js (sin Blender: las hojas tienen que moverse, cortarse y caer como un telón).
// Coordenadas: y arriba, los nuestros en el CLARO (centro 0,0,1; radio ≈ 7), el enemigo escondido hacia -z: fila en z = EZ, telón de hojas en z = TZ0..TZ1.
// JARDÍN de la manguera (comparación del «Verás») aparte, en x = JX.
import * as THREE from 'three';
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
export const EZ=-8.4, TZ0=-7.5, TZ1=-6.2, CORTE=.62, JX=200;
let sd=89; const R=()=>(sd=(sd*16807)%2147483647)/2147483647, RR=(a,b)=>a+(b-a)*R();
const C=c=>new THREE.Color(c), clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), ss=(a,b,x)=>{const t=clamp((x-a)/(b-a));return t*t*(3-2*t);};
const nz=(x,z)=>Math.sin(x*.41+1.3)*Math.sin(z*.53-.7)+.6*Math.sin(x*.97+z*.61)+.4*Math.sin(x*1.9-z*1.3);
// altura del suelo: el claro es casi plano; la selva ondula y sube un poco
export function gy(x,z){ if(x>100) return 0; const d=Math.hypot(x*.85,z-1); return .035*nz(x*1.7,z*1.7)*ss(1.5,5,d)+ss(10,26,d)*(1.1+.7*nz(x*.35,z*.35)); }
// ---------- geometría con color por vértice ----------
function paint(g,col){const n=g.attributes.position.count,a=new Float32Array(n*3),c=C(col);for(let i=0;i<n;i++){a[i*3]=c.r;a[i*3+1]=c.g;a[i*3+2]=c.b;}g.setAttribute('color',new THREE.BufferAttribute(a,3));g.deleteAttribute('uv');return g.index?g.toNonIndexed():g;}
const cyl=(p0,p1,r0,r1,col,seg=8)=>{const a=new THREE.Vector3(...p0),b=new THREE.Vector3(...p1),d=b.clone().sub(a),L=d.length();const g=new THREE.CylinderGeometry(r1,r0,L,seg,1);g.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0,1,0),d.normalize()));g.translate((a.x+b.x)/2,(a.y+b.y)/2,(a.z+b.z)/2);return paint(g,col);};
// hoja: lámina cerrada (fina en el borde) que nace en p, sale con rumbo yaw y elevación el, y se va doblando «cae» radianes hasta la punta
function hoja({p=[0,0,0],yaw=0,el=1,cae=1.4,L=1,W=.3,n=8,pf=u=>Math.sin(Math.PI*Math.pow(u,.7)),fold=.25,t=.012,c0='#4d7a34',c1='#6f9c44',rib='#a9bf63',ond=0}){
  const V=[],N=n+1,pos=[],col=[],A=C(c0),B=C(c1),Rb=C(rib);let x=p[0],y=p[1],z=p[2],a=el;const sx=Math.cos(yaw+Math.PI/2),sz=Math.sin(yaw+Math.PI/2);
  for(let i=0;i<N;i++){const u=i/n,w=W*Math.max(.02,pf(u))*(1+ond*Math.sin(u*26));const nx=-Math.sin(a)*Math.cos(yaw),ny=Math.cos(a),nzz=-Math.sin(a)*Math.sin(yaw);const row=[];
    for(const v of [-1,-.5,0,.5,1]){const up=fold*Math.abs(v)*w;const th=t*(1-v*v);row.push([[x+sx*v*w+nx*(up+th),y+ny*(up+th),z+sz*v*w+nzz*(up+th)],[x+sx*v*w+nx*(up-th),y+ny*(up-th),z+sz*v*w+nzz*(up-th)],v,u]);}
    V.push(row);const ds=L/n;x+=Math.cos(a)*Math.cos(yaw)*ds;y+=Math.sin(a)*ds;z+=Math.cos(a)*Math.sin(yaw)*ds;a-=cae/n;}
  const push=(P,v,u,dk)=>{pos.push(...P);const c=(Math.abs(v)<.1?Rb.clone():A.clone().lerp(B,(v>0?.75:.25)+.25*u));c.multiplyScalar(dk?.72:1);col.push(c.r,c.g,c.b);};
  for(let i=0;i<n;i++)for(let j=0;j<4;j++){const a0=V[i][j],b0=V[i][j+1],c2=V[i+1][j+1],d0=V[i+1][j];
    for(const q of [a0,b0,c2,a0,c2,d0])push(q[0],q[2],q[3],0);for(const q of [a0,c2,b0,a0,d0,c2])push(q[1],q[2],q[3],1);}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('color',new THREE.Float32BufferAttribute(col,3));g.computeVertexNormals();return g;}
// normales suaves para el contorno: por posición
function soft(g){const h=g.clone();const p=h.attributes.position,n=h.attributes.normal,M=new Map();const key=i=>Math.round(p.getX(i)*900)+','+Math.round(p.getY(i)*900)+','+Math.round(p.getZ(i)*900);
  for(let i=0;i<p.count;i++){const k=key(i),v=M.get(k)||[0,0,0];v[0]+=n.getX(i);v[1]+=n.getY(i);v[2]+=n.getZ(i);M.set(k,v);}for(let i=0;i<p.count;i++){const v=M.get(key(i)),l=Math.hypot(...v)||1;n.setXYZ(i,v[0]/l,v[1]/l,v[2]/l);}h.deleteAttribute('color');return h;}
const MG=a=>mergeGeometries(a,false);
// ---------- especies ----------
const oval=u=>Math.pow(Math.sin(Math.PI*Math.pow(u,.62)),.8), corazon=u=>u<.12?.75+u*2:Math.pow(1-(u-.12)/.88,.75)*1.0, lanza=u=>Math.sin(Math.PI*Math.pow(u,.45));
const ESP={
 platanera:()=>{const a=[];a.push(cyl([0,-.1,0],[.05,1.15,0],.13,.09,'#8b9a52'));for(let i=0;i<8;i++){const y=i/8*6.28+RR(-.2,.2);a.push(hoja({p:[.05,1.0+i*.03,0],yaw:y,el:RR(1.0,1.35),cae:RR(1.5,2.2),L:RR(1.7,2.3),W:RR(.24,.32),n:9,pf:oval,ond:.05,c0:'#4a7a33',c1:'#7ba648',rib:'#c4cf78'}));}return MG(a);},
 helecho:()=>{const a=[];for(let i=0;i<9;i++){const yw=i/9*6.28+RR(-.2,.2),el=RR(.7,1.15),L=RR(.8,1.15);let x=0,y=0,z=0,b=el;for(let k=0;k<11;k++){const u=k/11,w=.24*Math.sin(Math.PI*Math.pow(u*.92+.08,.6));for(const s of [-1,1])a.push(hoja({p:[x,y,z],yaw:yw+s*1.25,el:b*.3,cae:.5,L:w,W:.038,n:2,pf:u=>1-u*.8,t:.008,c0:'#3f7030',c1:'#639544',rib:'#7fae52'}));const d=L/11;x+=Math.cos(b)*Math.cos(yw)*d;y+=Math.sin(b)*d;z+=Math.cos(b)*Math.sin(yw)*d;b-=1.7/11;}}return MG(a);},
 oreja:()=>{const a=[];for(let i=0;i<7;i++){const yw=i/7*6.28+RR(-.3,.3),h=RR(.7,1.35),r=RR(.2,.45),x=Math.cos(yw)*r,z=Math.sin(yw)*r;a.push(cyl([0,0,0],[x,h,z],.03,.02,'#6d8a45',5));a.push(hoja({p:[x,h,z],yaw:yw,el:RR(-.1,.35),cae:1.1,L:RR(.6,.85),W:RR(.26,.36),n:7,pf:corazon,fold:.12,c0:'#3c6b35',c1:'#5e9248',rib:'#a8c070'}));}return MG(a);},
 mata:()=>{const a=[];for(let i=0;i<16;i++){const yw=R()*6.28,h=RR(.1,.75),r=RR(.05,.3);a.push(hoja({p:[Math.cos(yw)*r,h,Math.sin(yw)*r],yaw:yw,el:RR(.2,1.1),cae:RR(.7,1.4),L:RR(.4,.65),W:RR(.1,.15),n:5,pf:oval,c0:'#476f30',c1:'#76994a',rib:'#a8b868'}));}return MG(a);},
 hierba:()=>{const a=[];for(let i=0;i<12;i++){const yw=R()*6.28;a.push(hoja({p:[RR(-.08,.08),0,RR(-.08,.08)],yaw:yw,el:RR(1.0,1.45),cae:RR(.5,1.3),L:RR(.25,.55),W:.018,n:4,pf:u=>1-u*.9,t:.006,c0:'#5f8236',c1:'#8ba64c',rib:'#9db257'}));}return MG(a);},
 palmera:()=>{const a=[],H=5.4;let x=0;const P=[];for(let k=0;k<=9;k++){P.push([Math.sin(k/9*1.1)*.7,H*k/9,0]);}for(let k=0;k<9;k++)a.push(cyl(P[k],P[k+1],.17-.006*k,.145-.006*k,k%2?'#8a6a48':'#79593c',9));const T=P[9];
   for(let i=0;i<11;i++){const yw=i/11*6.28,el=RR(.35,1.0),L=RR(2.2,2.9);let q=[...T],b=el;for(let k=0;k<17;k++){const u=k/17,w=.62*Math.sin(Math.PI*Math.pow(u*.9+.08,.65));for(const s of [-1,1])a.push(hoja({p:q,yaw:yw+s*(1.15-.5*u),el:b*.4-.1,cae:.9,L:w,W:.045,n:3,pf:u=>1-u*.85,t:.01,c0:'#47732f',c1:'#75a044',rib:'#8fb155'}));const d=L/17,q2=[q[0]+Math.cos(b)*Math.cos(yw)*d,q[1]+Math.sin(b)*d,q[2]+Math.cos(b)*Math.sin(yw)*d];a.push(cyl(q,q2,.028*(1-u)+.008,.028*(1-u)+.006,'#9aa257',4));q=q2;b-=1.9/17;}}
   for(let i=0;i<5;i++){const g=new THREE.IcosahedronGeometry(.13,1);g.translate(T[0]+Math.cos(i*1.25)*.24,T[1]-.2,Math.sin(i*1.25)*.24);a.push(paint(g,'#7a5a34'));}return MG(a);},
 bambu:()=>{const a=[];for(let i=0;i<9;i++){const x=RR(-.5,.5),z=RR(-.4,.4),H=RR(4,7),lx=RR(-.7,.7),lz=RR(-.5,.5),n=12;for(let k=0;k<n;k++){const u=k/n,v=(k+1)/n,f=t=>[x+lx*t*t,H*t,z+lz*t*t],r=.05*(1-u*.5);a.push(cyl(f(u),f(v),r,r*.96,k%2?'#93a452':'#a3b25f',7));a.push(cyl([f(v)[0],f(v)[1]-.02,f(v)[2]],[f(v)[0],f(v)[1]+.02,f(v)[2]],r*1.25,r*1.25,'#6e7e3a',7));
     if(k>4)for(let j=0;j<3;j++)a.push(hoja({p:f(v),yaw:R()*6.28,el:RR(-.1,.7),cae:1,L:RR(.35,.6),W:.05,n:3,pf:lanza,c0:'#5c8a36',c1:'#8cb04e',rib:'#a6bf62'}));}}return MG(a);},
 // árbol grande de selva: raíces en aleta, tronco grueso, lianas y copa de hojas grandes muy arriba
 arbol:()=>{const a=[],H=11;for(let k=0;k<8;k++){const r=.62*Math.pow(1-k/8,.6)+.32,r2=.62*Math.pow(1-(k+1)/8,.6)+.32;a.push(cyl([Math.sin(k*.6)*.1,H*k/8-.4,0],[Math.sin((k+1)*.6)*.1,H*(k+1)/8-.4,0],r,r2,k%2?'#7b6146':'#846a4d',12));}
   for(let i=0;i<6;i++){const y=i/6*6.28+RR(-.2,.2);const s=new THREE.Shape();s.moveTo(0,-.3);s.lineTo(RR(1.5,2.0),-.3);s.quadraticCurveTo(.75,.25,.45,2.4);s.lineTo(0,2.4);const g=new THREE.ExtrudeGeometry(s,{depth:.13,bevelEnabled:true,bevelSize:.04,bevelThickness:.04,bevelSegments:1});g.translate(0,0,-.065);g.rotateY(-y);a.push(paint(g,i%2?'#755b41':'#80664a'));}
   for(let i=0;i<4;i++){const y=R()*6.28,x=Math.cos(y)*.75,z=Math.sin(y)*.75;let q=[x,H*.85,z];for(let k=0;k<9;k++){const q2=[x+Math.sin(k*.9+i)*.09,H*.85*(1-(k+1)/9.5),z+Math.cos(k*.7)*.07];a.push(cyl(q,q2,.035,.035,'#5f6a38',5));if(k%2)a.push(hoja({p:q2,yaw:y+RR(-1,1),el:.1,cae:1.2,L:.4,W:.13,n:4,pf:corazon,c0:'#456f33',c1:'#6d9648'}));q=q2;}}
   for(let i=0;i<60;i++){const y=R()*6.28,r=RR(.3,3.4),h=H+RR(-1.6,1.4)-r*.25;a.push(hoja({p:[Math.cos(y)*r,h,Math.sin(y)*r],yaw:y+RR(-.6,.6),el:RR(-.2,.6),cae:1.1,L:RR(1.0,1.6),W:RR(.32,.5),n:5,pf:oval,c0:'#3a6130',c1:'#5f8a42',rib:'#86a656'}));}
   for(let i=0;i<7;i++){const y=i/7*6.28;a.push(cyl([0,H-1.6,0],[Math.cos(y)*2.6,H-.2,Math.sin(y)*2.6],.16,.05,'#7b6146',6));}return MG(a);},
 // penacho del TELÓN: hojas anchas de selva; es lo que el disparo corta (cae entero)
 penacho:()=>{const a=[];for(let i=0;i<11;i++){const y=i/11*6.28+RR(-.25,.25);a.push(hoja({p:[Math.cos(y)*.05,RR(0,.75),Math.sin(y)*.05],yaw:y,el:RR(.55,1.35),cae:RR(1.2,2.1),L:RR(.9,1.5),W:RR(.17,.27),n:8,pf:i%3?oval:lanza,ond:.04,c0:'#497634',c1:'#79a249',rib:'#bccb74'}));}a.push(cyl([0,-.02,0],[0,.8,0],.045,.03,'#8b9a52',6));return MG(a);},
 tocon:()=>{const a=[];for(let i=0;i<3;i++){const x=RR(-.12,.12),z=RR(-.1,.1);a.push(cyl([x,-.05,z],[x*1.1,RR(.42,.6),z*1.1],.045,.04,'#8b9a52',6));}for(let i=0;i<5;i++){const y=R()*6.28;a.push(hoja({p:[0,.02,0],yaw:y,el:.9,cae:1.8,L:RR(.35,.6),W:.09,n:5,pf:oval,c0:'#466e30',c1:'#6d9543'}));}return MG(a);},
};
export function build(scene,{GRAD,inkM,inkThin,tex,blot}){
  const leafM=new THREE.MeshToonMaterial({vertexColors:true,gradientMap:GRAD}),T3=(c,e)=>new THREE.MeshToonMaterial(Object.assign({color:c,gradientMap:GRAD},e||{}));
  const G={},M4=new THREE.Matrix4(),Q=new THREE.Quaternion(),E=new THREE.Euler(),V=new THREE.Vector3(),S=new THREE.Vector3(),tint=new THREE.Color();
  const POOL=[];
  // varias variantes de cada especie para que no se note la repetición
  function siembra(kind,list,{ink=inkThin,vari=2,shadow=true,name}={}){for(let v=0;v<vari;v++){const L=list.filter((_,i)=>i%vari===v);if(!L.length)continue;const g=ESP[kind]();const m=new THREE.InstancedMesh(g,leafM,L.length);m.name=(name||'hojas')+'_'+kind;m.castShadow=shadow;m.receiveShadow=true;m.frustumCulled=false;
     L.forEach((o,i)=>{V.set(...o.p);E.set(o.rx||0,o.ry??R()*6.28,o.rz||0);Q.setFromEuler(E);S.setScalar(o.s||1);M4.compose(V,Q,S);m.setMatrixAt(i,M4);const k=o.k??RR(.86,1.12);tint.setRGB(k*(o.cal||1),k,k*.95);m.setColorAt(i,tint);});scene.add(m);
     let im=null;if(ink){im=new THREE.InstancedMesh(soft(g),ink,L.length);im.instanceMatrix=m.instanceMatrix;im.frustumCulled=false;im.name=m.name+'_ink';scene.add(im);}POOL.push({m,im,L,kind});}}
  const at=(x,z,o={})=>Object.assign({p:[x,gy(x,z)-.03,z]},o);
  const libre=(x,z)=>Math.hypot(x*.82,z-1.2)>7.4;       // fuera del claro
  const enFila=(x,z)=>Math.abs(x)<4.6&&z<TZ1+.5&&z>-10.2; // hueco de los cinco y su telón
  const reparte=(n,x0,x1,z0,z1,ok,o)=>{const L=[];let t=0;while(L.length<n&&t++<n*30){const x=RR(x0,x1),z=RR(z0,z1);if(ok(x,z))L.push(at(x,z,o?o(x,z):{}));}return L;};
  // --- telón: 3 filas de penachos (caen) sobre tallos que se quedan ---
  const TL=[],TK=[];for(let f=0;f<3;f++)for(let i=0;i<13;i++){const x=-5.4+i*.9+(f%2)*.45+RR(-.12,.12),z=TZ0+(TZ1-TZ0)*f/2+RR(-.12,.12);TK.push(at(x,z,{s:RR(.95,1.15)}));TL.push({p:[x,gy(x,z)+CORTE-.08,z],s:RR(1.25,1.5),f,x,k:RR(.86,1.1)});}
  siembra('tocon',TK,{vari:3,name:'tallos'});siembra('penacho',TL,{vari:3,name:'telon',ink:inkM});
  const TELON=POOL.filter(o=>o.kind==='penacho');
  // --- la selva alrededor ---
  const bosque=(x,z)=>libre(x,z)&&!enFila(x,z);
  siembra('arbol',[[-7.2,-9.6,1.05],[6.9,-10.4,1.1],[-1.6,-13.6,1.2],[3.4,-15,1.0],[-10.5,-3.5,1.1],[10.4,-2.4,1.15],[-9.4,6.4,1.0],[9.6,7.6,1.1],[-2.5,12.5,1.15],[5.2,13,1.05],[-14,-13,1.2],[13.5,-14,1.2],[0.5,-20,1.3],[-7,-19,1.2],[8,-21,1.3],[-16,3,1.2],[16,3,1.2],[-12,14,1.2],[13,15,1.2]].map(([x,z,s])=>at(x,z,{s})),{vari:3,ink:inkM});
  siembra('palmera',[[-5.6,-11.2,.95],[5.2,-12.2,1.0],[-9.2,1.4,.9],[9.0,2.6,.95],[-6.4,9.6,1],[2.0,11,1.05],[-12,-8,1.1],[12,-7,1.1],[8,11,1],[0,-17,1.2],[-4,-18,1.1]].map(([x,z,s])=>at(x,z,{s})),{vari:2});
  siembra('bambu',[[-8.6,-6.6],[8.4,-6.6],[-10.4,3.8],[10.6,5.2],[-4.2,-13],[1.4,-12.4],[-5,12],[11,-11],[-12,-11]].map(([x,z])=>at(x,z)),{vari:2});
  siembra('platanera',[...reparte(34,-15,15,-19,-9.6,bosque,()=>({s:RR(.9,1.4)})),...reparte(16,-15,-7,-8,12,bosque,()=>({s:RR(.8,1.25)})),...reparte(16,7,15,-8,12,bosque,()=>({s:RR(.8,1.25)})),...reparte(14,-10,10,8.6,15,bosque,()=>({s:RR(.8,1.2)}))],{vari:3});
  siembra('oreja',[...reparte(40,-13,13,-16,-6,bosque,()=>({s:RR(.8,1.35)})),...reparte(46,-13,13,-6,14,bosque,()=>({s:RR(.75,1.25)}))],{vari:3});
  siembra('mata',[...reparte(70,-14,14,-17,14,bosque,()=>({s:RR(.9,1.7)}))],{vari:3});
  siembra('helecho',[...reparte(60,-12,12,-12,12,bosque,()=>({s:RR(.8,1.3)})),...[[-5.6,-3.2],[5.8,-2.2],[-6.2,3.4],[6.0,4.6],[-4.6,-4.6],[4.9,-4.4]].map(([x,z])=>at(x,z,{s:RR(.7,1)}))],{vari:3});
  siembra('hierba',reparte(260,-9,9,-6,9,(x,z)=>Math.hypot(x*.8,z-1)>2.6||R()<.12,()=>({s:RR(.6,1.25)})),{vari:3});
  // selva lejana: muro de fondo para que nunca se vea un hueco vacío
  siembra('platanera',reparte(120,-34,34,-34,34,(x,z)=>Math.hypot(x,z)>19&&Math.hypot(x,z)<34,()=>({s:RR(1.8,3.0),k:RR(.7,.95)})),{vari:2,ink:null,shadow:false,name:'hojas_lejos'});
  siembra('arbol',reparte(26,-36,36,-36,36,(x,z)=>Math.hypot(x,z)>22,()=>({s:RR(1.1,1.7),k:RR(.72,.95)})),{vari:2,ink:null,shadow:false,name:'hojas_lejos'});
  // --- suelo ---
  const gt=tex(512,512,(g,w,h)=>{g.fillStyle='#fff';g.fillRect(0,0,w,h);blot(g,w,h,60,['#e4e0d8','#f2efe8'],18,60,.45);for(let i=0;i<240;i++){g.fillStyle=['#d2c8b4','#e9e2d2','#c9c0a6'][i%3];g.globalAlpha=.55;g.beginPath();g.ellipse(R()*w,R()*h,3+R()*7,1.5+R()*3,R()*3,0,7);g.fill();}g.globalAlpha=1;});gt.repeat.set(24,24);
  {const g=new THREE.PlaneGeometry(90,90,180,180);g.rotateX(-Math.PI/2);const p=g.attributes.position,c=new Float32Array(p.count*3),D=C('#a4875a'),D2=C('#8f7449'),Mz=C('#7d8a48'),F=C('#5d6b38'),q=new THREE.Color();
   for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i);p.setY(i,gy(x,z));const d=Math.hypot(x*.82,z-1.2)+.7*nz(x*1.3,z*1.3);q.copy(D).lerp(D2,clamp(.5+.4*nz(x*2.1,z*1.7)));q.lerp(Mz,ss(4.2,6.8,d)).lerp(F,ss(7.5,11,d));c[i*3]=q.r;c[i*3+1]=q.g;c[i*3+2]=q.b;}
   g.setAttribute('color',new THREE.BufferAttribute(c,3));g.computeVertexNormals();const m=new THREE.Mesh(g,new THREE.MeshToonMaterial({map:gt,vertexColors:true,gradientMap:GRAD}));m.receiveShadow=true;m.name='campo';scene.add(m);}
  // --- atrezo del campamento ---
  const add=(geo,mat,p,r=[0,0,0],ink=inkM,parent=scene,name='atrezo')=>{const m=new THREE.Mesh(geo,mat);m.position.set(...p);m.rotation.set(...r);m.castShadow=m.receiveShadow=true;m.name=name;if(ink){m.add(new THREE.Mesh(soft(geo.index?geo.toNonIndexed():geo),ink));}parent.add(m);return m;};
  const madera=tex(256,256,(g,w,h)=>{g.fillStyle='#b98a55';g.fillRect(0,0,w,h);for(let i=0;i<40;i++){g.strokeStyle=['#9a6f40','#cfa069'][i%2];g.globalAlpha=.45;g.lineWidth=2+R()*3;const y=R()*h;g.beginPath();g.moveTo(0,y);g.bezierCurveTo(w*.3,y+8,w*.7,y-8,w,y+4);g.stroke();}g.globalAlpha=1;for(let i=1;i<4;i++){g.fillStyle='#7c5630';g.fillRect(0,i*64-2,w,4);}});
  const corteza=tex(256,256,(g,w,h)=>{g.fillStyle='#7d6246';g.fillRect(0,0,w,h);for(let i=0;i<50;i++){g.strokeStyle=['#5f4830','#987a58'][i%2];g.globalAlpha=.55;g.lineWidth=3+R()*4;const x=R()*w;g.beginPath();g.moveTo(x,0);g.bezierCurveTo(x+10,h*.3,x-10,h*.7,x+4,h);g.stroke();}g.globalAlpha=1;});
  const anillos=tex(256,256,(g,w,h)=>{g.fillStyle='#d9b47c';g.fillRect(0,0,w,h);for(let r=12;r<150;r+=11){g.strokeStyle='#b0854e';g.lineWidth=3;g.beginPath();g.ellipse(w/2+3,h/2,r,r*.95,0,0,7);g.stroke();}g.strokeStyle='#8a6236';g.lineWidth=4;g.beginPath();g.moveTo(w/2,h/2);g.lineTo(w*.93,h*.4);g.stroke();});
  // TOCÓN-YUNQUE donde aplasta la escopeta, con una placa de hierro encima
  const [tx,,tz]=INFO89.yunque;{const g=new THREE.CylinderGeometry(.36,.45,.52,16);add(g,[T3(0xffffff,{map:corteza}),T3(0xffffff,{map:anillos}),T3(0x7d6246)],[tx,gy(tx,tz)+.22,tz]);
   for(let i=0;i<5;i++){const a=i*1.26+.3;add(new THREE.ConeGeometry(.12,.5,6),T3(0x755b41),[tx+Math.cos(a)*.42,.1,tz+Math.sin(a)*.42],[Math.sin(a)*.9,0,-Math.cos(a)*.9]);}
   add(new THREE.BoxGeometry(.5,.05,.34),T3(0x6b7076),[tx,gy(tx,tz)+.505,tz],[0,.1,0]);}
  // sacos terreros en arco delante (bajos, de cara a la selva)
  const sacoT=tex(256,256,(g,w,h)=>{g.fillStyle='#cdbb8c';g.fillRect(0,0,w,h);g.globalAlpha=.16;for(let y=0;y<h;y+=7){g.fillStyle='#94824f';g.fillRect(0,y,w,2);}g.globalAlpha=1;blot(g,w,h,16,['#b9a674','#dccb9e'],14,40,.35);});
  const sg=new THREE.SphereGeometry(1,16,10);{const p=sg.attributes.position;for(let i=0;i<p.count;i++){const f=v=>Math.sign(v)*Math.pow(Math.abs(v),.62);p.setXYZ(i,f(p.getX(i))*.34,f(p.getY(i))*.13,f(p.getZ(i))*.2);}sg.computeVertexNormals();}
  const saco=(x,y,z,ry)=>add(sg,T3(0xffffff,{map:sacoT}),[x,y,z],[RR(-.05,.05),ry,RR(-.06,.06)]);
  for(const [a0,a1,n,h] of [[-2.65,-2.05,6,3],[-1.05,-.45,6,3]])for(let r=0;r<h;r++)for(let i=0;i<n-(r===2?1:0);i++){const a=a0+(a1-a0)*(i+(r%2)*.5)/(n-1),rad=5.2,x=Math.cos(a)*rad,z=1.2+Math.sin(a)*rad*.95;saco(x,gy(x,z)+.12+r*.225,z,-a+Math.PI/2);}
  // cajas de munición y bidón
  const caja=(x,y,z,ry,s=1)=>{const g=add(new THREE.BoxGeometry(.72*s,.42*s,.44*s),T3(0xffffff,{map:madera}),[x,y+.21*s,z],[0,ry,0]);for(const k of [-1,1])add(new THREE.BoxGeometry(.05*s,.44*s,.46*s),T3(0x7a5a34),[k*.27*s,0,0],[0,0,0],inkThin,g);return g;};
  caja(3.9,gy(3.9,1.4),1.4,.3);caja(3.85,.42,1.42,.05,.92);caja(4.6,gy(4.6,.9),.9,-.4);caja(-4.2,gy(-4.2,2.6),2.6,.7);
  {const b=add(new THREE.CylinderGeometry(.3,.3,.86,18),T3(0x6f7b52),[4.75,.43,2.1]);for(const y of [-.18,.18])add(new THREE.TorusGeometry(.305,.02,6,24),T3(0x5b6643),[0,y,0],[Math.PI/2,0,0],inkThin,b);}
  // tienda de lona, hoguera con olla, hamaca y cuerda con ropa
  const lona=tex(256,256,(g,w,h)=>{g.fillStyle='#9aa070';g.fillRect(0,0,w,h);blot(g,w,h,20,['#868d5e','#adb281'],20,54,.4);});
  {const s=new THREE.Shape([[-1.35,0],[0,1.75],[1.35,0],[1.27,0],[0,1.64],[-1.27,0]].map(q=>new THREE.Vector2(...q)));const t=new THREE.Group();t.name='tienda';t.position.set(-3.9,gy(-3.9,5.6),5.6);t.rotation.y=.62;scene.add(t);add(new THREE.ExtrudeGeometry(s,{depth:2.4,bevelEnabled:false}),T3(0xffffff,{map:lona,side:THREE.DoubleSide}),[0,0,-1.2],[0,0,0],inkM,t);
   add(new THREE.CylinderGeometry(.035,.035,1.8,8),T3(0x8b6a44),[0,.9,1.1],[0,0,0],inkThin,t);const f=new THREE.Shape([[-1.3,0],[0,1.66],[1.3,0]].map(q=>new THREE.Vector2(...q)));add(new THREE.ShapeGeometry(f),new THREE.MeshBasicMaterial({color:0x2e2f22,side:THREE.DoubleSide}),[0,0,-.9],[0,0,0],null,t);add(new THREE.BoxGeometry(.7,.14,1.5),T3(0x7a6a4c),[.35,.08,.1],[0,0,0],inkThin,t);}
  const [hx,,hz]=INFO89.hoguera;for(let i=0;i<9;i++){const a=i/9*6.28;add(new THREE.DodecahedronGeometry(.13,0),T3(i%2?0x9a948a:0x867f74),[hx+Math.cos(a)*.42,.05,hz+Math.sin(a)*.42],[i,i*2,0]);}
  for(let i=0;i<5;i++){const a=i*1.25;add(new THREE.CylinderGeometry(.045,.05,.62,7),T3(0x5f4830),[hx+Math.cos(a)*.13,.14,hz+Math.sin(a)*.13],[Math.sin(a)*1.05,0,-Math.cos(a)*1.05],inkThin);}
  for(const s of [-1,1])add(new THREE.CylinderGeometry(.03,.035,1.15,7),T3(0x7d6246),[hx+s*.6,.55,hz],[0,0,s*.06],inkThin);add(new THREE.CylinderGeometry(.022,.022,1.4,7),T3(0x7d6246),[hx,1.08,hz],[0,0,Math.PI/2],inkThin);
  {const o=add(new THREE.CylinderGeometry(.2,.17,.26,16),T3(0x4d5054),[hx,.6,hz]);add(new THREE.TorusGeometry(.2,.015,6,20),T3(0x6d7074),[0,.13,0],[Math.PI/2,0,0],inkThin,o);add(new THREE.TorusGeometry(.19,.01,5,16,Math.PI),T3(0x3a3c40),[0,.12,0],[0,0,0],null,o);}
  const LL=[];for(let i=0;i<5;i++){const m=new THREE.Mesh(new THREE.ConeGeometry(.09-.01*i,.34,8),new THREE.MeshBasicMaterial({color:[0xffa23a,0xffc85a,0xf47a2a][i%3]}));m.position.set(hx+Math.cos(i*1.3)*.07,.28,hz+Math.sin(i*1.3)*.07);m.name='llama';scene.add(m);LL.push(m);}
  // tronco caído (banco)
  {const m=add(new THREE.CylinderGeometry(.24,.27,2.5,14),[T3(0xffffff,{map:corteza}),T3(0xffffff,{map:anillos}),T3(0xffffff,{map:anillos})],[-2.7,.2,3.3],[0,.45,Math.PI/2]);}
  // piedras con musgo
  for(const [x,z,s] of [[-5.3,-2.2,.5],[5.5,-1.0,.42],[2.6,-5.2,.33],[-2.9,-5.4,.4],[6.2,3.4,.6],[-6.0,1.5,.5],[1.4,6.6,.4]]){const g=new THREE.IcosahedronGeometry(s,1);const p=g.attributes.position;for(let i=0;i<p.count;i++){const k=1+.13*Math.sin(p.getX(i)*7/s*.4+p.getZ(i)*5/s*.4+x);p.setXYZ(i,p.getX(i)*k*1.15,p.getY(i)*k*.72,p.getZ(i)*k);}g.computeVertexNormals();add(g,T3(0x8d897b),[x,gy(x,z)+s*.2,z]);}
  // rayos de sol que bajan entre las copas
  const rt=tex(64,256,(g,w,h)=>{g.clearRect(0,0,w,h);const a=g.createLinearGradient(0,0,0,h);a.addColorStop(0,'rgba(255,244,190,.0)');a.addColorStop(.25,'rgba(255,244,190,.55)');a.addColorStop(1,'rgba(255,244,190,0)');g.fillStyle=a;g.fillRect(0,0,w,h);g.globalCompositeOperation='destination-in';const b=g.createLinearGradient(0,0,w,0);b.addColorStop(0,'rgba(0,0,0,0)');b.addColorStop(.5,'#000');b.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=b;g.fillRect(0,0,w,h);});rt.wrapS=rt.wrapT=THREE.ClampToEdgeWrapping;
  const RAY=[];for(const [x,z,w] of [[-4.4,-5.2,1.6],[-1.2,-10.8,2.0],[3.2,-6.0,1.3],[6.2,-9.5,2.2],[-7.5,-1.5,1.8],[7.6,2.5,1.7],[0.8,9.5,2.4],[-6,8,2]]){const m=new THREE.Mesh(new THREE.PlaneGeometry(w,12),new THREE.MeshBasicMaterial({map:rt,transparent:true,opacity:.32,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide,fog:false}));m.position.set(x,5,z);m.rotation.z=.32;m.name='rayo';scene.add(m);RAY.push(m);}
  // ---------- JARDÍN ----------
  {const J=new THREE.Group();J.position.x=JX;J.name='jardin';scene.add(J);const cesped=tex(512,512,(g,w,h)=>{g.fillStyle='#8fae56';g.fillRect(0,0,w,h);for(let i=0;i<8;i++){g.fillStyle=i%2?'#88a750':'#97b55e';g.fillRect(i*64,0,64,h);}for(let i=0;i<700;i++){g.strokeStyle=['#7b9a46','#a7c26a'][i%2];g.globalAlpha=.5;g.lineWidth=2;const x=R()*w,y=R()*h;g.beginPath();g.moveTo(x,y);g.lineTo(x+R()*5-2,y-8-R()*6);g.stroke();}g.globalAlpha=1;});cesped.repeat.set(8,8);
   const pl=new THREE.Mesh(new THREE.PlaneGeometry(60,60),T3(0xffffff,{map:cesped}));pl.rotation.x=-Math.PI/2;pl.receiveShadow=true;pl.name='campo';J.add(pl);
   // casa con porche, puerta, ventanas con macetas y chimenea
   const pared=tex(256,256,(g,w,h)=>{g.fillStyle='#ead9b4';g.fillRect(0,0,w,h);for(let i=0;i<9;i++){g.fillStyle='#d3bf95';g.fillRect(0,i*28,w,3);}});pared.repeat.set(3,2);const teja=tex(256,256,(g,w,h)=>{g.fillStyle='#a8583c';g.fillRect(0,0,w,h);for(let y=0;y<8;y++)for(let x=0;x<9;x++){g.fillStyle=(x+y)%2?'#b5654666':'#96492f66';g.beginPath();g.arc(x*32+(y%2)*16,y*32,17,0,Math.PI);g.fill();g.strokeStyle='#7d3a26';g.lineWidth=2;g.stroke();}});teja.repeat.set(3,2);
   add(new THREE.BoxGeometry(9,3.2,4),T3(0xffffff,{map:pared}),[-1.5,1.6,-8],[0,0,0],inkM,J);{const s=new THREE.Shape([[-2.5,0],[0,1.9],[2.5,0]].map(q=>new THREE.Vector2(...q)));add(new THREE.ExtrudeGeometry(s,{depth:9.8,bevelEnabled:false}),T3(0xffffff,{map:teja}),[-6.4,3.2,-8],[0,Math.PI/2,0],inkM,J);}
   add(new THREE.BoxGeometry(.7,1.5,.7),T3(0xa66a4c),[1.4,4.9,-8.4],[0,0,0],inkM,J);
   add(new THREE.BoxGeometry(1.15,2.2,.1),T3(0x5d7a6a),[-1.4,1.1,-5.98],[0,0,0],inkM,J);add(new THREE.SphereGeometry(.05,10,8),T3(0xd8b048),[-1.0,1.1,-5.9],[0,0,0],inkThin,J);add(new THREE.BoxGeometry(1.7,.14,.8),T3(0xb8a888),[-1.4,.07,-5.6],[0,0,0],inkM,J);
   for(const x of [-4.2,1.5]){add(new THREE.BoxGeometry(1.5,1.2,.1),T3(0xf2ead6),[x,1.85,-5.98],[0,0,0],inkM,J);add(new THREE.BoxGeometry(1.25,.98,.06),T3(0xa9c6cf),[x,1.85,-5.92],[0,0,0],inkThin,J);add(new THREE.BoxGeometry(.06,.98,.08),T3(0xf2ead6),[x,1.85,-5.89],[0,0,0],null,J);add(new THREE.BoxGeometry(1.5,.22,.3),T3(0x9a6a40),[x,1.14,-5.8],[0,0,0],inkM,J);
     for(let k=0;k<7;k++){add(new THREE.IcosahedronGeometry(.1,1),T3([0xc9564a,0xe0b04c,0xd98aa0][k%3]),[x-.6+k*.2,1.36+.05*(k%2),-5.76],[0,0,0],inkThin,J);}}
   // valla blanca y seto
   for(let i=0;i<44;i++){const x=-11+i*.52;if(x>-7&&x<4)continue;add(new THREE.BoxGeometry(.2,1.05,.06),T3(0xeee6d2),[x,.52,-6.2],[0,0,0],inkThin,J);}for(const y of [.35,.8]){add(new THREE.BoxGeometry(7.5,.1,.05),T3(0xe2d8c0),[8,y,-6.26],[0,0,0],inkThin,J);add(new THREE.BoxGeometry(5,.1,.05),T3(0xe2d8c0),[-9.2,y,-6.26],[0,0,0],inkThin,J);}
   for(const s of [-1,1])for(let i=0;i<26;i++){add(new THREE.BoxGeometry(.06,1.05,.2),T3(0xeee6d2),[s*(s>0?11.8:11.4),.52,-6+i*.52],[0,0,0],inkThin,J);}
   // grifo en un poste, con el que empieza la manguera
   add(new THREE.CylinderGeometry(.05,.05,.9,10),T3(0x7c8288),[INFO89.grifo[0]-JX,.45,INFO89.grifo[2]],[0,0,0],inkM,J);add(new THREE.CylinderGeometry(.035,.035,.24,10),T3(0xc2a04a),[INFO89.grifo[0]-JX,.82,INFO89.grifo[2]+.1],[Math.PI/2,0,0],inkThin,J);add(new THREE.TorusGeometry(.08,.02,6,14),T3(0xb0483c),[INFO89.grifo[0]-JX,.95,INFO89.grifo[2]],[Math.PI/2,0,0],inkThin,J);
   // carretilla, regadera y pelota
   const ca=new THREE.Group();ca.position.set(-6.8,0,-3.6);ca.rotation.y=.6;J.add(ca);add(new THREE.BoxGeometry(.8,.35,.55),T3(0x6f8a5a),[0,.5,0],[0,0,.1],inkM,ca);add(new THREE.CylinderGeometry(.2,.2,.08,16),T3(0x3a3632),[.6,.2,0],[Math.PI/2,0,0],inkM,ca);for(const s of [-1,1])add(new THREE.CylinderGeometry(.025,.025,1.2,6),T3(0x8b6a44),[-.55,.48,s*.24],[0,0,1.4],inkThin,ca);
   add(new THREE.SphereGeometry(.2,16,12),T3(0xc96a4c),[5.6,.2,-3.4],[0,0,0],inkM,J);
   const v=(L,k,o)=>siembra(k,L.map(([x,z,s])=>({p:[JX+x,0,z],s})),Object.assign({name:'hojas_jardin'},o));
   v([[-8.4,-5.4,1],[-9.6,-5.2,1.1],[4.4,-5.4,1],[6,-5.5,1.1],[7.6,-5.4,1],[9.4,-5.3,1.1],[-10.6,-2,1],[10.8,-2,1],[10.7,1,1.1],[-10.6,2,1.1],[-5.8,-5.6,.7],[3.4,-5.6,.7]],'mata');
   v(Array.from({length:70},()=>[RR(-10,10),RR(-5,8),RR(.3,.6)]),'hierba');
   // árboles redondos detrás
   for(const [x,z,s] of [[-13,-12,1.3],[8.5,-13,1.5],[14,-10,1.2],[-18,-14,1.6],[19,-15,1.7],[4,-17,1.6],[-7,-18,1.7],[-15,-3,1.2],[16,-1,1.3]]){add(new THREE.CylinderGeometry(.22*s,.3*s,2.4*s,10),T3(0x7d6246),[x,1.2*s,z],[0,0,0],inkM,J);for(const [a,b,c,r] of [[0,3.4,0,1.5],[-1,2.8,.3,1.1],[1.05,2.9,.2,1.15],[.2,4.4,-.2,1.05]])add(new THREE.IcosahedronGeometry(r*s,3),T3([0x7b9a4c,0x8aa856][Math.abs(x|0)%2]),[x+a*s,b*s,z+c*s],[0,0,0],inkM,J,'copa');}
  }
  // ---------- animación por fotograma ----------
  const mt=new THREE.Matrix4(),e2=new THREE.Euler(),q2=new THREE.Quaternion(),p2=new THREE.Vector3(),s2=new THREE.Vector3();
  // s.telon = segundos desde que la perdigonada llega al telón (null = entero). Cada penacho cae a su tiempo (del centro hacia los lados) y queda tumbado.
  // s.brisa = 0..1 fuerza del viento · s.tiembla = {x, a}: una mata que se mueve (la rama que cruje)
  function anim(s){const t=s.t||0,b=s.brisa??1;let gi=0;for(const o of TELON){o.L.forEach((l,i)=>{const h0=l.h0??(l.h0=R()*6.28),wv=Math.sin(t*1.7+l.x*.8+l.f)*.035*b;let dy=0,rx=0,rz=wv,dz=0,dx=0,sy=1;
      if(s.abre){const k=s.abre*(1-ss(3.2,4.6,Math.abs(l.x)));dy=-k*(.62+.12*(2-l.f));sy=1-.45*k;}   // las hojas se apartan para ver a los cinco (la cámara se mete entre ellas)

      if(s.tiembla){const k=Math.exp(-Math.pow((l.x-s.tiembla.x)/.7,2));rz+=k*s.tiembla.a*Math.sin(t*31+l.f*2);}
      if(s.telon!=null){const u=s.telon-Math.abs(l.x)*.035-l.f*.03;if(u>0){const hmax=l.p[1]-gy(l.x,l.p[2])-.06,f=Math.min(hmax,4.6*u*u+.2*u);dy=-f;const k=clamp(f/hmax);const lado=((i*7+l.f*3)%2?1:-1),vu=Math.sin(Math.PI*k);sy=1-.88*k;rx=vu*.45;rz=wv*(1-k)+lado*vu*.35;dz=k*.35*(((i*13)%5)/5-.2);dx=lado*k*.12;}}
      // s.ola = {t: s desde que empieza, x0, v: s por metro}: las matas caen de izquierda a derecha, cada una a su tiempo, volcando hacia donde va la ola
      if(s.ola){const u=s.ola.t-Math.max(0,l.x-s.ola.x0)*s.ola.v-l.f*.035;if(u>0){const hmax=l.p[1]-gy(l.x,l.p[2])-.06,f=Math.min(hmax,3.4*u*u+.12*u);dy=-f;const k=clamp(f/hmax),vu=Math.sin(Math.PI*k);sy=1-.88*k;rz=wv*(1-k)-vu*.55;rx=vu*.25;dx=.16*k;dz=k*.3*(((i*13)%5)/5-.2);}}
      // s.corte = {x, a}: por donde ya ha pasado el corte la mata da un respingo y sigue en pie
      if(s.corte&&l.x<s.corte.x){const c=s.corte.x-l.x;rz+=.10*Math.exp(-c*1.1)*Math.sin(c*5)*s.corte.a;dy-=.03;}
      p2.set(l.p[0]+dx,l.p[1]+dy,l.p[2]+dz);e2.set(rx,h0,rz,'XZY');q2.setFromEuler(e2);s2.set(l.s,l.s*sy,l.s);mt.compose(p2,q2,s2);o.m.setMatrixAt(i,mt);});o.m.instanceMatrix.needsUpdate=true;}
    LL.forEach((m,i)=>{m.scale.set(1+.2*Math.sin(t*11+i*2),1+.35*Math.sin(t*13+i*1.7),1);});RAY.forEach((m,i)=>{m.material.opacity=(s.rayos??1)*(.26+.08*Math.sin(t*.7+i*1.9));});}
  return {anim,ESP,soft,leafM};
}
export const INFO89={yunque:[.0,.8,1.0],hoguera:[2.4,0,3.6],grifo:[JX-5.4,.85,1.2]};
