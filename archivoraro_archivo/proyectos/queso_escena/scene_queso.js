// scene_queso.js — el grumete rueda sobre una rueda de queso balanceándose y hace un mortal hacia atrás junto al capitán.
// Tiempo real (el vídeo de referencia está a ×2). window.RENDER(frame) dibuja el fotograma con desenfoque de movimiento.
import {THREE,setup,lights,M,mesh,box,planks,clouds,canvasTex} from './common.js';
import {sea,island} from './sea.js';
import {gull,barrel,crate} from './extras.js';
import {pj,pose} from './pjref.js';
import {hull} from './pj3d2.js';
const V=(x,y,z)=>new THREE.Vector3(x,y,z);
const FPS=30,DUR=6.6;const ease=t=>t<0?0:t>1?1:t*t*(3-2*t);const lerp=(a,b,t)=>a+(b-a)*t;const cl=(x,a,b)=>Math.max(a,Math.min(b,x));
const {r,scene}=setup('#3f9fe6','#cfeefc','#d6eefa',60,300);
const sun=lights(scene,[-14,26,22],0xfff0d8,2.5,0xd8ecff,0x8a6a48,1.15,22);
sea(scene,0x2a92bf,600,.3).position.y=-1.6;clouds(scene,[[-30,24,-80,5],[25,30,-95,6],[70,22,-90,4.5],[-75,30,-110,6],[5,40,-140,8]]);island(scene,-45,-110,1.6);island(scene,60,-130,1.2);
const W=new THREE.Group();scene.add(W);
// ---------- cubierta ----------
const deckT=planks('#c8925a','#7a4e26',16,1024,1024,true);deckT.repeat.set(5,3);
deckT.repeat.set(5,6);const deck=mesh(box(40,.4,24,.02),M(0xffffff,{map:deckT,roughness:.85}),-2,-.2,7.3,W);deck.receiveShadow=true;
// clavos/juntas extra de la cubierta: tiras más oscuras
for(let x=-20;x<18;x+=2.4)mesh(box(.04,.02,24,.0),M(0x6a4220),x+.3,.005,7.3,W);
const wood=planks('#8a5530','#4e2c14',10),woodV=planks('#7a4826','#43260f',8,512,512,true);woodV.repeat.set(4,1);
// borda trasera con balaustres y pasamanos
const RZ=-3.9;mesh(box(40,.25,.3),M(0x6e3f1e),-2,1.15,RZ,W);mesh(box(40,.35,.25),M(0x5a321a),-2,.18,RZ,W);
for(let x=-21;x<18;x+=.55){const b=mesh(new THREE.CylinderGeometry(.07,.09,.85,10),M(0x8a5530),x,.6,RZ,W);}
// cabina de la cocina (pared que cruza la cubierta) con puerta abierta
const KX=-9.3;
const cab=mesh(box(.5,3.6,9,.04),M(0xffffff,{map:woodV}),KX-.25,1.8,-.2,W);
const doorHole=mesh(box(.52,2.35,1.5,.0),M(0x1c0f08),KX-.24,1.17,0,W);
const frameM=M(0x5a3216);mesh(box(.6,.18,1.8),frameM,KX-.2,2.42,0,W);[-.82,.82].forEach(z=>mesh(box(.6,2.45,.16),frameM,KX-.2,1.2,z,W));
const leaf=new THREE.Group();leaf.position.set(KX+.02,0,.78);W.add(leaf);const lf=mesh(box(.08,2.3,1.48,.02),M(0xffffff,{map:wood}),.0,1.15,-.74,leaf);leaf.rotation.y=-1.9;
mesh(new THREE.SphereGeometry(.06,8,6),M(0xd8b040,{metalness:.6,roughness:.3}),.08,1.15,-1.3,leaf);
// luz cálida de la cocina
const kl=new THREE.PointLight(0xffb060,6,5,1.5);kl.position.set(KX-1,1.6,0);W.add(kl);
// ventanita, campana, farol colgante (se balancea)
const win=mesh(box(.55,.7,.7,.04),M(0xffd88a,{emissive:0xffb050,emissiveIntensity:.9}),KX+.02,2.25,-2.4,W);[-0,.0].forEach(()=>{});mesh(box(.6,.06,.75),frameM,KX+.05,2.25,-2.4,W);mesh(box(.6,.75,.06),frameM,KX+.05,2.25,-2.4,W);
const bell=new THREE.Group();bell.position.set(KX+.35,2.9,2.0);W.add(bell);mesh(new THREE.CylinderGeometry(.12,.26,.36,20,1,true),M(0xd8a83a,{metalness:.7,roughness:.3,side:THREE.DoubleSide}),0,-.2,0,bell);mesh(box(.5,.06,.06),frameM,-.2,0,0,bell);
const lamp=new THREE.Group();lamp.position.set(-4.5,3.4,-1.2);W.add(lamp);mesh(new THREE.CylinderGeometry(.008,.008,.6,4),M(0x222222),0,-.3,0,lamp);
const lb=mesh(new THREE.CylinderGeometry(.14,.18,.34,8),M(0xffe0a0,{emissive:0xffb040,emissiveIntensity:1.2}),0,-.75,0,lamp);mesh(new THREE.ConeGeometry(.2,.16,8),M(0x2a2a2a,{metalness:.5}),0,-.52,0,lamp);
// palo mayor con jarcias, verga y vela
const MX=-2.6,MZ=-2.9;mesh(new THREE.CylinderGeometry(.24,.32,22,20),M(0x8a5a30),MX,11,MZ,W);mesh(new THREE.CylinderGeometry(.42,.42,.5,20),M(0x5a3216),MX,.25,MZ,W);
for(let i=0;i<7;i++){const x=MX-3+i*.9;const rope=new THREE.Mesh(new THREE.CylinderGeometry(.018,.018,9.5,4),M(0x3a2a1a));rope.position.set((x+MX)/2,5.2,RZ-.1);rope.rotation.z=Math.atan2(MX-x,9.5)*.9;W.add(rope);}
mesh(new THREE.CylinderGeometry(.12,.12,9,10),M(0x7a4a26),MX,7.2,MZ+.2,W).rotation.z=Math.PI/2;
const sail=new THREE.Mesh(new THREE.PlaneGeometry(8.4,5,20,10),M(0xf4ead6,{side:THREE.DoubleSide,roughness:1}));sail.position.set(MX,9.8,MZ+.35);W.add(sail);const sailP=sail.geometry.attributes.position.array.slice();
const MX2=7.5;mesh(new THREE.CylinderGeometry(.22,.3,20,20),M(0x8a5a30),MX2,10,MZ,W);
// banderín en lo alto
const flag=new THREE.Mesh(new THREE.PlaneGeometry(1.6,.6,12,2),M(0xd8283a,{side:THREE.DoubleSide}));flag.position.set(MX+.8,20.5,MZ);W.add(flag);const flagP=flag.geometry.attributes.position.array.slice();
// atrezo: barriles, cajas, rollo de cuerda, cubo, cañón, red, saco
barrel(W,-8.2,0,-3.1,.95);barrel(W,-7.3,0,-3.25,.85);barrel(W,-7.8,1.0,-3.2,.8);crate(W,-6.2,0,-3.1,.95,.3);crate(W,-5.9,.95,-3.2,.6,.8);
crate(W,2.4,0,-3.1,.9,.2);barrel(W,9.0,0,-3.0,.9);crate(W,10.2,0,-3.2,.8,.5);
const coil=(x,z,s=1)=>{for(let i=0;i<4;i++)mesh(new THREE.TorusGeometry(.42-i*.05,.06,8,28),M(0xc8a46a),x,.06+i*.1,z,W).rotation.x=Math.PI/2;};coil(-3.6,-2.2);coil(6.0,-2.6,.8);
mesh(new THREE.CylinderGeometry(.22,.18,.4,14),M(0x7a5a3a),-0.8,.2,-3.2,W);
const cannon=new THREE.Group();cannon.position.set(5.0,0,-2.9);W.add(cannon);mesh(box(1.1,.4,.8,.05),M(0x6a3a1a),0,.35,0,cannon);[-.45,.45].forEach(x=>[-.38,.38].forEach(z=>{const w=mesh(new THREE.CylinderGeometry(.18,.18,.1,14),M(0x3a2410),x,.18,z,cannon);w.rotation.x=Math.PI/2;}));
const brl=mesh(new THREE.CylinderGeometry(.16,.24,1.7,18),M(0x2a2a30,{metalness:.6,roughness:.35}),0,.7,-.4,cannon);brl.rotation.x=Math.PI/2-.12;
// primer término (pasan por delante en el plano de seguimiento: paralaje)

// gaviotas
const gulls=[gull(scene,-6,9,-14,.9,.3),gull(scene,4,11,-20,.8,-.4),gull(scene,12,8,-12,.7,2.6)];
// ---------- rueda de queso ----------
const CR=.52,CW=.44;
const holes=canvasTex(512,512,(g,w,h)=>{g.fillStyle='#f6cf48';g.fillRect(0,0,w,h);const gr=g.createRadialGradient(w/2,h/2,w*.3,w/2,h/2,w*.5);gr.addColorStop(0,'rgba(0,0,0,0)');gr.addColorStop(1,'rgba(190,120,20,.45)');g.fillStyle=gr;g.fillRect(0,0,w,h);
  [[.3,.35,.07],[.62,.28,.05],[.7,.6,.08],[.42,.68,.06],[.5,.48,.035],[.24,.56,.04],[.8,.42,.035]].forEach(([x,y,rr])=>{g.fillStyle='#d79e24';g.beginPath();g.arc(x*w,y*h,rr*w,0,7);g.fill();g.fillStyle='#b97e12';g.beginPath();g.arc(x*w+rr*w*.2,y*h+rr*w*.2,rr*w*.7,0,7);g.fill();});});
const rind=canvasTex(512,64,(g,w,h)=>{g.fillStyle='#e6a92c';g.fillRect(0,0,w,h);g.fillStyle='rgba(150,90,10,.25)';for(let i=0;i<30;i++)g.fillRect(Math.random()*w,Math.random()*h,8,3);g.fillStyle='rgba(255,230,140,.5)';g.fillRect(0,h*.45,w,h*.1);});
const wheel=new THREE.Group();W.add(wheel);const spin=new THREE.Group();wheel.add(spin);
const cg=new THREE.CylinderGeometry(CR,CR,CW,56,1,false);cg.rotateX(Math.PI/2);
const cheese=new THREE.Mesh(cg,[M(0xffffff,{map:rind,roughness:.7}),M(0xffffff,{map:holes,roughness:.75}),M(0xffffff,{map:holes,roughness:.75})]);cheese.castShadow=true;spin.add(cheese);
const cho=new THREE.Mesh(new THREE.CylinderGeometry(CR+.035,CR+.035,CW+.07,56).rotateX(Math.PI/2),new THREE.MeshBasicMaterial({color:0x120e14,side:THREE.BackSide}));spin.add(cho);
// ---------- personajes ----------
// ---------- trayectoria de la rueda (integrada) ----------
const vel=t=>t<1.1?3.1:t<1.9?lerp(3.1,1.55,ease((t-1.1)/.8)):t<3.8?1.55:t<4.45?lerp(1.55,.85,ease((t-3.8)/.65)):t<4.6?.85:lerp(.85,0,ease((t-4.6)/1.3));
const X0=KX+.75,DT=1/240;const XS=[X0];for(let i=1;i<=DUR/DT+10;i++)XS.push(XS[i-1]+vel(i*DT)*DT);const xAt=t=>{const i=Math.max(0,t/DT);const a=Math.floor(i);return lerp(XS[a],XS[a+1]??XS[a],i-a);};
const TC=4.05,TJ=4.42,TL=5.18;// agacharse, despegar, aterrizar
const XJ=xAt(TJ),XL=XJ+1.05,CAPX=XJ+2.25;
// ---------- cara: línea de tiempo ----------
const FACE=[[0,'k_decidido'],[.55,'k_chulo'],[1.5,'k_contento'],[2.55,'k_sorpresa'],[2.85,'k_chulo'],[3.4,'k_contento'],[TC-.08,'k_esfuerzo'],[TJ+.05,'k_abiertos'],[TL-.02,'k_esfuerzo2'],[TL+.3,'k_contento'],[TL+.95,'k_chulo']];
const BLINK=[1.0,2.2,3.15,6.15];const faceAt=(L,t,bl)=>{let f=L[0][1];for(const [a,n] of L)if(t>=a)f=n;if(bl&&BLINK.some(b=>t>b&&t<b+.1)&&!/contento|esfuerzo|abiertos|sorpresa/.test(f))return'k_paz';return f;};
const CFACE=[[0,'k_deadpan'],[TJ+.15,'k_sorpresa'],[TL+.55,'k_deadpan']];
const KFACE=[[0,'k_sorpresa'],[.7,'k_rabia2']];
// ---------- poses ----------
let prevVel=V(0,0,0),prevPos=V(0,0,0);
function poseBoy(t,dt){const n=(a,b)=>Math.sin(t*a+b);
  if(t<TJ){// sobre el queso
    const x=xAt(t),v=vel(t);const wob=.15*n(2.3,0)+.07*n(3.9,1)+.04*n(6.1,2);const big=t>2.45&&t<2.95?Math.sin((t-2.45)/.5*Math.PI)*.22:0;const lean=wob+big;
    const crouch=t>TC?ease((t-TC)/(TJ-TC-.04)):0;const ph=x/0.5*Math.PI;
    const feet=[0,1].map(i=>{const s=i?1:-1;const dx=s*.13+.09*Math.sin(ph+i*Math.PI)*(1-crouch)+s*.03*crouch;const lift=Math.max(0,Math.cos(ph+i*Math.PI))*.07*(1-crouch);return [x+dx,CR+Math.sqrt(Math.max(0,CR*CR-dx*dx))+lift,0];});
    const legL=boy.legL;const hipY=2*CR+legL*(.9-.42*crouch)+.02*n(9,0);
    const armA=1-crouch;const up=.42*Math.sin(lean*5);
    return {pos:[x-lean*.25,0,0],rotY:.18*n(1.3,0)+(t<1.3?.45*(1-ease(t/1.3)):0),hipY,lean:lean,pitch:.25*crouch,squash:.18*crouch-.02*n(9,0),
      headTilt:-lean*.7+.05*n(1.7,1),headTurn:.12*n(1.1,2)+(t<1.3?-.3:0),headNod:-.1*crouch,feet,
      handsT:[[lerp(-1.0,-.45,crouch),lerp(.7+up,-.15,crouch),lerp(.05,-.35,crouch)],[lerp(1.0,.45,crouch),lerp(.7-up,-.15,crouch),lerp(.05,-.35,crouch)]]};}
  if(t<TL){// en el aire: parábola + vuelta completa hacia atrás, encogido
    const u=(t-TJ)/(TL-TJ);const comH=.95;const y0=2*CR+boy.legL*.75+comH*.5,y1=boy.legL*.8+comH*.5;const peak=Math.max(y0,y1)+1.5;
    const y=(1-u)*(1-u)*y0+2*u*(1-u)*(2*peak-(y0+y1)/2)+u*u*y1;const x=lerp(XJ,XL,u);
    const rot=-Math.PI*2*ease(cl((u-.05)/.88,0,1));const tuck=Math.sin(cl(u,0,1)*Math.PI);
    const c=V(0,comH*.5,0);const off=V(0,comH*.5*Math.cos(rot),comH*.5*Math.sin(rot));
    return {pos:[x,0,0],rotY:0,hipY:y-off.y,hipZ:-off.z,flip:rot,squash:-.12*(1-tuck)+.05*tuck,headNod:-.25*tuck,
      feetT:[[-.12,lerp(-.75,-.25,tuck),lerp(0,.42,tuck)],[.12,lerp(-.75,-.25,tuck),lerp(0,.42,tuck)]],
      handsT:[[lerp(-.55,-.2,tuck),lerp(1.4,.05,tuck),lerp(0,.5,tuck)],[lerp(.55,.2,tuck),lerp(1.4,.05,tuck),lerp(0,.5,tuck)]]};}
  // aterrizaje: aplastado, rebote y «ta-da»
  const u=t-TL;const sq=u<.12?u/.12*.3:u<.5?.3*Math.exp(-(u-.12)*7)*Math.cos((u-.12)*18):0;const bend=u<.45?Math.max(0,.45-u)/.45:0;
  const arms=ease((u-.12)/.3);const breathe=.015*Math.sin(t*5);
  return {pos:[XL,0,0],rotY:-.25*ease(u/.6)+.05*Math.sin(t*1.3),hipY:boy.legL*(.98-.35*bend)+breathe,squash:sq,lean:.06*Math.sin(t*2.2),
    headTilt:.12*ease((u-.4)/.4)+.04*Math.sin(t*2.1),headTurn:u>.9?.35*ease((u-.9)/.4):0,headNod:-.08*bend,
    feetL:[[-.17,0,0],[.17,0,0]],handsT:[[lerp(-.6,-.75,arms),lerp(.3,1.35,arms),.15],[lerp(.6,.75,arms),lerp(.3,1.35,arms),.15]]};}
function poseCap(t){const bx=t<TL?xAt(Math.min(t,TJ)):XL;const look=Math.atan2(bx-CAPX,3)*.8;const up=t>TJ&&t<TL?-.35*Math.sin((t-TJ)/(TL-TJ)*Math.PI):0;
  const surp=t>TJ+.15&&t<TL+.55?1:0;
  return {pos:[CAPX,0,-.7],rotY:-.45+.04*Math.sin(t*.9),hipY:cap.legL*.97+.012*Math.sin(t*3.1),squash:-.02*Math.sin(t*3.1)+.06*surp*Math.max(0,Math.sin((t-TJ)*9))*Math.exp(-(t-TJ-.15)*3),
    headTurn:cl(look,-.6,.3)+.4,headNod:up,headTilt:.05*Math.sin(t*1.1),pitch:-.08*surp,
    feetL:[[-.2,0,0],[.2,0,0]],handsT:surp?[[-.55,.55,.35],[.55,.55,.35]]:[[-.17,.35,-.42],[.17,.35,-.42]]};}
function poseCook(t){const shake=Math.sin(t*16)*.12*(t>.7?1:0);
  return {pos:[KX+.75,0,-1.35],rotY:.85,hipY:cook.legL*.97+.01*Math.sin(t*4),lean:.05*Math.sin(t*3),headTurn:-.3+ .15*Math.sin(t*1.5),headTilt:.1,
    feetL:[[-.2,0,0],[.2,0,0]],handsT:[[-.5,.4,.3],[.55,1.35+shake,.25]]};}
// rueda de queso: rueda, frena, se tambalea y cae de lado
function wheelAt(t){const x=xAt(t);let tilt=0,y=CR,ry=0;
  if(t>TL+.15){const u=t-TL-.15;tilt=Math.min(Math.PI/2,.06*Math.sin(u*9)*u+Math.pow(Math.max(0,u-.35),2)*2.6);if(tilt>=Math.PI/2-.001)tilt=Math.PI/2+.04*Math.exp(-(u-.9)*8)*Math.sin(u*30);}
  wheel.position.set(x,0,0);wheel.rotation.set(0,ry,0);spin.rotation.set(0,0,0);
  // inclinación alrededor del eje de marcha (x): el queso cae hacia la cámara
  const piv=new THREE.Group();
  wheel.rotation.x=tilt;spin.position.set(0,CR*Math.cos(tilt)+ (CW/2)*Math.sin(Math.min(tilt,Math.PI/2)),0);
  spin.rotation.x=0;spin.rotation.z=-(x-X0)/CR;wheel.rotation.order='XYZ';}
// ---------- cámara ----------
const cam=new THREE.PerspectiveCamera(40,1080/1920,.05,600);
const CUTS=[1.35,3.7];
function camAt(t){const bx=t<TJ?xAt(t):t<TL?lerp(XJ,XL,(t-TJ)/(TL-TJ)):XL;
  let p,l,fov;
  if(t<CUTS[0]){const u=t/CUTS[0];p=V(KX+5.6+u*1.0,.6+.25*u,4.9-u*.3);l=V(bx-.2,2.0-.1*u,-.1);fov=46-4*u;}
  else if(t<CUTS[1]){const u=(t-CUTS[0])/(CUTS[1]-CUTS[0]);const a=lerp(-.28,.1,ease(u));const d=lerp(7.6,6.8,u);p=V(bx+Math.sin(a)*d-.2,2.05+.15*Math.sin(u*3),Math.cos(a)*d);l=V(bx+.15,2.15,0);fov=38;}
  else{const u=(t-CUTS[1])/(DUR-CUTS[1]);const air=t>TJ&&t<TL?Math.sin((t-TJ)/(TL-TJ)*Math.PI):0;const push=ease((t-TL-.1)/1.0);
    const mid=lerp(bx,CAPX,.3-.18*air)-.55*air;p=V(mid+lerp(1.8,1.2,u)-.4*push,lerp(1.5,1.65,u)+.5*air,lerp(9.0,8.3,u)-1.3*push);l=V(mid,1.75+.9*air,-.3);fov=42;}
  // cámara en mano + balanceo del barco
  p.x+=.03*Math.sin(t*2.1)+.015*Math.sin(t*5.3);p.y+=.025*Math.sin(t*1.7+1);cam.position.copy(p);cam.fov=fov;cam.updateProjectionMatrix();cam.lookAt(l);cam.rotateZ(.018*Math.sin(t*.8));}
// ---------- animación del mundo ----------
function world(t){lamp.rotation.z=.18*Math.sin(t*1.9);lamp.rotation.x=.08*Math.sin(t*1.3+1);bell.rotation.z=.12*Math.sin(t*2.3);
  const sp=sail.geometry.attributes.position;for(let i=0;i<sp.count;i++){const x=sailP[i*3],y=sailP[i*3+1];sp.setZ(i,(1-Math.abs(x)/4.2)*(.9+.12*Math.sin(t*2.5+x*.6+y*.4))*(1-Math.pow(y/2.5,2)*.3));}sp.needsUpdate=true;sail.geometry.computeVertexNormals();
  const fp=flag.geometry.attributes.position;for(let i=0;i<fp.count;i++){const x=flagP[i*3];fp.setZ(i,.18*Math.sin(t*7-x*3)*(x+.8));}fp.needsUpdate=true;
  gulls.forEach((g,i)=>{g.position.x+=0;g.position.set(-6+i*9+t*(1.2+i*.3)*(i==2?-1:1),9+i*1.2+.4*Math.sin(t*2+i),-14-i*3);g.children.forEach((c,j)=>{});g.rotation.z=.15*Math.sin(t*6+i);});
  leaf.rotation.y=-1.9+.08*Math.sin(t*1.1);kl.intensity=6+.6*Math.sin(t*13)*Math.sin(t*7);}
// ---------- render con desenfoque de movimiento ----------
const out=document.createElement('canvas');out.width=1080;out.height=1920;const og=out.getContext('2d');
let lastT=-1;
function step(t){lastT=t;world(t);wheelAt(t);camAt(t);r.render(scene,cam);}
window.RENDER=f=>{const t=f/FPS;step(t);cam.updateMatrixWorld();return {img:r.domElement.toDataURL('image/jpeg',.92),cam:{m:cam.matrixWorldInverse.toArray(),pr:cam.projectionMatrix.toArray()},wx:wheel.position.x,wt:wheel.rotation.x};};
window.NFRAMES=Math.round(DUR*FPS);window.INFO={XJ,XL,CAPX,TJ,TL,TC,KX,CR,CUTS};
const q=new URLSearchParams(location.search);if(q.get('t')){step(+q.get('t'));window.CAM={p:cam.position.toArray(),m:cam.matrixWorldInverse.toArray(),pr:cam.projectionMatrix.toArray()};}
window.DONE=true;
