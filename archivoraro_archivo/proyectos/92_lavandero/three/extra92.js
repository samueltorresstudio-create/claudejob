// extra92.js — TELAS que ondean y se tragan flechas, FLECHAS (nube, clavadas, montón) y EJÉRCITO de arqueros dibujados. Todo sale del estado (s.*), sin azar por fotograma.
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
export function extra({THREE,scene,MAT,GRAD,inkM,inkThin,tex,blot,grain,G,cam,rnd}){
 const V=(x,y,z)=>new THREE.Vector3(x,y,z),R=(i,s=0)=>{const x=Math.sin(i*127.1+s*311.7+11.7)*43758.5453;return x-Math.floor(x);};
 const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),ss=(a,b,x)=>{const t=cl((x-a)/(b-a));return t*t*(3-2*t);};
 // ================= CUERDA =================
 const POS=[-7.3,-2.45,2.45,7.3];const cY=x=>{for(let i=0;i<3;i++)if(x>=POS[i]&&x<=POS[i+1]){const u=(x-POS[i])/(POS[i+1]-POS[i]);return 2.26-.32*u*(1-u);}return x>150?2.10-.24*cl((x-199.4)/5)*(1-cl((x-199.4)/5)):2.26;};
 window.CUERDAY=cY;
 const tubo=(a,b,z)=>{const p=[];for(let i=0;i<=24;i++){const x=a+(b-a)*i/24;p.push(V(x,cY(x),z));}const g=new THREE.TubeGeometry(new THREE.CatmullRomCurve3(p),48,.013,7);const m=new THREE.Mesh(g,new THREE.MeshToonMaterial({color:0xe2c78e,gradientMap:GRAD}));m.name='cuerdaT';m.castShadow=true;scene.add(m);const k=new THREE.Mesh(g,inkThin);k.name='cuerdaT';scene.add(k);};
 for(let i=0;i<3;i++)tubo(POS[i],POS[i+1],-.72);{const n0=scene.children.length;tubo(200.0,202.5,-1.35);for(const o of [...new Set(scene.children.slice(n0).map(q=>q.geometry))].map(geometry=>({geometry}))){o.geometry.translate(-201.225,0,1.35);o.geometry.rotateY(-1.05);o.geometry.translate(201.40,0,0);}const n1=scene.children.length;tubo(198.85,203.3,-1.35);for(const o of [...new Set(scene.children.slice(n1).map(q=>q.geometry))].map(geometry=>({geometry})))o.geometry.translate(0,0,-1.40);}
 // colocación de las telas del patio: P1 girada (de cara al niño) y las demás en el tendedero del fondo
 const TR=k=>k==='P1'?{p:[201.225,-1.35],w:[201.40,0],r:-1.05}:/^P/.test(k)?{p:[0,-1.35],w:[0,-2.75],r:0}:null;
 // ================= TELAS =================
 const tela=(f,al)=>{const t=tex(320,400,(g,w,h)=>{g.clearRect(0,0,w,h);f(g,w,h);});t.wrapS=t.wrapT=THREE.ClampToEdgeWrapping;return t;};
 const base=(g,w,h,c)=>{g.fillStyle=c;g.fillRect(0,0,w,h);grain(g,w,h,20,['#cfc6b2','#ffffff'],true,.16);grain(g,w,h,16,['#cfc6b2','#ffffff'],false,.12);};
 const dob=(g,w,h)=>{g.strokeStyle='#a89c84';g.lineWidth=2.5;g.setLineDash([8,6]);g.strokeRect(9,9,w-18,h-18);g.setLineDash([]);};
 const parche=(g,x,y,c,r=0)=>{g.save();g.translate(x,y);g.rotate(r);g.fillStyle=c;g.fillRect(-28,-24,56,48);g.strokeStyle='#4a3a2a';g.lineWidth=3;g.setLineDash([7,5]);g.strokeRect(-24,-20,48,40);g.restore();};
 const calzon=(hoyos)=>(g,w,h)=>{const P=new Path2D('M26,20 L294,20 C300,120 312,240 318,372 L186,384 C182,300 172,236 160,214 C148,236 138,300 134,384 L2,372 C8,240 20,120 26,20Z');g.fillStyle='#f7f2e6';g.fill(P);g.save();g.clip(P);g.fillStyle='#c8372e';for(let y=0;y<7;y++)for(let x=0;x<6;x++){g.beginPath();g.arc(28+x*58+(y%2)*29,78+y*52,14,0,7);g.fill();}g.fillStyle='#c8372e';g.fillRect(0,14,w,30);g.strokeStyle='#8a1f1a';g.lineWidth=4;for(let i=0;i<20;i++){g.beginPath();g.moveTo(20+i*15,18);g.lineTo(20+i*15,42);g.stroke();}g.restore();g.strokeStyle='#2a1a14';g.lineWidth=7;g.stroke(P);if(hoyos){g.globalCompositeOperation='destination-out';for(const [x,y,r] of hoyos){g.beginPath();g.arc(x,y,r,0,7);g.fill();}g.globalCompositeOperation='source-over';g.strokeStyle='#3a2418';g.lineWidth=5;for(const [x,y,r] of hoyos){g.beginPath();g.arc(x,y,r+2,0,7);g.stroke();}}};
 const TX={
  A:tela((g,w,h)=>{base(g,w,h,'#f3eedf');g.fillStyle='#5f86ab';for(const y of [h-74,h-52])g.fillRect(0,y,w,12);dob(g,w,h);parche(g,80,150,'#c9a35a',.12);}),
  B:tela((g,w,h)=>{base(g,w,h,'#f6f1e4');dob(g,w,h);g.fillStyle='#b8473c';g.fillRect(0,h-60,w,16);parche(g,236,250,'#8fa7b8',-.1);}),
  C:tela((g,w,h)=>{base(g,w,h,'#efe6d0');for(let x=24;x<w;x+=58){g.fillStyle='#c98f7a';g.globalAlpha=.7;g.fillRect(x,0,12,h);}g.globalAlpha=1;dob(g,w,h);}),
  D:tela((g,w,h)=>{base(g,w,h,'#f4efe2');dob(g,w,h);g.fillStyle='#7c9a6a';for(const y of [40,58])g.fillRect(0,y,w,9);parche(g,150,280,'#b8674a',.2);}),
  E:tela((g,w,h)=>{base(g,w,h,'#e9e2d2');g.fillStyle='#6d8fb0';g.globalAlpha=.6;for(let y=30;y<h;y+=70)g.fillRect(0,y,w,16);g.globalAlpha=1;dob(g,w,h);}),
  calz:tela(calzon()),calzH:tela(calzon([[84,140,17],[206,110,14],[66,270,16],[250,240,18],[150,150,12],[232,330,14],[104,330,12]])),
  camis:tela((g,w,h)=>{const P=new Path2D('M96,14 C120,50 200,50 224,14 L316,70 L286,150 L246,128 L252,388 L68,388 L74,128 L34,150 L4,70Z');g.fillStyle='#dfd2b2';g.fill(P);g.save();g.clip(P);grain(g,w,h,16,['#c4b48e','#f2e8cc'],true,.4);g.restore();g.strokeStyle='#2a1a14';g.lineWidth=7;g.stroke(P);g.lineWidth=4;g.beginPath();g.moveTo(160,44);g.lineTo(160,150);g.stroke();}),
  P1:tela((g,w,h)=>{base(g,w,h,'#f7f4ec');g.fillStyle='#5b9bc4';for(let y=0;y<5;y++)for(let x=0;x<4;x++){g.globalAlpha=.75;g.beginPath();g.arc(44+x*78+(y%2)*36,50+y*78,17,0,7);g.fill();}g.globalAlpha=1;dob(g,w,h);}),
  P2:tela((g,w,h)=>{base(g,w,h,'#f6ecd4');for(let y=0;y<h;y+=46){g.fillStyle='#e0a04a';g.globalAlpha=.65;g.fillRect(0,y,w,18);}g.globalAlpha=1;dob(g,w,h);})};
 const DEF={A:[-2.36,1.12,1.58,'A'],B:[-1.16,1.16,1.60,'B'],C:[.06,1.14,1.60,'C'],D:[1.26,1.12,1.58,'D'],E:[-3.72,1.18,1.60,'E'],F:[-5.0,1.2,1.60,'B'],G:[-6.3,1.2,1.58,'C'],H:[2.56,1.12,1.60,'A'],calz:[3.84,.56,.60,'calz'],camis:[4.50,.84,1.02,'camis'],I:[5.44,.9,1.58,'E'],J:[6.4,.82,1.58,'B'],P1:[200.35,1.75,1.55,'P1'],P2:[199.05,.95,1.35,'P2'],P3:[200.25,.80,.95,'camis'],P4:[201.35,1.0,1.3,'A'],P5:[202.5,.6,.95,'P1']};
 const NU=26,NV=30,silC=document.createElement('canvas');silC.width=2048;silC.height=360;const silT=new THREE.CanvasTexture(silC);silT.colorSpace=THREE.NoColorSpace;const SU={value:silT};
 const TE={};for(const k in DEF){const g=new THREE.PlaneGeometry(1,1,NU,NV);const m=new THREE.ShaderMaterial({side:THREE.DoubleSide,uniforms:{map:{value:TX[DEF[k][3]]},L:{value:V(0,1,0)},sol:{value:new THREE.Color()},amb:{value:new THREE.Color()},luz:{value:.5},wet:{value:0},sil:SU,ks:{value:0},fu:{value:[...Array(8)].map(()=>new THREE.Vector4(0,0,.1,0))},bordo:{value:/calz|camis/.test(DEF[k][3])?0:1}},
   vertexShader:'varying vec2 vU;varying vec3 vN,vW;void main(){vU=uv;vN=normalize(mat3(modelMatrix)*normal);vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}',
   fragmentShader:`uniform sampler2D map,sil;uniform vec3 L,sol,amb;uniform float luz,wet,ks,bordo;uniform vec4 fu[8];varying vec2 vU;varying vec3 vN,vW;
   float n2(vec2 p){return sin(p.x*9.+sin(p.y*7.))*sin(p.y*11.+sin(p.x*5.));}
   void main(){vec4 t=texture2D(map,vU);if(t.a<.5)discard;vec3 V=normalize(cameraPosition-vW);vec3 n=normalize(vN);if(dot(n,V)<0.)n=-n;float d=dot(n,L);
    float k=d>.55?1.:d>.2?.78:d>-.05?.5:.28;vec3 c=t.rgb*(amb*.62+sol*k*.62);
    float at=smoothstep(.0,.35,-d);c+=t.rgb*sol*luz*at;
    float pl=dot(n,normalize(vec3(L.x,0.,L.z)+1e-4));c*=1.+.10*smoothstep(.2,.9,abs(n.x));
    float w=wet*(.75+.25*smoothstep(-.2,.5,n2(vU*vec2(1.3,1.7))));c*=mix(vec3(1.),vec3(.74,.83,.90),w);
    float s=texture2D(sil,vec2((vW.x+7.6)/15.2,vW.y/2.67)).r;c=mix(c,c*vec3(.34,.30,.34),s*ks);
    for(int i=0;i<8;i++){vec2 q=(vU-fu[i].xy)*vec2(1.,1.3);float r=length(q)/max(fu[i].z,.01);c+=vec3(1.,.48,.12)*fu[i].w*exp(-r*r*2.2);}
    if(bordo>.5){float b=min(min(vU.x,1.-vU.x)*1.2,min(vU.y,1.-vU.y)*1.6);c=mix(vec3(.16,.10,.08),c,smoothstep(.006,.013,b));}
    gl_FragColor=vec4(c,1.);
#include <colorspace_fragment>
}`});const me=new THREE.Mesh(g,m);me.name='tela_'+k;me.castShadow=true;me.frustumCulled=false;me.visible=false;me.customDepthMaterial=new THREE.MeshDepthMaterial({depthPacking:THREE.RGBADepthPacking,map:TX[DEF[k][3]],alphaTest:.5,side:THREE.DoubleSide});const q0=TR(k);if(q0){me.rotation.y=q0.r;const c=Math.cos(q0.r),n=Math.sin(q0.r);me.position.set(q0.w[0]-(q0.p[0]*c+q0.p[1]*n),0,q0.w[1]-(-q0.p[0]*n+q0.p[1]*c));}scene.add(me);TE[k]={me,g,m,uv0:null};}
 // punto de la tela (u 0..1 izda-dcha, v 0..1 arriba-abajo)
 function pt(k,it,S,u,v){const D=DEF[k],w=it.w||D[1],h=(it.h||D[2]),T=S.T,wet=it.wet||0,wi=(S.w??1)*(1-.42*wet)*(it.wi??1),x0=D[0]+(it.dx||0),zc=D[0]>100?-1.35:-.72,dr=it.drop??1;
  let x=x0+u*w,vv=v*dr,y,z=zc;const top=it.top;if(top){x=top[0]+(u-.5)*w*(top[3]??1);y=top[1]-.05*Math.sin(u*Math.PI)-vv*h;z=top[2];}else y=cY(x)-.02-vv*h;
  if(it.suelta!=null){const a=it.suelta;y-=a*(u>.5?1.1:.3)*(1-v*.5);z+=a*.2;}
  const ph=x*1.55-T*2.7,A=Math.pow(vv,1.25)*wi;
  z+=A*(.17*Math.sin(ph)+.09*Math.sin(x*3.1-T*4.3+vv*2.2)+.10*Math.sin(T*1.15+D[0]))+A*(it.emp||0);
  const pl=.026*Math.sin(u*19+D[0]*3+1.2*Math.sin(T*.9))*(.35+.65*vv)*(1+.4*wet);z+=pl;x+=.012*Math.sin(u*19+1.3+D[0]*3)*(.3+vv)+A*.03*Math.sin(ph+1.2);
  y+=.045*vv*Math.abs(Math.sin(ph*.5))*wi;let b=0;for(const H of it.hits||[]){const q=(T-H[2])/(H[5]||1);if(q<0||q>2.2)continue;const du=(u-H[0])*w,dv=(vv-H[1])*h,r=H[4]||.30,g=q<.07?q/.07:Math.exp(-(q-.07)*3.3)*Math.cos((q-.07)*7.5);b+=H[3]*g*Math.exp(-(du*du+dv*dv)/(r*r));}
  const cap=it.cap||.85;b=cap*Math.tanh(b/cap);z+=b*(S.sg??1)*(D[0]>100?-1:1);y+=Math.abs(b)*.22*vv;
  if(dr<1){const q=Math.max(0,v-.86)/.14;z+=.07*Math.sin(q*7);y+=.02*Math.cos(q*7);}
  if(it.lado){const zr=top?top[2]:zc;z=zr+(z-zr)*it.lado;}return [x,y,z];}
 const PINZ=new THREE.InstancedMesh(mergeGeometries([new THREE.BoxGeometry(.026,.12,.03).translate(-.012,0,.016),new THREE.BoxGeometry(.026,.12,.03).translate(-.012,0,-.016)]),new THREE.MeshToonMaterial({color:0xc98b4a,gradientMap:GRAD}),60);PINZ.name='pinzas';PINZ.frustumCulled=false;PINZ.castShadow=true;scene.add(PINZ);
 const PINK=new THREE.InstancedMesh(PINZ.geometry,inkM,60);PINK.name='pinzas';PINK.frustumCulled=false;scene.add(PINK);
 // ================= FLECHAS =================
 const NF=1500;const FG={};{const sh=new THREE.CylinderGeometry(.0125,.0125,.78,6),pn=new THREE.ConeGeometry(.034,.10,6);pn.translate(0,.43,0);const pl=[];for(let i=0;i<3;i++){const b=new THREE.BoxGeometry(.062,.17,.006);b.translate(.034,-.29,0);b.rotateY(i*2.094);pl.push(b);}
  const c=g=>{g=g.index?g.toNonIndexed():g;for(const k of Object.keys(g.attributes))if(k!=='position'&&k!=='normal')g.deleteAttribute(k);return g;};const todo=mergeGeometries([c(sh),c(pn),...pl.map(c)]);
  for(const [k,g,m] of [['s',sh,new THREE.MeshToonMaterial({color:0xb98a56,gradientMap:GRAD})],['p',pn,new THREE.MeshToonMaterial({color:0x8e979c,gradientMap:GRAD})],['f',mergeGeometries(pl.map(c)),new THREE.MeshToonMaterial({color:0xc23a30,gradientMap:GRAD})],['i',todo,inkM]]){const I=new THREE.InstancedMesh(g,m,NF);I.name='flechas_'+k;I.frustumCulled=false;I.castShadow=k!=='i';scene.add(I);FG[k]=I;}}
 const llamaT=tex(96,192,(g,w,h)=>{const L=(k,c)=>{g.fillStyle=c;g.beginPath();g.moveTo(w/2,h*(1-.96*k));g.bezierCurveTo(w*(.5+.55*k),h*.62,w*(.5+.46*k),h*.97,w/2,h*.98);g.bezierCurveTo(w*(.5-.46*k),h*.97,w*(.5-.55*k),h*.62,w/2,h*(1-.96*k));g.fill();};L(1,'rgba(226,84,20,.92)');L(.74,'rgba(250,150,36,.97)');L(.45,'rgba(255,238,170,1)');});
 const haloT=tex(128,128,(g,w,h)=>{const q=g.createRadialGradient(64,64,2,64,64,62);q.addColorStop(0,'rgba(255,170,70,.55)');q.addColorStop(.4,'rgba(255,120,30,.18)');q.addColorStop(1,'rgba(255,100,20,0)');g.fillStyle=q;g.fillRect(0,0,w,h);});
 const LL=[...Array(90)].map(()=>{const a=new THREE.Sprite(new THREE.SpriteMaterial({map:llamaT,transparent:true,depthWrite:false})),b=new THREE.Sprite(new THREE.SpriteMaterial({map:haloT,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending}));a.name=b.name='fx3_llama';a.center.set(.5,.1);scene.add(a,b);return [a,b];});
 const Y=V(0,1,0),_d=V(0,0,0),_p=V(0,0,0),_q=new THREE.Quaternion(),_m=new THREE.Matrix4(),_s=V(1,1,1);let nf=0,nl=0;
 const flecha=(p,d,k=1)=>{if(nf>=NF)return;_d.set(...d).normalize();_q.setFromUnitVectors(Y,_d);_p.set(...p);_s.setScalar(k);_m.compose(_p,_q,_s);for(const a in FG)FG[a].setMatrixAt(nf,_m);nf++;};
 const llama=(p,k,t,i)=>{if(nl>=LL.length||k<=.02)return;const [a,b]=LL[nl++];a.visible=b.visible=true;a.position.set(...p);const f=1+.16*Math.sin(t*31+i*2.1);a.scale.set(.24*k*f,.52*k*(2-f),1);a.material.rotation=.12*Math.sin(t*17+i);b.position.set(...p);b.scale.setScalar(1.15*k*f);};
 // nube: n flechas en parábola. {t0 implícito en u: reloj propio c (s), n, sd, D: vuelo, sal: reparto de salida, de:[x0,x1,z0,z1], a:[x0,x1,y0,y1,z], arco, fuego, k: tamaño, queda}
 function nube(o,T){for(let i=0;i<o.n;i++){const e=o.sal*R(i,o.sd+1),D=o.D*(.9+.2*R(i,o.sd+2)),u=(o.c-e)/D;if(u<=0)continue;const x0=o.de[0]+(o.de[1]-o.de[0])*R(i,o.sd+3),z0=o.de[2]+(o.de[3]-o.de[2])*R(i,o.sd+4),y0=(o.y0!=null?o.y0:G.HF(x0,z0)+1.7);const x1=o.a[0]+(o.a[1]-o.a[0])*R(i,o.sd+5),z1=o.zz?o.zz[0]+(o.zz[1]-o.zz[0])*R(i,o.sd+7):o.a[4];let y1=o.zz?G.HF(x1,z1)+.18:o.a[2]+(o.a[3]-o.a[2])*R(i,o.sd+6);
   if(u>=1&&!o.queda)continue;const w=Math.min(u,1),h=o.arco*(.85+.3*R(i,o.sd+8));const p=[x0+(x1-x0)*w,y0+(y1-y0)*w+4*h*w*(1-w),z0+(z1-z0)*w],d=[x1-x0,y1-y0+4*h*(1-2*w),z1-z0];if(u>=1){const q=.25*Math.exp(-(u-1)*D*9)*Math.sin((u-1)*D*60);d[0]+=q*4;}
   flecha(p,d,o.k||1);if(o.fuego&&u<1){const L=Math.hypot(...d);llama(p.map((v,j)=>v+d[j]/L*.42),.8*(o.kf||1),T,i);}}}
 // ================= EJÉRCITO =================
 const EJ=[];for(let f=0;f<14;f++)for(let c=0;c<37;c++){const x=(c-18)*1.5+(f%2)*.75+(R(f*40+c,1)-.5)*.5,z=-24.4-f*1.95+(R(f*40+c,2)-.5)*.6;if(Math.abs(x)<.9&&f<1)continue;EJ.push({x,z,y:G.HF(x,z),v:Math.floor(R(f*40+c,3)*3),d:R(f*40+c,4),s:.93+.14*R(f*40+c,5)});}
 window.EJN=EJ.length;const PO=['aim','carga','rie','vacio','corA','corB'],EM={};const pg=new THREE.PlaneGeometry(1.7,2.55);pg.translate(0,2.55/2-.12,0);
 for(let v=0;v<3;v++)for(const p of PO){const t=new THREE.Texture(window.TEXIM['ar'+v+'_'+p]);t.needsUpdate=true;t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;const m=new THREE.InstancedMesh(pg,new THREE.MeshBasicMaterial({map:t,alphaTest:.45,side:THREE.DoubleSide}),EJ.length);m.name='ejercito';m.frustumCulled=false;m.count=0;scene.add(m);EM[v+p]=m;}
 const somG=new THREE.CircleGeometry(.52,16);somG.rotateX(-Math.PI/2);const SOM=new THREE.InstancedMesh(somG,new THREE.MeshBasicMaterial({color:0x4a3c22,transparent:true,opacity:.34,depthWrite:false}),EJ.length);SOM.name='ejercito';SOM.frustumCulled=false;scene.add(SOM);
 // s.ej = {p: pose por defecto, q:[pose2, t0, reparto], T, hop, corre: t0|null, tinte}
 function ejercito(e){const n={};for(const k in EM)n[k]=0;let ns=0;if(e){const T=e.T;for(let i=0;i<EJ.length;i++){const a=EJ[i];let p=e.p,x=a.x,z=a.z,hop=0,inc=0;if(e.q&&T>e.q[1]+a.d*e.q[2])p=e.q[0];
    if(p==='rie')hop=.13*Math.abs(Math.sin(T*8.5+a.d*6.3));else if(p==='aim')hop=.012*Math.sin(T*3+a.d*6.3);else hop=.05*Math.abs(Math.sin(T*4.4+a.d*6.3));inc=(p==='rie'?.09:.035)*Math.sin(T*(p==='rie'?8.5:3.1)+a.d*9);
    if(e.corre!=null&&T>e.corre+a.d*.35){const q=T-e.corre-a.d*.35;z-=(3.6+2.6*a.s)*q;x+=(R(i,9)-.5)*2.4*q;p=Math.floor(T*7+a.d*2)%2?'corA':'corB';hop=.16*Math.abs(Math.sin(T*11+a.d*6));inc=.12*Math.sin(T*11+a.d*6);}
    const y=G.HF(x,z),ry=Math.atan2(cam.position.x-x,cam.position.z-z);_p.set(x,y+hop,z);_q.setFromEuler(new THREE.Euler(0,ry,inc,'YXZ'));const k=a.s;_s.set(k,k,k);_m.compose(_p,_q,_s);const K=a.v+p;EM[K].setMatrixAt(n[K]++,_m);
    _p.set(x,y+.04,z);_q.identity();_s.set(k,1,k*.6);_m.compose(_p,_q,_s);SOM.setMatrixAt(ns++,_m);}
   }for(const k in EM){EM[k].count=n[k];EM[k].visible=n[k]>0;EM[k].instanceMatrix.needsUpdate=true;EM[k].material.color.set(e&&e.tinte||'#ffffff');}SOM.count=ns;SOM.instanceMatrix.needsUpdate=true;}
 // ================= SOMBRAS EN LA TELA =================
 function siluetas(S,clav){const g=silC.getContext('2d'),W=2048,H=360,kx=W/15.2,ky=H/2.67;g.filter='none';g.fillStyle='#000';g.fillRect(0,0,W,H);if(!S.sil&&!S.somb){silT.needsUpdate=true;return;}
  const X=x=>(x+7.6)*kx,Yy=y=>H-y*ky;g.fillStyle='#fff';g.strokeStyle='#fff';g.lineCap='round';g.filter='blur(3.5px)';
  for(const [x,y,ti,a] of S.sil||[]){const c=X(x),h=.40;g.beginPath();g.arc(c,Yy(1.42+y),h*ky,0,7);g.fill();g.beginPath();g.roundRect(c-.27*kx,Yy(1.1+y),.54*kx,.95*ky,30);g.fill();
   if(ti===0){g.beginPath();g.ellipse(c,Yy(1.62+y),.52*kx,.09*ky,0,0,7);g.fill();g.beginPath();g.ellipse(c,Yy(1.72+y),.34*kx,.2*ky,0,Math.PI,0);g.fill();}else if(ti===1){g.beginPath();g.moveTo(c-.3*kx,Yy(1.7+y));g.quadraticCurveTo(c+.1*kx,Yy(2.3+y),c+.55*kx,Yy(1.95+y));g.lineTo(c+.3*kx,Yy(1.6+y));g.fill();}else{g.beginPath();g.ellipse(c,Yy(1.7+y),.36*kx,.26*ky,0,Math.PI,0);g.fill();}
   g.lineWidth=15;g.beginPath();g.moveTo(c+.2*kx,Yy(.98+y));g.quadraticCurveTo(c+(.5+.1*a)*kx,Yy(1.0+y),c+.55*kx,Yy(1.25+y+.5*a));g.stroke();g.beginPath();g.moveTo(c-.2*kx,Yy(.98+y));g.quadraticCurveTo(c-(.5+.1*a)*kx,Yy(1.0+y),c-.52*kx,Yy(1.15+y+.4*(1-a)));g.stroke();}
  g.filter='blur(1.6px)';if(S.somb)for(const c of clav){g.lineWidth=5;g.beginPath();g.moveTo(X(c[0]),Yy(c[1]));g.lineTo(X(c[0]+c[2]*.5),Yy(c[1]-.34));g.stroke();g.lineWidth=11;g.beginPath();g.moveTo(X(c[0]+c[2]*.36),Yy(c[1]-.26));g.lineTo(X(c[0]+c[2]*.5),Yy(c[1]-.36));g.stroke();}
  silT.needsUpdate=true;}
 const mz=MAT;
 return s=>{const S=s.tela||{T:s.t||0,items:{}},T=S.T;nf=0;nl=0;LL.forEach(l=>l[0].visible=l[1].visible=false);
  // telas
  let np=0;const sun=scene.children.find(o=>o.isDirectionalLight),hemi=scene.children.find(o=>o.isHemisphereLight);
  for(const k in TE){const it=(S.items||{})[k],o=TE[k];o.me.visible=!!it;if(!it)continue;const a=o.g.attributes.position.array;let j=0;for(let v=0;v<=NV;v++)for(let u=0;u<=NU;u++){const q=pt(k,it,S,u/NU,v/NV);a[j++]=q[0];a[j++]=q[1];a[j++]=q[2];}
   o.g.attributes.position.needsUpdate=true;o.g.computeVertexNormals();const U=o.m.uniforms;U.L.value.copy(window.__sd);U.sol.value.copy(sun.color).multiplyScalar(sun.intensity*.36);U.amb.value.copy(hemi.color).multiplyScalar(hemi.intensity*.62);U.luz.value=S.luz??.55;U.wet.value=it.wet||0;U.ks.value=DEF[k][0]>100?0:(S.ks??0);U.map.value=TX[it.tx||DEF[k][3]];
   U.fu.value.forEach((w,i)=>{const f=(it.fu||[])[i];f?w.set(f[0],1-f[1],f[2],f[3]):w.set(0,0,.1,0);});
   if(!it.top)for(const u of (it.pz||[.05,.5,.95])){const q=pt(k,it,S,u,0);_p.set(q[0],q[1]+.012,D0(k));_q.setFromEuler(new THREE.Euler(0,0,.12*Math.sin(u*40)));if(TR(k)){_p.applyAxisAngle(Y,o.me.rotation.y).add(o.me.position);_q.premultiply(o.me.quaternion);}_s.setScalar(1.25);_m.compose(_p,_q,_s);PINZ.setMatrixAt(np,_m);PINK.setMatrixAt(np,_m);np++;}}
  PINZ.count=PINK.count=np;PINZ.visible=PINK.visible=np>0;PINZ.instanceMatrix.needsUpdate=PINK.instanceMatrix.needsUpdate=true;
  // flechas clavadas en la tela: [tela,u,v,t0,caida(0|1),fuego]
  const SB=[];(s.clav||[]).forEach((c,i)=>{const it=(S.items||{})[c[0]];if(!it)return;const L=it.lado||1,q=T-c[3];const p=pt(c[0],it,S,c[1],c[2]);const jx=(R(i,21)-.5)*.5;
    if(q<0){const w=q/.16;if(q<-.16)return;const z=p[2]+w*(S.vf??3.4)*L;const P=[p[0]+jx*w*.8,p[1]-w*1.1,z-.2*L];flecha(P,[-jx*.4,-.32,L],1.12);if(c[5])llama([P[0],P[1]-.1,z+.2*L],.85,T,i);return;}
    let pit=.95*(1-Math.exp(-q*4.2))+.22*Math.exp(-q*3)*Math.sin(q*15);if(c[4]&&q>.32){const f=q-.32,yy=p[1]-.25-4.9*f*f;if(yy<-4)return;flecha([p[0]+jx*f*.6,yy,p[2]-(.30+f*.7)*L],[Math.sin(f*7+i)*.6,Math.cos(f*7+i),.3],1.12);return;}
    const d=[jx*.5,Math.sin(pit)*.95,Math.cos(pit)*L];const n=Math.hypot(...d);flecha(p.map((v,j)=>v-d[j]/n*.17),d,1.12);SB.push([p[0],p[1],-jx*.5]);if(c[5]&&q<.22)llama([p[0],p[1],p[2]+.16*L],.8*(1-q/.22),T,i);});
  siluetas(S,SB);
  for(const n of s.nube||[])nube(n,T);
  for(const f of s.fle||[]){flecha(f.p,f.d,f.k||1);if(f.f)llama(f.p.map((v,j)=>v+f.d[j]*.42),f.f,T,nf);}
  // montón de flechas recogidas: [x,z,n,k] → haces de pie metidos en el cesto o tumbados
  for(const [mx,my,mz2,n,ti] of s.monton||[])for(let i=0;i<n;i++){const a=R(i,31)*6.28,r=Math.sqrt(R(i,32));if(ti){flecha([mx+Math.cos(a)*r*.33,my+.36+.12*R(i,33),mz2+Math.sin(a)*r*.33],[Math.cos(a)*r*.34,-1,Math.sin(a)*r*.34],1.12);}else{const h=i/n;flecha([mx+(R(i,34)-.5)*.5*(1-h*.5),my+.03+h*.42,mz2+(R(i,35)-.5)*.5*(1-h*.6)],[1,.10*(R(i,36)-.5),(R(i,37)-.5)*.5],1.12);}}
  for(const k in FG){FG[k].count=nf;FG[k].visible=nf>0;FG[k].instanceMatrix.needsUpdate=true;}
  ejercito(s.ej);};
 function D0(k){return DEF[k][0]>100?-1.35:-.72;}
}
