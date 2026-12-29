// scene107.js — LOS BARROTES. Luz, cielo por hora del día (estado.hora 0–24), luna, contorno, bandera del canal, objetos sueltos (obj3) y SHOT/HGT. El mundo está en escenario107.js.
import * as THREE from 'three';
import {construir} from './escenario107.js';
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
const sun=new THREE.DirectionalLight(0xffffff,2.2);sun.castShadow=true;sun.shadow.mapSize.set(4096,4096);sun.shadow.bias=-.0011;sun.shadow.normalBias=.045;Object.assign(sun.shadow.camera,{near:1,far:260});scene.add(sun);scene.add(sun.target);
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
function cloudTex(){const K=[];for(let i=0;i<18;i++)K.push(rnd());return tex(1024,512,(g,w,h)=>{   // v10 · cúmulos con pisos, panza en sombra y bultos marcados (gasta los mismos números al azar que antes)
 const P=[];for(let i=0;i<9;i++)P.push([150+i*90+(K[i]-.5)*60,360-(60+K[i+9]*90)*(1-Math.abs(i-4)/5.2),70+K[i+9]*62*(1-Math.abs(i-4)/7)]);for(let i=0;i<4;i++)P.push([330+i*110+(K[i]-.5)*70,215-K[i+4]*90*(1-Math.abs(i-1.5)/2.4),58+K[i+5]*46]);
 const c=(x,y,r)=>{g.beginPath();g.arc(x,y,r,0,7);g.fill();};g.fillStyle='#fff';P.forEach(p=>c(...p));g.beginPath();g.ellipse(512,366,440,58,0,0,7);g.fill();
 g.globalCompositeOperation='source-atop';g.fillStyle='rgba(150,166,214,.50)';g.fillRect(0,0,w,h);P.sort((a,b)=>a[1]-b[1]).forEach(([x,y,r],i)=>{const q=g.createRadialGradient(x-r*.25,y-r*.35,r*.2,x,y,r*1.02);q.addColorStop(0,'rgba(255,255,255,1)');q.addColorStop(.80,'rgba(255,255,255,1)');q.addColorStop(1,'rgba(222,229,247,.94)');g.fillStyle=q;c(x,y,r);});
 const gr=g.createLinearGradient(0,250,0,424);gr.addColorStop(0,'rgba(120,136,196,0)');gr.addColorStop(1,'rgba(110,126,190,.62)');g.fillStyle=gr;g.fillRect(0,0,w,h);
 g.globalCompositeOperation='destination-out';const g2=g.createLinearGradient(0,372,0,428);g2.addColorStop(0,'rgba(0,0,0,0)');g2.addColorStop(1,'rgba(0,0,0,.85)');g.fillStyle=g2;g.fillRect(0,372,w,h);g.globalCompositeOperation='source-over';});}
const CT=[cloudTex(),cloudTex(),cloudTex()],CLOUDS=[];
for(let i=0;i<18;i++){const m=new THREE.SpriteMaterial({map:CT[i%3],transparent:true,depthWrite:false,fog:false});const s=new THREE.Sprite(m);const a=i/18*PI*2+(rnd()-.5)*.2,R=560+rnd()*160;
 s.position.set(Math.sin(a)*R,110+rnd()*210,-Math.cos(a)*R);const k=80+rnd()*80;s.scale.set(k*2.2,k,1);s.renderOrder=-8;scene.add(s);CLOUDS.push([s,s.position.clone()]);}
// ZEN · nubes en lo alto para el barrido cielo → cielo de los 59 s (estado.zen=1): cuelgan de la cámara, así que a los dos lados del corte se ven en el mismo sitio y nunca queda un plano de cielo vacío
const ZEN=[[-62,60,64,0],[70,-8,84,1],[-48,-84,72,2],[88,128,60,0],[-20,190,90,1],[36,-190,90,2]].map(([a,b,k,i])=>{const q=new THREE.Sprite(new THREE.SpriteMaterial({map:CT[i],transparent:true,depthWrite:false,fog:false})),d=new THREE.Vector3(.7,6.6,-.1).normalize(),r=d.clone().cross(new THREE.Vector3(0,1,0)).normalize(),u=r.clone().cross(d);q.userData.o=d.multiplyScalar(300).add(r.multiplyScalar(a)).add(u.multiplyScalar(b));q.scale.set(k*2.2,k,1);q.renderOrder=-8;q.visible=false;scene.add(q);return q;});
// luna con cráteres (sprite; su tamaño y su sitio se mandan con estado.luna=[x,y,z,tamaño])
const moonT=tex(1024,1024,(g,w,h)=>{const c=512,R=330;let q=g.createRadialGradient(c,c,R*.9,c,c,510);q.addColorStop(0,'rgba(214,232,255,.62)');q.addColorStop(.35,'rgba(150,190,255,.24)');q.addColorStop(1,'rgba(120,160,255,0)');g.fillStyle=q;g.fillRect(0,0,w,h);
 g.save();g.beginPath();g.arc(c,c,R,0,7);g.clip();q=g.createRadialGradient(c-90,c-110,40,c,c,R*1.05);q.addColorStop(0,'#fffdf0');q.addColorStop(.7,'#f3f0dc');q.addColorStop(1,'#cfd6e4');g.fillStyle=q;g.fillRect(0,0,w,h);
 for(const [x,y,a,b] of [[-120,-60,96,74],[60,-150,70,52],[90,60,120,90],[-60,150,84,60],[190,-60,52,40],[-210,90,44,38],[10,10,40,30],[150,200,46,34],[-20,-240,40,26]]){g.fillStyle='rgba(186,194,206,.50)';g.beginPath();g.ellipse(c+x,c+y,a,b,.3,0,7);g.fill();g.fillStyle='rgba(166,176,196,.42)';g.beginPath();g.ellipse(c+x+a*.12,c+y+b*.16,a*.66,b*.6,.3,0,7);g.fill();}g.restore();});
const moon=new THREE.Sprite(new THREE.SpriteMaterial({map:moonT,transparent:true,depthWrite:false,fog:false}));moon.renderOrder=-9;scene.add(moon);
// ---------- la hora del día: claves que se mezclan ----------
const nocheM={top:'#0a1466',mid:'#1a37d0',hor:'#4a86ff',sunL:'#a8ccff',sunI:2.9,hemi:['#4a66ff','#1c2f8a',1.75],fog:['#2a56d6',30,430],glow:0,stars:1,cl:['#5a78c4',.55],n:1};
const HORAS=[[0,nocheM],[4.7,nocheM],[5.7,{top:'#3f62d8',mid:'#ff9fc0',hor:'#ffb8a0',sunL:'#ffd0a0',sunI:1.7,hemi:['#c8c4ff','#7a6470',1.5],fog:['#c89aa0',30,400],glow:.55,stars:.15,cl:['#ffb8a4',.9],n:.35}],
 [6.8,{top:'#3f86f0',mid:'#8fd0ff',hor:'#ffe4dc',sunL:'#fff0e0',sunI:2.75,hemi:['#f0f0ff','#9a90a4',1.4],fog:['#f6e4e4',55,470],glow:.5,stars:0,cl:['#ffe8d0',1],n:0}],
 [10,{top:'#1f7cf0',mid:'#5cc0ff',hor:'#e4f4ff',sunL:'#fff8ec',sunI:2.8,hemi:['#eef6ff','#a49cac',1.4],fog:['#d8f0ff',80,560],glow:.22,stars:0,cl:['#ffffff',1],n:0}],
 [16,{top:'#2a86ee',mid:'#74c8ff',hor:'#f4eef8',sunL:'#fff4e4',sunI:2.8,hemi:['#f4f6ff','#a4949c',1.4],fog:['#e4ecfa',80,540],glow:.32,stars:0,cl:['#fff6e0',1],n:0}],
 [19,{top:'#42609c',mid:'#d89a90',hor:'#ff9c78',sunL:'#ffd0b0',sunI:2.6,hemi:['#ffe4dc','#96745c',1.4],fog:['#e0a49a',45,430],glow:.6,stars:0,cl:['#ffc8a0',1],n:.1}],
 [20.5,{top:'#142664',mid:'#3f4f9c',hor:'#d08a90',sunL:'#a8b4f0',sunI:1.5,hemi:['#7484d8','#2e2e58',1.4],fog:['#5a62a4',30,420],glow:.2,stars:.5,cl:['#9a86b8',.8],n:.75}],[21.8,nocheM],[24,nocheM]];
const DIR=[[0,[-.25,.62,-.62]],[4.7,[-.3,.62,-.60]],[5.7,[.62,.34,.50]],[6.8,[.62,.42,.55]],[10,[.40,.74,.55]],[16,[-.48,.56,.62]],[19,[-.72,.36,.50]],[20.5,[-.5,.5,.2]],[21.8,[-.25,.62,-.62]],[24,[-.25,.62,-.62]]];
const CALIDO=new THREE.Color('#fff0dc'),CALIDO2=new THREE.Color('#8a705c');let NIGHT=0;const SD=new THREE.Vector3();
function hora(h,s){h=((h%24)+24)%24;let i=0;while(i<HORAS.length-2&&h>HORAS[i+1][0])i++;const [a,A]=HORAS[i],[b,B]=HORAS[i+1],k=ss(a,b,h),C=(x,y)=>new THREE.Color(x).lerp(new THREE.Color(y),k),L=(x,y)=>x+(y-x)*k;
 skyU.top.value.copy(C(A.top,B.top));skyU.mid.value.copy(C(A.mid,B.mid));skyU.hor.value.copy(C(A.hor,B.hor));skyU.glow.value=L(A.glow,B.glow);skyU.stars.value=L(A.stars,B.stars);skyU.sunCol.value.copy(C(A.sunL,B.sunL));
 const u=(h-5.2)/14.6,an=u*PI;skyU.sunDir.value.set(...(s.sol||(s.calle>.005?[-.97,.13,-.06]:null)||[Math.cos(an)*.9,Math.sin(an)*.75-.02,-.62])).normalize();skyU.sunSize.value=(u>-.02&&u<1.02)?.075:0;
 sun.color.copy(C(A.sunL,B.sunL));sun.intensity=L(A.sunI,B.sunI)*(s.solI??1);hemi.color.copy(C(A.hemi[0],B.hemi[0]));hemi.groundColor.copy(C(A.hemi[1],B.hemi[1]));hemi.intensity=L(A.hemi[2],B.hemi[2])*(s.hemiI??1);scene.fog=new THREE.Fog(C(A.fog[0],B.fog[0]),L(A.fog[1],B.fog[1])*(s.niebla||1),L(A.fog[2],B.fog[2])*(s.niebla||1));
 CLOUDS.forEach(([q])=>{q.material.color.copy(C(A.cl[0],B.cl[0]));q.material.opacity=L(A.cl[1],B.cl[1]);});NIGHT=L(A.n,B.n);window.__night=NIGHT;for(const q of ZEN){q.visible=!!s.zen;if(s.zen){q.position.set(...s.p).add(q.userData.o);q.material.color.copy(C(A.cl[0],B.cl[0]));q.material.opacity=L(A.cl[1],B.cl[1]);}}
 // luna: sale por la izquierda a las 20 y se pone por la derecha a las 6; estado.luna la coloca a mano (dirección desde la cámara y tamaño)
 const hm=h<12?h+24:h,v=(hm-19.6)/10.8,vis=s.luna?1:(v>0&&v<1?1:0),lm=s.luna||[-.75+1.5*v,.12+.62*Math.sin(PI*Math.max(0,Math.min(1,v))),-1,1];moon.visible=vis>0&&NIGHT>.05;const LD=new THREE.Vector3(lm[0],lm[1],lm[2]).normalize();moon.position.copy(LD).multiplyScalar(760);moon.scale.setScalar(200*(lm[3]||1));moon.material.opacity=Math.min(1,NIGHT*1.4);skyU.lunaD.value.copy(LD);skyU.lunaG.value=moon.visible?.30*NIGHT:0;
 let j=0;while(j<DIR.length-2&&h>DIR[j+1][0])j++;const q=ss(DIR[j][0],DIR[j+1][0],h);SD.set(...DIR[j][1]).lerp(new THREE.Vector3(...DIR[j+1][1]),q);if(s.luna&&NIGHT>.5)SD.set(lm[0],Math.max(.55,lm[1]),lm[2]*.8);if(s.luzD)SD.set(...s.luzD);SD.normalize();}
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
const O3MK={gotaY:_m(()=>{const q=new THREE.SphereGeometry(.05,12,10);q.scale(1,1.35,1);return q;},0xffc800),gotaR:()=>G.gotaTinta(.21),gotaP:()=>{const q=G.gotaTinta(.21),r=q.children[0],m=c=>new THREE.MeshBasicMaterial({color:c,fog:false});r.children[0].material=m(0xffc800);r.children[2].material=r.children[3].material=m(0xfff6b8);return q;},
pegote:()=>{const g=new THREE.Group(),h=(c,e,y)=>{const m=new THREE.Mesh(new THREE.SphereGeometry(1,16,8,0,7,0,Math.PI/2),new THREE.MeshBasicMaterial({color:c}));m.scale.set(.10+e,y,.062+e);return m;};const w=new THREE.Mesh(new THREE.SphereGeometry(1,8,6),new THREE.MeshBasicMaterial({color:0xfffbe0}));w.scale.set(.030,.006,.012);w.position.set(-.025,.036,.018);g.add(h(0x8a5200,.013,.010),h(0xffc81a,0,.040),w);return g;},
gotaF:()=>{const g=new THREE.Group(),h=(r,c,b)=>{const m=new THREE.Mesh(new THREE.SphereGeometry(r,10,8),new THREE.MeshBasicMaterial({color:c,fog:false,side:b?THREE.BackSide:THREE.FrontSide}));m.scale.set(1,1.4,1);g.add(m);};h(.128,0x8a5200,1);h(.108,0xffc81a,0);return g;},
lustre:()=>{const g=new THREE.Group(),m=new THREE.Mesh(new THREE.CircleGeometry(1,18),new THREE.MeshBasicMaterial({color:0xfffbe0}));m.rotation.x=-Math.PI/2;m.scale.set(.17,.020,1);g.add(m);return g;},
reverso:()=>{let sm=7;const az=()=>{const v=Math.sin(++sm*12.9898)*43758.5453;return v-Math.floor(v);};const T=tex(420,580,(c,w,h)=>{c.fillStyle='#e2a9b1';c.fillRect(0,0,w,h);const g=c.createLinearGradient(0,0,w,h);g.addColorStop(0,'rgba(255,225,225,.35)');g.addColorStop(1,'rgba(120,40,70,.28)');c.fillStyle=g;c.fillRect(0,0,w,h);for(let i=0;i<2600;i++){c.fillStyle=i%2?'rgba(110,50,70,.10)':'rgba(255,240,240,.13)';c.fillRect(az()*w,az()*h,1+az()*5,1+az()*2);}
c.fillStyle='rgba(140,60,84,.30)';c.fillRect(w*.24,h*.10,w*.52,h*.075);for(let i=0;i<5;i++)c.fillRect(w*.14,h*(.26+i*.075),w*(i%2?.56:.72),h*.022);c.fillRect(w*.30,h*.72,w*.44,h*.10);c.strokeStyle='rgba(120,50,74,.35)';c.lineWidth=5;c.beginPath();c.moveTo(0,h*.5);c.quadraticCurveTo(w*.5,h*.49,w,h*.505);c.stroke();},1);T.wrapS=T.wrapT=THREE.ClampToEdgeWrapping;T.repeat.set(1,1);const g=new THREE.Group(),q=new THREE.PlaneGeometry(.21,.29);q.rotateX(-Math.PI/2);const m=new THREE.Mesh(new THREE.BoxGeometry(.21,.005,.29),new THREE.MeshBasicMaterial({color:0xd79aa4})),p=new THREE.Mesh(q,new THREE.MeshBasicMaterial({map:T,side:THREE.DoubleSide,polygonOffset:true,polygonOffsetFactor:-2}));p.position.y=.0045;const p2=p.clone();p2.position.y=-.0045;g.add(m,p,p2,new THREE.Mesh(m.geometry,inkDe({color:0xd79aa4})));return g;},hoja:_m(()=>new THREE.BoxGeometry(.21,.005,.29),0xfaf4ea),billete:_m(()=>new THREE.BoxGeometry(.26,.006,.13),0x8fc49a),chispa:_m(()=>new THREE.CylinderGeometry(.006,.012,.22,5),0xff9a4a),tuerca:_m(()=>new THREE.CylinderGeometry(.05,.05,.03,6),0xb8c2ca),
 terron:_m(roca(.075,.055,.065),0x54381f),terronC:_m(roca(.06,.045,.055),0x6b4a2c),
 tepe:()=>{const g=new THREE.Group(),q=roca(.17,.08,.15)(),m=new THREE.Mesh(q,TM(0x54381f));m.castShadow=true;g.add(m,new THREE.Mesh(q,inkDe({color:0x54381f})));for(let i=0;i<9;i++){const c=new THREE.ConeGeometry(.022,.17,4);c.translate(0,.085,0);const b=new THREE.Mesh(c,TM(i%2?0x6aa84a:0x86bc56));b.position.set(Math.cos(i*2.4)*.09,.05,Math.sin(i*2.4)*.08);b.rotation.set(Math.sin(i*2.4)*.5,0,-Math.cos(i*2.4)*.5);g.add(b);}return g;},
 polvo:()=>new THREE.Sprite(new THREE.SpriteMaterial({map:puffT,transparent:true,depthWrite:false,color:0xb89a78})),humo:()=>new THREE.Sprite(new THREE.SpriteMaterial({map:puffT,transparent:true,depthWrite:false,color:0xd8d4d0})),
 brillo:()=>new THREE.Sprite(new THREE.SpriteMaterial({map:puffT,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,color:0xffc060})),
 plato:()=>{const g=new THREE.Group(),q=new THREE.CylinderGeometry(.17,.11,.035,22),m=new THREE.Mesh(q,TM(0xf4f1e6));m.castShadow=true;g.add(m,new THREE.Mesh(q,inkDe({color:0xb0a894})));return g;},
 taza:()=>{const g=new THREE.Group(),q=new THREE.CylinderGeometry(.075,.065,.14,18),m=new THREE.Mesh(q,TM(0xd8dfe4));m.castShadow=true;const a=new THREE.Mesh(new THREE.TorusGeometry(.045,.014,8,16),TM(0xd8dfe4));a.position.x=.085;const c=new THREE.Mesh(new THREE.CylinderGeometry(.066,.066,.004,16),TM(0x4a2c18));c.position.y=.07;const b=new THREE.Mesh(new THREE.TorusGeometry(.075,.010,8,20),TM(0x3a68a8));b.rotation.x=PI/2;b.position.y=.07;g.add(m,new THREE.Mesh(q,inkDe({color:0x8a949c})),a,c,b);return g;}};
const O3POOL={},_Y=new THREE.Vector3(0,1,0),_d3=new THREE.Vector3();
function obj3(list){for(const k in O3POOL)O3POOL[k].forEach(o=>o.visible=false);const n={};for(const e of (list||[])){const pool=O3POOL[e.k]||(O3POOL[e.k]=[]),i=n[e.k]=(n[e.k]||0);n[e.k]++;if(!pool[i]){const o=O3MK[e.k]();o.name='fx3_'+e.k;scene.add(o);pool[i]=o;}
 const o=pool[i];o.visible=true;o.position.set(...e.p);const q=e.s??1;if(o.isSprite){o.scale.set(q,q,1);o.material.opacity=e.o??.7;o.material.rotation=e.spin||0;if(e.c)o.material.color.set(e.c);continue;}o.scale.setScalar(q);if(e.d){_d3.set(...e.d).normalize();o.quaternion.setFromUnitVectors(_Y,_d3);}else o.rotation.set(...(e.r||[0,0,0]));}}
// ---------- SHOT ----------
function topNamed(k){const o=[];scene.traverse(q=>{if(q.name&&q.name.startsWith(k)&&!(q.parent&&q.parent.name&&q.parent.name.startsWith(k)))o.push(q);});return o;}
window.SHOT=s=>{const t=s.t||0;if(s.hora===undefined){if(s.alba!==undefined)s.hora=28.5+5.5*s.alba;else if(s.noche!==undefined)s.hora=10+12*s.noche;}hora(s.hora??22,s);{const zf=Math.min(1.25,Math.tan((s.fov||40)*PI/360)/Math.tan(16*PI/180));inkM.uniforms.k.value=(s.ink??.0024)*.5*zf;inkThin.uniforms.k.value=.0005*zf;inkFat.uniforms.k.value=(s.ink??.0024)*.5*zf*1.55;inkM.uniforms.luz.value=1-.45*NIGHT;}
 cam.position.set(...s.p);cam.up.set(...(s.up||[0,1,0]));cam.lookAt(...s.l);if(s.roll)cam.rotateZ(s.roll*PI/180);cam.fov=s.fov||40;cam.near=.05;cam.updateProjectionMatrix();cam.updateMatrixWorld();
 G.estado(s,{t,night:NIGHT,cam,luz:SD});if(G.dentro){const k=(s.calor??.6)*G.dentro;hemi.color.lerp(CALIDO,k);hemi.groundColor.lerp(CALIDO2,k);sun.color.lerp(CALIDO,k*.6);}obj3(s.obj3);const HID=[];if(s.hide)scene.traverse(o=>{if(o.visible&&s.hide.some(h=>o.name&&o.name.startsWith(h))){o.visible=false;HID.push(o);}});
 const P0=[];for(const k of ['rot','pos','sc'])for(const [n,v] of Object.entries(s[k]||{})){const o=G[n];if(!o){console.error('G.'+n+' no existe');continue;}P0.push([o,o.rotation.clone(),o.position.clone(),o.scale.clone()]);({rot:o.rotation,pos:o.position,sc:o.scale})[k].set(...v);}
 // lámparas: las 7 que más pesan cerca del objetivo de la cámara
 const T=new THREE.Vector3(...s.l),L=G.luces(s,{t,night:NIGHT}).filter(l=>l.i>.01).map(l=>{const d=T.distanceTo(new THREE.Vector3(...l.p));return Object.assign(l,{w:l.i*Math.max(0,1-d/((l.d||8)*4+20))});}).sort((a,b)=>b.w-a.w);POOL.forEach((q,i)=>{const l=L[i];if(!l||l.w<=0){q.intensity=0;return;}q.position.set(...l.p);q.color.set(l.c||'#ffb765');q.intensity=l.i;q.distance=l.d||8;});
 sky.position.copy(cam.position);moon.position.add(cam.position);CLOUDS.forEach(([c,p0])=>{c.position.copy(p0).add(cam.position);c.position.y=p0.y+cam.position.y*.6;c.position.x+=t*1.2+((s.hora||0)*6);});
 {const q=s.somR||22,c=sun.shadow.camera;c.left=c.bottom=-q;c.right=c.top=q;c.updateProjectionMatrix();sun.position.copy(T).addScaledVector(SD,130);sun.target.position.copy(T);sun.target.updateMatrixWorld();}
 ondea(t);cam.updateMatrixWorld();SILUETAS(s);let depth=null;
 // primero el dibujo y DESPUÉS la profundidad: al revés, el primer fotograma de cada navegador salía con la cuerda vieja en la profundidad y el personaje se pintaba encima (27-12)
 r.shadowMap.needsUpdate=true;r.render(scene,cam);vineta(s);const img=s.noimg?null:r.domElement.toDataURL('image/jpeg',.93);
 if(s.depth){const sp=[];scene.traverse(o=>{if(o.visible&&(o.isSprite||o===sky||o.userData.sinFondo)){o.visible=false;sp.push(o);}});r.setRenderTarget(DRT);const au=r.shadowMap.autoUpdate;r.shadowMap.autoUpdate=false;r.render(scene,cam);r.shadowMap.autoUpdate=au;r.setRenderTarget(null);DQ.material.uniforms.cn.value=cam.near;DQ.material.uniforms.cf.value=cam.far;r.render(DS,GC);depth=r.domElement.toDataURL('image/png');sp.forEach(o=>o.visible=true);}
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
const VS=new THREE.Scene();VS.add(VQ);function vineta(s){const h=((s.hora??12)%24+24)%24,dia=ss(5.5,8,h)*(1-ss(18,20.5,h)),v=s.vin??(.66-.36*dia*(1-(G.dentro||0))+.08*(G.dentro||0));if(v<=0)return;VQ.material.uniforms.f.value=v;VQ.material.uniforms.c.value.set(...(G.dentro?[.20,.13,.15]:[.13,.11,.26]));const a=r.autoClear;r.autoClear=false;r.render(VS,GC);r.autoClear=a;}
// 27-12-2026 · la sombra del mundo TAMBIÉN cae encima de los personajes: un plano blanco mirando a la cámara en los pies de cada uno, pintado solo con el sol y su mapa de sombras (el mismo de la foto). Blanco = sol, negro = sombra. Lo pega DRAW2.
const SP=new THREE.Mesh(new THREE.PlaneGeometry(14,14),new THREE.MeshLambertMaterial({color:0xffffff,fog:false}));SP.receiveShadow=true;SP.layers.set(1);SP.frustumCulled=false;scene.add(SP);
// 27-12-2026 · los personajes dan sombra DE VERDAD: su silueta (la pinta comp107.html, SILU) va en un cartel invisible dentro del 3D que tapa el sol; la sombra cae sola en el suelo, la acera, el furgón y el mostrador.
const MINI=new THREE.WebGLRenderTarget(4,4);const SILP=[];let SILN=0,SOMOK=true;
window.SILTEX=async l=>{SILN=l.length;for(let i=0;i<l.length;i++){const im=new Image();im.src=l[i];await im.decode();let q=SILP[i];if(!q){const c=document.createElement('canvas');c.width=c.height=400;const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.generateMipmaps=false;t.minFilter=THREE.LinearFilter;const g=new THREE.PlaneGeometry(4,4);g.translate(0,1.2,0);
  q=SILP[i]=new THREE.Mesh(g,new THREE.MeshBasicMaterial({map:t,alphaTest:.45,side:THREE.DoubleSide,colorWrite:false,depthWrite:false,transparent:true}));q.castShadow=true;q.name='siluP';q.frustumCulled=false;q.renderOrder=99;scene.add(q);}
  const g=q.material.map.image.getContext('2d');g.clearRect(0,0,400,400);g.drawImage(im,0,0,400,400);q.material.map.needsUpdate=true;}};
function SILUETAS(s){SOMOK=false;SILP.forEach(q=>q.visible=false);const L=(s.sil||[]).slice(0,SILN),cb=new THREE.Vector3(0,0,1).applyQuaternion(cam.quaternion),A=Math.atan2(cb.x,cb.z),S=Math.atan2(SD.x,SD.z);let th=S-A;while(th>PI)th-=2*PI;while(th<=-PI)th+=2*PI;if(th>PI/2)th-=PI;if(th<-PI/2)th+=PI;th=Math.max(-PI/4,Math.min(PI/4,th));
 L.forEach((c,i)=>{if(!c)return;const q=SILP[i],f=c.length===3?c:[c.x,G.suelo(c.x,c.z)+c.dy,c.z];q.position.set(f[0],f[1]+.01,f[2]);q.rotation.set(0,A+th,0);q.visible=true;});}
window.SOMC=ft=>{if(!SOMOK){SOMOK=true;SILP.forEach(q=>q.visible=false);const a=r.shadowMap.autoUpdate;r.shadowMap.autoUpdate=false;r.shadowMap.needsUpdate=true;cam.layers.set(0);r.setRenderTarget(MINI);r.render(scene,cam);r.setRenderTarget(null);r.shadowMap.autoUpdate=a;}SP.position.set(ft[0],ft[1]+1,ft[2]);SP.quaternion.copy(cam.quaternion);const l=SD.clone().applyQuaternion(cam.quaternion.clone().invert()),n=SP.geometry.attributes.normal;for(let i=0;i<4;i++)n.setXYZ(i,l.x,l.y,l.z);n.needsUpdate=true;SP.updateMatrixWorld();const c0=sun.color.clone(),i0=sun.intensity,au=r.shadowMap.autoUpdate;sun.color.set(0xffffff);sun.intensity=Math.PI;sun.layers.enable(1);cam.layers.set(1);r.shadowMap.autoUpdate=false;r.render(scene,cam);r.shadowMap.autoUpdate=au;cam.layers.set(0);sun.color.copy(c0);sun.intensity=i0;return r.domElement.toDataURL('image/jpeg',.85);};
window.HGT=(x,z)=>G.suelo(x,z);   // altura del suelo donde se pisa (terreno, casa, celda…)
window.INFO91={tri:r.info.render.triangles,calls:r.info.render.calls};window.DONE=true;
