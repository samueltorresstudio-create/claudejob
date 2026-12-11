// scene84.js — 84 «El helado»: la escena del 82 (plantilla) en INVIERNO: nieve que cae, suelo nevado, ambiente 'invierno', fuego del bidón.
// (82:) trinchera de dibujo animado (Blender → GLB). Toon de 3 tonos + contorno de tinta + cielo pintado con nubes,
// humo a lo lejos y tres ambientes: 'dia' (azul con nubes), 'tarde' (atardecer rosa-naranja) y 'noche' (luna, farolillos y vela).
import * as THREE from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {mergeVertices} from 'three/addons/utils/BufferGeometryUtils.js';
import GLB from './glb84.js';
import PUNTOS from './puntos84.js';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';
import {BokehPass} from 'three/addons/postprocessing/BokehPass.js';
import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';
// (84 v4, 11-12) REAL: decorado «casi real» como la referencia (@segmentzero): sin contorno de tinta en el decorado, materiales con luz
// física (MeshStandard), tono ACES, sombras suaves, neblina y DESENFOQUE de fondo (BokehPass). Los personajes 2D siguen con su contorno.
const REAL=true;
const W=1080,H=1920;
const r=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true,alpha:true});r.setPixelRatio(1);r.setSize(W,H);r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFSoftShadowMap;
r.toneMapping=REAL?THREE.ACESFilmicToneMapping:THREE.NoToneMapping;r.toneMappingExposure=1.0;r.outputColorSpace=THREE.SRGBColorSpace;document.body.appendChild(r.domElement);
const scene=new THREE.Scene();window.__SCENE=scene;window.__THREE=THREE;const cam=new THREE.PerspectiveCamera(40,W/H,.05,900);
const rnd=(()=>{let s=84;return()=>(s=(s*16807)%2147483647)/2147483647;})();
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
 grass:tex(512,512,(g,w,h)=>{g.fillStyle='#86b84e';g.fillRect(0,0,w,h);blot(g,w,h,40,['#76aa42','#9acb5e'],20,70,.35);for(let i=0;i<260;i++){g.strokeStyle=rnd()<.5?'#6a9e3a':'#a6d468';g.globalAlpha=.55;g.lineWidth=2;const x=rnd()*w,y=rnd()*h;g.beginPath();g.moveTo(x,y);g.lineTo(x+rnd()*6-3,y-8-rnd()*8);g.stroke();}g.globalAlpha=1;},.18),
 dirt:tex(512,512,(g,w,h)=>{g.fillStyle='#b98052';g.fillRect(0,0,w,h);blot(g,w,h,50,['#a46e44','#c99262','#9a6640'],16,60,.35);for(let i=0;i<120;i++){g.fillStyle=rnd()<.5?'#8a5a34':'#d8a676';g.globalAlpha=.6;g.beginPath();g.ellipse(rnd()*w,rnd()*h,2+rnd()*4,2+rnd()*3,0,0,7);g.fill();}g.globalAlpha=1;},.22),
 mudwall:tex(256,256,(g,w,h)=>{g.fillStyle='#9a6a42';g.fillRect(0,0,w,h);blot(g,w,h,30,['#86593a','#ab7a4e'],12,40,.4);},.5),
 crate:tex(256,256,(g,w,h)=>{g.fillStyle='#cf9c5c';g.fillRect(0,0,w,h);for(let i=0;i<4;i++){g.fillStyle=i%2?'#c2904f':'#d6a666';g.fillRect(0,i*h/4,w,h/4-4);}g.strokeStyle='#8a5a2c';g.lineWidth=14;g.strokeRect(7,7,w-14,h-14);g.fillStyle='#6a4020';g.font='bold 30px sans-serif';g.fillText('S.A.A.',80,140);},1.5),
 tree:tex(256,256,(g,w,h)=>{g.fillStyle='#7d5538';g.fillRect(0,0,w,h);grain(g,w,h,30,['#5e3e26','#9a6e4c'],true,.55);},1),
 canvas:tex(256,256,(g,w,h)=>{g.fillStyle='#b4a478';g.fillRect(0,0,w,h);blot(g,w,h,20,['#9c8c62','#c8b88a'],16,50,.4);},1),
 snow:tex(512,512,(g,w,h)=>{g.fillStyle='#f4f8fc';g.fillRect(0,0,w,h);blot(g,w,h,50,['#e2ebf4','#ffffff','#d8e4f0'],20,80,.45);for(let i=0;i<200;i++){g.fillStyle=rnd()<.5?'#cfdcea':'#ffffff';g.globalAlpha=.7;g.beginPath();g.ellipse(rnd()*w,rnd()*h,2+rnd()*3,1+rnd()*2,0,0,7);g.fill();}g.globalAlpha=1;},.25),
 piedra:tex(256,256,(g,w,h)=>{g.fillStyle='#d4ccbe';g.fillRect(0,0,w,h);blot(g,w,h,60,['#bdb4a4','#e4dccd','#c8bca6','#a9a293'],6,26,.45);for(let i=0;i<900;i++){g.fillStyle=rnd()<.5?'rgba(80,70,60,.18)':'rgba(255,250,240,.2)';g.fillRect(rnd()*w,rnd()*h,2,2);}},.9),
 rock:tex(256,256,(g,w,h)=>{g.fillStyle='#8a8c94';g.fillRect(0,0,w,h);blot(g,w,h,40,['#6e7078','#a2a4ac','#7c7a76'],10,40,.5);for(let i=0;i<14;i++){g.strokeStyle='#4e5058';g.globalAlpha=.6;g.lineWidth=3;g.beginPath();const x=rnd()*w,y=rnd()*h;g.moveTo(x,y);g.lineTo(x+rnd()*60-30,y+rnd()*40);g.lineTo(x+rnd()*80-40,y+rnd()*80);g.stroke();}g.globalAlpha=1;},.6),
 sign:tex(512,192,(g,w,h)=>{g.translate(w,0);g.scale(-1,1);/* la cara del cartel mira a -z: se dibuja en espejo para que se lea */g.fillStyle='#c98a48';g.fillRect(0,0,w,h);grain(g,w,h,14,['#a8692f','#dfa262'],false,.4);g.strokeStyle='#6a4020';g.lineWidth=10;g.strokeRect(5,5,w-10,h-10);g.fillStyle='#b8201a';g.font='900 50px Inter, Arial Black, sans-serif';g.textAlign='center';g.fillText('¡NO ASOMES',w/2,82);g.fillText('LA CABEZA!',w/2,146);g.fillStyle='#fff';g.globalAlpha=.9;g.beginPath();g.ellipse(w*.5,8,w*.5,14,0,0,7);g.fill();g.globalAlpha=1;},1),
 thermo:tex(96,384,(g,w,h)=>{g.translate(w,0);g.scale(-1,1);g.fillStyle='#f0e8d6';g.fillRect(0,0,w,h);g.strokeStyle='#3a2a20';g.lineWidth=6;g.strokeRect(3,3,w-6,h-6);g.fillStyle='#dde';g.fillRect(40,40,16,280);g.fillStyle='#d42a20';g.fillRect(40,250,16,70);g.beginPath();g.arc(48,330,22,0,7);g.fill();g.fillStyle='#2a1a14';for(let i=0;i<9;i++)g.fillRect(60,50+i*30,14,4);g.font='900 26px Inter, sans-serif';g.fillStyle='#1a3a8a';g.textAlign='center';g.fillText('-20º',48,32);},1),
 wall:tex(256,256,(g,w,h)=>{g.fillStyle='#f0e2c4';g.fillRect(0,0,w,h);blot(g,w,h,14,['#dccaa4'],14,40,.4);},.5),
};
const MAT={
 plank:{map:T.plank},post:{map:T.post},duck:{map:T.duck},sandbag:{map:T.sandbag},sandbag2:{map:T.sandbag2},grass:{map:T.grass},dirt:{map:T.dirt},mudwall:{map:T.mudwall},
 crate:{map:T.crate},tree:{map:T.tree},canvas:{map:T.canvas},wall:{map:T.wall},
 rust:{color:0xa05c34},metal:{color:0x5c6068},tin:{color:0xa4a49c},water:{color:0x6a9cc0},dark:{color:0x1c1410},wire:{color:0x5a544c,metalness:.6,roughness:.45},
 candle:{color:0xf6ecd2,emissive:0x6a4010,emissiveIntensity:.5},flame:{color:0xffe090,emissive:0xffb040,emissiveIntensity:2.5},
 tuft:{color:0xc9a66a},leaf:{color:0xeef3f8},leaf2:{color:0x2f6e4c},hill:{color:0xe8eef6},hill2:{color:0xd6e2ee},poppy:{color:0xe8342a},
 roof:{color:0xb4503a},snow:{map:T.snow},snowcap:{map:T.snow},rock:{map:T.rock},pine:{color:0x2f6e4c},pine2:{color:0x1f5a40},pine3:{color:0x3f7f4e},bark:{color:0x4a3424,roughness:.95},logend:{color:0xe0b47a,roughness:.8},lantern:{color:0xffd27a,emissive:0xffa030,emissiveIntensity:2.2},bush:{color:0x2c5a3c},log:{map:T.post,color:0xa87a56,roughness:.9},shingle:{color:0x4a3428,roughness:.85},gable:{map:T.plank,color:0x8a6040},ice:{color:0xd8f0fc,emissive:0x406070,emissiveIntensity:.35},sign:{map:T.sign},thermo:{map:T.thermo},fire:{color:0xffb040,emissive:0xff7a10,emissiveIntensity:2.2},chim:{color:0x8a4a3a},kettle:{color:0x3a5a7a},rope:{color:0xcdbb92},cloth1:{color:0xc8c0a8},stone:{map:T.piedra,color:0xf2ebe0},stone2:{map:T.piedra,color:0xe2d4bc},stone3:{map:T.piedra,color:0xc2b298},mortar:{color:0x5a5248},ventana:{color:0xffd690,emissive:0xffa840,emissiveIntensity:.9},contra:{color:0x4f6b4a},brick:{color:0xa8583f},sheet:{color:0xf3f5f8},hay:{color:0xd8b25a},cloth2:{color:0x7a8aa0},balloon:{color:0xd8c696},flagb:{color:0x2a4ea8},flagw:{color:0xf4f4f0},flagr:{color:0xd8302a}};
const NOINK=/^(alambradas|campo|nomansland|bosque_suelo|behind|colinas|matas|tallos|amapolas|charcos|cables|llama|farol_luz|carambanos|ventisqueros)/;
const NOSHADOW=/^(campo|nomansland|bosque_suelo|behind|colinas|charcos|cables)/;
const gm=new Uint8Array([90,90,90,255,175,175,175,255,255,255,255,255]);const GRAD=new THREE.DataTexture(gm,3,1,THREE.RGBAFormat);GRAD.minFilter=GRAD.magFilter=THREE.NearestFilter;GRAD.needsUpdate=true;
function boxUV(geo,rep){const p=geo.attributes.position,n=geo.attributes.normal,uv=new Float32Array(p.count*2);for(let i=0;i<p.count;i++){const ax=Math.abs(n.getX(i)),ay=Math.abs(n.getY(i)),az=Math.abs(n.getZ(i));let u,v;
 if(ay>=ax&&ay>=az){u=p.getX(i);v=p.getZ(i);}else if(ax>=az){u=p.getZ(i);v=p.getY(i);}else{u=p.getX(i);v=p.getY(i);}uv[i*2]=u*rep;uv[i*2+1]=v*rep;}geo.setAttribute('uv',new THREE.BufferAttribute(uv,2));}
// ---------- luces ----------
const hemi=new THREE.HemisphereLight(0xd6e8ff,0x8a6a4a,1.2);scene.add(hemi);
const sun=new THREE.DirectionalLight(0xfff0d8,2.2);sun.castShadow=true;sun.shadow.mapSize.set(4096,4096);Object.assign(sun.shadow.camera,{left:-22,right:22,top:22,bottom:-22,near:1,far:160});sun.shadow.bias=-.0005;sun.shadow.normalBias=.02;scene.add(sun);scene.add(sun.target);
const fillL=new THREE.DirectionalLight(0xdfe8ff,0);fillL.position.set(8,10,-40);scene.add(fillL);if(REAL)fillL.intensity=1.1;   // relleno frío desde el lado del enemigo: que el muro de cara a cámara no quede negro
const candle=new THREE.PointLight(0xffa850,0,5,1.5);candle.position.set(-1.55,.95,.5);candle.castShadow=true;scene.add(candle);
const LANT=[[-2.6,.86],[4.2,.86],[-9.6,.86],[-14.5,-.86]].map(([x,z])=>{const l=new THREE.PointLight(0xffb060,0,6,1.4);l.position.set(x,1.6,z*.85);scene.add(l);return l;});
const fireL=new THREE.PointLight(0xff9a40,3.5,5,1.4);fireL.position.set(1.75,1.0,.62);scene.add(fireL);
// llamas del bidón: 3 sprites de dibujo animado (llama con contorno) que bailan con t
const flameT=tex(128,192,(g,w,h)=>{const P=new Path2D('M64,8 C80,48 112,70 112,120 C112,160 90,184 64,184 C38,184 16,160 16,120 C16,86 40,74 44,40 C54,62 60,70 64,8Z');
 g.fillStyle='#ff8a1c';g.fill(P);g.lineWidth=7;g.strokeStyle='#5a1e08';g.stroke(P);g.fillStyle='#ffd64a';g.fill(new Path2D('M64,70 C76,96 92,110 92,138 C92,162 78,174 64,174 C50,174 36,162 36,138 C36,116 52,106 64,70Z'));});
const FLAMES=[[0,0,.55],[-.09,.03,.4],[.09,-.02,.42]].map(([dx,dz,k])=>{const m=new THREE.SpriteMaterial({map:flameT,transparent:true,depthWrite:false});const sp=new THREE.Sprite(m);sp.center.set(.5,.04);sp.position.set(1.75+dx,.55,.62+dz);scene.add(sp);return [sp,k];});
function flames(t){FLAMES.forEach(([sp,k],i)=>{const f=1+.18*Math.sin(t*17+i*2.1)+.1*Math.sin(t*29+i);sp.scale.set(k*.62*(2-f)*.9,k*f,1);});}
// nieve que cae: copos (puntos redondos) en una caja que sigue a la cámara, animados con t
const flakeT=tex(64,64,(g,w,h)=>{const gr=g.createRadialGradient(32,32,2,32,32,30);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(.5,'rgba(255,255,255,.9)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(0,0,w,h);});
const NF=2600,FB=[16,10,16],flakeP=new Float32Array(NF*3),flake0=[];for(let i=0;i<NF;i++)flake0.push([rnd(),rnd(),rnd(),.4+rnd()*.6,rnd()*6]);
const flakeG=new THREE.BufferGeometry();flakeG.setAttribute('position',new THREE.BufferAttribute(flakeP,3));
const flakes=new THREE.Points(flakeG,new THREE.PointsMaterial({map:flakeT,size:.06,transparent:true,depthWrite:false,color:0xffffff,opacity:.95,sizeAttenuation:true}));flakes.frustumCulled=false;scene.add(flakes);
function snowfall(t,on){flakes.visible=on!==false;const c=cam.position;for(let i=0;i<NF;i++){const [a,b,d,sp,ph]=flake0[i];const y=((b-t*.09*sp)%1+1)%1,x=a+.012*Math.sin(t*1.3+ph),z=d;
 const wx=((x*FB[0]-c.x)%FB[0]+FB[0])%FB[0],wz=((z*FB[2]-c.z)%FB[2]+FB[2])%FB[2],wy=((y*FB[1]-c.y)%FB[1]+FB[1])%FB[1];
 flakeP[i*3]=c.x-FB[0]/2+wx;flakeP[i*3+1]=c.y-FB[1]/2+wy;flakeP[i*3+2]=c.z-FB[2]/2+wz;}flakeG.attributes.position.needsUpdate=true;}
// ---------- humo realista (chimeneas del pueblo y vapor del cazo): partículas suaves que suben, se abren, giran y se deshacen ----------
const puffT=tex(128,128,(g,w,h)=>{for(let i=0;i<26;i++){const x=40+rnd()*48,y=40+rnd()*48,r=14+rnd()*26;const gr=g.createRadialGradient(x,y,0,x,y,r);gr.addColorStop(0,'rgba(255,255,255,.55)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(0,0,w,h);}});
const EMIT=[];function emitter(p,o){const N=o.n||16,parts=[];for(let k=0;k<N;k++){const m=new THREE.SpriteMaterial({map:puffT,transparent:true,depthWrite:false,color:o.col||0xffffff,opacity:0});const sp=new THREE.Sprite(m);scene.add(sp);parts.push({sp,k,ph:rnd()*6,rot:rnd()*6});}EMIT.push({p,o,parts});}
(PUNTOS.chimeneas||[]).forEach(c=>emitter(c,{n:14,rise:7,size:[.5,3.2],life:6,wind:[1.4,0,.3],col:0xe6e8ee,op:.85}));
(PUNTOS.chimeneaBosque||[]).forEach(c=>emitter(c,{n:40,rise:16,size:[.9,7],life:7,wind:[.7,0,.35],col:0x2c2c30,op:1}));(PUNTOS.chimeneaBosque||[]).forEach(c=>emitter([c[0],c[1]+.15,c[2]],{n:30,rise:5,size:[.7,3.2],life:2.6,wind:[.5,0,.25],col:0x5c5c62,op:1,fin:30}));   // (11-12) humo NEGRO (el usuario) + chorro denso pegado a la chimenea   // cabaña del bosque del cazador: columna alta que asoma por encima de los abetos
(PUNTOS.cabanaLuz||[]).forEach((c,i)=>{const L=new THREE.PointLight(0xffa850,i<2?6:4,7,1.6);L.position.set(c[0],c[1],c[2]);scene.add(L);const g=new THREE.Sprite(new THREE.SpriteMaterial({map:puffT,color:0xffb860,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,opacity:.35}));g.scale.set(1.4,1.4,1);g.position.set(c[0],c[1],c[2]-.5);scene.add(g);});   // (11-12 v2) luz cálida de las ventanas y el farol de la cabaña
if(PUNTOS.cazo)emitter(PUNTOS.cazo,{n:10,rise:.9,size:[.05,.45],life:2.2,wind:[.15,0,.05],col:0xffffff,op:.6});
function smokes(t){EMIT.forEach(E=>{const o=E.o,N=E.parts.length;E.parts.forEach(q=>{const u=((q.k/N)+t/o.life)%1,sz=o.size[0]+(o.size[1]-o.size[0])*Math.pow(u,.7);
 q.sp.position.set(E.p[0]+o.wind[0]*u*o.rise*.4+Math.sin(q.ph+u*4)*.08*sz,E.p[1]+u*o.rise,E.p[2]+o.wind[2]*u*o.rise*.4);q.sp.scale.set(sz,sz,1);q.sp.material.rotation=q.rot+u*1.5;
 q.sp.material.opacity=o.op*Math.min(1,u*(o.fin||6))*Math.pow(1-u,1.4);});});}
// ---------- MEGA FLECHA 3D (cartel de neón con bombillas, como la referencia del usuario) ----------
const inkM=new THREE.ShaderMaterial({side:THREE.BackSide,fog:false,uniforms:{k:{value:.0024},col:{value:new THREE.Color('#2a1a14')}},
 vertexShader:'uniform float k;void main(){vec4 mv=modelViewMatrix*vec4(position,1.);vec3 n=normalize(normalMatrix*normal);mv.xyz+=n*min(-mv.z,25.)*k;gl_Position=projectionMatrix*mv;}',
 fragmentShader:'uniform vec3 col;void main(){gl_FragColor=vec4(col,1.);}'});
function addInk(m){let g=m.geometry.clone();['normal','uv'].forEach(a=>g.deleteAttribute(a));g=mergeVertices(g,1e-3);g.computeVertexNormals();const h=new THREE.Mesh(g,inkM);m.add(h);}
// ---------- MEGA FLECHA v4 (11-12): como el cartel de neón de la referencia (ref_flecha_neon.png) ----------
// Arco en C abierto a la derecha (empieza arriba, da la vuelta por la izquierda y acaba abajo con la PUNTA hacia el tirador).
// Banda gruesa: borde rojo + interior crema con franja blanca; DOS filas de bombillas en los bordes rojos; punta con bombillas;
// letrero central enmarcado «¡AQUÍ ESTÁ!», plaquita «¡OJO!» arriba; montada en dos postes de acero con tirantes. Materiales con luz real.
const ARROW=new THREE.Group();ARROW.name='flecha';scene.add(ARROW);ARROW.visible=false;
const AR={R0:1.0,R1:1.85,a0:-0.3,a1:3.17};   // gancho: empieza a la derecha, pasa por arriba y la punta baja hacia el francotirador
function ringShape(r0,r1,a0,a1){const sh=new THREE.Shape();sh.absarc(0,0,r1,a0,a1,false);sh.absarc(0,0,r0,a1,a0,true);sh.closePath();return sh;}
const stdM=(c,o={})=>new THREE.MeshStandardMaterial(Object.assign({color:c,roughness:.5,metalness:0},o));
const redM=stdM(0xd8262c,{roughness:.32}),creamM=stdM(0xfff0d8,{roughness:.55,emissive:0xffe2b0,emissiveIntensity:.25}),stripeM=stdM(0xffffff,{roughness:.4,emissive:0xffffff,emissiveIntensity:.35}),metM=stdM(0x8a9096,{roughness:.35,metalness:.75}),darkM=stdM(0x3a3a3e,{roughness:.5,metalness:.4});
const ext=(sh,dp,bv=.025)=>new THREE.ExtrudeGeometry(sh,{depth:dp,bevelEnabled:true,bevelSize:bv,bevelThickness:bv,bevelSegments:2,curveSegments:72});
const AM=(g,m,z=0)=>{const o=new THREE.Mesh(g,m);o.position.z=z;o.castShadow=true;o.receiveShadow=true;ARROW.add(o);return o;};
// banda
AM(ext(ringShape(AR.R0,AR.R1,AR.a0,AR.a1),.28),redM);
AM(ext(ringShape(AR.R0+.17,AR.R1-.17,AR.a0+.03,AR.a1),.06,.012),creamM,.3);
AM(ext(ringShape(1.36,1.49,AR.a0+.08,AR.a1),.04,.008),stripeM,.37);
// cierre redondeado del extremo de arriba
// punta
const ATIP=(()=>{const a=AR.a1,rm=(AR.R0+AR.R1)/2,P=[Math.cos(a)*rm,Math.sin(a)*rm],T=[-Math.sin(a),Math.cos(a)],N=[Math.cos(a),Math.sin(a)],Wd=.78,Ln=1.6;
 const tri=(w,l,o)=>{const s=new THREE.Shape();s.moveTo(P[0]+N[0]*w-T[0]*o,P[1]+N[1]*w-T[1]*o);s.lineTo(P[0]+T[0]*l,P[1]+T[1]*l);s.lineTo(P[0]-N[0]*w-T[0]*o,P[1]-N[1]*w-T[1]*o);s.closePath();return s;};
 AM(ext(tri(Wd,Ln,.02),.28),redM);AM(ext(tri(Wd-.3,Ln-.42,-.08),.06,.012),creamM,.3);
 return {P,T,N,Wd,Ln,tip:[P[0]+T[0]*Ln,P[1]+T[1]*Ln]};})();
window.__ARROW_TIP=ATIP.tip;
// letrero central
const signT=tex(320,400,(g,w,h)=>{g.fillStyle='#fff3dc';g.fillRect(0,0,w,h);g.strokeStyle='#d8262c';g.lineWidth=26;g.strokeRect(13,13,w-26,h-26);g.lineWidth=6;g.strokeRect(36,36,w-72,h-72);
 g.fillStyle='#c81e24';g.textAlign='center';g.font='900 74px Inter, Arial Black, sans-serif';g.fillText('¡AQUÍ',w/2,185);g.fillText('ESTÁ!',w/2,285);});
{const sg=new THREE.Mesh(new THREE.BoxGeometry(1.1,1.3,.14),[metM,metM,metM,metM,new THREE.MeshStandardMaterial({map:signT,roughness:.6,emissive:0xffffff,emissiveMap:signT,emissiveIntensity:.25}),metM]);sg.position.set(0,.1,.12);sg.castShadow=true;ARROW.add(sg);
 const fr=stdM(0xd8262c,{roughness:.32});for(const [x,y,w,h] of [[0,.8,1.2,.1],[0,-.6,1.2,.1],[-.6,.1,.1,1.5],[.6,.1,.1,1.5]])AM(new THREE.BoxGeometry(w,h,.2),fr,.14).position.set(x,y,.14);}
// plaquita «¡OJO!» encima del extremo de arriba
const okT=tex(256,110,(g,w,h)=>{g.fillStyle='#fff3dc';g.fillRect(0,0,w,h);g.strokeStyle='#d8262c';g.lineWidth=14;g.strokeRect(7,7,w-14,h-14);g.fillStyle='#c81e24';g.textAlign='center';g.font='900 70px Inter, Arial Black, sans-serif';g.fillText('¡OJO!',w/2,80);});
// (11-12) el usuario: «el ¡OJO! quítalo» → plaquita quitada
// postes de acero detrás y tirantes
const AGROUND=-3.3;   // (local) altura del suelo respecto al centro de la flecha; se recalcula al colocarla
const POLES=[];for(const x of [-1.05,.45]){const pl=AM(new THREE.CylinderGeometry(.07,.08,1,12),darkM,-.25);pl.position.x=x;POLES.push(pl);}
for(const [x0,y0,x1,y1] of [[-1.05,.9,-1.45,.6],[.45,.95,.35,1.45],[-1.05,-.6,-1.6,-.6],[.45,-.9,.2,-1.45]]){const d=new THREE.Vector3(x1-x0,y1-y0,0),c=AM(new THREE.CylinderGeometry(.03,.03,d.length(),8),metM,-.12);c.position.set((x0+x1)/2,(y0+y1)/2,-.12);c.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),d.clone().normalize());}
// bombillas: dos filas en los bordes rojos + bordes de la punta; brillo aditivo
const bulbT=tex(64,64,(g,w,h)=>{const gr=g.createRadialGradient(32,32,0,32,32,32);gr.addColorStop(0,'rgba(255,252,230,1)');gr.addColorStop(.22,'rgba(255,236,170,.95)');gr.addColorStop(.55,'rgba(255,190,90,.35)');gr.addColorStop(1,'rgba(255,170,70,0)');g.fillStyle=gr;g.fillRect(0,0,w,h);});
const BULBS=[];{const onM=new THREE.MeshBasicMaterial({color:0xfffbe8}),offM=stdM(0xcbb89a,{roughness:.3}),geo=new THREE.SphereGeometry(.055,12,10);
 const put=(x,y)=>{const b=new THREE.Mesh(geo,onM);b.position.set(x,y,.33);ARROW.add(b);const gl=new THREE.Sprite(new THREE.SpriteMaterial({map:bulbT,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,fog:false}));gl.scale.set(.3,.3,1);gl.material.opacity=.8;gl.position.set(x,y,.38);ARROW.add(gl);BULBS.push({b,gl,i:BULBS.length,onM,offM});};
 for(const r of [AR.R1-.085,AR.R0+.085]){const n=Math.round((AR.a1-AR.a0)*r/.19);for(let i=0;i<=n;i++){const a=AR.a0+(AR.a1-AR.a0)*i/n;put(Math.cos(a)*r,Math.sin(a)*r);}}
 const {P,T,N,Wd,Ln}=ATIP;for(const sd of [1,-1]){const A=[P[0]+N[0]*sd*(Wd-.1)-T[0]*.0,P[1]+N[1]*sd*(Wd-.1)],B=[P[0]+T[0]*(Ln-.15),P[1]+T[1]*(Ln-.15)];for(let i=0;i<=7;i++){const k=i/7;put(A[0]+(B[0]-A[0])*k,A[1]+(B[1]-A[1])*k);}}}
// luz cálida del propio cartel sobre la nieve
const arrowL=new THREE.PointLight(0xffc880,0,9,1.6);arrowL.position.set(0,0,1.2);ARROW.add(arrowL);
// nieve que salta al clavarse

const SNOWB=[];for(let i=0;i<46;i++){const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:puffT,transparent:true,depthWrite:false,color:0xffffff,opacity:0}));scene.add(sp);SNOWB.push({sp,a:rnd()*6.28,v:.6+rnd()*1.6,up:1+rnd()*2.4});}
const ARROW_K=1.15,ARROW_TARGET=[6.4,3.45,-74.6];   // (11-12 v3) enemigo 28 m más lejos   // la punta queda por ENCIMA de la cabeza del francotirador, con aire (11-12, el usuario: «parece que le pincha la cabeza»; antes y=2.85)
const ARROW_BASE=[ARROW_TARGET[0]-ATIP.tip[0]*ARROW_K,0,ARROW_TARGET[2]];ARROW.scale.setScalar(ARROW_K);
function arrow(o,t){ARROW.visible=!!o;arrowL.intensity=0;SNOWB.forEach(q=>q.sp.material.opacity=0);if(!o)return;const yG=2.08,yF=ARROW_TARGET[1]-ATIP.tip[1]*ARROW_K;const d=Math.min(1,Math.max(0,o.drop??1));
 const bounce=x=>{const n=7.5625,k=2.75;if(x<1/k)return n*x*x;if(x<2/k)return n*(x-=1.5/k)*x+.75;if(x<2.5/k)return n*(x-=2.25/k)*x+.9375;return n*(x-=2.625/k)*x+.984375;};
 ARROW.position.set(ARROW_BASE[0],yF+(1-bounce(d))*22,ARROW_BASE[2]);ARROW.rotation.set(0,-.06,(o.wob||0)*.1*Math.sin(t*18)*Math.exp(-(o.wobT||0)*2));
 const gl=(yG-.4-yF)/ARROW_K;POLES.forEach(p=>{const top=.6,len=top-gl;p.scale.y=len;p.position.y=gl+len/2;});
 const ph=Math.floor(t*12);BULBS.forEach(B=>{const on=o.lights!==false&&((B.i+ph)%4!==0);B.b.material=on?B.onM:B.offM;B.gl.visible=on;});arrowL.intensity=o.lights===false?0:6;
 const bu=o.burst||0;SNOWB.forEach(q=>{if(bu<=0||bu>=1)return;const r=q.v*bu*1.8;q.sp.position.set(ARROW_BASE[0]-.3+Math.cos(q.a)*r,yG+q.up*bu*(1-bu)*2.4,ARROW_BASE[2]+Math.sin(q.a)*r*.6+.4);const sz=.35+bu*1.1;q.sp.scale.set(sz,sz,1);q.sp.material.opacity=.95*(1-bu);});}
// ---------- TERMÓMETRO GRANDE v2 (11-12, el usuario: «mejora un poco el termómetro»): termómetro antiguo de latón con la
// parte de arriba redonda, placa esmaltada, tornillos, tubo de cristal con brillo, bulbo rojo, nieve encima y carámbanos debajo;
// cuelga de un clavo del poste con un alambre, un poco torcido. El mercurio baja hasta −20 y el cristal se escarcha.
const THERMO=new THREE.Group();scene.add(THERMO);THERMO.visible=false;
const TW=.34,TH=1.22,thShape=(w,h)=>{const sh=new THREE.Shape(),r=w/2;sh.moveTo(-r,-h/2+.04);sh.quadraticCurveTo(-r,-h/2,-r+.04,-h/2);sh.lineTo(r-.04,-h/2);sh.quadraticCurveTo(r,-h/2,r,-h/2+.04);sh.lineTo(r,h/2-r);sh.absarc(0,h/2-r,r,0,Math.PI,false);sh.closePath();return sh;};
const thT=tex(200,720,(g,w,h)=>{const gr=g.createLinearGradient(0,0,w,0);gr.addColorStop(0,'#e9dcc0');gr.addColorStop(.5,'#f7efdd');gr.addColorStop(1,'#e4d4b4');g.fillStyle=gr;g.fillRect(0,0,w,h);
 for(let i=0;i<140;i++){g.fillStyle='rgba(150,110,60,'+(Math.random()*.12)+')';g.beginPath();g.arc(Math.random()*w,Math.random()*h,1+Math.random()*5,0,6.3);g.fill();}
 const Y=v=>120+(30-v)/60*480;g.fillStyle='#2e1c10';g.textAlign='right';
 for(let v=30;v>=-30;v-=2){const y=Y(v),big=v%10===0;g.fillRect(big?108:120,y-(big?2.5:1.2),big?36:22,big?5:2.4);if(big){g.font='900 34px Inter, Arial Black, sans-serif';g.fillText((v>0?'+':v<0?'−':'')+Math.abs(v),100,y+12);}}
 g.fillStyle='rgba(200,30,36,.18)';g.fillRect(14,Y(-20)-26,w-28,52);g.strokeStyle='#c81e24';g.lineWidth=5;g.strokeRect(14,Y(-20)-26,w-28,52);
 g.fillStyle='#c81e24';g.textAlign='center';g.font='900 40px Inter, Arial Black, sans-serif';g.fillText('°C',w/2,78);
 g.fillStyle='#4a6ea8';g.fillRect(150,Y(0)+4,8,Y(-30)-Y(0)-4);g.fillStyle='#c84a30';g.fillRect(150,Y(30),8,Y(0)-Y(30)-4);
 g.font='700 15px Inter, Arial, sans-serif';g.fillStyle='#5a4030';g.fillText('HIELO',w/2+10,Y(0)-10);});
thT.repeat.set(1/TW,1/TH);thT.offset.set(.5,.5);
const TG=new THREE.Group();TG.rotation.y=Math.PI;THERMO.add(TG);   // la cara de delante (+z) mira a la cámara (−z)
const brass=stdM(0xc0913a,{metalness:.85,roughness:.3});
{const fr=new THREE.Mesh(new THREE.ExtrudeGeometry(thShape(TW+.05,TH+.05),{depth:.035,bevelEnabled:true,bevelSize:.012,bevelThickness:.012,bevelSegments:3,curveSegments:32}),brass);fr.position.z=-.035;fr.castShadow=true;TG.add(fr);
 const pl=new THREE.Mesh(new THREE.ShapeGeometry(thShape(TW,TH),32),new THREE.MeshStandardMaterial({map:thT,roughness:.55}));pl.position.z=.014;TG.add(pl);
 for(const [x,y] of [[-.125,-.56],[.125,-.56],[-.125,.42],[.125,.42],[0,.6]]){const sc=new THREE.Mesh(new THREE.CylinderGeometry(.014,.014,.01,12),brass);sc.rotation.x=Math.PI/2;sc.position.set(x,y,.02);TG.add(sc);}}
const TX=.095;
const GLASS=new THREE.Mesh(new THREE.CylinderGeometry(.024,.024,.92,16),new THREE.MeshStandardMaterial({color:0xe6f4ff,transparent:true,opacity:.35,roughness:.05,metalness:.1}));GLASS.position.set(TX,-.01,.045);TG.add(GLASS);
{const hl=new THREE.Mesh(new THREE.PlaneGeometry(.006,.86),new THREE.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.8}));hl.position.set(TX-.01,-.01,.07);TG.add(hl);
 for(const y of [-.46,.45]){const cl=new THREE.Mesh(new THREE.BoxGeometry(.07,.02,.03),brass);cl.position.set(TX,y,.04);TG.add(cl);}}
const BULB=new THREE.Mesh(new THREE.SphereGeometry(.042,18,14),stdM(0xd01e24,{roughness:.15,metalness:.1,emissive:0x5a0000}));BULB.position.set(TX,-.5,.045);TG.add(BULB);
{const hb=new THREE.Mesh(new THREE.SphereGeometry(.012,8,6),new THREE.MeshBasicMaterial({color:0xffffff}));hb.position.set(TX-.016,-.485,.082);TG.add(hb);}
const MERC=new THREE.Mesh(new THREE.CylinderGeometry(.011,.011,1,10),stdM(0xe0242a,{roughness:.2,emissive:0x600000}));TG.add(MERC);
// nieve encima, carámbanos debajo, poste, clavo y alambre
{const sn=new THREE.Mesh(new THREE.SphereGeometry(.2,18,10,0,Math.PI*2,0,Math.PI/2),stdM(0xf6f9fc,{roughness:.9}));sn.scale.set(.95,.55,.75);sn.position.set(0,.6,.02);TG.add(sn);
 for(let k=0;k<6;k++){const L=.05+((k*37)%5)*.025,ic=new THREE.Mesh(new THREE.ConeGeometry(.012,L,6),stdM(0xd8f0fc,{roughness:.1,transparent:true,opacity:.85,emissive:0x203040}));ic.rotation.x=Math.PI;ic.position.set(-.14+k*.056,-.635-L/2,.0);TG.add(ic);}
 const post=new THREE.Mesh(new THREE.CylinderGeometry(.075,.085,3.0,10),stdM(0x5a4030,{roughness:.95}));post.position.set(0,-.65,.16);THERMO.add(post);
 const cap=new THREE.Mesh(new THREE.SphereGeometry(.12,12,8),stdM(0xf4f8fc));cap.scale.set(1,.45,1);cap.position.set(0,.85,.16);THERMO.add(cap);
 const nail=new THREE.Mesh(new THREE.CylinderGeometry(.009,.009,.09,6),darkM);nail.rotation.x=Math.PI/2;nail.position.set(0,.8,.06);THERMO.add(nail);
 for(const sx of [-1,1]){const a=new THREE.Vector3(0,.8,.03),b=new THREE.Vector3(sx*.08,.66,.0),d=b.clone().sub(a),w=new THREE.Mesh(new THREE.CylinderGeometry(.004,.004,d.length(),5),metM);w.position.copy(a).add(b).multiplyScalar(.5);w.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),d.normalize());THERMO.add(w);}}
const frostT=tex(200,720,(g,w,h)=>{const gr=g.createLinearGradient(0,0,0,h);gr.addColorStop(0,'rgba(240,250,255,.85)');gr.addColorStop(.25,'rgba(240,250,255,.22)');gr.addColorStop(.75,'rgba(240,250,255,.18)');gr.addColorStop(1,'rgba(240,250,255,.8)');g.fillStyle=gr;g.fillRect(0,0,w,h);
 for(let i=0;i<1600;i++){const x=Math.random()*w,y=Math.random()*h,e=Math.min(x,w-x,y,h-y);if(Math.random()*70<e-10)continue;g.fillStyle='rgba(255,255,255,'+(.4+Math.random()*.5)+')';g.beginPath();g.arc(x,y,.8+Math.random()*2.4,0,6.3);g.fill();}
 for(let i=0;i<50;i++){const side=i%4,x=side===0?4:side===1?w-4:Math.random()*w,y=side===2?4:side===3?h-4:Math.random()*h;g.strokeStyle='rgba(255,255,255,.55)';g.lineWidth=1.2;g.beginPath();g.moveTo(x,y);let a=Math.atan2(h/2-y,w/2-x),px=x,py=y;for(let k=0;k<5;k++){a+=(Math.random()-.5)*.8;px+=Math.cos(a)*8;py+=Math.sin(a)*8;g.lineTo(px,py);}g.stroke();}});
frostT.repeat.set(1/TW,1/TH);frostT.offset.set(.5,.5);
const FROST=new THREE.Mesh(new THREE.ShapeGeometry(thShape(TW,TH),32),new THREE.MeshBasicMaterial({map:frostT,transparent:true,opacity:0,depthWrite:false}));FROST.position.z=.075;TG.add(FROST);
function thermo(o){THERMO.visible=!!o;if(!o)return;THERMO.position.set(...(o.pos||[4.85,4.0,-17.32]));THERMO.rotation.set(0,o.ry||0,0);TG.rotation.z=o.tilt??.05;TG.position.set(0,0,-.02);
 const v=o.v??-20,y0=-.49,top=-.4+(v+30)/60*.8;MERC.scale.y=Math.max(.01,top-y0);MERC.position.set(TX,(top+y0)/2,.045);FROST.material.opacity=o.frost??0;}
// ---------- cielo pintado ----------
const skyU={top:{value:new THREE.Color()},mid:{value:new THREE.Color()},hor:{value:new THREE.Color()},sunDir:{value:new THREE.Vector3(0,.3,-1)},sunCol:{value:new THREE.Color()},sunSize:{value:.02},glow:{value:.3},stars:{value:0}};
const sky=new THREE.Mesh(new THREE.SphereGeometry(700,48,24),new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,fog:false,uniforms:skyU,
 vertexShader:'varying vec3 vD;void main(){vD=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:`uniform vec3 top,mid,hor,sunCol,sunDir;uniform float sunSize,glow,stars;varying vec3 vD;
 float h(vec3 p){return fract(sin(dot(p,vec3(12.9898,78.233,37.719)))*43758.5453);}
 void main(){float y=max(vD.y,0.);vec3 c=mix(hor,mid,smoothstep(0.,.22,y));c=mix(c,top,smoothstep(.2,.75,y));
  float d=distance(vD,normalize(sunDir));c+=sunCol*glow*exp(-d*4.);if(sunSize>0.)c=mix(c,sunCol,1.-smoothstep(sunSize*.85,sunSize,d));
  vec3 q=floor(vD*260.);float s=step(.996,h(q))*stars*smoothstep(.05,.3,y);c+=vec3(s);gl_FragColor=vec4(c,1.);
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
const SMOKE=[];for(const [x,z] of [[-22,-70],[34,-96],[16,-60],[-48,-100]])for(let k=0;k<14;k++){const m=new THREE.SpriteMaterial({map:smokeT,transparent:true,depthWrite:false,opacity:.75});const s=new THREE.Sprite(m);scene.add(s);SMOKE.push({s,x,z,k,ph:rnd()*6});}
function smoke(t){SMOKE.forEach(o=>{const u=((o.k/14)+t*.05)%1;const sc=2+u*9;o.s.position.set(o.x+u*6+Math.sin(o.ph+u*5)*1.2,2.2+u*22,o.z);o.s.scale.set(sc,sc,1);o.s.material.opacity=.75*(1-u)*Math.min(1,u*8);});}
// luna
const moonT=tex(256,256,(g,w,h)=>{const gr=g.createRadialGradient(128,128,40,128,128,128);gr.addColorStop(0,'rgba(255,250,220,.5)');gr.addColorStop(1,'rgba(255,250,220,0)');g.fillStyle=gr;g.fillRect(0,0,w,h);g.fillStyle='#fff8dc';g.beginPath();g.arc(128,128,46,0,7);g.fill();g.fillStyle='rgba(220,210,180,.6)';[[112,116,10],[140,140,7],[132,106,5]].forEach(([x,y,r])=>{g.beginPath();g.arc(x,y,r,0,7);g.fill();});});
const moon=new THREE.Sprite(new THREE.SpriteMaterial({map:moonT,transparent:true,depthWrite:false,fog:false}));moon.scale.set(110,110,1);scene.add(moon);
const MOODS={
 dia:{top:'#3f8fe0',mid:'#7fbdf0',hor:'#d6ecf6',sun:[-.45,.62,.55],sunCol:'#fff6d8',sunI:2.4,sunL:'#fff0d4',hemi:['#d8ecff','#9a7a56',1.25],fog:['#d6e8f0',40,260],glow:.25,ss:.0,cl:['#ffffff',1],stars:0,smoke:.6},
 tarde:{top:'#5a5aa0',mid:'#e8909a',hor:'#ffc276',sun:[.15,.12,-1],sunCol:'#ffd890',sunI:2.6,sunL:'#ffb070',hemi:['#ffc8c0','#7a5040',1.0],fog:['#f2b08c',35,230],glow:.9,ss:.035,cl:['#ffd0c0',1],stars:0,smoke:.85},
 invierno:{top:'#4f86cc',mid:'#94bde6',hor:'#f1e6d6',sun:[-.6,.26,.5],sunCol:'#ffe0b0',sunI:3.4,sunL:'#ffd8a8',hemi:['#cfe0ff','#8a8070',.95],fog:['#e8e4e0',30,170],glow:.2,ss:0,cl:['#f2f4f8',1],stars:0,smoke:.55},
 noche:{top:'#0c1638',mid:'#1e3068',hor:'#3a508a',sun:[-.75,.42,-.3],sunCol:'#c8d8ff',sunI:.9,sunL:'#9ab4ff',hemi:['#5a72c0','#1e1a28',.75],fog:['#22305a',25,200],glow:.15,ss:0,cl:['#6a7ab0',.8],stars:1,smoke:.35}};
let MOOD='invierno';
// mood(m): m = 'dia' | 'tarde' | 'noche' o [a, b, k] (mezcla de a hacia b, k 0..1) para pasar de un ambiente a otro SIN corte
function mood(m){const A=Array.isArray(m)?MOODS[m[0]]:MOODS[m],B=Array.isArray(m)?MOODS[m[1]]:A,k=Array.isArray(m)?m[2]:0;const name=Array.isArray(m)?(k<.5?m[0]:m[1]):m;MOOD=name;
 const C=(a,b)=>new THREE.Color(a).lerp(new THREE.Color(b),k),L=(a,b)=>a+(b-a)*k,night=(A===MOODS.noche?1-k:0)+(B===MOODS.noche?k:0);
 skyU.top.value.copy(C(A.top,B.top));skyU.mid.value.copy(C(A.mid,B.mid));skyU.hor.value.copy(C(A.hor,B.hor));const sd=new THREE.Vector3(...A.sun).normalize().lerp(new THREE.Vector3(...B.sun).normalize(),k).normalize();skyU.sunDir.value.copy(sd);skyU.sunCol.value.copy(C(A.sunCol,B.sunCol));skyU.glow.value=L(A.glow,B.glow);skyU.sunSize.value=L(A.ss,B.ss);skyU.stars.value=L(A.stars,B.stars);
 sun.color.copy(C(A.sunL,B.sunL));sun.intensity=L(A.sunI,B.sunI);hemi.color.copy(C(A.hemi[0],B.hemi[0]));hemi.groundColor.copy(C(A.hemi[1],B.hemi[1]));hemi.intensity=L(A.hemi[2],B.hemi[2]);scene.fog=new THREE.Fog(C(A.fog[0],B.fog[0]),L(A.fog[1],B.fog[1]),L(A.fog[2],B.fog[2]));
 CLOUDS.forEach(([s])=>{s.material.color.copy(C(A.cl[0],B.cl[0]));s.material.opacity=L(A.cl[1],B.cl[1]);});SMOKE.forEach(o=>o.s.material.color.copy(C(A===MOODS.noche?'#556':'#fff',B===MOODS.noche?'#556':'#fff')));
 moon.visible=night>.02;moon.material.opacity=Math.min(1,night);moon.position.copy(sd).multiplyScalar(600);
 LANT.forEach(l=>l.intensity=5*night);candle.intensity=6*night;window.__night=night;
 window.__sd=sd;}
// ---------- contorno de tinta ----------
const CR=[[-9,-14,2.6],[12,-20,3.2],[-3,-27,2.2],[20,-10,2.0],[-18,-33,3.5],[9,-36,2.4],[-26,-13,2.4],[26,-30,3],[-12,9,2],[6,11,1.8]];
const nz=(x,z)=>Math.sin(x*.41+1.3)*Math.sin(z*.53-.7)+.6*Math.sin(x*.97+z*.61)+.4*Math.sin(x*1.9-z*1.3);
const ss=(a,b,x)=>{const t=Math.max(0,Math.min(1,(x-a)/(b-a)));return t*t*(3-2*t);};
const CG=new THREE.Color('#f2f6fb'),CD=new THREE.Color('#a8988a'),CW=new THREE.Color('#8a6a52');
const terT=tex(512,512,(g,w,h)=>{g.fillStyle='#ffffff';g.fillRect(0,0,w,h);blot(g,w,h,60,['#e2e2e2','#f0f0f0'],20,70,.5);for(let i=0;i<300;i++){g.fillStyle=rnd()<.5?'#cfcfcf':'#ffffff';g.globalAlpha=.6;g.beginPath();g.ellipse(rnd()*w,rnd()*h,2+rnd()*3,2+rnd()*3,0,0,7);g.fill();}g.globalAlpha=1;},.2);
// (11-12 v6) el usuario: «sigue pareciendo una pegatina» → MONTÓN DE NIEVE 3D de verdad delante del francotirador enemigo (pies en 6.6, 2.052, −73.6).
// Se pinta en el fondo como todo lo demás y, en los planos de frente (s.front), se vuelve a pintar SOLO él en una capa transparente
// que va ENCIMA del dibujo: así la nieve 3D le tapa el cuerpo y parece metido dentro del escenario.
const MONTON=new THREE.Group();MONTON.name='monton_enemigo';{const mM=new THREE.MeshStandardMaterial({map:terT,color:0xf2f6fc,roughness:.96});MONTON.userData.mat=mM;
 // montículos redondeados medio enterrados (centro BAJO el suelo, solo asoma la cúpula): un ventisquero pegado delante y a los lados
 // [x, z, radio x, altura que asoma, radio z]
 const B=[[0,.32,.62,.30,.36],[-.48,.3,.48,.27,.34],[.5,.28,.5,.28,.34],[-.9,.12,.42,.22,.4],[.95,.08,.45,.24,.42],[0,.7,.85,.16,.4],[1.3,-.35,.55,.26,.55],[-1.2,-.3,.45,.2,.5],[.6,-.55,.5,.2,.4]];
 for(const [x,z,rx,h,rz] of B){const R=Math.max(rx,rz)*.9,m=new THREE.Mesh(new THREE.SphereGeometry(1,48,24),mM);m.scale.set(rx,R,rz);m.position.set(x,h-R,z);m.userData.h=h-R;m.castShadow=true;m.receiveShadow=true;MONTON.add(m);}}
MONTON.position.set(6.6,0,-73.6);   // (v7) ya no se usa: se veía como una pieza aparte
// cada montículo se apoya en el suelo REAL (rayo hacia abajo contra el terreno), que delante de él baja
function fitMonton(){const P=[];const v=new THREE.Vector3();scene.traverse(o=>{if(o.isMesh&&/^(campo|nomansland|behind)/.test((o.name||'')+' '+((o.parent&&o.parent.name)||'').trim())){const g=o.geometry.attributes.position;for(let i=0;i<g.count;i++){v.fromBufferAttribute(g,i).applyMatrix4(o.matrixWorld);if(Math.abs(v.x-6.6)<4&&Math.abs(v.z+73.6)<4)P.push([v.x,v.y,v.z]);}}});
 // altura del suelo = media ponderada de los vértices del terreno más cercanos (el rayo no daba con el terreno)
 const gy=(x,z)=>{let sw=0,sy=0;for(const q of P){const d=Math.hypot(q[0]-x,q[2]-z),w=1/(d*d+.01);if(d<1.2){sw+=w;sy+=w*q[1];}}return sw?sy/sw:2.05;};window.__GY=gy;
 // UN SOLO ventisquero liso (malla de alturas que sale del suelo y se funde con él), en vez de bolas sueltas
 MONTON.clear();const G=(x,z,cx,cz,sx,sz)=>Math.exp(-(((x-cx)/sx)**2+((z-cz)/sz)**2));
 const bump=(x,z)=>.15*G(x,z,0,.3,1.05,.32)+.06*G(x,z,0,.75,1.4,.45)+.12*G(x,z,-.9,0,.55,.5)+.12*G(x,z,.95,-.05,.55,.5)+.12*G(x,z,1.25,-.55,.6,.5)+.1*G(x,z,-1.15,-.5,.55,.5);
 const g=new THREE.PlaneGeometry(4.4,3.2,110,80);g.rotateX(-Math.PI/2);const ps=g.attributes.position;
 for(let i=0;i<ps.count;i++){const x=ps.getX(i),z=ps.getZ(i),b=bump(x,z);ps.setY(i,gy(6.6+x,-73.6+z)+b-.03-.15*(1-Math.min(1,b/.05)));}
 g.computeVertexNormals();MONTON.position.set(6.6,0,-73.6);const m=new THREE.Mesh(g);MONTON.add(m);MONTON.updateMatrixWorld(true);
 // MISMO material y color que el suelo (11-12 v7, el usuario: «esa línea blanca de nieve»): textura, escala y colores por vértice del terreno
 boxUV(g,.2);terrainColors(m);m.material=MONTON.userData.mat=new THREE.MeshStandardMaterial({map:terT,vertexColors:true,roughness:.96});m.castShadow=false;m.receiveShadow=true;}
// ================= (11-12 v8) FRANCOTIRADOR ENEMIGO EN 3D =================
// El usuario: «súper feo, se traspasa, superpuesto» → ya NO es un dibujo plano tumbado: es un muñeco 3D con la misma luz, sombras y niebla que la
// escena, al estilo del reparto: capucha blanca redonda con contorno negro, la CARA del reparto (textura que manda comp84 en cada fotograma:
// parpadeo, miradas, gestos), brazos finos oscuros con manos redondas, chaqueta blanca con correaje marrón, botas del vídeo del tanque
// (polaina crema + zapato oscuro) y fusil con mira y bípode. Tumbado en (6.6, suelo, -73.6) mirando hacia +z (hacia la granja).
const sInk=new THREE.ShaderMaterial({side:THREE.BackSide,uniforms:{k:{value:.0065},col:{value:new THREE.Color('#1a1210')}},
 vertexShader:'uniform float k;void main(){vec4 mv=modelViewMatrix*vec4(position,1.);vec3 n=normalize(normalMatrix*normal);mv.xyz+=n*(-mv.z)*k/projectionMatrix[1][1];gl_Position=projectionMatrix*mv;}',
 fragmentShader:'uniform vec3 col;void main(){gl_FragColor=vec4(col,1.);}'});
function sAddInk(m){let g=m.geometry.clone();['uv'].forEach(a=>g.deleteAttribute(a));g.deleteAttribute('normal');g=mergeVertices(g,1e-4);g.computeVertexNormals();const h=new THREE.Mesh(g,sInk);h.castShadow=false;m.add(h);return m;}
const SN=new THREE.Group();SN.name='sniper3d';scene.add(SN);SN.visible=false;
const snM={white:new THREE.MeshStandardMaterial({color:0xf3f6f9,roughness:.85}),white2:new THREE.MeshStandardMaterial({color:0xdde5ec,roughness:.9}),
 dark:new THREE.MeshStandardMaterial({color:0x261717,roughness:.7}),leather:new THREE.MeshStandardMaterial({color:0x8a5a2c,roughness:.7}),
 brass:new THREE.MeshStandardMaterial({color:0xd8b040,roughness:.35,metalness:.6}),gaiter:new THREE.MeshStandardMaterial({color:0xe6d9ac,roughness:.8}),
 shoe:new THREE.MeshStandardMaterial({color:0x2a2a24,roughness:.6}),wood:new THREE.MeshStandardMaterial({color:0x9a6030,roughness:.6}),
 metal:new THREE.MeshStandardMaterial({color:0x3a3e44,roughness:.35,metalness:.7}),lens:new THREE.MeshStandardMaterial({color:0x6c8aa8,roughness:.1,metalness:.3,emissive:0x203048}),
 snow:new THREE.MeshStandardMaterial({color:0xffffff,roughness:.95})};
const SM=(geo,mat,ink=true)=>{const m=new THREE.Mesh(geo,mat);m.castShadow=true;m.receiveShadow=true;if(ink)sAddInk(m);return m;};
const tube=(a,b,r,mat,ink=true,r1)=>{a=new THREE.Vector3(...a);b=new THREE.Vector3(...b);const d=b.clone().sub(a),L=d.length();const m=SM(new THREE.CylinderGeometry(r1??r,r,L,16,1),mat,ink);m.position.copy(a).add(b).multiplyScalar(.5);m.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),d.normalize());return m;};
const capsule=(a,b,r,mat,ink=true)=>{a=new THREE.Vector3(...a);b=new THREE.Vector3(...b);const d=b.clone().sub(a),L=d.length();const m=SM(new THREE.CapsuleGeometry(r,L,8,20),mat,ink);m.position.copy(a).add(b).multiplyScalar(.5);m.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),d.normalize());return m;};
const SNB=new THREE.Group();SN.add(SNB);            // cuerpo (respira)
// chaqueta tumbada (cápsula a lo largo de z), correaje y cartucheras
SNB.add(capsule([0,.2,-.25],[0,.2,-.95],.23,snM.white));
{const belt=SM(new THREE.TorusGeometry(.232,.028,8,40),snM.leather,false);belt.position.set(0,.2,-.78);SNB.add(belt);
 for(const x of [-.12,.12]){const p=SM(new THREE.BoxGeometry(.09,.07,.08),snM.leather);p.position.set(x,.08+.0,-.7);p.rotation.x=.2;SNB.add(p);}
 const buck=SM(new THREE.BoxGeometry(.06,.05,.02),snM.brass,false);buck.position.set(0,.2+.232,-.78);buck.rotation.x=-Math.PI/2;SNB.add(buck);
 const strap=tube([.16,.38,-.3],[-.12,.4,-.78],.018,snM.leather,false);SNB.add(strap);}
// nieve por encima de la espalda (blanco sobre blanco)
for(const [x,z,s] of [[-.05,-.55,.16],[.08,-.8,.13],[-.1,-.95,.1]]){const m=SM(new THREE.SphereGeometry(1,16,10),snM.snow,false);m.scale.set(s,s*.35,s*1.2);m.position.set(x,.42,z);SNB.add(m);}
// piernas finas oscuras abiertas y BOTAS DEL TANQUE (polaina crema con raya + zapato oscuro con la punta clavada en la nieve)
const LEGS=[];for(const sx of [-1,1]){const g=new THREE.Group();g.position.set(sx*.1,.14,-1.12);SN.add(g);LEGS.push(g);
 g.add(tube([0,0,0],[sx*.14,-.04,-.5],.045,snM.white2));
 const gt=tube([sx*.14,-.04,-.48],[sx*.17,-.05,-.66],.07,snM.gaiter);g.add(gt);
 const ln=tube([sx*.145,-.04,-.53],[sx*.16,-.045,-.6],.074,new THREE.MeshStandardMaterial({color:0xb9a877,roughness:.8}),false);g.add(ln);
 const sh=SM(new THREE.CapsuleGeometry(.075,.12,6,14),snM.shoe);sh.position.set(sx*.18,-.08,-.72);sh.rotation.x=.25;g.add(sh);}
// CABEZA: capucha blanca grande y redonda (como la del reparto) + cara del reparto en textura proyectada de frente
const HEAD=new THREE.Group();HEAD.position.set(0,.34,.0);SN.add(HEAD);
const HS=[.36,.35,.3];
{const h=SM(new THREE.SphereGeometry(1,48,32),snM.white);h.scale.set(...HS);HEAD.add(h);
 const cap=SM(new THREE.SphereGeometry(1,32,16,0,Math.PI*2,0,Math.PI/2),snM.snow,false);cap.position.set(0,HS[1]*.82,-.03);HEAD.add(cap);HEAD.userData.cap=cap;}
const faceCv=document.createElement('canvas');faceCv.width=faceCv.height=512;const faceT=new THREE.CanvasTexture(faceCv);faceT.colorSpace=THREE.SRGBColorSpace;
const FR=.27;   // radio de la cara (con su aro negro)
{const g=new THREE.SphereGeometry(1,64,48,0,Math.PI*2,0,Math.PI);g.scale(HS[0]*1.006,HS[1]*1.006,HS[2]*1.006);const p=g.attributes.position,uv=g.attributes.uv;
 for(let i=0;i<p.count;i++)uv.setXY(i,p.getX(i)/(2*FR)+.5,p.getY(i)/(2*FR)+.5+.0);
 const fm=new THREE.MeshStandardMaterial({map:faceT,emissive:0xffffff,emissiveMap:faceT,emissiveIntensity:.55,transparent:true,alphaTest:.5,roughness:.6,polygonOffset:true,polygonOffsetFactor:-2});
 fm.onBeforeCompile=sh=>{sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nvarying float vFz;varying vec2 vFp;').replace('#include <begin_vertex>','#include <begin_vertex>\nvFz=position.z;vFp=position.xy;');
  sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\nvarying float vFz;varying vec2 vFp;').replace('#include <map_fragment>','if(vFz<0.||length(vFp/vec2('+FR.toFixed(3)+','+(FR*1.03).toFixed(3)+'))>1.)discard;\n#include <map_fragment>');};
 const f=new THREE.Mesh(g,fm);f.position.z=.0;f.receiveShadow=true;HEAD.add(f);}
// brazos finos oscuros (como el reparto) con los codos en la nieve y manos redondas sujetando el fusil
const ARMS=new THREE.Group();SN.add(ARMS);
const HANDL=[.05,.1,.42],HANDR=[.22,.12,.12];
ARMS.add(tube([-.2,.26,-.3],[-.16,.05,.18],.028,snM.dark,false),tube([-.16,.05,.18],HANDL,.028,snM.dark,false),tube([.22,.26,-.3],[.27,.05,-.02],.028,snM.dark,false),tube([.27,.05,-.02],HANDR,.028,snM.dark,false));
for(const h of [HANDL,HANDR]){const m=SM(new THREE.SphereGeometry(.055,16,12),snM.dark,false);m.position.set(...h);ARMS.add(m);}
// FUSIL apuntando hacia +z: culata y madera, cañón, mira telescópica con lente azul, bípode y trapo blanco
const RIFLE=new THREE.Group();RIFLE.position.set(.17,.1,.1);SN.add(RIFLE);
{const st=SM(new THREE.BoxGeometry(.07,.09,.62),snM.wood);st.position.set(0,-.01,.12);RIFLE.add(st);
 RIFLE.add(tube([0,.02,.4],[0,.02,1.15],.016,snM.metal));
 const sc=tube([0,.1,.02],[0,.1,.42],.033,snM.metal);RIFLE.add(sc);
 const ln=SM(new THREE.CircleGeometry(.03,20),snM.lens,false);ln.position.set(0,.1,.425);RIFLE.add(ln);
 RIFLE.add(tube([0,.06,.12],[0,.1,.12],.012,snM.metal,false),tube([0,.06,.3],[0,.1,.3],.012,snM.metal,false));
 RIFLE.add(tube([0,.0,.95],[-.12,-.2,1.0],.009,snM.metal,false),tube([0,.0,.95],[.12,-.2,1.0],.009,snM.metal,false));
 const cl=SM(new THREE.CylinderGeometry(.03,.03,.12,12),snM.white2);cl.rotation.x=Math.PI/2;cl.position.set(0,.02,.75);RIFLE.add(cl);}
SN.traverse(o=>{if(o.isMesh&&o.material!==sInk){o.castShadow=true;o.receiveShadow=true;}});
let faceSrc=null;const faceImg=new Image();
// e = { face: dataURL de la cara, breath 0-1, kick 0-1, head [giroY,giroX,giroZ] (grados), hit 0-1 (balazo), y: altura del suelo }
window.SNIPER=async (e,cp)=>{SN.visible=!!e;if(!e)return;SN.position.set(6.6,(e.y??2.05),-73.6);
 SNB.scale.set(1,1+.04*(e.breath||0),1);SNB.position.y=-.004*(e.breath||0);
 LEGS[1].rotation.x=-.25*(e.kick||0);
 const hd=e.head||[0,0,0],hit=e.hit||0;const yaw=cp?Math.max(-.85,Math.min(.85,Math.atan2(cp[0]-6.6,cp[2]+73.6)*.9)):0;   // gira la cabeza hacia la cámara (como los dibujos)
 HEAD.rotation.set((hd[1]||0)*.012,yaw+THREE.MathUtils.degToRad((hd[2]||0)*.6),THREE.MathUtils.degToRad(hd[0]||0));   // misma sacudida que tenía el dibujo (head del reparto)HEAD.position.set(0,.34+.02*(e.breath||0),-.06*hit);
 RIFLE.position.z=.1-.05*(e.recoil||0);{const a=e.snowHead||0,cp=HEAD.userData.cap;cp.visible=a>.02;cp.scale.set(.2+.12*a,.03+.16*a,.18+.1*a);}
 if(e.face&&e.face!==faceSrc){faceSrc=e.face;faceImg.src=e.face;await faceImg.decode();const g=faceCv.getContext('2d');g.clearRect(0,0,512,512);g.drawImage(faceImg,0,0,512,512);faceT.needsUpdate=true;}};
function terrainColors(o){const g=o.geometry,p=g.attributes.position,c=new Float32Array(p.count*3),v=new THREE.Vector3(),col=new THREE.Color();
 for(let i=0;i<p.count;i++){v.fromBufferAttribute(p,i).applyMatrix4(o.matrixWorld);let d=.55*(v.z<-9?ss(.5,1.1,nz(v.x,v.z)):ss(.6,1.2,nz(v.x,v.z)));for(const [cx,cz,r] of CR){d=Math.max(d,.7*(1-ss(r*.45,r*.8,Math.hypot(v.x-cx,v.z-cz))));}
  if(v.y<1.95){col.copy(CW).lerp(CD,ss(.0,.15,-v.y+.15));}else col.copy(CG).lerp(CD,d);c[i*3]=col.r;c[i*3+1]=col.g;c[i*3+2]=col.b;}
 g.setAttribute('color',new THREE.BufferAttribute(c,3));}
window.INFO={};
new GLTFLoader().parse(Uint8Array.from(atob(GLB),c=>c.charCodeAt(0)).buffer,'',gl=>{const meshes=[];gl.scene.traverse(o=>{if(o.isMesh)meshes.push(o);});
 gl.scene.updateMatrixWorld(true);meshes.forEach(o=>{const n=o.material.name;const pn=(o.parent&&o.parent.name&&o.parent.name!=='Scene'?o.parent.name:o.name);
  if(/^(campo|nomansland|bosque_suelo|behind)/.test(pn)){boxUV(o.geometry,.2);terrainColors(o);o.material=REAL?new THREE.MeshStandardMaterial({map:terT,vertexColors:true,roughness:.96}):new THREE.MeshToonMaterial({map:terT,vertexColors:true,gradientMap:GRAD});o.receiveShadow=true;return;}
 const d=MAT[n]||{color:0xff00ff};const rep=(d.map&&d.map.userData.rep)||1;
  if(d.map)boxUV(o.geometry,rep);
  if(n==='sign'||n==='thermo'){const g=o.geometry,p=g.attributes.position;g.computeBoundingBox();const b=g.boundingBox,uv=g.attributes.uv;for(let i=0;i<p.count;i++)uv.setXY(i,(p.getX(i)-b.min.x)/(b.max.x-b.min.x),(p.getY(i)-b.min.y)/(b.max.y-b.min.y));uv.needsUpdate=true;d.map.wrapS=d.map.wrapT=THREE.ClampToEdgeWrapping;}o.material=REAL?new THREE.MeshStandardMaterial(Object.assign({color:0xffffff,roughness:/metal|tin|kettle|rust/.test(n)?.45:.9,metalness:/metal|tin|kettle/.test(n)?.5:0},d)):new THREE.MeshToonMaterial(Object.assign({color:0xffffff,gradientMap:GRAD},d));if(!d.map&&d.color!==undefined)o.material.color.set(d.color);
  const nm=(o.parent&&o.parent.name&&o.parent.name!=='Scene'?o.parent.name:o.name);
  o.castShadow=!NOSHADOW.test(nm);o.receiveShadow=true;
  if(!REAL&&!NOINK.test(nm)){let g=o.geometry.clone();['normal','uv'].forEach(a=>g.deleteAttribute(a));g=mergeVertices(g,1e-3);g.computeVertexNormals();g.clearGroups();const h=new THREE.Mesh(g,inkM);h.castShadow=false;h.receiveShadow=false;o.add(h);}});
 scene.add(gl.scene);window.DONE=true;});
// ---- bandera del canal (logo Archivo Raro) ----
const FLAG_POS=window.FLAG_POS||[-16,1.1,1.25];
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
// SHOT: {p, l, fov, mood, t}
const composer=new EffectComposer(r);composer.setPixelRatio(1);composer.setSize(W,H);composer.addPass(new RenderPass(scene,cam));
const bokeh=new BokehPass(scene,cam,{focus:6,aperture:.0004,maxblur:.008});composer.addPass(bokeh);composer.addPass(new OutputPass());
window.SHOT=async s=>{await window.SNIPER(s.ene||null,s.p);mood(s.mood||'invierno');inkM.uniforms.k.value=s.ink??.0024;const HID=[];if(s.hide)scene.traverse(o=>{if(s.hide.some(h=>o.name&&o.name.startsWith(h))&&o.visible){o.visible=false;HID.push(o);}});cam.position.set(...s.p);cam.lookAt(...s.l);cam.fov=s.fov||40;cam.updateProjectionMatrix();const t=s.t||0;
 sky.position.copy(cam.position);
 if(MOOD!=='noche'){const L=new THREE.Vector3(...s.l);sun.position.copy(L).addScaledVector(window.__sd,90);sun.target.position.copy(L);sun.target.updateMatrixWorld();}
 else{const L=new THREE.Vector3(...s.l);sun.position.copy(L).addScaledVector(window.__sd,90);sun.target.position.copy(L);sun.target.updateMatrixWorld();}
 CLOUDS.forEach(([c,p0])=>c.position.x=p0.x+t*1.5);smoke(t);snowfall(t,s.snow);FLAMES.forEach(([sp])=>sp.visible=!s.noFire);flames(t);smokes(t);arrow(s.arrow,t);thermo(s.thermo);fireL.intensity=3.5*(1+.15*Math.sin(t*19)+.1*Math.sin(t*31));waveFlag(t);uprightFlag();
 candle.intensity=6*(window.__night||0)*(1+.12*Math.sin(t*23)+.08*Math.sin(t*37));
 if(REAL&&s.dof!==0){const L=new THREE.Vector3(...s.l);bokeh.uniforms.focus.value=s.focus??cam.position.distanceTo(L);bokeh.uniforms.aperture.value=s.ap??.00035;bokeh.uniforms.maxblur.value=s.maxblur??.007;composer.render();}
 else r.render(scene,cam);HID.forEach(o=>o.visible=true);cam.updateMatrixWorld();const img=s.noimg?null:r.domElement.toDataURL('image/jpeg',.92);let fg=null;
 // (v7) CAPA DELANTERA por PROFUNDIDAD: se vuelve a pintar la escena recortada por un plano a la distancia del enemigo; lo que esté MÁS CERCA
 // que él (el suelo de delante, la roca…) queda en la capa y le tapa. El enemigo va un poco hundido (tumbado en un hoyo) → el suelo real le tapa el cuerpo.
 {const EP=new THREE.Vector3(6.6,2.05,-73.6),pr=EP.clone().project(cam);if(false&&!s.noimg&&Math.abs(pr.x)<1.4&&Math.abs(pr.y)<1.4&&pr.z<1){const n=EP.clone().sub(cam.position).normalize();
  const pl=new THREE.Plane(n.clone().negate(),n.dot(EP)-.12),pf=new THREE.Plane(n.clone(),-(n.dot(EP)-3.5));sky.visible=false;const bg=scene.background;scene.background=null;r.setClearColor(0x000000,0);r.clear();r.clippingPlanes=[pl,pf];
  r.render(scene,cam);fg=r.domElement.toDataURL('image/png');r.clippingPlanes=[];sky.visible=true;scene.background=bg;}}   // solo lo que está entre 3,5 m delante de él y él (nido, rocas, suelo cercano), con el mismo desenfoque
 return {img,fg,cam:{m:cam.matrixWorldInverse.toArray(),pr:cam.projectionMatrix.toArray()}};};
window.PICK=(px,py)=>{const r=new THREE.Raycaster();r.setFromCamera(new THREE.Vector2(px/1080*2-1,1-py/1920*2),cam);return r.intersectObjects(scene.children,true).filter(h=>h.object.isMesh).slice(0,3).map(h=>{let o=h.object,n=[];while(o){if(o.name)n.push(o.name);o=o.parent;}return n.join('<')+' @'+h.point.toArray().map(v=>v.toFixed(1));});};
