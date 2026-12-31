// camion110.js — EL CAMIÓN DE CHAMPÁN: reparto de 12 t, proporciones reales (7,7 m de largo, 2,5 de ancho, 3,6 de alto), sin marca. x = largo (morro en +x), y = alto, z = ancho. Devuelve un grupo.
//   La cabina es UNA superficie curva; lunas, faros, parrilla y puertas son parches que siguen esa curva. Caja con el dibujo de la botella. estado.camion = {p:[x,y,z], ry, rueda: giro de las ruedas en radianes (+ = hacia delante)}
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
export function camion({T3,tex,color='#0c7a4c'}){
 const G=new T3.Group();G.name='camion';const V=(x,y,z)=>new T3.Vector3(x,y,z),PI=Math.PI,cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
 const ph=o=>new T3.MeshPhysicalMaterial(o),pint=()=>ph({color,metalness:.35,roughness:.26,clearcoat:1,clearcoatRoughness:.04,envMapIntensity:1.2,side:T3.DoubleSide}),PI1=pint(),PI2=pint(),
  crom=ph({color:'#f6f8ff',metalness:.85,roughness:.14,envMapIntensity:1.6,emissive:'#2c313c',emissiveIntensity:.5}),alu=ph({color:'#cfd5de',metalness:.7,roughness:.32,envMapIntensity:1.3}),vid=ph({color:'#101820',metalness:.2,roughness:.03,clearcoat:1,clearcoatRoughness:.02,envMapIntensity:2.2,side:T3.DoubleSide}),neg=ph({color:'#15161c',roughness:.55,side:T3.DoubleSide}),gris=ph({color:'#3a3d47',roughness:.5,side:T3.DoubleSide}),gom=ph({color:'#17171b',roughness:.8}),llan=ph({color:'#e4e8ee',metalness:.75,roughness:.28,envMapIntensity:1.4}),faro=ph({color:'#aab4c2',metalness:.7,roughness:.08,clearcoat:1,envMapIntensity:2,side:T3.DoubleSide}),luzB=ph({color:'#ffffff',emissive:'#eaf4ff',emissiveIntensity:1.4,roughness:.1}),luzN=ph({color:'#ff9a1a',emissive:'#ff7a00',emissiveIntensity:.6,roughness:.15,clearcoat:1,side:T3.DoubleSide}),luzR=ph({color:'#c00818',emissive:'#d00010',emissiveIntensity:.6,roughness:.15,clearcoat:1}),bla=ph({color:'#fffaf0',roughness:.45,clearcoat:.5,clearcoatRoughness:.2}),oro=ph({color:'#ffb521',metalness:.7,roughness:.22,envMapIntensity:1.5,emissive:'#6a3a00',emissiveIntensity:.3});
 const add=(g,m,p,r,par=G)=>{const q=new T3.Mesh(g,m);if(p)q.position.set(...p);if(r)q.rotation.set(...r);q.castShadow=q.receiveShadow=true;q.name='camion';par.add(q);return q;};
 const cb=(p,s,m,r=.02,rot,par)=>add(new RoundedBoxGeometry(...s,4,Math.min(r,Math.min(...s)*.45)),m,p,rot,par),tubo=(P,r,m,n=40)=>add(new T3.TubeGeometry(new T3.CatmullRomCurve3(P,false,'centripetal'),n,r,8),m);
 const curva=P=>x=>{if(x<=P[0][0])return P[0][1];for(let i=1;i<P.length;i++)if(P[i][0]>=x){const [a,b]=P[i-1],[c,d]=P[i],t=(x-a)/(c-a),u=t*t*(3-2*t)*.5+t*.5;return b+(d-b)*u;}return P[P.length-1][1];};
 // ---------- CABINA: P(t,y,k) = punto de la chapa. t 0 centro del morro · ±.36 empieza la esquina · ±.56 empieza el costado · ±1 trasera de la cabina
 const XB=1.74,Y0=.40,Y1=2.94,RC=.27,xf=curva([[.40,3.66],[.62,3.74],[1.30,3.74],[1.62,3.71],[2.60,3.47],[2.80,3.38],[2.90,3.27],[2.94,3.18]]),hw=curva([[.40,1.17],[.9,1.20],[1.62,1.20],[2.55,1.12],[2.78,1.07],[2.90,1.00],[2.94,.94]]);
 const P=(t,y,k=0)=>{const s=Math.sign(t)||1,a=Math.abs(t),X=xf(y),W=hw(y),e=W-RC;if(a<.36)return V(X+k,y,s*e*a/.36);if(a<.56){const q=(a-.36)/.20*PI/2;return V(X-RC+(RC+k)*Math.cos(q),y,s*(e+(RC+k)*Math.sin(q)));}return V(X-RC-(X-RC-XB)*(a-.56)/.44,y,s*(W+k));};
 const malla=(f,nu,nv,m)=>{const Q=[],I=[];for(let j=0;j<=nv;j++)for(let i=0;i<=nu;i++){const p=f(i/nu,j/nv);Q.push(p.x,p.y,p.z);}for(let j=0;j<nv;j++)for(let i=0;i<nu;i++){const a=j*(nu+1)+i,b=a+1,c=a+nu+1,d=c+1;I.push(a,c,b,b,c,d);}const g=new T3.BufferGeometry();g.setAttribute('position',new T3.Float32BufferAttribute(Q,3));g.setIndex(I);g.computeVertexNormals();return add(g,m);};
 const RD=.50,EJ=[2.62,-2.35],RP=.60;   // rueda, ejes, paso de rueda
 PI1.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vL;').replace('#include <begin_vertex>','#include <begin_vertex>\nvL=position;');s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vL;').replace('#include <color_fragment>',`#include <color_fragment>
if(length(vL.xy-vec2(${EJ[0].toFixed(2)},${RD.toFixed(2)}))<${RP.toFixed(2)}&&abs(vL.z)>.6)discard;`);};PI1.customProgramCacheKey=()=>'camion110';
 malla((u,v)=>P(-1+2*u,Y0+(Y1-Y0)*v),160,70,PI1);
 malla((u,v)=>{const p=P(-1+2*u,Y1),k=1-v,c=V(2.45,0,0);return V(c.x+(p.x-c.x)*k,Y1+.055*(1-k*k),p.z*k);},100,10,PI2);cb([XB+.01,1.85,0],[.04,2.1,2.12],PI2,.02);
 // parche de esquinas redondas que sigue la chapa
 const par=(t0,t1,y0,y1,k,m,rx=.22,ry=.22)=>malla((u,v)=>{const b=Math.abs(v*2-1),q=b>1-ry?(b-(1-ry))/ry:0,n=rx*(1-Math.sqrt(Math.max(0,1-q*q)))*.5;return P(t0+(t1-t0)*(n+(1-2*n)*u),y0+(y1-y0)*v,k);},36,24,m);
 // parabrisas con su marco de goma, lunas laterales
 par(-.485,.485,1.60,2.66,.007,neg,.08,.14);par(-.468,.468,1.65,2.61,.014,vid,.08,.14);
 for(const s of [-1,1]){par(s*.575,s*.885,1.61,2.50,.007,neg,.20,.24);par(s*.592,s*.868,1.655,2.455,.014,vid,.20,.24);
  const li=(L,r=.0055)=>tubo(L.map(([t,y])=>P(s*t,y,.002)),r,neg);li([[.560,1.0],[.560,1.7],[.560,2.4],[.572,2.60],[.70,2.62],[.88,2.62],[.905,2.55],[.905,1.7],[.905,1.0]]);
  cb([P(s*.85,1.42).x,1.42,s*1.225],[.20,.05,.04],crom,.015);
  // retrovisores grandes de camión, con su brazo
  tubo([P(s*.52,2.52,0),V(3.62,2.56,s*1.30),V(3.60,2.45,s*1.40)],.020,neg);tubo([P(s*.52,1.74,0),V(3.62,1.72,s*1.30),V(3.60,1.80,s*1.40)],.020,neg);cb([3.60,2.12,s*1.40],[.13,.66,.27],neg,.05);cb([3.535,2.12,s*1.40],[.012,.56,.21],faro,.004);
  // faro alargado que dobla la esquina, con dos ópticas, e intermitente
  par(s*.245,s*.500,.82,1.08,.020,crom,.18,.40);par(s*.256,s*.490,.84,1.06,.028,faro,.18,.40);for(const t of [.295,.375]){const c=P(s*t,.95,.034),r=.075;const a=add(new T3.TorusGeometry(r,.011,10,30),crom,[c.x,c.y,c.z],[0,PI/2-s*(t>.36?.18:0),0]);const e=new T3.SphereGeometry(r*.86,24,16);e.scale(.30,1,1);add(e,luzB,[c.x-.004,c.y,c.z]);}par(s*.435,s*.485,.86,1.04,.034,luzN,.3,.4);
  // estribos
  for(const [y,k] of [[.52,.10],[.80,.06]])cb([3.30,y,s*(1.10+k)],[.42,.05,.20],alu,.015);
  // paso de rueda: hueco oscuro y aleta
  const h=new T3.CylinderGeometry(RP+.004,RP+.004,.62,44,1,true,PI/2-.25,PI+.5);h.rotateX(PI/2);add(h,neg,[EJ[0],RD,s*.90]);const al=new T3.TorusGeometry(RP+.012,.030,10,60,PI+.24);al.rotateZ(-.12);add(al,gris,[EJ[0],RD,s*1.19]);}
 // parrilla con lamas y chapa de oro, parachoques, matrícula, limpias
 par(-.225,.225,1.00,1.46,.012,neg,.10,.20);for(let i=0;i<5;i++)tubo([-.21,-.1,0,.1,.21].map(t=>P(t,1.06+i*.085,.026)),.014,crom);{const c=P(0,1.545,.02);const q=new T3.CylinderGeometry(.075,.075,.025,30);q.rotateZ(PI/2);add(q,oro,[c.x,c.y,0]);}
 par(-.60,.60,.36,.78,.045,gris,.04,.30);par(-.20,.20,.47,.60,.052,neg,.1,.4);
 {const t=tex(512,112,(g,W,H)=>{g.fillStyle='#fff';g.fillRect(0,0,W,H);g.fillStyle='#1f4fc0';g.fillRect(0,0,54,H);g.fillStyle='#14141a';g.font='900 90px Inter, Arial Black, sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText('GLU GLU',W/2+27,H*.55,W-90);},1);const q=new T3.PlaneGeometry(.52,.115);q.rotateY(PI/2);add(q,new T3.MeshStandardMaterial({map:t,roughness:.4}),[3.80,.685,0]);}
 for(const z of [-.62,.18])tubo([V(3.745,1.63,z),V(3.70,1.78,z+.28),V(3.66,1.92,z+.60)],.010,neg);
 // deflector del techo
 {const h=new T3.Shape();h.moveTo(3.05,2.95);h.quadraticCurveTo(2.75,3.40,2.05,3.52);h.lineTo(1.80,3.54);h.lineTo(1.80,2.92);h.lineTo(3.05,2.92);const g=new T3.ExtrudeGeometry(h,{depth:1.66,bevelEnabled:true,bevelSize:.07,bevelThickness:.09,bevelSegments:5,curveSegments:24});g.translate(0,0,-.83);add(g,PI2);}
 // ---------- BASTIDOR, depósito, protecciones y ruedas
 for(const s of [-1,1]){cb([-.65,.90,s*.42],[6.3,.22,.09],neg,.01);const d=new T3.CylinderGeometry(.29,.29,1.05,30);d.rotateZ(PI/2);add(d,alu,[.95,.66,s*.88]);for(const x of [.62,1.28]){const a=new T3.TorusGeometry(.295,.016,8,30);a.rotateY(PI/2);add(a,neg,[x,.66,s*.88]);}
  for(const y of [.52,.80])cb([-.70,y,s*1.17],[1.95,.12,.035],alu,.012);for(const x of [-1.45,.05])cb([x,.76,s*1.13],[.06,.62,.05],neg,.01);
  const a=new T3.CylinderGeometry(.60,.60,.62,40,1,true,PI/2+.15,PI-.30);a.rotateX(PI/2);add(a,neg,[EJ[1],RD,s*.90]);}
 cb([-3.86,.62,0],[.10,.16,2.3],alu,.02);for(const s of [-1,1])cb([-3.93,.84,s*.95],[.06,.14,.42],luzR,.02);
 for(const [e,doble] of [[EJ[0],0],[EJ[1],1]])for(const s of [-1,1]){const g=new T3.Group();g.position.set(e,RD,s*(doble?.92:1.02));g.rotation.x=s>0?0:PI;G.add(g);(G.userData.ruedas||(G.userData.ruedas=[])).push([g,s]);const L=(P,m,n=60)=>{const q=new T3.LatheGeometry(P.map(([x,y])=>new T3.Vector2(x,y)),n);q.rotateX(PI/2);add(q,m,null,null,g);},cu=doble?.28:.15;
  L([[.30,-cu],[.44,-cu],[.485,-cu+.03],[RD,-cu+.07],[RD,cu-.07],[.485,cu-.03],[.44,cu],[.31,cu-.01],[.295,cu-.03]],gom);for(const z of [-.05,0,.05]){const t=new T3.TorusGeometry(RD-.001,.006,6,60);add(t,neg,[0,0,z],null,g);}
  L(doble?[[.30,cu-.01],[.305,cu-.03],[.285,cu-.05],[.27,.05],[.20,.04],[.13,.06],[.125,.14],[0,.14]]:[[.30,cu-.005],[.305,cu-.02],[.285,cu-.035],[.27,cu-.09],[.225,cu-.05],[.15,cu+.0],[.14,cu+.02],[.12,cu+.07],[0,cu+.075]],llan);
  for(let i=0;i<8;i++){const an=(i+.5)/8*2*PI,o=new T3.CylinderGeometry(.034,.034,.012,20);o.rotateX(PI/2);add(o,neg,[.232*Math.cos(an),.232*Math.sin(an),doble?.046:cu-.050],null,g);}for(let i=0;i<10;i++){const an=i/10*2*PI,o=new T3.CylinderGeometry(.014,.014,.03,6);o.rotateX(PI/2);add(o,crom,[.165*Math.cos(an),.165*Math.sin(an),doble?.060:cu],null,g);}}
 // ---------- CAJA con el dibujo del champán
 const X0=-3.95,X1=1.52,YC=1.04,YT=3.60,LX=X1-X0,HY=YT-YC,cx=(X0+X1)/2,cy=(YC+YT)/2;cb([cx,cy,0],[LX,HY,2.50],bla,.05);
 for(const s of [-1,1]){for(const y of [YC+.05,YT-.04])cb([cx,y,s*1.235],[LX+.02,.10,.06],alu,.015);for(const x of [X0+.03,X1-.03])cb([x,cy,s*1.235],[.09,HY,.06],alu,.015);for(let i=0;i<5;i++)cb([X0+.45+i*1.14,YC+.05,s*1.272],[.12,.035,.012],luzN,.004);}
 for(const z of [-1.2,1.2])cb([X1-.0,cy,z],[.07,HY,.09],alu,.015);
 const W=2080,H=930,art=esp=>tex(W,H,(g,w,h)=>{const q=g.createLinearGradient(0,0,0,h);q.addColorStop(0,'#fffaf0');q.addColorStop(1,'#ffe9b8');g.fillStyle=q;g.fillRect(0,0,w,h);
   // ola dorada de champán con burbujas
   g.fillStyle='#ffc83a';g.beginPath();g.moveTo(0,h);g.lineTo(0,h*.86);g.bezierCurveTo(w*.25,h*.70,w*.45,h*1.02,w*.72,h*.80);g.bezierCurveTo(w*.86,h*.70,w*.94,h*.72,w,h*.76);g.lineTo(w,h);g.fill();g.fillStyle='rgba(255,255,255,.75)';for(let i=0;i<26;i++){const x=(i*397%w),y=h*(.60+.36*((i*0.618)%1)),r=6+((i*7)%5)*5;g.beginPath();g.arc(x,y,r,0,7);g.fill();}
   // la botella, tumbada, con el corcho saliendo
   g.save();g.translate(esp?w*.80:w*.20,h*.52);g.rotate(esp?-.42:.42);g.scale(1.10,1.10);const bo=()=>{g.beginPath();g.moveTo(-34,-372);g.lineTo(34,-372);g.lineTo(34,-190);g.bezierCurveTo(40,-120,98,-90,98,-10);g.lineTo(98,300);g.quadraticCurveTo(98,330,60,330);g.lineTo(-60,330);g.quadraticCurveTo(-98,330,-98,300);g.lineTo(-98,-10);g.bezierCurveTo(-98,-90,-40,-120,-34,-190);g.closePath();};g.fillStyle='#fffdf4';for(const [x,y,r] of [[0,-400,60],[-44,-452,48],[40,-470,54],[-6,-520,52],[66,-545,34],[-60,-540,30]]){g.beginPath();g.arc(x,y,r,0,7);g.fill();g.lineWidth=7;g.strokeStyle='#e8b340';g.stroke();}for(const [x,y,r] of [[0,-400,56],[-44,-452,44],[40,-470,50],[-6,-520,48]]){g.beginPath();g.arc(x,y,r,0,7);g.fill();}
   bo();g.save();g.fillStyle='#0f7a4a';g.fill();g.clip();g.fillStyle='#0a5a37';g.fillRect(36,-400,90,760);g.fillStyle='rgba(255,255,255,.35)';g.fillRect(-72,-60,20,360);g.fillStyle='#ffb921';g.fillRect(-120,-400,240,190);g.beginPath();g.ellipse(0,-210,60,26,0,0,7);g.fill();g.fillStyle='#d98c0c';g.fillRect(14,-400,40,200);g.fillStyle='#fff6e0';g.fillRect(-120,60,240,170);g.fillStyle='#ffb921';g.fillRect(-120,74,240,12);g.fillRect(-120,204,240,12);g.beginPath();g.arc(0,145,40,0,7);g.fill();g.restore();bo();g.lineWidth=10;g.strokeStyle='#07301f';g.stroke();
   g.restore();
   // letras gordas a mano, cada una con su sitio, sombra dorada
   const tx='CHAMPÁN';g.textAlign='center';g.textBaseline='middle';g.font='900 268px Inter, Arial Black, sans-serif';const an=[...tx].map(c=>g.measureText(c).width-14),to=an.reduce((a,b)=>a+b,0),k=Math.min(1,w*.63/to);let x=(esp?w*.045:w*.335);for(const [c,i] of [...tx].map((c,i)=>[c,i])){const a=an[i]*k;g.save();g.translate(x+a/2,h*.42+[6,-8,4,-4,8,-6,3][i]);g.rotate([-.03,.02,-.015,.03,-.02,.025,-.02][i]);g.scale(k,k*1.55);g.fillStyle='#f0a51a';g.fillText(c,12,13);g.fillStyle='#0b5a38';g.fillText(c,0,0);g.restore();x+=a;}},1);
 for(const s of [1,-1]){const t=art(s>0);t.wrapS=t.wrapT=T3.ClampToEdgeWrapping;t.anisotropy=8;add(new T3.PlaneGeometry(LX-.14,HY-.17),ph({map:t,roughness:.42,clearcoat:.6,clearcoatRoughness:.15}),[cx,cy+.005,s*1.256],[0,s>0?0:PI,0]);}
 return G;}
