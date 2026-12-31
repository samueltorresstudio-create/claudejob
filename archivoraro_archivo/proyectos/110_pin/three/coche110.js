// coche110.js — EL COCHE DEL RICO: berlina de lujo de proporciones reales (5,1 m), sin marca. x = largo (morro en +x), y = alto, z = ancho. Devuelve un grupo.
//   Carrocería y habitáculo son superficies curvas (secciones unidas); pasos de rueda y juntas de puertas van por píxel en el material.
export function coche({T3,tex,color='#08090d'}){
 const G=new T3.Group();G.name='coche';const V=(x,y,z)=>new T3.Vector3(x,y,z),PI=Math.PI,cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),S=(a,b,x)=>{const t=cl((x-a)/(b-a));return t*t*(3-2*t);};
 const curva=P=>{const c=new T3.CatmullRomCurve3(P.map(([x,y])=>V(x,y,0)),false,'centripetal'),Q=c.getPoints(400);return x=>{if(x<=Q[0].x)return Q[0].y;for(let i=1;i<Q.length;i++)if(Q[i].x>=x){const a=Q[i-1],b=Q[i];return a.y+(b.y-a.y)*(x-a.x)/((b.x-a.x)||1);}return Q[Q.length-1].y;};};
 const EJ=[1.58,-1.52],RR=.375,PASO=.435;
 // ---------- materiales
 const ph=o=>new T3.MeshPhysicalMaterial(o),pint=ph({color,metalness:.55,roughness:.26,clearcoat:1,clearcoatRoughness:.03,envMapIntensity:1.25}),crom=ph({color:'#f6f8ff',metalness:.85,roughness:.12,envMapIntensity:1.6,emissive:'#2c313c',emissiveIntensity:.55}),vid=ph({color:'#0d1218',metalness:.2,roughness:.03,clearcoat:1,clearcoatRoughness:.02,envMapIntensity:2.0}),neg=ph({color:'#0c0c10',roughness:.55}),gom=ph({color:'#17171b',roughness:.75}),llan=ph({color:'#dfe3ea',metalness:.95,roughness:.20,envMapIntensity:1.6}),disco=ph({color:'#9aa0a8',metalness:.9,roughness:.35}),pinza=ph({color:'#c4122a',roughness:.35,clearcoat:1}),luzB=ph({color:'#ffffff',emissive:'#eaf4ff',emissiveIntensity:1.3,roughness:.1}),luzR=ph({color:'#b00818',emissive:'#d00010',emissiveIntensity:.6,roughness:.1,clearcoat:1}),faro=ph({color:'#59626e',metalness:.7,roughness:.08,clearcoat:1,envMapIntensity:2});
 // pasos de rueda recortados y juntas (puertas, capó, maletero) dibujadas por píxel
 pint.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vL;').replace('#include <begin_vertex>','#include <begin_vertex>\nvL=position;');
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vL;float ju(float d){float w=fwidth(d)*.7+.0035;return 1.-smoothstep(w*.55,w,abs(d));}').replace('#include <color_fragment>',`#include <color_fragment>
{for(int i=0;i<2;i++){vec2 c=vec2(i==0?${EJ[0].toFixed(2)}:${EJ[1].toFixed(2)},.385);if(length(vL.xy-c)<${PASO.toFixed(3)}&&abs(vL.z)>.5)discard;}
 float az=abs(vL.z),l=0.;if(az>.70&&vL.y>.34&&vL.y<1.02){l=max(l,ju(vL.x-(.93-.05*(vL.y-.6))));l=max(l,ju(vL.x+.16));if(vL.y>.80||vL.x<-1.02+.0)l=max(l,ju(vL.x+1.10+.42*max(0.,.80-vL.y)));}
 if(az>.70&&vL.x<.93&&vL.x>-1.12)l=max(l,ju(vL.y-.335));
 if(vL.y>.80&&vL.x>1.02&&vL.x<2.36)l=max(l,ju(az-(.70-.05*(vL.x-1.)))); if(vL.y>.9&&vL.x<-1.80&&vL.x>-2.44)l=max(l,ju(az-.66));
 diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.10,.11,.14),l);}`);};pint.customProgramCacheKey=()=>'coche110';
 const add=(g,m,sh=1)=>{const q=new T3.Mesh(g,m);q.castShadow=!!sh;q.receiveShadow=true;q.name='coche';G.add(q);return q;};
 // superficie por secciones: sec(x) → puntos [z,y] del lado derecho, de abajo al centro; se hace espejo
 const loft=(xs,sec,nv=40)=>{const P=[],I=[],R=[];for(const x of xs){const p=sec(x),c=new T3.CatmullRomCurve3(p.map(([z,y])=>V(z,y,0)),false,'centripetal'),q=c.getSpacedPoints(nv);R.push([...q.map(v=>[v.x,v.y]),...q.slice(0,-1).reverse().map(v=>[-v.x,v.y])]);}const m=R[0].length;xs.forEach((x,i)=>R[i].forEach(([z,y])=>P.push(x,y,z)));
  for(let i=0;i<xs.length-1;i++)for(let j=0;j<m-1;j++){const a=i*m+j,b=a+1,c=a+m,d=c+1;I.push(a,c,b,b,c,d);}const g=new T3.BufferGeometry();g.setAttribute('position',new T3.Float32BufferAttribute(P,3));g.setIndex(I);g.computeVertexNormals();return g;};
 // ---------- carrocería
 const X0=-2.56,X1=2.54,w=curva([[X0,.60],[-2.50,.80],[-2.30,.905],[-1.6,.965],[-.6,.955],[.4,.95],[1.5,.965],[2.10,.925],[2.36,.865],[2.47,.77],[2.525,.58],[X1,.36]]),h=curva([[X0,.74],[-2.50,.94],[-2.36,1.035],[-1.9,1.075],[-1.2,1.05],[0,1.03],[.9,1.03],[1.5,1.00],[2.1,.955],[2.36,.925],[2.47,.88],[2.525,.82],[X1,.74]]),lin=curva([[X0,.68],[-2.46,.86],[-1.9,.915],[-.6,.875],[.6,.86],[1.6,.865],[2.2,.845],[2.46,.80],[2.525,.75],[X1,.67]]),baj=curva([[X0,.44],[-2.48,.30],[-2.2,.235],[-1,.20],[1,.20],[2.2,.215],[2.46,.24],[2.525,.29],[X1,.42]]);
 const xs=[...Array(150)].map((_,i)=>{const u=i/149,e=.5-.5*Math.cos(PI*u);return X0+(X1-X0)*(.35*u+.65*e);});
 const cuerpo=x=>{const W=w(x),H=h(x),L=lin(x),B=baj(x);return [[0,B],[W*.80,B],[W*.955,B+.05],[W*.985,B+(L-B)*.35],[W*.972,B+(L-B)*.62],[W*1.0,L-.05],[W*.985,L],[W*.93,L+(H-L)*.45],[W*.80,H-(H-L)*.16],[W*.45,H-.004],[0,H+.012]];};
 pint.side=T3.DoubleSide;add(loft(xs,cuerpo,70),pint);
 for(const x of [X0,X1]){const p=cuerpo(x),c=new T3.CatmullRomCurve3(p.map(([z,y])=>V(z,y,0)),false,'centripetal').getSpacedPoints(40),sh=new T3.Shape();c.forEach((q,i)=>i?sh.lineTo(q.x,q.y):sh.moveTo(q.x,q.y));c.slice(0,-1).reverse().forEach(q=>sh.lineTo(-q.x,q.y));const g=new T3.ShapeGeometry(sh);g.rotateY(x>0?PI/2:-PI/2);g.translate(x,0,0);add(g,x>0?pint:pint);}
 // bajos y pasos de rueda por dentro
 {const b=new T3.BoxGeometry(4.5,.22,1.35);b.translate(0,.36,0);add(b,neg);for(const e of EJ)for(const s of [-1,1]){const g=new T3.CylinderGeometry(PASO+.005,PASO+.005,.44,40,1,true,PI/2+.10,PI-.20);g.rotateX(PI/2);g.translate(e,.385,s*.70);const m=neg.clone();m.side=T3.DoubleSide;add(g,m,0);const t=new T3.TorusGeometry(PASO+.002,.010,10,60,PI+.10);t.rotateZ(-.05);t.translate(e,.385,s*(w(e)*.985));add(t,pint2());}}
 function pint2(){const m=pint.clone();m.onBeforeCompile=()=>{};m.customProgramCacheKey=()=>'c2';return m;}
 const PL=pint2();
 // ---------- habitáculo: cristal oscuro, techo y montantes pintados, junquillo cromado
 const RO=curva([[-2.02,1.035],[-1.72,1.20],[-1.30,1.385],[-.85,1.475],[-.30,1.500],[.10,1.480],[.42,1.385],[.78,1.215],[1.12,1.03]]),wb=curva([[-2.02,.60],[-1.6,.74],[-.9,.80],[.2,.80],[.8,.75],[1.12,.62]]),wt=curva([[-2.02,.56],[-1.4,.60],[-.8,.615],[0,.61],[.5,.60],[1.12,.60]]);
 const cab=(k=0)=>x=>{const y=RO(x)+k,b=.985,W=wb(x)+k*.7,T=Math.min(W,wt(x)+k*.7),d=Math.max(.01,y-b);return [[W,b-.04],[W-(W-T)*.10,b+d*.12],[W-(W-T)*.55,b+d*.52],[T+.015,b+d*.86],[T*.90,b+d*.965],[T*.5,y+.006],[0,y+.012]];};
 const xc=(a,b,n=60)=>[...Array(n+1)].map((_,i)=>a+(b-a)*i/n);add(loft(xc(-2.02,1.12,90),cab(0),44),vid);
 // techo: de la mitad del cristal hacia arriba
 add(loft(xc(-1.22,.34,50),x=>{const c=cab(.012)(x),e=Math.min(1,Math.min((x+1.22)/.05,(.34-x)/.05));return c.slice(3).map(([z,y],i)=>[z,y]);},26),PL);
 const pt=(x,i,s,k=.010)=>{const c=new T3.CatmullRomCurve3(cab(k)(x).map(([z,y])=>V(z,y,0)),false,'centripetal').getPoint(i);return V(x,c.y,s*c.x);};
 const tubo=(P,r,m,sx=1)=>add(new T3.TubeGeometry(new T3.CatmullRomCurve3(P),60,r,8),m);
 for(const s of [-1,1]){tubo([pt(1.06,.18,s),pt(.86,.32,s),pt(.62,.44,s),pt(.40,.52,s),pt(.26,.56,s)],.030,PL);tubo([pt(-.16,.04,s),pt(-.18,.25,s),pt(-.22,.52,s)],.026,neg);
  // montante trasero ancho
  add((()=>{const A=xc(0,1,24),P=[],I=[];A.forEach(u=>{const v=.02+.54*u,x0=-1.22+.12*u,x1=-1.72+.42*u;for(let j=0;j<=6;j++){const q=pt(x0+(x1-x0)*j/6,v,s,.012);P.push(q.x,q.y,q.z);}});for(let i=0;i<24;i++)for(let j=0;j<6;j++){const a=i*7+j;I.push(a,a+7,a+1,a+1,a+7,a+8);}const g=new T3.BufferGeometry();g.setAttribute('position',new T3.Float32BufferAttribute(P,3));g.setIndex(I);g.computeVertexNormals();return g;})(),(()=>{const m=pint2();m.side=T3.DoubleSide;return m;})());
  tubo([1.0,.7,.3,-.2,-.7,-1.2].map(x=>pt(x,.045,s,.016)),.011,crom);tubo([.62,.40,.2,-.1,-.6,-1.0,-1.16,-1.22].map((x,i)=>pt(x,[.40,.50,.53,.54,.54,.50,.38,.05][i],s,.016)),.009,crom);
  // retrovisor, tiradores, moldura cromada baja
  const e=new T3.SphereGeometry(1,24,16);e.scale(.10,.075,.125);e.translate(.80,1.09,s*.985);add(e,PL);const l=new T3.BoxGeometry(.05,.03,.16);l.translate(.82,1.04,s*.86);add(l,neg);
  for(const x of [.06,-.90]){const t=new T3.CapsuleGeometry(.014,.17,6,12);t.rotateZ(PI/2);t.translate(x,.80,s*(w(x)*1.0+.012));add(t,crom);}
  tubo(xc(.98,-1.0,12).map(x=>V(x,.30,s*(w(x)*.985+.004))),.012,crom);}
 // limpiaparabrisas
 for(const z of [-.32,.22])tubo([V(1.10,1.045,z-.1),V(1.0,1.115,z+.15),V(.96,1.135,z+.40)],.007,neg);
 // ---------- ruedas
 for(const e of EJ)for(const s of [-1,1]){const g=new T3.Group();g.position.set(e,RR,s*.835);g.rotation.x=s>0?0:PI;G.add(g);const a=(q,m)=>{const k=new T3.Mesh(q,m);k.castShadow=k.receiveShadow=true;k.name='coche';g.add(k);};
  const L=(P,m,n=56)=>{const q=new T3.LatheGeometry(P.map(([x,y])=>new T3.Vector2(x,y)),n);q.rotateX(PI/2);a(q,m);};
  L([[.262,-.115],[.335,-.120],[.366,-.095],[RR,-.055],[RR,.055],[.366,.095],[.335,.118],[.270,.112],[.262,.10]],gom);L([[.265,.112],[.276,.118],[.272,.100],[.252,.080],[.246,-.09],[.262,-.112]],llan);L([[0,-.03],[.246,-.03]],neg);L([[0,.015],[.19,.015],[.19,-.01],[0,-.01]],disco);
  {const q=new T3.BoxGeometry(.09,.15,.07);q.translate(-.165,.03,.02);a(q,pinza);}
  for(let i=0;i<10;i++)for(const d of [-.075,.075]){const an=i/10*2*PI+d,sh=new T3.Shape();sh.moveTo(.05,-.012);sh.lineTo(.255,-.009);sh.lineTo(.255,.009);sh.lineTo(.05,.012);const q=new T3.ExtrudeGeometry(sh,{depth:.022,bevelEnabled:true,bevelSize:.004,bevelThickness:.004,bevelSegments:2});q.rotateY(-.10);q.translate(0,0,.062);q.rotateZ(an);a(q,llan);}
  L([[0,.098],[.040,.098],[.052,.088],[.060,.062]],llan,30);L([[0,.103],[.026,.102],[.030,.097]],new T3.MeshPhysicalMaterial({color,metalness:.8,roughness:.2}),24);}
 // ---------- morro: parrilla de lamas cromadas, faros, tomas de aire, matrícula, corona
 // punto de la carrocería que se ve de frente en (z,y): así faros y tomas siguen la curva del morro
 const SX=[...Array(200)].map((_,i)=>{const x=1.8+(X1-1.8)*i/199;return [x,new T3.CatmullRomCurve3(cuerpo(x).map(([z,y])=>V(z,y,0)),false,'centripetal').getPoints(80)];}),ancho=(c,y)=>{let m=-1;for(let i=0;i<c.length-1;i++){const a=c[i],b=c[i+1];if((a.y>y)!==(b.y>y))m=Math.max(m,a.x+(b.x-a.x)*(y-a.y)/(b.y-a.y));}return m;};
 const xf=(z,y)=>{z=Math.abs(z);let ax=0,aw=0;for(let i=SX.length-1;i>=0;i--){const w=ancho(SX[i][1],y);if(w>=z){if(i===SX.length-1)return X1;const w1=Math.max(0,aw);return SX[i][0]+(ax-SX[i][0])*cl((w-z)/((w-w1)||1));}ax=SX[i][0];aw=w;}return 1.8;};
 // parche sobre el morro: P = contorno [z,y] (lado derecho; s = ±1), k = cuánto sobresale
 const parche=(P,s,k,m,n=14)=>{const ce=P.reduce((a,p)=>[a[0]+p[0]/P.length,a[1]+p[1]/P.length],[0,0]),c=new T3.CatmullRomCurve3(P.map(([z,y])=>V(z,y,0)),true,'centripetal').getPoints(48),Q=[],I=[];for(let r=0;r<=n;r++)for(let i=0;i<48;i++){const u=r/n,z=ce[0]+(c[i].x-ce[0])*u,y=ce[1]+(c[i].y-ce[1])*u;Q.push(xf(z,y)+k*(1-.9*u*u*u*u),y,s*z);}for(let r=0;r<n;r++)for(let i=0;i<48;i++){const a=r*48+i,b=r*48+(i+1)%48;s>0?I.push(a,b,a+48,b,b+48,a+48):I.push(a,a+48,b,b,a+48,b+48);}const g=new T3.BufferGeometry();g.setAttribute('position',new T3.Float32BufferAttribute(Q,3));g.setIndex(I);g.computeVertexNormals();const mm=m.clone();mm.side=T3.DoubleSide;return add(g,mm,0);};
 const caja=(x,y,z,a,b,c,m,r=0)=>{const q=new T3.BoxGeometry(a,b,c);if(r)q.rotateY(r);q.translate(x,y,z);return add(q,m);};
 caja(2.53,.665,0,.07,.40,.80,crom);caja(2.555,.665,0,.05,.345,.735,neg);for(let i=-8;i<=8;i++)caja(2.578,.665,i*.043,.018,.345,.013,crom);caja(2.582,.852,0,.03,.03,.80,crom);
 for(const s of [-1,1]){parche([[.475,.790],[.62,.800],[.76,.795],[.845,.770],[.835,.690],[.74,.660],[.60,.655],[.480,.665]],s,.020,crom);parche([[.490,.778],[.62,.788],[.75,.783],[.828,.762],[.818,.698],[.735,.672],[.60,.668],[.495,.678]],s,.028,faro);
  for(const [z,r] of [[.565,.044],[.685,.040]]){const x=xf(z,.725)+.030;const a=new T3.TorusGeometry(r,.007,10,30);a.rotateY(PI/2-s*.25);a.translate(x,.725,s*z);add(a,crom,0);const q=new T3.SphereGeometry(r*.80,22,14);q.scale(.35,1,1);q.translate(x-.004,.725,s*z);add(q,luzB,0);}
  tubo([.50,.56,.64,.72,.79,.825].map((z,i)=>{const y=[.684,.678,.677,.680,.692,.72][i];return V(xf(z,y)+.030,y,s*z);}),.0075,luzB);
  parche([[.50,.43],[.66,.45],[.80,.46],[.78,.33],[.66,.31],[.50,.31]],s,.012,neg);for(const y of [.355,.40])tubo([.52,.60,.68,.76].map(z=>V(xf(z,y)+.020,y,s*z)),.007,crom);}
 caja(2.525,.345,0,.05,.10,.78,neg);tubo([V(2.36,.262,-.80),V(2.52,.262,-.5),V(2.555,.262,0),V(2.52,.262,.5),V(2.36,.262,.80)],.014,crom);
 {const t=tex(512,112,(g,W,H)=>{g.fillStyle='#fff';g.fillRect(0,0,W,H);g.fillStyle='#1f4fc0';g.fillRect(0,0,54,H);g.fillStyle='#14141a';g.font='900 92px Inter, Arial Black, sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText('SOY RICO',W/2+27,H*.55,W-90);},1);const q=new T3.PlaneGeometry(.46,.10);q.rotateY(PI/2);q.translate(2.562,.415,0);const m=new T3.MeshStandardMaterial({map:t,roughness:.4});add(q,m,0);}
 {const m=new T3.MeshPhysicalMaterial({color:'#f6b21c',metalness:.9,roughness:.15});const q=new T3.CylinderGeometry(.030,.026,.03,16);q.translate(2.40,.935,0);add(q,m);for(let i=0;i<5;i++){const a=i/5*2*PI,k=new T3.ConeGeometry(.010,.045,8);k.translate(2.40+.026*Math.cos(a),.97,.026*Math.sin(a));add(k,m);}}
 // trasera: pilotos
 for(const s of [-1,1]){const g=new T3.SphereGeometry(1,24,14);g.scale(.07,.06,.20);g.rotateY(s*.35);g.translate(-2.44,.83,s*.62);add(g,luzR);}
 return G;}
