# Genera scene89.js a partir de scene88.js (mismo motor: cielo, tinta, profundidad): quita la trinchera de Blender y pone selva89.js + objetos del 89.
import re,os
D=os.path.dirname(os.path.abspath(__file__)); s=open(D+'/../../88_arpista/three/scene88.js').read()
def sub(a,b,n=1):
    global s
    assert a in s,a[:70]; s=s.replace(a,b,n)
sub("import GLB from './glb88.js';\nimport INFO88 from './info88.js';","import {build,INFO89,gy,EZ,JX} from './selva89.js';\nconst INFO88={poste:[0,-50,0],agujero:[0,-50,-1],humos:[[INFO89.hoguera[0],.75,INFO89.hoguera[2],.07]]};window.FLAG_POS=[5.6,0,-.9];window.FLAG_ROT=-.35;")
# tinta que también vale para plantas instanciadas
sub("vertexShader:'uniform float k;void main(){vec4 mv=modelViewMatrix*vec4(position,1.);vec3 n=normalize(normalMatrix*normal);",
    "vertexShader:'uniform float k;void main(){vec4 pp=vec4(position,1.);vec3 nn=normal;\\n#ifdef USE_INSTANCING\\npp=instanceMatrix*pp;nn=mat3(instanceMatrix)*nn;\\n#endif\\nvec4 mv=modelViewMatrix*pp;vec3 n=normalize(normalMatrix*nn);")
# fuera el GLB
i=s.index("new GLTFLoader().parse("); j=s.index("// ---- bandera del canal"); s=s[:i]+s[j:]
s=s.replace("import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';\n","")
# fuera los carteles de la trinchera
i=s.index("[[-1.6,1.8,2.335-.022"); j=s.index("const puffT="); s=s[:i]+s[j:]
sub("[[-5.5,3.65,1.8,.5,12],[7.0,.9,.66,.12,8],","[")
# el humo de incendios del fondo no pega en la selva
s=re.sub(r"for\(const \[x,z\] of \[\[-34,-112\].*?\]\]\)for","for(const [x,z] of [])for",s,1)
# luz de selva
sub("const MOODS={","""const MOODS={
 selva:{top:'#7fb4d8',mid:'#bcd8d8',hor:'#dfe6c2',sun:[-.42,.78,.46],sunCol:'#fff2c0',sunI:2.35,sunL:'#fff0c8',hemi:['#dcebd6','#6f6a44',1.25],fog:['#c3d2a4',11,46],glow:.25,ss:0,cl:['#ffffff',0],stars:0,smoke:0},
 jardin:{top:'#5a9ad6',mid:'#9ccbe8',hor:'#f0ecd2',sun:[-.5,.7,.5],sunCol:'#fff6d8',sunI:2.35,sunL:'#fff2d2',hemi:['#e4eef6','#8a8458',1.25],fog:['#dfe8dc',40,160],glow:.25,ss:0,cl:['#ffffff',1],stars:0,smoke:0},""")
objs=r"""
// ================= 89 · objetos =================
const SELVA=build(scene,{GRAD,inkM,inkThin,tex,blot});window.INFO89=INFO89;
const LERP=(a,b,k)=>a+(b-a)*k,CL=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const addA=(c,o,e)=>new THREE.MeshBasicMaterial(Object.assign({color:c,transparent:true,opacity:o,depthWrite:false,side:THREE.DoubleSide,toneMapped:false},e||{}));
Object.assign(O3MK,{
 // ESCOPETA de corredera. Origen = guardamonte (por donde se agarra), +y = hacia la boca, +z = arriba, x = lado. e.m = 0 boca redonda … 1 PICO DE PATO.
 // e.d = dirección de la boca, e.up = arriba del arma, e.s = escala.
 escopeta3:()=>{const g=new THREE.Group();const st=T88(0x5f666e),st2=T88(0x858c94),wd=T88(0x8a5630),wd2=T88(0x74431f),dk=T88(0x17181a);const L=.92;
  const C=(y0,y1,r,m,z=0,seg=16)=>{const c=ADD(g,new THREE.CylinderGeometry(r,r,y1-y0,seg),m);c.position.set(0,(y0+y1)/2,z);return c;};
  const cu=new THREE.Shape();cu.moveTo(-.02,.035);cu.lineTo(-.1,.02);cu.quadraticCurveTo(-.2,-.015,-.5,-.035);cu.lineTo(-.53,-.175);cu.quadraticCurveTo(-.4,-.165,-.26,-.105);cu.quadraticCurveTo(-.15,-.1,-.08,-.125);cu.quadraticCurveTo(-.05,-.11,-.035,-.05);cu.lineTo(-.02,-.035);
  const cg=new THREE.ExtrudeGeometry(cu,{depth:.046,bevelEnabled:true,bevelSize:.01,bevelThickness:.01,bevelSegments:3,curveSegments:8});cg.translate(0,0,-.023);{const M=new THREE.Matrix4().makeBasis(new THREE.Vector3(0,1,0),new THREE.Vector3(0,0,1),new THREE.Vector3(1,0,0));cg.applyMatrix4(M);}
  ADD(g,cg,wd);const cant=ADD(g,new THREE.BoxGeometry(.062,.022,.155),dk);cant.position.set(0,-.525,-.105);cant.rotation.x=.12;
  const rec=ADD(g,new THREE.BoxGeometry(.066,.27,.1),st);rec.position.set(0,.1,.0);const rec2=ADD(g,new THREE.BoxGeometry(.05,.1,.05),st2,inkThin);rec2.position.set(.012,.13,.012);
  const gm=ADD(g,new THREE.TorusGeometry(.04,.008,6,18),st);gm.position.set(0,.03,-.075);gm.rotation.y=Math.PI/2;const tr=ADD(g,new THREE.BoxGeometry(.012,.012,.045),dk,null);tr.position.set(0,.03,-.07);
  C(.22,.66,.021,st,-.048);const BO=new THREE.Group();g.add(BO);const bomba=ADD(BO,new THREE.CylinderGeometry(.04,.04,.24,16),wd2);bomba.position.set(0,.42,-.045);for(let k=0;k<6;k++){const an=ADD(BO,new THREE.TorusGeometry(.0405,.004,5,18),T88(0x5a3216),null);an.rotation.x=Math.PI/2;an.position.set(0,.34+k*.032,-.045);}
  C(.22,L-.27,.027,st,.018);const ab=ADD(g,new THREE.TorusGeometry(.03,.007,6,18),st2,inkThin);ab.rotation.x=Math.PI/2;ab.position.set(0,.64,.018);
  // tramo de la boca: tubo de 24 lados que se aplasta (los puntos se recalculan con e.m)
  const NS=28,NR=12;const mg=new THREE.BufferGeometry(),pos=new Float32Array((NR*2)*NS*3),idx=[];for(let r=0;r<NR*2-1;r++)for(let i=0;i<NS;i++){const a=r*NS+i,b=r*NS+(i+1)%NS,c=a+NS,d=b+NS;idx.push(a,c,b,b,c,d);}mg.setAttribute('position',new THREE.BufferAttribute(pos,3));mg.setIndex(idx);
  const mz=ADD(g,mg,st2);mz.material.side=THREE.DoubleSide;mz.frustumCulled=false;const boca=new THREE.Mesh(new THREE.CircleGeometry(1,28),new THREE.MeshBasicMaterial({color:0x0c0c0d,side:THREE.DoubleSide}));boca.rotation.x=-Math.PI/2;g.add(boca);
  const mira=ADD(g,new THREE.SphereGeometry(.009,10,8),T88(0xd8b048),inkThin);
  const X=new THREE.Vector3(),Y=new THREE.Vector3(),Z=new THREE.Vector3(),B=new THREE.Matrix4();let last='';
  // e.vib = la punta cimbrea (m) · e.bomba 0..1 = corredera atrás · e.boca 0..1 = el pico se hincha al disparar · e.dent = [abolladura izq, der] 0..1 (cada martillazo hunde un lado)
  g.userData.upd=e=>{const m=e.m??0,vb=e.vib||0,bk=e.boca||0,dn=e.dent||[1,1];BO.position.y=-.13*(e.bomba||0);const K=[m,vb,bk,dn].join();if(K!==last){last=K;const cv=u=>vb*u*u;const y0=L-.28;for(let r=0;r<NR*2;r++){const inn=r>=NR,u=inn?(NR*2-1-r)/(NR-1):r/(NR-1);const f0=m*Math.pow(CL((u-.12)/.88),1.35),th=inn?.0055:0;
     for(let i=0;i<NS;i++){const a=i/NS*Math.PI*2,k=(r*NS+i)*3;const cx=Math.cos(a),f=f0*LERP(dn[0],dn[1],.5+.5*cx);const rx=LERP(.0275,.118,f),rz=LERP(.0275,.0135,f)*(1+2.6*bk*u*u);const ab=1+.03*m*Math.sin(a*5+r)*f;pos[k]=Math.cos(a)*(rx-th)*ab;pos[k+1]=y0+u*.28;pos[k+2]=.018+cv(u)+Math.sin(a)*(rz-th)*ab;}}
    mg.attributes.position.needsUpdate=true;mg.computeVertexNormals();const md=m*(dn[0]+dn[1])/2;boca.position.set(0,L-.02,.018+cv(.93));boca.scale.set(LERP(.022,.112,md),LERP(.022,.009,md)*(1+2.6*bk),1);mira.position.set(0,L-.03,.018+cv(.9)+LERP(.036,.022,md)+.03*bk);}
   Y.set(...e.d).normalize();Z.set(...(e.up||[0,1,0]));X.crossVectors(Y,Z).normalize();Z.crossVectors(X,Y);B.makeBasis(X,Y,Z);g.quaternion.setFromRotationMatrix(B);};
  return g;},
 // fogonazo ANCHO Y PLANO (abanico): +y = dirección; e.a = medio ángulo; e.o opacidad; e.r alcance
 abanico3:()=>{const g=new THREE.Group();const N=40;const mk=(col,op,add)=>{const geo=new THREE.BufferGeometry(),p=new Float32Array((N+1)*2*3),c=new Float32Array((N+1)*2*4),ix=[];for(let i=0;i<N;i++){const a=i*2;ix.push(a,a+1,a+2,a+1,a+3,a+2);}geo.setAttribute('position',new THREE.BufferAttribute(p,3));geo.setAttribute('color',new THREE.BufferAttribute(c,4));geo.setIndex(ix);
    const m=new THREE.Mesh(geo,addA(0xffffff,op,{vertexColors:true,blending:add?THREE.AdditiveBlending:THREE.NormalBlending}));m.frustumCulled=false;g.add(m);return {m,geo,p,c,col:new THREE.Color(col)};};
  const caps=[mk('#ff8a24',.95,false),mk('#ffc23c',1,false),mk('#fff4c4',1,false)];
  g.userData.upd=e=>{const A=e.a??.62,R0=e.r??1.6,o=e.o??1,se=e.seed??0;caps.forEach((k,q)=>{const kr=[1,.72,.42][q],ka=[1,.86,.7][q];for(let i=0;i<=N;i++){const v=i/N*2-1,a=v*A*ka;const pico=(i%4===0?1.0:i%4===2?.86:.66)*(1+.12*Math.sin(i*2.3+se*7));const R=R0*kr*pico*(1-.28*v*v);const x=Math.sin(a),y=Math.cos(a),j=i*6;
     k.p[j]=x*.09+v*.1;k.p[j+1]=.0;k.p[j+2]=.004*q;k.p[j+3]=x*R+v*.1;k.p[j+4]=y*R;k.p[j+5]=.004*q+.02*Math.sin(i*1.7+se);
     const c=k.col,w=i*8;k.c[w]=c.r;k.c[w+1]=c.g;k.c[w+2]=c.b;k.c[w+3]=o;k.c[w+4]=c.r;k.c[w+5]=c.g;k.c[w+6]=c.b;k.c[w+7]=o*(q?.85:.25);}
    k.geo.attributes.position.needsUpdate=true;k.geo.attributes.color.needsUpdate=true;});};return g;},
 // PERDIGONES en línea: e.n perdigones abiertos ±e.a, a distancia e.r (con estela e.tr); +y = dirección
 perdigones3:()=>{const g=new THREE.Group();const N=27;const b=new THREE.SphereGeometry(.03,10,8),bm=T88(0x6f767c),hm=addA(0xffb040,.3,{blending:THREE.AdditiveBlending}),tm=addA(0xfff0c8,.6);const P=[];
  for(let i=0;i<N;i++){const q=new THREE.Group();const s=new THREE.Mesh(b,bm);s.add(new THREE.Mesh(b,inkMid));const h=new THREE.Mesh(new THREE.SphereGeometry(.055,10,8),hm);const cg=new THREE.ConeGeometry(.026,1,6,1,true);cg.translate(0,-.5,0);const t=new THREE.Mesh(cg,tm);q.add(s,h,t);g.add(q);P.push([q,t]);}
  g.userData.upd=e=>{const A=e.a??.36,r=e.r??2,tr=e.tr??1.2;P.forEach(([q,t],i)=>{const v=i/(N-1)*2-1,a=v*A;const rr=r*(1+.03*Math.sin(i*4.1));q.position.set(Math.sin(a)*rr,Math.cos(a)*rr,.03*Math.sin(i*2.7));q.rotation.z=-a;t.scale.set(1,Math.min(tr,rr*.9),1);q.scale.setScalar(e.ps??1);});tm.opacity=.55*(e.o??1);hm.opacity=e.hot??.3;};return g;},
 // ONDA de aire plana en arco (se ve pasar por la selva)
 ondaP3:()=>{const g=new THREE.Group();const geo=new THREE.RingGeometry(.965,1,60,1,Math.PI/2-.42,.84);const m=new THREE.Mesh(geo,addA(0xffffff,.6));const m2=new THREE.Mesh(new THREE.RingGeometry(.9,.97,60,1,Math.PI/2-.4,.8),addA(0xfff0c0,.25));g.add(m,m2);g.userData.upd=e=>{g.scale.setScalar(e.r);m.material.opacity=.7*(e.o??1);m2.material.opacity=.3*(e.o??1);};return g;},
 // hoja suelta volando
 hojita3:()=>{const g=new THREE.Group();const s=new THREE.Shape();s.moveTo(0,-.16);s.quadraticCurveTo(.09,-.04,0,.17);s.quadraticCurveTo(-.09,-.04,0,-.16);const geo=new THREE.ExtrudeGeometry(s,{depth:.006,bevelEnabled:false,curveSegments:8});ADD(g,geo,T88(0x739b46),inkThin);const n=new THREE.Mesh(new THREE.BoxGeometry(.008,.3,.012),T88(0xb9cb72));n.position.z=.003;g.add(n);return g;},
 // MAZA de herrero: origen = agarre, +y = hacia la cabeza de hierro
 maza3:()=>{const g=new THREE.Group();const wd=T88(0xa5703f),ir=T88(0x7b838a),ir2=T88(0x9aa2a8);const m=ADD(g,new THREE.CylinderGeometry(.021,.025,1,12),wd);const HD=new THREE.Group();for(let k=0;k<3;k++){const c=ADD(g,new THREE.CylinderGeometry(.0265,.0265,.018,12),T88(0x5a3a20),null);c.position.y=-.1+k*.045;}
  const h=ADD(HD,new THREE.BoxGeometry(.115,.12,.27),ir);g.add(HD);for(const s of [-1,1]){const c=ADD(HD,new THREE.CylinderGeometry(.072,.066,.055,8),ir2);c.rotation.x=s*Math.PI/2;c.position.set(0,0,s*.15);}
  const Y=new THREE.Vector3(),Z=new THREE.Vector3(),X=new THREE.Vector3(),B=new THREE.Matrix4();g.userData.upd=e=>{const L=e.L??.43;HD.position.y=L;m.scale.y=L+.13;m.position.y=(L-.15)/2;Y.set(...e.d).normalize();Z.set(...(e.up||[0,1,0]));X.crossVectors(Y,Z).normalize();Z.crossVectors(X,Y);B.makeBasis(X,Y,Z);g.quaternion.setFromRotationMatrix(B);};return g;},
 fusil3:()=>{const g=new THREE.Group();const st=T88(0x4c5257),wd=T88(0x7a5a34);const c=(y0,y1,r,m,z=0)=>{const q=ADD(g,new THREE.CylinderGeometry(r,r,y1-y0,12),m);q.position.set(0,(y0+y1)/2,z);};c(.2,1.0,.026,st,.02);c(.92,1.02,.034,st,.02);const a=ADD(g,new THREE.BoxGeometry(.05,.36,.09),st);a.position.y=.05;const b=ADD(g,new THREE.BoxGeometry(.045,.42,.1),wd);b.position.set(0,-.3,-.05);b.rotation.x=.12;const h=ADD(g,new THREE.BoxGeometry(.052,.3,.06),wd);h.position.set(0,.36,-.005);const m=ADD(g,new THREE.BoxGeometry(.035,.09,.2),st);m.position.set(0,.09,-.13);
  const X=new THREE.Vector3(),Y=new THREE.Vector3(),Z=new THREE.Vector3(),B=new THREE.Matrix4();g.userData.upd=e=>{Y.set(...e.d).normalize();Z.set(0,1,0);X.crossVectors(Y,Z).normalize();Z.crossVectors(X,Y);B.makeBasis(X,Y,Z);g.quaternion.setFromRotationMatrix(B);};return g;},
 // CARTUCHO rojo gastado (sale girando de la escopeta)
 cartucho3:()=>{const g=new THREE.Group();const a=ADD(g,new THREE.CylinderGeometry(.026,.026,.085,14),T88(0xc23a2c));a.position.y=.03;const b=ADD(g,new THREE.CylinderGeometry(.029,.029,.03,14),T88(0xd8b048));b.position.y=-.026;const c=new THREE.Mesh(new THREE.CircleGeometry(.018,14),new THREE.MeshBasicMaterial({color:0x17120e,side:THREE.DoubleSide}));c.rotation.x=-Math.PI/2;c.position.y=.0735;g.add(c);return g;},
 // RAMITA seca que se parte: e.k2 = 0 entera … 1 partida en V
 rama3:()=>{const g=new THREE.Group();const M=T88(0x8a6a44);const L=new THREE.Group(),Rr=new THREE.Group();g.add(L,Rr);for(const [q,s] of [[L,-1],[Rr,1]]){const c=ADD(q,new THREE.CylinderGeometry(.018,.026,.34,8),M);c.rotation.z=s*Math.PI/2;c.position.x=s*.17;const h=ADD(q,new THREE.CylinderGeometry(.008,.013,.14,6),M);h.position.set(s*.22,.06,.02);h.rotation.z=-s*.6;const a=ADD(q,new THREE.ConeGeometry(.02,.05,5),T88(0xe0c08a),inkThin);a.rotation.z=s*Math.PI/2;a.position.x=0;}
  g.userData.upd=e=>{const k=e.k2??1;L.rotation.z=-.5*k;Rr.rotation.z=.5*k;};return g;},
 // MANGUERA: tubo por e.pts · CHORRO: parábola de agua de e.p a e.to (gorda y redonda) · ABANICO DE AGUA: lámina de e.p a los puntos e.tos
 manguera3:()=>{const g=new THREE.Group();const M=T88(0x4f7a58);let m=null,k0='';g.userData.upd=e=>{const k=JSON.stringify(e.pts);g.position.set(0,0,0);if(k===k0)return;k0=k;if(m)g.remove(m);const c=new THREE.CatmullRomCurve3(e.pts.map(q=>new THREE.Vector3(...q)));m=ADD(g,new THREE.TubeGeometry(c,120,.04,10),M);};return g;},
 chorro3:()=>{const g=new THREE.Group();const wt=tex(128,512,(q,w,h)=>{q.fillStyle='#a9d6ea';q.fillRect(0,0,w,h);for(let i=0;i<60;i++){q.fillStyle=['#e9f7fd','#7fbcdc','#ffffff'][i%3];q.globalAlpha=.6;q.fillRect(Math.random()*w,Math.random()*h,3+Math.random()*8,30+Math.random()*90);}q.globalAlpha=1;});const M=T88(0xffffff,{map:wt,transparent:true,opacity:.93});let m=null;const D=[];for(let i=0;i<34;i++){const d=ADD(g,new THREE.SphereGeometry(1,8,6),T88(0xcfeaf6),inkThin);D.push(d);}
  g.userData.upd=e=>{g.position.set(0,0,0);const a=new THREE.Vector3(...e.p),b=new THREE.Vector3(...e.to),h=e.h??.5,F=u=>a.clone().lerp(b,u).add(new THREE.Vector3(0,h*4*u*(1-u),0));const P=[];for(let i=0;i<=20;i++)P.push(F(i/20));if(m){g.remove(m);m.geometry.dispose();}m=ADD(g,new THREE.TubeGeometry(new THREE.CatmullRomCurve3(P),50,e.w??.05,10),M);wt.offset.x=-(e.u??0);
   D.forEach((d,i)=>{const u=((i*.618+(e.u??0)*1.3)%1),an=i*2.4,q=i<14?F(u):b.clone();const v=(i*.37+(e.u??0)*2)%1;if(i<14)d.position.copy(q).add(new THREE.Vector3(Math.cos(an)*.09,Math.sin(an)*.09,Math.sin(an*2)*.09));else d.position.copy(q).add(new THREE.Vector3(Math.cos(an)*v*.75,.35*v*2-1.1*v*v+Math.sin(an)*.18,Math.abs(Math.sin(an))*v*.5));const s=(.014+.02*((i*7)%5)/5)*(i<14?1:1-.5*v);d.scale.set(s,s*1.25,s);});};return g;},
 agua3:()=>{const g=new THREE.Group();const NU=22,NV=46;const geo=new THREE.BufferGeometry(),p=new Float32Array((NU+1)*(NV+1)*3),c=new Float32Array((NU+1)*(NV+1)*4),ix=[];for(let i=0;i<NU;i++)for(let j=0;j<NV;j++){const a=i*(NV+1)+j;ix.push(a,a+NV+1,a+1,a+1,a+NV+1,a+NV+2);}geo.setAttribute('position',new THREE.BufferAttribute(p,3));geo.setAttribute('color',new THREE.BufferAttribute(c,4));geo.setIndex(ix);
  const m=new THREE.Mesh(geo,addA(0xffffff,1,{vertexColors:true}));m.frustumCulled=false;g.add(m);const D=[];for(let i=0;i<150;i++){D.push(ADD(g,new THREE.SphereGeometry(1,7,5),T88(0xd6eef8),inkThin));}
  g.userData.upd=e=>{g.position.set(0,0,0);const a=e.p,A=e.a0,B=e.a1,h=e.h??.5,U=e.u??0,K=e.kk??1;const F=(u,v)=>{const x=LERP(A[0],B[0],v),y=LERP(A[1],B[1],v),z=LERP(A[2],B[2],v);return [LERP(a[0],x,u),LERP(a[1],y,u)+h*4*u*(1-u),LERP(a[2],z,u)];};
   for(let i=0;i<=NU;i++)for(let j=0;j<=NV;j++){const u=i/NU*K,v=j/NV,q=F(u,v),k=i*(NV+1)+j,s=.5+.5*Math.sin(j*2.1+Math.sin(j*5.3)*2+u*7-U*26);p[k*3]=q[0];p[k*3+1]=q[1]+.03*Math.sin(j*1.3+u*12-U*30)*u;p[k*3+2]=q[2];const l=.72+.28*s;c[k*4]=l*.86;c[k*4+1]=l*.96;c[k*4+2]=l;c[k*4+3]=LERP(.95,.42+.3*s,u);}
   geo.attributes.position.needsUpdate=true;geo.attributes.color.needsUpdate=true;
   D.forEach((d,i)=>{const v=(i*.618)%1,an=i*2.399;if(i<80){const u=((i*.377+U*1.5)%1)*K,q=F(u,v);d.position.set(q[0]+Math.cos(an)*.05,q[1]+.05+Math.sin(an)*.06,q[2]);const s=.012+.018*((i*7)%5)/5;d.scale.set(s,s,s*1.4);}
     else{const q=F(K,v),w=(i*.29+U*2.2)%1;d.position.set(q[0]+Math.cos(an)*w*.45,q[1]+.75*w-1.3*w*w+Math.sin(an)*.12,q[2]+Math.abs(Math.sin(an))*w*.45);const s=(K>.95?1:.01)*(.016+.024*((i*7)%5)/5)*(1-.4*w);d.scale.set(s,s*1.25,s);}});};return g;},
 // PUNTA de la manguera: tubo que el dedo aplasta (e.m 0 redonda … 1 plana y ancha, como la escopeta); origen = donde acaba la manguera, e.d = hacia dónde sale el agua
 punta3:()=>{const g=new THREE.Group();const M=T88(0x5f8f69),A=T88(0xd8b048),N=16,R=26;const geo=new THREE.CylinderGeometry(.052,.052,.30,R,N,true);const P0=geo.attributes.position.array.slice();const M2=T88(0x5f8f69);M2.side=THREE.DoubleSide;const t=ADD(g,geo,M2);const ar=ADD(g,new THREE.CylinderGeometry(.062,.062,.05,20),A);ar.position.y=.0;
  const X=new THREE.Vector3(),Y=new THREE.Vector3(),Z=new THREE.Vector3(),B=new THREE.Matrix4();let mk=-1;g.userData.upd=e=>{const k=e.m??0;if(k!==mk){mk=k;const p=geo.attributes.position.array;for(let i=0;i<p.length;i+=3){const u=(P0[i+1]+.15)/.30,q=CL((u-.25)/.75),w=k*q*q*(3-2*q);p[i]=P0[i]*(1+1.9*w);p[i+1]=P0[i+1]+.15;p[i+2]=P0[i+2]*(1-.78*w);}geo.attributes.position.needsUpdate=true;geo.computeVertexNormals();}
   Y.set(...e.d).normalize();Z.set(0,1,0);X.crossVectors(Y,Z).normalize();Z.crossVectors(X,Y);B.makeBasis(X,Y,Z);g.quaternion.setFromRotationMatrix(B);};return g;},
 // ESPADA de madera (dos listones atados): origen = puño, +x = hacia la punta
 espada3:()=>{const g=new THREE.Group();const w=T88(0xe0b878),w2=T88(0xb98850),c=T88(0x6b4526);const sh=new THREE.Shape();sh.moveTo(.08,-.038);sh.lineTo(.74,-.034);sh.lineTo(.86,0);sh.lineTo(.74,.034);sh.lineTo(.08,.038);const h=ADD(g,new THREE.ExtrudeGeometry(sh,{depth:.022,bevelEnabled:false}),w);h.position.z=-.011;
  const n=ADD(g,new THREE.BoxGeometry(.5,.007,.026),w2,null);n.position.x=.42;const k=ADD(g,new THREE.BoxGeometry(.05,.30,.045),w2);k.position.x=.085;const m=ADD(g,new THREE.BoxGeometry(.2,.042,.034),w2);m.position.x=-.03;for(const s of [-1,1]){const r=ADD(g,new THREE.BoxGeometry(.02,.10,.062),c,inkThin);r.position.x=.085;r.rotation.z=s*.75;}return g;},
 // COCO: bola marrón con sus tres ojitos (le cae al sargento en la cabeza)
 coco3:()=>{const g=new THREE.Group();const m=ADD(g,new THREE.SphereGeometry(.13,20,14),T88(0x7a5230));m.scale.set(1,1.08,1);for(let i=0;i<3;i++){const a=i*2.1,o=new THREE.Mesh(new THREE.SphereGeometry(.022,8,6),T88(0x33200f));o.position.set(Math.cos(a)*.045,.02+Math.sin(a)*.045,.122);g.add(o);}for(let i=0;i<7;i++){const f=new THREE.Mesh(new THREE.BoxGeometry(.008,.16,.008),T88(0xa57a4c));f.position.set(Math.cos(i*.9)*.128,(i%3-1)*.02,Math.sin(i*.9)*.128);f.rotation.x=(i%2-.5)*.5;g.add(f);}return g;},
 charco3:()=>{const g=new THREE.Group();const m=new THREE.Mesh(new THREE.CircleGeometry(1,40),addA(0xa8d2e2,.6));m.rotation.x=-Math.PI/2;g.add(m);g.userData.upd=e=>{g.scale.set(e.w??1,1,e.l??.5);};return g;},
 casco3:()=>{const g=new THREE.Group();const geo=new THREE.SphereGeometry(.2,22,12,0,Math.PI*2,0,Math.PI/2);geo.scale(1,.85,1.1);const m=ADD(g,geo,T88(e3col()));m.material.side=THREE.DoubleSide;const b=ADD(g,new THREE.TorusGeometry(.2,.018,8,26),T88(0x5f6a42));b.rotation.x=Math.PI/2;b.scale.set(1.04,1.14,1);const h=new THREE.Mesh(new THREE.CircleGeometry(.022,14),new THREE.MeshBasicMaterial({color:0x120e0a,side:THREE.DoubleSide}));h.position.set(0,.1,.205);h.rotation.x=-.45;g.add(h);return g;},
});
function e3col(){return 0x7c8854;}
"""
sub("o.position.set(...e.p);const sc","o.position.set(...(e.p||[0,0,0]));const sc")
sub("if(e.d){_d3.set(...e.d).normalize();","if(e.d&&/^(abanico3|perdigones3|ondaP3)$/.test(e.k)){const Y=new THREE.Vector3(...e.d).normalize(),X=new THREE.Vector3().crossVectors(Y,_Y).normalize(),Z=new THREE.Vector3().crossVectors(X,Y);o.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(X,Y,Z));}\n  else if(e.d){_d3.set(...e.d).normalize();")
sub("const O3POOL={};",objs+"const O3POOL={};")
sub("mood(s.mood||'otono');","mood(s.mood||'selva');SELVA.anim(s);")
i=s.index("window.HGT=(x,z)=>{"); s=s[:i]+"window.HGT=(x,z)=>gy(x,z);window.DONE=true;\n"
open(D+'/scene89.js','w').write(s); print('scene89.js',len(s))
