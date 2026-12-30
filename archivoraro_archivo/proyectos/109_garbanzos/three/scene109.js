// scene109.js — EL CAMIÓN DE PATATAS (campo de verano, mediodía). Luz, cielo por hora del día (estado.hora; sin poner nada, 12.5), contorno, bandera del canal, objetos sueltos (obj3) y SHOT/HGT. El mundo está en escenario109.js y lo que se mueve en salas109.js. Claves: ../CLAVES_ESCENARIO.md
import * as THREE from 'three';
import {construir} from './escenario109.js';
const W=1080,H=1920,PI=Math.PI;
const r=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});r.setPixelRatio(1);r.setSize(W,H);r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFSoftShadowMap;
r.toneMapping=THREE.NoToneMapping;r.outputColorSpace=THREE.SRGBColorSpace;document.body.appendChild(r.domElement);
const scene=new THREE.Scene();window.__SCENE=scene;window.__THREE=THREE;const cam=new THREE.PerspectiveCamera(40,W/H,.05,1100);
const rnd=(()=>{let s=102;const f=()=>(s=(s*16807)%2147483647)/2147483647;f.v=x=>{if(x!==undefined)s=x;return s;};return f;})();   // rnd.v(n) fija la semilla: así cambiar una textura no mueve árboles, trigo ni matas
function tex(w,h,draw,rep=1){const c=document.createElement('canvas');c.width=w;c.height=h;draw(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=8;t.userData.rep=rep;return t;}
const blot=(g,w,h,n,cols,r0,r1,a=.25)=>{for(let i=0;i<n;i++){g.globalAlpha=a*(.4+.6*rnd());g.fillStyle=cols[i%cols.length];g.beginPath();g.ellipse(rnd()*w,rnd()*h,r0+rnd()*(r1-r0),(r0+rnd()*(r1-r0))*(.5+rnd()*.5),rnd()*3,0,7);g.fill();}g.globalAlpha=1;};
const grain=(g,w,h,n,cols,vert,a=.5)=>{for(let i=0;i<n;i++){g.strokeStyle=cols[i%cols.length];g.globalAlpha=a*(.5+.5*rnd());g.lineWidth=1.5+rnd()*3;const p=rnd()*(vert?w:h);g.beginPath();
  if(vert){g.moveTo(p,0);g.bezierCurveTo(p+rnd()*14-7,h*.3,p+rnd()*14-7,h*.7,p+rnd()*8-4,h);}else{g.moveTo(0,p);g.bezierCurveTo(w*.3,p+rnd()*14-7,w*.7,p+rnd()*14-7,w,p+rnd()*8-4);}g.stroke();}g.globalAlpha=1;};
const MAT={};
const gm=new Uint8Array([90,90,90,255,175,175,175,255,255,255,255,255]);const GRAD=new THREE.DataTexture(gm,3,1,THREE.RGBAFormat);GRAD.minFilter=GRAD.magFilter=THREE.NearestFilter;GRAD.needsUpdate=true;
function boxUV(geo,rep){const p=geo.attributes.position,n=geo.attributes.normal,uv=new Float32Array(p.count*2);for(let i=0;i<p.count;i++){const ax=Math.abs(n.getX(i)),ay=Math.abs(n.getY(i)),az=Math.abs(n.getZ(i));let u,v;
 if(ay>=ax&&ay>=az){u=p.getX(i);v=p.getZ(i);}else if(ax>=az){u=p.getZ(i);v=p.getY(i);}else{u=p.getX(i);v=p.getY(i);}uv[i*2]=u*rep;uv[i*2+1]=v*rep;}geo.setAttribute('uv',new THREE.BufferAttribute(uv,2));}
const ss=(a,b,x)=>{const t=Math.max(0,Math.min(1,(x-a)/(b-a)));return t*t*(3-2*t);};
// ---------- luces: sol/luna con sombra, cielo y 7 luces de punto que se reparten las lámparas más cercanas a la cámara ----------
const hemi=new THREE.HemisphereLight(0xffffff,0x888888,1.2);scene.add(hemi);
const sun=new THREE.DirectionalLight(0xffffff,2.2);sun.castShadow=true;sun.shadow.mapSize.set(4096,4096);sun.shadow.bias=-.0011;sun.shadow.normalBias=.045;Object.assign(sun.shadow.camera,{near:1,far:330});scene.add(sun);scene.add(sun.target);
const POOL=[...Array(7)].map(()=>{const l=new THREE.PointLight(0xffb060,0,10,1.4);scene.add(l);return l;});
// ---------- cielo ----------
const skyU={top:{value:new THREE.Color()},mid:{value:new THREE.Color()},hor:{value:new THREE.Color()},sunDir:{value:new THREE.Vector3(0,.3,-1)},sunCol:{value:new THREE.Color()},sunSize:{value:.02},glow:{value:.3},stars:{value:0},lunaD:{value:new THREE.Vector3(0,.3,-1)},lunaG:{value:0}};
const sky=new THREE.Mesh(new THREE.SphereGeometry(900,48,24),new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,fog:false,uniforms:skyU,
 vertexShader:'varying vec3 vD;void main(){vD=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:`uniform vec3 top,mid,hor,sunCol,sunDir,lunaD;uniform float sunSize,glow,stars,lunaG;varying vec3 vD;
 float h(vec3 p){return fract(sin(dot(p,vec3(12.9898,78.233,37.719)))*43758.5453);}
 void main(){float y=max(vD.y,0.);vec3 c=mix(hor,mid,smoothstep(0.,.20,y));c=mix(c,top,smoothstep(.16,.70,y));
  float d=distance(vD,normalize(sunDir));c+=sunCol*glow*exp(-d*4.);if(sunSize>0.)c=mix(c,sunCol*1.15,(1.-smoothstep(sunSize*.93,sunSize,d))*step(.001,glow));
  float e=distance(vD,normalize(lunaD));c+=vec3(.30,.50,.95)*lunaG*exp(-e*3.2);
  vec3 q=floor(vD*150.);vec3 fq=fract(vD*150.)-.5;float s=step(.9966,h(q))*stars*smoothstep(.04,.22,y)*(1.-smoothstep(.10,.30+.15*h(q+3.),length(fq)));c+=vec3(s);gl_FragColor=vec4(c,1.);
#include <colorspace_fragment>
}`}));
sky.renderOrder=-10;scene.add(sky);
function cloudTex(v){return tex(1536,768,(g,w,h)=>{   // cúmulo de verano: silueta de muchos bultos con el borde limpio, luz de arriba a la izquierda y panza azulada (sin aros)
 const P=[],B=[[.50,.40,.200],[.34,.50,.150],[.66,.48,.160],[.22,.60,.110],[.79,.60,.115],[.44,.30,.120],[.58,.30,.115],[.12,.68,.070],[.89,.68,.065]].map(([x,y,r],i)=>[x*w+(rnd()-.5)*110,y*h+(rnd()-.5)*(i<3?70:40)+(v===1&&i===0?60:0),r*w*(.82+rnd()*.32)]);
 for(const [x,y,r] of B){P.push([x,y,r]);const n=9+(r/22|0);for(let i=0;i<n;i++){const a=-PI*(1.12-1.24*(i+rnd()*.7)/n),k=r*(.20+rnd()*.20);P.push([x+r*.86*Math.cos(a),y+r*.86*Math.sin(a),k]);}}
 const yb=h*.80;{const y0=Math.min(...P.map(p=>p[1]-p[2])),k=Math.min(1,(yb-24)/(yb-y0));for(const p of P){p[0]=w/2+(p[0]-w/2)*k;p[1]=yb+(p[1]-yb)*k;p[2]*=k;}}g.save();g.beginPath();g.rect(0,0,w,yb);g.clip();g.fillStyle='#fff';for(const [x,y,r] of P){g.beginPath();g.arc(x,y,r,0,7);g.fill();if(r>95&&Math.abs(x-w/2)<w*.2)g.fillRect(x-r*.7,y,r*1.4,yb-y);}g.beginPath();g.ellipse(w/2,yb-10,w*.41,54,0,0,7);g.fill();g.restore();
 g.globalCompositeOperation='source-atop';let q=g.createLinearGradient(0,h*.18,0,yb);q.addColorStop(0,'#eaf1fb');q.addColorStop(.55,'#cddcf0');q.addColorStop(1,'#a3bbdd');g.fillStyle=q;g.fillRect(0,0,w,h);
 P.sort((a,b)=>b[2]-a[2]);for(const [x,y,r] of P){q=g.createRadialGradient(x-r*.30,y-r*.34,r*.12,x-r*.08,y-r*.08,r*1.02);const t=Math.max(0,Math.min(1,(y-h*.30)/(h*.5))),al=.95-.62*t;q.addColorStop(0,`rgba(255,255,255,${al})`);q.addColorStop(.62,`rgba(255,255,255,${al*.72})`);q.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=q;g.beginPath();g.arc(x,y,r*1.02,0,7);g.fill();}
 for(let i=0;i<30;i++){const x=w*(.14+.72*rnd()),y=h*(.56+.22*rnd()),r=34+rnd()*76;q=g.createRadialGradient(x,y,r*.1,x,y,r);q.addColorStop(0,'rgba(140,166,208,.34)');q.addColorStop(1,'rgba(140,166,208,0)');g.fillStyle=q;g.save();g.translate(x,y);g.scale(1.6,.6);g.translate(-x,-y);g.beginPath();g.arc(x,y,r,0,7);g.fill();g.restore();}
 g.globalCompositeOperation='destination-out';q=g.createLinearGradient(0,yb-44,0,yb);q.addColorStop(0,'rgba(0,0,0,0)');q.addColorStop(1,'rgba(0,0,0,1)');g.fillStyle=q;g.fillRect(0,yb-44,w,60);g.globalCompositeOperation='source-over';});}
const CT=[cloudTex(0),cloudTex(1),cloudTex(2)],CLOUDS=[];
for(let i=0;i<26;i++){CT[i%3].wrapS=CT[i%3].wrapT=THREE.ClampToEdgeWrapping;const m=new THREE.SpriteMaterial({map:CT[i%3],transparent:true,depthWrite:false,fog:false});const s=new THREE.Sprite(m),gr=i<18,a=(gr?i/18:(i-18)/12+.03)*PI*2+(rnd()-.5)*.22,R=gr?640+rnd()*80:820;
 const k=gr?130+rnd()*95:60+rnd()*36;s.position.set(Math.sin(a)*R,gr?(i%2?100+rnd()*90:250+rnd()*150):62+rnd()*26,-Math.cos(a)*R);s.scale.set(k*2.15*(i%2?-1:1),k,1);s.renderOrder=gr?-8:-9;scene.add(s);CLOUDS.push([s,s.position.clone()]);}
// luna con cráteres (sprite; su tamaño y su sitio se mandan con estado.luna=[x,y,z,tamaño])
const moonT=tex(1024,1024,(g,w,h)=>{const c=512,R=330;let q=g.createRadialGradient(c,c,R*.9,c,c,510);q.addColorStop(0,'rgba(214,232,255,.62)');q.addColorStop(.35,'rgba(150,190,255,.24)');q.addColorStop(1,'rgba(120,160,255,0)');g.fillStyle=q;g.fillRect(0,0,w,h);
 g.save();g.beginPath();g.arc(c,c,R,0,7);g.clip();q=g.createRadialGradient(c-90,c-110,40,c,c,R*1.05);q.addColorStop(0,'#fffdf0');q.addColorStop(.7,'#f3f0dc');q.addColorStop(1,'#cfd6e4');g.fillStyle=q;g.fillRect(0,0,w,h);
 for(const [x,y,a,b] of [[-120,-60,96,74],[60,-150,70,52],[90,60,120,90],[-60,150,84,60],[190,-60,52,40],[-210,90,44,38],[10,10,40,30],[150,200,46,34],[-20,-240,40,26]]){g.fillStyle='rgba(186,194,206,.50)';g.beginPath();g.ellipse(c+x,c+y,a,b,.3,0,7);g.fill();g.fillStyle='rgba(166,176,196,.42)';g.beginPath();g.ellipse(c+x+a*.12,c+y+b*.16,a*.66,b*.6,.3,0,7);g.fill();}g.restore();});
const moon=new THREE.Sprite(new THREE.SpriteMaterial({map:moonT,transparent:true,depthWrite:false,fog:false}));moon.renderOrder=-9;scene.add(moon);
// ---------- la hora del día: claves que se mezclan ----------
const nocheM={top:'#0c1550',mid:'#2440a0',hor:'#6a86cc',sunL:'#b4c6ff',sunI:1.35,hemi:['#5a70c8','#2c3466',1.25],fog:['#3c57a8',40,430],glow:0,stars:1,cl:['#5a78c4',.55],n:1};
const HORAS=[[0,nocheM],[4.7,nocheM],[5.7,{top:'#3f62d8',mid:'#ff9fc0',hor:'#ffb8a0',sunL:'#ffd0a0',sunI:1.7,hemi:['#c8c4ff','#7a6470',1.5],fog:['#c89aa0',30,400],glow:.55,stars:.15,cl:['#ffb8a4',.9],n:.35}],
 [6.8,{top:'#3f86f0',mid:'#8fd0ff',hor:'#ffe4dc',sunL:'#fff0e0',sunI:2.75,hemi:['#f0f0ff','#9a90a4',1.4],fog:['#f6e4e4',55,470],glow:.5,stars:0,cl:['#ffe8d0',1],n:0}],
 [10,{top:'#1f7cf0',mid:'#5cc0ff',hor:'#e4f4ff',sunL:'#fff8ec',sunI:2.8,hemi:['#eef6ff','#a49cac',1.4],fog:['#d8f0ff',80,560],glow:.22,stars:0,cl:['#ffffff',1],n:0}],
 [12.5,{top:'#2a78cc',mid:'#64aee2',hor:'#d6eaf0',sunL:'#fff3dc',sunI:3.0,hemi:['#dfeaff','#a8917a',1.28],fog:['#c9dde6',130,900],glow:.16,stars:0,cl:['#ffffff',1],n:0}],
 [15.5,{top:'#2f88e4',mid:'#7cc8f6',hor:'#f2f2ea',sunL:'#fff4e0',sunI:2.8,hemi:['#f4f6ff','#ac9c94',1.4],fog:['#e8ecf0',80,540],glow:.32,stars:0,cl:['#fff6e4',1],n:0}],
 [17.5,{top:'#4a93d8',mid:'#a4d0e6',hor:'#ffe2b0',sunL:'#fff0d2',sunI:2.75,hemi:['#eaeeff','#b09c8c',1.38],fog:['#f4dcb8',70,480],glow:.45,stars:0,cl:['#fff0d4',1],n:0}],
 [19.2,{top:'#4a6cae',mid:'#e2a988',hor:'#ffb676',sunL:'#ffcc98',sunI:2.6,hemi:['#ffe6da','#96745c',1.35],fog:['#e8b490',45,430],glow:.6,stars:0,cl:['#ffcfa4',1],n:.12}],
 [20.5,{top:'#1a2c6c',mid:'#4f60a8',hor:'#d89a90',sunL:'#c4ccf4',sunI:1.8,hemi:['#8a96dc','#3c3c68',1.42],fog:['#6a72ac',34,420],glow:.2,stars:.5,cl:['#9a86b8',.8],n:.75}],[21.8,nocheM],[24,nocheM]];
const DIR=[[0,[-.40,.80,.42]],[4.7,[-.2,.70,.45]],[5.7,[.70,.34,.42]],[6.8,[-.72,.40,.46]],[10,[-.62,.60,.50]],[15.5,[-.62,.60,.50]],[17.5,[-.70,.42,.46]],[19.2,[-.80,.30,.36]],[20.5,[-.55,.6,.40]],[21.8,[-.40,.80,.42]],[24,[-.40,.80,.42]]];
const V3=(x,y,z)=>new THREE.Vector3(x,y,z),CALIDO=new THREE.Color('#fff0dc'),CALIDO2=new THREE.Color('#8a705c');let NIGHT=0;const SD=new THREE.Vector3();
function hora(h,s){h=((h%24)+24)%24;let i=0;while(i<HORAS.length-2&&h>HORAS[i+1][0])i++;const [a,A]=HORAS[i],[b,B]=HORAS[i+1],k=ss(a,b,h),C=(x,y)=>new THREE.Color(x).lerp(new THREE.Color(y),k),L=(x,y)=>x+(y-x)*k;
 skyU.top.value.copy(C(A.top,B.top));skyU.mid.value.copy(C(A.mid,B.mid));skyU.hor.value.copy(C(A.hor,B.hor));skyU.glow.value=L(A.glow,B.glow);skyU.stars.value=L(A.stars,B.stars);skyU.sunCol.value.copy(C(A.sunL,B.sunL));
 const u=(h-5.2)/14.6,an=u*PI;skyU.sunDir.value.set(...(s.sol||[Math.cos(an)*.9,Math.sin(an)*.95,.62])).normalize();skyU.sunSize.value=(u>-.02&&u<1.02)?.075:0;
 sun.color.copy(C(A.sunL,B.sunL));sun.intensity=L(A.sunI,B.sunI)*(s.solI??1);hemi.color.copy(C(A.hemi[0],B.hemi[0]));hemi.groundColor.copy(C(A.hemi[1],B.hemi[1]));hemi.intensity=L(A.hemi[2],B.hemi[2])*(s.hemiI??1);scene.fog=new THREE.Fog(C(A.fog[0],B.fog[0]),L(A.fog[1],B.fog[1])*(s.niebla||1),L(A.fog[2],B.fog[2])*(s.niebla||1));
 CLOUDS.forEach(([q])=>{q.material.color.copy(C(A.cl[0],B.cl[0]));q.material.opacity=L(A.cl[1],B.cl[1]);});NIGHT=L(A.n,B.n);window.__night=NIGHT;
 // luna: sale por la izquierda a las 20 y se pone por la derecha a las 6; estado.luna la coloca a mano (dirección desde la cámara y tamaño)
 const hm=h<12?h+24:h,v=(hm-19.6)/10.8,vis=s.luna?1:(v>0&&v<1?1:0),lm=s.luna||[-.75+1.5*v,.12+.62*Math.sin(PI*Math.max(0,Math.min(1,v))),-1,1];moon.visible=vis>0&&NIGHT>.05;const LD=new THREE.Vector3(lm[0],lm[1],lm[2]).normalize();moon.position.copy(LD).multiplyScalar(760);moon.scale.setScalar(200*(lm[3]||1));moon.material.opacity=Math.min(1,NIGHT*1.4);skyU.lunaD.value.copy(LD);skyU.lunaG.value=moon.visible?.30*NIGHT:0;
 let j=0;while(j<DIR.length-2&&h>DIR[j+1][0])j++;const q=ss(DIR[j][0],DIR[j+1][0],h);SD.set(...DIR[j][1]).lerp(new THREE.Vector3(...DIR[j+1][1]),q);if(s.luna&&NIGHT>.5)SD.set(lm[0],Math.max(.55,lm[1]),lm[2]*.8);if(s.luzD)SD.set(...s.luzD);
 SD.normalize();}
// ---------- contorno de tinta: fino y del color oscurecido de cada cosa ----------
const inkM=new THREE.ShaderMaterial({side:THREE.BackSide,fog:false,uniforms:{k:{value:.0012},luz:{value:1},col:{value:new THREE.Color('#4a3226')}},
 vertexShader:`uniform float k;void main(){vec4 q=vec4(position,1.);vec3 nn=normal;
#ifdef USE_INSTANCING
q=instanceMatrix*q;nn=mat3(instanceMatrix)*nn;
#endif
vec4 mv=modelViewMatrix*q;vec3 n=normalize(normalMatrix*nn);float d=-mv.z;mv.xyz+=n*min(d,25.)*k*mix(1.,.45,smoothstep(5.,24.,d));gl_Position=projectionMatrix*mv;}`,
 fragmentShader:'uniform vec3 col;uniform float luz;void main(){gl_FragColor=vec4(col*luz,1.);}'});
const inkThin=inkM.clone();inkThin.uniforms={k:{value:.0004},luz:inkM.uniforms.luz,col:inkM.uniforms.col};
const inkFat=inkM.clone();inkFat.uniforms={k:{value:.002},luz:inkM.uniforms.luz,col:inkM.uniforms.col};
const INKC={},MED=t=>{const im=t&&t.image;if(!im||!im.width)return new THREE.Color(1,1,1);const c=document.createElement('canvas');c.width=c.height=1;const g=c.getContext('2d');g.drawImage(im,0,0,1,1);const p=g.getImageData(0,0,1,1).data;return new THREE.Color().setRGB(p[0]/255,p[1]/255,p[2]/255,THREE.SRGBColorSpace);};
const inkDe=(d,fina)=>{const B=fina==='g'?inkFat:fina?inkThin:inkM;const c=new THREE.Color(d&&d.color!==undefined?d.color:0xffffff);if(d&&d.map)c.multiply(MED(d.map));const h={};c.getHSL(h);const L=Math.max(.03,h.l*.28);c.setHSL(h.h,Math.min(.75,h.s*1.05),L);const q=c.getHexString()+(fina==='g'?'g':fina?'f':'');if(!INKC[q]){const m=B.clone();m.uniforms={k:B.uniforms.k,luz:inkM.uniforms.luz,col:{value:c}};INKC[q]=m;}return INKC[q];};
const G=window.G=construir({THREE,scene,MAT,GRAD,inkM,inkThin,inkDe,boxUV,tex,blot,grain,ss,rnd});
// ---------- bandera del canal ----------
function logoCanvas(g,w,h){const Y='#ecc65a',Y2='#d1a843',INK='#14151a',PAPER='#ece6d6';g.fillStyle='#17181d';g.fillRect(0,0,w,h);for(let y=0;y<h;y+=3){g.fillStyle=`rgba(255,255,255,${.025+.02*rnd()})`;g.fillRect(0,y,w,1);}
 g.save();g.translate(w*.5,h*.36);const k=h/1080*1.25;g.scale(k,k);g.fillStyle=Y;g.fill(new Path2D('M-250,-150 L-90,-150 L-50,-110 L250,-110 L250,170 L-250,170Z'));g.fillStyle=Y2;g.fill(new Path2D('M-250,-80 L250,-80 L250,170 L-250,170Z'));
 g.fillStyle=INK;g.fill(new Path2D('M-150,40 Q0,-70 150,40 Q0,150 -150,40Z'));g.fillStyle=Y;g.beginPath();g.arc(0,40,46,0,7);g.fill();g.fillStyle=INK;g.beginPath();g.arc(0,40,20,0,7);g.fill();g.fillStyle=Y;g.beginPath();g.arc(12,28,7,0,7);g.fill();g.restore();
 g.textAlign='center';const T=(txt,y,sz,col,ls)=>{g.font=`900 ${sz}px Inter, Arial Black, sans-serif`;if(g.letterSpacing!==undefined)g.letterSpacing=ls;g.fillStyle=col;g.fillText(txt,w/2,y);};T('ARCHIVO',h*.79,h*.17,PAPER,'-2px');T('RARO',h*.95,h*.16,Y,`${h*.03}px`);
 g.strokeStyle='rgba(255,255,255,.18)';g.setLineDash([6,6]);g.lineWidth=2;g.strokeRect(14,14,w-28,h-28);g.setLineDash([]);}
const flagT=tex(900,600,logoCanvas);flagT.wrapS=flagT.wrapT=THREE.ClampToEdgeWrapping;const FW=1.5,FH=1.0,BAND=[];
for(const [x,y,z,ry,k] of G.BANDERAS){const g=new THREE.PlaneGeometry(FW,FH,24,10);g.translate(FW/2,0,0);const p0=g.attributes.position.array.slice(),gr=new THREE.Group();gr.name='bandera';const A=new THREE.Mesh(g,new THREE.MeshLambertMaterial({map:flagT,emissive:0x202020}));A.castShadow=true;const tb=flagT.clone();tb.repeat.x=-1;tb.offset.x=1;tb.needsUpdate=true;const B=new THREE.Mesh(g,new THREE.MeshLambertMaterial({map:tb,side:THREE.BackSide,emissive:0x202020}));gr.add(A,B);gr.position.set(x,y,z);gr.rotation.y=ry;gr.scale.setScalar(k);scene.add(gr);BAND.push([g,p0]);}
function ondea(t){for(const [g,p0] of BAND){const a=g.attributes.position.array;for(let i=0;i<a.length;i+=3){const x=p0[i],y=p0[i+1],m=Math.pow(x/FW,1.15);a[i+2]=m*(.17*Math.sin(x*3.4-t*5.2+y*.6)+.06*Math.sin(x*7-t*8.7-y*1.7));a[i]=x-m*.06;a[i+1]=y-m*(.08+.04*Math.sin(t*2.1+x*2))*(1+y*.3);}g.attributes.position.needsUpdate=true;g.computeVertexNormals();}}
// ---------- objetos sueltos (estado.obj3 = [{k,p,s,r,d,o,spin}]) ----------
const TM=(c,e)=>new THREE.MeshToonMaterial(Object.assign({color:c,gradientMap:GRAD},e||{}));
const puffT=tex(256,256,(g,w,h)=>{const q=g.createRadialGradient(128,128,4,128,128,125);q.addColorStop(0,'rgba(255,255,255,.95)');q.addColorStop(.55,'rgba(255,255,255,.6)');q.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=q;g.fillRect(0,0,w,h);});
const _m=(f,c)=>()=>{const g=new THREE.Group(),q=f(),m=new THREE.Mesh(q,TM(c));m.castShadow=true;g.add(m,new THREE.Mesh(q,inkDe({color:c})));return g;};
const roca=(a,b,c)=>()=>{const q=new THREE.DodecahedronGeometry(1,0);q.scale(a,b,c);return q;};
const O3MK={
 patata:()=>{const g=new THREE.Group(),m=new THREE.Mesh(G.patataG,G.patataM);m.castShadow=true;g.add(m,new THREE.Mesh(G.patataG,inkDe({color:0xb98a4c})));return g;},piedra:_m(roca(.09,.07,.08),0xb7a68c),
 hoja:_m(()=>new THREE.BoxGeometry(.21,.005,.29),0xfaf4ea),billete:_m(()=>new THREE.BoxGeometry(.26,.006,.13),0x8fc49a),chispa:_m(()=>new THREE.CylinderGeometry(.006,.012,.22,5),0xff9a4a),tuerca:_m(()=>new THREE.CylinderGeometry(.05,.05,.03,6),0xb8c2ca),
 terron:_m(roca(.075,.055,.065),0x54381f),terronC:_m(roca(.06,.045,.055),0x6b4a2c),
 polvo:()=>new THREE.Sprite(new THREE.SpriteMaterial({map:puffT,transparent:true,depthWrite:false,color:0xdcc49c})),humo:()=>new THREE.Sprite(new THREE.SpriteMaterial({map:puffT,transparent:true,depthWrite:false,color:0xd8d4d0})),
 brillo:()=>new THREE.Sprite(new THREE.SpriteMaterial({map:puffT,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,color:0xffc060})),
 plato:()=>{const g=new THREE.Group(),q=new THREE.CylinderGeometry(.17,.11,.035,22),m=new THREE.Mesh(q,TM(0xf4f1e6));m.castShadow=true;g.add(m,new THREE.Mesh(q,inkDe({color:0xb0a894})));return g;},
 taza:()=>{const g=new THREE.Group(),q=new THREE.CylinderGeometry(.075,.065,.14,18),m=new THREE.Mesh(q,TM(0xd8dfe4));m.castShadow=true;const a=new THREE.Mesh(new THREE.TorusGeometry(.045,.014,8,16),TM(0xd8dfe4));a.position.x=.085;const c=new THREE.Mesh(new THREE.CylinderGeometry(.066,.066,.004,16),TM(0x4a2c18));c.position.y=.07;const b=new THREE.Mesh(new THREE.TorusGeometry(.075,.010,8,20),TM(0x3a68a8));b.rotation.x=PI/2;b.position.y=.07;g.add(m,new THREE.Mesh(q,inkDe({color:0x8a949c})),a,c,b);return g;}};
G.puffT=puffT;const O3POOL={},_Y=new THREE.Vector3(0,1,0),_d3=new THREE.Vector3();
function obj3(list){for(const k in O3POOL)O3POOL[k].forEach(o=>o.visible=false);const n={};for(const e of (list||[])){const pool=O3POOL[e.k]||(O3POOL[e.k]=[]),i=n[e.k]=(n[e.k]||0);n[e.k]++;if(!pool[i]){const o=O3MK[e.k]();o.name='fx3_'+e.k;scene.add(o);pool[i]=o;}
 const o=pool[i];o.visible=true;o.position.set(...e.p);const q=e.s??1;if(o.isSprite){o.scale.set(q,q,1);o.material.opacity=e.o??.7;o.material.rotation=e.spin||0;if(e.c)o.material.color.set(e.c);continue;}o.scale.setScalar(q);if(e.d){_d3.set(...e.d).normalize();o.quaternion.setFromUnitVectors(_Y,_d3);}else o.rotation.set(...(e.r||[0,0,0]));}}
// ---------- SHOT ----------
function topNamed(k){const o=[];scene.traverse(q=>{if(q.name&&q.name.startsWith(k)&&!(q.parent&&q.parent.name&&q.parent.name.startsWith(k)))o.push(q);});return o;}
window.SHOT=s=>{const t=s.t||0;if(s.hora===undefined){if(s.alba!==undefined)s.hora=28.5+5.5*s.alba;else if(s.noche!==undefined)s.hora=10+12*s.noche;}hora(s.hora??12.5,s);{const zf=Math.min(1.25,Math.tan((s.fov||40)*PI/360)/Math.tan(16*PI/180));inkM.uniforms.k.value=(s.ink??.0024)*.5*zf;inkThin.uniforms.k.value=.0005*zf;inkFat.uniforms.k.value=(s.ink??.0024)*.5*zf*1.55;inkM.uniforms.luz.value=1-.45*NIGHT;}
 cam.position.set(...s.p);cam.up.set(...(s.up||[0,1,0]));cam.lookAt(...s.l);if(s.roll)cam.rotateZ(s.roll*PI/180);cam.fov=s.fov||40;cam.near=s.near||.2;cam.updateProjectionMatrix();cam.updateMatrixWorld();
 G.estado(s,{t,night:NIGHT,cam,luz:SD});if(G.dentro){const k=(s.calor??.6)*G.dentro;hemi.color.lerp(CALIDO,k);hemi.groundColor.lerp(CALIDO2,k);sun.color.lerp(CALIDO,k*.6);}obj3(s.obj3);const HID=[];if(s.hide)scene.traverse(o=>{if(o.visible&&s.hide.some(h=>o.name&&o.name.startsWith(h))){o.visible=false;HID.push(o);}});
 const P0=[];for(const k of ['rot','pos','sc'])for(const [n,v] of Object.entries(s[k]||{})){const o=G[n];if(!o){console.error('G.'+n+' no existe');continue;}P0.push([o,o.rotation.clone(),o.position.clone(),o.scale.clone()]);({rot:o.rotation,pos:o.position,sc:o.scale})[k].set(...v);}
 // lámparas: las 7 que más pesan cerca del objetivo de la cámara
 const T=new THREE.Vector3(...s.l),L=G.luces(s,{t,night:NIGHT}).filter(l=>l.i>.01).map(l=>{const d=T.distanceTo(new THREE.Vector3(...l.p));return Object.assign(l,{w:l.i*Math.max(0,1-d/((l.d||8)*4+20))});}).sort((a,b)=>b.w-a.w);POOL.forEach((q,i)=>{const l=L[i];if(!l||l.w<=0){q.intensity=0;return;}q.position.set(...l.p);q.color.set(l.c||'#ffb765');q.intensity=l.i;q.distance=l.d||8;});
 sky.position.copy(cam.position);moon.position.add(cam.position);CLOUDS.forEach(([c,p0])=>{c.position.copy(p0).add(cam.position);c.position.y=p0.y+cam.position.y*.6;c.position.x+=t*1.2+((s.hora??12.5)*6);});
 {const D=T.distanceTo(cam.position),q=s.somR||Math.max(13,Math.min(80,8+D*.95)),c=sun.shadow.camera;c.left=c.bottom=-q;c.right=c.top=q;c.updateProjectionMatrix();
  const u=V3(0,1,0).cross(SD).normalize(),v=SD.clone().cross(u),e=2*q/4096,a=T.dot(u),b=T.dot(v);T.addScaledVector(u,Math.round(a/e)*e-a).addScaledVector(v,Math.round(b/e)*e-b);sun.position.copy(T).addScaledVector(SD,170);sun.target.position.copy(T);sun.target.updateMatrixWorld();}
 ondea(t);cam.updateMatrixWorld();SILUETAS(s);let depth=null;
 // primero el dibujo y DESPUÉS la profundidad: al revés, el primer fotograma de cada navegador salía con la cuerda vieja en la profundidad y el personaje se pintaba encima (27-12)
 r.shadowMap.needsUpdate=true;r.render(scene,cam);vineta(s);const img=s.noimg?null:r.domElement.toDataURL('image/jpeg',.93);
 if(s.depth){const sp=[];scene.traverse(o=>{if(o.visible&&(o.isSprite||o===sky||o.userData.sinFondo||(o.isMesh&&o.name.endsWith('_t')))){o.visible=false;sp.push(o);}});r.setRenderTarget(DRT);const au=r.shadowMap.autoUpdate;r.shadowMap.autoUpdate=false;r.render(scene,cam);r.shadowMap.autoUpdate=au;r.setRenderTarget(null);DQ.material.uniforms.cn.value=cam.near;DQ.material.uniforms.cf.value=cam.far;r.render(DS,GC);depth=r.domElement.toDataURL('image/png');sp.forEach(o=>o.visible=true);}
 P0.reverse().forEach(([o,q,p,e])=>{o.rotation.copy(q);o.position.copy(p);o.scale.copy(e);});HID.forEach(o=>o.visible=true);
 const luz={n:NIGHT,cielo:hemi.color.getHexString(),sol:sun.color.getHexString(),focos:POOL.filter(l=>l.intensity>0).map(l=>({p:l.position.toArray(),c:'#'+l.color.getHexString(),i:l.intensity,d:l.distance}))};
 return {img,depth,sun:SD.toArray(),luz,cam:{m:cam.matrixWorldInverse.toArray(),pr:cam.projectionMatrix.toArray()}};};
const DRT=new THREE.WebGLRenderTarget(W,H,{depthTexture:new THREE.DepthTexture(W,H,THREE.UnsignedIntType)});
const GC=new THREE.OrthographicCamera(-1,1,1,-1,0,1);
const DS=new THREE.Scene();const DQ=new THREE.Mesh(new THREE.PlaneGeometry(2,2),new THREE.ShaderMaterial({depthTest:false,depthWrite:false,toneMapped:false,uniforms:{tD:{value:DRT.depthTexture},cn:{value:.05},cf:{value:1100}},
 vertexShader:'varying vec2 vU;void main(){vU=uv;gl_Position=vec4(position.xy,0.,1.);}',
 fragmentShader:`#include <packing>
uniform sampler2D tD;uniform float cn,cf;varying vec2 vU;
void main(){float z=texture2D(tD,vU).x;float d=z>=1.?400.:-perspectiveDepthToViewZ(z,cn,cf);float v=clamp(d/400.,0.,1.)*16777215.;
 float R=floor(v/65536.),G=floor((v-R*65536.)/256.),B=v-R*65536.-G*256.;gl_FragColor=vec4(R/255.,G/255.,B/255.,1.);}`}));DS.add(DQ);
// ---------- esquinas del plano más oscuras que el centro: se pinta encima del fondo, ANTES de los personajes (las caras no pierden blanco). estado.vin 0..1; sin poner nada, .74 en interiores, .66 de noche y .30 de día ----------
const VQ=new THREE.Mesh(new THREE.PlaneGeometry(2,2),new THREE.ShaderMaterial({depthTest:false,depthWrite:false,transparent:true,blending:THREE.CustomBlending,blendSrc:THREE.ZeroFactor,blendDst:THREE.SrcColorFactor,uniforms:{f:{value:.7},c:{value:new THREE.Vector3(.13,.11,.26)}},
 vertexShader:'varying vec2 vU;void main(){vU=uv;gl_Position=vec4(position.xy,0.,1.);}',
 fragmentShader:'uniform float f;uniform vec3 c;varying vec2 vU;void main(){vec2 q=(vU-vec2(.5,.52))*vec2(1.02,1.0);float d=length(q*vec2(1.,1.12));float a=smoothstep(.30,.80,d);a=max(a,.62*smoothstep(.76,1.05,vU.y));a=max(a,.62*smoothstep(.22,-.03,vU.y));gl_FragColor=vec4(mix(vec3(1.),c,clamp(a*f,0.,1.)),1.);}'}));
const VS=new THREE.Scene();VS.add(VQ);function vineta(s){const h=((s.hora??12)%24+24)%24,dia=ss(5.5,8,h)*(1-ss(18,20.5,h)),v=s.vin??(.56-.36*dia*(1-(G.dentro||0))+.08*(G.dentro||0));if(v<=0)return;VQ.material.uniforms.f.value=v;VQ.material.uniforms.c.value.set(...(G.dentro?[.20,.13,.15]:[.13,.11,.26]));const a=r.autoClear;r.autoClear=false;r.render(VS,GC);r.autoClear=a;}
// 27-12-2026 · la sombra del mundo TAMBIÉN cae encima de los personajes: un plano blanco mirando a la cámara en los pies de cada uno, pintado solo con el sol y su mapa de sombras (el mismo de la foto). Blanco = sol, negro = sombra. Lo pega DRAW2.
const SP=new THREE.Mesh(new THREE.PlaneGeometry(14,14),new THREE.MeshLambertMaterial({color:0xffffff,fog:false}));SP.receiveShadow=true;SP.layers.set(1);SP.frustumCulled=false;scene.add(SP);
// 27-12-2026 · los personajes dan sombra DE VERDAD: su silueta (la pinta comp109.html, SILU) va en un cartel invisible dentro del 3D que tapa el sol; la sombra cae sola en el suelo, la acera, el furgón y el mostrador.
const MINI=new THREE.WebGLRenderTarget(4,4);const SILP=[];let SILN=0,SOMOK=true;
window.SILTEX=async l=>{SILN=l.length;for(let i=0;i<l.length;i++){const im=new Image();im.src=l[i];await im.decode();let q=SILP[i];if(!q){const c=document.createElement('canvas');c.width=c.height=400;const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.generateMipmaps=false;t.minFilter=THREE.LinearFilter;const g=new THREE.PlaneGeometry(4,4);g.translate(0,1.2,0);
  q=SILP[i]=new THREE.Mesh(g,new THREE.MeshBasicMaterial({map:t,alphaTest:.45,side:THREE.DoubleSide,colorWrite:false,depthWrite:false,transparent:true}));q.castShadow=true;q.name='siluP';q.frustumCulled=false;q.renderOrder=99;scene.add(q);}
  const g=q.material.map.image.getContext('2d');g.clearRect(0,0,400,400);g.drawImage(im,0,0,400,400);q.material.map.needsUpdate=true;}};
function SILUETAS(s){SOMOK=false;SILP.forEach(q=>q.visible=false);const L=(s.sil||[]).slice(0,SILN),cb=new THREE.Vector3(0,0,1).applyQuaternion(cam.quaternion),A=Math.atan2(cb.x,cb.z),S=Math.atan2(SD.x,SD.z);let th=S-A;while(th>PI)th-=2*PI;while(th<=-PI)th+=2*PI;if(th>PI/2)th-=PI;if(th<-PI/2)th+=PI;th=Math.max(-PI/4,Math.min(PI/4,th));
 L.forEach((c,i)=>{if(!c)return;const q=SILP[i],f=c.length===3?c:[c.x,G.suelo(c.x,c.z)+c.dy,c.z];q.position.set(f[0],f[1]+.01,f[2]);q.rotation.set(0,A+th,0);q.visible=true;});}
window.SOMC=ft=>{if(!SOMOK){SOMOK=true;SILP.forEach(q=>q.visible=false);const a=r.shadowMap.autoUpdate;r.shadowMap.autoUpdate=false;r.shadowMap.needsUpdate=true;cam.layers.set(0);r.setRenderTarget(MINI);r.render(scene,cam);r.setRenderTarget(null);r.shadowMap.autoUpdate=a;}SP.position.set(ft[0],ft[1]+1,ft[2]);SP.quaternion.copy(cam.quaternion);const l=SD.clone().applyQuaternion(cam.quaternion.clone().invert()),n=SP.geometry.attributes.normal;for(let i=0;i<4;i++)n.setXYZ(i,l.x,l.y,l.z);n.needsUpdate=true;SP.updateMatrixWorld();const c0=sun.color.clone(),i0=sun.intensity,au=r.shadowMap.autoUpdate;sun.color.set(0xffffff);sun.intensity=Math.PI;sun.layers.enable(1);cam.layers.set(1);r.shadowMap.autoUpdate=false;r.render(scene,cam);r.shadowMap.autoUpdate=au;cam.layers.set(0);sun.color.copy(c0);sun.intensity=i0;return r.domElement.toDataURL('image/jpeg',.85);};
window.HGT=(x,z)=>G.suelo(x,z);   // altura del suelo donde se pisa (terreno, casa, celda…)
window.INFO91={tri:r.info.render.triangles,calls:r.info.render.calls};window.DONE=true;
