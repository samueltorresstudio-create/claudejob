// scene100.js — NO CABE (técnica del 94; el mundo está en escenario100.js); SHOT devuelve además profundidad y sol (para DRAW2).
// Antes: scene82.js v3 — trinchera de dibujo animado (Blender → GLB). Toon de 3 tonos + contorno de tinta + cielo pintado con nubes,
// humo a lo lejos y tres ambientes: 'dia' (azul con nubes), 'tarde' (atardecer rosa-naranja) y 'noche' (luna, farolillos y vela).
import * as THREE from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {mergeVertices} from 'three/addons/utils/BufferGeometryUtils.js';
import {construir} from './escenario100.js';
const INFO86={};window.FLAG_POS=[0,0,0];window.FLAG_ROT=0;
const W=1080,H=1920;
const r=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});r.setPixelRatio(1);r.setSize(W,H);r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFSoftShadowMap;
r.toneMapping=THREE.NoToneMapping;r.outputColorSpace=THREE.SRGBColorSpace;document.body.appendChild(r.domElement);
const scene=new THREE.Scene();window.__SCENE=scene;window.__THREE=THREE;const cam=new THREE.PerspectiveCamera(40,W/H,.05,900);
const rnd=(()=>{let s=86;return()=>(s=(s*16807)%2147483647)/2147483647;})();
function tex(w,h,draw,rep=1){const c=document.createElement('canvas');c.width=w;c.height=h;draw(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=8;t.userData.rep=rep;return t;}
const blot=(g,w,h,n,cols,r0,r1,a=.25)=>{for(let i=0;i<n;i++){g.globalAlpha=a*(.4+.6*rnd());g.fillStyle=cols[i%cols.length];g.beginPath();g.ellipse(rnd()*w,rnd()*h,r0+rnd()*(r1-r0),(r0+rnd()*(r1-r0))*(.5+rnd()*.5),rnd()*3,0,7);g.fill();}g.globalAlpha=1;};
const grain=(g,w,h,n,cols,vert,a=.5)=>{for(let i=0;i<n;i++){g.strokeStyle=cols[i%cols.length];g.globalAlpha=a*(.5+.5*rnd());g.lineWidth=1.5+rnd()*3;const p=rnd()*(vert?w:h);g.beginPath();
  if(vert){g.moveTo(p,0);g.bezierCurveTo(p+rnd()*14-7,h*.3,p+rnd()*14-7,h*.7,p+rnd()*8-4,h);}else{g.moveTo(0,p);g.bezierCurveTo(w*.3,p+rnd()*14-7,w*.7,p+rnd()*14-7,w,p+rnd()*8-4);}g.stroke();}g.globalAlpha=1;};
// texturas limpias de dibujo animado: color base cálido + vetas suaves, nada de ruido sucio
const T={
 plank:tex(512,512,(g,w,h)=>{g.fillStyle='#c98a48';g.fillRect(0,0,w,h);grain(g,w,h,26,['#a8692f','#dfa262','#b47538'],false,.45);for(let i=0;i<5;i++){g.fillStyle='#8a5226';g.globalAlpha=.7;g.beginPath();g.ellipse(rnd()*w,rnd()*h,9,5,0,0,7);g.fill();}g.globalAlpha=1;},.5),
 post:tex(256,256,(g,w,h)=>{g.fillStyle='#93603a';g.fillRect(0,0,w,h);grain(g,w,h,22,['#744626','#b07a4e'],true,.5);},1),
 duck:tex(256,256,(g,w,h)=>{g.fillStyle='#c29262';g.fillRect(0,0,w,h);grain(g,w,h,16,['#9c6c40','#dcae7c'],false,.45);},1),
 sandbag:tex(256,256,(g,w,h)=>{g.fillStyle='#e6d3a2';g.fillRect(0,0,w,h);g.globalAlpha=.12;for(let y=0;y<h;y+=6){g.fillStyle='#b8a070';g.fillRect(0,y,w,2);}g.globalAlpha=1;blot(g,w,h,18,['#cdb684','#f2e4bc'],14,46,.35);},1.4),
 sandbag2:tex(256,256,(g,w,h)=>{g.fillStyle='#d2bc8a';g.fillRect(0,0,w,h);g.globalAlpha=.12;for(let y=0;y<h;y+=6){g.fillStyle='#a08a5c';g.fillRect(0,y,w,2);}g.globalAlpha=1;blot(g,w,h,18,['#b9a274','#e2d0a2'],14,46,.35);},1.4),
 grass:tex(512,512,(g,w,h)=>{g.fillStyle='#93a456';g.fillRect(0,0,w,h);blot(g,w,h,40,['#86984c','#a6b064','#a89a5c'],20,70,.35);for(let i=0;i<420;i++){g.strokeStyle=rnd()<.4?'#76883e':(rnd()<.5?'#b0b46a':'#a08a50');g.globalAlpha=.55;g.lineWidth=2;const x=rnd()*w,y=rnd()*h;g.beginPath();g.moveTo(x,y);g.lineTo(x+rnd()*6-3,y-8-rnd()*8);g.stroke();}g.globalAlpha=1;},.18),
 dirt:tex(512,512,(g,w,h)=>{g.fillStyle='#a68a5c';g.fillRect(0,0,w,h);blot(g,w,h,50,['#987c50','#b49a68','#8e9050'],16,60,.35);for(let i=0;i<160;i++){g.strokeStyle=rnd()<.5?'#86984c':'#a0a45e';g.globalAlpha=.5;g.lineWidth=2;const x=rnd()*w,y=rnd()*h;g.beginPath();g.moveTo(x,y);g.lineTo(x+rnd()*6-3,y-6-rnd()*6);g.stroke();}g.globalAlpha=1;for(let i=0;i<120;i++){g.fillStyle=rnd()<.5?'#8a5a34':'#d8a676';g.globalAlpha=.6;g.beginPath();g.ellipse(rnd()*w,rnd()*h,2+rnd()*4,2+rnd()*3,0,0,7);g.fill();}g.globalAlpha=1;},.22),
 mudwall:tex(256,256,(g,w,h)=>{g.fillStyle='#9a6a42';g.fillRect(0,0,w,h);blot(g,w,h,30,['#86593a','#ab7a4e'],12,40,.4);},.5),
 crate:tex(256,256,(g,w,h)=>{g.fillStyle='#cf9c5c';g.fillRect(0,0,w,h);for(let i=0;i<4;i++){g.fillStyle=i%2?'#c2904f':'#d6a666';g.fillRect(0,i*h/4,w,h/4-4);}g.strokeStyle='#8a5a2c';g.lineWidth=14;g.strokeRect(7,7,w-14,h-14);g.fillStyle='#6a4020';g.font='bold 30px sans-serif';g.fillText('S.A.A.',80,140);},1.5),
 tree:tex(256,256,(g,w,h)=>{g.fillStyle='#7d5538';g.fillRect(0,0,w,h);grain(g,w,h,30,['#5e3e26','#9a6e4c'],true,.55);},1),
 canvas:tex(256,256,(g,w,h)=>{g.fillStyle='#b4a478';g.fillRect(0,0,w,h);blot(g,w,h,20,['#9c8c62','#c8b88a'],16,50,.4);},1),
 chalk:tex(256,256,(g,w,h)=>{g.fillStyle='#e9e2cf';g.fillRect(0,0,w,h);blot(g,w,h,26,['#d8cfb8','#f4eedc','#cfc4a8'],10,40,.45);for(let i=0;i<60;i++){g.fillStyle='#b8ab8c';g.globalAlpha=.5;g.beginPath();g.ellipse(rnd()*w,rnd()*h,2+rnd()*5,1+rnd()*3,0,0,7);g.fill();}g.globalAlpha=1;},.6),
 wicker:tex(256,256,(g,w,h)=>{g.fillStyle='#a8784a';g.fillRect(0,0,w,h);grain(g,w,h,14,['#8a5e36','#c89862'],false,.5);},2),
 blanket:tex(256,256,(g,w,h)=>{g.fillStyle='#7a5a44';g.fillRect(0,0,w,h);g.fillStyle='#a8343a';for(let y=30;y<h;y+=90){g.fillRect(0,y,w,10);}g.fillStyle='#e8d8b0';for(let y=48;y<h;y+=90){g.fillRect(0,y,w,4);}},1.4),
 floor:tex(512,512,(g,w,h)=>{g.fillStyle='#a8683a';g.fillRect(0,0,w,h);for(let i=0;i<8;i++){g.fillStyle=i%2?'#9a5c30':'#b4733f';g.fillRect(i*w/8,0,w/8-3,h);}grain(g,w,h,30,['#8a4e26','#c4824a'],true,.35);},.8),
 wallp:tex(256,256,(g,w,h)=>{g.fillStyle='#e8d8a8';g.fillRect(0,0,w,h);for(let x=0;x<w;x+=64){g.fillStyle='#d4bf88';g.fillRect(x,0,26,h);}for(let y=20;y<h;y+=64)for(let x=45;x<w;x+=64){g.fillStyle='#b8505a';g.beginPath();g.arc(x,y,6,0,7);g.fill();g.fillStyle='#6a8a4a';g.fillRect(x-1,y+6,2,10);}},1.2),
 door:tex(256,256,(g,w,h)=>{g.fillStyle='#7a3e22';g.fillRect(0,0,w,h);grain(g,w,h,24,['#5e2c16','#98502e'],true,.45);},1.2),
 wall:tex(256,256,(g,w,h)=>{g.fillStyle='#f0e2c4';g.fillRect(0,0,w,h);blot(g,w,h,14,['#dccaa4'],14,40,.4);},.5),
};
const MAT={
 plank:{map:T.plank},post:{map:T.post},duck:{map:T.duck},sandbag:{map:T.sandbag},sandbag2:{map:T.sandbag2},grass:{map:T.grass},dirt:{map:T.dirt},mudwall:{map:T.mudwall},
 crate:{map:T.crate},tree:{map:T.tree},canvas:{map:T.canvas},wall:{map:T.wall},chalk:{map:T.chalk},wicker:{map:T.wicker},blanket:{map:T.blanket},floor:{map:T.floor},wallp:{map:T.wallp},door:{map:T.door},coat:{map:T.canvas,color:0x8a8468},
 stake:{color:0x7a5232},iron:{color:0x3e3c3a},birch:{color:0xf0ece2},leafy:{color:0xf2c232},leafo:{color:0xe88a2a},leafr:{color:0xc8442a},leafg:{color:0xa8a83a},
 steel:{color:0x6a7078},plate:{color:0x5d6450},camo1:{color:0x7c6e4a},camo2:{color:0x3f4b35},camo3:{color:0x66603f},lead:{color:0xdcdfe2},steel2:{color:0xc8ccd0},rifle:{color:0x2e2c2c},riflew:{color:0x8a4e26},rope:{color:0xd8c08a},cord:{color:0xf4ecd0},stove:{color:0x2a2624},phone:{color:0x5a4a30},
 eye:{color:0x0a0808},doorf:{color:0x8e4a2a},brass:{color:0xd8b048},peep:{color:0xfff4c0,emissive:0xffeaa0,emissiveIntensity:1.2},rug:{color:0x8a2a32},frame:{color:0x5a3018},paint:{color:0x6a9ac0},
 lamp:{color:0xf4e8c0},sign1:{color:0xe8d8b0},sign2:{color:0xe8d8b0},sign3:{color:0xe8d8b0},sign4:{color:0xe8d8b0},sock:{color:0xc8c0b0},sock2:{color:0x8a4a3a},sackm:{color:0xd8c8a0},flagE:{color:0x2a2a2a},shade:{color:0xf0d890,emissive:0x8a6a20,emissiveIntensity:.6},curtain:{color:0x4a6a8a},glass:{color:0xd8eef8,emissive:0x8ab0d0,emissiveIntensity:.5},pillow:{color:0xf4f0e6},ceil:{color:0xf2e6cc},wains:{color:0x7a4426},clockf:{color:0xfaf6e8},vase:{color:0x3a6aa8},shoe:{color:0x3a2416},dmat:{color:0x9a7a48},photo:{color:0xc8a878},mirror:{color:0xbcd8e4,emissive:0x5a7a8a,emissiveIntensity:.35},cat:{color:0xe08a3a},book1:{color:0x8a2a2a},book2:{color:0x2a5a3a},book3:{color:0xc8a040},mug:{color:0xe8e0d0},jar:{color:0xa86a3a},
 rust:{color:0xa05c34},metal:{color:0x5c6068},tin:{color:0xa4a49c},water:{color:0x6a9cc0},dark:{color:0x1c1410},wire:{color:0x2a2420},
 candle:{color:0xf6ecd2,emissive:0x6a4010,emissiveIntensity:.5},flame:{color:0xffe090,emissive:0xffb040,emissiveIntensity:2.5},
 tuft:{color:0x6aa83c},leaf:{color:0x78b844},leaf2:{color:0x5e9c36},hill:{color:0x8fc05c},hill2:{color:0xa9c96c},poppy:{color:0xe8342a},
 roof:{color:0xc8573a},balloon:{color:0xd8c696},flagb:{color:0x2a4ea8},net:{color:0x7a7444,side:THREE.DoubleSide},barb:{color:0x6c6660},leafd:{color:0xc4893a},leafb:{color:0x8e6236},stone:{color:0xa49c8e},flagw:{color:0xf4f4f0},flagr:{color:0xd8302a}};
const NOINK=/^(tela|alambradas|campo|nomansland|behind|colinas|matas|tallos|amapolas|charcos|cables|llama|farol_luz|hojas|cuerda|mimbre|mirilla_luz|ojo_|nido_red)/;   // v8: la red es una sola cara: su contorno salía como una lona NEGRA vista de lado
const NOSHADOW=/^(techo|nido_red|campo|nomansland|behind|colinas|charcos|cables|hojas|ojo_|mirilla_luz)/;
const gm=new Uint8Array([90,90,90,255,175,175,175,255,255,255,255,255]);const GRAD=new THREE.DataTexture(gm,3,1,THREE.RGBAFormat);GRAD.minFilter=GRAD.magFilter=THREE.NearestFilter;GRAD.needsUpdate=true;
function boxUV(geo,rep){const p=geo.attributes.position,n=geo.attributes.normal,uv=new Float32Array(p.count*2);for(let i=0;i<p.count;i++){const ax=Math.abs(n.getX(i)),ay=Math.abs(n.getY(i)),az=Math.abs(n.getZ(i));let u,v;
 if(ay>=ax&&ay>=az){u=p.getX(i);v=p.getZ(i);}else if(ax>=az){u=p.getZ(i);v=p.getY(i);}else{u=p.getX(i);v=p.getY(i);}uv[i*2]=u*rep;uv[i*2+1]=v*rep;}geo.setAttribute('uv',new THREE.BufferAttribute(uv,2));}
// ---------- luces ----------
const hemi=new THREE.HemisphereLight(0xd6e8ff,0x8a6a4a,1.2);scene.add(hemi);
const sun=new THREE.DirectionalLight(0xfff0d8,2.2);sun.castShadow=true;sun.shadow.mapSize.set(4096,4096);Object.assign(sun.shadow.camera,{left:-22,right:22,top:22,bottom:-22,near:1,far:160});sun.shadow.bias=-.0011;sun.shadow.normalBias=.045;scene.add(sun);scene.add(sun.target);
const candle=new THREE.PointLight(0xffb060,0,2.3,1.6);candle.position.set(-.9,.95,2.0);candle.castShadow=true;scene.add(candle);
const LANT=[[-.1,2.45,-2.2,3.4],[1.75,.75,-1.6,2.8],[-1.6,.6,-.6,3.2]].map(([x,y,z,d])=>{const l=new THREE.PointLight(0xffb060,0,d,1.3);l.position.set(x,y,z);scene.add(l);return l;});
// ---------- cielo pintado ----------
const skyU={top:{value:new THREE.Color()},mid:{value:new THREE.Color()},hor:{value:new THREE.Color()},sunDir:{value:new THREE.Vector3(0,.3,-1)},sunCol:{value:new THREE.Color()},sunSize:{value:.02},glow:{value:.3},stars:{value:0}};
const sky=new THREE.Mesh(new THREE.SphereGeometry(700,48,24),new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,fog:false,uniforms:skyU,
 vertexShader:'varying vec3 vD;void main(){vD=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:`uniform vec3 top,mid,hor,sunCol,sunDir;uniform float sunSize,glow,stars;varying vec3 vD;
 float h(vec3 p){return fract(sin(dot(p,vec3(12.9898,78.233,37.719)))*43758.5453);}
 void main(){float y=max(vD.y,0.);vec3 c=mix(hor,mid,smoothstep(0.,.22,y));c=mix(c,top,smoothstep(.2,.75,y));
  float d=distance(vD,normalize(sunDir));c+=sunCol*glow*exp(-d*4.);if(sunSize>0.)c=mix(c,sunCol,1.-smoothstep(sunSize*.85,sunSize,d));
  vec3 q=floor(vD*260.);vec3 fq=fract(vD*260.)-.5;float s=step(.9965,h(q))*stars*smoothstep(.05,.3,y)*(1.-smoothstep(.22,.42,length(fq)));c+=vec3(s);gl_FragColor=vec4(c,1.);
#include <colorspace_fragment>
}`}));
sky.renderOrder=-10;scene.add(sky);
// nubes de algodón (billboards pintados)
function cloudTex(seed){return tex(512,256,(g,w,h)=>{const P=[];for(let i=0;i<9;i++){const x=90+i*40+rnd()*20,r=50+rnd()*45*(1-Math.abs(i-4)/6);P.push([x,175-r*.55,r]);}
 g.fillStyle='#ffffff';P.forEach(([x,y,r])=>{g.beginPath();g.arc(x,y,r,0,7);g.fill();});g.beginPath();g.ellipse(256,170,190,40,0,0,7);g.fill();g.clearRect(0,200,w,h);
 g.globalCompositeOperation='source-atop';const gr=g.createLinearGradient(0,60,0,200);gr.addColorStop(0,'rgba(255,255,255,0)');gr.addColorStop(.55,'rgba(150,160,200,0)');gr.addColorStop(1,'rgba(120,130,180,.55)');g.fillStyle=gr;g.fillRect(0,0,w,h);
 g.globalCompositeOperation='destination-out';const g2=g.createLinearGradient(0,140,0,200);g2.addColorStop(0,'rgba(0,0,0,0)');g2.addColorStop(1,'rgba(0,0,0,1)');g.fillStyle=g2;g.fillRect(0,140,w,h);g.globalCompositeOperation='source-over';});}
const CT=[cloudTex(1),cloudTex(2),cloudTex(3)];const CLOUDS=[];
for(let i=0;i<16;i++){const m=new THREE.SpriteMaterial({map:CT[i%3],transparent:true,depthWrite:false,fog:false});const s=new THREE.Sprite(m);const a=-Math.PI*.95+i/16*Math.PI*1.9+(rnd()-.5)*.2;const R=380+rnd()*120;
 s.position.set(Math.sin(a)*R,110+rnd()*150,-Math.cos(a)*R);const k=70+rnd()*60;s.scale.set(k*2,k,1);scene.add(s);CLOUDS.push([s,s.position.clone()]);}
// columnas de humo a lo lejos (como las referencias)
const smokeT=tex(128,128,(g,w,h)=>{const gr=g.createRadialGradient(64,64,4,64,64,62);gr.addColorStop(0,'rgba(70,64,64,.95)');gr.addColorStop(.6,'rgba(80,72,72,.7)');gr.addColorStop(1,'rgba(80,72,72,0)');g.fillStyle=gr;g.fillRect(0,0,w,h);});
const SMOKE=[];for(const [x,z] of [[0,0]])for(let k=0;k<18;k++){const m=new THREE.SpriteMaterial({map:smokeT,transparent:true,depthWrite:false,opacity:.75});const s=new THREE.Sprite(m);scene.add(s);SMOKE.push({s,x,z,k,ph:rnd()*6});}
function smoke(t){SMOKE.forEach(o=>{const K=window.__HK||[1,1,t],u=((o.k/18)+K[2]*.05)%1;const sc=(3.2+u*8)*K[0];const _h=window.__HE||[52.8,12.6,-138.5];o.s.position.set(_h[0]+(u*13+Math.sin(o.ph+u*5))*K[0],_h[1]+u*15*K[0],_h[2]);o.s.scale.set(sc,sc,1);o.s.material.opacity=.75*(1-u)*Math.min(1,u*8)*Math.max(0,Math.min(1,(K[1]-(1-u))*6+K[1]*6));});}
// luna
const moonT=tex(256,256,(g,w,h)=>{const gr=g.createRadialGradient(128,128,40,128,128,128);gr.addColorStop(0,'rgba(255,250,220,.5)');gr.addColorStop(1,'rgba(255,250,220,0)');g.fillStyle=gr;g.fillRect(0,0,w,h);g.fillStyle='#fff8dc';g.beginPath();g.arc(128,128,46,0,7);g.fill();g.fillStyle='rgba(220,210,180,.6)';[[112,116,10],[140,140,7],[132,106,5]].forEach(([x,y,r])=>{g.beginPath();g.arc(x,y,r,0,7);g.fill();});});
const moon=new THREE.Sprite(new THREE.SpriteMaterial({map:moonT,transparent:true,depthWrite:false,fog:false}));moon.scale.set(110,110,1);scene.add(moon);
const TUN=[4.35,8.15,11.95,15.75,19.55,23.35,27.6].map((x,i)=>{const l=new THREE.PointLight(0xffcf96,0,6.5,1.2);l.position.set(400+x,i>5?-2.1:-3.2,-.25);scene.add(l);return l;});window.TUN=TUN;
const MOODS={
 tarde100:{top:'#4f8fc0',mid:'#a7cdd4',hor:'#ffe0a8',sun:[-.42,.52,.72],sunCol:'#ffe0a0',sunI:2.3,sunL:'#ffedc8',hemi:['#e4eef2','#8a7660',1.35],fog:['#e6d9b8',90,520],glow:.30,ss:0,cl:['#fff0d8',1],stars:0,smoke:.6},
 ocaso100:{top:'#4a6a9c',mid:'#d8a890',hor:'#ffb868',sun:[-.40,.46,.76],sunCol:'#ffc878',sunI:2.35,sunL:'#ffd8a0',hemi:['#f0dcd0','#8a6a58',1.25],fog:['#f0b880',90,560],glow:.40,ss:0,cl:['#ffd0a8',1],stars:0,smoke:.6},
 cielo100:{top:'#3f7cb8',mid:'#8fc0d8',hor:'#ffd9a4',sun:[-.40,.60,.60],sunCol:'#ffe0a0',sunI:2.3,sunL:'#ffecc4',hemi:['#e4eef2','#8a8a80',1.35],fog:['#dfe0cc',260,900],glow:.30,ss:0,cl:['#fff4e4',1],stars:0,smoke:.6},
 jardin100:{top:'#4d9ad8',mid:'#9cd0ee',hor:'#eef4e4',sun:[-.40,.66,.55],sunCol:'#fff4d8',sunI:2.25,sunL:'#fff4dc',hemi:['#e4f2f8','#8c9a68',1.3],fog:['#e2eee4',50,300],glow:.2,ss:0,cl:['#ffffff',1],stars:0,smoke:0},
 ocasoB98:{top:'#3f6a9c',mid:'#8fb0c0',hor:'#ffc27c',sun:[.62,.50,.34],sunCol:'#ffd088',sunI:2.35,sunL:'#ffe0b4',hemi:['#dfe6f0','#7a6450',1.18],fog:['#cdb89c',30,230],glow:.35,ss:0,cl:['#ffdcb4',1],stars:0,smoke:.6},
 luna100:{top:'#0a1838',mid:'#17346a',hor:'#3f6a9c',sun:[.45,.62,.42],sunCol:'#cfe4ff',sunI:1.9,sunL:'#7ea6ff',hemi:['#4f7cff','#22408c',2.1],fog:['#1d3a7a',4,90],glow:.12,ss:0,cl:['#7f9cb8',.8],stars:1,smoke:.35,luna:[-.27,.40,-.88]},
 alba100:{top:'#5f94cc',mid:'#a9cbe0',hor:'#ffd9b0',sun:[.55,.46,.50],sunCol:'#ffe6b8',sunI:2.4,sunL:'#fff0d4',hemi:['#e6ecf6','#846a54',1.24],fog:['#d8ccbc',34,250],glow:.45,ss:0,cl:['#ffe2d6',1],stars:0,smoke:.5},
 lluvia100:{top:'#6f9cc0',mid:'#a9c8d6',hor:'#e4e8dc',sun:[-.40,.66,.55],sunCol:'#fff4d8',sunI:2.2,sunL:'#fff0d8',hemi:['#e0eef4','#8c8678',1.25],fog:['#d8e2e0',50,300],glow:.2,ss:0,cl:['#ffffff',1],stars:0,smoke:0},
 noche93:{top:'#152a66',mid:'#2f4f9c',hor:'#6f86bc',sun:[-.42,.55,.62],sunCol:'#c8d8ff',sunI:1.55,sunL:'#b4c8ff',hemi:['#8ea6ea','#3c3a52',1.25],fog:['#4a62a0',34,230],glow:.12,ss:0,cl:['#8898cc',.85],stars:1,smoke:.35,luna:[.30,.36,-.92]},
 manana:{top:'#3f8bdc',mid:'#8ec4ee',hor:'#f4ecd2',sun:[-.45,.58,.58],sunCol:'#fff2cc',sunI:2.35,sunL:'#fff0d0',hemi:['#dfeaf8','#9a8a58',1.25],fog:['#dfe8e4',48,330],glow:.2,ss:0,cl:['#ffffff',1],stars:0,smoke:.6},
 alba:{top:'#5a72b8',mid:'#f0a8a0',hor:'#ffd698',sun:[-.50,.36,.62],sunCol:'#ffe0a0',sunI:2.4,sunL:'#ffd2a0',hemi:['#f2dcdc','#8a6a50',1.2],fog:['#f4cfae',45,300],glow:.55,ss:0,cl:['#ffdccc',1],stars:0,smoke:.6},
 playa:{top:'#2f8fe4',mid:'#86ccf4',hor:'#e4f6f6',sun:[-.38,.70,.60],sunCol:'#fff6d8',sunI:2.3,sunL:'#fff6de',hemi:['#e6f4ff','#c8b080',1.25],fog:['#d8f0f4',80,420],glow:.2,ss:0,cl:['#ffffff',1],stars:0,smoke:0},
 castillo:{top:'#4d8fd0',mid:'#9cc6e6',hor:'#f3e6c6',sun:[-.42,.62,.60],sunCol:'#fff2cc',sunI:2.4,sunL:'#fff0d0',hemi:['#dfeaf6','#9a8460',1.2],fog:['#dfe4da',45,330],glow:.2,ss:0,cl:['#fff8ec',1],stars:0,smoke:.55},
 volea:{top:'#4b6fae',mid:'#c7b8b8',hor:'#ffd398',sun:[.18,.40,-.80],sunCol:'#ffe6a8',sunI:2.3,sunL:'#ffd9a0',hemi:['#efe6e6','#8f7350',1.35],fog:['#edd2a4',45,330],glow:.6,ss:.04,cl:['#ffe8d0',1],stars:0,smoke:.7},
 patio:{top:'#3f8fe0',mid:'#8cc6f2',hor:'#e6f2f2',sun:[.42,.72,.66],sunCol:'#fff6d8',sunI:2.4,sunL:'#fff4dc',hemi:['#e2f0ff','#8aa060',1.25],fog:['#dcecf2',60,400],glow:.2,ss:0,cl:['#ffffff',1],stars:0,smoke:0},
 oro:{top:'#4a78b8',mid:'#c8b8b0',hor:'#ffd9a0',sun:[-.62,.30,-.52],sunCol:'#ffe2a0',sunI:2.5,sunL:'#ffcf90',hemi:['#f2e6e0','#8a6a4c',1.35],fog:['#ecd2a8',60,330],glow:.6,ss:.035,cl:['#ffe6cc',1],stars:0,smoke:.75},
 mediodia:{top:'#3f86d8',mid:'#86c0ee',hor:'#e6eef0',sun:[-.4,.75,.5],sunCol:'#fff6d8',sunI:2.4,sunL:'#fff2da',hemi:['#d8ecff','#9a7a56',1.25],fog:['#dce8ee',90,480],glow:.2,ss:0,cl:['#ffffff',1],stars:0,smoke:.6},
 otono:{top:'#3a70c8',mid:'#8cb4e0',hor:'#f6dcaa',sun:[-.6,.42,.45],sunCol:'#ffe6a8',sunI:2.5,sunL:'#ffd298',hemi:['#e8e8f0','#7a5a40',1.1],fog:['#e8dcc0',90,480],glow:.45,ss:.03,cl:['#ffe4c8',1],stars:0,smoke:.8},
 dia:{top:'#3f8fe0',mid:'#7fbdf0',hor:'#d6ecf6',sun:[-.45,.62,.55],sunCol:'#fff6d8',sunI:2.4,sunL:'#fff0d4',hemi:['#d8ecff','#9a7a56',1.25],fog:['#d6e8f0',40,260],glow:.25,ss:.0,cl:['#ffffff',1],stars:0,smoke:.6},
 tarde:{top:'#5a5aa0',mid:'#e8909a',hor:'#ffc276',sun:[-.5,.16,.6],sunCol:'#ffd890',sunI:2.6,sunL:'#ffb070',hemi:['#ffc8c0','#7a5040',1.0],fog:['#f2b08c',35,230],glow:.9,ss:.035,cl:['#ffd0c0',1],stars:0,smoke:.85},
 noche:{top:'#0c1638',mid:'#1e3068',hor:'#3a508a',sun:[-.75,.42,-.3],sunCol:'#c8d8ff',sunI:.9,sunL:'#9ab4ff',hemi:['#5a72c0','#1e1a28',.75],fog:['#22305a',25,200],glow:.15,ss:0,cl:['#6a7ab0',.8],stars:1,smoke:.35}};
let MOOD='dia';
// mood(m): m = 'dia' | 'tarde' | 'noche' o [a, b, k] (mezcla de a hacia b, k 0..1) para pasar de un ambiente a otro SIN corte
function mood(m){const A=Array.isArray(m)?MOODS[m[0]]:MOODS[m],B=Array.isArray(m)?MOODS[m[1]]:A,k=Array.isArray(m)?m[2]:0;const name=Array.isArray(m)?(k<.5?m[0]:m[1]):m;MOOD=name;
 const C=(a,b)=>new THREE.Color(a).lerp(new THREE.Color(b),k),L=(a,b)=>a+(b-a)*k,night=(A.luna?1-k:0)+(B.luna?k:0);
 skyU.top.value.copy(C(A.top,B.top));skyU.mid.value.copy(C(A.mid,B.mid));skyU.hor.value.copy(C(A.hor,B.hor));const sd=new THREE.Vector3(...A.sun).normalize().lerp(new THREE.Vector3(...B.sun).normalize(),k).normalize();skyU.sunDir.value.copy(sd);skyU.sunCol.value.copy(C(A.sunCol,B.sunCol));skyU.glow.value=L(A.glow,B.glow);skyU.sunSize.value=L(A.ss,B.ss);skyU.stars.value=L(A.stars,B.stars);
 sun.color.copy(C(A.sunL,B.sunL));sun.intensity=L(A.sunI,B.sunI);hemi.color.copy(C(A.hemi[0],B.hemi[0]));hemi.groundColor.copy(C(A.hemi[1],B.hemi[1]));hemi.intensity=L(A.hemi[2],B.hemi[2]);scene.fog=new THREE.Fog(C(A.fog[0],B.fog[0]),L(A.fog[1],B.fog[1]),L(A.fog[2],B.fog[2]));
 if(window.G&&G.U){G.U.fc.value.copy(scene.fog.color);G.U.fn.value=scene.fog.near;G.U.ff.value=scene.fog.far;G.U.uSol.value.copy(C(A.sunCol,B.sunCol));}CLOUDS.forEach(([s])=>{s.material.color.copy(C(A.cl[0],B.cl[0]));s.material.opacity=L(A.cl[1],B.cl[1]);});SMOKE.forEach(o=>o.s.material.color.copy(C(A===MOODS.noche?'#556':'#fff',B===MOODS.noche?'#556':'#fff')));
 moon.visible=night>.02;moon.material.opacity=Math.min(1,night);moon.position.set(...MOODS.luna100.luna).multiplyScalar(600);moon.scale.setScalar(130);
 candle.intensity=3*night;window.__night=night;
 window.__sd=sd;}
// ---------- contorno de tinta ----------
const inkM=new THREE.ShaderMaterial({side:THREE.BackSide,fog:false,uniforms:{k:{value:.0012},luz:{value:1},col:{value:new THREE.Color('#4a3226')}},
 vertexShader:`uniform float k;void main(){vec4 q=vec4(position,1.);vec3 nn=normal;
#ifdef USE_INSTANCING
q=instanceMatrix*q;nn=mat3(instanceMatrix)*nn;
#endif
vec4 mv=modelViewMatrix*q;vec3 n=normalize(normalMatrix*nn);float d=-mv.z;mv.xyz+=n*min(d,25.)*k*mix(1.,.45,smoothstep(5.,24.,d));gl_Position=projectionMatrix*mv;}`,
 fragmentShader:'uniform vec3 col;uniform float luz;void main(){gl_FragColor=vec4(col*luz,1.);}'});
const inkThin=inkM.clone();inkThin.uniforms={k:{value:.0004},luz:inkM.uniforms.luz,col:inkM.uniforms.col};
// 24-12: «el delineado negro de los escenarios es muy potente» → cada cosa lleva el contorno de SU color oscurecido y fino; el negro queda para los personajes
const INKC={};const MED=t=>{const im=t&&t.image;if(!im||!im.width)return new THREE.Color(1,1,1);const c=document.createElement('canvas');c.width=c.height=1;const g=c.getContext('2d');g.drawImage(im,0,0,1,1);const p=g.getImageData(0,0,1,1).data;return new THREE.Color().setRGB(p[0]/255,p[1]/255,p[2]/255,THREE.SRGBColorSpace);};
const inkDe=(d,fina)=>{const c=new THREE.Color(d&&d.color!==undefined?d.color:0xffffff);if(d&&d.map)c.multiply(MED(d.map));const h={};c.getHSL(h);const L=Math.max(.045,h.l*.34);c.setHSL(h.h,Math.min(.75,h.s*1.05),L);const q=c.getHexString()+(fina?'f':'');if(!INKC[q]){const m=(fina?inkThin:inkM).clone();m.uniforms={k:(fina?inkThin:inkM).uniforms.k,luz:inkM.uniforms.luz,col:{value:c}};INKC[q]=m;}return INKC[q];};
const CR=[[-8,-16,2.4],[14,-22,3.0],[-2,-31,2.0],[24,-12,2.0],[-20,-36,3.2],[9,-40,2.2],[-28,-14,2.2],[30,-33,2.8]];
const nz=(x,z)=>Math.sin(x*.41+1.3)*Math.sin(z*.53-.7)+.6*Math.sin(x*.97+z*.61)+.4*Math.sin(x*1.9-z*1.3);
const ss=(a,b,x)=>{const t=Math.max(0,Math.min(1,(x-a)/(b-a)));return t*t*(3-2*t);};
const CG=new THREE.Color('#aaa45a'),CD=new THREE.Color('#9c8258'),CM=new THREE.Color('#7e6a4c'),CW=new THREE.Color('#e2dac4');
// suelo sin «manchas de camuflaje» (el usuario: «esos detalles del fondo son feísimos»): ruido en varias escalas y bordes difuminados
const nz2=(x,z)=>.55*nz(x,z)+.4*Math.sin(x*3.1+z*2.3)*Math.sin(z*2.9-x*1.7)+.22*Math.sin(x*7.3-z*5.1)+.12*Math.sin(x*13.7+z*11.3);
const terT=tex(512,512,(g,w,h)=>{g.fillStyle='#ffffff';g.fillRect(0,0,w,h);blot(g,w,h,60,['#e2e2e2','#f0f0f0'],20,70,.5);for(let i=0;i<300;i++){g.fillStyle=rnd()<.5?'#cfcfcf':'#ffffff';g.globalAlpha=.6;g.beginPath();g.ellipse(rnd()*w,rnd()*h,2+rnd()*3,2+rnd()*3,0,0,7);g.fill();}g.globalAlpha=1;},.2);
function terrainColors(o){const g=o.geometry,p=g.attributes.position,c=new Float32Array(p.count*3),v=new THREE.Vector3(),col=new THREE.Color();
 for(let i=0;i<p.count;i++){v.fromBufferAttribute(p,i).applyMatrix4(o.matrixWorld);let d=(v.z<-9?ss(-1.1,.6,nz2(v.x,v.z)):ss(-.1,1.0,nz2(v.x,v.z)))*.8,mud=0;for(const [cx,cz,r] of CR){const q=1-ss(r*.5,r*1.25,Math.hypot(v.x-cx,v.z-cz));d=Math.max(d,q);mud=Math.max(mud,q);}
  if(v.y<1.95){col.copy(CW).lerp(CD,ss(.0,.15,-v.y+.15));}else col.copy(CG).lerp(CD,d).lerp(CM,mud*.55);c[i*3]=col.r;c[i*3+1]=col.g;c[i*3+2]=col.b;}
 g.setAttribute('color',new THREE.BufferAttribute(c,3));}
window.G=construir({THREE,scene,MAT,GRAD,inkM,inkThin,inkDe,boxUV,terT,tex,blot,grain,nz,nz2,ss,rnd});window.EXTRA=s=>G.estado(s);window.DONE=true;
// ---- bandera del canal (logo Archivo Raro) ----
const FLAG_POS=window.FLAG_POS||[9.5,1.05,1.75];
function logoCanvas(g,w,h){const Y='#ecc65a',Y2='#d1a843',INK='#14151a',PAPER='#ece6d6';
 // tela negra con trama
 g.fillStyle='#17181d';g.fillRect(0,0,w,h);for(let y=0;y<h;y+=3){g.fillStyle=`rgba(255,255,255,${.025+.02*Math.random()})`;g.fillRect(0,y,w,1);}for(let x=0;x<w;x+=3){g.fillStyle=`rgba(0,0,0,${.06*Math.random()})`;g.fillRect(x,0,1,h);}
 g.save();g.translate(w*.5,h*.36);const k=h/1080*1.25;g.scale(k,k);
 g.fillStyle=Y;g.fill(new Path2D('M-250,-150 L-90,-150 L-50,-110 L250,-110 L250,170 L-250,170Z'));g.fillStyle=Y2;g.fill(new Path2D('M-250,-80 L250,-80 L250,170 L-250,170Z'));
 g.fillStyle=INK;g.fill(new Path2D('M-150,40 Q0,-70 150,40 Q0,150 -150,40Z'));g.fillStyle=Y;g.beginPath();g.arc(0,40,46,0,7);g.fill();g.fillStyle=INK;g.beginPath();g.arc(0,40,20,0,7);g.fill();g.fillStyle=Y;g.beginPath();g.arc(12,28,7,0,7);g.fill();g.restore();
 g.textAlign='center';const T=(txt,y,sz,col,ls)=>{g.font=`900 ${sz}px Inter, Arial Black, sans-serif`;if(g.letterSpacing!==undefined)g.letterSpacing=ls;g.fillStyle=col;g.fillText(txt,w/2,y);};
 T('ARCHIVO',h*.79,h*.17,PAPER,'-2px');T('RARO',h*.95,h*.16,Y,`${h*.03}px`);
 // dobladillo cosido y bordes algo gastados
 g.strokeStyle='rgba(255,255,255,.18)';g.setLineDash([6,6]);g.lineWidth=2;g.strokeRect(14,14,w-28,h-28);g.setLineDash([]);
 g.fillStyle='#0d0d10';g.fillRect(0,0,26,h);for(let i=0;i<6;i++){g.fillStyle='#2b2c31';g.fillRect(4,h*(i+.5)/6-8,16,16);}}
const flagT=tex(900,600,logoCanvas);flagT.wrapS=flagT.wrapT=THREE.ClampToEdgeWrapping;
const FW=1.9,FH=1.27,flagG=new THREE.PlaneGeometry(FW,FH,40,20);flagG.translate(FW/2,0,0);const flagP0=flagG.attributes.position.array.slice();
const flagM=new THREE.MeshStandardMaterial({map:flagT,side:THREE.FrontSide,roughness:.95,metalness:0});const flagTB=flagT.clone();flagTB.repeat.x=-1;flagTB.offset.x=1;flagTB.needsUpdate=true;const flagMB=new THREE.MeshStandardMaterial({map:flagTB,side:THREE.BackSide,roughness:.95,metalness:0});
const flagGrp=new THREE.Group();flagGrp.name='bandera';G.bandera=flagGrp;const flag=new THREE.Mesh(flagG,flagM);flag.castShadow=true;flag.position.y=4.95-FH/2;flagGrp.add(flag);const flagB=new THREE.Mesh(flagG,flagMB);flagB.position.copy(flag.position);flagGrp.add(flagB);
const postT=tex(128,512,(g,w,h)=>{g.fillStyle='#7a5434';g.fillRect(0,0,w,h);grain(g,w,h,30,['#5c3c22','#98683f','#6b4529'],true,.6);});
const pole=new THREE.Mesh(new THREE.CylinderGeometry(.055,.08,5.4,12),new THREE.MeshToonMaterial({map:postT,gradientMap:GRAD}));pole.position.y=5.4/2-.3;pole.castShadow=true;flagGrp.add(pole);
const knob=new THREE.Mesh(new THREE.SphereGeometry(.08,12,8),new THREE.MeshStandardMaterial({color:0x8a7a52,roughness:.5,metalness:.6}));knob.position.y=5.13;flagGrp.add(knob);
[4.93,4.0].forEach(y=>{const r=new THREE.Mesh(new THREE.TorusGeometry(.065,.012,6,14),new THREE.MeshStandardMaterial({color:0x6a6050,metalness:.6,roughness:.5}));r.rotation.x=Math.PI/2;r.position.y=y;flagGrp.add(r);});
const rope=new THREE.Mesh(new THREE.CylinderGeometry(.008,.008,4.4,5),new THREE.MeshStandardMaterial({color:0xcdbb92,roughness:1}));rope.position.set(.085,2.6,0);flagGrp.add(rope);
pole.visible=knob.visible=false;flagGrp.scale.setScalar(.80);flagGrp.position.set(G.MAS[0]+.04,G.MAS[1]-3.95,G.MAS[2]);G.barco.add(flagGrp);
const fl=new THREE.PointLight(0xffd9a0,0,5,1.5);fl.position.set(FLAG_POS[0]+.6,FLAG_POS[1]+4.4,FLAG_POS[2]-1.2);scene.add(fl);
// mástil siempre recto EN PANTALLA (usuario: «está inclinado»): la perspectiva con la cámara mirando arriba/abajo inclina las verticales
// cerca del borde; se compensa girando el mástil sobre su base alrededor del eje de la cámara hasta que base y punta quedan en la misma x de pantalla.
const _fq=new THREE.Quaternion(),_fy=new THREE.Quaternion(),_fa=new THREE.Vector3(),_fb=new THREE.Vector3(),_ft=new THREE.Vector3();
function flagErr(ang){_fq.setFromAxisAngle(_fa,ang);flagGrp.quaternion.copy(_fq).multiply(_fy);flagGrp.updateMatrixWorld(true);
 _fb.set(0,-.3,0).applyMatrix4(flagGrp.matrixWorld).project(cam);_ft.set(0,5.1,0).applyMatrix4(flagGrp.matrixWorld).project(cam);
 if(_fb.z>1||_ft.z>1)return null;window.__flagOn=(Math.min(_fb.y,_ft.y)<1&&Math.max(_fb.y,_ft.y)>-1&&Math.min(_fb.x,_ft.x)<1&&Math.max(_fb.x,_ft.x)>-1);return Math.atan2((_ft.x-_fb.x)*cam.aspect,_ft.y-_fb.y);}
function uprightFlag(){const yaw=window.FLAG_ROT=Math.atan2(cam.position.x-FLAG_POS[0],cam.position.z-FLAG_POS[2])+.22-(cam.position.z<FLAG_POS[2]-3?.44:0);_fy.setFromAxisAngle(new THREE.Vector3(0,1,0),yaw);cam.updateMatrixWorld();cam.getWorldDirection(_fa);
 let ang=0;for(let it=0;it<5;it++){const e=flagErr(ang);if(e===null||Math.abs(e)<.001)break;const d=(flagErr(ang+.01)-e)/.01;if(!isFinite(d)||Math.abs(d)<1e-3)break;ang=Math.max(-.4,Math.min(.4,ang-e/d));}
 flagErr(ang);window.__flagTilt=flagErr(ang);}
// ondear de tela: ondas que viajan hacia el extremo libre, más amplitud lejos del mástil, pliegues y caída por gravedad
function waveFlag(t){const a=flagG.attributes.position.array;fl.intensity=1.6*(window.__night||0);
 for(let i=0;i<a.length;i+=3){const x=flagP0[i],y=flagP0[i+1],u=x/FW,amp=Math.pow(u,1.15);
  const z=.20*Math.sin(x*3.0-t*5.2+y*.6)+.07*Math.sin(x*6.3-t*8.7-y*1.7)+.03*Math.sin(x*11-t*13+y*3.1)+.05*Math.sin(t*1.3+x*1.1);
  a[i+2]=amp*z;a[i]=x-amp*(.07+.04*Math.sin(t*5.2-x*3.0));a[i+1]=y-amp*(.10+.04*Math.sin(t*2.1+x*2))*(1+y*.3)+(amp*.03*Math.sin(x*6-t*7));}
 flagG.attributes.position.needsUpdate=true;flagG.computeVertexNormals();}
waveFlag(0);

// ---- v2: CARTELES con texto en español (planos encima de las tablas de trinchera86.py) y humo de la estufa y vapor de la cafetera ----
function signTex(txt,sub,w,h){return tex(512,Math.round(512*h/w),(g,W,Hh)=>{g.fillStyle='#ead9ae';g.fillRect(0,0,W,Hh);blot(g,W,Hh,14,['#d8c290','#f4e6c0'],10,40,.4);grain(g,W,Hh,8,['#c4a874'],false,.3);
 g.fillStyle='#2a1a10';g.textAlign='center';g.textBaseline='middle';let fs=Hh*(sub?.42:.6);g.font=`900 ${fs}px Arial Black, Impact, sans-serif`;while(g.measureText(txt).width>W*.9)g.font=`900 ${fs-=2}px Arial Black, Impact, sans-serif`;
 g.fillText(txt,W/2,Hh*(sub?.38:.52));if(sub){g.fillStyle='#a8241c';let f2=Hh*.3;g.font=`900 ${f2}px Arial Black, sans-serif`;while(g.measureText(sub).width>W*.9)g.font=`900 ${f2-=2}px Arial Black, sans-serif`;g.fillText(sub,W/2,Hh*.76);}
 g.strokeStyle='#5a3a1a';g.lineWidth=10;g.strokeRect(5,5,W-10,Hh-10);});}

const puffT=tex(512,512,(g,w,h)=>{const gr=g.createRadialGradient(256,256,8,256,256,250);gr.addColorStop(0,'rgba(235,232,228,.95)');gr.addColorStop(.55,'rgba(226,222,216,.62)');gr.addColorStop(1,'rgba(220,216,210,0)');g.fillStyle=gr;g.fillRect(0,0,w,h);});puffT.magFilter=THREE.LinearFilter;puffT.minFilter=THREE.LinearMipmapLinearFilter;puffT.generateMipmaps=true;puffT.needsUpdate=true;
const MUZ=new THREE.Vector3(.1,1.58,-1.3);const flashL=new THREE.PointLight(0xffd080,0,14,1.2);flashL.position.copy(MUZ);scene.add(flashL);window.MUZ=MUZ;
const PUFFS=[];[].forEach(([x,y,z,sz,n])=>{for(let k=0;k<n;k++){const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:puffT,transparent:true,depthWrite:false,opacity:.7}));sp.name='humo_pequeño';scene.add(sp);PUFFS.push({sp,x,y,z,sz,k,n});}});
function puffs(t){PUFFS.forEach(o=>{const u=((o.k/o.n)+t*.12)%1;const sc=o.sz*(1+u*4);o.sp.position.set(o.x+u*o.sz*3+Math.sin(u*6+o.k)*o.sz*.6,o.y+u*o.sz*9,o.z);o.sp.scale.set(sc,sc,1);o.sp.material.opacity=.7*(1-u)*Math.min(1,u*6);});}
// v15 · OBJETOS 3D DEL EFECTO ESPECIAL (s.obj3): [{k, p:[x,y,z], d:[dirección] o r:[euler], spin, s:escala, o:opacidad}]
// Van en el 3D de verdad: los tapa lo que está delante y reciben la luz (nada de dibujos 2D que atraviesan cosas).
const TM=(c,e)=>new THREE.MeshToonMaterial(Object.assign({color:c,gradientMap:GRAD},e||{}));
const O3MK={
 bala:()=>{const g=new THREE.Group();const cuerpo=new THREE.CylinderGeometry(.016,.016,.055,18),punta=new THREE.SphereGeometry(.016,18,10,0,Math.PI*2,0,Math.PI/2);punta.scale(1,2.2,1);
   const a=new THREE.Mesh(cuerpo,TM(0xd9a640,{emissive:0x5a3a08,emissiveIntensity:.35})),b=new THREE.Mesh(punta,TM(0xc8743a,{emissive:0x4a2008,emissiveIntensity:.3}));b.position.y=.0275;
   const ia=new THREE.Mesh(cuerpo,inkThin),ib=new THREE.Mesh(punta,inkThin);ib.position.y=.0275;[a,b].forEach(m=>{m.castShadow=true;});g.add(a,b,ia,ib);return g;},
 casq:()=>{const g=new THREE.Group();const geo=new THREE.CylinderGeometry(.007,.008,.045,12);const m=new THREE.Mesh(geo,TM(0xe0b450,{emissive:0x3a2604,emissiveIntensity:.25}));m.castShadow=true;g.add(m,new THREE.Mesh(geo,inkThin));return g;},
 piedra:()=>{const g=new THREE.Group();const geo=new THREE.DodecahedronGeometry(.022,0);const m=new THREE.Mesh(geo,TM(0xa49c8e));m.castShadow=true;g.add(m,new THREE.Mesh(geo,inkThin));return g;},
 terronA:()=>{const g=new THREE.Group();const geo=new THREE.DodecahedronGeometry(.04,0);geo.scale(1,.7,1.2);const m=new THREE.Mesh(geo,TM(0x7d90a2));m.castShadow=true;g.add(m,new THREE.Mesh(geo,inkThin));return g;},
 pelota3:()=>{const g=new THREE.Group();const geo=new THREE.SphereGeometry(.17,18,14);g.add(new THREE.Mesh(geo,TM(0xf6f1e2)));for(const [c,a] of [[0xe0483e,0],[0x3a86c8,1.05],[0xf2c23c,2.1]]){const q=new THREE.Mesh(new THREE.SphereGeometry(.173,18,14,a*1,.52),TM(c));g.add(q);}g.children.forEach(m=>m.castShadow=true);const k=new THREE.Mesh(new THREE.SphereGeometry(.185,16,12),new THREE.MeshBasicMaterial({color:0x15100e,side:THREE.BackSide}));g.add(k);return g;},
 terron:()=>{const g=new THREE.Group();const geo=new THREE.DodecahedronGeometry(.04,0);geo.scale(1,.7,1.2);const m=new THREE.Mesh(geo,TM(0xc9b07a));m.castShadow=true;g.add(m,new THREE.Mesh(geo,inkThin));return g;},
 humo3:()=>{const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:puffT,transparent:true,depthWrite:false,opacity:.7,color:0xe8e0d0}));return sp;},
 polvo3:()=>{const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:puffT,transparent:true,depthWrite:false,opacity:.7,color:0xd8c39a}));return sp;},
 chispa3:()=>{const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:puffT,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,color:0xffc860}));return sp;}};
O3MK.bola100=()=>{const g=new THREE.Group(),q=new THREE.Group();const geo=new THREE.SphereGeometry(.18,26,18);const m=new THREE.Mesh(geo,TM(0x26272c));m.castShadow=true;q.add(m);const ju=new THREE.Mesh(new THREE.TorusGeometry(.178,.008,6,36),TM(0x55575e));q.add(ju);for(const [a,b] of [[.6,.5],[2.2,-.3],[4.1,.9],[5.2,-.7]]){const d=new THREE.Mesh(new THREE.SphereGeometry(.034,8,6),TM(0x3c3e45));d.position.set(Math.cos(a)*Math.cos(b)*.162,Math.sin(b)*.162,Math.sin(a)*Math.cos(b)*.162);q.add(d);}g.add(q);g.userData.giro=q;
  const k=new THREE.Mesh(new THREE.SphereGeometry(.188,24,16),new THREE.MeshBasicMaterial({color:0x08080a,side:THREE.BackSide}));g.add(k);const b=new THREE.Mesh(new THREE.SphereGeometry(.040,14,10),new THREE.MeshBasicMaterial({color:0xf4f8ff}));b.scale.set(1.35,.85,.5);const b2=new THREE.Mesh(new THREE.SphereGeometry(.018,10,8),new THREE.MeshBasicMaterial({color:0xf4f8ff}));g.add(b,b2);g.userData.brillo=[b,b2];return g;};   // la bala: hierro negro con un brillo que no gira
O3MK.boloM=()=>{const g=new THREE.Group();const geo=new THREE.SphereGeometry(.19,26,18);const m=new THREE.Mesh(geo,TM(0x8a3f2a));m.castShadow=true;g.add(m,new THREE.Mesh(geo,inkM));const b=new THREE.Mesh(new THREE.SphereGeometry(.04,12,8),new THREE.MeshBasicMaterial({color:0xfff0d8}));b.scale.set(1.3,.85,.5);g.add(b);g.userData.brillo=[b,null];return g;};
const _mad=(f,c)=>()=>{const g=new THREE.Group();const geo=f();const m=new THREE.Mesh(geo,TM(c));m.castShadow=true;g.add(m,new THREE.Mesh(geo,inkM));return g;};
O3MK.radio3=_mad(()=>new THREE.CylinderGeometry(.034,.042,.5,8),0xb98a58);O3MK.astilla3=_mad(()=>{const q=new THREE.ConeGeometry(.05,.34,5);return q;},0xd8b27c);
O3MK.llanta3=_mad(()=>new THREE.TorusGeometry(.6,.085,8,14,1.9),0xb98a58);O3MK.piedra100=_mad(()=>{const q=new THREE.DodecahedronGeometry(.09,0);q.scale(1.2,.8,1);return q;},0xd0c2a2);O3MK.polvo100=_mad(()=>new THREE.DodecahedronGeometry(.022,0),0x232126);
O3MK.tabla3=()=>{const g=new THREE.Group();const geo=new THREE.BoxGeometry(.19,1.5,.055);const m=new THREE.Mesh(geo,TM(0x7d5a40));m.castShadow=true;g.add(m,new THREE.Mesh(geo,inkDe({color:0x7d5a40})));for(const y of [-.45,.35]){const c=new THREE.Mesh(new THREE.CylinderGeometry(.016,.016,.07,8),TM(0x4a4a4c));c.rotation.x=Math.PI/2;c.position.y=y;g.add(c);}return g;};
O3MK.terron8=()=>{const g=new THREE.Group();const geo=new THREE.DodecahedronGeometry(.07,0);geo.scale(1.15,.8,1);const m=new THREE.Mesh(geo,TM(0x86643f));m.castShadow=true;g.add(m,new THREE.Mesh(geo,inkDe({color:0x86643f})));return g;};
O3MK.gota3=()=>{const g=new THREE.Group();const geo=new THREE.SphereGeometry(.045,10,8);geo.scale(1,1.5,1);const m=new THREE.Mesh(geo,TM(0xa8d4e8));g.add(m,new THREE.Mesh(geo,inkDe({color:0x7fb2d0})));return g;};
O3MK.pluma100=_mad(()=>{const q=new THREE.SphereGeometry(.09,8,6);q.scale(.35,1,.12);return q;},0xf6f0e2);
O3MK.gallina3=()=>{const g=new THREE.Group();const e=(c,s,col,r)=>{const q=new THREE.SphereGeometry(1,12,9);q.scale(...s);const m=new THREE.Mesh(q,TM(col));m.position.set(...c);if(r)m.rotation.set(...r);m.castShadow=true;const k=new THREE.Mesh(q,inkDe({color:col}));k.position.copy(m.position);k.rotation.copy(m.rotation);g.add(m,k);};e([0,0,0],[.2,.17,.14],0xf6f0e2);e([-.16,.13,0],[.07,.14,.07],0xf6f0e2,[0,0,.4]);e([-.2,.26,0],[.08,.08,.075],0xf6f0e2);e([-.2,.35,0],[.05,.05,.015],0xc8453a);e([-.3,.25,0],[.05,.022,.022],0xe0a63c);e([.2,.12,0],[.07,.14,.04],0xf6f0e2,[0,0,-.6]);for(const s of [-1,1]){e([.03,.10,s*.2],[.12,.04,.18],0xe8dfcc,[s*-.7,0,0]);e([-.245,.28,s*.05],[.014,.014,.014],0x111111);}return g;};
O3MK.obus=()=>{const g=new THREE.Group();const geo=new THREE.CapsuleGeometry(.05,.13,6,14);geo.rotateX(Math.PI/2);const m=new THREE.Mesh(geo,TM(0x2e2c30));m.castShadow=true;g.add(m,new THREE.Mesh(geo,inkM));return g;};
const starT=tex(256,256,(g,w,h)=>{const st=(R,r,c,n=9)=>{g.fillStyle=c;g.beginPath();for(let i=0;i<n*2;i++){const a=i*Math.PI/n,q=i%2?r:R*(i%4?.68:1);g.lineTo(128+Math.cos(a)*q,128+Math.sin(a)*q);}g.closePath();g.fill();};st(124,40,'#c8501c');st(108,33,'#ffb02e');st(74,24,'#fff6d0');});
O3MK.chispa8=()=>new THREE.Sprite(new THREE.SpriteMaterial({map:starT,transparent:true,depthWrite:false}));O3MK.barro3=()=>{const g=new THREE.Group();const geo=new THREE.SphereGeometry(.08,10,8);geo.scale(1,1.45,1);const m=new THREE.Mesh(geo,TM(0x9c7350));m.castShadow=true;g.add(m,new THREE.Mesh(geo,inkDe({color:0x9c7350})));return g;};
O3MK.saco3d=()=>{const g=new THREE.Group();const geo=new THREE.SphereGeometry(1,18,12),p=geo.attributes.position,q=v=>Math.sign(v)*Math.pow(Math.abs(v),.62);for(let i=0;i<p.count;i++)p.setXYZ(i,q(p.getX(i))*.30,q(p.getY(i))*.125,q(p.getZ(i))*.20);geo.computeVertexNormals();const m=new THREE.Mesh(geo,TM(0xe6d6ae));m.castShadow=true;g.add(m,new THREE.Mesh(geo,inkDe({color:0xe6d6ae})));return g;};
O3MK.tablon3=()=>{const g=new THREE.Group();for(const [s,p,c] of [[[.20,1.45,.06],[0,0,0],0xc2935c],[[.03,1.38,.064],[-.05,0,0],0xa87a48]]){const q=new THREE.BoxGeometry(...s),m=new THREE.Mesh(q,TM(c));m.position.set(...p);m.castShadow=true;g.add(m);if(!g.userData.t){g.userData.t=1;g.add(new THREE.Mesh(q,inkDe({color:0x7d5a40})));}}for(const y of [-.55,.55]){const c=new THREE.Mesh(new THREE.CylinderGeometry(.018,.018,.075,8),TM(0x4a4a4c));c.rotation.x=Math.PI/2;c.position.set(.05,y,0);g.add(c);}return g;};
O3MK.sueste3=()=>{const g=new THREE.Group();const L=(P,s=28)=>new THREE.LatheGeometry(P.map(([x,y])=>new THREE.Vector2(x,y)),s);const a=L([[.21,.03],[.205,.10],[.17,.19],[.10,.245],[0,.26]]),b=L([[0,.0],[.33,-.02],[.335,.0],[.21,.05],[0,.05]]);for(const q of [a,b]){const m=new THREE.Mesh(q,TM(0xe6bd4a,{side:THREE.DoubleSide,emissive:0x6a4c08,emissiveIntensity:.35}));m.castShadow=true;g.add(m,new THREE.Mesh(q,inkDe({color:0xc99a2a})));}return g;};
O3MK.papel100=()=>{const g=new THREE.Group();const geo=new THREE.PlaneGeometry(.20,.26,4,1),p=geo.attributes.position;for(let i=0;i<p.count;i++)p.setZ(i,.03*Math.sin(p.getX(i)*16));geo.computeVertexNormals();const m=new THREE.Mesh(geo,TM(0xe9e6da,{side:THREE.DoubleSide}));g.add(m);for(let k=0;k<4;k++){const q=new THREE.Mesh(new THREE.PlaneGeometry(.13,.014),new THREE.MeshBasicMaterial({color:0x8e8a80,side:THREE.DoubleSide}));q.position.set(0,.08-k*.05,.034);g.add(q);}return g;};
O3MK.gorra3=()=>{const g=new THREE.Group();const m=new THREE.Mesh(new THREE.SphereGeometry(.2,16,10,0,6.3,0,1.6),TM(0x6c7266));g.add(m,new THREE.Mesh(m.geometry,inkM));return g;};
const O3POOL={};const _Y=new THREE.Vector3(0,1,0),_d3=new THREE.Vector3(),_q3=new THREE.Quaternion(),_q4=new THREE.Quaternion();
function obj3(list){for(const k in O3POOL)O3POOL[k].forEach(o=>o.visible=false);const n={};
 for(const e of (list||[])){const pool=O3POOL[e.k]||(O3POOL[e.k]=[]);const i=n[e.k]=(n[e.k]||0);n[e.k]++;if(!pool[i]){const o=O3MK[e.k]();o.name='fx3_'+e.k;scene.add(o);pool[i]=o;}
  const o=pool[i];o.visible=true;o.position.set(...e.p);const sc=e.s??1;
  if(o.isSprite){o.scale.set(sc,sc,1);o.material.opacity=e.o??.7;o.material.rotation=e.spin||0;continue;}
  o.scale.setScalar(sc);
  if(o.userData.brillo){const u=new THREE.Vector3(),ri=new THREE.Vector3(),f=new THREE.Vector3();cam.updateMatrixWorld();cam.matrixWorld.extractBasis(ri,u,f);f.copy(cam.position).sub(o.position).normalize();const q=u.clone().multiplyScalar(.62).addScaledVector(ri,-.42).addScaledVector(f,.72).normalize(),R=.186;const [b,b2]=o.userData.brillo;b.position.copy(q).multiplyScalar(R);b.quaternion.copy(cam.quaternion);if(b2){q.copy(u).multiplyScalar(.30).addScaledVector(ri,-.62).addScaledVector(f,.72).normalize();b2.position.copy(q).multiplyScalar(R);}}
  if(o.userData.giro){if(e.r)o.userData.giro.rotation.set(...e.r);continue;}
  if(e.d){_d3.set(...e.d).normalize();_q3.setFromUnitVectors(_Y,_d3);_q4.setFromAxisAngle(_Y,e.spin||0);o.quaternion.copy(_q3).multiply(_q4);}
  else if(e.r)o.rotation.set(...e.r);}}
// nombre → objeto de nivel más alto con ese nombre (los del GLB están dentro de su grupo: antes «offs» solo miraba scene.children)
function topNamed(k){const out=[];scene.traverse(o=>{if(o.name&&o.name.startsWith(k)&&!(o.parent&&o.parent.name&&o.parent.name.startsWith(k)))out.push(o);});return out;}
// SHOT: {p, l, fov, mood, t}
window.SHOT=s=>{if(G.balon)G.balon.scale.set(...(s.esc||[1,1,1]));mood(s.mood||'oro');scene.traverse(o=>{if(o.name&&/^(ojo_)/.test(o.name))o.visible=!!(s.show&&s.show.some(h=>o.name.startsWith(h)));});{const zf=Math.min(1.25,Math.tan((s.fov||40)*Math.PI/360)/Math.tan(16*Math.PI/180));inkM.uniforms.k.value=(s.ink??.0024)*.5*zf;inkThin.uniforms.k.value=.0004*zf;inkM.uniforms.luz.value=1-.55*(window.__night||0);}   // el contorno se escala con el zoom: con teleobjetivo salía gordísimo (plantas de la plancha)
const HID=[],SC0=[];for(const [k,v] of Object.entries(s.sc||{})){const o=G[k];SC0.push([o,o.scale.clone()]);o.scale.set(...v);}TUN.forEach((l,i)=>l.intensity=s.tun?(s.tun[i]??s.tun[0]):0);if(s.hide)scene.traverse(o=>{if(s.hide.some(h=>o.name&&o.name.startsWith(h))&&o.visible){o.visible=false;HID.push(o);}});cam.position.set(...s.p);cam.lookAt(...s.l);cam.fov=s.fov||40;cam.near=cam.fov>=20?.05:.05*Math.pow(20/cam.fov,2);/* teleobjetivo: más precisión de profundidad (motas en la plancha) */cam.updateProjectionMatrix();const t=s.t||0;const MOV=[];if(s.offs)for(const k in s.offs)if(k!=='ojo_canon')topNamed(k).forEach(o=>{o.position.x+=s.offs[k][0];o.position.y+=s.offs[k][1];o.position.z+=s.offs[k][2];MOV.push([o,s.offs[k]]);});obj3(s.obj3);window.EXTRA(s);
 const P0=[];for(const [k,v] of Object.entries(s.rot||{})){const o=G[k];P0.push([o,o.rotation.clone(),o.position.clone()]);o.rotation.set(...v);}for(const [k,v] of Object.entries(s.pos||{})){const o=G[k];P0.push([o,o.rotation.clone(),o.position.clone()]);o.position.set(...v);}for(const [k,v] of Object.entries(s.suelo||{})){const o=G[k],[x,z,ry]=v,e=.55,n=new THREE.Vector3(HF(x-e,z)-HF(x+e,z),2*e,HF(x,z-e)-HF(x,z+e)).normalize(),q=new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0,1,0),n);P0.push([o,o.rotation.clone(),o.position.clone()]);o.position.set(x,(HF(x+e,z)+HF(x-e,z)+HF(x,z+e)+HF(x,z-e))/4+.02,z);o.quaternion.copy(q).multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0,1,0),ry));}   // suelo:{canonF:[x,z,giro]} apoya el objeto en la cuesta, inclinado con ella
 
 if(s.fp)flashL.position.set(...s.fp);else flashL.position.copy(MUZ);
 flashL.intensity=s.flash||0;flashL.distance=s.flashD||14;LANT.forEach((l,i)=>{if(l.parent!==G.barco)G.barco.add(l);l.intensity=(s.luces||[1.5,1.1,.8])[i];});
 sky.position.copy(cam.position);
 if(MOOD!=='noche'){const L=new THREE.Vector3(...s.l);sun.position.copy(L).addScaledVector(window.__sd,90);sun.target.position.copy(L);sun.target.updateMatrixWorld();}
 else{const L=new THREE.Vector3(...s.l);sun.position.copy(L).addScaledVector(window.__sd,90);sun.target.position.copy(L);sun.target.updateMatrixWorld();}
 CLOUDS.forEach(([c,p0])=>c.position.x=p0.x+t*1.5);smoke(t);puffs(t);waveFlag(t);
 candle.position.set(...(s.vela||[0,-40,0]));candle.intensity=(s.velaI??1.1)*(1+.12*Math.sin(t*23)+.08*Math.sin(t*37));
 cam.updateMatrixWorld();let depth=null;
 if(s.depth){const cv=CLOUDS.map(([c])=>c.visible),sv=SMOKE.map(o=>o.s.visible);CLOUDS.forEach(([c])=>c.visible=false);SMOKE.forEach(o=>o.s.visible=false);sky.visible=false;moon.visible=false;const bv=[G.bil_sup.visible,G.bil_cara.visible];G.bil_sup.visible=G.bil_cara.visible=false;
  r.setRenderTarget(DRT);r.render(scene,cam);r.setRenderTarget(null);DQ.material.uniforms.cn.value=cam.near;DQ.material.uniforms.cf.value=cam.far;r.render(DS,GC);
  depth=r.domElement.toDataURL('image/png');CLOUDS.forEach(([c],i)=>c.visible=cv[i]);SMOKE.forEach((o,i)=>o.s.visible=sv[i]);sky.visible=true;moon.visible=(window.__night||0)>.02;G.bil_sup.visible=bv[0];G.bil_cara.visible=bv[1];}
 r.render(scene,cam);P0.reverse().forEach(([o,q,p])=>{o.rotation.copy(q);o.position.copy(p);});HID.forEach(o=>o.visible=true);SC0.forEach(([o,v])=>o.scale.copy(v));MOV.forEach(([o,d])=>{o.position.x-=d[0];o.position.y-=d[1];o.position.z-=d[2];});
 return {img:s.noimg?null:r.domElement.toDataURL('image/jpeg',.92),depth,sun:window.__sd.toArray(),cam:{m:cam.matrixWorldInverse.toArray(),pr:cam.projectionMatrix.toArray()}};};
// distancia (z de vista, metros) codificada en RGB de 24 bits: d = (R*65536+G*256+B)/16777215*400  (igual que scene85)
const DRT=new THREE.WebGLRenderTarget(W,H,{depthTexture:new THREE.DepthTexture(W,H,THREE.UnsignedIntType)});
const GC=new THREE.OrthographicCamera(-1,1,1,-1,0,1);
const DS=new THREE.Scene();const DQ=new THREE.Mesh(new THREE.PlaneGeometry(2,2),new THREE.ShaderMaterial({depthTest:false,depthWrite:false,toneMapped:false,uniforms:{tD:{value:DRT.depthTexture},cn:{value:.05},cf:{value:900}},
 vertexShader:'varying vec2 vU;void main(){vU=uv;gl_Position=vec4(position.xy,0.,1.);}',
 fragmentShader:`#include <packing>
uniform sampler2D tD;uniform float cn,cf;varying vec2 vU;
void main(){float z=texture2D(tD,vU).x;float d=z>=1.?400.:-perspectiveDepthToViewZ(z,cn,cf);float v=clamp(d/400.,0.,1.)*16777215.;
 float R=floor(v/65536.),G=floor((v-R*65536.)/256.),B=v-R*65536.-G*256.;gl_FragColor=vec4(R/255.,G/255.,B/255.,1.);}`}));DS.add(DQ);
// HGT(x,z): altura del suelo (rayo hacia abajo contra el escenario; ignora cuerdas, hojas y personajes)
const _rc=new THREE.Raycaster();
window.HGT=(x,z)=>{const L=[];scene.traverse(o=>{if(o.isMesh&&o.visible&&o.material.type!=='ShaderMaterial'&&!o.isSprite&&!/^(hojas|cuerda|tend|matas|alambradas|ojo_|copas|cables|bandera|fusil|poste|farol|techo)/.test(o.name)&&!/^(hojas|cuerda|matas|alambradas|copas|bandera|fusil|poste|farol)/.test(o.parent&&o.parent.name||''))L.push(o);});
 _rc.set(new THREE.Vector3(x,60,z),new THREE.Vector3(0,-1,0));const h=_rc.intersectObjects(L,false);return h.length?h[0].point.y:0;};

