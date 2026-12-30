// scene83.js — 83 · El tanque con cadenas (Sherman Crab). Mundo REALISTA de hora dorada (como la referencia del ARK):
// PBR + ACES, sombras largas, bruma, hierba instanciada, orugas con eslabones que circulan, ruedas que giran,
// rotor con 43 cadenas con física sencilla (cuelgan / giran / golpean el suelo), minas que explotan, tierra que salta y pasillo limpio detrás.
// SHOT({p,l,fov,t, sc:{x0,v,t0,spinT}, sun, shake}) → {img}
import * as THREE from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
import {makeChar,CAST83} from './char83.js';import {buildVeg,WIND,groundColor,windify} from './veg83.js';import {hgt85,buildDesert,CAMP} from './desierto85.js';import GCRAB from './glb85_tanque.js';import INFO0 from './tanque85_info.js';import GCAMION from './glb85_camion.js';import {buildCalle} from './calle83.js';
const B64=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0)).buffer;
const W=1080,H=1920;
const r=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});r.setPixelRatio(1);r.setSize(W,H);
r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFSoftShadowMap;r.toneMapping=THREE.ACESFilmicToneMapping;r.toneMappingExposure=.98;r.outputColorSpace=THREE.SRGBColorSpace;
document.body.appendChild(r.domElement);
const scene=new THREE.Scene();const cam=new THREE.PerspectiveCamera(40,W/H,.05,1200);
let seed=83;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
const hash=(n)=>{const x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x);};
const ss=(a,b,x)=>{const t=Math.max(0,Math.min(1,(x-a)/(b-a)));return t*t*(3-2*t);};
// mismo relieve que campo83.py
const nz=(x,z)=>Math.sin(x*.13+1.3)*Math.sin(z*.17-.7)+.6*Math.sin(x*.29+z*.21)+.35*Math.sin(x*.61-z*.47);
function hgt(x,z){return hgt85(x,z);let y=2.6*ss(-14,-36,x)+1.5*ss(42,62,x);const band=(x>-16&&x<46)?ss(18,30,Math.abs(z)):1;y+=(.06+.55*band)*nz(x,z);const d=Math.hypot(x,z);y+=14*ss(110,260,d)*(.6+.4*Math.sin(Math.atan2(z,x)*3+1));return y;}
window.HGT=hgt;
function tex(w,h,draw,rep=[1,1]){const c=document.createElement('canvas');c.width=w;c.height=h;draw(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=8;t.repeat.set(...rep);return t;}
const blot=(g,w,h,n,cols,r0,r1,a=.25)=>{for(let i=0;i<n;i++){g.globalAlpha=a*(.4+.6*rnd());g.fillStyle=cols[i%cols.length];g.beginPath();g.ellipse(rnd()*w,rnd()*h,r0+rnd()*(r1-r0),(r0+rnd()*(r1-r0))*(.5+rnd()*.5),rnd()*3,0,7);g.fill();}g.globalAlpha=1;};
const specks=(g,w,h,n,cols,r0,r1,a=.6)=>{for(let i=0;i<n;i++){g.globalAlpha=a*(.3+.7*rnd());g.fillStyle=cols[i%cols.length];g.fillRect(rnd()*w,rnd()*h,r0+rnd()*(r1-r0),r0+rnd()*(r1-r0));}g.globalAlpha=1;};
// ---------- texturas ----------
const T={
 paint:tex(512,512,(g,w,h)=>{g.fillStyle='#c4a46c';g.fillRect(0,0,w,h);blot(g,w,h,90,['#b8985e','#d0b27c','#ac8c58','#d8bc88'],8,60,.3);blot(g,w,h,14,['#8a7448','#7a6a44'],30,80,.22);
   for(let i=0;i<40;i++){g.strokeStyle=rnd()<.5?'rgba(60,50,30,.10)':'rgba(140,120,80,.08)';g.lineWidth=1+rnd()*2;const x=rnd()*w;g.beginPath();g.moveTo(x,rnd()*h*.4);g.lineTo(x+rnd()*4-2,h*(.5+rnd()*.5));g.stroke();}
   specks(g,w,h,300,['#8a7450','#4a3c28','#e0cca0'],1,3,.35);}),
 dustpaint:tex(512,512,(g,w,h)=>{const gr=g.createLinearGradient(0,0,0,h);gr.addColorStop(0,'#ffffff');gr.addColorStop(.6,'#f2ead8');gr.addColorStop(1,'#c9b08a');g.fillStyle=gr;g.fillRect(0,0,w,h);blot(g,w,h,40,['#d8c4a0','#ffffff'],10,50,.4);}),
 rubber:tex(256,256,(g,w,h)=>{g.fillStyle='#2e2c28';g.fillRect(0,0,w,h);specks(g,w,h,400,['#4a4236','#1e1c1a','#5a4a34'],1,5,.6);}),
 steel:tex(256,256,(g,w,h)=>{g.fillStyle='#6e6a62';g.fillRect(0,0,w,h);blot(g,w,h,40,['#5a5650','#80786c','#6a4a30'],6,30,.35);specks(g,w,h,300,['#3a3430','#8a6a4a'],1,3,.5);}),
 rust:tex(256,256,(g,w,h)=>{g.fillStyle='#6a3f24';g.fillRect(0,0,w,h);blot(g,w,h,60,['#4a2a18','#8a5230','#3a2a22'],6,30,.5);}),
 burnt:tex(256,256,(g,w,h)=>{g.fillStyle='#2c2622';g.fillRect(0,0,w,h);blot(g,w,h,60,['#1a1614','#4a3628','#6a3f24','#3a3634'],6,40,.6);}),
 canvas:tex(256,256,(g,w,h)=>{g.fillStyle='#8a7e5a';g.fillRect(0,0,w,h);for(let y=0;y<h;y+=3){g.fillStyle='rgba(60,50,30,.1)';g.fillRect(0,y,w,1);}blot(g,w,h,20,['#6e6446','#9a8e68'],10,40,.4);}),
 wood:tex(256,256,(g,w,h)=>{g.fillStyle='#7a5a3a';g.fillRect(0,0,w,h);for(let i=0;i<40;i++){g.strokeStyle=rnd()<.5?'#5a4028':'#94704a';g.globalAlpha=.5;g.lineWidth=1+rnd()*2;const y=rnd()*h;g.beginPath();g.moveTo(0,y);g.bezierCurveTo(w*.3,y+rnd()*8-4,w*.7,y+rnd()*8-4,w,y);g.stroke();}g.globalAlpha=1;}),
 sack:tex(256,256,(g,w,h)=>{g.fillStyle='#c2a878';g.fillRect(0,0,w,h);blot(g,w,h,60,['#a88e62','#d4bc8c','#9a8058'],6,40,.45);specks(g,w,h,1500,['#8a7250','#e0cca0'],1,2,.35);}),
 concrete:tex(256,256,(g,w,h)=>{g.fillStyle='#a49e90';g.fillRect(0,0,w,h);blot(g,w,h,50,['#8a8478','#b8b2a4','#6e6a60'],6,40,.4);specks(g,w,h,400,['#5a5650','#c8c2b4'],1,3,.5);}),
 wall:tex(256,256,(g,w,h)=>{g.fillStyle='#d6c8a8';g.fillRect(0,0,w,h);for(let y=0;y<h;y+=22)for(let x=(y/22%2)*20;x<w;x+=40){g.strokeStyle='rgba(110,90,60,.35)';g.strokeRect(x,y,40,22);}blot(g,w,h,20,['#b8a888','#e6dcc4'],10,40,.4);}),
 roof:tex(256,256,(g,w,h)=>{g.fillStyle='#9a4a32';g.fillRect(0,0,w,h);for(let y=0;y<h;y+=14){g.fillStyle='rgba(50,20,10,.35)';g.fillRect(0,y,w,3);}blot(g,w,h,20,['#7a3a26','#b05a3e'],10,40,.4);}),
 straw:tex(256,256,(g,w,h)=>{g.fillStyle='#c8a860';g.fillRect(0,0,w,h);for(let i=0;i<300;i++){g.strokeStyle=rnd()<.5?'#a88a48':'#e0c47c';g.globalAlpha=.6;g.lineWidth=1;const x=rnd()*w,y=rnd()*h;g.beginPath();g.moveTo(x,y);g.lineTo(x+rnd()*20-10,y+rnd()*6-3);g.stroke();}g.globalAlpha=1;}),
 sign:tex(512,384,(g,w,h)=>{g.fillStyle='#e8dcb4';g.fillRect(0,0,w,h);blot(g,w,h,20,['#cdbf96','#f2e8c8'],20,60,.4);g.strokeStyle='#8a2a1a';g.lineWidth=16;g.strokeRect(14,14,w-28,h-28);
   g.fillStyle='#1c1814';g.beginPath();g.ellipse(256,120,62,58,0,0,7);g.fill();g.fillRect(222,150,68,40);g.fillStyle='#e8dcb4';[[230,118],[282,118]].forEach(([x,y])=>{g.beginPath();g.ellipse(x,y,17,19,0,0,7);g.fill();});
   g.beginPath();g.moveTo(256,135);g.lineTo(246,158);g.lineTo(266,158);g.fill();for(let i=0;i<4;i++)g.fillRect(228+i*16,176,8,16);
   g.strokeStyle='#1c1814';g.lineWidth=18;g.lineCap='round';g.beginPath();g.moveTo(170,70);g.lineTo(342,200);g.moveTo(342,70);g.lineTo(170,200);g.stroke();
   g.fillStyle='#8a2a1a';g.font='bold 62px "DejaVu Sans", sans-serif';g.textAlign='center';g.font='bold 58px "DejaVu Sans", sans-serif';g.fillText('¡PELIGRO!',256,272);g.fillText('MINAS',256,338);}),
 leaf:tex(256,256,(g,w,h)=>{g.fillStyle='#4e6a2a';g.fillRect(0,0,w,h);blot(g,w,h,140,['#3a5420','#62803a','#7a8e40','#2e4418'],4,18,.6);}),
 bark:tex(128,256,(g,w,h)=>{g.fillStyle='#5a4632';g.fillRect(0,0,w,h);for(let i=0;i<30;i++){g.strokeStyle=rnd()<.5?'#3a2c20':'#7a624a';g.globalAlpha=.6;g.lineWidth=2+rnd()*3;const x=rnd()*w;g.beginPath();g.moveTo(x,0);g.lineTo(x+rnd()*10-5,h);g.stroke();}g.globalAlpha=1;}),
 ground:tex(1024,1024,(g,w,h)=>{g.fillStyle='#ffffff';g.fillRect(0,0,w,h);blot(g,w,h,260,['#e6e0d0','#f4f0e4','#d8d0bc','#fffaf0'],6,40,.5);
   for(let i=0;i<5000;i++){g.fillStyle=rnd()<.5?'rgba(90,80,50,.25)':'rgba(255,250,230,.25)';g.fillRect(rnd()*w,rnd()*h,1+rnd()*3,1+rnd()*3);}}),
 lane:tex(512,512,(g,w,h)=>{g.fillStyle='#a88660';g.fillRect(0,0,w,h);blot(g,w,h,300,['#4e3420','#7e5a3a','#5a3e28','#8e6a46','#3e2a1a'],3,22,.7);
   for(let i=0;i<600;i++){g.fillStyle=rnd()<.6?'#3a2618':'#9a7a54';g.globalAlpha=.7;g.beginPath();g.ellipse(rnd()*w,rnd()*h,1+rnd()*5,1+rnd()*4,rnd()*3,0,7);g.fill();}g.globalAlpha=1;},[1,1]),
};
const STD=(o)=>new THREE.MeshStandardMaterial(Object.assign({roughness:.85,metalness:0},o));
function dusty(m,k){m.onBeforeCompile=sh=>{sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vWp;').replace('#include <worldpos_vertex>','#include <worldpos_vertex>\nvWp=(modelMatrix*vec4(transformed,1.)).xyz;');
 sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vWp;').replace('#include <map_fragment>',`#include <map_fragment>
  float n2=sin(vWp.x*3.1+vWp.z*2.3)*.5+.5,n3=sin(vWp.x*7.7-vWp.z*5.3+vWp.y*4.)*.5+.5;
  float d=smoothstep(1.05,.22,vWp.y)*(.45+.35*n2+.2*n3);
  diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.5,.4,.27),clamp(d*${(k*.7).toFixed(2)},0.,.6));`);};return m;}
const MAT={
 oliva:dusty(STD({map:T.paint,roughness:.5,metalness:.22}),.2),oliva2:dusty(STD({map:T.paint,color:0xe4ead0,roughness:.52,metalness:.22}),.2),acero:STD({map:T.steel,roughness:.45,metalness:.7}),
 goma:dusty(STD({map:T.rubber,roughness:.95}),.5),negro:STD({color:0x1e1c1a,roughness:.7}),lona:STD({map:T.canvas}),madera:STD({map:T.wood}),estrella:null,
 cristal:STD({color:0x1a2228,roughness:.08,metalness:.4}),oxido:STD({map:T.rust,roughness:.9,metalness:.3}),cadena:STD({map:T.steel,color:0xd8d4cc,roughness:.32,metalness:.9}),bidon:STD({map:T.paint,color:0xb0b0a8,roughness:.7,metalness:.2}),
 tierra:STD({map:T.lane,roughness:1}),saco:STD({map:T.sack}),poste:STD({map:T.wood}),alambre:STD({color:0x3a3430,roughness:.5,metalness:.7}),cartel:STD({map:T.sign,roughness:.9}),
 hormigon:STD({map:T.concrete}),oscuro:STD({color:0x1a1816}),quemado:STD({map:T.burnt,roughness:.95,metalness:.2}),arbusto:STD({map:T.leaf,color:0xb8c8a0}),arbusto2:STD({map:T.leaf,color:0xd8d0a0}),
 hoja:STD({map:T.leaf}),tronco:STD({map:T.bark}),muro:STD({map:T.wall}),teja:STD({map:T.roof}),paja:STD({map:T.straw}),piedra:STD({map:T.concrete}),lejos:STD({color:0x8a9a70})};
function boxUV(geo,rep){const p=geo.attributes.position,n=geo.attributes.normal,uv=new Float32Array(p.count*2);for(let i=0;i<p.count;i++){const ax=Math.abs(n.getX(i)),ay=Math.abs(n.getY(i)),az=Math.abs(n.getZ(i));let u,v;
 if(ay>=ax&&ay>=az){u=p.getX(i);v=p.getZ(i);}else if(ax>=az){u=p.getZ(i);v=p.getY(i);}else{u=p.getX(i);v=p.getY(i);}uv[i*2]=u*rep;uv[i*2+1]=v*rep;}geo.setAttribute('uv',new THREE.BufferAttribute(uv,2));}
// ---------- cielo, sol y bruma (hora dorada) ----------
const hemi=new THREE.HemisphereLight(0xb4d0f0,0xd8b888,.8);scene.add(hemi);
const sun=new THREE.DirectionalLight(0xffe4b8,5.0);sun.castShadow=true;sun.shadow.mapSize.set(4096,4096);Object.assign(sun.shadow.camera,{left:-26,right:26,top:26,bottom:-26,near:1,far:220});
sun.shadow.bias=-.0004;sun.shadow.normalBias=.03;scene.add(sun);scene.add(sun.target);
const skyU={top:{value:new THREE.Color('#3a78d0')},mid:{value:new THREE.Color('#8ab8e4')},hor:{value:new THREE.Color('#f0e2c8')},sunDir:{value:new THREE.Vector3()},sunCol:{value:new THREE.Color('#ffd8a0')}};
const sky=new THREE.Mesh(new THREE.SphereGeometry(900,48,24),new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,fog:false,uniforms:skyU,
 vertexShader:'varying vec3 vD;void main(){vD=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:`uniform vec3 top,mid,hor,sunCol,sunDir;varying vec3 vD;void main(){float y=max(vD.y,0.);vec3 c=mix(hor,mid,smoothstep(0.,.25,y));c=mix(c,top,smoothstep(.22,.8,y));
  float d=distance(vD,normalize(sunDir));c+=sunCol*(.55*exp(-d*3.)+.35*exp(-d*14.));c=mix(c,vec3(1.,.97,.9),1.-smoothstep(.018,.024,d));gl_FragColor=vec4(c,1.);
#include <tonemapping_fragment>
#include <colorspace_fragment>
}`}));sky.renderOrder=-10;scene.add(sky);
scene.fog=new THREE.Fog(0xead8b8,90,620);
function cloudTex(){return tex(512,256,(g,w,h)=>{const P=[];for(let i=0;i<11;i++){const x=70+i*36+rnd()*20,rr=40+rnd()*50*(1-Math.abs(i-5)/7);P.push([x,170-rr*.6,rr]);}
 g.fillStyle='#ffffff';P.forEach(([x,y,rr])=>{g.beginPath();g.arc(x,y,rr,0,7);g.fill();});g.beginPath();g.ellipse(256,168,200,34,0,0,7);g.fill();g.clearRect(0,196,w,h);
 g.globalCompositeOperation='source-atop';const gr=g.createLinearGradient(0,40,0,200);gr.addColorStop(0,'rgba(255,236,200,0)');gr.addColorStop(.5,'rgba(220,200,190,.15)');gr.addColorStop(1,'rgba(150,140,160,.6)');g.fillStyle=gr;g.fillRect(0,0,w,h);g.globalCompositeOperation='source-over';},[1,1]);}
const CT=[cloudTex(),cloudTex(),cloudTex()];const CLOUDS=[];
for(let i=0;i<5;i++){const m=new THREE.SpriteMaterial({map:CT[i%3],transparent:true,depthWrite:false,fog:false,opacity:.45});const s=new THREE.Sprite(m);const a=i/22*Math.PI*2+rnd()*.2;const R=650+rnd()*200;
 s.position.set(Math.cos(a)*R,150+rnd()*190,Math.sin(a)*R);const k=45+rnd()*55;s.scale.set(k*2.4,k,1);scene.add(s);CLOUDS.push([s,s.position.clone()]);}
let SUNDIR=new THREE.Vector3(.55,.2,-.8).normalize();
// ---------- hierba instanciada ----------
function bladeGeo(){const gs=[];for(let i=0;i<6;i++){const g=new THREE.PlaneGeometry(.018,.13+rnd()*.14,1,2);g.translate(0,.17,0);const pos=g.attributes.position;for(let k=0;k<pos.count;k++){const y=pos.getY(k);pos.setX(k,pos.getX(k)*(1-y*1.6));pos.setZ(k,pos.getZ(k)+y*y*.25);}
 g.rotateZ((rnd()-.5)*.5);g.rotateY(rnd()*Math.PI*2);g.translate((rnd()-.5)*.12,0,(rnd()-.5)*.12);gs.push(g);}return mergeGeometries(gs);}
const grassM=windify(STD({color:0xffffff,side:THREE.DoubleSide,roughness:.9}),.6);
const GR=bladeGeo();const NG=0;const grass=new THREE.InstancedMesh(GR,grassM,NG);grass.receiveShadow=true;
const LANE=[],NEAR=[];const tmpM=new THREE.Matrix4(),tmpQ=new THREE.Quaternion(),tmpS=new THREE.Vector3(),tmpP=new THREE.Vector3(),tmpC=new THREE.Color();
{let n=0;while(n<NG){const x=-45+rnd()*115,z=-34+rnd()*68;if(x>-28&&x<-25.5)continue;if(Math.abs(x-49.5)<1.2&&Math.abs(z)<27)continue;const y=hgt(x,z);
 const s=.7+rnd()*.8;tmpS.set(s,s*(.6+rnd()*.7),s);tmpQ.setFromAxisAngle(new THREE.Vector3(0,1,0),rnd()*6.28);tmpP.set(x,y-.02,z);tmpM.compose(tmpP,tmpQ,tmpS);grass.setMatrixAt(n,tmpM);
 if(nz(x*1.7+3,z*1.9)<-.35&&rnd()<.8)continue;const dry=ss(.2,.9,hash(Math.floor(x*.3)*7+Math.floor(z*.3)*13))*.7+(Math.abs(z)<22&&x>-10&&x<40?.3:0);tmpC.set('#8c9a3a').lerp(new THREE.Color('#d0b466'),Math.min(1,.35+dry*.6+rnd()*.15));grass.setColorAt(n,tmpC);
 if(Math.abs(z)<2.1&&x>-11&&x<46)LANE.push([n,x,tmpM.clone()]);n++;}}
scene.add(grass);
// ---------- pasillo limpio (tierra removida) ----------
const laneGeo=new THREE.PlaneGeometry(1,3.5,200,6);laneGeo.rotateX(-Math.PI/2);
const laneMat=STD({map:T.lane,roughness:1,transparent:true,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2});
laneMat.onBeforeCompile=sh=>{sh.fragmentShader=sh.fragmentShader.replace('#include <map_fragment>','#include <map_fragment>\n float ez=abs(vMapUv.y-.5)*2.;diffuseColor.a*=1.-smoothstep(.75,1.,ez);');};
const lane=new THREE.Mesh(laneGeo,laneMat);lane.receiveShadow=true;scene.add(lane);
const LANE0=-10.6;
function setLane(x1){x1=Math.max(LANE0+.01,x1);const p=laneGeo.attributes.position,uv=laneGeo.attributes.uv;for(let i=0;i<p.count;i++){const u=uv.getX(i),v=uv.getY(i);const x=LANE0+(x1-LANE0)*u,z=(v-.5)*3.5;p.setXYZ(i,x,hgt(x,z)+.025,z);uv.setXY(i,x*.25,v);}
 p.needsUpdate=true;uv.needsUpdate=true;laneGeo.computeVertexNormals();T.lane.repeat.set(1,1);}
// ---------- minas ----------
// Teller 35: plato de acero con borde, placa de presión con nervios, asa lateral y tapones; medio enterrada en un anillo de tierra removida
const MREACH=.95;
const mineT=tex(256,128,(g,w,h)=>{g.fillStyle='#5f6146';g.fillRect(0,0,w,h);for(let i=0;i<900;i++){g.fillStyle=`rgba(${rnd()<.5?40:120},${rnd()<.5?38:100},${rnd()<.5?25:70},${.05+rnd()*.12})`;g.fillRect(rnd()*w,rnd()*h,1+rnd()*3,1+rnd()*3);}
 for(let i=0;i<26;i++){const x=rnd()*w,y=rnd()*h*.6;const gr=g.createLinearGradient(x,y,x,y+20+rnd()*50);gr.addColorStop(0,'rgba(120,62,25,.55)');gr.addColorStop(1,'rgba(120,62,25,0)');g.fillStyle=gr;g.fillRect(x,y,2+rnd()*5,70);}
 for(let i=0;i<40;i++){g.fillStyle=`rgba(90,50,22,${.2+rnd()*.35})`;g.beginPath();g.arc(rnd()*w,rnd()*h,2+rnd()*7,0,7);g.fill();}
 g.fillStyle='rgba(80,62,40,.55)';g.fillRect(0,h*.78,w,h*.22);});
const soilT=tex(128,128,(g,w,h)=>{g.fillStyle='#c09c70';g.fillRect(0,0,w,h);for(let i=0;i<1400;i++){const c=rnd();g.fillStyle=c<.4?'rgba(40,28,18,.5)':c<.8?'rgba(130,105,75,.45)':'rgba(170,150,120,.5)';g.fillRect(rnd()*w,rnd()*h,1+rnd()*3,1+rnd()*2);}});
const tellerBody=new THREE.LatheGeometry([[0,-.05],[.15,-.05],[.162,-.042],[.165,-.01],[.162,.006],[.152,.014],[.135,.018],[.07,.021],[0,.021]].map(([r,y])=>new THREE.Vector2(r,y)),32);
const plate=[new THREE.CylinderGeometry(.058,.062,.024,20).translate(0,.032,0)];
for(let i=0;i<4;i++)plate.push(new THREE.BoxGeometry(.1,.006,.008).rotateY(i*Math.PI/4).translate(0,.046,0));
plate.push(new THREE.TorusGeometry(.064,.005,6,24).rotateX(Math.PI/2).translate(0,.023,0));
plate.push(new THREE.CylinderGeometry(.017,.017,.012,10).translate(.105,.025,.03),new THREE.CylinderGeometry(.017,.017,.012,10).translate(-.06,.024,-.09));
for(let i=0;i<10;i++){const a=i/10*6.283;plate.push(new THREE.SphereGeometry(.006,5,4).translate(Math.cos(a)*.148,.012,Math.sin(a)*.148));}
const handle=[new THREE.TorusGeometry(.045,.008,6,14,Math.PI).rotateX(-Math.PI/2).rotateZ(-.35).translate(.165,.0,0),new THREE.BoxGeometry(.025,.02,.11).translate(.165,-.005,0)];
const mineGeo=mergeGeometries([tellerBody,mergeGeometries(plate),mergeGeometries(handle)],true);
const MINEMATS=[STD({map:mineT,roughness:.75,metalness:.35}),STD({map:mineT,color:0x8a8a78,roughness:.55,metalness:.55}),STD({map:mineT,color:0x55574a,roughness:.6,metalness:.5})];
// anillo de tierra removida alrededor (más oscura y con terrones)
const moundG=(r0,closed)=>{const pr=closed?[[0,.05],[.06,.052],[.12,.045],[.2,.02],[.27,0],[.3,-.015]]:[[.14,.02],[.17,.045],[.21,.05],[.27,.03],[.33,.006],[.37,-.015]];
 const g=new THREE.LatheGeometry(pr.slice().reverse().map(([r,y])=>new THREE.Vector2(r*r0,y)),28,0,Math.PI*2);const p=g.attributes.position;
 for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i),a=Math.atan2(z,x);const n=.75+.35*Math.sin(a*3+1)+.2*Math.sin(a*7);p.setX(i,x*(.9+.15*Math.sin(a*5)));p.setZ(i,z*(.9+.15*Math.sin(a*4+2)));p.setY(i,p.getY(i)*n);}
 g.computeVertexNormals();const cl=[g];for(let i=0;i<9;i++){const a=rnd()*6.28,d=(.22+rnd()*.25)*r0;cl.push(new THREE.DodecahedronGeometry(.01+rnd()*.016,0).scale(1,.6,1).translate(Math.cos(a)*d,.005,Math.sin(a)*d));}
 cl.slice(1).forEach(x=>x.computeVertexNormals());return mergeGeometries(cl.map(x=>x.index?x.toNonIndexed():x));};
const soilM=STD({map:soilT,color:0xf0e0c8,roughness:1});
// minas del pasillo: las tres primeras seguidas («¡Bum! … Y otra. Y otra.»)
const MINES=[[-7.4,3.4],[-5.9,2.7],[-4.6,3.8],[-3.0,2.8],[1.5,1.25],[4.0,-1.25],[6.5,1.25],[9.0,-1.25],[11.5,1.25],[14.0,-.2],[3.0,-3.6],[7.8,3.9]].map(([x,z])=>({x,z,type:0,off:true,vis:1}));
{for(let i=0;i<0;i++){const x=-7+rnd()*45,z=(rnd()<.5?-1:1)*(3+rnd()*17);MINES.push({x,z,off:true,type:rnd()<.4?1:0});}}
// las tres minas que encuentra el de la bayoneta «en un solo metro», junto a la alambrada

MINES.forEach((m,i)=>{m.ry=hash(i*7.3+1)*6.283;m.tx=(hash(i*3.1)-.5)*.1;m.tz=(hash(i*5.7)-.5)*.1;});
const NT=MINES.length;
const mineMesh=new THREE.InstancedMesh(mineGeo,MINEMATS,NT);mineMesh.castShadow=true;mineMesh.receiveShadow=true;scene.add(mineMesh);
const moundMesh=new THREE.InstancedMesh(moundG(1,false),soilM,NT);moundMesh.receiveShadow=true;scene.add(moundMesh);
const moundS=new THREE.InstancedMesh(moundG(.75,true),soilM,NT);moundS.receiveShadow=true;scene.add(moundS);
// mina S: tres puntas del detonador asomando de la tierra
const sGeo=mergeGeometries([new THREE.CylinderGeometry(.016,.02,.03,10).translate(0,.05,0),...[0,1,2].map(i=>new THREE.CylinderGeometry(.0035,.0045,.075,5).translate(0,.035,0).rotateZ(.22).rotateY(i*2.094).translate(0,.06,0)),...[0,1,2].map(i=>new THREE.SphereGeometry(.006,5,4).translate(0,.11,0).rotateZ(.22).rotateY(i*2.094))]);
const sMesh=new THREE.InstancedMesh(sGeo,STD({map:T.rust,color:0x8a7a68,roughness:.6,metalness:.6}),NT);sMesh.castShadow=true;scene.add(sMesh);
// cráter quemado que queda tras cada explosión
const scorchT=tex(256,256,(g,w,h)=>{const c=128;for(let i=0;i<60;i++){const a=rnd()*6.28,d=rnd()*70,rr=20+rnd()*45;const gr=g.createRadialGradient(c+Math.cos(a)*d*.4,c+Math.sin(a)*d*.4,1,c+Math.cos(a)*d*.4,c+Math.sin(a)*d*.4,rr);
 gr.addColorStop(0,'rgba(28,20,14,.55)');gr.addColorStop(1,'rgba(28,20,14,0)');g.fillStyle=gr;g.fillRect(0,0,w,h);}
 const gr=g.createRadialGradient(c,c,4,c,c,40);gr.addColorStop(0,'rgba(12,9,7,.95)');gr.addColorStop(.6,'rgba(30,22,15,.85)');gr.addColorStop(1,'rgba(30,22,15,0)');g.fillStyle=gr;g.fillRect(0,0,w,h);
 for(let i=0;i<220;i++){const a=rnd()*6.28,d=30+rnd()*90;g.fillStyle=rnd()<.5?'rgba(25,18,12,.8)':'rgba(95,72,50,.7)';g.beginPath();g.arc(c+Math.cos(a)*d,c+Math.sin(a)*d,1+rnd()*4,0,7);g.fill();}});
const scorchMesh=new THREE.InstancedMesh(new THREE.PlaneGeometry(1,1).rotateX(-Math.PI/2),STD({map:scorchT,transparent:true,depthWrite:false,roughness:1,polygonOffset:true,polygonOffsetFactor:-4,polygonOffsetUnits:-4}),NT+8);scorchMesh.receiveShadow=true;scene.add(scorchMesh);
const mineE=new THREE.Euler();
// ---------- carga de modelos ----------
const L=new GLTFLoader();const TANK=new THREE.Group();scene.add(TANK);const PARTS={};let INFO=null;
function prep(o,inTank){o.traverse(m=>{if(!m.isMesh)return;const n=m.material.name;const d=MAT[n];m.castShadow=true;m.receiveShadow=true;
 if(n==='terreno'){m.material=STD({map:T.ground,vertexColors:true,roughness:1});T.ground.repeat.set(1,1);boxUV(m.geometry,.12);terrainColors(m);m.castShadow=false;return;}
 if(n==='estrella')m.material=MAT.oliva;if(d){boxUV(m.geometry,n==='cartel'?1:(inTank?.9:.5));m.material=d;}
 if(n==='cartel'){const p=m.geometry.attributes.position,nn=m.geometry.attributes.normal,uv=m.geometry.attributes.uv;
   // carteles (.62 x .44): u/v relativos al cartel más cercano; la cara se ve al derecho desde fuera del campo
   for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i);let best=null,bd=1e9;for(const [sx,sz] of SIGNS){const d=Math.hypot(x-sx,z-sz);if(d<bd){bd=d;best=[sx,sz];}}
    const facesX=Math.abs(best[0]+10.2)<.5;const sgnN=facesX?Math.sign(nn.getX(i)):Math.sign(nn.getZ(i));let u=facesX?(z-best[1]):(x-best[0]);u=u/.62*(facesX?-sgnN:-sgnN)+.5;
    const v=(y-(hgt(best[0],best[1])+1.05))/.44+.5;uv.setXY(i,u,v);}uv.needsUpdate=true;
 }});}
const CRAT=[[13,-6,2.2],[2,14,1.6],[27,9,1.9],[-4,-16,1.4],[34,-14,1.7],[20,-18,1.3]];
const SIGNS=[[-10.2,-4.5],[-10.2,6],[-10.2,-14],[-10.2,15],[6,-22.2],[20,22.2],[32,-22.2]];
function terrainColors(o){const g=o.geometry,p=g.attributes.position,c=new Float32Array(p.count*3),v=new THREE.Vector3(),col=new THREE.Color();
 const G1=new THREE.Color('#7c8f3c'),G2=new THREE.Color('#b8a25a'),D=new THREE.Color('#8a6a44'),F=new THREE.Color('#6f8a46');
 for(let i=0;i<p.count;i++){v.fromBufferAttribute(p,i).applyMatrix4(o.matrixWorld);const n1=nz(v.x*2.1,v.z*2.3),n2=nz(v.x*5.3+7,v.z*4.9-3);
  groundColor(v.x,v.z,nz,ss,col);
  for(const [cx,cz,cr] of CRAT){const d=Math.hypot(v.x-cx,v.z-cz);col.lerp(new THREE.Color('#4a3422'),1-ss(cr*.5,cr*1.25,d));}
c[i*3]=col.r;c[i*3+1]=col.g;c[i*3+2]=col.b;}
 g.setAttribute('color',new THREE.BufferAttribute(c,3));}
// ---------- orugas ----------
function hull2(pts){pts.sort((a,b)=>a[0]-b[0]||a[1]-b[1]);const cr=(o,a,b)=>(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0]);const lo=[],up=[];
 for(const p of pts){while(lo.length>=2&&cr(lo[lo.length-2],lo[lo.length-1],p)<=0)lo.pop();lo.push(p);}for(const p of pts.slice().reverse()){while(up.length>=2&&cr(up[up.length-2],up[up.length-1],p)<=0)up.pop();up.push(p);}
 up.pop();lo.pop();return lo.concat(up);}
let TRK=null;
function buildTracks(){const I=INFO.track,off=.03;const C=[];I.wheelsX.forEach(x=>C.push([x,I.wheelY,I.wheelR]));I.rollsX.forEach(x=>C.push([x,I.rollY,I.rollR]));C.push([I.sprocket[0],I.sprocket[1],I.sprocket[2]*.86]);C.push([I.idler[0],I.idler[1],I.idler[2]]);
 const pts=[];C.forEach(([x,y,rr])=>{for(let k=0;k<64;k++){const a=k/64*Math.PI*2;pts.push([x+Math.cos(a)*(rr+off),y+Math.sin(a)*(rr+off)]);}});const hp=hull2(pts);
 const S=[0];for(let i=1;i<=hp.length;i++){const a=hp[i-1],b=hp[i%hp.length];S.push(S[i-1]+Math.hypot(b[0]-a[0],b[1]-a[1]));}const P=S[hp.length];
 const N=Math.round(P/.152),pitch=P/N;
 const at=s=>{s=((s%P)+P)%P;let i=1;while(S[i]<s)i++;const a=hp[i-1],b=hp[i%hp.length],u=(s-S[i-1])/(S[i]-S[i-1]);return [a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u];};
 const pad=new THREE.BoxGeometry(pitch*.86,.045,I.w);const gro=new THREE.BoxGeometry(.035,.03,I.w*.96).translate(0,-.032,0);const con=new THREE.BoxGeometry(pitch*.98,.05,.05);
 const g=mergeGeometries([pad,gro,con.clone().translate(0,0,I.w/2-.02),con.clone().translate(0,0,-I.w/2+.02),new THREE.BoxGeometry(.05,.07,.05).translate(0,.04,0)]);
 const m=new THREE.InstancedMesh(g,STD({map:T.steel,color:0x8a8478,roughness:.75,metalness:.55}),N*2);m.castShadow=true;m.receiveShadow=true;TANK.add(m);TRK={m,N,pitch,P,at,z:I.z};}
function updTracks(dist){const {m,N,pitch,P,at,z}=TRK;const e=new THREE.Euler(),q=new THREE.Quaternion(),one=new THREE.Vector3(1,1,1);let k=0;
 for(const s of [-1,1])for(let i=0;i<N;i++){const sa=i*pitch-dist;const a=at(sa),b=at(sa+.02);const ang=Math.atan2(b[1]-a[1],b[0]-a[0]);
  // la cara exterior del eslabón mira hacia fuera del contorno (CCW → normal a la derecha)
  e.set(0,0,ang);q.setFromEuler(e);tmpP.set(a[0],a[1],s*z);tmpM.compose(tmpP,q,one);m.setMatrixAt(k++,tmpM);}m.instanceMatrix.needsUpdate=true;}
// ---------- cadenas del rotor (3 capas: posición + 2 estelas de movimiento) ----------
const NSEG=9;let CHN=null;
function buildChains(){const lg=mergeGeometries([new THREE.TorusGeometry(.04,.012,6,10).scale(1.4,1,1),new THREE.TorusGeometry(.04,.012,6,10).scale(1.4,1,1).rotateX(Math.PI/2).translate(.065,0,0)]);
 const n=INFO.rotor.chains.length*NSEG;CHN=[1,.3,.14].map((op,k)=>{const mm=new THREE.MeshStandardMaterial({map:T.steel,color:0xa09a90,roughness:.45,metalness:.8,transparent:k>0,opacity:op,depthWrite:k===0});
  const im=new THREE.InstancedMesh(lg,mm,n);im.castShadow=k===0;TANK.add(im);const ball=new THREE.InstancedMesh(new THREE.SphereGeometry(.055,10,8),mm,INFO.rotor.chains.length);ball.castShadow=k===0;TANK.add(ball);return {im,ball};});}
// pos de las cadenas en coordenadas del tanque. phi = ángulo del rotor; spin 0..1; groundY(xLocal) altura del suelo bajo el tanque (≈0)
function chainPts(i,phi,spin,t){const R=INFO.rotor,[z,a0]=R.chains[i];const a=a0+phi;const ax=R.x+Math.cos(a)*R.r,ay=R.y+Math.sin(a)*R.r;
 const lag=.38+.12*Math.sin(i*1.7+t*9);const hang=[Math.sin(t*1.3+i)*.04,-1];const rad=[Math.cos(a+lag),Math.sin(a+lag)];
 let dx=hang[0]*(1-spin)+rad[0]*spin,dy=hang[1]*(1-spin)+rad[1]*spin;const dl=Math.hypot(dx,dy)||1;dx/=dl;dy/=dl;
 const seg=R.chainLen/NSEG,out=[];let x=ax,y=ay,grounded=false;
 for(let k=0;k<NSEG;k++){let nx=x+dx*seg,ny=y+dy*seg;
  if(ny<.035){ // toca el suelo: lo que sobra se arrastra hacia atrás (girando) o se amontona (quieto)
   ny=.035+hash(i*31+k)*.02;if(!grounded){grounded=true;}const dir=spin>.3?-1:(hash(i*7)<.5?-1:1);nx=x+dir*seg*(.55+.4*hash(i*3+k));dx=dir;dy=0;}
  out.push([x,y,nx,ny,z]);x=nx;y=ny;}
 return out;}
function updChains(phi,spin,t){const R=INFO.rotor,q=new THREE.Quaternion(),e=new THREE.Euler(),sc=new THREE.Vector3(1,1,1);
 CHN.forEach((L,k)=>{const ph=phi+(spin>.05?k*.2*spin:0);L.im.visible=L.ball.visible=(k===0||spin>.2);let n=0;
  for(let i=0;i<R.chains.length;i++){const pts=chainPts(i,ph,spin,t);pts.forEach(([x0,y0,x1,y1,z],j)=>{e.set(0,0,Math.atan2(y1-y0,x1-x0));q.setFromEuler(e);tmpP.set((x0+x1)/2,(y0+y1)/2,z);tmpM.compose(tmpP,q,sc);L.im.setMatrixAt(n++,tmpM);});
   const l=pts[pts.length-1];tmpP.set(l[2],l[3],l[4]);tmpM.compose(tmpP,q,sc);L.ball.setMatrixAt(i,tmpM);}
  L.im.instanceMatrix.needsUpdate=true;L.ball.instanceMatrix.needsUpdate=true;});}

// ---------- marcas del Sherman (como el de la referencia) ----------
function decal(w,h,draw){const t=tex(Math.round(w*400),Math.round(h*400),draw);t.wrapS=t.wrapT=THREE.ClampToEdgeWrapping;
 return new THREE.MeshStandardMaterial({map:t,transparent:true,roughness:.7,polygonOffset:true,polygonOffsetFactor:-3,polygonOffsetUnits:-3,depthWrite:false});}
function addMarks(root){
 const sq=(n,border)=>decal(.36,.36,(g,w,h)=>{g.clearRect(0,0,w,h);if(border){g.fillStyle='rgba(0,0,0,0)';g.clearRect(16,16,w-32,h-32);}
  g.fillStyle='#f2efe4';g.strokeStyle='#1a1a1a';g.lineWidth=6;g.font=`bold ${h*.7|0}px "DejaVu Sans",sans-serif`;g.textAlign='center';g.textBaseline='middle';g.fillText(n,w/2,h/2+4);});
 const ser=decal(.9,.14,(g,w,h)=>{g.clearRect(0,0,w,h);g.fillStyle='#ecebe0';g.font=`bold ${h*.8|0}px "DejaVu Sans",sans-serif`;g.textAlign='center';g.textBaseline='middle';g.fillText('T152368',w/2,h/2);});
 const P=(m,w,h,x,y,z,ry)=>{const o=new THREE.Mesh(new THREE.PlaneGeometry(w,h),m);o.position.set(x,y,z);o.rotation.y=ry;root.add(o);return o;};
 for(const s of [-1,1]){const ry=s>0?0:Math.PI;
  {const o=P(sq('7',false),.36,.36,-.62,2.02,s*.905,ry);o.rotation.x=-s*.25;}       // cuadrado rojo delante del costado
                      // matrícula
 }
 window.MARKS=root;}
// ---------- partículas (explosiones, tierra del mayal, polvo) sin estado: todo depende de t ----------
const radial=(c0,c1,soft=1)=>tex(128,128,(g,w,h)=>{const gr=g.createRadialGradient(64,64,2,64,64,62);gr.addColorStop(0,c0);gr.addColorStop(.45*soft,c1);gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.fillRect(0,0,w,h);});
const puffT=tex(128,128,(g,w,h)=>{for(let i=0;i<14;i++){const x=34+rnd()*60,y=34+rnd()*60,rr=16+rnd()*26;const gr=g.createRadialGradient(x,y,1,x,y,rr);gr.addColorStop(0,'rgba(255,255,255,.55)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.beginPath();g.arc(x,y,rr,0,7);g.fill();}});
const dirtT=tex(128,128,(g,w,h)=>{for(let i=0;i<10;i++){const x=40+rnd()*48,y=40+rnd()*48,rr=18+rnd()*22;const gr=g.createRadialGradient(x,y,1,x,y,rr);gr.addColorStop(0,'rgba(255,255,255,.9)');gr.addColorStop(.6,'rgba(255,255,255,.5)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.beginPath();g.arc(x,y,rr,0,7);g.fill();}
 for(let i=0;i<160;i++){const a=rnd()*6.28,d=rnd()*58;const v=rnd()<.6?40:200;g.fillStyle=`rgba(${v},${v*.85|0},${v*.7|0},${.3+rnd()*.4})`;g.fillRect(64+Math.cos(a)*d,64+Math.sin(a)*d,1+rnd()*2,1+rnd()*2);}});
const smokeT=tex(128,128,(g,w,h)=>{for(let i=0;i<16;i++){const x=30+rnd()*68,y=36+rnd()*60,rr=16+rnd()*26;const gr=g.createRadialGradient(x,y,1,x,y,rr);gr.addColorStop(0,'rgba(255,255,255,.7)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.beginPath();g.arc(x,y,rr,0,7);g.fill();}
 g.globalCompositeOperation='source-atop';const gr=g.createLinearGradient(0,10,0,118);gr.addColorStop(0,'rgba(255,248,235,.35)');gr.addColorStop(.5,'rgba(150,140,130,.0)');gr.addColorStop(1,'rgba(40,34,30,.75)');g.fillStyle=gr;g.fillRect(0,0,w,h);});
const TX={dirt:dirtT,smoke:smokeT,flash:radial('rgba(255,255,240,1)','rgba(255,200,80,.8)'),fire:radial('rgba(255,230,140,1)','rgba(255,110,20,.85)',1.4),puff:puffT,
 clod:tex(64,64,(g,w,h)=>{g.fillStyle='#3e2a1a';g.beginPath();for(let i=0;i<9;i++){const a=i/9*6.28,rr=18+rnd()*12;g.lineTo(32+Math.cos(a)*rr,32+Math.sin(a)*rr);}g.fill();g.fillStyle='rgba(120,90,60,.6)';g.beginPath();g.arc(26,26,8,0,7);g.fill();})};
const POOL=[];let used=0;
function sprite(){if(used>=POOL.length){const m=new THREE.SpriteMaterial({map:TX.puff,transparent:true,depthWrite:false});const s=new THREE.Sprite(m);scene.add(s);POOL.push(s);}const s=POOL[used++];s.visible=true;return s;}
let XS=1,XO=[0,0,0];   // escala de explosión (bombardeo de la colina: más grande)
function P(map,x,y,z,sc,col,op,add=false,rot=0){if(XS!==1){x=XO[0]+(x-XO[0])*XS;y=XO[1]+(y-XO[1])*XS;z=XO[2]+(z-XO[2])*XS;sc*=XS;}const s=sprite();s.material.map=map;s.material.color.set(col);s.material.opacity=op;s.material.blending=add?THREE.AdditiveBlending:THREE.NormalBlending;s.material.rotation=rot;s.position.set(x,y,z);s.scale.set(sc,sc,1);}
const xlight=new THREE.PointLight(0xffa040,0,40,1.6);scene.add(xlight);
function explosion(x,z,age,k){const y=hgt(x,z);if(age<0||age>9)return 0;
 // 1. fogonazo cortísimo y pegado al suelo
 if(age<.07)P(TX.flash,x,y+.45,z,1.4+2.6*(1-age/.07),'#ffffff',.9,true);
 const L=age<.3?Math.pow(1-age/.3,2):0;
 // 2. bola de fuego breve
 for(let i=0;i<8;i++){const h=hash(k*91+i),h2=hash(k*3+i*9);const a=age-h*.04;if(a<0||a>.34)continue;const u=a/.34,ang=h2*6.28,rr=u*(.25+h*.6);
  P(TX.fire,x+Math.cos(ang)*rr,y+.25+u*(.6+h2*1.3),z+Math.sin(ang)*rr,.8+u*1.7,'#ffffff',(1-u)*(1-u),true,h*6);}
 // 3. columna de tierra oscura: sale disparada hacia arriba, se frena y cae
 for(let i=0;i<30;i++){const h=hash(k*57+i),h2=hash(k*13+i*7),h3=hash(k*5+i*11);const a=age-h3*.1;if(a<0)continue;const life=1.5+h2*1.5;if(a>life)continue;const u=a/life;
  const vy=6+h*10,dr=2.4,yy=vy/dr*(1-Math.exp(-dr*a))-1.1*a*a;if(yy<-.2)continue;const ang=h2*6.28+i,sp=(.1+h3*.55)*(1-Math.exp(-2.5*a))*(1+a*.6);
  const c=new THREE.Color('#2e2219').lerp(new THREE.Color('#7d6b57'),ss(0,1,u));
  P(TX.dirt,x+Math.cos(ang)*sp+a*.25,y+.2+Math.max(0,yy),z+Math.sin(ang)*sp,.35+a*1.2+h*.4,c,Math.min(1,a*25)*Math.pow(1-u,1.4)*.95,false,h*6);}
 // 4. anillo de polvo que corre a ras de suelo
 for(let i=0;i<20;i++){const h=hash(k*41+i);const a=age-.03-h*.08;if(a<0||a>3.2)continue;const u=a/3.2,ang=i/20*6.283+h*.3,r=(2.2+h*1.6)*(1-Math.exp(-a*2.4));
  P(TX.puff,x+Math.cos(ang)*r+a*.3,y+.22+a*.18,z+Math.sin(ang)*r,.7+a*1.1,'#b19a78',Math.min(1,a*10)*(1-u)*(1-u)*.7,false,h*6);}
 // 5. humo con volumen (iluminado por arriba) que sube despacio y se lo lleva el viento
 for(let i=0;i<16;i++){const h=hash(k*23+i),h2=hash(k*71+i*3);const a=age-.25-h*.6;if(a<0)continue;const life=5+h2*3;if(a>life)continue;const u=a/life;
  const ang=h*6.28,r=.3+h2*.7;const c=new THREE.Color('#6f6559').lerp(new THREE.Color('#b8afa2'),ss(0,.7,u));
  P(TX.smoke,x+Math.cos(ang)*r+a*.55,y+.8+h2*1.6+a*(.45+h*.3),z+Math.sin(ang)*r+a*.2,(.9+a*(.38+h*.22)),c,Math.min(1,a*2.5)*(1-u)*(1-u)*.5,false,0);}
 // 6. terrones que vuelan y caen
 for(let i=0;i<60;i++){const h=hash(k*17+i*3),h2=hash(k*29+i*5),h3=hash(k*37+i);const a=age-h3*.05;if(a<0||a>2.6)continue;
  const sp=4+h*10,ang=h2*6.28,el=.85+h3*.6;const vx=Math.cos(ang)*Math.cos(el)*sp*.45,vz=Math.sin(ang)*Math.cos(el)*sp*.45,vy=Math.sin(el)*sp;
  let yy=y+.2+vy*a-4.9*a*a;if(yy<y)continue;P(TX.clod,x+vx*a,yy,z+vz*a,.07+h*.22,'#ffffff',1,false,h*6+a*5);}
 return L;}
function flailSpray(t,tx,spin){if(spin<.3)return;const R=INFO.rotor;const rate=90,life=1.1;const n0=Math.floor(t*rate);
 for(let j=0;j<rate*life;j++){const id=n0-j,ts=id/rate,a=t-ts;const h=hash(id*3.1),h2=hash(id*7.7),h3=hash(id*1.3);
  const x0=xAt(ts)+R.x+.2,z0=(h-.5)*2*R.halfW;const vx=(-2-h2*5),vy=3+h3*6,vz=(h2-.5)*2;const yy=.1+vy*a-4.9*a*a;if(yy<0)continue;
  P(TX.clod,x0+vx*a,hgt(x0,z0)+yy,z0+vz*a,.06+h3*.14,'#ffffff',1,false,id);}
 const r2=18,l2=3.2,m0=Math.floor(t*r2);for(let j=0;j<r2*l2;j++){const id=m0-j,ts=id/r2,a=t-ts;const h=hash(id*5.3),h2=hash(id*2.9);const x0=xAt(ts)+R.x+(h-.5)*1.2,z0=(h2-.5)*2*R.halfW;
  P(TX.puff,x0-a*1.2,hgt(x0,z0)+.3+a*.9,z0+a*.5,.8+a*1.2,'#c8aa82',(1-a/l2)*Math.min(1,a*5)*.2,false,h*6);}}
function trackDust(t,v){if(v<.1)return;const r2=10,l2=4,m0=Math.floor(t*r2);for(let j=0;j<r2*l2;j++){const id=m0-j,ts=id/r2,a=t-ts;const h=hash(id*4.1),s=id%2?1:-1;const x0=xAt(ts)-2.6*(SC.dir||1),z0=s*1.1;
 P(TX.puff,x0-a*.6*(SC.dir||1),hgt(x0,z0)+.3+a*.5,z0+s*a*.3+a*.4,.9+a*1.3,'#9c8466',(1-a/l2)*Math.min(1,a*4)*.08,false,h*6);}}
function exhaust(t,tx,k){const r2=14,l2=2.6,m0=Math.floor(t*r2);for(let j=0;j<r2*l2;j++){const id=m0-j,ts=id/r2,a=t-ts;if(a<0)continue;const h=hash(id*6.1),h2=hash(id*3.7);
 const x0=xAt(ts)-3.15*(SC.dir||1),z0=(h<.5?-.5:.5)+(h2-.5)*.2;P(TX.puff,x0-(a*.4+.3)*(SC.dir||1),hgt(x0,z0)+.75+a*.7+a*a*.1,z0+a*.35,.35+a*.9*(k>1?1.5:1),k>1?'#3a3430':'#8a8a90',(1-a/l2)*Math.min(1,a*6)*.22*k,false,h*6);}}

// ---------- etalonaje: color vivo de dibujos realistas (saturación, curva S, luces cálidas, sombras frías, viñeta) ----------
const FBT=new THREE.FramebufferTexture(W,H);
const GS=new THREE.Scene(),GC=new THREE.OrthographicCamera(-1,1,1,-1,0,1);
GS.add(new THREE.Mesh(new THREE.PlaneGeometry(2,2),new THREE.ShaderMaterial({depthTest:false,depthWrite:false,toneMapped:false,uniforms:{tD:{value:FBT},lift:{value:0}},
 vertexShader:'varying vec2 vU;void main(){vU=uv;gl_Position=vec4(position.xy,0.,1.);}',
 fragmentShader:`uniform sampler2D tD;uniform float lift;varying vec2 vU;
void main(){vec3 g=texture2D(tD,vU).rgb;float L=dot(g,vec3(.299,.587,.114));
 g+=lift*(1.-smoothstep(.0,.42,L))*(vec3(.26,.22,.17)-g*.3);L=dot(g,vec3(.299,.587,.114)); // relleno: levanta las sombras (luz que rebota del suelo)
 float mx=max(g.r,max(g.g,g.b)),mn=min(g.r,min(g.g,g.b));float sat=mx-mn;
 g=mix(vec3(L),g,1.13-.30*sat);                       // vibrance: sube lo apagado, no quema lo ya saturado
 g=mix(g,g*g*(3.-2.*g),.38);                          // curva S: más contraste
 L=dot(g,vec3(.299,.587,.114));g+=vec3(.012,.006,-.015)*smoothstep(.55,1.,L)+vec3(-.018,.0,.03)*(1.-smoothstep(.0,.4,L));
 vec2 q=(vU-.5)*vec2(1.,.62);g*=1.-.5*dot(q,q);gl_FragColor=vec4(clamp(g,0.,1.),1.);}`})));
// ---------- vida: bandada de pájaros (salen espantados con la primera explosión) y motas de polvo al sol ----------
const birdG=new THREE.BufferGeometry();birdG.setAttribute('position',new THREE.Float32BufferAttribute([0,0,0,-.18,.0,.22,-.05,0,0, 0,0,0,-.18,0,-.22,-.05,0,0, .12,0,0,-.2,0,0,-.05,.0,.02],3));birdG.computeVertexNormals();
const NB=22,birds=new THREE.InstancedMesh(birdG,new THREE.MeshBasicMaterial({color:0x2a2622,side:THREE.DoubleSide,fog:true}),NB);birds.frustumCulled=false;scene.add(birds);
const bp=new THREE.BufferGeometry(),NM=260;bp.setAttribute('position',new THREE.Float32BufferAttribute(new Float32Array(NM*3),3));
const motes=new THREE.Points(bp,new THREE.PointsMaterial({map:radial('rgba(255,250,225,1)','rgba(255,240,200,.4)'),size:.028,transparent:true,opacity:.4,depthWrite:false,blending:THREE.AdditiveBlending,color:0xfff2cc}));motes.frustumCulled=false;scene.add(motes);
const bE=new THREE.Euler(),bQ=new THREE.Quaternion(),bS=new THREE.Vector3(),bP=new THREE.Vector3(),bM=new THREE.Matrix4();
function life(t,s){
 // pájaros: vuelan en círculo sobre los árboles del fondo; al estallar la primera mina se dispersan
 const tB=(SC.spinT!=null&&SC.v>0)?tAtX(MINES[0].x-MREACH-INFO.rotor.x):1e9;const sc=Math.max(0,t-tB);
 for(let i=0;i<NB;i++){const h=hash(i*13.1),h2=hash(i*7.7),h3=hash(i*3.3);const a=t*(.25+h*.12)+h2*6.28;
  let x=8+Math.cos(a)*(9+h*5),y=9+h3*4+Math.sin(t*1.3+i)*.4,z=-26+Math.sin(a)*(5+h2*3);
  const esc=1-Math.exp(-sc*.8);x+=esc*(h-.3)*30;y+=esc*(6+h3*10);z+=esc*(-10-h2*25);
  const dir=-a+(esc>0?-.6:0);const fl=Math.sin(t*(9+h*4)+i*2);bE.set(fl*.6,dir,0);bQ.setFromEuler(bE);
  bS.set(1.4,1,1+fl*.35);bP.set(x,y,z);bM.compose(bP,bQ,bS);birds.setMatrixAt(i,bM);}birds.instanceMatrix.needsUpdate=true;
 // motas: pequeñas partículas flotando delante de la cámara (aire con vida, como en la referencia)
 const P=bp.attributes.position,cp=new THREE.Vector3(...s.p),fw=new THREE.Vector3(...s.l).sub(cp).normalize();
 for(let i=0;i<NM;i++){const h=hash(i*1.7),h2=hash(i*2.9),h3=hash(i*4.3);const d=1.2+h*7;
  const ox=((h2*8+t*(.15+h3*.2))%8)-4,oy=((h3*5+Math.sin(t*.5+i)*.3-t*.05)%5+5)%5-2.5,oz=((h*8+t*.1)%8)-4;
  P.setXYZ(i,cp.x+fw.x*d+ox,cp.y+fw.y*d+oy*.6+.2,cp.z+fw.z*d+oz);}P.needsUpdate=true;}
// ---------- guion del movimiento ----------
let SC={x0:-14,v:0,t0:0,spinT:0};let CALLE=null;
const ACC=()=>SC.acc??1.8;   // segundos que tarda en coger velocidad (nada de arrancar en seco)
const distAt=t=>{const u=Math.max(0,t-SC.t0),a=ACC();return SC.v*(u<a?u*u/(2*a):u-a/2);};
const xAt=t=>SC.x0+(SC.dir||1)*distAt(t);
const tAtX=x=>{const d=x-SC.x0,a=ACC();if(SC.v<=0)return 1e9;return SC.t0+(d<SC.v*a/2?Math.sqrt(Math.max(0,2*a*d/SC.v)):d/SC.v+a/2);};
const spinAt=t=>SC.spinT==null?0:ss(SC.spinT,SC.spinT+1.2,t);
let ready=0;
window.DES=buildDesert({scene,tex,blot,specks,STD,MAT,rnd,hash});window.CAMP=CAMP;if(++ready===2)window.DONE=true;
L.parse(B64(GCRAB),'',g=>{(async()=>INFO0)().then(info=>{INFO=info;prep(g.scene,true);TANK.add(g.scene);
 g.scene.traverse(o=>{if(/^(rueda|rodillo|motriz|tensora|rotor|antena)/.test(o.name))PARTS[o.name]=o;});buildTracks();g.scene.traverse(o=>{if(/^(brazos|rotor)/.test(o.name))o.visible=false;});addHatch(g.scene);setupTur(g.scene);
 const wr=g.scene.clone(true);const BURN=MAT.quemado;wr.traverse(o=>{if(/^(brazos|rotor)/.test(o.name))o.visible=false;if(o.isMesh){o.material=(o.material===MAT.goma)?MAT.goma:BURN;}});
 wr.traverse(o=>{if(o.name==='turpivot'){o.rotation.y=.9;o.position.y+=.15;}});
 for(const [x,z,ry] of [[57,-9,Math.PI+.15],[60,11,Math.PI-.2]]){const c=g.scene.clone(true);c.traverse(o=>{if(o.name==='antena')o.rotation.z=.05;});const G2=new THREE.Group();G2.add(c);G2.position.set(x,hgt(x,z)-.05,z);G2.rotation.y=ry;scene.add(G2);}
 const WRK=new THREE.Group();WRK.add(wr);WRK.position.set(14,hgt(14,-10.5)-.25,-10.5);WRK.rotation.set(.04,.55,.12);addMarks(g.scene);
 CALLE=buildCalle(scene,{tex,STD,hgt});window.CALLE={Y0:CALLE.Y0,X0:CALLE.X0,Z0:CALLE.Z0};const H0=window.HGT;window.HGT=(x,z)=>{if(CALLE.G.visible){const [lx,lz]=CALLE.loc(x,z);if(Math.abs(lx)<35&&Math.abs(lz)<5.6)return CALLE.Y0+(Math.abs(lz)>3.05?.16:0);}return H0?H0(x,z):hgt(x,z);};
 {const nb=new THREE.Mesh(new THREE.BoxGeometry(1.98,.74,3.88),STD({color:0xa3916c,roughness:1}));nb.position.set(51.0,hgt(50,0)+.34,0);nb.castShadow=nb.receiveShadow=true;scene.add(nb);const sl=new THREE.Mesh(new THREE.BoxGeometry(.04,.16,1.6),STD({color:0x14100c}));sl.position.set(50.0,hgt(50,0)+.6,0);scene.add(sl);} // nido: tierra con una tronera estrecha (antes un bloque negro) // parte de atrás del nido: tierra, no un bloque negro
 L.parse(B64(GCAMION),'',gt=>{prep(gt.scene,true);const isL=o=>/^lona/.test(o.name)||(o.parent&&/^lona/.test(o.parent.name));
  for(const q of (window.__TRUCKS||[])){const c=gt.scene.clone(true);c.traverse(o=>{if(!o.isMesh)return;if(q.burnt){if(isL(o))o.visible=false;else o.material=MAT.quemado;}else if(!q.ene&&(o.material===MAT.oliva||o.material===MAT.oliva2))o.material=(q.mat.__sucio||(q.mat.__sucio=Object.assign(q.mat.clone(),{color:new THREE.Color(o.material===MAT.oliva2?0x8e8c6c:0x9a9674),roughness:.8})));});
   const G=new THREE.Group();G.add(c);G.position.set(q.x,hgt(q.x,q.z)-(q.burnt?.12:0),q.z);G.rotation.set(q.burnt?-.06:0,q.ry,q.burnt?.08:0);scene.add(G);}
 if(++ready===2)window.DONE=true;});});});
const CHARS={};window.CHARS=CHARS;let MB=null,HATCH=null;window.MINES85=MINES;
// tapa de la cúpula del jefe abierta (gira hacia atrás) para que asome el comandante
let TUR=null,GUN=null,GUN0=null;
function setupTur(root){const T0=INFO.turret||[.1,0,0];TUR=new THREE.Group();TUR.name='turpivot';TUR.position.set(T0[0],0,0);root.add(TUR);const mv=[];root.children.forEach(o=>{if(/^(torreta|torreta_det|canon)$/.test(o.name))mv.push(o);});if(HATCH)mv.push(HATCH);for(const o of mv){o.position.x-=T0[0];TUR.add(o);if(o.name==='canon'){GUN=o;GUN0=o.position.clone();}}}
function sandSpray(t,k){const r2=30,l2=.75,m0=Math.floor(t*r2);for(let j=0;j<r2*l2;j++){const id=m0-j,ts=id/r2,a=t-ts;if(a<0)continue;const h=hash(id*2.3),h2=hash(id*5.9),s=id%2?1:-1;const x0=xAt(ts)-2.55*(SC.dir||1),z0=s*(1.18+(h-.5)*.3);const vy=1.4+h2*1.5,vx=.7+h*1.3;const g0=hgt(x0,z0),y=g0+.25+vy*a-4.9*a*a;if(y<g0)continue;P(TX.puff,x0-vx*a*(SC.dir||1),y,z0+s*a*.45,.06+h*.07+a*.16,h2<.5?'#b8925e':'#dcc092',.95*k*(1-a/l2),false,h*6);}}
const QM16=STD({color:0x5e4c3c,roughness:1});
window.__pick=(nx,ny)=>{const r=new THREE.Raycaster();r.setFromCamera(new THREE.Vector2(nx,ny),cam);return r.intersectObjects(scene.children,true).filter(h=>h.object.visible).slice(0,30).filter((h,i,A)=>A.findIndex(q=>q.object===h.object)===i).map(h=>{const b=new THREE.Box3().setFromObject(h.object);return [h.object.name,h.object.parent&&h.object.parent.name,h.object.geometry.type,JSON.stringify(h.object.geometry.parameters||{}).slice(0,120),h.point.toArray().map(v=>+v.toFixed(2)),b.min.toArray().map(v=>+v.toFixed(1)),b.max.toArray().map(v=>+v.toFixed(1))];});};
function xTanks(t,s){const L=window.__XT;if(!s.xt){if(L)L.forEach(o=>{o.n.visible=o.b.visible=false;});return;}
 if(!L){tizne(0);TANK.traverse(o=>{delete o.userData.m0;});window.__XT=[];for(let j=0;j<4;j++){const n=TANK.clone(true);const b=TANK.clone(true);b.traverse(o=>{if(o.isMesh&&o.material!==MAT.goma)o.material=QM16;});scene.add(n);scene.add(b);window.__XT.push({n,b});}tizne(s.tiz||0);}
 window.__XT.forEach((o,j)=>{const q=s.xt[j];if(!q){o.n.visible=o.b.visible=false;return;}const [x,z,ry,dy,tilt,burn,turY,roll,wd]=q;const g=burn?o.b:o.n;o.n.visible=!burn;o.b.visible=!!burn;
  const sl=Math.atan2(hgt(x+2.2,z)-hgt(x-2.2,z),4.4);g.position.set(x,hgt(x,z)-.005+dy,z);g.rotation.set(roll,ry,tilt-sl);
  g.traverse(c=>{if(c.name==='turpivot'){c.position.y=turY;c.rotation.x=turY*.5;c.rotation.y=.2*j-.3+turY*.9;}else if(/^(rueda|rodillo|motriz|tensora)/.test(c.name))c.rotation.z=-wd/.3;else if(c.name==='canon')c.rotation.z=burn?-.14:.03*Math.sin(t*3+j);});
  if(0){const top=new THREE.Vector3(-.4,2.6,0);g.updateMatrixWorld(true);g.localToWorld(top);for(let k=0;k<18;k++){const a=((t*.45+k/18+j*.37)%1);P(TX.puff,top.x+a*1.6+Math.sin(k*3+a*5)*.3,top.y+a*5.5,top.z+a*.8,.5+a*2.4,k%3?'#2a2622':'#45403a',(1-a)*.7,false,k+j);}
   for(let k=0;k<4;k++){const f=hash(k*7+j+Math.floor(t*12));P(TX.fire,top.x+(f-.5)*.6,top.y-.3+f*.4,top.z+(hash(k+j*3)-.5)*.6,.5+f*.5,'#ffffff',.7,true,f*6);}}});}
function addHatch(root){const g=new THREE.Group();const CU=INFO.cupola;g.position.set(CU[0]+.3,CU[1]+.01,CU[2]);const lid=new THREE.Mesh(new THREE.CylinderGeometry(.29,.29,.04,24),MAT.oliva2);lid.position.set(-.3,0,0);lid.castShadow=true;g.add(lid);
 const hd=new THREE.Mesh(new THREE.BoxGeometry(.05,.05,.18),MAT.negro);hd.position.set(-.3,.04,0);g.add(hd);root.add(g);HATCH=g;
 const hole=new THREE.Mesh(new THREE.CylinderGeometry(.24,.24,.02,24),MAT.negro);hole.visible=false;
 window.TANK85=TANK;}
// ================= V16: NUBES DE TINTA (fuego, humo, arena), TROZOS, LUZ DEL EFECTO, TIZNE =================
const NUB=(()=>{const n=4200,g=new THREE.SphereGeometry(1,20,14);const mk=mt=>{const o=new THREE.InstancedMesh(g,mt,n);o.setColorAt(0,new THREE.Color('#fff'));o.frustumCulled=false;o.visible=false;o.castShadow=false;scene.add(o);return o;};
 const vs='varying vec3 n,c;void main(){n=normalize(normalMatrix*(mat3(instanceMatrix)*normal));c=instanceColor;gl_Position=projectionMatrix*modelViewMatrix*instanceMatrix*vec4(position,1.);}';
 const fs=(a,b)=>`varying vec3 n,c;void main(){float l=dot(normalize(n),normalize(vec3(-.45,.72,.50)));vec3 q=c;q*=l>.22?vec3(1.):l>-.22?vec3(${a}):vec3(${b});gl_FragColor=vec4(q,1.);
#include <colorspace_fragment>
}`;
 const kb=c=>new THREE.ShaderMaterial({side:THREE.BackSide,uniforms:{col:{value:new THREE.Color(c)}},vertexShader:'void main(){vec4 m=modelViewMatrix*instanceMatrix*vec4(position,1.);gl_Position=projectionMatrix*m;vec4 q=projectionMatrix*(m-vec4(0.,0.,.09,0.));gl_Position.z=q.z/q.w*gl_Position.w;}',fragmentShader:`uniform vec3 col;void main(){gl_FragColor=vec4(col,1.);
#include <colorspace_fragment>
}`});
 return [mk(new THREE.ShaderMaterial({vertexShader:vs,fragmentShader:fs('.80,.70,.58','.62,.50,.42')})),mk(new THREE.ShaderMaterial({vertexShader:vs,fragmentShader:fs('.88,.70,.52','.62,.40,.32')})),mk(kb('#7a5a38')),mk(kb('#33211a'))];})();
// 0 arena clara 1 arena oscura 2 amarillo 3 naranja 4 rojo 5 humo oscuro 6 humo gris 7 humo claro 8 blanco (polvo)
const NUBC=['#e6cb9a','#c49d68','#fff0b8','#f2a044','#c4552c','#5b483f','#8a7a6c','#b5a592','#f3ead6'].map(c=>new THREE.Color(c));const _qo=new THREE.Object3D();
function nubes16(L,w=.07){const n=[0,0];(L||[]).forEach((e,i)=>{const f=e[4]>=2&&e[4]<=6?1:0,k=n[f];if(k>=1500)return;n[f]++;const o=NUB[f];_qo.position.set(e[0],e[1],e[2]);_qo.rotation.set(0,i*2.3,0);_qo.scale.setScalar(e[3]);_qo.updateMatrix();o.setMatrixAt(k,_qo.matrix);o.setColorAt(k,NUBC[e[4]]);const g=Math.min(w,e[3]*.16);_qo.scale.setScalar(e[3]+g);_qo.updateMatrix();NUB[2+f].setMatrixAt(k,_qo.matrix);});
 NUB.forEach((o,i)=>{o.count=n[i%2];o.visible=o.count>0;o.instanceMatrix.needsUpdate=true;if(o.instanceColor)o.instanceColor.needsUpdate=true;});}
// trozos: 0 chapa doblada 1 chapa tiznada 2 eslabón de cadena 3 piedra 4 casquillo 5 tablón 6 terrón grande de arena 7 lata 8 mina 9 tuerca/perno 10 tapa de caja
const TROZ=(()=>{const N=90,plate=(a,b)=>{const g=new THREE.BoxGeometry(a,.05,b,6,1,4),p=g.attributes.position;for(let j=0;j<p.count;j++){const x=p.getX(j),z=p.getZ(j);p.setY(j,p.getY(j)+.45*x*x-.3*x*z);p.setZ(j,z*(1+.3*Math.sin(x*9)));}g.computeVertexNormals();return g;};
 const rock=(r,s)=>{const g=new THREE.SphereGeometry(r,14,10),p=g.attributes.position;for(let j=0;j<p.count;j++){const x=p.getX(j)/r,y=p.getY(j)/r,z=p.getZ(j)/r,k=1+.17*Math.sin(x*3.1*s+y*2.2)+.13*Math.sin(z*3.7+x*2.1*s)+.06*Math.sin(x*9+z*8+y*7);p.setXYZ(j,x*k*r*1.12,y*k*r*.78,z*k*r);}g.computeVertexNormals();return g;};
 const link=mergeGeometries([new THREE.BoxGeometry(.13,.045,.42),new THREE.BoxGeometry(.05,.09,.42),new THREE.CylinderGeometry(.022,.022,.46,8).rotateX(Math.PI/2).translate(.075,0,0)].map(g=>g.toNonIndexed()));
 const cas=mergeGeometries([new THREE.CylinderGeometry(.028,.030,.16,14),new THREE.CylinderGeometry(.018,.027,.03,14).translate(0,.095,0),new THREE.CylinderGeometry(.034,.034,.012,14).translate(0,-.08,0)]);
 const lata=mergeGeometries([new THREE.CylinderGeometry(.05,.05,.12,16),new THREE.TorusGeometry(.05,.005,6,16).rotateX(Math.PI/2).translate(0,.058,0),new THREE.TorusGeometry(.05,.005,6,16).rotateX(Math.PI/2).translate(0,-.058,0)]);
 const nut=new THREE.CylinderGeometry(.04,.04,.03,6);
 const D=[[plate(.8,.5),MAT.oliva],[plate(.62,.42),MAT.quemado],[link,MAT.acero],[rock(.085,1),STD({color:0xb08a5e,roughness:1})],[cas,STD({color:0xc89a4a,roughness:.35,metalness:.75})],[new THREE.BoxGeometry(.9,.05,.14),MAT.madera],[rock(.26,2),STD({color:0xc29a68,roughness:1})],[lata,MAT.acero],[mineGeo,MINEMATS],[nut,MAT.acero],[new THREE.BoxGeometry(.7,.05,.5),MAT.madera]];
 return D.map(([g,m])=>{const o=new THREE.InstancedMesh(g,m,N);o.frustumCulled=false;o.castShadow=true;o.receiveShadow=true;o.visible=false;scene.add(o);return o;});})();
function trozos16(L){const n=TROZ.map(()=>0);(L||[]).forEach(e=>{const o=TROZ[e[0]],k=n[e[0]];if(k>=90)return;n[e[0]]++;_qo.position.set(e[1],e[2],e[3]);_qo.rotation.set(e[4],e[5],e[6]);_qo.scale.setScalar(e[7]||1);_qo.updateMatrix();o.setMatrixAt(k,_qo.matrix);});TROZ.forEach((o,i)=>{o.count=n[i];o.visible=n[i]>0;o.instanceMatrix.needsUpdate=true;});}
// v16: los efectos pequeños (polvo de los saltos, vapor, escape, tos, gorra que humea) también en tinta: se añaden a s.nub
function fxTinta(s,t){const L=(s.nub||[]).slice();const p=(x,y,z,r,c)=>{if(r>.008)L.push([x,y,z,r,c]);};
 for(const f of s.fx||[]){const k=f[0],x=f[1],z=f[3],a=t-f[4],sc=f[5]||1,dr=f[6]||1,y=f[2]==null?hgt(x,z)+.04+(f[7]||0):f[2];if(a<0)continue;
  if(k==='polvo'&&a<.95){const e=1-Math.exp(-a*6);for(let j=0;j<16;j++){const an=j/16*6.283+hash(j+f[4]*7)*.5,d=(.16+.66*e)*sc*(.75+hash(j*5)*.5),q=.17*sc*Math.min(1,a*18)*Math.pow(1-a/.95,.8)*(.55+hash(j*3)*.8);p(x+Math.cos(an)*d,y+q*.5+.30*e*sc*hash(j*3+f[4])**2,z+Math.sin(an)*d,q,j%3?0:1);}}
  if(k==='vapor'&&a<1.1)for(let j=0;j<44;j++){const b=a-Math.floor(j/2)*.032;if(b<0||b>.5)continue;const sd=j%2?1:-1,e=b/.5;p(x+sd*(.06+e*.30)*sc*(.85+.3*hash(j*7)),y-.10*sc+(.02+e*e*.16)*sc+(hash(j*3)-.5)*.07*sc*e,z+(hash(j*5)-.5)*.05*sc,(.012+.028*e)*sc*(1-e*e)*(.7+.6*hash(j)),j%4?8:7);}
  if(k==='escape'&&a<2.2)for(let j=0;j<16;j++){const b=a-j*.055;if(b<0||b>1.3)continue;p(x+b*.9*dr+(hash(j)-.5)*.3,y+b*1.5+b*b*.3,z+(hash(j+3)-.5)*.35,(.10+b*.42)*sc*(1-b/1.3)**.7,j%4?5:6);}
  if(k==='tos'&&a<.8)for(let j=0;j<7;j++){const b=a-j*.04;if(b<0||b>.6)continue;p(x+b*1.1*dr*(.6+hash(j)*.7),y+b*.35+(hash(j*2)-.5)*.2*b,z+(hash(j*5)-.5)*.4*b,.10*sc*Math.sin(Math.PI*Math.min(1,.15+b/.7))*(.6+.6*hash(j)),j%3?5:6);}
  if(k==='arena'&&a<.45)for(let j=0;j<5;j++){const b=a/.45;p(x+(hash(j+f[4])-.5)*.5*sc*(.3+b),y+Math.sin(b*Math.PI)*.16*sc*hash(j+1),z+(hash(j*2+f[4])-.5)*.5*sc*(.3+b),.045*sc*(1-b),j%2);}}
 if(s.humo&&INFO){const hp=new THREE.Vector3(...INFO.cupola);TANK.updateMatrixWorld(true);if(TUR){hp.x-=(INFO.turret||[.1])[0];TUR.updateMatrixWorld(true);TUR.localToWorld(hp);}else hp.applyMatrix4(TANK.matrixWorld);const a0=t-s.humo[0];if(a0>0)for(let j=0;j<22;j++){const a=((a0*.75+j/22)%1);if(a>a0*.75+.05)continue;p(hp.x+a*.35+Math.sin(j*3+a*5)*.10*(.3+a),hp.y+s.humo[1]+a*1.55,hp.z+a*.2+Math.cos(j*2+a*4)*.05,(.05+a*.20)*Math.min(1,a*9)*(1-a)**.6,j%3?6:7);}}
 return L;}
const FILL=new THREE.DirectionalLight(0xffe9cc,1.25);FILL.position.set(-14,7,9);scene.add(FILL);scene.add(FILL.target);const LUZ16=new THREE.PointLight(0xff9438,0,70,1.25);scene.add(LUZ16);const SC0=sun.color.clone(),HC0=hemi.color.clone(),HG0=hemi.groundColor.clone(),SI0=sun.intensity,_na=new THREE.Color('#ff9a50'),_nb=new THREE.Color('#ff8a3c');
function luz16(s){const k=Math.min(1,s.nar||0);sun.color.copy(SC0).lerp(_na,k*.8);hemi.color.copy(HC0).lerp(_nb,k*.85);hemi.groundColor.copy(HG0).lerp(_nb,k*.8);sun.intensity=SI0*(1-.35*k);LUZ16.intensity=s.luz||0;if(s.luzp)LUZ16.position.set(...s.luzp);}
const TIZ=new Map();function tizne(k){if(!TANK)return;TANK.traverse(o=>{if(!o.isMesh||o.isInstancedMesh)return;if(!o.userData.m0){if(!k)return;o.userData.m0=o.material;}const m0=o.userData.m0;if(Array.isArray(m0)||!m0||!m0.color)return;if(!k){o.material=m0;return;}let q=TIZ.get(m0);if(!q){q=m0.clone();q.onBeforeCompile=m0.onBeforeCompile;q.userData.c0=m0.color.clone();TIZ.set(m0,q);}q.color.copy(q.userData.c0).lerp(new THREE.Color('#5a4632'),.75*k);o.material=q;});}
// ---------- SHOT ----------
window.SHOT=s=>{const t=s.t||0;window.DES&&DES.update(t);MB=s.mb||null;HATCH&&(HATCH.visible=s.hatch!=null,HATCH.rotation.z=s.hatch??-2.5);if(CALLE)CALLE.G.visible=!!s.calle;{const f=s.fill??0;hemi.intensity=.95+f*.3;GS.children[0].material.uniforms.lift.value=f*.45;}WIND.value=t+(s.windT||0);if(s.sc)SC=Object.assign({x0:-14,v:0,t0:0,spinT:null},s.sc);used=0;POOL.forEach(p=>p.visible=false);
 if(s.sun)SUNDIR=new THREE.Vector3(...s.sun).normalize();skyU.sunDir.value.copy(SUNDIR);
 const tx=xAt(t),dist=tx-SC.x0,spin=spinAt(t),rx=tx+INFO.rotor.x;
 TANK.position.set(tx,hgt(tx,0)-.005,0);
 // suspensión con peso: terreno + aceleración (se encabrita y rebota) + sacudidas de cada mina + vibración del motor
 const moving=SC.v>0,u0=t-SC.t0,a0=ACC();
 let pitch=Math.atan2(hgt(tx+2.2,0)-hgt(tx-2.2,0),4.4),roll=Math.atan2(hgt(tx,1.1)-hgt(tx,-1.1),2.2)*.8,heave=0,jolt=0;
 if(moving&&u0>0){pitch+=u0<a0?.018*Math.sin(Math.PI*u0/a0):-.007*Math.exp(-(u0-a0)/.5)*Math.sin((u0-a0)*7);}
 for(const m of MINES){if(m.off||!moving||SC.spinT==null||SC.cleared)continue;const te=tAtX(m.x-MREACH-INFO.rotor.x);const a=t-te;if(a<0||a>2.5||te<SC.spinT)continue;
  const j=Math.exp(-a/.38)*Math.sin(a*13+.4);jolt+=j;pitch+=.028*j;heave+=.05*Math.exp(-a/.3)*Math.sin(a*11);roll+=.012*j*(m.z>0?1:-1);}
 const vib=moving?.006:.0025;pitch+=Math.sin(t*23)*vib*.3+Math.sin(t*1.7)*.003*(moving?1:0)+Math.sin(t*5.3+hash(Math.floor(tx*2)))*.002*(moving?1:0);
 roll+=Math.sin(t*2.9+1)*.004*(moving?1:0)+Math.sin(t*19)*vib*.2;
 TANK.rotation.set(roll+(SC.roll||0),(SC.dir===-1?Math.PI:0)+(SC.ry||0)+Math.sin(t*.7)*.004*(moving?1:0),pitch*(SC.dir||1)+(SC.tilt||0));TANK.position.y+=SC.dy||0;TANK.position.y+=Math.sin(t*31)*vib+heave;
 if(PARTS.antena){const sw=Math.sin(t*6.5)*.02+jolt*.22+(moving&&u0>0&&u0<a0+1.5?-.12*Math.exp(-Math.max(0,u0-.2)/.9)*Math.cos(u0*6):0)+Math.sin(t*2.1)*.03;
  PARTS.antena.rotation.set(Math.sin(t*4.1+1)*.03+jolt*.05,0,sw);}
 exhaust(t,tx,SC.exk!=null?SC.exk:(moving?Math.min(1,u0/a0+.3):.25));
 let integ=0;if(SC.spinT!=null)for(let u=SC.spinT;u<t;u+=.01)integ+=spinAt(u)*.01;
 Object.entries(PARTS).forEach(([n,o])=>{if(n==='antena')return;if(n==='rotor'){o.rotation.z=-(s.rotA??0)-5.8*integ;return;}
  const rr=n.startsWith('rueda')?INFO.track.wheelR:n.startsWith('rodillo')?INFO.track.rollR:n.startsWith('motriz')?INFO.track.sprocket[2]*.86:INFO.track.idler[2];o.rotation.z=-dist/(rr+.03);});
 updTracks(dist);
 if(TUR){TUR.rotation.y=SC.tur||0;TUR.position.y=SC.turY||0;TUR.rotation.x=(SC.turY||0)*.3;TUR.rotation.z=-(SC.turY||0)*.15;}if(GUN){GUN.rotation.z=SC.gun||0;GUN.position.x=GUN0.x-(SC.rec||0);}
 {const fk=SC.faro??1;if(fk>0){TANK.updateMatrixWorld(true);for(const z of[-1.08,1.08]){const p=new THREE.Vector3(2.53,1.38,z);TANK.localToWorld(p);P(TX.flash,p.x,p.y,p.z,.34*fk,'#ffe9a8',.8*fk,true,z);P(TX.flash,p.x,p.y,p.z,.15*fk,'#ffffff',fk,true,-z);}}}
 if(SC.sand>0)sandSpray(t,SC.sand);
 nubes16(fxTinta(s,t),s.nubw);trozos16(s.trz);luz16(s);tizne(s.tiz||0);xTanks(t,s);if(window.__SILLAS){window.__SILLAS.visible=!!s.sillas;window.__SILLAS.position.y=s.silY||0;}if(window.__LETG){const L=window.__LETG;L.visible=!!s.let;if(s.let){L.position.y=L.userData.y+s.let[0];L.rotation.y=L.userData.r+s.let[1];}}if(window.__LET)window.__LET(s.letrero||0);

 setLane(spin>.3?rx+.3:LANE0);
 // hierba aplastada en el pasillo
 for(const [i,x,M0] of LANE){if(spin>.3&&x<rx+.4){tmpM.makeScale(0,0,0);grass.setMatrixAt(i,tmpM);}else grass.setMatrixAt(i,M0);}grass.instanceMatrix.needsUpdate=true;
 // minas: visibles hasta que explotan
 let LI=0,lx=0,lz=0;const Z=tmpS.set(0,0,0).clone();
 MINES.forEach((m,k)=>{let te=(spin>.3&&!m.off)?tAtX(m.x-MREACH-INFO.rotor.x):1e9;const mb=(MB||[]).find(q=>q[0]===k);if(mb)te=mb[1];let exploded=(!m.off&&SC.v>0&&t>=te&&te>=(SC.spinT??1e9))||(!!mb&&t>=mb[1]);if(SC.cleared&&!m.off){exploded=true;te=-100;}const g0=hgt(m.x,m.z)+(((s.minas||[]).find(q=>q[0]===k)||[0,0])[1]);
  tmpQ.setFromEuler(mineE.set(m.tx,m.ry,m.tz));const sc=m.vis?2.0:(m.off?1.1:1.3);
  // Teller visible (las del pasillo enteras a la vista; las del campo, más hundidas)
  const isT=m.type===0&&!exploded;tmpP.set(m.x,g0+(m.off&&!m.vis?.0:.045)-((s.hunde&&s.hunde[0]===k)?s.hunde[1]:0),m.z);tmpM.compose(tmpP,tmpQ,isT?tmpS.set(sc,sc,sc):Z);mineMesh.setMatrixAt(k,tmpM);
  tmpP.set(m.x,g0,m.z);tmpM.compose(tmpP,tmpQ,isT?(m.vis?tmpS.set(sc*.8,sc*.55,sc*.8):tmpS.set(sc,sc*(m.off?1.25:1),sc)):Z);moundMesh.setMatrixAt(k,tmpM);
  const isS=m.type===1&&!exploded;tmpM.compose(tmpP,tmpQ,isS?tmpS.set(1,1,1):Z);moundS.setMatrixAt(k,tmpM);tmpP.y+=.0;sMesh.setMatrixAt(k,tmpM);
  const ag=exploded?t-te:-1;const cs=ag>0?2.4*ss(0,.18,ag):0;tmpP.set(m.x,g0+.035,m.z);tmpM.compose(tmpP,tmpQ.setFromEuler(mineE.set(0,m.ry,0)),cs>0?tmpS.set(cs,1,cs):Z);scorchMesh.setMatrixAt(k,tmpM);
  if(exploded&&!(mb&&mb[2])){const li=explosion(m.x,m.z,t-te,k+1);if(li>LI){LI=li;lx=m.x;lz=m.z;}}});
 [mineMesh,moundMesh,moundS,sMesh].forEach(o=>o.instanceMatrix.needsUpdate=true);
 for(let i=0;i<8;i++){const b=(s.boom||[])[i];const ag=b?t-b[2]:-1;const cs=ag>0?2.6*ss(0,.18,ag):0;if(b)tmpP.set(b[0],hgt(b[0],b[1])+.035,b[1]);tmpM.compose(tmpP,tmpQ.identity(),cs>0?tmpS.set(cs,1,cs):Z);scorchMesh.setMatrixAt(NT+i,tmpM);}
 scorchMesh.instanceMatrix.needsUpdate=true;
 xlight.intensity=LI*120;xlight.position.set(lx,hgt(lx,lz)+1.5,lz);
 (s.boom||[]).forEach((b,i)=>{if(b[4])return;XS=b[3]||1;XO=[b[0],hgt(b[0],b[1]),b[1]];const li=explosion(b[0],b[1],t-b[2],100+i);XS=1;if(li>LI){LI=li;xlight.intensity=li*70;xlight.position.set(b[0],hgt(b[0],b[1])+1.5,b[1]);}});
 flailSpray(t,tx,spin);trackDust(t,SC.v);if(s.fx)for(const f of s.fx){const k=f[0],x=f[1],z=f[3],t0=f[4],sc=f[5]||1,dr=f[6]||1,y=f[2]==null?hgt(x,z)+.04+(f[7]||0):f[2],a=t-t0;if(a<0)continue;if(0){for(let j=0;j<22;j++){const an=j/22*6.283+hash(j+t0*7)*.6,rr=(.12+Math.sqrt(a)*.9)*sc*(.7+hash(j*5)*.5);for(let q=0;q<2;q++)P(TX.puff,x+Math.cos(an)*rr,y+.08+a*.4*sc+hash(j*3+t0)*.15*sc,z+Math.sin(an)*rr*.8,(.35+a*.8)*sc*(1-q*.35),j%3?'#9a7448':'#f0dcb4',Math.min(1,a*8)*(1-a/1.2),false,j+q);}}if(0){for(let j=0;j<8;j++){const b=a-j*.07;if(b<0||b>1)continue;const sd=j%2?1:-1;for(let q=0;q<4;q++)P(TX.puff,x+sd*(.18+b*.45)*sc,y+b*.9*sc,z,(.18+b*.5)*sc*(1-q*.18),q%2?'#ffffff':'#dfe6ee',Math.min(1,b*6)*(1-b),false,j+q);}}if(0){for(let j=0;j<14;j++){const b=a-j*.05;if(b<0||b>1.8)continue;P(TX.puff,x+b*.7*dr+(hash(j)-.5)*.3,y+b*1.3+b*b*.3,z+(hash(j+3)-.5)*.4,(.25+b*1.0)*sc,'#2c2824',(1-b/1.8)*.75,false,j);}}if(0){for(let j=0;j<5;j++){const b=a-j*.06;if(b<0)continue;P(TX.puff,x+b*.5*dr,y+b*.3,z,(.06+b*.25)*sc,'#2a2622',(1-b)*.8,false,j);}}if(k==='brillo'&&a<.7){const e=Math.sin(a/.7*Math.PI);P(TX.flash,x,y,z,sc*(.3+e*1.4),'#fff4c8',e,true,a*4);P(TX.flash,x,y,z,sc*(.15+e*.5),'#ffffff',e,true,-a*3);}if(0){for(let j=0;j<6;j++){const b=a*2;P(TX.puff,x+(hash(j+t0)-.5)*.3*sc,y+Math.sin(b*Math.PI)*.08*sc,z+(hash(j*2+t0)-.5)*.3*sc,.05*sc,'#c8a878',(1-b)*.8,false,j);}}}if(s.rueda&&TANK){const a=t-s.rueda[0];if(!window.__RW){let src=null;TANK.traverse(o=>{if(!src&&/^rueda_2/.test(o.name))src=o;});if(!src)TANK.traverse(o=>{if(!src&&/^rueda_/.test(o.name))src=o;});if(src){TANK.updateMatrixWorld(true);const W=src.clone(true);const pw=new THREE.Vector3(),qw=new THREE.Quaternion(),sw=new THREE.Vector3();src.matrixWorld.decompose(pw,qw,sw);W.position.copy(pw);W.quaternion.copy(qw);W.scale.copy(sw);scene.add(W);window.__RW={W,src,p0:pw.clone(),q0:qw.clone()};}}const RW=window.__RW;if(RW){RW.src.visible=a<0;RW.W.visible=a>=0;if(a>=0){const g=hgt(RW.p0.x,RW.p0.z);const air=a<.95?Math.max(0,4.6*a-4.9*a*a):Math.abs(Math.sin((a-.95)*5))*.25*Math.exp(-(a-.95)*2.2);const d=3.2*(1-Math.exp(-a*.55))/.55;const fall=Math.min(1,Math.max(0,(a-3.2)/.5));RW.W.position.set(RW.p0.x-d*.75,g+.31*(1-fall*.75)+air,RW.p0.z+.4+d*.65);RW.W.quaternion.copy(RW.q0);RW.W.rotateY(-.7);RW.W.rotateZ(d/.31*(1-fall*.2));RW.W.rotateX(fall*1.45+Math.sin(a*7)*.15*(1-fall)*Math.min(1,a));}}}if(0){const a0=0,hp={};for(let j=0;j<16;j++){const a=((a0*.9+j/16)%1);P(TX.puff,hp.x+a*.5+Math.sin(j*3+a*4)*.12,hp.y+s.humo[1]+a*1.7,hp.z+a*.3,.18+a*.8,'#4a4642',(1-a)*.55*Math.min(1,a0*2),false,j);}}
 // personajes
 Object.values(CHARS).forEach(c=>c.root.visible=false);
 (s.chars||[]).forEach(d=>{const key=d.id||d.who;let c=CHARS[key];if(!c){c=CHARS[key]=makeChar(CAST83[d.who]);c.root.traverse(o=>{if(o.isMesh&&!o.userData.ink){o.castShadow=true;o.receiveShadow=true;}});scene.add(c.root);}
  c.root.visible=true;const [x,z]=d.pos;c.root.position.set(x,(d.y??hgt(x,z))-.0,z);c.root.rotation.set(0,d.ry||0,0);c.root.scale.setScalar(d.sc||1);
  c.pose(d.pose||'idle',(d.poseT??t),d.o||{});const f=d.face||{expr:'neutral'};const fk=JSON.stringify(f);if(c.face!==fk){c.setFace(f);c.face=fk;}});
 // cámara (con temblor)
 {const cx=s.p[0],cz=s.p[2];for(const [i,x,z,M0] of NEAR){grass.setMatrixAt(i,M0);}NEAR.length=0;for(let i=0;i<NG;i++){grass.getMatrixAt(i,tmpM);tmpP.setFromMatrixPosition(tmpM);const d=Math.hypot(tmpP.x-cx,tmpP.z-cz);if(d<2.2&&tmpM.elements[0]!==0){NEAR.push([i,0,0,tmpM.clone()]);const k=Math.max(0,(d-1.0)/1.2);tmpM.scale(tmpS.set(1,k,1));grass.setMatrixAt(i,tmpM);}}grass.instanceMatrix.needsUpdate=true;}
 const sh=(s.shake||0)+LI*.25;const hd=s.hand??.035,hn=(f,o)=>Math.sin(t*f+o)+.5*Math.sin(t*f*2.13+o*1.7)+.25*Math.sin(t*f*4.7+o*.3);
 cam.position.set(s.p[0]+hn(.9,1)*hd,s.p[1]+hn(1.1,2)*hd*.7,s.p[2]+hn(.8,3)*hd);cam.position.x+=Math.sin(t*61)*sh*.05;cam.position.y+=Math.sin(t*47+1)*sh*.05;cam.lookAt(s.l[0]+hn(.7,4)*hd*1.4,s.l[1]+hn(.95,5)*hd,s.l[2]+hn(.75,6)*hd*1.4);cam.fov=(s.fov||40)-LI*2.5;cam.updateProjectionMatrix();
 for(let i=0;i<used;i++){const sp=POOL[i],d=sp.position.distanceTo(cam.position)-sp.scale.x*.5;sp.material.opacity*=ss(.8,5,d);}   // humo/tierra que se acerca a la cámara: se desvanece (no tapa el plano)
 sky.position.copy(cam.position);CLOUDS.forEach(([c,p0])=>c.position.x=p0.x+t*4);life(t,s);
 const L0=new THREE.Vector3(...s.l);sun.position.copy(L0).addScaledVector(SUNDIR,120);sun.target.position.copy(L0);sun.target.updateMatrixWorld();
 cam.updateMatrixWorld();let depth=null;
 // profundidad de la escena (para que los personajes 2D queden DETRÁS de lo que tienen delante: hierba, sacos, tanque…)
 if(s.depth){const vis=POOL.map(p=>p.visible);POOL.forEach(p=>p.visible=false);const mv=motes.visible,bv=birds.visible;motes.visible=false;birds.visible=false;sky.visible=false;
  r.setRenderTarget(DRT);r.render(scene,cam);r.setRenderTarget(null);DQ.material.uniforms.cn.value=cam.near;DQ.material.uniforms.cf.value=cam.far;r.render(DS,GC);
  depth=r.domElement.toDataURL('image/png');POOL.forEach((p,i)=>p.visible=vis[i]);motes.visible=mv;birds.visible=bv;sky.visible=true;}
 r.render(scene,cam);r.copyFramebufferToTexture(FBT);r.render(GS,GC);
 const hp=new THREE.Vector3(...INFO.cupola);TANK.updateMatrixWorld(true);if(TUR){hp.x-=(INFO.turret||[.1])[0];TUR.updateMatrixWorld(true);TUR.localToWorld(hp);}else hp.applyMatrix4(TANK.matrixWorld);
 return {hatchW:hp.toArray(),img:r.domElement.toDataURL('image/jpeg',.92),depth,sun:SUNDIR.toArray(),cam:{m:cam.matrixWorldInverse.toArray(),pr:cam.projectionMatrix.toArray()},tx};};
// distancia (z de vista, metros) codificada en RGB de 24 bits: d = (R*65536+G*256+B)/16777215*400
const DRT=new THREE.WebGLRenderTarget(W,H,{depthTexture:new THREE.DepthTexture(W,H,THREE.UnsignedIntType)});
const DS=new THREE.Scene();const DQ=new THREE.Mesh(new THREE.PlaneGeometry(2,2),new THREE.ShaderMaterial({depthTest:false,depthWrite:false,toneMapped:false,uniforms:{tD:{value:DRT.depthTexture},cn:{value:.05},cf:{value:1200}},
 vertexShader:'varying vec2 vU;void main(){vU=uv;gl_Position=vec4(position.xy,0.,1.);}',
 fragmentShader:`#include <packing>
uniform sampler2D tD;uniform float cn,cf;varying vec2 vU;
void main(){float z=texture2D(tD,vU).x;float d=z>=1.?400.:-perspectiveDepthToViewZ(z,cn,cf);float v=clamp(d/400.,0.,1.)*16777215.;
 float R=floor(v/65536.),G=floor((v-R*65536.)/256.),B=v-R*65536.-G*256.;gl_FragColor=vec4(R/255.,G/255.,B/255.,1.);}`}));DS.add(DQ);
