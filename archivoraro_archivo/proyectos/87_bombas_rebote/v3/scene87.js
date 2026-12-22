// scene87.js — 87 «Bombas de rebote» v3, hecho DESDE CERO en three.js (nada de Blender: el usuario rechazó todo aquello).
// Mundos: 'fiordo' (avión, acorazado, red, hongo) y 'lago' (el «Verás»). Ejes: el avión vuela hacia +x; el barco está en x≈0 a lo largo de z; y arriba; metros.
// SHOT(s): s.p,s.l,s.fov cámara · s.w mundo · s.t tiempo · s.av avión · s.bo bomba · s.spl salpicaduras · s.ho hongo · s.sh barco · s.o3 objetos sueltos · s.flash
import * as THREE from 'three';
import {mergeVertices,mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
const W=1080,H=1920,V3=THREE.Vector3,PI=Math.PI;
const r=new THREE.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});r.setPixelRatio(1);r.setSize(W,H);r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFShadowMap;
r.toneMapping=THREE.NoToneMapping;r.outputColorSpace=THREE.LinearSRGBColorSpace;document.body.appendChild(r.domElement);
const scene=new THREE.Scene(),cam=new THREE.PerspectiveCamera(40,W/H,.08,2600);
const FI=new THREE.Group(),LA=new THREE.Group();scene.add(FI,LA);
const rnd=(()=>{let s=8787;return()=>(s=(s*16807)%2147483647)/2147483647;})();
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),ss=(a,b,x)=>{const t=cl((x-a)/(b-a));return t*t*(3-2*t);},mix=(a,b,k)=>a+(b-a)*k;
const h2=(x,y)=>{const s=Math.sin(x*127.1+y*311.7)*43758.5453;return s-Math.floor(s);};
const vn=(x,y)=>{const i=Math.floor(x),j=Math.floor(y),f=x-i,g=y-j,u=f*f*(3-2*f),v=g*g*(3-2*g);return mix(mix(h2(i,j),h2(i+1,j),u),mix(h2(i,j+1),h2(i+1,j+1),u),v);};
const fbm=(x,y,n=4)=>{let a=.5,s=0;for(let k=0;k<n;k++){s+=a*vn(x,y);x=x*2.03+7.1;y=y*2.03+3.7;a*=.5;}return s;};
// ---------- luz y materiales ----------
const hemi=new THREE.HemisphereLight(0xe4f4ff,0xc4dcd8,1.95);scene.add(hemi);
const SUND=new V3(-.5,.72,.52).normalize();const sun=new THREE.DirectionalLight(0xfff3da,2.35);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-16,right:16,top:16,bottom:-16,near:1,far:220});sun.shadow.bias=-.0006;sun.shadow.normalBias=.03;scene.add(sun,sun.target);
const GRAD=new THREE.DataTexture(new Uint8Array([120,120,120,255,196,196,196,255,255,255,255,255]),3,1,THREE.RGBAFormat);GRAD.minFilter=GRAD.magFilter=THREE.NearestFilter;GRAD.needsUpdate=true;
const toon=(o={})=>new THREE.MeshToonMaterial(Object.assign({gradientMap:GRAD},o));const VC=toon({vertexColors:true}),VC2=toon({vertexColors:true,side:THREE.DoubleSide});
const inkM=new THREE.ShaderMaterial({side:THREE.BackSide,uniforms:{k:{value:.0026},col:{value:new THREE.Color('#10182c')}},
 vertexShader:`uniform float k;
#include <common>
void main(){vec4 p=vec4(position,1.);vec3 nn=normal;
#ifdef USE_INSTANCING
 p=instanceMatrix*p;nn=mat3(instanceMatrix)*nn;
#endif
 vec4 mv=modelViewMatrix*p;vec3 n=normalize(normalMatrix*nn);mv.xyz+=n*min(-mv.z,60.)*k;gl_Position=projectionMatrix*mv;}`,fragmentShader:'uniform vec3 col;void main(){gl_FragColor=vec4(col,1.);}'});
const ink2=inkM.clone();ink2.uniforms={k:{value:.0012},col:inkM.uniforms.col};
function inkOf(geo,m=inkM){let g=geo.clone();for(const a of Object.keys(g.attributes))if(a!=='position')g.deleteAttribute(a);g=mergeVertices(g,1e-3);g.computeVertexNormals();const h=new THREE.Mesh(g,m);h.isInk=true;h.raycast=()=>{};return h;}
const _m=new THREE.Matrix4(),_q=new THREE.Quaternion(),_e=new THREE.Euler(),_Y=new V3(0,1,0);
// Lote: junta piezas de colores en una sola malla con contorno de tinta
class Lote{constructor(){this.g=[];}
 add(geo,col,p=[0,0,0],rot=[0,0,0],s=1){geo=geo.index?geo.toNonIndexed():geo.clone();for(const a of Object.keys(geo.attributes))if(a!=='position'&&a!=='normal')geo.deleteAttribute(a);
  const q=rot.length===4?new THREE.Quaternion(...rot):_q.setFromEuler(_e.set(...rot)).clone();geo.applyMatrix4(_m.compose(new V3(...p),q,typeof s==='number'?new V3(s,s,s):new V3(...s)));
  const n=geo.attributes.position.count,c=new Float32Array(n*3),k=new THREE.Color(col);for(let i=0;i<n;i++){c[i*3]=k.r;c[i*3+1]=k.g;c[i*3+2]=k.b;}geo.setAttribute('color',new THREE.BufferAttribute(c,3));this.g.push(geo);return this;}
 // barra de a hasta b
 bar(a,b,rd,col,seg=8,rd2=rd){const A=new V3(...a),B=new V3(...b),d=B.clone().sub(A),L=d.length();const q=new THREE.Quaternion().setFromUnitVectors(_Y,d.normalize());return this.add(new THREE.CylinderGeometry(rd2,rd,L,seg),col,A.add(B).multiplyScalar(.5).toArray(),q.toArray());}
 box(w,h,d,col,p,rot){return this.add(new THREE.BoxGeometry(w,h,d),col,p,rot);}
 cyl(r0,r1,h,col,p,rot,seg=20){return this.add(new THREE.CylinderGeometry(r1,r0,h,seg),col,p,rot);}
 sph(rr,col,p,s=1,seg=18){return this.add(new THREE.SphereGeometry(rr,seg,Math.ceil(seg*.7)),col,p,[0,0,0],s);}
 tor(R,rr,col,p,rot,seg=24,arc=2*PI){return this.add(new THREE.TorusGeometry(R,rr,8,seg,arc),col,p,rot);}
 lathe(pts,col,p,rot,seg=24){return this.add(new THREE.LatheGeometry(pts.map(a=>new THREE.Vector2(...a)),seg),col,p,rot);}
 done(parent,{ink=inkM,mat=VC,cast=true,name=''}={}){const g=mergeGeometries(this.g);const m=new THREE.Mesh(g,mat);m.castShadow=cast;m.receiveShadow=true;m.name=name;if(ink)m.add(inkOf(g,ink));parent.add(m);return m;}}
function tex(w,h,draw){const c=document.createElement('canvas');c.width=w;c.height=h;draw(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=8;return t;}
// ---------- cielo con nubes de dibujo ----------
const sky=new THREE.Mesh(new THREE.SphereGeometry(2200,40,20),new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,depthTest:false,vertexShader:'varying vec3 d;void main(){d=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:`varying vec3 d;void main(){float y=max(d.y,0.);vec3 c=mix(vec3(.50,.86,1.),vec3(.10,.50,.95),smoothstep(0.,.32,y));c=mix(c,vec3(.02,.22,.78),smoothstep(.25,.9,y));gl_FragColor=vec4(c,1.);}`}));sky.renderOrder=-10;scene.add(sky);
function cloudTex(){return tex(1024,512,(g,w,h)=>{const P=[];const n=11;for(let i=0;i<n;i++){const u=i/(n-1),x=130+u*760+rnd()*30,R=(60+rnd()*50)*(1.25-Math.abs(u-.5)*1.3);P.push([x,350-R*.5,R]);if(rnd()<.75)P.push([x+20,350-R*1.25,R*.72]);if(Math.abs(u-.5)<.25)P.push([x,350-R*1.9,R*.6]);}
 const all=(dx,dy,c,k=1)=>{g.fillStyle=c;P.forEach(([x,y,R])=>{g.beginPath();g.arc(x+dx,y+dy,R*k,0,7);g.fill();});};
 all(0,0,'#9fc6f2');g.save();g.beginPath();P.forEach(([x,y,R])=>{g.moveTo(x+R,y);g.arc(x,y,R,0,7);});g.clip();all(-6,-20,'#d6ebff',.97);all(-12,-36,'#ffffff',.93);g.restore();g.clearRect(0,392,w,h);});}
const CT=[cloudTex(),cloudTex(),cloudTex(),cloudTex()],CLOUDS=[];
for(let i=0;i<26;i++){const s=new THREE.Sprite(new THREE.SpriteMaterial({map:CT[i%4],transparent:true,depthWrite:false,depthTest:true}));const a=i/26*2*PI+rnd()*.2,R=1500+rnd()*300,k=420+rnd()*420;s.position.set(Math.cos(a)*R,240+rnd()*480+(i%3)*70,Math.sin(a)*R);s.scale.set(k,k*.5,1);s.renderOrder=-5;scene.add(s);CLOUDS.push([s,s.position.clone()]);}
// ---------- agua ----------
const NF=14;const WU={t:{value:0},cp:{value:new V3()},foam:{value:[...Array(NF)].map(()=>new THREE.Vector4(0,0,0,0))},wake:{value:new THREE.Vector4(0,0,0,0)},wake2:{value:new THREE.Vector4(0,0,0,0)},dome:{value:0},lago:{value:0},ship:{value:1},sd:{value:SUND},sg:{value:1}};
const wave=(x,z,t)=>.10*Math.sin(x*.42+t*1.5)+.08*Math.sin(z*.55-t*1.2+x*.2)+.04*Math.sin((x+z)*1.3+t*2.1);window.WAVE=wave;
const GN=`float h2(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
vec2 h22(vec2 p){p=vec2(dot(p,vec2(127.1,311.7)),dot(p,vec2(269.5,183.3)));return fract(sin(p)*43758.5453);}
float vor(vec2 x,float t){vec2 n=floor(x),f=fract(x);float a=8.,b=8.;for(int j=-1;j<=1;j++)for(int i=-1;i<=1;i++){vec2 g=vec2(i,j),o=h22(n+g);o=.5+.42*sin(t+6.283*o);float d=length(g+o-f);if(d<a){b=a;a=d;}else if(d<b)b=d;}return b-a;}`;
const waterG=(()=>{const NA=120,NR=100,p=[],id=[];for(let j=0;j<=NR;j++){const u=j/NR,R=.05+1900*Math.pow(u,4.2)+u*22;for(let i=0;i<NA;i++){const a=i/NA*2*PI;p.push(Math.cos(a)*R,0,Math.sin(a)*R);}}
 for(let j=0;j<NR;j++)for(let i=0;i<NA;i++){const a=j*NA+i,b=j*NA+(i+1)%NA,c=a+NA,d=b+NA;id.push(a,b,c,b,d,c);}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setIndex(id);return g;})();
const water=new THREE.Mesh(waterG,new THREE.ShaderMaterial({side:THREE.DoubleSide,uniforms:WU,vertexShader:`uniform float t;uniform vec3 cp;varying vec3 wp;void main(){vec3 p=position+vec3(cp.x,0.,cp.z);float k=1.-smoothstep(60.,160.,length(position.xz));
 p.y+=k*(.10*sin(p.x*.42+t*1.5)+.08*sin(p.z*.55-t*1.2+p.x*.2)+.04*sin((p.x+p.z)*1.3+t*2.1));wp=p;gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`,
 fragmentShader:GN+`uniform float t,dome,lago,ship,sg;uniform vec3 cp,sd;uniform vec4 foam[${NF}],wake,wake2;varying vec3 wp;
 void main(){vec3 vd=cameraPosition-wp;float d=length(vd);if(d<dome)discard;vec3 V=vd/d;vec2 p=wp.xz;
  if(!gl_FrontFacing==(cameraPosition.y>wp.y)&&false)discard;
  float fr=pow(1.-clamp(abs(V.y),0.,1.),4.);
  vec3 c=mix(vec3(.0,.60,.72),vec3(.0,.24,.72),smoothstep(3.,150.,d));c=mix(c,mix(vec3(.02,.70,.72),vec3(.0,.42,.78),smoothstep(4.,70.,d)),lago);
  float big=vn(p*.09+t*.05);c*=.90+.22*smoothstep(.42,.58,big);
  vec2 w=p+vec2(sin(p.y*.7+t*.8),cos(p.x*.6-t*.7))*.35;
  float a1=vor(w*.55,t*.9),nf=1.-smoothstep(25.,95.,d);float lw=.05+.0025*d;
  c=mix(c,vec3(.35,.92,.98),(1.-smoothstep(lw,lw+.10,a1))*.55*nf);
  float a2=vor(w*1.25+9.,t*1.2);c=mix(c,vec3(.78,1.,1.),(1.-smoothstep(.03,.09,a2))*.5*smoothstep(.45,.62,vn(p*.22-t*.12))*(1.-smoothstep(12.,45.,d)));
  c=mix(c,vec3(.42,.80,1.),fr*.55);
  vec3 R=reflect(-V,normalize(vec3(.05*sin(p.x*2.+t*2.),1.,.05*sin(p.y*2.3-t))));float sp=max(dot(R,sd),0.);c+=vec3(1.,.95,.8)*step(.62,vn(p*vec2(1.6,3.2)+t*1.3))*smoothstep(.93,.985,sp)*.9;
  float f=0.,ed=vn(p*1.7+t*.4)*.6+vn(p*4.3-t*.5)*.4;
  for(int i=0;i<${NF};i++){vec4 q=foam[i];if(q.w<=0.)continue;float dd=distance(p,q.xy);float rg=q.z;float ring=1.-smoothstep(.10*rg+.12,.22*rg+.35,abs(dd-rg)+(ed-.5)*.5);float ins=(1.-smoothstep(rg*.7,rg,dd))*smoothstep(.52,.6,ed);f=max(f,max(ring,ins)*q.w);
   float r2=rg*.55;f=max(f,(1.-smoothstep(.05*rg+.03,.08*rg+.1,abs(dd-r2)+(ed-.5)*.2))*q.w*.8);}
  if(wake.w>0.){float s=wake.x-p.x;for(int k=0;k<2;k++){float zc=k==0?wake.y:wake.z;float wd=.7+s*.045;float m=step(0.,s)*(1.-smoothstep(20.,90.,s));float q=abs(p.y-zc);f=max(f,m*wake.w*smoothstep(.0,.12,(1.-smoothstep(wd*.4,wd,q))-ed*(.55+s*.012)));}}
  if(ship>0.){float hb=9.4*(1.-pow(min(abs(p.y/56.),1.),3.5));float dd=abs(p.x)-hb;f=max(f,(1.-smoothstep(.2,.9,abs(dd-.3)+(ed-.4)*1.2))*step(abs(p.y),56.));}
  if(sg<.5){f=0.;}
  c=mix(c,vec3(.96,1.,1.),smoothstep(.35,.55,f));
  if(cameraPosition.y<wp.y){float ca=vor(w*.8,t*1.4);c=mix(vec3(.10,.72,.85),vec3(.75,1.,1.),1.-smoothstep(.05,.25,ca));}
  gl_FragColor=vec4(c,1.);}`}));water.frustumCulled=false;water.name='agua';scene.add(water);
// ---------- terreno ----------
function terreno(parent,x0,x1,z0,z1,nx,nz,hf,cf){const p=[],P=(i,j)=>{const x=mix(x0,x1,i/nx),z=mix(z0,z1,j/nz);const jx=i>0&&i<nx?(h2(i,j)-.5)*.7*(x1-x0)/nx:0,jz=j>0&&j<nz?(h2(j,i+9)-.5)*.7*(z1-z0)/nz:0;return[x+jx,hf(x+jx,z+jz),z+jz];};
 const Q=[];for(let j=0;j<=nz;j++)for(let i=0;i<=nx;i++)Q.push(P(i,j));const col=[],K=new THREE.Color();
 for(let j=0;j<nz;j++)for(let i=0;i<nx;i++){const a=Q[j*(nx+1)+i],b=Q[j*(nx+1)+i+1],c=Q[(j+1)*(nx+1)+i],d=Q[(j+1)*(nx+1)+i+1];for(const T of [[a,c,b],[b,c,d]]){if(Math.max(T[0][1],T[1][1],T[2][1])<-3)continue;
  const m=[0,1,2].map(k=>(T[0][k]+T[1][k]+T[2][k])/3);const u=new V3(T[1][0]-T[0][0],T[1][1]-T[0][1],T[1][2]-T[0][2]),v=new V3(T[2][0]-T[0][0],T[2][1]-T[0][1],T[2][2]-T[0][2]);const ny=u.cross(v).normalize().y;K.set(cf(m[0],m[1],m[2],Math.abs(ny)));
  for(const t of T){p.push(...t);col.push(K.r,K.g,K.b);}}}
 const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setAttribute('color',new THREE.Float32BufferAttribute(col,3));g.computeVertexNormals();const m=new THREE.Mesh(g,VC2);m.receiveShadow=true;m.name='terreno';parent.add(m);return m;}
const VERDE=['#5fd03a','#48bd34','#7bdc48','#36a63a'],ROCA=['#8f9ec2','#7c8ab2','#a4b2d2'];
function colT(x,y,z,ny,nieve){const n=vn(x*.05,z*.05),k=h2(Math.round(x*3),Math.round(z*3));if(y<1.0)return k<.5?'#f2dca0':'#e6cb8a';if(y>nieve+30*(n-.5)&&ny>.42)return k<.6?'#ffffff':'#e2f0ff';if(ny<.60||y>nieve-26+30*(n-.5))return ROCA[Math.floor(k*3)];return VERDE[Math.floor((n*.6+k*.4)*4)%4];}
// pinos de pisos (instanciados)
const pinoG=(()=>{const L=new Lote();L.cyl(.16,.12,1.2,'#8a5230',[0,.5,0],[0,0,0],6);const C=['#0f7a44','#159050','#1fa85a','#34bf68'];for(let k=0;k<4;k++){const R=1.35-.28*k,y=1.35+.85*k;const g=new THREE.ConeGeometry(R,1.45,9,1);const a=g.attributes.position;for(let i=0;i<a.count;i++)if(a.getY(i)<0){const an=Math.atan2(a.getZ(i),a.getX(i));const j=1+.13*Math.cos(an*4.5);a.setX(i,a.getX(i)*j);a.setZ(i,a.getZ(i)*j);a.setY(i,a.getY(i)-.12*Math.cos(an*4.5));}g.computeVertexNormals();L.add(g,C[k],[0,y,0],[0,k*.5,0]);}return mergeGeometries(L.g);})();
function bosque(parent,pts,ink){const m=new THREE.InstancedMesh(pinoG,VC,pts.length);const k=new THREE.Color();pts.forEach(([x,y,z,s],i)=>{m.setMatrixAt(i,_m.compose(new V3(x,y-.2*s,z),_q.setFromEuler(_e.set((h2(i,1)-.5)*.08,h2(i,2)*6,(h2(i,3)-.5)*.08)),new V3(s,s*(1+.35*h2(i,4)),s)));k.setHSL(.36,.0,.78+.22*h2(i,5));m.setColorAt(i,k);});m.castShadow=ink;m.frustumCulled=false;parent.add(m);
 if(ink){const g=inkOf(pinoG).geometry;const n=new THREE.InstancedMesh(g,ink2,pts.length);n.instanceMatrix=m.instanceMatrix;n.frustumCulled=false;parent.add(n);}return m;}
function casa(L,x,y,z,ry,s,c='#e8402f'){const q=new THREE.Quaternion().setFromAxisAngle(_Y,ry),P=(a,b,d)=>new V3(a*s,b*s,d*s).applyQuaternion(q).add(new V3(x,y,z)).toArray(),R=q.toArray();
 L.add(new THREE.BoxGeometry(4,3,5),c,P(0,1.5,0),R,s);const tr=new THREE.CylinderGeometry(.01,2.75,1.9,4,1);tr.rotateY(PI/4);tr.scale(1.25,1,1.5);L.add(tr,'#3c4a6e',P(0,3.9,0),R,s);
 for(const sx of [-1,1])for(const dz of [-1.3,1.3]){L.add(new THREE.BoxGeometry(.1,1.1,1.0),'#ffffff',P(sx*2.02,1.7,dz),R,s);L.add(new THREE.BoxGeometry(.12,.8,.7),'#ffd75a',P(sx*2.05,1.7,dz),R,s);}L.add(new THREE.BoxGeometry(1,1.9,.12),'#ffffff',P(0,.95,2.55),R,s);L.add(new THREE.BoxGeometry(.6,1.6,.6),'#c8d0dc',P(1,4.3,-1),R,s);}
// --- fiordo ---
const ZC=10;const dF=(x,z)=>{const a=Math.abs(z-ZC-14*Math.sin(x*.009))-(66+22*(fbm(x*.012+3,z>ZC?1.5:7.5,3)-.5)*2);const b=x-(82+20*(vn(z*.03,4.2)-.5)*2);const c=-x-900;return Math.max(a,b,c);};
const hF=(x,z)=>{const d=dF(x,z);if(d<0)return Math.max(-6,d*.5);const n=fbm(x*.011+5,z*.011+1,5),rd=1-Math.abs(2*fbm(x*.008+11,z*.008+4,4)-1);return .6*Math.min(d,3)+ss(2,190,d)*(110+240*rd*rd)*(.55+.9*n)+ss(3,30,d)*10*n;};
terreno(FI,-960,420,-330,350,150,84,hF,(x,y,z,n)=>colT(x,y,z,n,118));
{const P=[];let k=0;while(P.length<1500&&k++<30000){const x=-900+rnd()*1200,z=-190+rnd()*400;const d=dF(x,z);if(d<4||d>110)continue;const y=hF(x,z);if(y<1.5||y>95||h2(k,8)<d/150)continue;P.push([x,y,z,3.0+rnd()*2.6]);}bosque(FI,P,false);
 const L=new Lote();let n=0;k=0;while(n<34&&k++<5000){const pu=n<16,x=pu?70+rnd()*60:-820+rnd()*840,z=pu?-46+rnd()*110:(rnd()<.5?-1:1)*(70+rnd()*34)+ZC;const d=dF(x,z);if(d<4||d>20)continue;casa(L,x,hF(x,z)-.5,z,rnd()*6,1.5+rnd()*.5,['#e8402f','#ffb52e','#f4f4ee','#e8402f','#3f7fe0'][n%5]);n++;}
 // faro a rayas en un islote
 const fx=-58,fz=-38;L.lathe([[9,-2],[7.5,1.2],[4.5,2.2],[0,2.4]],'#8f9ec2',[fx,0,fz],[0,0,0],9);for(let i=0;i<5;i++)L.cyl(2.3-.22*i,2.1-.22*i,3,i%2?'#ffffff':'#e8352c',[fx,3.8+3*i,fz]);L.cyl(1.9,1.9,.4,'#2a3558',[fx,17.6,fz]).cyl(1,1,1.8,'#ffe26a',[fx,18.6,fz]).cyl(1.4,.05,1.3,'#e8352c',[fx,20.1,fz]);
 L.done(FI,{ink:ink2,cast:false,name:'casas'});}
// ---------- AVIÓN (dibujo rechoncho, cabina abierta) ----------  nariz +x, origen en el centro del fuselaje a la altura de la cabina
const AV=new THREE.Group();AV.name='avion';FI.add(AV);const RIM=.62;
const fr=x=>{const u=x>0?x/4.3:-x/6.2;return x>0?1.22*Math.pow(Math.max(0,1-Math.pow(u,2.6)),.55):1.22*(1-.80*Math.pow(u,1.35));},fy=x=>x<0?.42*Math.pow(-x/6.2,1.6):-.05*Math.pow(x/4.3,2);
const CX0=-.95,CX1=1.35;
const camoT=tex(2048,1024,(g,w,h)=>{g.fillStyle='#4fae36';g.fillRect(0,0,w,h);const id=g.getImageData(0,0,w,h),d=id.data;const A=[79,178,52],B=[226,176,92],C=[88,196,246];for(let y=0;y<h;y++)for(let x=0;x<w;x++){const v=y/h,n=fbm(x*.0085,y*.0085+3,3);let c=n>.50?B:A;if(Math.abs(n-.5)<.006)c=[52,110,40];const belly=Math.abs(v-.5)<.17+.012*Math.sin(x*.03);if(belly)c=C;const i=(y*w+x)*4;d[i]=c[0];d[i+1]=c[1];d[i+2]=c[2];}g.putImageData(id,0,0);
 g.strokeStyle='rgba(16,40,30,.38)';g.lineWidth=3;for(let x=90;x<w;x+=170){g.beginPath();g.moveTo(x,0);g.lineTo(x,h);g.stroke();g.fillStyle='rgba(16,40,30,.4)';for(let y=8;y<h;y+=26){g.beginPath();g.arc(x+9,y,2.6,0,7);g.fill();}}for(const v of [.14,.3,.7,.86]){g.beginPath();g.moveTo(0,h*v);g.lineTo(w,h*v);g.stroke();}
 const X=x=>(x+6.2)/10.5*w;for(const s of [1,-1]){const Y=v=>h*(s>0?v:1-v);const up=[[1.75,.300],[2.3,.318],[2.9,.312],[3.4,.300],[3.8,.285],[4.12,.262]],lo=[[4.12,.40],[3.8,.415],[3.3,.420],[2.7,.408],[2.2,.375],[1.75,.300]];
  const path=()=>{g.beginPath();up.concat(lo).forEach(([x,v],i)=>i?g.lineTo(X(x),Y(v)):g.moveTo(X(x),Y(v)));g.closePath();};path();g.fillStyle='#e8242c';g.fill();
  g.fillStyle='#ffffff';g.strokeStyle='#10182c';g.lineWidth=5;const at=(P,x)=>{for(let i=0;i<P.length-1;i++){const a=P[i],b=P[i+1];if((x-a[0])*(x-b[0])<=0)return mix(a[1],b[1],(x-a[0])/(b[0]-a[0]||1));}return P[0][1];};
  for(let k=0;k<8;k++){const x=1.98+.27*k;for(const [P,d] of [[up,1],[lo,-1]]){const xx=x+(d<0?.13:0);if(xx+.24>4.12)continue;g.beginPath();g.moveTo(X(xx),Y(at(P,xx)));g.lineTo(X(xx+.12),Y(at(P,xx+.12)+d*.046));g.lineTo(X(xx+.24),Y(at(P,xx+.24)));g.closePath();g.fill();g.stroke();}}
  path();g.lineWidth=14;g.stroke();g.save();g.translate(X(3.0),Y(.205));g.scale(1,1.15);g.fillStyle='#ffffff';g.lineWidth=12;g.beginPath();g.ellipse(0,0,52,40,0,0,7);g.fill();g.stroke();g.fillStyle='#10182c';g.beginPath();g.arc(16,s*6,18,0,7);g.fill();g.lineWidth=20;g.beginPath();g.moveTo(-64,s*-50);g.lineTo(62,s*-18);g.stroke();g.restore();}});
function skin(xs,rad,cy,sq=1,arcSkip){const N=40,p=[],uv=[],id=[];const nx=xs.length;xs.forEach((x,i)=>{for(let k=0;k<=N;k++){const a=k/N*2*PI,R=rad(x);p.push(x,cy(x)+Math.cos(a)*R*sq,Math.sin(a)*R);uv.push((x+6.2)/10.5,k/N);}});
 for(let i=0;i<nx-1;i++)for(let k=0;k<N;k++){const xm=(xs[i]+xs[i+1])/2,am=(k+.5)/N*2*PI;if(arcSkip&&arcSkip(xm,am))continue;const a=i*(N+1)+k,b=a+1,c=a+N+1,d=c+1;id.push(a,b,c,b,d,c);}
 const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));g.setIndex(id);g.computeVertexNormals();return g;}
{const xs=[];for(let i=0;i<=60;i++)xs.push(-6.2+10.48*i/60);xs.push(4.3);const CA=Math.acos(RIM/1.22);
 const g=skin(xs,fr,fy,1,(x,a)=>x>CX0&&x<CX1&&(a<CA||a>2*PI-CA));const m=new THREE.Mesh(g,toon({map:camoT,side:THREE.DoubleSide}));m.castShadow=m.receiveShadow=true;m.add(inkOf(g));AV.add(m);
 // alas, góndolas, cola
 const wing=(sp,c0,c1,th,x0,sweep,vert)=>{const s=new THREE.Shape();s.moveTo(x0+c0*.42,0);s.lineTo(x0+c1*.42-sweep,sp-.5);s.quadraticCurveTo(x0+c1*.3-sweep,sp,x0-sweep,sp);s.quadraticCurveTo(x0-c1*.55-sweep,sp,x0-c1*.58-sweep,sp-.6);s.lineTo(x0-c0*.58,0);const g=new THREE.ExtrudeGeometry(s,{depth:th,bevelEnabled:true,bevelThickness:th*.45,bevelSize:.09,bevelSegments:3,curveSegments:10});g.translate(0,0,-th/2);if(!vert)g.rotateX(PI/2);const u=[],p=g.attributes.position;for(let i=0;i<p.count;i++)u.push(p.getX(i)*.12+.3,vert?.05+p.getY(i)*.03:(g.attributes.normal.getY(i)<-.2?.5:.02+Math.abs(p.getZ(i))*.028));g.setAttribute('uv',new THREE.Float32BufferAttribute(u,2));return g;};
 const add=(g,sx,p)=>{if(sx<0)g.scale(1,1,-1);if(sx<0){const id=g.index;if(id){const a=id.array;for(let i=0;i<a.length;i+=3){const t=a[i];a[i]=a[i+1];a[i+1]=t;}}else{for(const n of ['position','normal','uv']){const a=g.attributes[n],s=a.itemSize;for(let i=0;i<a.count;i+=3)for(let q=0;q<s;q++){const t=a.array[i*s+q];a.array[i*s+q]=a.array[(i+1)*s+q];a.array[(i+1)*s+q]=t;}}}}const m=new THREE.Mesh(g,toon({map:camoT}));m.position.set(...p);m.castShadow=m.receiveShadow=true;m.add(inkOf(g));AV.add(m);};
 for(const s of [1,-1]){add(wing(8,2.9,1.5,.26,.5,.25),s,[0,-.34,0]);add(wing(2.9,1.6,.9,.14,-5.3,.25),s,[0,.55,0]);add(wing(1.55,1.35,.8,.12,-5.75,.4,true),1,[0,.45,s*2.7]);
  const gx=[];for(let i=0;i<=24;i++)gx.push(-2.6+4.7*i/24);const ng=skin(gx,x=>x>0?.66*Math.pow(1-Math.pow(x/2.35,4),.4):.66*Math.pow(1+x/2.75,.6)+.03,()=>0);const m=new THREE.Mesh(ng,toon({map:camoT}));m.position.set(.35,-.34,s*3.3);m.castShadow=true;m.add(inkOf(ng));AV.add(m);}
 const L=new Lote();
 for(const s of [1,-1]){L.cyl(.60,.52,.16,'#2c3a5a',[2.32,-.34,s*3.3],[0,0,-PI/2]);for(let k=0;k<4;k++)for(const q of [1,-1])L.bar([1.5-.28*k,-.1,s*3.3+q*.60],[1.2-.28*k,-.02,s*3.3+q*.78],.075,'#d9683a',8);L.bar([.6,-.36,s*7.5],[1.6,-.36,s*7.5],.03,'#e8eef4');
  // insignia redonda del canal en alas
 }
 // borde acolchado de la cabina (cuero) siguiendo el hueco
 const rim=[];const zr=x=>Math.sqrt(Math.max(.01,fr(x)**2-(RIM-fy(x))**2));for(let i=0;i<=12;i++){const x=mix(CX0,CX1,i/12);rim.push(new V3(x,RIM+.03,zr(x)));}for(let i=1;i<8;i++)rim.push(new V3(CX1+.12*Math.sin(i/8*PI),RIM+.03+.30*Math.sin(i/8*PI),zr(CX1)*Math.cos(i/8*PI)));for(let i=0;i<=12;i++){const x=mix(CX1,CX0,i/12);rim.push(new V3(x,RIM+.03,-zr(x)));}for(let i=1;i<8;i++)rim.push(new V3(CX0-.1*Math.sin(i/8*PI),RIM+.03+.32*Math.sin(i/8*PI),-zr(CX0)*Math.cos(i/8*PI)));
 L.add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(rim,true),90,.075,8,true),'#a8562c');
 // interior: suelo, mamparos, asientos rojos, tablero con relojes, cuernos de mando
 L.box(2.3,.06,1.9,'#4a6a58',[.2,-.55,0]).box(.06,1.3,1.9,'#6a9a78',[CX0-.02,.05,0]).box(.1,.95,1.9,'#3c5a78',[CX1-.03,.02,0]);
 for(const [x,z] of [[-.05,.5],[-.45,-.5]]){L.box(.62,.34,.74,'#d8402e',[x-.05,.02,z]);L.box(.14,.85,.72,'#e85a3c',[x-.50,.42,z]);L.box(.10,.30,.46,'#f07850',[x-.5,.96,z]);}
 for(let k=0;k<7;k++){const z=-.72+.24*k;L.cyl(.095,.095,.05,'#ffffff',[CX1-.10,.36,z],[0,0,PI/2],14).box(.02,.09,.015,'#e8302a',[CX1-.14,.38,z],[.6*k,0,0]).tor(.1,.018,'#ffcf3a',[CX1-.12,.36,z],[0,PI/2,0],14);}
 for(const z of [.5]){L.bar([.75,-.5,z],[.62,.42,z],.045,'#2c3a5a');L.tor(.2,.04,'#2c3a5a',[.6,.52,z],[0,PI/2,0],20);}
 // parabrisas bajo: solo el marco inferior fino y dos montantes cortos; el cristal va aparte casi invisible
 L.done(AV);
 const gl=new THREE.Mesh(new THREE.CylinderGeometry(.86,1.0,.42,24,1,true,PI*.18,PI*.64),new THREE.MeshBasicMaterial({color:0xd8f6ff,transparent:true,opacity:.09,depthWrite:false,side:THREE.DoubleSide}));gl.position.set(.62,RIM+.42,0);AV.add(gl);
 const lo=tex(512,512,(g,w)=>{g.clearRect(0,0,w,w);g.fillStyle='#14151a';g.beginPath();g.arc(256,256,250,0,7);g.fill();g.lineWidth=16;g.strokeStyle='#ffd23a';g.beginPath();g.arc(256,256,238,0,7);g.stroke();g.save();g.translate(256,205);g.scale(.42,.42);g.fillStyle='#ffd23a';g.fill(new Path2D('M-250,-150 L-90,-150 L-50,-110 L250,-110 L250,170 L-250,170Z'));g.fillStyle='#14151a';g.fill(new Path2D('M-150,40 Q0,-70 150,40 Q0,150 -150,40Z'));g.fillStyle='#ffd23a';g.beginPath();g.arc(0,40,46,0,7);g.fill();g.fillStyle='#14151a';g.beginPath();g.arc(0,40,20,0,7);g.fill();g.restore();
  g.textAlign='center';g.fillStyle='#fff';g.font='900 62px Inter';g.fillText('ARCHIVO',256,360);g.fillStyle='#ffd23a';g.fillText('RARO',256,424);});const LM=toon({map:lo,transparent:true,side:THREE.DoubleSide,polygonOffset:true,polygonOffsetFactor:-4,polygonOffsetUnits:-4});
 for(const s of [1,-1]){const c=new THREE.Mesh(new THREE.CylinderGeometry(1.06,1.06,1.25,20,1,true,-.62,1.24),LM);const G=new THREE.Group();c.rotation.z=PI/2;c.rotation.order='YXZ';const pg=new THREE.PlaneGeometry(1.15,1.15,8,8),a=pg.attributes.position;for(let i=0;i<a.count;i++){const y=a.getY(i),x=a.getX(i)*s-2.3,R=fr(x)+.02;a.setZ(i,Math.sqrt(Math.max(.01,R*R-(y+.02)**2)));}pg.computeVertexNormals();const m=new THREE.Mesh(pg,LM);m.position.set(-2.3,fy(-2.3),0);if(s<0)m.rotation.y=PI;AV.add(m);
  const w=new THREE.Mesh(new THREE.CircleGeometry(.85,32),LM);w.rotation.x=-PI/2;w.rotation.z=-PI/2;w.position.set(.2,-.06,s*5.6);AV.add(w);}
}
const PROPS=[];for(const s of [1,-1]){const G=new THREE.Group();G.position.set(2.62,-.34,s*3.3);const L=new Lote();L.lathe([[.34,0],[.30,.28],[.16,.52],[0,.62]],'#f0342a',[0,0,0],[0,0,-PI/2]);const B=new THREE.Group();for(let k=0;k<3;k++){const a=k/3*2*PI;const g=new THREE.BoxGeometry(.06,1.5,.26);g.translate(0,.95,0);const g2=new THREE.BoxGeometry(.065,.28,.265);g2.translate(0,1.72,0);L.add(g,'#26304c',[.16,0,0],[a,0,0]).add(g2,'#ffd23a',[.16,0,0],[a,0,0]);}L.done(B);
 const D=new THREE.Mesh(new THREE.RingGeometry(.3,1.86,40),new THREE.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.20,side:THREE.DoubleSide,depthWrite:false}));D.rotation.y=PI/2;D.position.x=.16;const D2=new THREE.Mesh(new THREE.RingGeometry(1.62,1.86,40),new THREE.MeshBasicMaterial({color:0xffd23a,transparent:true,opacity:.55,side:THREE.DoubleSide,depthWrite:false}));D2.rotation.y=PI/2;D2.position.x=.17;G.add(B,D,D2);AV.add(G);PROPS.push(B);}
// horquilla que sujeta la bomba, con polea y correa
{const L=new Lote();for(const s of [1,-1]){L.bar([.75,-.95,s*.55],[.15,-1.95,s*1.02],.07,'#ffb52e').bar([-.55,-.95,s*.55],[.15,-1.95,s*1.02],.07,'#ffb52e').cyl(.24,.24,.14,'#2c3a5a',[.15,-1.95,s*1.02],[PI/2,0,0]);}
 L.cyl(.2,.2,.3,'#2c3a5a',[-.9,-1.05,.98],[PI/2,0,0]).bar([-.92,-.86,1.02],[.13,-1.72,1.08],.035,'#1a2034').bar([-.88,-1.24,1.02],[.17,-2.18,1.08],.035,'#1a2034');L.done(AV,{name:'horquilla'});}
// ---------- BOMBA-BARRIL ---------- eje z, origen en su centro
function bombaG(){const G=new THREE.Group();const L=new Lote();L.cyl(.82,.82,1.55,'#2fa34a',[0,0,0],[PI/2,0,0],32);for(const z of [-.72,-.25,.25,.72])L.tor(.83,.055,'#e6eef6',[0,0,z],[0,0,0],32);
 for(let k=0;k<4;k++){const g=new THREE.CylinderGeometry(.845,.845,.42,8,1,true,k*PI/2,PI/4);g.rotateX(PI/2);L.add(g,'#ffd23a',[0,0,0]);}
 for(const s of [1,-1]){for(let k=0;k<8;k++){const g=new THREE.CylinderGeometry(.74,.74,.05,6,1,false,k*PI/4,PI/4);g.rotateX(PI/2);L.add(g,k%2?'#f0342a':'#ffffff',[0,0,s*.79]);}L.cyl(.2,.2,.12,'#26304c',[0,0,s*.84],[PI/2,0,0]);}
 L.done(G,{mat:VC2});return G;}
const BO=bombaG();BO.name='bomba';FI.add(BO);
// estela de la hélice: láminas de agua que se levantan detrás de cada hélice
const foamS=(extra='')=>`varying vec2 u;varying vec3 wp;uniform float t;`+GN+`void main(){`+extra+`vec3 c=mix(vec3(.38,.86,.97),vec3(1.),smoothstep(.12,.40,u.y+(vn(vec2(u.x*22.,u.y*5.-t*6.))-.5)*.5));c=mix(c,vec3(.66,.94,1.),step(.62,vn(vec2(u.x*34.,u.y*3.-t*9.)))*.7);gl_FragColor=vec4(c,1.);}`;
const washU={t:{value:0},A:{value:1}};const washM=new THREE.ShaderMaterial({side:THREE.DoubleSide,uniforms:washU,vertexShader:`varying vec2 u;varying vec3 wp;uniform float t,A;void main(){u=uv;float s=uv.x;float len=15.;float h=A*(2.5*smoothstep(0.,.18,s)*(1.-smoothstep(.35,1.,s))+.15);
  float sd=position.x;vec3 p=vec3(-s*len,h*uv.y,sd*(.25+s*1.5+uv.y*uv.y*1.3));p.x-=uv.y*1.2;p.y+=.12*sin(s*40.+t*22.)*uv.y;wp=p;gl_Position=projectionMatrix*modelViewMatrix*vec4(p,1.);}`,
 fragmentShader:foamS('float e=vn(vec2(u.x*26.+t*7.,1.))*.45+vn(vec2(u.x*70.+t*15.,5.))*.3;if(u.y>1.-e*(.7+u.x)||vn(vec2(u.x*18.+t*7.,u.y*3.+t))<u.x*.75-.05)discard;')});
const WASH=new THREE.Group();FI.add(WASH);for(const s of [1,-1])for(const q of [1,-1]){const n=48,g=new THREE.PlaneGeometry(1,1,n,8);const a=g.attributes.position;for(let i=0;i<a.count;i++)a.setX(i,q);const m=new THREE.Mesh(g,washM);m.position.set(1.2,0,s*3.3);m.frustumCulled=false;WASH.add(m);}
// gotas (lágrimas alargadas) instanciadas, para todo
const ND=520;const dropG=new THREE.SphereGeometry(1,7,6);{const a=dropG.attributes.position;for(let i=0;i<a.count;i++){const y=a.getY(i);if(y<0)a.setY(i,y*1.9);const k=y<0?1+y*.55:1;a.setX(i,a.getX(i)*k);a.setZ(i,a.getZ(i)*k);}}
const DROPS=new THREE.InstancedMesh(dropG,new THREE.MeshBasicMaterial({color:0xffffff}),ND);DROPS.frustumCulled=false;scene.add(DROPS);let nd=0;
function drop(p,v,s,c){if(nd>=ND)return;const d=new V3(...v),L=d.length()||1;DROPS.setMatrixAt(nd,_m.compose(new V3(...p),_q.setFromUnitVectors(_Y,d.multiplyScalar(1/L)),new V3(s,s*(1+Math.min(1.6,L*.12)),s)));DROPS.setColorAt(nd,_c.set(c||(nd%3?'#ffffff':'#a8ecff')));nd++;}const _c=new THREE.Color();DROPS.setColorAt(0,_c.set('#fff'));
// ---------- SALPICADURA de dibujo: corona de lenguas + columna; u = segundos desde el toque, s = tamaño ----------
const splM=new THREE.ShaderMaterial({side:THREE.DoubleSide,uniforms:washU,vertexShader:'varying vec2 u;varying vec3 wp;void main(){u=uv;wp=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:foamS()});
const SPL=[];function mkSpl(){const NT=72,NV=9,g=new THREE.PlaneGeometry(1,1,NT,NV);const m=new THREE.Mesh(g,splM);m.frustumCulled=false;scene.add(m);const ik=new THREE.Mesh(g,new THREE.ShaderMaterial({side:THREE.BackSide,vertexShader:'void main(){vec4 m=modelViewMatrix*vec4(position,1.);m.xyz*=1.;gl_Position=projectionMatrix*m;}',fragmentShader:'void main(){gl_FragColor=vec4(.35,.78,.95,1.);}'}));
 const col=new THREE.Mesh(new THREE.PlaneGeometry(1,1,28,10),splM);col.frustumCulled=false;scene.add(col);return{m,col,NT,NV};}
function spl(i,e){const S=SPL[i]||(SPL[i]=mkSpl()),{u,s,p}=e,T=e.T||1.5,k=u/T;const vis=u>=0&&k<1;S.m.visible=S.col.visible=vis;if(!vis)return;const g=S.m.geometry,a=g.attributes.position,dir=e.dir||0;const up=Math.sin(PI*Math.pow(cl(k*1.02),.62)),R0=s*(.55+1.5*Math.pow(k,.55)),HH=s*2.3*up;let q=0;
 for(let v=0;v<=S.NV;v++){const vv=1-v/S.NV;for(let n=0;n<=S.NT;n++){const th=n/S.NT*2*PI,c=n%S.NT;const te=Math.pow(Math.abs(Math.cos(c/S.NT*PI*13+i)),1.6)*(.65+.7*h2(Math.round(c/S.NT*13),i+3)),h=HH*(.30+.85*te)*(1+.55*dir*Math.cos(th))*Math.pow(vv,.9);const rr=R0*(1+vv*vv*(.55+.35*te)*(.6+k));a.setXYZ(q++,p[0]+Math.cos(th)*rr+(e.dx||0)*vv*s,p[1]-.05+h-vv*vv*.25*HH*k,p[2]+Math.sin(th)*rr);}}a.needsUpdate=true;
 {const a=S.col.geometry.attributes.position;const kk=cl((k-.08)/.85),hh=s*3.6*Math.sin(PI*Math.pow(kk,.7))*(e.col??1);S.col.visible=hh>.05;let q=0;for(let v=0;v<=10;v++){const vv=1-v/10;for(let n=0;n<=28;n++){const th=n/28*2*PI;const rr=s*(.42*(1-vv)**.6+.12+.10*Math.sin(vv*9+i))*(1-.4*k)*(vv>.96?.05:1)*(1+.15*Math.sin(th*5+vv*4));a.setXYZ(q++,p[0]+Math.cos(th)*rr+(e.dx||0)*vv*vv*s*1.2,p[1]-.05+hh*vv,p[2]+Math.sin(th)*rr);}}a.needsUpdate=true;}
 for(let j=0;j<34;j++){const th=h2(j,i)*2*PI,v=s*(1.2+2.6*h2(j,i+1)),vy=s*(4+6.5*h2(j,i+2))/Math.sqrt(Math.max(.5,s)),G=9.8*.9;const y=p[1]+vy*u*1.2-G*u*u*.72;if(y<p[1]-.1)continue;drop([p[0]+Math.cos(th)*(s*.6+v*u)+(e.dx||0)*u*2*s,y,p[2]+Math.sin(th)*(s*.6+v*u)],[Math.cos(th)*v,vy*1.2-2*G*.72*u,Math.sin(th)*v],s*(.05+.07*h2(j,i+4)));}}
window.__P1={THREE,scene,FI,LA,Lote,inkOf,toon,VC,VC2,inkM,ink2,tex,rnd,h2,vn,fbm,cl,ss,mix,V3,PI,cam,r,W,H,terreno,colT,bosque,casa,AV,BO,PROPS,WASH,washU,WU,water,sun,SUND,hemi,sky,CLOUDS,spl,SPL,drop,DROPS,resetDrops:()=>{nd=0;},getNd:()=>nd,ND,GN,bombaG,wave,foamS,splM,NF};
await import('./scene87b.js');
