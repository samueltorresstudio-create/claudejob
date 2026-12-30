// scene87.js — BOMBAS DE REBOTE: fiordo con el ACORAZADO enemigo tras sus redes, AVIÓN bimotor con hélices que giran y la BOMBA-BARRIL que gira.
// Mismo estilo que scene82/86 (toon de 3 tonos + contorno de tinta + cielo pintado), y AGUA nueva (shader propio: olas, espuma, brillos del sol,
// reflejo del cielo) + efectos 3D: salpicaduras (corona de gotas, columna, anillos de espuma), estela de las hélices y HONGO de la explosión.
// SHOT(s) → {img, depth, sun, cam}. Campos: p, l, fov, t, mood, av {p,yaw,pitch,roll,prop,spin,bomb:false}, bomba {p,spin,rot}, splash [{p,k,s,col}],
// estela {k}, hongo {p,k,s}, flash, hide, show, chorro {p,k}.
import * as THREE from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {mergeVertices} from 'three/addons/utils/BufferGeometryUtils.js';
import GLB from './glb87.js';
import INFO87 from './info87.js';
const W=1080,H=1920;
const r=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});r.setPixelRatio(1);r.setSize(W,H);r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFSoftShadowMap;
r.toneMapping=THREE.NoToneMapping;r.outputColorSpace=THREE.SRGBColorSpace;document.body.appendChild(r.domElement);
const scene=new THREE.Scene();window.__SCENE=scene;window.__THREE=THREE;const cam=new THREE.PerspectiveCamera(40,W/H,.1,2600);
const rnd=(()=>{let s=87;return()=>(s=(s*16807)%2147483647)/2147483647;})();
function tex(w,h,draw,rep=1){const c=document.createElement('canvas');c.width=w;c.height=h;draw(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=8;t.userData.rep=rep;return t;}
const blot=(g,w,h,n,cols,r0,r1,a=.25)=>{for(let i=0;i<n;i++){g.globalAlpha=a*(.4+.6*rnd());g.fillStyle=cols[i%cols.length];g.beginPath();g.ellipse(rnd()*w,rnd()*h,r0+rnd()*(r1-r0),(r0+rnd()*(r1-r0))*(.5+rnd()*.5),rnd()*3,0,7);g.fill();}g.globalAlpha=1;};
const grain=(g,w,h,n,cols,vert,a=.5)=>{for(let i=0;i<n;i++){g.strokeStyle=cols[i%cols.length];g.globalAlpha=a*(.5+.5*rnd());g.lineWidth=1.5+rnd()*3;const p=rnd()*(vert?w:h);g.beginPath();
  if(vert){g.moveTo(p,0);g.bezierCurveTo(p+rnd()*14-7,h*.3,p+rnd()*14-7,h*.7,p+rnd()*8-4,h);}else{g.moveTo(0,p);g.bezierCurveTo(w*.3,p+rnd()*14-7,w*.7,p+rnd()*14-7,w,p+rnd()*8-4);}g.stroke();}g.globalAlpha=1;};
// ---------- texturas pintadas ----------
// camuflaje del avión: dos verdes/ocres en manchas grandes y SUAVES (nada de picos) + líneas de paneles y remaches
const camoT=tex(1024,1024,(g,w,h)=>{g.fillStyle='#6f7a46';g.fillRect(0,0,w,h);
 for(let i=0;i<14;i++){g.fillStyle=i%2?'#8a7a4a':'#4f5a34';g.globalAlpha=.95;g.beginPath();const cx=rnd()*w,cy=rnd()*h,R=90+rnd()*120;for(let k=0;k<=24;k++){const a=k/24*7,rr=R*(.75+.25*Math.sin(a*3+i));const x=cx+Math.cos(a)*rr*1.6,y=cy+Math.sin(a)*rr*.8;k?g.lineTo(x,y):g.moveTo(x,y);}g.closePath();g.fill();}
 g.globalAlpha=1;blot(g,w,h,80,['#ffffff','#000000'],10,40,.04);
 g.strokeStyle='rgba(30,34,18,.55)';g.lineWidth=3;for(let x=0;x<w;x+=128){g.beginPath();g.moveTo(x,0);g.lineTo(x,h);g.stroke();}for(let y=0;y<h;y+=170){g.beginPath();g.moveTo(0,y);g.lineTo(w,y);g.stroke();}
 g.fillStyle='rgba(30,34,18,.45)';for(let x=0;x<w;x+=128)for(let y=0;y<h;y+=12){g.beginPath();g.arc(x+6,y,1.6,0,7);g.fill();}
 for(let i=0;i<40;i++){g.strokeStyle='rgba(230,230,200,.18)';g.lineWidth=2;const x=rnd()*w,y=rnd()*h;g.beginPath();g.moveTo(x,y);g.lineTo(x+20+rnd()*40,y+rnd()*4);g.stroke();}},.22);
const bellyT=tex(512,512,(g,w,h)=>{g.fillStyle='#b7bdb6';g.fillRect(0,0,w,h);blot(g,w,h,30,['#a7ada6','#c7cdc6'],20,60,.3);g.strokeStyle='rgba(60,66,62,.5)';g.lineWidth=3;for(let x=0;x<w;x+=128){g.beginPath();g.moveTo(x,0);g.lineTo(x,h);g.stroke();}
 g.fillStyle='rgba(60,66,62,.45)';for(let x=0;x<w;x+=128)for(let y=0;y<h;y+=12){g.beginPath();g.arc(x+6,y,1.6,0,7);g.fill();}},.22);
const deckT=tex(1024,256,(g,w,h)=>{g.fillStyle='#c9a46e';g.fillRect(0,0,w,h);for(let i=0;i<16;i++){g.fillStyle=i%2?'#bf9862':'#d2ae78';g.fillRect(0,i*h/16,w,h/16-2);g.fillStyle='#5a4426';g.fillRect(0,(i+1)*h/16-2,w,2);
 for(let k=0;k<4;k++){const x=((i*137+k*311)%1000)/1000*w;g.fillRect(x,i*h/16,2,h/16);}}grain(g,w,h,40,['#a8834e','#dcb886'],false,.25);},.25);
const hullT=tex(1024,512,(g,w,h)=>{g.fillStyle='#8a929a';g.fillRect(0,0,w,h);blot(g,w,h,40,['#7d858e','#98a0a8','#7a7268'],20,80,.25);
 g.strokeStyle='rgba(50,56,62,.55)';g.lineWidth=3;for(let x=0;x<w;x+=170){g.beginPath();g.moveTo(x,0);g.lineTo(x,h);g.stroke();}for(let y=0;y<h;y+=128){g.beginPath();g.moveTo(0,y);g.lineTo(w,y);g.stroke();}
 for(let x=40;x<w;x+=85){g.fillStyle='#2a2e34';g.beginPath();g.arc(x,90,11,0,7);g.fill();g.strokeStyle='#c8ccd0';g.lineWidth=3;g.stroke();}
 for(let i=0;i<26;i++){const x=rnd()*w,y=100+rnd()*300;const gr=g.createLinearGradient(x,y,x,y+60+rnd()*90);gr.addColorStop(0,'rgba(120,70,40,.45)');gr.addColorStop(1,'rgba(120,70,40,0)');g.fillStyle=gr;g.fillRect(x-3,y,6+rnd()*5,150);}},.06);
const greyT=tex(512,512,(g,w,h)=>{g.fillStyle='#9aa1a8';g.fillRect(0,0,w,h);blot(g,w,h,30,['#8e959c','#a8afb6'],20,70,.3);g.strokeStyle='rgba(50,56,62,.45)';g.lineWidth=3;for(let x=0;x<w;x+=128){g.beginPath();g.moveTo(x,0);g.lineTo(x,h);g.stroke();}
 for(let y=0;y<h;y+=128){g.beginPath();g.moveTo(0,y);g.lineTo(w,y);g.stroke();}for(let i=0;i<14;i++){const x=rnd()*w,y=rnd()*h;const gr=g.createLinearGradient(x,y,x,y+80);gr.addColorStop(0,'rgba(120,70,40,.35)');gr.addColorStop(1,'rgba(120,70,40,0)');g.fillStyle=gr;g.fillRect(x-2,y,5,80);}},.15);
const winT=tex(512,128,(g,w,h)=>{g.fillStyle='#4a5058';g.fillRect(0,0,w,h);for(let x=8;x<w;x+=40){const gr=g.createLinearGradient(0,20,0,108);gr.addColorStop(0,'#cfe4f0');gr.addColorStop(1,'#5a7a90');g.fillStyle=gr;g.fillRect(x,20,30,88);g.fillStyle='rgba(255,255,255,.6)';g.fillRect(x+4,24,6,30);}},.5);
const rockT=tex(512,512,(g,w,h)=>{g.fillStyle='#7d7a74';g.fillRect(0,0,w,h);blot(g,w,h,60,['#6a6862','#928e86','#5e5a52'],15,70,.4);for(let i=0;i<50;i++){g.strokeStyle='rgba(40,38,34,.35)';g.lineWidth=2;const x=rnd()*w,y=rnd()*h;g.beginPath();g.moveTo(x,y);g.lineTo(x+rnd()*60-30,y+20+rnd()*40);g.stroke();}},.05);
const grassT=tex(512,512,(g,w,h)=>{g.fillStyle='#5e7a3e';g.fillRect(0,0,w,h);blot(g,w,h,60,['#506c34','#6e8a48','#7a7a44'],20,80,.35);},.04);
const snowT=tex(256,256,(g,w,h)=>{g.fillStyle='#f2f5f8';g.fillRect(0,0,w,h);blot(g,w,h,30,['#dfe6ee','#ffffff'],10,40,.5);},.05);
const pineT=tex(256,256,(g,w,h)=>{g.fillStyle='#2f5a3a';g.fillRect(0,0,w,h);for(let i=0;i<200;i++){g.strokeStyle=rnd()<.5?'#244a2e':'#3e6e46';g.lineWidth=2;const x=rnd()*w,y=rnd()*h;g.beginPath();g.moveTo(x,y);g.lineTo(x-6,y+10);g.moveTo(x,y);g.lineTo(x+6,y+10);g.stroke();}},1);
const woodT=tex(256,256,(g,w,h)=>{g.fillStyle='#a8452e';g.fillRect(0,0,w,h);for(let y=0;y<h;y+=24){g.fillStyle='#8a3624';g.fillRect(0,y,w,3);}grain(g,w,h,20,['#963a26','#bb5a40'],false,.3);},.4);
const woodT2=tex(256,256,(g,w,h)=>{g.fillStyle='#d8a848';g.fillRect(0,0,w,h);for(let y=0;y<h;y+=24){g.fillStyle='#b48838';g.fillRect(0,y,w,3);}grain(g,w,h,20,['#c4963c','#e6bc60'],false,.3);},.4);
const woodT3=tex(256,256,(g,w,h)=>{g.fillStyle='#ece4d0';g.fillRect(0,0,w,h);for(let y=0;y<h;y+=24){g.fillStyle='#c8bea8';g.fillRect(0,y,w,3);}},.4);
const sackT=tex(256,256,(g,w,h)=>{g.fillStyle='#c8b484';g.fillRect(0,0,w,h);g.globalAlpha=.12;for(let y=0;y<h;y+=6){g.fillStyle='#8a7450';g.fillRect(0,y,w,2);}g.globalAlpha=1;},1.2);
// bandera enemiga INVENTADA (sin símbolos reales): franjas negra y roja con un ancla blanca
const flagE=tex(512,320,(g,w,h)=>{g.fillStyle='#1c1c22';g.fillRect(0,0,w,h);g.fillStyle='#b8302a';g.fillRect(0,h*.33,w,h*.34);g.strokeStyle='#f4f0e6';g.lineWidth=16;g.lineCap='round';
 g.beginPath();g.moveTo(w/2,h*.2);g.lineTo(w/2,h*.78);g.moveTo(w/2-50,h*.32);g.lineTo(w/2+50,h*.32);g.stroke();g.beginPath();g.arc(w/2,h*.6,80,.25,Math.PI-.25);g.stroke();});
const T={camo:camoT,belly:bellyT,deck:deckT,hull:hullT,grey:greyT,win:winT,rock:rockT,grass:grassT,snow:snowT,pine:pineT,wood:woodT,wood2:woodT2,wood3:woodT3,sack:sackT};
const MAT={
 av_camo:{map:T.camo},av_bajo:{map:T.belly},av_vidrio:{color:0x9ec4d8,transparent:true,opacity:.32,depthWrite:false},av_marco:{color:0x56603a},av_metal:{color:0x6c7278},av_negro:{color:0x1e1e22},
 av_helice:{color:0x232326},av_punta:{color:0xf2c22e},av_spinner:{color:0x2a2c2e},av_escape:{color:0x6a4a3a},av_interior:{color:0x3a4030},av_asiento:{color:0x5a3a26},av_panel:{color:0x2a2c30},av_rueda:{color:0x1a1a1a},
 bomba:{color:0x6a7258},bomba_aro:{color:0x4a4e44},
 bq_casco:{map:T.hull},bq_rojo:{color:0x9a3a2e},bq_negro:{color:0x26282c},bq_cubierta:{map:T.deck,side:THREE.DoubleSide},bq_gris:{map:T.grey},bq_gris2:{color:0x8a9098},bq_oscuro:{color:0x40464c},bq_canon:{color:0x5a6066},
 bq_ventana:{map:T.win},bq_bote:{color:0xe8e2d0},bq_lona:{color:0xb8a878},bq_madera:{color:0x8a5a34},bq_mantel:{color:0xf4f0e6},bq_blanco:{color:0xf8f6f0},bq_bandera:{map:flagE},bq_cadena:{color:0x3a3a3c},
 bq_luz:{color:0xfff4c0,emissive:0xffe8a0,emissiveIntensity:.6},
 red_boya:{color:0xe8762a},red_boya2:{color:0x2a2c30},red_cable:{color:0x3a3632},
 roca:{map:T.rock},roca2:{map:T.rock,color:0x8a8070},pino:{map:T.pine},pino2:{map:T.pine,color:0xd8e8d0},tronco:{color:0x5a3e2a},hierba:{map:T.grass},nieve:{map:T.snow},
 casa1:{map:T.wood},casa2:{map:T.wood2},casa3:{map:T.wood3},tejado:{color:0x3a3c40},tejado2:{color:0x5a4a3e},muelle:{color:0x7a5a3a},faro:{color:0xc8302a},faro2:{color:0xf4f0e6},
 bat_saco:{map:T.sack},bat_canon:{color:0x4a4e44},vela:{color:0xf0e8d0}};
const NOINK=/^(fiordo|av_cabina|av_vidrio|pinos)/;
const THIN=/^(bq_borda|bq_mastil|av_marcos|av_detalles|red_boyas|pueblo|bateria|faro|bq_deco|bq_desayuno|av_escapes|bomba_det|av_aladet|bq_secundarios|bq_chimenea_tapa)/;
const NOSHADOW=/^(fiordo|av_cabina)/;
const gm=new Uint8Array([96,96,96,255,178,178,178,255,255,255,255,255]);const GRAD=new THREE.DataTexture(gm,3,1,THREE.RGBAFormat);GRAD.minFilter=GRAD.magFilter=THREE.NearestFilter;GRAD.needsUpdate=true;
function boxUV(geo,rep){const p=geo.attributes.position,n=geo.attributes.normal,uv=new Float32Array(p.count*2);for(let i=0;i<p.count;i++){const ax=Math.abs(n.getX(i)),ay=Math.abs(n.getY(i)),az=Math.abs(n.getZ(i));let u,v;
 if(ay>=ax&&ay>=az){u=p.getX(i);v=p.getZ(i);}else if(ax>=az){u=p.getZ(i);v=p.getY(i);}else{u=p.getX(i);v=p.getY(i);}uv[i*2]=u*rep;uv[i*2+1]=v*rep;}geo.setAttribute('uv',new THREE.BufferAttribute(uv,2));}
// ---------- luces ----------
const hemi=new THREE.HemisphereLight(0xd6e8ff,0x6a7a8a,1.2);scene.add(hemi);
const sun=new THREE.DirectionalLight(0xfff0d8,2.2);sun.castShadow=true;sun.shadow.mapSize.set(4096,4096);Object.assign(sun.shadow.camera,{left:-40,right:40,top:40,bottom:-40,near:1,far:400});sun.shadow.bias=-.0006;sun.shadow.normalBias=.03;scene.add(sun);scene.add(sun.target);
const flashL=new THREE.PointLight(0xffc070,0,900,1.0);scene.add(flashL);
// ---------- cielo pintado ----------
const skyU={top:{value:new THREE.Color()},mid:{value:new THREE.Color()},hor:{value:new THREE.Color()},sunDir:{value:new THREE.Vector3(0,.3,-1)},sunCol:{value:new THREE.Color()},sunSize:{value:.02},glow:{value:.3}};
const sky=new THREE.Mesh(new THREE.SphereGeometry(2000,48,24),new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,fog:false,uniforms:skyU,
 vertexShader:'varying vec3 vD;void main(){vD=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:`uniform vec3 top,mid,hor,sunCol,sunDir;uniform float sunSize,glow;varying vec3 vD;
 void main(){float y=max(vD.y,0.);vec3 c=mix(hor,mid,smoothstep(0.,.18,y));c=mix(c,top,smoothstep(.18,.7,y));
  float d=distance(vD,normalize(sunDir));c+=sunCol*glow*exp(-d*4.);if(sunSize>0.)c=mix(c,sunCol,1.-smoothstep(sunSize*.85,sunSize,d));gl_FragColor=vec4(c,1.);
#include <colorspace_fragment>
}`}));sky.renderOrder=-10;scene.add(sky);
function cloudTex(){return tex(512,256,(g,w,h)=>{const P=[];for(let i=0;i<9;i++){const x=90+i*40+rnd()*20,r=50+rnd()*45*(1-Math.abs(i-4)/6);P.push([x,175-r*.55,r]);}
 g.fillStyle='#ffffff';P.forEach(([x,y,r])=>{g.beginPath();g.arc(x,y,r,0,7);g.fill();});g.beginPath();g.ellipse(256,170,190,40,0,0,7);g.fill();g.clearRect(0,200,w,h);
 g.globalCompositeOperation='source-atop';const gr=g.createLinearGradient(0,60,0,200);gr.addColorStop(0,'rgba(255,255,255,0)');gr.addColorStop(.55,'rgba(150,160,200,0)');gr.addColorStop(1,'rgba(120,130,180,.55)');g.fillStyle=gr;g.fillRect(0,0,w,h);g.globalCompositeOperation='source-over';});}
const CT=[cloudTex(),cloudTex(),cloudTex()];const CLOUDS=[];
for(let i=0;i<22;i++){const m=new THREE.SpriteMaterial({map:CT[i%3],transparent:true,depthWrite:false,fog:false});const s=new THREE.Sprite(m);const a=-Math.PI+i/22*Math.PI*2+(rnd()-.5)*.2;const R=1300+rnd()*400;
 s.position.set(Math.sin(a)*R,380+rnd()*420,-Math.cos(a)*R);const k=260+rnd()*200;s.scale.set(k*2,k,1);scene.add(s);CLOUDS.push([s,s.position.clone()]);}
const MOODS={
 manana:{top:'#3d7fd0',mid:'#8ec0ea',hor:'#e8eef0',sun:[.55,.5,.62],sunCol:'#fff2d0',sunI:2.5,sunL:'#fff0d6',hemi:['#d4e6ff','#5a6a78',1.2],fog:['#cddce6',260,1500],glow:.3,ss:.025,cl:['#ffffff',1]},
 fuego:{top:'#4a4a7a',mid:'#c88a6a',hor:'#ffb070',sun:[.55,.5,.62],sunCol:'#ffd090',sunI:2.8,sunL:'#ffc080',hemi:['#ffd0a0','#5a4a48',1.3],fog:['#e8b890',260,1500],glow:.6,ss:.025,cl:['#ffd8c0',1]}};
let MOOD='manana';
function mood(m){const A=Array.isArray(m)?MOODS[m[0]]:MOODS[m],B=Array.isArray(m)?MOODS[m[1]]:A,k=Array.isArray(m)?m[2]:0;MOOD=Array.isArray(m)?(k<.5?m[0]:m[1]):m;
 const C=(a,b)=>new THREE.Color(a).lerp(new THREE.Color(b),k),L=(a,b)=>a+(b-a)*k;
 skyU.top.value.copy(C(A.top,B.top));skyU.mid.value.copy(C(A.mid,B.mid));skyU.hor.value.copy(C(A.hor,B.hor));const sd=new THREE.Vector3(...A.sun).normalize().lerp(new THREE.Vector3(...B.sun).normalize(),k).normalize();skyU.sunDir.value.copy(sd);skyU.sunCol.value.copy(C(A.sunCol,B.sunCol));skyU.glow.value=L(A.glow,B.glow);skyU.sunSize.value=L(A.ss,B.ss);
 sun.color.copy(C(A.sunL,B.sunL));sun.intensity=L(A.sunI,B.sunI);hemi.color.copy(C(A.hemi[0],B.hemi[0]));hemi.groundColor.copy(C(A.hemi[1],B.hemi[1]));hemi.intensity=L(A.hemi[2],B.hemi[2]);scene.fog=new THREE.Fog(C(A.fog[0],B.fog[0]),L(A.fog[1],B.fog[1]),L(A.fog[2],B.fog[2]));
 CLOUDS.forEach(([s])=>{s.material.color.copy(C(A.cl[0],B.cl[0]));});WATER.uniforms.skyH.value.copy(skyU.hor.value);WATER.uniforms.skyM.value.copy(skyU.mid.value);WATER.uniforms.sunDir.value.copy(sd);WATER.uniforms.fogC.value.copy(scene.fog.color);
 WATER.uniforms.fogN.value=scene.fog.near;WATER.uniforms.fogF.value=scene.fog.far;window.__sd=sd;}
// ---------- contorno de tinta ----------
const inkM=new THREE.ShaderMaterial({side:THREE.BackSide,fog:false,uniforms:{k:{value:.0022},col:{value:new THREE.Color('#22201e')}},
 vertexShader:'uniform float k;void main(){vec4 mv=modelViewMatrix*vec4(position,1.);vec3 n=normalize(normalMatrix*normal);mv.xyz+=n*min(-mv.z,60.)*k;gl_Position=projectionMatrix*mv;}',
 fragmentShader:'uniform vec3 col;void main(){gl_FragColor=vec4(col,1.);}'});
const inkThin=inkM.clone();inkThin.uniforms={k:{value:.0008},col:inkM.uniforms.col};
function inked(mesh,thin){let g=mesh.geometry.clone();['normal','uv','color'].forEach(a=>g.attributes[a]&&g.deleteAttribute(a));g=mergeVertices(g,1e-3);g.computeVertexNormals();g.clearGroups();const h=new THREE.Mesh(g,thin?inkThin:inkM);h.castShadow=false;h.receiveShadow=false;h.userData.ink=1;mesh.add(h);return h;}
// ---------- AGUA (shader propio) ----------
// olas suaves en el vértice (suma de senos) + en el píxel: reflejo del cielo con Fresnel, 3 tonos de dibujo, ondas de espuma, brillos del sol y niebla.
// Las salpicaduras dejan además ANILLOS DE ESPUMA en el agua (uniforme rings: x, z, radio, fuerza).
const WATER=new THREE.ShaderMaterial({fog:false,uniforms:{t:{value:0},sunDir:{value:new THREE.Vector3(.5,.5,.6)},skyH:{value:new THREE.Color()},skyM:{value:new THREE.Color()},fogC:{value:new THREE.Color()},fogN:{value:200},fogF:{value:1500},
  deep:{value:new THREE.Color('#1e5672')},mid:{value:new THREE.Color('#2f7a8e')},shal:{value:new THREE.Color('#5aa6b0')},rings:{value:Array.from({length:8},()=>new THREE.Vector4(0,0,0,0))},
  wake:{value:new THREE.Vector4(0,0,0,0)},wakeDir:{value:new THREE.Vector2(0,1)}},
 vertexShader:`uniform float t;varying vec3 vW;varying vec3 vN;
 float hh(vec2 p){return .16*sin(p.x*.21+t*1.3)+.13*sin(p.y*.27-t*1.1+p.x*.07)+.07*sin((p.x+p.y)*.53+t*2.1)+.04*sin(p.x*1.13-p.y*.91+t*2.7);}
 void main(){vec4 w=modelMatrix*vec4(position,1.);float e=.15;float h=hh(w.xz);w.y+=h;float hx=hh(w.xz+vec2(e,0.))-h,hz=hh(w.xz+vec2(0.,e))-h;vN=normalize(vec3(-hx/e,1.,-hz/e));vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}`,
 fragmentShader:`uniform float t,fogN,fogF;uniform vec3 sunDir,skyH,skyM,fogC,deep,mid,shal;uniform vec4 rings[8];uniform vec4 wake;uniform vec2 wakeDir;varying vec3 vW;varying vec3 vN;
 float h2(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
 float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
 void main(){vec3 V=normalize(cameraPosition-vW);vec3 N=normalize(vN+vec3(.06*(vn(vW.xz*.9+t*.4)-.5),0.,.06*(vn(vW.zx*.8-t*.3)-.5)));float d=length(cameraPosition-vW);
  float fr=pow(1.-max(dot(N,V),0.),3.);float lam=dot(N,normalize(sunDir));
  vec3 c=mix(deep,mid,smoothstep(.0,.5,lam+.1*vn(vW.xz*.05)));c=mix(c,shal,.25*smoothstep(.75,.95,lam));
  vec3 sk=mix(skyH,skyM,.35);c=mix(c,sk,clamp(fr*.85,0.,.7));
  // vetas de espuma que derivan (dibujo animado): líneas blancas cortas en las crestas
  float f=vn(vW.xz*vec2(.55,1.9)+vec2(t*.25,0.))*vn(vW.xz*vec2(.11,.2)+3.);float foam=smoothstep(.40,.425,f)*(1.-smoothstep(.425,.45,f))*smoothstep(500.,30.,d);
  float f2=vn(vW.xz*vec2(1.6,4.2)-vec2(t*.4,0.));float foam2=smoothstep(.80,.84,f2)*smoothstep(60.,6.,d)*.55;
  c=mix(c,vec3(.94,.97,.98),clamp(foam*.7+foam2,0.,1.));
  // brillos del sol (destellos de dibujo)
  vec3 R=reflect(-normalize(sunDir),N);float sp=pow(max(dot(R,V),0.),180.);float spark=step(.55,sp*(.6+.8*vn(vW.xz*3.+t)));c=mix(c,vec3(1.,.98,.9),spark);
  // anillos de espuma de las salpicaduras
  for(int i=0;i<8;i++){vec4 g=rings[i];if(g.w<=0.)continue;float rr=length(vW.xz-g.xy);float band=exp(-pow((rr-g.z)/(.08*g.z+.4),2.))*g.w;
   float inner=smoothstep(g.z,0.,rr)*g.w*.55*(vn(vW.xz*1.7)*.6+.4);c=mix(c,vec3(.95,.98,1.),clamp(band*(.6+.5*vn(vW.xz*2.+g.xy))+inner,0.,1.));}
  // estela de espuma detrás de las hélices: dos franjas blancas que se abren (wake: x, z, largo, fuerza)
  if(wake.w>0.){vec2 q=vW.xz-wake.xy;float a=dot(q,wakeDir),b=dot(q,vec2(-wakeDir.y,wakeDir.x));if(a>-2.&&a<wake.z){float wd=2.+a*.09;
   float st=exp(-pow((abs(b)-3.7-a*.05)/wd,2.))*smoothstep(wake.z,wake.z*.3,a)*smoothstep(-2.,2.,a);float tex=vn(vec2(a*.6-t*8.,b*1.5))*.6+.5;c=mix(c,vec3(.96,.98,1.),clamp(st*tex*wake.w*1.3,0.,1.));}}
  float fg=smoothstep(fogN,fogF,d);c=mix(c,fogC,fg);gl_FragColor=vec4(c,1.);
 #include <colorspace_fragment>
 }`});
const water=new THREE.Mesh(new THREE.PlaneGeometry(5000,5000,500,500).rotateX(-Math.PI/2),WATER);water.receiveShadow=false;water.name='agua';scene.add(water);
// ---------- efectos 3D: salpicaduras y hongo (gotas = esferas de dibujo con tinta fina) ----------
const TM=(c,e)=>new THREE.MeshToonMaterial(Object.assign({color:c,gradientMap:GRAD},e||{}));
const SPH=new THREE.IcosahedronGeometry(1,2);
const mWhite=TM(0xf4fbff),mWater=TM(0xcfe8f2),mFoam=TM(0xffffff);
function pool(n,m){const im=new THREE.InstancedMesh(SPH,m,n);im.count=0;im.frustumCulled=false;im.castShadow=false;const ink=new THREE.InstancedMesh(SPH,inkThin,n);ink.count=0;ink.frustumCulled=false;scene.add(im);scene.add(ink);return {im,ink,n};}
const DROPS=pool(4000,mWater),PUFF=pool(3000,TM(0xffffff,{vertexColors:false}));
const PUFFC=new Float32Array(3000*3);PUFF.im.instanceColor=new THREE.InstancedBufferAttribute(PUFFC,3);
const _m=new THREE.Matrix4(),_q=new THREE.Quaternion(),_s=new THREE.Vector3(),_p=new THREE.Vector3(),_c=new THREE.Color();
function addP(P,x,y,z,s,sy=s,col=null){const i=P.im.count;if(i>=P.n)return;_p.set(x,y,z);_s.set(s,sy,s);_m.compose(_p,_q,_s);P.im.setMatrixAt(i,_m);_s.multiplyScalar(1.06);_m.compose(_p,_q,_s);P.ink.setMatrixAt(i,_m);
 if(col&&P.im.instanceColor){_c.set(col);P.im.instanceColor.setXYZ(i,_c.r,_c.g,_c.b);}P.im.count++;P.ink.count++;}
const hs=i=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x);};
// salpicadura de LÁMINAS DE AGUA (no bolas): corona de agua que se abre en trompeta con el borde roto en dedos (y una gota en la punta de cada dedo),
// chorro central que sube cuando la corona cae, gotas finas alargadas que salen volando y mancha de espuma en la base. Todo se rehace en cada SHOT.
// k = 0..1 (tiempo de vida), s = tamaño (1 = bote normal), tipo 'bote' | 'entrada' | 'columna'
const FXG=new THREE.Group();FXG.name='fx_agua';scene.add(FXG);
const mSheet=new THREE.MeshToonMaterial({color:0xe4f6fb,gradientMap:GRAD,side:THREE.FrontSide}),mSheetIn=new THREE.MeshToonMaterial({color:0x9fcfe0,gradientMap:GRAD,side:THREE.BackSide});
const mFoamFlat=new THREE.MeshToonMaterial({color:0xffffff,gradientMap:GRAD,polygonOffset:true,polygonOffsetFactor:-2});
function fxClear(){while(FXG.children.length){const o=FXG.children.pop();o.traverse(c=>{if(c.geometry&&c.geometry!==SPH)c.geometry.dispose();});}}
function sheetGeo(fr,fy,NA,NV){// fr(a,v)->radio, fy(a,v)->altura ; malla abierta (tubo) de NA x NV
 const P=[],I=[];for(let j=0;j<=NV;j++){const v=j/NV;for(let i=0;i<=NA;i++){const a=i/NA*6.283;const r=fr(a,v);P.push(Math.cos(a)*r,fy(a,v),Math.sin(a)*r);}}
 for(let j=0;j<NV;j++)for(let i=0;i<NA;i++){const q=j*(NA+1)+i;I.push(q,q+NA+1,q+1,q+1,q+NA+1,q+NA+2);}
 const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setIndex(I);g.computeVertexNormals();return g;}
function splash(o){const [x,y0,z]=o.p,k=o.k,s=o.s||1,seed=o.seed||1;if(k<=0||k>=1.2)return;const col=o.tipo==='columna'?2.6:1;
 const life=Math.sin(Math.min(1,k*1.05)*Math.PI),fall=Math.max(0,k-.55)/.45;
 const G=new THREE.Group();G.position.set(x,y0-.05,z);FXG.add(G);
 // corona
 const H=s*6.5*col*life,R0=s*(1.2+3.6*k);
 if(H>.2){const nf=9+Math.floor(hs(seed)*5);// dedos del borde
  const edge=a=>{let e=.62+.12*Math.sin(a*3+seed)+.08*Math.sin(a*7.3+seed*2);const f=Math.pow(Math.max(0,Math.sin(a*nf*.5+seed*1.7)),6);return e+.45*f*(1-fall*.6);};
  const thick=v=>1;const fr=(a,v)=>R0*(1+.55*Math.pow(v,1.6))*(1+.05*Math.sin(a*5+seed))+(1-v)*s*.1;const fy=(a,v)=>v*H*edge(a)*(1-.25*fall*v);
  const g=sheetGeo(fr,fy,72,10);const m=new THREE.Mesh(g,mSheet);G.add(m);inked(m,true);G.add(new THREE.Mesh(g,mSheetIn));
  // gota en la punta de cada dedo
  for(let i=0;i<72;i+=1){const a=i/72*6.283;const f=Math.pow(Math.max(0,Math.sin(a*nf*.5+seed*1.7)),6);if(f<.9)continue;const r=fr(a,1),y=fy(a,1);const rs=s*.32*(1-k*.4);
   addP(DROPS,x+Math.cos(a)*r*1.04,y0+y+rs*1.6+ (fall*s*1.5),z+Math.sin(a)*r*1.04,rs,rs*1.5);}}
 // chorro central (columna con cabeza redonda)
 if(k>.28){const kj=Math.min(1,(k-.28)/.6),Hj=s*9*col*Math.sin(kj*Math.PI*.85);if(Hj>.3){
  const pts=[];for(let i=0;i<=16;i++){const v=i/16;const w=s*(1.25*Math.pow(1-v,1.4)+.18+.08*Math.sin(v*11+seed));pts.push(new THREE.Vector2(i==16?0:w,v*Hj));}
  const jg=new THREE.LatheGeometry(pts,24);const jm=new THREE.Mesh(jg,mSheet);G.add(jm);inked(jm,true);
  for(let i=0;i<3;i++){const rs=s*(.32-.08*i);addP(DROPS,x+(hs(i+seed)-.5)*s*.4,y0+Hj+s*(.9+1.3*i)*(.6+kj),z+(hs(i*3+seed)-.5)*s*.4,rs,rs*1.5);}}}
 // gotas finas que salen volando del borde (alargadas hacia arriba)
 const N=Math.round(90*s*col);for(let i=0;i<N;i++){const a=hs(i+seed)*6.283,sp=(.4+hs(i*3+seed)*.9),up=(.7+hs(i*7+seed)*1.1)*Math.sqrt(col);
  const tt=k*1.25;const R=R0*1.4+s*7*sp*tt,Y=s*(13*up*tt-11*tt*tt);if(Y<-.3)continue;const rs=s*(.07+.16*hs(i*11+seed))*(1-k*.5);addP(DROPS,x+Math.cos(a)*R,y0+Math.max(0,Y),z+Math.sin(a)*R,rs,rs*1.8);}
 // mancha de espuma plana con borde irregular
 const fs=new THREE.Shape();const FR=s*(2+6*k);for(let i=0;i<=48;i++){const a=i/48*6.283,r=FR*(1+.18*Math.sin(a*5+seed)+.1*Math.sin(a*11+seed*3));i?fs.lineTo(Math.cos(a)*r,Math.sin(a)*r):fs.moveTo(Math.cos(a)*r,Math.sin(a)*r);}
 const hole=new THREE.Path();const HR=FR*Math.max(0,k-.5)*1.3;if(HR>.3){for(let i=0;i<=32;i++){const a=-i/32*6.283,r=HR*(1+.2*Math.sin(a*4+seed));i?hole.lineTo(Math.cos(a)*r,Math.sin(a)*r):hole.moveTo(Math.cos(a)*r,Math.sin(a)*r);}fs.holes.push(hole);}
 const fm=new THREE.Mesh(new THREE.ShapeGeometry(fs).rotateX(-Math.PI/2),mFoamFlat);fm.position.y=.45;G.add(fm);}
// estela de las hélices: rocío que levantan pegado al agua bajo cada hélice
function spray(o){const n=o.n||520;for(const hx of o.xs){for(let i=0;i<n;i++){const u=hs(i*3.1+hx),b=(hs(i*7.7+hx)-.5);const back=u*o.len;const y=.15+(1-u)*o.h*hs(i*1.3)*1.0;
   addP(DROPS,hx+b*(1.2+u*3),y,o.z+back,(.05+.1*hs(i*2.2))*(1-u*.5),(.08+.16*hs(i*2.2))*(1-u*.5));}}}
// HONGO: columna de fuego/humo + sombrero enorme + anillo + onda en el agua.  k: 0..1 (crecimiento), s: escala (altura ≈ 220·s m)
function hongo(o){const [x,y0,z]=o.p,k=Math.max(0,Math.min(1,o.k)),s=o.s||1;if(k<=0)return;const Hh=220*s*Math.pow(k,.6);
 const fire=['#fff4c0','#ffd060','#ff9a30','#e25a20'],smoke=['#f2dcc0','#d8b090','#a87c64','#6e5048'];
 const col=(u,v)=>{const a=v<.5?fire:smoke;return a[Math.min(3,Math.floor(u*4))];};
 // tallo
 for(let i=0;i<260;i++){const u=i/260,yy=y0+u*Hh*.8,a=hs(i*1.7)*6.283,rr=s*(14+10*(1-u))*(.6+.4*hs(i*3.3));addP(PUFF,x+Math.cos(a)*rr*.6,yy,z+Math.sin(a)*rr*.6,s*(9+7*hs(i*5.1))*(.7+.3*k),undefined,col(hs(i*7.1),u>.15&&k>.5?.8:.2));}
 // sombrero (toro de bolas) + cúpula
 const cy=y0+Hh*.85,CR=s*70*Math.pow(k,.7);
 for(let i=0;i<520;i++){const a=hs(i*2.3)*6.283,b=hs(i*4.7)*6.283,R=CR+s*26*Math.cos(b),yy=cy+s*30*Math.sin(b)*.8;const lit=Math.sin(b)>-.2;
  addP(PUFF,x+Math.cos(a)*R,yy,z+Math.sin(a)*R,s*(16+12*hs(i*9.9)),undefined,lit?(hs(i)<.35?'#ffe2a0':'#f0cfa8'):'#8e5a48');}
 for(let i=0;i<160;i++){const a=hs(i*6.1)*6.283,R=CR*.8*Math.sqrt(hs(i*8.3));addP(PUFF,x+Math.cos(a)*R,cy+s*34+ (1-R/CR)*s*20,z+Math.sin(a)*R,s*(18+10*hs(i)),undefined,hs(i*2)<.5?'#ffe8b8':'#f4d4a8');}
 // corazón de fuego dentro del sombrero
 for(let i=0;i<90;i++){const a=hs(i*3.9)*6.283,R=CR*.6*hs(i*5.5);addP(PUFF,x+Math.cos(a)*R,cy-s*8+hs(i)*s*16,z+Math.sin(a)*R+s*20,s*(12+8*hs(i*4)),undefined,i%3?'#ffb040':'#fff0a0');}
 // anillo (collar) a media altura
 if(k>.35)for(let i=0;i<80;i++){const a=i/80*6.283,R=s*48*Math.min(1,(k-.35)*2);addP(PUFF,x+Math.cos(a)*R,y0+Hh*.48,z+Math.sin(a)*R,s*7,s*4,'#f4e6d4');}
 // oleada de base sobre el agua
 for(let i=0;i<220;i++){const a=i/220*6.283+hs(i)*.05,R=s*(30+110*k)*(.9+.1*hs(i*3));addP(PUFF,x+Math.cos(a)*R,y0+s*4*(1+hs(i*7)),z+Math.sin(a)*R,s*(9+5*hs(i*2)),s*(6+3*hs(i*4)),hs(i*5)<.6?'#ffffff':'#e8dcd0');}}
// ---------- carga del GLB ----------
const AV=new THREE.Group();AV.name='AVION';scene.add(AV);const PROPS=[],BOMB=new THREE.Group();BOMB.name='BOMBA';AV.add(BOMB);
const LOGO_DECAL=[];
window.INFO={};
new GLTFLoader().parse(Uint8Array.from(atob(GLB),c=>c.charCodeAt(0)).buffer,'',gl=>{const meshes=[];gl.scene.traverse(o=>{if(o.isMesh)meshes.push(o);});gl.scene.updateMatrixWorld(true);
 meshes.forEach(o=>{const n=o.material.name;const nm=(o.parent&&o.parent.name&&o.parent.name!=='Scene'?o.parent.name:o.name);
  const d=MAT[n]||{color:0xff00ff};const rep=(d.map&&d.map.userData.rep)||1;if(d.map)boxUV(o.geometry,rep);
  o.material=new THREE.MeshToonMaterial(Object.assign({color:0xffffff,gradientMap:GRAD},d));if(!d.map&&d.color!==undefined)o.material.color.set(d.color);
  o.castShadow=!NOSHADOW.test(nm);o.receiveShadow=!/^av_cabina/.test(nm);if(!NOINK.test(nm))inked(o,THIN.test(nm));});
 const tops=[...gl.scene.children];tops.forEach(o=>{if(/^(av_|bomba)/.test(o.name)){if(/^bomba/.test(o.name)){BOMB.position.copy(o.position);o.position.set(0,0,0);BOMB.add(o);}else{AV.add(o);if(/^av_helice/.test(o.name))PROPS.push(o);}}else scene.add(o);});
 // matrícula y logo del canal en los dos costados del fuselaje (pegatina) + logo en la deriva
 const lt=tex(900,600,logoCanvas);lt.wrapS=lt.wrapT=THREE.ClampToEdgeWrapping;
 for(const sd of [-1,1]){const m=new THREE.Mesh(new THREE.CircleGeometry(.62,40),new THREE.MeshToonMaterial({map:lt,gradientMap:GRAD,polygonOffset:true,polygonOffsetFactor:-4}));
  m.position.set(sd*1.03,.35,1.8);m.rotation.y=sd*Math.PI/2;m.scale.set(1,1,1);AV.add(m);LOGO_DECAL.push(m);
  const code=tex(512,128,(g,w,h)=>{g.clearRect(0,0,w,h);g.fillStyle='#e8e0c8';g.font='bold 96px Arial';g.textAlign='center';g.fillText('A R - 7',w/2,100);});code.wrapS=code.wrapT=THREE.ClampToEdgeWrapping;
  const c=new THREE.Mesh(new THREE.PlaneGeometry(2.2,.55),new THREE.MeshBasicMaterial({map:code,transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-4}));c.position.set(sd*.92,.3,3.9);c.rotation.y=sd*Math.PI/2;if(sd<0)c.scale.x=1;AV.add(c);}
 window.DONE=true;});
// ---------- red antitorpedo bajo el agua (cortina de malla colgando de las boyas, para la vista submarina) ----------
const netT=tex(256,256,(g,w,h)=>{g.clearRect(0,0,w,h);g.strokeStyle='#3a3632';g.lineWidth=7;for(let i=-w;i<w*2;i+=42){g.beginPath();g.moveTo(i,0);g.lineTo(i+h,h);g.stroke();g.beginPath();g.moveTo(i,h);g.lineTo(i+h,0);g.stroke();}
 g.fillStyle='#3a3632';for(let i=-w;i<w*2;i+=42)for(let j=0;j<h;j+=42){g.beginPath();g.arc(i%w,j,5,0,7);g.fill();}});netT.repeat.set(40,3);
const net=new THREE.Mesh(new THREE.PlaneGeometry(180,14),new THREE.MeshToonMaterial({map:netT,transparent:true,alphaTest:.4,side:THREE.DoubleSide,gradientMap:GRAD,color:0x8a847a}));net.position.set(0,-6.8,INFO87.red_z);net.name='red_malla';scene.add(net);
// ---------- SHOT ----------
let TT=0;
window.SHOT=s=>{mood(s.mood||'manana');TT=s.t||0;WATER.uniforms.t.value=TT;
 {const zf=Math.min(1.25,Math.tan((s.fov||40)*Math.PI/360)/Math.tan(16*Math.PI/180));inkM.uniforms.k.value=(s.ink??.0022)*zf;inkThin.uniforms.k.value=.0008*zf;}
 const HID=[];if(s.hide)scene.traverse(o=>{if(s.hide.some(h=>o.name&&o.name.startsWith(h))&&o.visible){o.visible=false;HID.push(o);}});
 // avión
 const a=s.av;AV.visible=!!a;if(a){AV.position.set(...a.p);AV.rotation.set(a.pitch||0,a.yaw||0,a.roll||0,'YXZ');PROPS.forEach((p,i)=>{p.rotation.z=(a.prop||0)*(i?1:-1);});BOMB.visible=a.bomb!==false;BOMB.rotation.x=a.spin||0;}
 // bomba suelta
 if(s.bomba){if(!s.bomba.free){}const b=s.bomba;BOMB.visible=true;scene.attach(BOMB);BOMB.position.set(...b.p);BOMB.rotation.set(b.spin||0,b.yaw||0,0,'YXZ');}
 // efectos
 for(const P of [DROPS,PUFF]){P.im.count=0;P.ink.count=0;}fxClear();
 (s.splash||[]).forEach(splash);if(s.spray)spray(s.spray);if(s.hongo)hongo(s.hongo);
 for(const P of [DROPS,PUFF]){P.im.instanceMatrix.needsUpdate=true;P.ink.instanceMatrix.needsUpdate=true;if(P.im.instanceColor)P.im.instanceColor.needsUpdate=true;}
 WATER.uniforms.rings.value.forEach((v,i)=>{const g=(s.rings||[])[i];v.set(...(g||[0,0,0,0]));});
 if(s.wake){WATER.uniforms.wake.value.set(...s.wake.v);WATER.uniforms.wakeDir.value.set(...(s.wake.dir||[0,1]));}else WATER.uniforms.wake.value.set(0,0,0,0);
 flashL.intensity=s.flash||0;if(s.flashP)flashL.position.set(...s.flashP);
 cam.position.set(...s.p);cam.lookAt(...s.l);cam.fov=s.fov||40;cam.near=s.near||(cam.fov>=20?.1:.1*Math.pow(20/cam.fov,1.5));cam.updateProjectionMatrix();
 sky.position.copy(cam.position);CLOUDS.forEach(([c,p0])=>c.position.set(p0.x+cam.position.x+TT*2,p0.y,p0.z+cam.position.z));
 const L=new THREE.Vector3(...(s.shadowAt||s.l));sun.position.copy(L).addScaledVector(window.__sd,200);sun.target.position.copy(L);sun.target.updateMatrixWorld();
 const sr=s.shadowR||40;Object.assign(sun.shadow.camera,{left:-sr,right:sr,top:sr,bottom:-sr});sun.shadow.camera.updateProjectionMatrix();
 cam.updateMatrixWorld();let depth=null;
 if(s.depth){const cv=CLOUDS.map(([c])=>c.visible);CLOUDS.forEach(([c])=>c.visible=false);sky.visible=false;
  r.setRenderTarget(DRT);r.render(scene,cam);r.setRenderTarget(null);DQ.material.uniforms.cn.value=cam.near;DQ.material.uniforms.cf.value=cam.far;r.render(DS,GC);
  depth=r.domElement.toDataURL('image/png');CLOUDS.forEach(([c],i)=>c.visible=cv[i]);sky.visible=true;}
 r.render(scene,cam);HID.forEach(o=>o.visible=true);if(s.bomba)AV.attach(BOMB);
 return {img:s.noimg?null:r.domElement.toDataURL('image/jpeg',.92),depth,sun:window.__sd.toArray(),cam:{m:cam.matrixWorldInverse.toArray(),pr:cam.projectionMatrix.toArray()}};};
const DRT=new THREE.WebGLRenderTarget(W,H,{depthTexture:new THREE.DepthTexture(W,H,THREE.UnsignedIntType)});
const GC=new THREE.OrthographicCamera(-1,1,1,-1,0,1);
const DS=new THREE.Scene();const DQ=new THREE.Mesh(new THREE.PlaneGeometry(2,2),new THREE.ShaderMaterial({depthTest:false,depthWrite:false,toneMapped:false,uniforms:{tD:{value:DRT.depthTexture},cn:{value:.1},cf:{value:2600}},
 vertexShader:'varying vec2 vU;void main(){vU=uv;gl_Position=vec4(position.xy,0.,1.);}',
 fragmentShader:`#include <packing>
uniform sampler2D tD;uniform float cn,cf;varying vec2 vU;
void main(){float z=texture2D(tD,vU).x;float d=z>=1.?400.:-perspectiveDepthToViewZ(z,cn,cf);float v=clamp(d/400.,0.,1.)*16777215.;
 float R=floor(v/65536.),G=floor((v-R*65536.)/256.),B=v-R*65536.-G*256.;gl_FragColor=vec4(R/255.,G/255.,B/255.,1.);}`}));DS.add(DQ);
const _rc=new THREE.Raycaster();
window.HGT=(x,z)=>{const L=[];scene.traverse(o=>{if(o.isMesh&&o.visible&&o.material.type!=='ShaderMaterial'&&!o.userData.ink&&!o.isInstancedMesh&&!/^(AVION|BOMBA|av_|bomba|red_|bq_mastil|bq_borda)/.test(o.name)&&!/^(av_|bomba)/.test(o.parent&&o.parent.name||''))L.push(o);});
 _rc.set(new THREE.Vector3(x,200,z),new THREE.Vector3(0,-1,0));const h=_rc.intersectObjects(L,false);return h.length?Math.max(0,h[0].point.y):0;};
window.INFO87=INFO87;
