// scene88.js — EL DORMILÓN: trinchera de OTOÑO (Blender trinchera88.py → GLB), derivada de scene82.js; SHOT devuelve además profundidad y sol (para DRAW2).
// Antes: scene82.js v3 — trinchera de dibujo animado (Blender → GLB). Toon de 3 tonos + contorno de tinta + cielo pintado con nubes,
// humo a lo lejos y tres ambientes: 'dia' (azul con nubes), 'tarde' (atardecer rosa-naranja) y 'noche' (luna, farolillos y vela).
import * as THREE from 'three';
import {mergeVertices} from 'three/addons/utils/BufferGeometryUtils.js';
import {build,gy,HZ,HY,VX,KX} from './campo90.js';
import {tanques} from './tanque90.js';
const INFO88={poste:[0,-50,0],agujero:[0,-50,-1],humos:[[-4.6,.75,2.7,.07]]};window.FLAG_POS=[-6.9,0,-1.9];window.FLAG_ROT=-.12;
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
 wicker:tex(256,256,(g,w,h)=>{g.fillStyle='#a8784a';g.fillRect(0,0,w,h);grain(g,w,h,14,['#8a5e36','#c89462'],false,.5);},2),
 blanket:tex(256,256,(g,w,h)=>{g.fillStyle='#7a5a44';g.fillRect(0,0,w,h);g.fillStyle='#a8343a';for(let y=30;y<h;y+=90){g.fillRect(0,y,w,10);}g.fillStyle='#e8d8b0';for(let y=48;y<h;y+=90){g.fillRect(0,y,w,4);}},1.4),
 floor:tex(512,512,(g,w,h)=>{g.fillStyle='#a8683a';g.fillRect(0,0,w,h);for(let i=0;i<8;i++){g.fillStyle=i%2?'#9a5c30':'#b4733f';g.fillRect(i*w/8,0,w/8-3,h);}grain(g,w,h,30,['#8a4e26','#c4824a'],true,.35);},.8),
 wallp:tex(256,256,(g,w,h)=>{g.fillStyle='#e8d8a8';g.fillRect(0,0,w,h);for(let x=0;x<w;x+=64){g.fillStyle='#d4bf88';g.fillRect(x,0,26,h);}for(let y=20;y<h;y+=64)for(let x=45;x<w;x+=64){g.fillStyle='#b8505a';g.beginPath();g.arc(x,y,6,0,7);g.fill();g.fillStyle='#6a8a4a';g.fillRect(x-1,y+6,2,10);}},1.2),
 door:tex(256,256,(g,w,h)=>{g.fillStyle='#7a3e22';g.fillRect(0,0,w,h);grain(g,w,h,24,['#5e2c16','#94502e'],true,.45);},1.2),
 wall:tex(256,256,(g,w,h)=>{g.fillStyle='#f0e2c4';g.fillRect(0,0,w,h);blot(g,w,h,14,['#dccaa4'],14,40,.4);},.5),
};
const MAT={
 plank:{map:T.plank},post:{map:T.post},duck:{map:T.duck},sandbag:{map:T.sandbag},sandbag2:{map:T.sandbag2},grass:{map:T.grass},dirt:{map:T.dirt},mudwall:{map:T.mudwall},
 crate:{map:T.crate},tree:{map:T.tree},canvas:{map:T.canvas},wall:{map:T.wall},chalk:{map:T.chalk},wicker:{map:T.wicker},blanket:{map:T.blanket},floor:{map:T.floor},wallp:{map:T.wallp},door:{map:T.door},coat:{map:T.canvas,color:0x8a8468},
 stake:{color:0x7a5232},iron:{color:0x3e3c3a},birch:{color:0xf0ece2},leafy:{color:0xf2c232},leafo:{color:0xe88a2a},leafr:{color:0xc8442a},leafg:{color:0xa8a83a},
 steel:{color:0x6a7078},plate:{color:0x5d6450},camo1:{color:0x7c6e4a},camo2:{color:0x3f4b35},camo3:{color:0x66603f},lead:{color:0xdcdfe2},steel2:{color:0xc8ccd0},rifle:{color:0x2e2c2c},riflew:{color:0x8a4e26},rope:{color:0xd8c08a},cord:{color:0xf4ecd0},stove:{color:0x2a2624},phone:{color:0x5a4a30},
 eye:{color:0x0a0808},doorf:{color:0x8e4a2a},brass:{color:0xd8b048},peep:{color:0xfff4c0,emissive:0xffeaa0,emissiveIntensity:1.2},rug:{color:0x8a2a32},frame:{color:0x5a3018},paint:{color:0x6a9ac0},
 lamp:{color:0xf4e8c0},comb:{color:0x2f6fdc},sign1:{color:0xe8d8b0},sign2:{color:0xe8d8b0},sign3:{color:0xe8d8b0},sign4:{color:0xe8d8b0},sock:{color:0xc8c0b0},sock2:{color:0x8a4a3a},sackm:{color:0xd8c8a0},flagE:{color:0x2a2a2a},shade:{color:0xf0d890,emissive:0x8a6a20,emissiveIntensity:.6},curtain:{color:0x4a6a8a},glass:{color:0xd8eef8,emissive:0x8ab0d0,emissiveIntensity:.5},pillow:{color:0xf4f0e6},ceil:{color:0xf2e6cc},wains:{color:0x7a4426},clockf:{color:0xfaf6e8},vase:{color:0x3a6aa8},shoe:{color:0x3a2416},dmat:{color:0x9a7a48},photo:{color:0xc8a878},mirror:{color:0xbcd8e4,emissive:0x5a7a8a,emissiveIntensity:.35},cat:{color:0xe08a3a},book1:{color:0x8a2a2a},book2:{color:0x2a5a3a},book3:{color:0xc8a040},mug:{color:0xe8e0d0},jar:{color:0xa86a3a},
 rust:{color:0xa05c34},metal:{color:0x5c6068},tin:{color:0xa4a49c},water:{color:0x6a9cc0},dark:{color:0x1c1410},wire:{color:0x2a2420},
 candle:{color:0xf6ecd2,emissive:0x6a4010,emissiveIntensity:.5},flame:{color:0xffe090,emissive:0xffb040,emissiveIntensity:2.5},
 tuft:{color:0x6aa83c},leaf:{color:0x78b844},leaf2:{color:0x5e9c36},hill:{color:0x8fc05c},hill2:{color:0xa9c96c},poppy:{color:0xe8342a},
 roof:{color:0xc8573a},balloon:{color:0xd8c696},flagb:{color:0x2a4ea8},net:{color:0x7a7444,side:THREE.DoubleSide},barb:{color:0x6c6660},leafd:{color:0xc4893a},leafb:{color:0x8e6236},stone:{color:0xa49c8e},flagw:{color:0xf4f4f0},flagr:{color:0xd8302a}};
const NOINK=/^(arpa_cuerdas|alambradas|campo|nomansland|behind|colinas|matas|tallos|amapolas|charcos|cables|llama|farol_luz|hojas|cuerda|mimbre|mirilla_luz|ojo_|nido_red)/;   // v8: la red es una sola cara: su contorno salía como una lona NEGRA vista de lado
const NOSHADOW=/^(techo|nido_red|campo|nomansland|behind|colinas|charcos|cables|hojas|ojo_|mirilla_luz)/;
const gm=new Uint8Array([90,90,90,255,175,175,175,255,255,255,255,255]);const GRAD=new THREE.DataTexture(gm,3,1,THREE.RGBAFormat);GRAD.minFilter=GRAD.magFilter=THREE.NearestFilter;GRAD.needsUpdate=true;
function boxUV(geo,rep){const p=geo.attributes.position,n=geo.attributes.normal,uv=new Float32Array(p.count*2);for(let i=0;i<p.count;i++){const ax=Math.abs(n.getX(i)),ay=Math.abs(n.getY(i)),az=Math.abs(n.getZ(i));let u,v;
 if(ay>=ax&&ay>=az){u=p.getX(i);v=p.getZ(i);}else if(ax>=az){u=p.getZ(i);v=p.getY(i);}else{u=p.getX(i);v=p.getY(i);}uv[i*2]=u*rep;uv[i*2+1]=v*rep;}geo.setAttribute('uv',new THREE.BufferAttribute(uv,2));}
// ---------- luces ----------
const hemi=new THREE.HemisphereLight(0xd6e8ff,0x8a6a4a,1.2);scene.add(hemi);
const sun=new THREE.DirectionalLight(0xfff0d8,2.2);sun.castShadow=true;sun.shadow.mapSize.set(3072,3072);Object.assign(sun.shadow.camera,{left:-17,right:17,top:17,bottom:-17,near:1,far:160});sun.shadow.bias=-.0005;sun.shadow.normalBias=.02;scene.add(sun);scene.add(sun.target);
const candle=new THREE.PointLight(0xffa850,0,5,1.5);candle.position.set(6.4,1.9,2.2);candle.distance=11;candle.castShadow=false;candle.castShadow=true;scene.add(candle);
const LANT=[[-4.6,2.7,.7],[-14,-3,1.2]].map(([x,z,y])=>{const l=new THREE.PointLight(0xffb060,0,8,1.3);l.position.set(x,y,z);scene.add(l);return l;});
// ---------- cielo pintado ----------
const skyU={top:{value:new THREE.Color()},mid:{value:new THREE.Color()},hor:{value:new THREE.Color()},sunDir:{value:new THREE.Vector3(0,.3,-1)},sunCol:{value:new THREE.Color()},sunSize:{value:.02},glow:{value:.3},stars:{value:0}};
const sky=new THREE.Mesh(new THREE.SphereGeometry(700,48,24),new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,fog:false,uniforms:skyU,
 vertexShader:'varying vec3 vD;void main(){vD=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:`uniform vec3 top,mid,hor,sunCol,sunDir;uniform float sunSize,glow,stars;varying vec3 vD;
 float h(vec3 p){return fract(sin(dot(p,vec3(12.9898,78.233,37.719)))*43758.5453);}
 void main(){float y=max(vD.y,0.);vec3 c=mix(hor,mid,smoothstep(0.,.22,y));c=mix(c,top,smoothstep(.2,.75,y));
  float d=distance(vD,normalize(sunDir));c+=sunCol*glow*exp(-d*4.);if(sunSize>0.)c=mix(c,sunCol,1.-smoothstep(sunSize*.85,sunSize,d));
  vec3 q=floor(vD*260.);float s=step(.996,h(q))*stars*stars*stars*smoothstep(.05,.3,y);c+=vec3(s);gl_FragColor=vec4(c,1.);
#include <colorspace_fragment>
}`}));
sky.renderOrder=-10;scene.add(sky);
// nubes de algodón (billboards pintados)
function cloudTex(seed){return tex(512,256,(g,w,h)=>{const P=[];for(let i=0;i<9;i++){const x=90+i*40+rnd()*20,r=50+rnd()*45*(1-Math.abs(i-4)/6);P.push([x,175-r*.55,r]);}
 g.fillStyle='#ffffff';P.forEach(([x,y,r])=>{g.beginPath();g.arc(x,y,r,0,7);g.fill();});g.beginPath();g.ellipse(256,170,190,40,0,0,7);g.fill();g.clearRect(0,200,w,h);
 g.globalCompositeOperation='source-atop';const gr=g.createLinearGradient(0,60,0,200);gr.addColorStop(0,'rgba(255,255,255,0)');gr.addColorStop(.55,'rgba(150,160,200,0)');gr.addColorStop(1,'rgba(120,130,180,.55)');g.fillStyle=gr;g.fillRect(0,0,w,h);
 g.globalCompositeOperation='source-over';});}
const CT=[cloudTex(1),cloudTex(2),cloudTex(3)];const CLOUDS=[];
for(let i=0;i<16;i++){const m=new THREE.SpriteMaterial({map:CT[i%3],transparent:true,depthWrite:false,fog:false});const s=new THREE.Sprite(m);const a=-Math.PI*.95+i/16*Math.PI*1.9+(rnd()-.5)*.2;const R=380+rnd()*120;
 s.position.set(Math.sin(a)*R,110+rnd()*150,-Math.cos(a)*R);const k=70+rnd()*60;s.scale.set(k*2,k,1);scene.add(s);CLOUDS.push([s,s.position.clone()]);}
// columnas de humo a lo lejos (como las referencias)
const smokeT=tex(128,128,(g,w,h)=>{const gr=g.createRadialGradient(64,64,4,64,64,62);gr.addColorStop(0,'rgba(70,64,64,.95)');gr.addColorStop(.6,'rgba(80,72,72,.7)');gr.addColorStop(1,'rgba(80,72,72,0)');g.fillStyle=gr;g.fillRect(0,0,w,h);});
const SMOKE=[];for(const [x,z] of [])for(let k=0;k<14;k++){const m=new THREE.SpriteMaterial({map:smokeT,transparent:true,depthWrite:false,opacity:.75});const s=new THREE.Sprite(m);scene.add(s);SMOKE.push({s,x,z,k,ph:rnd()*6});}
function smoke(t){SMOKE.forEach(o=>{const u=((o.k/14)+t*.05)%1;const sc=2+u*9;o.s.position.set(o.x+u*6+Math.sin(o.ph+u*5)*1.2,2.2+u*22,o.z);o.s.scale.set(sc,sc,1);o.s.material.opacity=.75*(1-u)*Math.min(1,u*8);});}
// luna
const moonT=tex(256,256,(g,w,h)=>{const gr=g.createRadialGradient(128,128,40,128,128,128);gr.addColorStop(0,'rgba(255,250,220,.5)');gr.addColorStop(1,'rgba(255,250,220,0)');g.fillStyle=gr;g.fillRect(0,0,w,h);g.fillStyle='#fff8dc';g.beginPath();g.arc(128,128,46,0,7);g.fill();g.fillStyle='rgba(220,210,180,.6)';[[112,116,10],[140,140,7],[132,106,5]].forEach(([x,y,r])=>{g.beginPath();g.arc(x,y,r,0,7);g.fill();});});
const moon=new THREE.Sprite(new THREE.SpriteMaterial({map:moonT,transparent:true,depthWrite:false,fog:false}));moon.scale.set(110,110,1);scene.add(moon);
const MOODS={
 tarde90:{top:'#5f97cf',mid:'#a9cbe0',hor:'#f7dfae',sun:[-.62,.46,.52],sunCol:'#ffe3a0',sunI:2.5,sunL:'#ffe0ae',hemi:['#e6e8ea','#8a7450',1.15],fog:['#efdcb4',60,260],glow:.4,ss:0,cl:['#fff0d8',1],stars:0,smoke:0},
 noche90:{top:'#101c40',mid:'#22376c',hor:'#4a639a',sun:[-.55,.62,.42],sunCol:'#c8d8ff',sunI:.95,sunL:'#a9beff',hemi:['#6a82c4','#2a2a34',.85],fog:['#34467a',40,230],glow:.12,ss:0,cl:['#7486bc',.75],stars:1,smoke:0},
 alba90:{top:'#86b3d4',mid:'#c0dae5',hor:'#dbe8e8',sun:[.5,.42,-.62],sunCol:'#fff0cc',sunI:2.3,sunL:'#ffeccc',hemi:['#eef0ea','#97895f',1.3],fog:['#f3ecd9',45,240],glow:.12,ss:0,cl:['#fffaf0',.0],stars:0,smoke:0},
 dia90:{top:'#6aa5d8',mid:'#aed2e6',hor:'#f3ecd4',sun:[-.5,.6,.45],sunCol:'#fff2cc',sunI:2.4,sunL:'#fff0d2',hemi:['#e6eef4','#8f8058',1.25],fog:['#ece6cf',60,260],glow:.25,ss:0,cl:['#ffffff',1],stars:0,smoke:0},
 valle90:{top:'#5f9fcf',mid:'#b4d2da',hor:'#f2dfae',sun:[-.45,.5,.6],sunCol:'#ffeab4',sunI:2.45,sunL:'#ffe9c0',hemi:['#e8eaea','#8f7c50',1.2],fog:['#ecdcb0',50,240],glow:.35,ss:0,cl:['#fff4e0',0],stars:0,smoke:0},
 cocina90:{top:'#efe7d6',mid:'#efe7d6',hor:'#efe7d6',sun:[-.45,.7,.75],sunCol:'#fff6e0',sunI:1.9,sunL:'#fff2d8',hemi:['#fff6e6','#c0a880',1.45],fog:['#f4ecdc',60,240],glow:0,ss:0,cl:['#ffffff',0],stars:0,smoke:0},
 selva:{top:'#7fb4d8',mid:'#bcd8d8',hor:'#dfe6c2',sun:[-.42,.78,.46],sunCol:'#fff2c0',sunI:2.35,sunL:'#fff0c8',hemi:['#dcebd6','#6f6a44',1.25],fog:['#c3d2a4',11,46],glow:.25,ss:0,cl:['#ffffff',0],stars:0,smoke:0},
 jardin:{top:'#5a9ad6',mid:'#9ccbe8',hor:'#f0ecd2',sun:[-.5,.7,.5],sunCol:'#fff6d8',sunI:2.35,sunL:'#fff2d2',hemi:['#e4eef6','#8a8458',1.25],fog:['#dfe8dc',40,160],glow:.25,ss:0,cl:['#ffffff',1],stars:0,smoke:0},
 mediodia:{top:'#3f86d8',mid:'#86c0ee',hor:'#e6eef0',sun:[-.4,.75,.5],sunCol:'#fff6d8',sunI:2.4,sunL:'#fff2da',hemi:['#d8ecff','#9a7a56',1.25],fog:['#dce8ee',90,480],glow:.2,ss:0,cl:['#ffffff',1],stars:0,smoke:.6},
 otono:{top:'#3a70c8',mid:'#8cb4e0',hor:'#f6dcaa',sun:[-.6,.42,.45],sunCol:'#ffe6a8',sunI:2.5,sunL:'#ffd294',hemi:['#e8e8f0','#7a5a40',1.1],fog:['#e8dcc0',90,480],glow:.45,ss:.03,cl:['#ffe4c8',1],stars:0,smoke:.8},
 dia:{top:'#3f8fe0',mid:'#7fbdf0',hor:'#d6ecf6',sun:[-.45,.62,.55],sunCol:'#fff6d8',sunI:2.4,sunL:'#fff0d4',hemi:['#d8ecff','#9a7a56',1.25],fog:['#d6e8f0',40,260],glow:.25,ss:.0,cl:['#ffffff',1],stars:0,smoke:.6},
 tarde:{top:'#5a5aa0',mid:'#e8909a',hor:'#ffc276',sun:[-.5,.16,.6],sunCol:'#ffd890',sunI:2.6,sunL:'#ffb070',hemi:['#ffc8c0','#7a5040',1.0],fog:['#f2b08c',35,230],glow:.9,ss:.035,cl:['#ffd0c0',1],stars:0,smoke:.85},
 noche:{top:'#0c1638',mid:'#1e3068',hor:'#3a508a',sun:[-.75,.42,-.3],sunCol:'#c8d8ff',sunI:.9,sunL:'#9ab4ff',hemi:['#5a72c0','#1e1a28',.75],fog:['#22305a',25,200],glow:.15,ss:0,cl:['#6a7ab0',.8],stars:1,smoke:.35}};
let MOOD='dia';
// mood(m): m = 'dia' | 'tarde' | 'noche' o [a, b, k] (mezcla de a hacia b, k 0..1) para pasar de un ambiente a otro SIN corte
function mood(m){const A=Array.isArray(m)?MOODS[m[0]]:MOODS[m],B=Array.isArray(m)?MOODS[m[1]]:A,k=Array.isArray(m)?m[2]:0;const name=Array.isArray(m)?(k<.5?m[0]:m[1]):m;MOOD=name;
 const C=(a,b)=>new THREE.Color(a).lerp(new THREE.Color(b),k),L=(a,b)=>a+(b-a)*k,night=((A===MOODS.noche||A===MOODS.noche90)?1-k:0)+((B===MOODS.noche||B===MOODS.noche90)?k:0);
 skyU.top.value.copy(C(A.top,B.top));skyU.mid.value.copy(C(A.mid,B.mid));skyU.hor.value.copy(C(A.hor,B.hor));const sd=new THREE.Vector3(...A.sun).normalize().lerp(new THREE.Vector3(...B.sun).normalize(),k).normalize();skyU.sunDir.value.copy(sd);skyU.sunCol.value.copy(C(A.sunCol,B.sunCol));skyU.glow.value=L(A.glow,B.glow);skyU.sunSize.value=L(A.ss,B.ss);skyU.stars.value=L(A.stars,B.stars);
 sun.color.copy(C(A.sunL,B.sunL));sun.intensity=L(A.sunI,B.sunI);hemi.color.copy(C(A.hemi[0],B.hemi[0]));hemi.groundColor.copy(C(A.hemi[1],B.hemi[1]));hemi.intensity=L(A.hemi[2],B.hemi[2]);scene.fog=new THREE.Fog(C(A.fog[0],B.fog[0]),L(A.fog[1],B.fog[1]),L(A.fog[2],B.fog[2]));
 CLOUDS.forEach(([s])=>{s.material.color.copy(C(A.cl[0],B.cl[0]));s.material.opacity=L(A.cl[1],B.cl[1]);});SMOKE.forEach(o=>o.s.material.color.copy(C(A===MOODS.noche?'#556':'#fff',B===MOODS.noche?'#556':'#fff')));
 moon.visible=night>.02;moon.material.opacity=Math.min(1,night);moon.position.set(150,330,-560);
 LANT.forEach(l=>l.intensity=5*night);candle.intensity=6*night;window.__night=night;
 window.__sd=sd;}
// ---------- contorno de tinta ----------
const inkM=new THREE.ShaderMaterial({side:THREE.BackSide,fog:false,uniforms:{k:{value:.0024},col:{value:new THREE.Color('#2a1a14')}},
 vertexShader:'uniform float k;void main(){vec4 pp=vec4(position,1.);vec3 nn=normal;\n#ifdef USE_INSTANCING\npp=instanceMatrix*pp;nn=mat3(instanceMatrix)*nn;\n#endif\nvec4 mv=modelViewMatrix*pp;vec3 n=normalize(normalMatrix*nn);mv.xyz+=n*min(-mv.z,25.)*k;gl_Position=projectionMatrix*mv;}',
 fragmentShader:'uniform vec3 col;void main(){gl_FragColor=vec4(col,1.);}'});
const inkThin=inkM.clone();inkThin.uniforms={k:{value:.0005},col:inkM.uniforms.col};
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
window.INFO={};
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
const flagGrp=new THREE.Group();flagGrp.name='bandera';const flag=new THREE.Mesh(flagG,flagM);flag.castShadow=true;flag.position.y=4.95-FH/2;flagGrp.add(flag);const flagB=new THREE.Mesh(flagG,flagMB);flagB.position.copy(flag.position);flagGrp.add(flagB);
const postT=tex(128,512,(g,w,h)=>{g.fillStyle='#7a5434';g.fillRect(0,0,w,h);grain(g,w,h,30,['#5c3c22','#94683f','#6b4529'],true,.6);});
const pole=new THREE.Mesh(new THREE.CylinderGeometry(.055,.08,5.4,12),new THREE.MeshToonMaterial({map:postT,gradientMap:GRAD}));pole.position.y=5.4/2-.3;pole.castShadow=true;flagGrp.add(pole);
const knob=new THREE.Mesh(new THREE.SphereGeometry(.08,12,8),new THREE.MeshStandardMaterial({color:0x8a7a52,roughness:.5,metalness:.6}));knob.position.y=5.13;flagGrp.add(knob);
[4.93,4.0].forEach(y=>{const r=new THREE.Mesh(new THREE.TorusGeometry(.065,.012,6,14),new THREE.MeshStandardMaterial({color:0x6a6050,metalness:.6,roughness:.5}));r.rotation.x=Math.PI/2;r.position.y=y;flagGrp.add(r);});
const rope=new THREE.Mesh(new THREE.CylinderGeometry(.008,.008,4.4,5),new THREE.MeshStandardMaterial({color:0xcdbb92,roughness:1}));rope.position.set(.085,2.6,0);flagGrp.add(rope);
flagGrp.position.set(...FLAG_POS);flagGrp.rotation.y=window.FLAG_ROT??1.05;scene.add(flagGrp);
const fl=new THREE.PointLight(0xffd9a0,0,5,1.5);fl.position.set(FLAG_POS[0]+.6,FLAG_POS[1]+4.4,FLAG_POS[2]-1.2);scene.add(fl);
// mástil siempre recto EN PANTALLA (usuario: «está inclinado»): la perspectiva con la cámara mirando arriba/abajo inclina las verticales
// cerca del borde; se compensa girando el mástil sobre su base alrededor del eje de la cámara hasta que base y punta quedan en la misma x de pantalla.
const _fq=new THREE.Quaternion(),_fy=new THREE.Quaternion(),_fa=new THREE.Vector3(),_fb=new THREE.Vector3(),_ft=new THREE.Vector3();
function flagErr(ang){_fq.setFromAxisAngle(_fa,ang);flagGrp.quaternion.copy(_fq).multiply(_fy);flagGrp.updateMatrixWorld(true);
 _fb.set(0,-.3,0).applyMatrix4(flagGrp.matrixWorld).project(cam);_ft.set(0,5.1,0).applyMatrix4(flagGrp.matrixWorld).project(cam);
 if(_fb.z>1||_ft.z>1)return null;window.__flagOn=(Math.min(_fb.y,_ft.y)<1&&Math.max(_fb.y,_ft.y)>-1&&Math.min(_fb.x,_ft.x)<1&&Math.max(_fb.x,_ft.x)>-1);return Math.atan2((_ft.x-_fb.x)*cam.aspect,_ft.y-_fb.y);}
function uprightFlag(){const yaw=window.FLAG_ROT??1.05;_fy.setFromAxisAngle(new THREE.Vector3(0,1,0),yaw);cam.updateMatrixWorld();cam.getWorldDirection(_fa);
 let ang=0;for(let it=0;it<5;it++){const e=flagErr(ang);if(e===null||Math.abs(e)<.001)break;const d=(flagErr(ang+.01)-e)/.01;if(!isFinite(d)||Math.abs(d)<1e-3)break;ang=Math.max(-.4,Math.min(.4,ang-e/d));}
 flagErr(ang);window.__flagTilt=flagErr(ang);}
// ondear de tela: ondas que viajan hacia el extremo libre, más amplitud lejos del mástil, pliegues y caída por gravedad
function waveFlag(t){const a=flagG.attributes.position.array;fl.intensity=1.6*(window.__night||0);
 for(let i=0;i<a.length;i+=3){const x=flagP0[i],y=flagP0[i+1],u=x/FW,amp=Math.pow(u,1.15);
  const z=.20*Math.sin(x*3.0-t*5.2+y*.6)+.07*Math.sin(x*6.3-t*8.7-y*1.7)+.03*Math.sin(x*11-t*13+y*3.1)+.05*Math.sin(t*1.3+x*1.1);
  a[i+2]=amp*z;a[i]=x-amp*(.07+.04*Math.sin(t*5.2-x*3.0));a[i+1]=y-amp*(.10+.04*Math.sin(t*2.1+x*2))*(1+y*.3)+(amp*.03*Math.sin(x*6-t*7));}
 flagG.attributes.position.needsUpdate=true;flagG.computeVertexNormals();}
waveFlag(0);

// ---- v2: CARTELES con texto en español (planos encima de las tablas de trinchera88.py) y humo de la estufa y vapor de la cafetera ----
function signTex(txt,sub,w,h){return tex(512,Math.round(512*h/w),(g,W,Hh)=>{g.fillStyle='#ead9ae';g.fillRect(0,0,W,Hh);blot(g,W,Hh,14,['#d8c290','#f4e6c0'],10,40,.4);grain(g,W,Hh,8,['#c4a874'],false,.3);
 g.fillStyle='#2a1a10';g.textAlign='center';g.textBaseline='middle';let fs=Hh*(sub?.42:.6);g.font=`900 ${fs}px Arial Black, Impact, sans-serif`;while(g.measureText(txt).width>W*.9)g.font=`900 ${fs-=2}px Arial Black, Impact, sans-serif`;
 g.fillText(txt,W/2,Hh*(sub?.38:.52));if(sub){g.fillStyle='#a8241c';let f2=Hh*.3;g.font=`900 ${f2}px Arial Black, sans-serif`;while(g.measureText(sub).width>W*.9)g.font=`900 ${f2-=2}px Arial Black, sans-serif`;g.fillText(sub,W/2,Hh*.76);}
 g.strokeStyle='#5a3a1a';g.lineWidth=10;g.strokeRect(5,5,W-10,Hh-10);});}
const puffT=tex(128,128,(g,w,h)=>{const gr=g.createRadialGradient(64,64,4,64,64,62);gr.addColorStop(0,'rgba(235,232,228,.95)');gr.addColorStop(.6,'rgba(220,216,210,.6)');gr.addColorStop(1,'rgba(220,216,210,0)');g.fillStyle=gr;g.fillRect(0,0,w,h);});
const MUZ=(()=>{const a=new THREE.Vector3(...INFO88.poste),b=new THREE.Vector3(...INFO88.agujero);return a.clone().add(b.sub(a).normalize().multiplyScalar(1.0));})();const flashL=new THREE.PointLight(0xffd080,0,9,1.2);flashL.position.copy(MUZ);scene.add(flashL);window.MUZ=MUZ;
const PUFFS=[];[...(INFO88.humos||[]).map(([x,y,z,sz])=>[x,y,z,sz,14])].forEach(([x,y,z,sz,n])=>{for(let k=0;k<n;k++){const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:puffT,transparent:true,depthWrite:false,opacity:.7}));sp.name='humo_pequeño';scene.add(sp);PUFFS.push({sp,x,y,z,sz,k,n});}});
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
 terron:()=>{const g=new THREE.Group();const geo=new THREE.DodecahedronGeometry(.04,0);geo.scale(1,.7,1.2);const m=new THREE.Mesh(geo,TM(0xc9b07a));m.castShadow=true;g.add(m,new THREE.Mesh(geo,inkThin));return g;},
 humo3:()=>{const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:puffT,transparent:true,depthWrite:false,opacity:.7,color:0xe8e0d0}));return sp;},
 polvo3:()=>{const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:puffT,transparent:true,depthWrite:false,opacity:.7,color:0xd8c39a}));return sp;},
 chispa3:()=>{const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:puffT,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,color:0xffc860}));return sp;}};
// ---- v3 (88, correcciones del usuario 17-12): PEINE REALISTA con dientes que se doblan, DEDO bien hecho, CAJA de munición,
// FOGONAZO 3D y ANILLO de humo 3D (el disparo de la v2 era un dibujo «muy básico»). userData.upd(e) recibe los datos de cada plano.
const inkMid=inkM.clone();inkMid.uniforms={k:{value:.0011},col:inkM.uniforms.col};
const ADD=(g,geo,mat,ink=inkMid)=>{const m=new THREE.Mesh(geo,mat);m.castShadow=true;m.receiveShadow=true;g.add(m);if(ink)m.add(new THREE.Mesh(geo,ink));return m;};   // la tinta va DENTRO de la pieza (si no, se quedaba en el origen: mancha negra)
const carey=tex(512,256,(g,w,h)=>{g.fillStyle='#7a3e16';g.fillRect(0,0,w,h);for(let i=0;i<260;i++){const x=Math.random()*w,y=Math.random()*h,r=6+Math.random()*34;
 const c=['#3a1a08','#2a1206','#a85a20','#c87a2e','#5a2a0c'][i%5];g.fillStyle=c;g.globalAlpha=.35+Math.random()*.4;g.beginPath();g.ellipse(x,y,r*1.8,r*.7,Math.random()*.6-.3,0,7);g.fill();}g.globalAlpha=1;});
const T88=(c,e)=>new THREE.MeshToonMaterial(Object.assign({color:c,gradientMap:GRAD},e||{}));
Object.assign(O3MK,{
 // peine de carey de 30 cm, de pie sobre el lomo, púas hacia arriba (+y), a lo largo de x; 25 púas como los 25 cañones (mitad gruesa, mitad fina como un peine de verdad)
 peine3:()=>{const g=new THREE.Group();const M=T88(0xffffff,{map:carey});const L=.30,Hs=.034,T=.009,NT=25;
  const sh=new THREE.Shape();const r=.012;sh.moveTo(-L/2+r,0);sh.lineTo(L/2-r,0);sh.quadraticCurveTo(L/2,0,L/2,r);sh.lineTo(L/2,Hs-.004);sh.quadraticCurveTo(L/2,Hs,L/2-.006,Hs);
  sh.lineTo(-L/2+.006,Hs);sh.quadraticCurveTo(-L/2,Hs,-L/2,Hs-.004);sh.lineTo(-L/2,r);sh.quadraticCurveTo(-L/2,0,-L/2+r,0);
  const sg=new THREE.ExtrudeGeometry(sh,{depth:T,bevelEnabled:true,bevelThickness:.0025,bevelSize:.0022,bevelSegments:3,curveSegments:8});sg.translate(0,0,-T/2);ADD(g,sg,M);
  const lab=new THREE.Mesh(new THREE.BoxGeometry(L*.86,.0025,T*1.02),T88(0x2a1206));lab.position.y=Hs*.35;g.add(lab);   // filete oscuro grabado en el lomo
  const teeth=[];const W0=L-.024;
  for(let i=0;i<NT;i++){const fine=i>=13;const tl=fine?.062:.07,wb=fine?.0062:.0078,wt=fine?.0034:.0046;
   const pr=[];for(let k=0;k<=12;k++){const u=k/12;const w=(wb+(wt-wb)*u)/2;pr.push(new THREE.Vector2(w,u*tl));}
   for(let k=1;k<=5;k++){const a=k/5*Math.PI/2;pr.push(new THREE.Vector2(wt/2*Math.cos(a),tl+wt/2*Math.sin(a)));}   // punta redondeada
   const tg=new THREE.LatheGeometry(pr,10);tg.scale(1,1,T/wb*.9);
   const pv=new THREE.Group();pv.position.set(-W0/2+W0*i/(NT-1),Hs-.002,0);ADD(pv,tg,M);g.add(pv);teeth.push(pv);}
  g.userData.upd=e=>{const k=e.dk??-5,amp=e.amp??1;teeth.forEach((t,i)=>{let a=0;const d=k-i;
    if(d<-.5)a=0;else if(d<.5)a=-(.2*amp)*(1-Math.abs(d)*.5);                       // la púa que empuja el dedo, doblada hacia donde va
    else a=.085*amp*Math.exp(-d*.3)*Math.cos(d*2.4);                                  // las que ya soltó: vibran y se van calmando
    t.rotation.z=a;});};return g;},
 // dedo índice del arpista (de la punta, en el origen, hacia la mano, +y): tres falanges con nudillos, uña con borde blanco, pliegues,
 // el resto de la mano cerrada y el puño de la manga oliva. Mano de verdad para el primer plano del «Verás».
 dedo3:()=>{const g=new THREE.Group();const skin=T88(0xf2c6a0),skin2=T88(0xe7ac86),nail=T88(0xf7dcd2),nailT=T88(0xfff6ee),line=new THREE.MeshBasicMaterial({color:0x8a4a30});
  const seg=(r,l,y0,parent)=>{const gg=new THREE.CapsuleGeometry(r,l,6,16);const m=ADD(parent,gg,skin);m.position.y=y0+l/2+r*.2;return m;};
  const f1=new THREE.Group();g.add(f1);const f2=new THREE.Group();f2.position.y=.03;f1.add(f2);const f3=new THREE.Group();f3.position.y=.032;f2.add(f3);
  seg(.0088,.022,-.004,f1);seg(.0094,.024,-.006,f2);seg(.0100,.036,-.006,f3);
  f2.rotation.x=.16;f3.rotation.x=.12;   // dedo un poco curvado, relajado
  const ng=new THREE.SphereGeometry(.0078,16,10,0,Math.PI*2,0,Math.PI/2);ng.scale(1,1.55,.42);ng.rotateX(-Math.PI/2);const nm=new THREE.Mesh(ng,nail);nm.position.set(0,.012,-.0072);nm.rotation.x=Math.PI/2;f1.add(nm);{const ni=new THREE.Mesh(ng,inkThin);ni.position.copy(nm.position);ni.rotation.copy(nm.rotation);f1.add(ni);}
  const tip=new THREE.Mesh(new THREE.TorusGeometry(.0068,.0012,6,16,Math.PI),nailT);tip.position.set(0,.0005,-.0079);tip.rotation.set(Math.PI/2,0,Math.PI);f1.add(tip);
  for(const [pp,y] of [[f2,.0],[f3,.0],[f3,.004]]){const cr=new THREE.Mesh(new THREE.TorusGeometry(.0088,.00055,4,14,Math.PI*.8),line);cr.position.set(0,y,-.0004);cr.rotation.set(Math.PI/2,0,Math.PI*.1);pp.add(cr);}   // pliegues de los nudillos
  const hand=new THREE.Group();hand.position.y=.05;f3.add(hand);
  const pg=new THREE.SphereGeometry(1,20,14);pg.scale(.034,.05,.022);const palm=ADD(hand,pg,skin);palm.position.set(.018,.035,.004);
  for(let k=0;k<3;k++){const cg=new THREE.CapsuleGeometry(.0092,.02,5,12);const c=ADD(hand,cg,skin2);c.position.set(.02+k*.016,.0,.012);c.rotation.x=1.25;}   // los otros dedos, cerrados
  const th=ADD(hand,new THREE.CapsuleGeometry(.0098,.028,5,12),skin);th.position.set(-.014,.025,.012);th.rotation.set(.5,0,.55);   // pulgar
  const cuff=ADD(hand,new THREE.CylinderGeometry(.04,.044,.05,18),T88(0xa89a62));cuff.position.set(.018,.095,.004);   // puño de la guerrera oliva
  const btn=ADD(hand,new THREE.SphereGeometry(.006,10,8),T88(0xc89a3a));btn.position.set(.05,.1,.004);
  return g;},
 // caja de munición de madera con letrero estarcido, asas de cuerda y bisagras
 caja3:()=>{const g=new THREE.Group();const W=.62,H=.42,D=.38;const wood=tex(256,256,(q,w,h)=>{q.fillStyle='#a8743e';q.fillRect(0,0,w,h);for(let i=0;i<4;i++){q.fillStyle='#7a5028';q.fillRect(0,i*64,w,3);}
   for(let i=0;i<60;i++){q.strokeStyle=['#8e5e2e','#bc8a50'][i%2];q.globalAlpha=.4;q.beginPath();const y=Math.random()*h;q.moveTo(0,y);q.bezierCurveTo(w*.3,y+6,w*.6,y-6,w,y+3);q.stroke();}q.globalAlpha=1;});
  const front=tex(512,340,(q,w,h)=>{q.drawImage(wood.image,0,0,w,h);q.fillStyle='#2a1a10';q.textAlign='center';q.font='900 72px Arial Black, Impact, sans-serif';q.fillText('MUNICIÓN',w/2,h*.48);
   q.font='900 46px Arial Black, sans-serif';q.fillText('× 1000 · FRÁGIL',w/2,h*.75);q.strokeStyle='#2a1a10';q.lineWidth=8;q.strokeRect(30,30,w-60,h-60);});
  const mats=[T88(0xffffff,{map:wood}),T88(0xffffff,{map:wood}),T88(0xffffff,{map:wood}),T88(0xffffff,{map:wood}),T88(0xffffff,{map:front}),T88(0xffffff,{map:wood})];
  const b=ADD(g,new THREE.BoxGeometry(W,H,D),mats,inkM);b.position.y=H/2;
  const lid=ADD(g,new THREE.BoxGeometry(W+.03,.035,D+.03),T88(0x9a6634),inkM);lid.position.y=H+.017;
  for(const sx of [-1,1]){const st=ADD(g,new THREE.BoxGeometry(.04,H+.01,D+.012),T88(0x6a4420),inkM);st.position.set(sx*(W/2-.06),H/2,0);
   const rope=ADD(g,new THREE.TorusGeometry(.045,.008,6,14,Math.PI),T88(0xcdb48a),inkThin);rope.position.set(sx*(W/2+.012),H*.62,0);rope.rotation.set(0,Math.PI/2,0);}
  for(const sx of [-.18,.18]){const hg=ADD(g,new THREE.BoxGeometry(.06,.012,.05),T88(0x4a4a48),inkThin);hg.position.set(sx,H+.036,-D/2+.03);}
  g.userData.top=H+.035;return g;},
 // fogonazo de boca: núcleo blanco, llamarada en cono, cuatro pétalos de fuego en cruz y lenguas laterales; +y = dirección del disparo
 fogon3:()=>{const g=new THREE.Group();const A=(c,o)=>new THREE.MeshBasicMaterial({color:c,transparent:true,opacity:o,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide,toneMapped:false});
  const pet=tex(256,256,(q,w,h)=>{const gr=q.createRadialGradient(w/2,h*.85,4,w/2,h*.6,h*.6);gr.addColorStop(0,'rgba(255,255,240,1)');gr.addColorStop(.35,'rgba(255,214,90,1)');gr.addColorStop(.75,'rgba(255,120,30,.7)');gr.addColorStop(1,'rgba(255,80,10,0)');
   q.fillStyle=gr;q.beginPath();q.moveTo(w/2,h);q.bezierCurveTo(w*.05,h*.7,w*.32,h*.25,w/2,0);q.bezierCurveTo(w*.68,h*.25,w*.95,h*.7,w/2,h);q.fill();});
  const core=new THREE.Mesh(new THREE.SphereGeometry(.045,14,10),A(0xfffbe8,1));core.scale.set(1,1.6,1);core.position.y=.05;g.add(core);
  const cone=new THREE.Mesh(new THREE.ConeGeometry(.085,.62,16,1,true),A(0xff9a30,.8));cone.position.y=.33;cone.rotation.x=Math.PI;g.add(cone);       // chorro de fuego largo
  const cone2=new THREE.Mesh(new THREE.ConeGeometry(.045,.42,12,1,true),A(0xfff2c0,1));cone2.position.y=.22;cone2.rotation.x=Math.PI;g.add(cone2);   // corazón blanco
  const pm=new THREE.MeshBasicMaterial({map:pet,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide,toneMapped:false});
  for(let k=0;k<4;k++){const p=new THREE.Mesh(new THREE.PlaneGeometry(.12,.24),pm);const a=k/4*Math.PI*2+Math.PI/4;
   const piv=new THREE.Group();piv.rotation.y=a;p.rotation.x=-1.25;p.translateY(.12);piv.add(p);g.add(piv);}                                       // lenguas laterales en cruz
  for(let k=0;k<2;k++){const p=new THREE.Mesh(new THREE.PlaneGeometry(.22,.8),pm);p.rotation.y=k*Math.PI/2;p.position.y=.4;g.add(p);}
  return g;},
 // anillo de humo que sale de la boca (vórtice): +y = eje del anillo
 anillo3:()=>{const g=new THREE.Group();const geo=new THREE.TorusGeometry(.12,.026,10,32);geo.rotateX(Math.PI/2);const m=new THREE.Mesh(geo,T88(0xeee8dc,{transparent:true,opacity:.8,depthWrite:false}));g.add(m);g.userData.mat=m.material;
  g.userData.upd=e=>{m.material.opacity=e.o??.92;};return g;}
});
// ---- v2 del vídeo (usuario 17-12: «el clavado no se entiende», «la manivela tiene que girar»): CAÑÓN suelto 3D (origen = punto de la abrazadera de la tabla,
// +y = hacia la boca), MANIVELA que gira (e.a = ángulo en radianes; eje hacia la trinchera, +z) y CAJÓN abierto de donde salen los cañones.
Object.assign(O3MK,{
 canon3:()=>{const g=new THREE.Group();const st=T88(0x6a7078),st2=T88(0xc8ccd0),br=T88(0xd8b048),dk=T88(0x141414);
  const C=(y0,y1,r,m,seg=14)=>{const c=ADD(g,new THREE.CylinderGeometry(r,r,y1-y0,seg),m);c.position.y=(y0+y1)/2;return c;};
  C(-.12,1.33,.03,st);C(1.275,1.356,.041,st2);C(1.33,1.359,.019,dk,12);C(.3,.37,.038,br);C(.62,.66,.035,br);C(-.21,-.09,.042,br);
  const b=ADD(g,new THREE.SphereGeometry(.03,12,8),br);b.position.y=-.215;return g;},
 manivela3:()=>{const g=new THREE.Group();const br=T88(0xd8b048),wd=T88(0x7a4a24),ir=T88(0x3a3a3c);
  const hous=ADD(g,new THREE.BoxGeometry(.2,.26,.22),ir,inkM);hous.position.set(-.08,0,-.14);                        // caja de engranajes pegada a la tabla
  const ax=ADD(g,new THREE.CylinderGeometry(.035,.035,.22,12),br);ax.rotation.x=Math.PI/2;ax.position.z=.0;
  const rot=new THREE.Group();rot.position.z=.1;g.add(rot);
  const gear=ADD(rot,new THREE.CylinderGeometry(.11,.11,.035,18),br);gear.rotation.x=Math.PI/2;
  for(let k=0;k<12;k++){const t=ADD(rot,new THREE.BoxGeometry(.03,.03,.035),br,null);const a=k/12*Math.PI*2;t.position.set(Math.cos(a)*.12,Math.sin(a)*.12,0);t.rotation.z=a;}
  const arm=ADD(rot,new THREE.BoxGeometry(.06,.34,.04),br);arm.position.set(0,-.17,.04);
  const hd=ADD(rot,new THREE.CylinderGeometry(.03,.03,.18,10),wd);hd.rotation.x=Math.PI/2;hd.position.set(0,-.32,.13);
  const ball=ADD(rot,new THREE.SphereGeometry(.075,14,10),T88(0xc0302a));ball.position.set(0,-.32,.23);              // bola roja: se ve dar vueltas
  g.userData.upd=e=>{rot.rotation.z=e.a||0;};return g;},
 cajon3:()=>{const g=new THREE.Group();const W=.5,H=.32,D=1.5;const wd=T88(0xa8743e),wd2=T88(0x7a5028),paja=T88(0xe0c070);
  const bot=ADD(g,new THREE.BoxGeometry(W,.03,D),wd2,inkM);bot.position.y=.015;
  for(const sx of [-1,1]){const s=ADD(g,new THREE.BoxGeometry(.03,H,D),wd,inkM);s.position.set(sx*(W/2-.015),H/2,0);}
  for(const sz of [-1,1]){const s=ADD(g,new THREE.BoxGeometry(W,H,.03),wd,inkM);s.position.set(0,H/2,sz*(D/2-.015));}
  const lid=ADD(g,new THREE.BoxGeometry(W+.04,.03,D),wd2,inkM);lid.position.set(-W/2-.03,H*.55,0);lid.rotation.z=1.5;     // tapa abierta, apoyada en el costado
  for(let k=0;k<14;k++){const p=ADD(g,new THREE.CylinderGeometry(.004,.004,.14,4),paja,null);p.position.set((k%5-2)*.08,H-.04,(k*.37%1-.5)*D*.9);p.rotation.set(k*.7,0,1.2+k*.3);}
  g.userData.top=H;return g;}
});

// ================= 89 · objetos =================
const SELVA=build(scene,{GRAD,inkM,inkMid,inkThin,tex,blot});const TQ=await tanques(scene,{GRAD,inkM,inkMid,inkThin,tex});window.TQ=TQ;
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

// ================= 90 · objetos =================
const nubT=tex(128,128,(g,w,h)=>{const gr=g.createRadialGradient(50,46,6,64,64,62);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(.72,'rgba(255,255,255,1)');gr.addColorStop(.86,'rgba(235,235,235,1)');gr.addColorStop(.93,'rgba(210,205,200,.9)');gr.addColorStop(1,'rgba(200,200,200,0)');g.fillStyle=gr;g.fillRect(0,0,w,h);});
const NUBE=c=>()=>{const m=new THREE.Sprite(new THREE.SpriteMaterial({map:nubT,transparent:true,depthWrite:false,color:c}));return m;};
Object.assign(O3MK,{
 nubeB:NUBE(0xfbf8ee),nubeG:NUBE(0xb7aea0),nubeN:NUBE(0x5f5852),nubeF:NUBE(0xffb03a),nubeA:NUBE(0xffe9a0),nubeR:NUBE(0xe8742e),nubeT:NUBE(0xcdb283),
 // proyectil largo: +y = hacia delante; e.spin gira
 proy3:()=>{const g=new THREE.Group();const la=T88(0xd2a548),ac=T88(0x5d6552),cb=T88(0xb5593a);const pr=[[0,.62],[.012,.6],[.035,.5],[.06,.36],[.075,.2],[.08,.06],[.08,-.22],[.07,-.3],[0,-.3]].reverse().map(q=>new THREE.Vector2(...q));ADD(g,new THREE.LatheGeometry(pr,24),ac,inkMid);for(const [y,c] of [[-.12,cb],[-.2,cb]]){const m=ADD(g,new THREE.CylinderGeometry(.086,.086,.045,24),c,inkThin);m.position.y=y;}const f=ADD(g,new THREE.CylinderGeometry(.0815,.0815,.09,24),la,null);f.position.y=.0;for(let i=0;i<3;i++){const k=ADD(g,new THREE.BoxGeometry(.02,.16,.012),T88(0xfbf8ee),null);const a=i*2.094;k.position.set(Math.sin(a)*.081,-.02,Math.cos(a)*.081);k.rotation.y=a;}return g;},
 // aro de aire o de pintura: +y = eje; e.r radio, e.g grosor, e.o opacidad
 somb3:()=>{const t=tex(128,128,(g,w,h)=>{const q=g.createRadialGradient(64,64,8,64,64,62);q.addColorStop(0,'rgba(38,26,16,1)');q.addColorStop(.6,'rgba(38,26,16,.85)');q.addColorStop(1,'rgba(38,26,16,0)');g.clearRect(0,0,w,h);g.fillStyle=q;g.fillRect(0,0,w,h);});const geo=new THREE.CircleGeometry(1,32);geo.rotateX(-Math.PI/2);const m=new THREE.Mesh(geo,new THREE.MeshBasicMaterial({map:t,transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-4}));const g=new THREE.Group();g.add(m);g.userData.upd=e=>{const R=e.s??1;g.scale.set(R,1,R*.6);m.material.opacity=e.o??.4;};return g;},
 aroB3:()=>{const g=new THREE.Group();const geo=new THREE.TorusGeometry(1,.12,10,40);geo.rotateX(Math.PI/2);const m=new THREE.Mesh(geo,T88(0xfbf8ee,{transparent:true,depthWrite:false}));g.add(m);g.userData.upd=e=>{const R=e.r??.5;g.scale.set(R,R*(e.g??1),R);m.material.opacity=e.o??1;};return g;},
 // gota/salpicón de pintura
 gota3:()=>{const g=new THREE.Group();const geo=new THREE.SphereGeometry(.05,12,9);geo.scale(1,1.35,1);ADD(g,geo,T88(0xffffff,{emissive:0xe8e6e0,emissiveIntensity:.62}),inkThin);g.traverse(m=>{m.castShadow=false;});return g;},
 // trozo de chapa del tanque roto
 trozo3:()=>{const g=new THREE.Group();const geo=new THREE.TetrahedronGeometry(.2,1);geo.scale(1.3,.35,.9);ADD(g,geo,T88(0x5c5856),inkMid);return g;},
 eslab3:()=>{const g=new THREE.Group();ADD(g,new THREE.BoxGeometry(.16,.05,.4),T88(0x77716a),inkMid);return g;},
 punta3:()=>{const g=new THREE.Group();const c=T88(0x8a9270),d=T88(0x6b7549);const q=ADD(g,new THREE.CylinderGeometry(.066,.066,.34,16),c);q.position.y=.0;for(const [y,h,r] of [[-.2,.06,.098],[-.31,.12,.105]]){const m=ADD(g,new THREE.CylinderGeometry(r,r,h,16),d);m.position.y=y;}return g;},
 // vaso de leche: e.b = cuánto se «borra» contra la pared blanca (0..1), e.n = nivel, e.inc = vaivén de la leche
 vaso3:()=>{const g=new THREE.Group();const mk=new THREE.MeshBasicMaterial({color:0xf8f4ea,transparent:true}),sh=new THREE.MeshBasicMaterial({color:0xd9d2c0,transparent:true}),vi=new THREE.MeshBasicMaterial({color:0xcfe0e4,transparent:true,opacity:.35,depthWrite:false,side:THREE.DoubleSide});const ik=new THREE.ShaderMaterial({side:THREE.BackSide,fog:false,transparent:true,uniforms:{k:{value:.0032},col:inkM.uniforms.col,al:{value:1}},vertexShader:inkM.vertexShader,fragmentShader:'uniform vec3 col;uniform float al;void main(){gl_FragColor=vec4(col,al);}'});
  const vg=new THREE.CylinderGeometry(.155,.125,.46,28,1,true);vg.translate(0,.25,0);const lg=new THREE.CylinderGeometry(.143,.119,.36,28);lg.translate(0,.205,0);const l=new THREE.Mesh(lg,mk);l.castShadow=true;g.add(l);l.add(new THREE.Mesh(lg,ik));const s1=new THREE.Mesh(new THREE.CylinderGeometry(.1435,.1195,.355,10,1,true,.3,1.0).translate(0,.205,0),sh);g.add(s1);const v=new THREE.Mesh(vg,vi);g.add(v);const bo=new THREE.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{al:ik.uniforms.al},vertexShader:'varying float f;void main(){vec4 mv=modelViewMatrix*vec4(position,1.);f=abs(dot(normalize(normalMatrix*normal),normalize(mv.xyz)));gl_Position=projectionMatrix*mv;}',fragmentShader:'uniform float al;varying float f;void main(){gl_FragColor=vec4(.165,.102,.078,al*(1.-smoothstep(.2,.3,f)));}'});g.add(new THREE.Mesh(vg,bo));const rg=new THREE.TorusGeometry(.155,.006,6,34);rg.rotateX(Math.PI/2);const rm=new THREE.Mesh(rg,new THREE.MeshBasicMaterial({color:0x2a1a14,transparent:true}));rm.position.y=.48;g.add(rm);const tp=new THREE.Mesh(new THREE.CircleGeometry(.143,28),new THREE.MeshBasicMaterial({color:0xfffdf6,transparent:true}));tp.rotation.x=-Math.PI/2;tp.position.y=.386;g.add(tp);
  g.userData.upd=e=>{const b=e.b||0;ik.uniforms.al.value=Math.pow(1-b,1.4);sh.opacity=1-b;rm.material.opacity=Math.pow(1-b,1.4);vi.opacity=.35*(1-b);l.castShadow=b<.4;};return g;},
 // bola de fuego del disparo (varias capas), +y = dirección
 llam3:()=>{const g=new THREE.Group();const L=[];for(const [r,h,c,o] of [[.62,2.6,0xf07a2a,.95],[.44,2.0,0xffb63a,1],[.24,1.35,0xfff3c4,1]]){const geo=new THREE.SphereGeometry(1,18,14);const p=geo.attributes.position;for(let i=0;i<p.count;i++){const y=p.getY(i),a=Math.atan2(p.getZ(i),p.getX(i)),k=1+.22*Math.sin(a*5)*(.5+.5*y);p.setXYZ(i,p.getX(i)*k*r,(y*.5+.5)*h*(1+.14*Math.sin(a*4+1)),p.getZ(i)*k*r);}geo.computeVertexNormals();const m=new THREE.Mesh(geo,new THREE.MeshBasicMaterial({color:c,transparent:true,opacity:o}));g.add(m);if(r>.6)m.add(new THREE.Mesh(geo,inkMid));L.push(m);}
  for(let i=0;i<4;i++){const c=new THREE.ConeGeometry(.2,1.2,8);c.translate(0,.6,0);const m=new THREE.Mesh(c,new THREE.MeshBasicMaterial({color:0xffb63a}));m.rotation.set(0,i*Math.PI/2+.5,1.25,'YXZ');g.add(m);}g.userData.upd=e=>{L.forEach((m,i)=>{m.rotation.y=(e.sd||0)*(i+1);});};return g;},
 // farolillo en el suelo y sombra de brocha no hacen falta; bote de pintura en la mano
 bote3:()=>{const g=new THREE.Group();const a=ADD(g,new THREE.CylinderGeometry(.13,.12,.24,18),T88(0xa3a7a6),inkMid);const b=ADD(g,new THREE.CylinderGeometry(.132,.132,.11,18),T88(0x7d93a0),null);const c=ADD(g,new THREE.CylinderGeometry(.115,.115,.012,18),T88(0xfbf8ee,{emissive:0x8a867c,emissiveIntensity:.35}),null);c.position.y=.118;const t=ADD(g,new THREE.TorusGeometry(.13,.009,5,18,Math.PI),T88(0x6f7478),inkThin);t.position.y=.1;t.rotation.x=0;return g;},
});
const O3POOL={};const _Y=new THREE.Vector3(0,1,0),_d3=new THREE.Vector3(),_q3=new THREE.Quaternion(),_q4=new THREE.Quaternion();
function obj3(list){for(const k in O3POOL)O3POOL[k].forEach(o=>o.visible=false);const n={};
 for(const e of (list||[])){const pool=O3POOL[e.k]||(O3POOL[e.k]=[]);const i=n[e.k]=(n[e.k]||0);n[e.k]++;if(!pool[i]){const o=O3MK[e.k]();o.name='fx3_'+e.k;scene.add(o);pool[i]=o;}
  const o=pool[i];o.visible=true;o.position.set(...(e.p||[0,0,0]));const sc=e.s??1;
  if(o.isSprite){o.scale.set(sc,sc,1);o.material.opacity=e.o??.7;o.material.rotation=e.spin||0;continue;}
  o.scale.setScalar(sc);
  if(e.d&&/^(abanico3|perdigones3|ondaP3|bote3N)$/.test(e.k)){const Y=new THREE.Vector3(...e.d).normalize(),X=new THREE.Vector3().crossVectors(Y,_Y).normalize(),Z=new THREE.Vector3().crossVectors(X,Y);o.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(X,Y,Z));}
  else if(e.d){_d3.set(...e.d).normalize();_q3.setFromUnitVectors(_Y,_d3);_q4.setFromAxisAngle(_Y,e.spin||0);o.quaternion.copy(_q3).multiply(_q4);}
  else if(e.r)o.rotation.set(...e.r);
  if(o.userData.upd)o.userData.upd(e);}}
// nombre → objeto de nivel más alto con ese nombre (los del GLB están dentro de su grupo: antes «offs» solo miraba scene.children)
function topNamed(k){const out=[];scene.traverse(o=>{if(o.name&&o.name.startsWith(k)&&!(o.parent&&o.parent.name&&o.parent.name.startsWith(k)))out.push(o);});return out;}
// SHOT: {p, l, fov, mood, t}
window.PT=q=>{if(!q)return q;if(Array.isArray(q))return q.length===2?[q[0],gy(q[0],q[1]),q[1]]:q;const f=q.en==='canon'?TQ.punto:q.en==='casco'?TQ.enCasco:TQ.enTorre;const r=f(q.tq,...q.p);if(q.m)for(let i=0;i<3;i++)r[i]+=q.m[i];return r;};
window.SHOT=s=>{TQ.set((s.tanks||[]).map(e=>Object.assign({t:s.t},e)));s.p=PT(s.p);s.l=PT(s.l);(s.obj3||[]).forEach(e=>{e.p=PT(e.p);if(e.a){const q=PT(e.a);e.d=[q[0]-e.p[0],q[1]-e.p[1],q[2]-e.p[2]];}});mood(s.mood||'tarde90');SELVA.anim(s);{const zf=Math.min(1.25,Math.tan((s.fov||40)*Math.PI/360)/Math.tan(16*Math.PI/180));inkM.uniforms.k.value=s.ink??.0024*zf;inkThin.uniforms.k.value=.0005*zf;}   // el contorno se escala con el zoom: con teleobjetivo salía gordísimo (plantas de la plancha)
const HID=[];if(s.hide)scene.traverse(o=>{if(s.hide.some(h=>o.name&&o.name.startsWith(h))&&o.visible){o.visible=false;HID.push(o);}});cam.position.set(...s.p);cam.lookAt(...s.l);cam.fov=s.fov||40;cam.near=cam.fov>=20?.05:.05*Math.pow(20/cam.fov,2);/* teleobjetivo: más precisión de profundidad (motas en la plancha) */cam.updateProjectionMatrix();const t=s.t||0;const MOV=[];if(s.offs)for(const k in s.offs)if(k!=='ojo_canon')topNamed(k).forEach(o=>{o.position.x+=s.offs[k][0];o.position.y+=s.offs[k][1];o.position.z+=s.offs[k][2];MOV.push([o,s.offs[k]]);});obj3(s.obj3);
 flashL.intensity=s.flash||0;if(s.flashP)flashL.position.set(...s.flashP);
 sky.position.copy(cam.position);
 if(MOOD!=='noche'){const L=new THREE.Vector3(...s.l);sun.position.copy(L).addScaledVector(window.__sd,90);sun.target.position.copy(L);sun.target.updateMatrixWorld();}
 else{const L=new THREE.Vector3(...s.l);sun.position.copy(L).addScaledVector(window.__sd,90);sun.target.position.copy(L);sun.target.updateMatrixWorld();}
 CLOUDS.forEach(([c,p0])=>c.position.x=p0.x+t*1.5);smoke(t);puffs(t);waveFlag(t);uprightFlag();
 candle.intensity=(s.farol??1)*15*(window.__night||0)*(1+.12*Math.sin(t*23)+.08*Math.sin(t*37));
 cam.updateMatrixWorld();let depth=null;
 if(s.depth){const cv=CLOUDS.map(([c])=>c.visible),sv=SMOKE.map(o=>o.s.visible);CLOUDS.forEach(([c])=>c.visible=false);SMOKE.forEach(o=>o.s.visible=false);sky.visible=false;moon.visible=false;
  r.setRenderTarget(DRT);r.render(scene,cam);r.setRenderTarget(null);DQ.material.uniforms.cn.value=cam.near;DQ.material.uniforms.cf.value=cam.far;r.render(DS,GC);
  depth=r.domElement.toDataURL('image/png');CLOUDS.forEach(([c],i)=>c.visible=cv[i]);SMOKE.forEach((o,i)=>o.s.visible=sv[i]);sky.visible=true;moon.visible=(window.__night||0)>.02;}
 r.render(scene,cam);HID.forEach(o=>o.visible=true);MOV.forEach(([o,d])=>{o.position.x-=d[0];o.position.y-=d[1];o.position.z-=d[2];});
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
window.HGT=(x,z)=>gy(x,z);window.DONE=true;
