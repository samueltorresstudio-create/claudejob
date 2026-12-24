// escenario95.js — LA ANILLA: trinchera de zarzos y cestones (z -1 a 3) + barrizal morado con charcos que reflejan el cielo + NIDO enemigo a 20 pasos (centro N) · TERRAZA de noche del «Verás» (X=200). Sin Blender.
// Ejes: la cámara mira hacia -z. Banqueta de barro donde se tumba el pescador: y=-.10, z -.4 a .9. Suelo de la trinchera: y=-.95, z 1 a 3. Nido: y=.80, z=-9.4.
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
import {mergeGeometries,mergeVertices} from 'three/addons/utils/BufferGeometryUtils.js';
export function construir({skyU,THREE,scene,MAT,GRAD,inkDe,boxUV,terT,tex,blot,grain,nz,nz2,ss,rnd}){
 const V=(x,y,z)=>new THREE.Vector3(x,y,z);const G={};
 const MADERA=(a,b,c,n)=>tex(256,256,(g,w,h)=>{g.fillStyle=a;g.fillRect(0,0,w,h);grain(g,w,h,n,[b,c],false,.5);},.9);
 Object.assign(MAT,{
  barro:{map:tex(256,256,(g,w,h)=>{g.fillStyle='#75606a';g.fillRect(0,0,w,h);blot(g,w,h,40,['#614e5a','#8b747a','#564450'],10,34,.45);},.6)},barroC:{color:0x957a80},barroO:{color:0x574450},barroM:{color:0x86696e},
  zarzo:{map:MADERA('#b89a80','#9a7c64','#d2b498',18),color:0xd8c0b0},zarzoO:{map:MADERA('#94786a','#7a6054','#ae9080',18),color:0xc8b0a4},estacaZ:{color:0x64505a},saco1:{map:MAT.sandbag.map,color:0xcdb39a},saco2:{map:MAT.sandbag2.map,color:0xb79a86},sacoE1:{map:MAT.sandbag.map,color:0xa9ad92},sacoE2:{map:MAT.sandbag2.map,color:0x969c84},
  tronco95:{color:0x4a3438},tronco95c:{color:0xb98a62},gra:{color:0x5f6f45},graO:{color:0x3d4a30},graT:{color:0x8b8f86},oro95:{color:0xffc62e,emissive:0x8a5200,emissiveIntensity:.55},lodo:{color:0x94694f},lodoO:{color:0x74503f},
  caj95:{map:MADERA('#c6a07a','#a8825c','#dcbc98',22)},caj95o:{map:MADERA('#a07e62','#84644c','#b89678',22)},caj95d:{color:0x3a2c30},herr:{color:0x6a6260},chapa95:{map:tex(256,256,(g,w,h)=>{g.fillStyle='#9aa39a';g.fillRect(0,0,w,h);blot(g,w,h,16,['#a8694a','#b8764e','#8a948c'],10,40,.55);},.7),side:THREE.DoubleSide},
  metalV:{color:0x5a6a58},metalO:{color:0x39443c},lat95:{color:0xd9ab45},palB:{color:0xeee4d2},palR:{color:0xc4574a},cafeB:{color:0xc8503e},cafeC:{color:0xf0e2c2},cafeN:{color:0x3a2018},cuero95:{color:0x9a6238},hier:{color:0x4a4648},red95:{color:0xe8dcc6},
  pied:{color:0xd8a888},piedO:{color:0xb98872},piz:{color:0x6c5f86},hueco:{color:0x3a2a3c},reloj:{color:0xf8ead0},tranA:{color:0xe0a83e},tranB:{color:0xf4e6c8},tranO:{color:0x5a4a52},vid95:{color:0x8fb4c0},agu:{color:0xf0a070},
  tiza95:{color:0x3a4a42},telaA:{color:0x7f98ac,side:THREE.DoubleSide},telaB:{color:0xd8b27a,side:THREE.DoubleSide},hollin:{color:0x2a2226},esmB:{color:0xf2eee6},esmA:{color:0x4f7898},bota95:{color:0x33262a},
  cajT:{map:MADERA('#8e705a','#745844','#a4866c',16)},baldosa:{map:tex(512,512,(g,w,h)=>{for(let i=0;i<8;i++)for(let j=0;j<8;j++){g.fillStyle=(i+j)%2?'#a4695a':'#b87c68';g.fillRect(i*64,j*64,62,62);}},.5)},cal:{color:0xd9d2e6},calO:{color:0x9d96bc},tejN:{color:0x7c5a72},casN:{color:0x5e5a92},casN2:{color:0x6e64a0},ventL:{color:0xffd878,emissive:0xffb840,emissiveIntensity:.9},bomb:{color:0xfff0b8,emissive:0xffd060,emissiveIntensity:1.6},mac:{color:0xb8674a},hojN:{color:0x4f8a5a},hojN2:{color:0x3f7450},cohR:{color:0xe0483e},cohA:{color:0x3f86d0},cohY:{color:0xf4c23a},cohV:{color:0x4fa860},cohB:{color:0xf8f0e0},silA:{color:0x4a90b0},silB:{color:0xf0e6d8}});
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

 // ================= TERRENO =================
 const N=[1.2,.80,-9.4];G.N=N;const sm=ss;
 const CH=[[-1.0,-2.9,1.05],[1.7,-3.9,1.25],[-2.0,-6.6,1.15],[.1,-5.9,.85],[3.7,-2.3,1.0],[4.9,-7.4,1.4],[-4.6,-4.4,1.3],[-5.6,-10.5,1.9],[5.6,-13.5,2.0],[-1.0,-14.5,1.6],[.95,2.0,.5],[-3.2,2.1,.55]];
 const raw=(x,z)=>{let y=.06*nz(x*.7,z*.7)+.03*nz(x*1.9+3,z*1.7);const near=1-sm(-1.2,-2.4,z)*1;y*=.35+.65*(1-near);
  y+=.80*sm(-4.2,-7.6,z)*(1-sm(-11.8,-15,z)*.75);const d=Math.hypot((x-N[0])*.85,z-N[2]);const k=1-sm(2.1,3.1,d);y=y*(1-k)+N[1]*k;
  const tr=sm(.92,1.0,z)*(1-sm(3.0,3.12,z));y=y*(1-tr)-.95*tr;const bq=sm(-.62,-.40,z)*(1-sm(.90,.98,z));y=y*(1-bq)-.10*bq;
  y+=sm(-24,-70,z)*(3.4+2.6*Math.sin(x*.05+1.4)+1.6*Math.sin(x*.11-.6))+sm(14,60,Math.abs(x))*4.5*sm(-2,-30,z)+sm(5,40,z)*(1.8+1.4*Math.sin(x*.07));return y;};
 for(const c of CH)c.push(raw(c[0],c[1]));
 const hf=(x,z)=>{let y=raw(x,z);for(const [cx,cz,r,b] of CH){const a=Math.atan2(z-cz,x-cx),q=r*(1+.13*Math.sin(a*3+cx)+.08*Math.sin(a*5+cz)),d=Math.hypot(x-cx,(z-cz)*1.25);if(d<q*1.7){const k=1-sm(q*.72,q*1.02,d),l=1-sm(q*1.05,q*1.7,d);y=y*(1-l)+(b+.035)*l;y=y*(1-k)+(b-.13)*k;}}return y;};G.HF=hf;window.HF=hf;
 const suelo=(w,d,nx,nzz,cx,cz,name,hueco)=>{const g=new THREE.PlaneGeometry(w,d,nx,nzz);g.rotateX(-Math.PI/2);g.translate(cx,0,cz);const p=g.attributes.position,c=new Float32Array(p.count*3),col=new THREE.Color();
  const A=new THREE.Color('#7f6672'),B=new THREE.Color('#987c80'),C=new THREE.Color('#5a4756'),D=new THREE.Color('#8f7aa6');
  for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i);let y=hf(x,z);if(hueco&&hueco(x,z))y-=3;p.setY(i,y);col.copy(A).lerp(B,sm(-.6,1.0,nz2(x*.45,z*.45))*.8);let q=0;for(const [cx,cz,r] of CH)q=Math.max(q,1-sm(r*.85,r*1.75,Math.hypot(x-cx,(z-cz)*1.25)));q=Math.max(q,.8*sm(.88,1.02,z)*(1-sm(3.0,3.3,z)));col.lerp(C,q*.8);col.lerp(D,sm(-26,-75,z)*.75);c.set([col.r,col.g,col.b],i*3);}
  g.setAttribute('color',new THREE.BufferAttribute(c,3));g.computeVertexNormals();boxUV(g,.2);const m=new THREE.Mesh(g,new THREE.MeshToonMaterial({map:terT,vertexColors:true,gradientMap:GRAD}));m.receiveShadow=true;m.name=name;scene.add(m);};
 suelo(24,22,240,220,0,-7,'campo');suelo(280,170,140,100,0,-66,'campo_l',(x,z)=>Math.abs(x)<11.6&&z>-17.6);suelo(280,60,120,40,0,33.9,'campo_a');for(const s of [-1,1])suelo(120,22,60,60,s*71.9,-7,'campo_b');
 // charcos: espejo del cielo (con el sol dentro)
 {const mt=new THREE.ShaderMaterial({uniforms:Object.assign({t95:{value:0}},skyU),vertexShader:'varying vec3 wp;void main(){vec4 q=modelMatrix*vec4(position,1.);wp=q.xyz;gl_Position=projectionMatrix*viewMatrix*q;}',
   fragmentShader:`uniform vec3 top,mid,hor,sunCol,sunDir;uniform float t95;varying vec3 wp;
   void main(){vec3 v=normalize(wp-cameraPosition);vec3 n=normalize(vec3(.018*sin(wp.x*9.+wp.z*5.+t95*2.),1.,.022*sin(wp.z*13.+wp.x*3.-t95*1.7)));vec3 r=reflect(v,n);float y=max(r.y,0.);
    vec3 c=mix(hor,mid,smoothstep(0.,.26,y));c=mix(c,top,smoothstep(.22,.8,y));vec3 sd=normalize(vec3(sunDir.x,max(sunDir.y,.05),sunDir.z));float a=length((r.xz/max(length(r.xz),.001))-(sd.xz/max(length(sd.xz),.001)));
    c+=sunCol*.55*exp(-a*a*18.)*(1.-smoothstep(.0,.6,y));float g=smoothstep(.93,1.,sin(wp.z*6.+wp.x*1.3-t95*1.1)*.5+.5)*smoothstep(.55,.95,sin(wp.x*2.7+wp.z*1.1+t95*.4)*.5+.5);c=mix(c,vec3(1.,.95,.80),g*.6);c*=.93;gl_FragColor=vec4(c,1.);
#include <colorspace_fragment>
}`});G.charcoMat=mt;for(const [x,z,r,b] of CH){const g=new THREE.CircleGeometry(r*1.3,40);g.rotateX(-Math.PI/2);const m=new THREE.Mesh(g,mt);m.name='charcos';m.position.set(x,b-.045,z);scene.add(m);}}

 // ================= piezas =================
 const tronco=(o,x,z,s,l=0)=>{const y=hf(x,z)-.15;o.cyl([x,y,z],[x+l*.5*s,y+1.5*s,z],.24*s,'tronco95',.17*s,10);o.cyl([x+l*.5*s,y+1.5*s,z],[x+l*.85*s,y+2.4*s,z],.17*s,'tronco95',.12*s,10);for(let i=0;i<6;i++){const a=i*1.05;o.cono([x+l*.85*s+Math.cos(a)*.07*s,y+2.34*s,z+Math.sin(a)*.07*s],.055*s,R(.18,.62)*s,i%2?'tronco95c':'tronco95',5);}
  o.cyl([x+l*.4*s,y+1.2*s,z],[x+(l*.4+.75)*s,y+1.85*s,z+.1],.08*s,'tronco95',.03*s,7);o.cyl([x+(l*.4+.45)*s,y+1.6*s,z+.05],[x+(l*.4+.55)*s,y+2.15*s,z+.1],.04*s,'tronco95',.012*s,6);o.cyl([x+l*.55*s,y+1.65*s,z],[x+(l*.55-.6)*s,y+2.2*s,z],.07*s,'tronco95',.025*s,7);};
 const terrones=(o,x,z,n,r,k=1,m=['barro','barroO','barroC'])=>{for(let i=0;i<n;i++){const a=rnd()*6.28,d=r*Math.sqrt(rnd()),X=x+Math.cos(a)*d,Z=z+Math.sin(a)*d;o.rock([X,hf(X,Z)+.02*k,Z],[R(.05,.13)*k,R(.04,.09)*k,R(.05,.12)*k],pick(m),[rnd()*3,rnd()*3,0]);}};
 const cesto=(o,x,z,h=.62,r=.33,y0)=>{const y=y0??hf(x,z)-.12;for(let i=0;i<6;i++){const u=(i+.5)/6;o.cyl([x,y+h*(i/6),z],[x,y+h*((i+1)/6),z],r*(1+.05*Math.sin(u*3.1)),i%2?'zarzo':'zarzoO',r*(1+.05*Math.sin((u+.16)*3.1)),18);}for(let i=0;i<9;i++){const a=i/9*6.283;o.cyl([x+Math.cos(a)*r*1.03,y,z+Math.sin(a)*r*1.03],[x+Math.cos(a)*r*1.03,y+h+.07,z+Math.sin(a)*r*1.03],.02,'estacaZ',.016,5);}o.ell([x,y+h,z],[r*.93,.13,r*.93],'barro',[0,0,0],12);for(let i=0;i<4;i++)o.rock([x+R(-.2,.2),y+h+.1,z+R(-.15,.15)],[.08,.06,.07],pick(['barro','barroC']),[i,i,0]);};
 const saco=(o,x,y,z,ry=0,m='saco1',k=1,rz=0)=>o.box([x,y,z],[.62*k,.22*k,.36*k],m,[0,ry,rz],.10);
 const casco95=(o,x,y,z,k=1,c='esmA',r=[0,0,0])=>{o.ell([x,y+.03*k,z],[.17*k,.13*k,.17*k],c,r,12);o.cyl([x,y+.01*k,z],[x,y+.035*k,z],.27*k,c,.22*k,18);};

 // ================= NUESTRA TRINCHERA: zarzos (ramas trenzadas), cestones y banqueta de barro =================
 {const o=OBJ('zarzos');for(let p=0;p<11;p++){const x0=-6.6+p*1.2;for(let i=0;i<=4;i++){const x=x0+i*.3;o.cyl([x,-1.05,1.0],[x,.02+.05*Math.sin(p*3+i),.98],.030,'estacaZ',.022,6);}
   for(let r=0;r<8;r++){const y=-.90+r*.115;let a=null;for(let i=0;i<=12;i++){const x=x0+i*.1,b=[x,y+.008*Math.sin(i*2+r),1.0+.036*Math.cos((i/3+r)*Math.PI)];if(a)o.cyl(a,b,.045,r%2?'zarzo':'zarzoO',.045,6);a=b;}}}o.fin();
  const c=OBJ('cestones');for(const x of [-5.6,-4.85,-4.1,-3.35,-2.6,-1.88,-1.18,1.42,2.14,2.88,3.62,4.36,5.1,5.8])cesto(c,x+R(-.03,.03),-.86+R(-.05,.05),R(.40,.52),.34);c.fin();
  const s=OBJ('sacosT');for(const [x,y,z,r,q] of [[-.62,.02,-.78,.1,0],[-.55,.23,-.80,-.1,1],[1.0,.02,-.80,-.1,1],[1.02,.23,-.80,.12,0]])saco(s,x,y,z,r,q?'saco2':'saco1');s.fin();
  // donde se recuesta: dos sacos y su capote enrollado
  const m=OBJ('camaP');saco(m,-.30,-.02,.10,.10,'saco2',1.05);saco(m,-.74,.0,.04,-.12,'saco1',1.05);saco(m,-.62,.20,-.02,.06,'saco2',.95);m.fin();
  const e=OBJ('escala95');for(const x of [2.1,2.62])e.cyl([x,-.95,1.42],[x,.35,.95],.035,'estacaZ',.032,7);for(let i=0;i<5;i++)e.cyl([2.1,-.72+i*.24,1.33-i*.087],[2.62,-.72+i*.24,1.33-i*.087],.026,'tronco95c',.026,6);e.fin();
  const d=OBJ('tablas');for(let i=0;i<22;i++){const x=-6.2+i*.58;if(Math.abs(x-.95)<.62||Math.abs(x+3.2)<.7)continue;d.box([x,-.90,2.1],[.46,.05,1.15],'duck',[0,R(-.05,.05),0]);}d.fin();
  // caja de granadas VACÍA (era la última) y latas
  const v=OBJ('cajaVacia');v.box([0,.03,0],[.74,.05,.44],'caj95o');for(const q of [-1,1]){v.box([0,.17,q*.21],[.74,.28,.035],'caj95');v.box([q*.36,.17,0],[.035,.28,.44],'caj95');}for(let i=0;i<7;i++){const a=i*2.4;v.cyl([-.24+.08*i,.10+.012*(i%3),Math.sin(a)*.1],[-.14+.08*i,.12+.03*(i%2),Math.sin(a+1)*.14],.010,'cafeC',.006,4);}v.fin(scene,[1.62,-.10,.10]).rotation.y=-.22;cartel(G.cajaVacia,'cajaVacia','GRANADAS: 0',.64,.17,[0,.17,.232],null,{bg:'#d8a066'});
  const t=OBJ('trastos');for(const [x,z,c] of [[2.45,.25,'cafeB'],[2.62,.42,'lat95']]){t.cyl([x,-.10,z],[x,.08,z],.07,c,.07,14);t.cyl([x,.08,z],[x,.095,z],.073,'graT',.073,14);}casco95(t,-2.35,-.02,.25,1.0,'telaA',[.3,0,.3]);
   t.cyl([-2.9,-.10,.55],[-2.9,.42,.40],.028,'tronco95c');t.box([-2.9,.50,.37],[.20,.24,.03],'herr',[-.3,0,0]);t.fin();}
 // retaguardia (solo se ve si la cámara mira hacia +z): tienda, carro de cocina, troncos
 {const o=OBJ('atras');const tz=(x,z,k,c)=>{const y=hf(x,z);const g=new THREE.ConeGeometry(1.5*k,1.9*k,4);g.rotateY(Math.PI/4);g.scale(1.3,1,1);g.translate(x,y+.9*k,z);o.put(g,c);o.bx([x,y+.5*k,z-.78*k],[.6*k,1.0*k,.1],'hueco',[.42,0,0]);};tz(-3.6,8.2,1,'telaB');tz(4.4,9.5,1.15,'telaA');const x=.8,z=7.6,y=hf(x,z);o.cyl([x-.6,y+.95,z],[x+.6,y+.95,z],.42,'hollin',.42,18);o.cyl([x+.3,y+1.3,z],[x+.3,y+2.4,z],.09,'hollin',.09,10);for(const s of [-1,1])o.tor([x+s*.45,y+.45,z-.5],.42,.06,'tronco95',[0,0,0]);for(const [a,b,s] of [[-7,7,1.2],[7.5,6.5,1.3],[-1.6,12,1.5]])tronco(o,a,b,s,.2);o.fin();}

 // ================= TIERRA DE NADIE: pocas cosas y grandes =================
 {const o=OBJ('troncos');for(const [x,z,s,l] of [[-3.5,-5.6,1.05,-.25],[4.4,-5.2,1.1,.3],[-6.6,-8.5,1.3,.2],[5.4,-10.8,1.35,-.3],[-2.6,-17,1.5,.2],[8.6,-16,1.6,.1],[-9.5,-15,1.6,-.2],[3.6,-21,1.7,.25]])tronco(o,x,z,s,l);o.fin();
  const t=OBJ('terrones');for(const [x,z,r] of CH)if(z<0)for(let i=0;i<9;i++){const a=i/9*6.28+rnd(),d=r*R(1.0,1.18),X=x+Math.cos(a)*d,Z=z+Math.sin(a)*d/1.25;t.rock([X,hf(X,Z)+.01,Z],[R(.06,.14),R(.04,.09),R(.06,.12)],pick(['barro','barroC','barroO']),[rnd()*3,rnd()*3,0]);}terrones(t,-2.8,-1.9,5,.7);terrones(t,.6,-2.0,5,.6,.9);t.fin();
  // caballos de frisa (dos), sin tinta en el alambre
  const f=OBJ('frisas');for(const [x,z,r] of [[-2.7,-4.9,.35],[3.1,-6.1,-.4]]){const S=f.mat(()=>0);f.cyl([-.75,.42,0],[.75,.42,0],.045,'tronco95',.045,8);for(const q of [-.6,-.2,.2,.6])for(const s of [-1,1])f.cyl([q,.42-.42,-s*.36],[q,.42+.36,s*.31],.034,'tronco95',.018,6);f.mueve(S,new THREE.Matrix4().makeRotationY(r).setPosition(x,hf(x,z)-.03,z));}f.fin();
  // botas clavadas en el barro y obús sin explotar
  const b=OBJ('restos');{const x=2.55,z=-3.3,y=hf(x,z);b.cyl([x,y-.05,z],[x+.05,y+.20,z],.065,'bota95',.075,10);b.ell([x-.02,y+.18,z],[.07,.03,.07],'cuero95');const X=-1.75,Z=-4.35,Y=hf(X,Z);b.cyl([X,Y-.1,Z],[X+.24,Y+.38,Z],.10,'hier',.10,14);for(let i=0;i<4;i++){const a=i*1.57+.4;b.box([X+.27+Math.cos(a)*.08,Y+.44,Z+Math.sin(a)*.08],[.13,.16,.02],'palR',[0,-a,-.46],.004);}}b.fin();}
 // iglesia medio hundida (torre torcida, reloj y nave partida)
 {const o=OBJ('iglesia');o.box([0,3.6,0],[2.5,8.2,2.5],'pied',[0,0,0],.05);o.box([0,7.75,0],[2.85,.3,2.85],'piedO');o.box([0,5.0,0],[2.7,.22,2.7],'piedO');const g=new THREE.ConeGeometry(1.95,3.4,4);g.rotateY(Math.PI/4);g.translate(0,9.6,0);o.put(g,'piz');o.cyl([0,11.2,0],[0,12.3,0],.06,'herr');o.cyl([-.32,11.9,0],[.32,11.9,0],.06,'herr');
  for(const x of [-.55,.55]){o.box([x,6.35,1.24],[.62,1.5,.14],'hueco');o.cyl([x,7.1,1.17],[x,7.1,1.31],.31,'hueco',.31,16);}o.cyl([0,3.55,1.2],[0,3.55,1.36],.82,'piedO',.82,24);o.cyl([0,3.55,1.3],[0,3.55,1.40],.70,'reloj',.70,24);o.box([.0,3.78,1.42],[.07,.5,.03],'hueco');o.box([.16,3.50,1.42],[.36,.07,.03],'hueco',[0,0,-.3]);o.rock([1.25,6.2,1.1],[.5,.6,.4],'hueco');
  // nave
  o.box([3.6,.9,-.6],[5.0,3.0,2.6],'pied',[0,0,0],.05);for(const s of [-1,1])o.box([3.3,2.9,-.6+s*.78],[4.4,.18,1.9],'piz',[s*.72,0,0]);for(const x of [2.4,4.2]){o.box([x,1.2,.72],[.6,1.2,.1],'hueco');o.cyl([x,1.8,.67],[x,1.8,.78],.3,'hueco',.3,14);}for(let i=0;i<6;i++)o.rock([5.9+R(-.4,.4),1.2+R(-.6,1.4),-.4+R(-.8,.8)],[.5,.45,.5],'piedO',[i,i,0]);
  for(let i=0;i<14;i++)o.rock([R(-2.4,6.4),.0+R(-.2,.2),2.0+R(-.5,.8)],[R(.4,.9),R(.3,.5),R(.4,.7)],pick(['barroC','barro','piedO']),[rnd()*3,rnd()*3,0]);const q=o.fin(scene,[-6.4,hf(-6.4,-29)-1.3,-29]);q.rotation.set(-.03,.16,.13);}
 // tranvía volcado en un cráter
 {const o=OBJ('tranvia');o.box([0,.80,0],[4.2,.95,1.35],'tranA',[0,0,0],.12);o.box([0,1.62,0],[4.1,.80,1.28],'tranB',[0,0,0],.12);o.box([0,2.10,0],[4.35,.18,1.45],'tranA',[0,0,0],.08);o.box([0,2.28,0],[2.8,.22,.8],'tranB',[0,0,0],.08);for(let i=0;i<5;i++){const x=-1.62+i*.81;o.box([x,1.62,.645],[.60,.52,.05],i===1||i===3?'hueco':'vid95',[0,0,0],.05);}o.box([0,1.12,.69],[4.2,.08,.04],'tranB');o.box([0,.30,0],[3.6,.18,1.1],'tranO');for(const x of [-1.3,-.7,.7,1.3])for(const s of [-1,1]){o.cyl([x,.10,s*.52],[x,.10,s*.62],.26,'tranO',.26,18);o.cyl([x,.10,s*.62],[x,.10,s*.66],.10,'herr',.10,12);}o.cyl([.2,2.35,0],[-1.5,3.3,.3],.03,'tranO',.02,6);
  for(const s of [-1,1])o.ell([s*2.13,.85,0],[.05,.14,.14],'reloj');const g=o.fin(scene,[-4.4,hf(-4.4,-11.6)-.30,-11.6]);g.rotation.set(-.42,.42,.16);cartel(g,'tranvia','LÍNEA 13|PLAYA',1.25,.34,[0,2.28,.415],null,{bg:'#3a2c38',col:'#ffd878',bg0:0,k:.8});cartel(g,'tranvia','13',.42,.42,[1.62,.76,.70],null,{bg:'#f4e6c8',bg0:0,k:.8});}

 // ================= GRANADAS Y ANILLA (plantillas para obj3; la granada mide .30 de alto con la palanca) =================
 const anilla=(o,c,rot,k=1)=>{const S=o.mat(()=>0);o.tor([0,-.088,0],.082,.0165,'oro95',[0,0,0],8,26);o.cyl([0,-.02,0],[0,.075,0],.011,'oro95',.009,7);o.tor([0,-.004,0],.019,.010,'oro95',[0,Math.PI/2,0],6,12);o.mueve(S,new THREE.Matrix4().compose(V(...c),new THREE.Quaternion().setFromEuler(E3(...rot)),V(k,k,k)));};
 const granada=(o,q={})=>{const S=o.mat(()=>0),fino=!q.lo;o.ell([0,0,0],[.080,.108,.080],'graO',[0,0,0],fino?16:8);const nr=4,nc=fino?9:7;for(let r=0;r<nr;r++){const y=-.072+r*.048,rr=.081*Math.sqrt(Math.max(.2,1-(y/.118)**2));for(let c=0;c<nc;c++){const a=c/nc*6.283+(q.g||0),w=2*Math.PI*rr/nc*.80;const p=[Math.sin(a)*rr,y,Math.cos(a)*rr];fino?o.box(p,[w,.040,.028],'gra',[0,a,0],.010):o.bx(p,[w,.039,.026],'gra',[0,a,0]);}}
  o.cyl([0,.098,0],[0,.128,0],.036,'graT',.034,fino?14:8);o.cyl([0,.125,0],[0,.150,0],.027,'graT',.024,fino?14:8);
  // palanca
  o.box([.030,.152,0],[.075,.013,.030],'graT',[0,0,-.12],.004);o.box([.084,.085,0],[.013,.135,.030],'graT',[0,0,.20],.004);
  if(q.lodo){for(const [x,y,z,r] of [[0,-.075,.02,.078],[.055,-.02,.035,.052],[-.055,-.035,.03,.056],[.01,-.03,.066,.046],[.03,-.06,-.04,.07],[-.03,.02,-.05,.06],[-.045,.055,.045,.034],[.045,.06,.045,.028],[.0,.115,.018,.040],[-.02,-.1,.05,.05]])o.ell([x,y,z],[r,r*.86,r*.8],'lodo',[0,0,x*4],10);for(const [x,y,z] of [[-.075,.005,.05],[.08,-.05,.045],[.02,.035,.075]])o.ell([x,y,z],[.018,.018,.014],'lodoO',[0,0,0],7);}
  if(q.anilla)anilla(o,[-.040,.128,.012],q.ra||[0,0,-1.05],1);
  if(q.m)o.mueve(S,q.m);};
 G.granada=granada;
 {const T=(k,fn)=>{const o=OBJ('T_'+k);fn(o);o.fin(scene,[0,-60,0]);};
  T('granL',o=>granada(o,{anilla:1}));T('granB',o=>granada(o,{anilla:1,lodo:1}));T('granS',o=>granada(o,{}));T('granC',o=>granada(o,{lodo:1}));T('anilla',o=>anilla(o,[0,.06,0],[0,0,0]));
  T('saco3',o=>saco(o,0,0,0,0,'sacoE1'));T('lata3',o=>{o.cyl([0,-.13,0],[0,.13,0],.11,'cafeB',.11,16);o.cyl([0,-.05,0],[0,.06,0],.113,'cafeC',.113,16);o.cyl([0,.13,0],[0,.14,0],.115,'graT',.115,16);});T('tabla3',o=>o.box([0,0,0],[.9,.12,.04],'caj95'));T('chapa3',o=>o.box([0,0,0],[.7,.02,.5],'chapa95',[.1,0,.1]));
  T('terronP',o=>o.rock([0,0,0],[.06,.045,.07],'barroM'));T('terronG',o=>{o.rock([0,0,0],[.2,.15,.22],'barro');o.rock([.08,.06,.05],[.12,.1,.1],'barroC');});T('casco3',o=>{o.ell([0,0,0],[.26,.22,.26],'metalV',[0,0,0],14);o.cyl([0,-.03,0],[0,.0,0],.30,'metalV',.27,18);for(const s of [-1,1])o.cyl([s*.22,.05,0],[s*.44,.28,0],.06,'reloj',.012,8);});
  T('cohete3',o=>{o.cyl([0,-.5,0],[0,.1,0],.012,'tronco95c');o.cyl([0,0,0],[0,.24,0],.05,'cohR',.05,12);o.cyl([0,.08,0],[0,.16,0],.052,'cohB',.052,12);o.cono([0,.24,0],.07,.13,'cohY',12);});}

 // ================= NIDO ENEMIGO: cada pieza es un objeto suelto con su centro, para que salte por piezas =================
 const [nx,ny,nz0]=N,P0=(x,y,z)=>[nx+x,ny+y,nz0+z];const NP=[];G.NP=NP;const fn=(o,name,p)=>{const g=o.fin(scene,P0(...p));NP.push(name);return g;};
 // sacos: arco delantero (bajo delante de la ametralladora) y muro alto detrás
 {let k=0;const S=(x,y,z,ry,m)=>{const n='sN_'+String(k++).padStart(2,'0'),o=OBJ(n);o.box([0,0,0],[.66,.23,.38],m,[0,0,0],.105);fn(o,n,[x,y,z]).rotation.y=ry;};
  for(let r=0;r<3;r++){const xs=r<2?[-1.62,-1.0,-.38]:[-1.66,-1.06];xs.forEach((x,i)=>S(x+(r%2)*.16+(r===2?.02:0),.10+r*.205,.98-.10*Math.abs(i-1.6)-r*.03,(i-1)*-.07,(i+r)%2?'sacoE1':'sacoE2'));}
  for(let r=0;r<6;r++)for(let i=0;i<2;i++)S(-1.92+.05*r%2*.02,.10+r*.205,.42-i*.62-(r%2)*.24,1.571,(i+r)%2?'sacoE2':'sacoE1');          // lado izquierdo, alto
  for(let r=0;r<5;r++)for(let i=0;i<2;i++)S(1.92,.10+r*.205,.34-i*.62-(r%2)*.24,1.571,(i+r)%2?'sacoE1':'sacoE2');                      // lado derecho
  for(let r=0;r<6;r++)for(let i=0;i<6;i++)S(-1.62+i*.64+(r%2)*.12,.10+r*.205,-1.02,0,(i+r)%2?'sacoE1':'sacoE2');                          // detrás
  G.NSACOS=k;}
 {const o=OBJ('sueloN');for(let i=0;i<7;i++)o.box([-1.5+i*.5,.0,0],[.46,.12,1.7],'caj95o',[0,R(-.03,.03),0]);fn(o,'sueloN',[0,.06,-.05]);}
 // postes de portería (blancos) y larguero: se cree portero
 {const p=OBJ('postN_i');p.cyl([0,-1.12,0],[0,1.12,0],.055,'palB',.05,12);for(const y of [-.7,0,.7])p.cyl([0,y-.10,0],[0,y+.10,0],.058,'palR',.057,12);fn(p,'postN_i',[-1.62,1.24,.62]);const q=OBJ('postN_d');q.cyl([0,-1.12,0],[0,1.12,0],.055,'palB',.05,12);for(const y of [-.7,0,.7])q.cyl([0,y-.10,0],[0,y+.10,0],.058,'palR',.057,12);fn(q,'postN_d',[1.72,1.24,.62]);
  const r=OBJ('postN_a');for(const x of [-1.62,1.72])r.cyl([x,-1.0,0],[x,1.12,0],.05,'estacaZ',.05,8);fn(r,'postN_a',[0,1.24,-1.22]);}
 // tejadillo de chapa ondulada, remendado
 {const o=OBJ('chapaN');const n=30,w=4.1,d=2.5;const pos=[],idx=[];for(let i=0;i<=n*4;i++)for(let j=0;j<=1;j++){const x=-w/2+w*i/(n*4);pos.push(x,.028*Math.sin(i/(n*4)*n*6.283)+.02*Math.sin(x*2),-d/2+d*j);}for(let i=0;i<n*4;i++){const a=i*2;idx.push(a,a+1,a+2,a+2,a+1,a+3);}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setIndex(idx);g.computeVertexNormals();o.put(g,'chapa95');o.box([-1.0,.06,.6],[.8,.02,.7],'chapa95',[0,.3,0]);o.box([0,-.02,1.25],[4.14,.15,.08],'palB',[0,0,0],.03);o.box([0,-.05,-1.1],[4.0,.09,.08],'estacaZ');for(const [x,z] of [[-.9,.2],[1.1,-.3]])saco(o,x,.14,z,.6*x,'sacoE2',.9);const q=fn(o,'chapaN',[.05,2.42,-.28]);q.rotation.set(.10,0,-.035);}
 // red de portería al fondo y pizarra con la cuenta de granadas devueltas
 {const o=OBJ('redN',0,{sh:0});for(let i=0;i<=16;i++)o.cyl([-1.6+i*.21,-.5,0],[-1.6+i*.21,.5,0],.007,'red95',.007,4);for(let j=0;j<=5;j++)o.cyl([-1.6,-.5+j*.2,0],[1.76,-.5+j*.2,0],.007,'red95',.007,4);fn(o,'redN',[0,1.80,-1.16]);
  const p=OBJ('pizN');p.box([0,0,0],[1.02,.66,.05],'caj95');p.box([0,0,.018],[.92,.56,.03],'tiza95');const g=fn(p,'pizN',[-1.02,1.62,-.78]);g.rotation.set(-.06,.12,.05);cartel(g,'pizN','DEVUELTAS',.88,.52,[0,0,.036],null,{bg:'#3a4a42',bg0:0,col:'#3a4a42',draw:(c,W,H)=>{c.fillStyle='#f0ead8';c.font=`900 ${H*.24}px "Comic Sans MS", Arial, sans-serif`;c.textAlign='center';let f=H*.27;do{c.font=`900 ${f}px Arial, sans-serif`;f-=2;}while(c.measureText('DEVUELTAS').width>W*.86);c.fillText('DEVUELTAS',W/2,H*.2);c.strokeStyle='#f0ead8';c.lineWidth=H*.028;c.lineCap='round';for(let r=0;r<2;r++)for(let k=0;k<4;k++){const x=W*(.09+k*.225),y=H*(.42+r*.30);for(let j=0;j<4;j++){c.beginPath();c.moveTo(x+j*W*.036,y);c.lineTo(x+j*W*.036+3,y+H*.2);c.stroke();}c.beginPath();c.moveTo(x-W*.02,y+H*.16);c.lineTo(x+W*.135,y+H*.03);c.stroke();}}});}
 // colgajos robados: bota, sartén, casco nuestro, despertador, cantimplora
 {const o=OBJ('colgN');const h=[-1.72,-.44,.62,1.02,1.42];h.forEach((x,i)=>o.cyl([x,0,0],[x,-.16-.03*(i%2),0],.007,'cafeN',.007,4));
  o.cyl([h[0],-.16,0],[h[0],-.38,0],.055,'bota95',.065,10);o.ell([h[0]+.05,-.39,.02],[.10,.045,.055],'bota95');
  o.cyl([h[1],-.36,-.015],[h[1],-.36,.02],.135,'hollin',.15,20);o.cyl([h[1],-.19,0],[h[1],-.24,0],.02,'hollin',.02);
  casco95(o,h[2],-.27,0,.75,'telaA',[0,0,0]);
  o.cyl([h[3],-.31,-.03],[h[3],-.31,.03],.105,'lat95',.105,20);o.cyl([h[3],-.31,.03],[h[3],-.31,.036],.085,'reloj',.085,20);o.cyl([h[3],-.31,.04],[h[3],-.25,.04],.008,'hueco');o.cyl([h[3],-.31,.04],[h[3]+.045,-.33,.04],.008,'hueco');for(const s of [-1,1])o.ell([h[3]+s*.07,-.20,0],[.045,.035,.04],'lat95');
  o.cyl([h[4],-.30,-.045],[h[4],-.30,.045],.11,'esmA',.11,18);o.cyl([h[4],-.19,0],[h[4],-.15,0],.03,'cuero95');fn(o,'colgN',[0,2.20,-.50]);}
 // botes de café y taza encima de los sacos de la izquierda
 {for(const [i,x,z,k] of [[0,-1.70,.80,1.05],[1,1.92,.05,.95]]){const n='boteN'+i,o=OBJ(n);o.cyl([0,-.15*k,0],[0,.15*k,0],.12*k,'cafeB',.12*k,18);o.cyl([0,.15*k,0],[0,.165*k,0],.125*k,'graT',.125*k,18);o.cyl([0,-.155*k,0],[0,-.14*k,0],.125*k,'graT',.125*k,18);const g=fn(o,n,[x,(i?1.045:.625)+.15*k,z]);const t=tex(256,128,(c,W,H)=>{c.fillStyle='#f2e4c4';c.fillRect(0,0,W,H);c.fillStyle='#5a2a1e';c.textAlign='center';c.textBaseline='middle';c.font='900 78px Arial Black, Impact, sans-serif';c.fillText('CAFÉ',W/2,H*.54);});const m=new THREE.Mesh(new THREE.CylinderGeometry(.123*k,.123*k,.15*k,18,1,true,-1.0,2.0),new THREE.MeshToonMaterial({map:t,gradientMap:GRAD}));m.name=n;g.add(m);}}
 // AMETRALLADORA: camisa de agua gorda, trípode, cinta y mangos. Pivote en el trípode; apunta a +z algo ladeada
 {const o=OBJ('ametN');o.cyl([0,.0,-.10],[0,.0,.72],.105,'metalV',.105,20);for(let i=0;i<6;i++)o.cyl([0,0,.0+i*.13],[0,0,.035+i*.13],.116,'metalO',.116,20);o.cyl([0,0,.72],[0,0,.90],.045,'metalO',.040,14);o.cyl([0,0,.88],[0,0,.98],.050,'metalO',.085,16);o.cyl([0,0,.978],[0,0,.984],.055,'hueco',.055,14);
  o.box([0,-.01,-.32],[.17,.24,.46],'metalV',[0,0,0],.03);o.box([0,.13,-.30],[.10,.05,.34],'metalO');for(const s of [-1,1]){o.cyl([s*.06,-.08,-.56],[s*.06,.09,-.60],.022,'caj95o',.022,8);}o.box([0,.0,-.555],[.17,.03,.03],'metalO');o.box([0,.17,.60],[.02,.09,.02],'metalO');
  o.box([-.24,-.10,-.30],[.26,.22,.26],'cafeC',[0,0,0],.02);for(let i=0;i<7;i++){o.cyl([-.10-.022*i,.05-.006*i*i*.4,-.36],[-.10-.022*i,.05-.006*i*i*.4,-.20],.013,'lat95',.013,7);}
  o.ell([0,-.14,-.08],[.07,.06,.07],'metalO');for(const [x,z] of [[-.34,.30],[.34,.30],[0,-.55]])o.cyl([0,-.14,-.08],[x,-.46,z],.026,'metalO',.022,8);const g=fn(o,'ametN',[-1.02,.94,.66]);g.rotation.y=.40;}
 // CAJA grande de granadas: cuerpo, tapa con bisagra detrás (rot:{tapaN:[ángulo,0,0]}, 0 = cerrada, -1.9 = abierta) y montón dentro
 const CB=[1.02,.22,.52],CW=1.36,CHh=.62,CD=.84;G.CAJA={c:P0(...CB),w:CW,h:CHh,d:CD,boca:P0(CB[0]-.02,CB[1]+CHh-.045,CB[2]+CD/2+.02)};
 {const o=OBJ('cajaN');const w=CW,h=CHh,d=CD;o.box([0,.03,0],[w,.06,d],'caj95o');
  // frente de tres tablas; la de arriba, con un bocado en el centro: por ahí cabe la anilla, no la granada
  o.box([0,.13,d/2],[w,.20,.045],'caj95');o.box([0,.325,d/2],[w,.17,.045],'caj95');const q=.09;for(const s of [-1,1])o.box([s*(w/4+q/2),.505,d/2],[w/2-q,.18,.045],'caj95',[0,0,0],.012);for(const s of [-1,1])o.rock([s*q,.44,d/2],[.035,.05,.03],'caj95o',[s,1,0]);
  for(const s of [-1,1]){o.box([s*w/2,.30,0],[.045,.60,d],'caj95');o.box([s*(w/2-.02),.30,d/2+.03],[.09,.60,.035],'caj95o');o.box([s*(w/2+.03),.36,0],[.03,.05,.34],'cuero95');for(const y of [.10,.52])o.box([s*(w/2-.02),y,d/2+.05],[.13,.05,.012],'herr',[0,0,0],.004);}
  o.box([0,.30,-d/2],[w,.60,.045],'caj95');o.box([0,.26,0],[w-.08,.02,d-.08],'caj95d');o.box([0,.45,-d/2+.05],[w-.1,.28,.02],'cajT');const g=fn(o,'cajaN',CB);cartel(g,'cajaN','MIS GRANADAS',.98,.22,[0,.225,d/2+.027],null,{bg:'#d99c62',v1:'#b87a44',v2:'#eab880',col:'#4a2418',k:.8});}
 {const o=OBJ('tapaN');const w=CW+.08,d=CD+.10;for(let i=0;i<3;i++)o.box([0,.03,d/6+i*d/3-.02],[w,.055,d/3-.012],'caj95',[0,0,0],.012);for(const s of [-1,1])o.box([s*w*.34,.068,d/2-.02],[.10,.03,d-.06],'caj95o');for(const s of [-1,1])o.cyl([s*w*.34-.07,.0,-.02],[s*w*.34+.07,.0,-.02],.026,'herr',.026,10);o.box([0,-.005,d/2-.03],[w-.14,.012,d-.12],'cajT');o.box([.42,.03,d-.015],[.10,.09,.03],'herr');fn(o,'tapaN',[CB[0],CB[1]+CHh+.0,CB[2]-CD/2]);}
 // el montón: unas 90 granadas con su anilla de oro
 {const o=OBJ('montonN');let n=0;const w=CW-.46,d=CD-.46;const pon=(x,y,z,e,k,lo)=>{granada(o,{lo,anilla:1,ra:[R(-.4,.4),R(-.6,.6),R(-1.2,-.5)],m:new THREE.Matrix4().compose(V(x,y,z),new THREE.Quaternion().setFromEuler(e),V(k,k,k))});n++;};
  for(let i=0;i<7;i++)for(let j=0;j<5;j++){if(j===4&&Math.abs(i-3)<1)continue;pon(-w/2+w*i/6+R(-.03,.03),.36+R(0,.03),-d/2+d*j/4+R(-.02,.02),E3(R(-1.2,1.2),R(0,6.28),R(-1.2,1.2)),1.0,1);}
  for(let i=0;i<6;i++)for(let j=0;j<4;j++){if(j===3&&(i===2||i===3))continue;const x=-w/2+w*(i+.35+.3*(j%2))/5.9,z=-d/2+d*(j+.2)/3.6;pon(x+R(-.02,.02),.475+.05*(1-Math.min(1,Math.hypot(x/w,z/d)*2)),z,E3(R(.2,1.1),R(-.9,.9),R(-.7,.7)),1.06,0);}G.NGRAN=n;fn(o,'montonN',CB);}
 // la del hilo, dentro de la caja y pegada al bocado: cuerpo rebozado (granB_c) y su anilla (granB_a) que asoma por la rendija
 {const o=OBJ('dentroG');granada(o,{lodo:1});const g=fn(o,'dentroG',[CB[0],CB[1]+.425,CB[2]+CD/2-.20]);g.rotation.set(1.25,0,0);g.scale.setScalar(1.3);const a=OBJ('dentroA');anilla(a,[0,0,0],[0,0,0],1.15);const q=fn(a,'dentroA',[CB[0],CB[1]+.475,CB[2]+CD/2+.028]);q.rotation.set(-.28,0,0);}
 // cráter de después (escondido bajo tierra: sale con offs {craterN:[0,60,0]})
 {const o=OBJ('craterN');for(let i=0;i<64;i++){const a=i/64*6.283,r=R(1.7,2.6);o.rock([Math.cos(a)*r,R(-.02,.18),Math.sin(a)*r*.8],[R(.16,.4),R(.12,.28),R(.16,.36)],pick(['barro','barroO','barroC','hollin']),[rnd()*3,rnd()*3,0]);}o.cyl([0,-.06,0],[0,.03,0],1.95,'hollin',1.7,30);for(let i=0;i<7;i++){const a=i*.95;o.box([Math.cos(a)*1.5,.18,Math.sin(a)*1.2],[.7,.09,.05],'caj95o',[R(-.6,.6),a,R(-.7,.7)]);}o.box([-1.2,.55,.3],[1.3,.02,.7],'chapa95',[.5,.4,.8]);o.cyl([1.5,0,.5],[1.9,.9,.4],.055,'palB',.05,10);o.fin(scene,P0(0,-60,0));}

 // ================= TERRAZA DE NOCHE (X1=200): caja de fuegos artificiales =================
 const X1=200;G.X1=X1;
 {const o=OBJ('terraza');o.box([X1,-.10,-1.2],[16,.2,8.6],'baldosa',[0,0,0],.01);
  // antepecho con barandilla
  o.box([X1,.30,-3.2],[16,.60,.26],'cal');o.box([X1,.63,-3.2],[16.1,.09,.38],'calO');for(let i=0;i<4;i++)o.box([X1-6+i*4,.52,-3.2],[.42,1.06,.42],'cal');
  // macetas, tumbona, cuerda con bombillas, chimenea y antena
  for(const [x,z,k] of [[-1.85,-2.6,1.1],[2.35,-2.65,1.25]]){o.cyl([X1+x,0,z],[X1+x,.36*k,z],.17*k,'mac',.23*k,16);o.cyl([X1+x,.34*k,z],[X1+x,.40*k,z],.25*k,'mac',.25*k,16);for(let i=0;i<8;i++){const a=i*.8;o.ell([X1+x+Math.cos(a)*.18*k,(.62+.13*(i%3))*k,z+Math.sin(a)*.16*k],[.17*k,.15*k,.16*k],i%2?'hojN':'hojN2',[0,0,0],9);}}
  o.box([X1-3.2,.42,-1.2],[1.0,.07,1.7],'silB',[0,.3,0]);o.box([X1-3.45,.80,-2.0],[1.0,.07,.95],'silB',[-1.0,.3,0]);for(const [a,b] of [[-3.7,-.6],[-2.8,-.5],[-3.7,-1.8],[-2.7,-1.7]])o.cyl([X1+a,0,b],[X1+a,.4,b],.035,'silA');
  o.box([X1+4.2,1.2,-2.2],[1.2,2.5,1.0],'cal');o.box([X1+4.2,2.5,-2.2],[1.4,.14,1.2],'calO');for(const s of [-.3,.3])o.cyl([X1+4.2+s,2.5,-2.2],[X1+4.2+s,3.0,-2.2],.15,'mac');
  for(const x of [-2.55,2.95])o.cyl([X1+x,0,-3.0],[X1+x,2.75,-3.0],.035,'calO');o.fin();
  const c=OBJ('terrazaB',0,{sh:0}),b=OBJ('terrazaL',2,{sh:0});let p=null;for(let i=0;i<=22;i++){const u=i/22,q=[X1-2.55+5.5*u,2.72-.55*4*u*(1-u),-3.0];if(p)c.cyl(p,q,.010,'red95',.010,4);if(i%2)b.ell([q[0],q[1]-.075,q[2]],[.055,.07,.055],'bomb',[0,0,0],10);p=q;}c.fin();b.fin();
  // tejados de la ciudad
  const h=OBJ('ciudad'),v=OBJ('ciudadL',0,{sh:0});const HS=[[-9,-11,3.4,2.6],[-5.4,-13,3.6,4.0],[-1.7,-12,3.2,2.2],[1.7,-14,3.8,4.6],[5.4,-12,3.4,2.8],[9,-13,3.8,3.8],[-12.5,-17,4,5.4],[-3.2,-20,4.4,5.8],[4.2,-21,4.6,6.6],[11.5,-20,4.6,5.6],[15,-14,4,3.4],[-16,-13,4,3.2]];HS.forEach(([x,z,w,t],i)=>{h.box([X1+x,t/2-4,z],[w,t+4,3],i%2?'casN':'casN2');if(i%3!==2)for(const s of [-1,1])h.box([X1+x+s*w*.27,t-1.55,z],[w*.62,.16,3.4],'tejN',[0,0,-s*.5]);else{h.cyl([X1+x,t-2,z],[X1+x,t-1.0,z],.6,'calO',.6,14);h.cono([X1+x,t-1.0,z],.72,.5,'tejN',14);}for(let a=0;a<3;a++)for(let e=0;e<3;e++)if(rnd()<.6)v.box([X1+x-w*.28+a*w*.28,t-2.9-e*1.1,z+1.52],[.5,.66,.05],'ventL');});h.fin();v.fin();
  // campanario pequeño para que el cielo no sea liso
  const k=OBJ('ciudadT');k.box([X1-7.6,3.2,-24],[2.2,9,2.2],'casN2');const g=new THREE.ConeGeometry(1.9,3,4);g.rotateY(.785);g.translate(X1-7.6,9.2,-24);k.put(g,'tejN');k.box([X1-7.6,6.2,-22.8],[.8,1.3,.1],'ventL');k.fin();}
 // la caja de fuegos (suelta) y la mesita con merienda
 {const o=OBJ('cajaF');const w=1.05,h=.42,d=.62;o.box([0,.03,0],[w,.06,d],'caj95o');for(const s of [-1,1]){o.box([0,.22,s*d/2],[w,.40,.04],'caj95');o.box([s*w/2,.22,0],[.04,.40,d],'caj95');for(const y of [.06,.38])o.box([s*(w/2-.03),y,d/2+.028],[.12,.05,.012],'herr',[0,0,0],.004);}o.box([0,.20,0],[w-.06,.02,d-.06],'caj95d');
  const L=[[-.38,-.12,'cohR',-.10],[-.2,-.16,'cohA',-.03],[.0,-.14,'cohY',.02],[.2,-.16,'cohV',.06],[.38,-.12,'cohR',.12]];for(const [x,z,c,r] of L){const S=o.mat(()=>0);o.cyl([0,0,0],[0,.36,0],.068,c,.068,14);o.cyl([0,.10,0],[0,.17,0],.070,'cohB',.070,14);o.cyl([0,.24,0],[0,.29,0],.070,'cohB',.070,14);o.cono([0,.36,0],.092,.17,c==='cohY'?'cohR':'cohY',14);o.mueve(S,new THREE.Matrix4().makeRotationZ(-r).setPosition(x,.30,z));}
  for(const [x,z,c,k] of [[-.36,.12,'cohY',1],[-.14,.10,'cohV',.85],[.10,.13,'cohR',1.05],[.33,.11,'cohA',.9]]){o.cyl([x,.2,z],[x,.2+.26*k,z],.075,c,.075,14);o.cyl([x,.2+.10*k,z],[x,.2+.17*k,z],.077,'cohB',.077,14);o.cyl([x,.2+.26*k,z],[x+.02,.2+.38*k,z],.010,'cohB',.008,5);}
  const g=o.fin(scene,[X1+.62,0,-.35]);cartel(g,'cajaF','FUEGOS|ARTIFICIALES',.80,.27,[0,.215,d/2+.024],null,{bg:'#e0a468',col:'#a82a22',k:.86});
  const m=OBJ('mesaF');m.cyl([0,0,0],[0,.5,0],.035,'silA');m.cyl([0,.5,0],[0,.55,0],.42,'silB',.42,24);m.cyl([0,0,0],[0,.03,0],.24,'silA',.2,18);m.cyl([-.12,.55,.05],[-.12,.80,.05],.055,'hojN',.055,12);m.cyl([-.12,.80,.05],[-.12,.94,.05],.05,'hojN',.018,12);m.ell([.13,.60,.04],[.13,.06,.10],'cohY');m.fin(scene,[X1-1.75,0,-1.35]);}
 return G;}
