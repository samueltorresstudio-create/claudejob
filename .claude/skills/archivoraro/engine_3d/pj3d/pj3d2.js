// pj3d2.js — los personajes APROBADOS del canal (boceto_cuerpos / boceto_5caras) con volumen 3D de verdad.
// El cuerpo es la MISMA silueta y la MISMA ropa del motor 2D (textura sacada de cuerpos.js) puesta de frente sobre un volumen redondeado;
// la cabeza es la misma (crema arriba, cielo abajo, borde suave) y la cara calcada va pegada a la esfera, así que al girar gira de verdad.
import {THREE} from './common.js';
export const INK=0x120e14;
const V=(x,y,z)=>new THREE.Vector3(x,y,z);
const inkMat=new THREE.MeshBasicMaterial({color:INK,side:THREE.BackSide});
// medidas del motor 2D (cuerpos.js): pierna y separación de piernas, en unidades de cabeza r=375
const CU={normal:{pierna:620,lx:75},gordo:{pierna:300,lx:135},flaco:{pierna:820,lx:48},bajito:{pierna:280,lx:72},pera:{pierna:500,lx:112},fuerte:{pierna:560,lx:92}};
let META=null;
async function meta(){if(!META)META=(await import('./tex/meta.js')).default;return META;}
const img=src=>new Promise((r,j)=>{const i=new Image();i.onload=()=>r(i);i.onerror=j;i.src=src;});
const col=h=>{const c=new THREE.Color(h);return V(c.r,c.g,c.b);};// valores sRGB tal cual (sin conversión): mismo color que el 2D
// contorno: copia de la malla inflada por la normal (grosor constante, como el trazo del 2D)
export function hull(m,th){const g=m.geometry.clone();if(!g.attributes.normal)g.computeVertexNormals();const p=g.attributes.position,n=g.attributes.normal;
  for(let i=0;i<p.count;i++)p.setXYZ(i,p.getX(i)+n.getX(i)*th,p.getY(i)+n.getY(i)*th,p.getZ(i)+n.getZ(i)*th);
  const o=new THREE.Mesh(g,inkMat);o.castShadow=false;m.add(o);return o;}
const VS=`varying vec2 vUv;varying vec3 vN;varying vec3 vO;varying vec3 vW;
void main(){vUv=uv;vO=normal;vN=normalize(normalMatrix*normal);vW=normalize(mat3(modelMatrix)*normal);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`;
// luz suave común: lambert flojo desde arriba-izquierda + un poco de borde oscuro (sombra 0.3 del 2D)
const LIGHT=`float lam(vec3 n){return max(dot(n,normalize(vec3(-.35,.6,.72))),0.);}`;
function bodyMat(tex,base){return new THREE.ShaderMaterial({uniforms:{map:{value:tex},base:{value:col(base)},dim:{value:1}},vertexShader:VS,
  fragmentShader:`uniform sampler2D map;uniform vec3 base;uniform float dim;varying vec2 vUv;varying vec3 vN;varying vec3 vO;${LIGHT}
  void main(){vec4 t=texture2D(map,vUv);float front=smoothstep(.2,.62,vO.z)*smoothstep(.15,.6,t.a);vec3 c=mix(base,t.rgb,front);
  c*= .82+.2*lam(vN)+.05*(1.-front);c*=dim;gl_FragColor=vec4(c,1.);}`});}
function headMat(){return new THREE.ShaderMaterial({uniforms:{dim:{value:1}},vertexShader:VS,fragmentShader:`uniform float dim;varying vec3 vN;varying vec3 vW;${LIGHT}
  void main(){float r=1.-max(vN.z,0.);vec3 c=mix(vec3(.992,.965,.91),vec3(.973,.933,.859),smoothstep(.0,.45,r));c=mix(c,vec3(.937,.878,.776),smoothstep(.45,.85,r));c=mix(c,vec3(.863,.784,.659),smoothstep(.82,1.,r)*.55);
  float t=(1.-vW.y)*.5;float a=smoothstep(.56,.8,t)*.6+smoothstep(.8,1.,t)*.2;vec3 sky=mix(vec3(.749,.902,.965),vec3(.624,.831,.933),smoothstep(.7,1.,t));c=mix(c,sky,a);
  c*=.93+.09*lam(vN);c*=dim;gl_FragColor=vec4(c,1.);}`});}
const plain=h=>new THREE.ShaderMaterial({uniforms:{c:{value:col(h)},dim:{value:1}},vertexShader:VS,fragmentShader:`uniform vec3 c;uniform float dim;varying vec3 vN;${LIGHT}void main(){gl_FragColor=vec4(c*(.8+.28*lam(vN))*dim,1.);}`});
// textura de cara (rasgos calcados, transparente). Encuadre exacto de la cabeza 2D: centro 590,775, r 375 → borde del lienzo = radio
const faceCache={};
export function faceTex(name){if(faceCache[name])return faceCache[name];
  const c=document.createElement('canvas');c.width=c.height=1024;const g=c.getContext('2d');g.translate(512,512);g.scale(512/375,512/375);g.translate(-590,-775);
  g.fillStyle='#120e14';g.fill(new Path2D(CARAS_CALCO[name]),'evenodd');const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return faceCache[name]=t;}
// volumen del cuerpo: para cada fila de la silueta 2D, una sección «caja redondeada» (superelipse) de su ancho; UV = proyección de frente
function bodyGeo(im,k,depth,exp=2.6){const c=document.createElement('canvas');c.width=c.height=256;const g=c.getContext('2d');g.drawImage(im,0,0,256,256);const A=g.getImageData(0,0,256,256).data;
  const rows=[];for(let y=0;y<256;y++){let a=-1,b=-1;for(let x=0;x<256;x++)if(A[(y*256+x)*4+3]>100){if(a<0)a=x;b=x;}if(a>=0)rows.push([y,a,b]);}
  const y0=rows[0][0],y1=rows[rows.length-1][0],N=56,S=48,pos=[],uv=[],idx=[];const px=k*4;// 1 px de 256 = 4 px de 1024
  const rowAt=y=>{let r=rows.find(q=>q[0]>=y)||rows[rows.length-1];return r;};
  const ring=[];
  for(let j=0;j<=N;j++){const yy=y0+(y1-y0)*j/N;const [ , a,b]=rowAt(Math.round(yy));const cx=(a+b+1)/2,w=(b-a+1)/2;
    const e=Math.min(1,Math.min(j,N-j)/(N*.09));const dz=w*depth*Math.sqrt(Math.max(.02,1-(1-e)*(1-e)));
    for(let i=0;i<S;i++){const t=i/S*Math.PI*2,ct=Math.cos(t),st=Math.sin(t);const sx=Math.sign(ct)*Math.pow(Math.abs(ct),2/exp),sz=Math.sign(st)*Math.pow(Math.abs(st),2/exp);
      const X=cx+w*sx,Y=yy;pos.push((X-128)*px,(y1-Y)*px,dz*sz*px);uv.push(X/256,1-Y/256);}}
  for(let j=0;j<N;j++)for(let i=0;i<S;i++){const a=j*S+i,b=j*S+(i+1)%S,c2=(j+1)*S+i,d=(j+1)*S+(i+1)%S;idx.push(a,b,c2,b,d,c2);}
  // tapas
  const top=pos.length/3;{const [ ,a,b]=rowAt(y0);pos.push(((a+b+1)/2-128)*px,(y1-y0+1.5)*px,0);uv.push((a+b+1)/512,1-y0/256);}for(let i=0;i<S;i++)idx.push(top,(i+1)%S,i);
  const bot=pos.length/3;{const [ ,a,b]=rowAt(y1);pos.push(((a+b+1)/2-128)*px,-1.5*px,0);uv.push((a+b+1)/512,1-y1/256);}for(let i=0;i<S;i++)idx.push(bot,N*S+i,N*S+(i+1)%S);
  const geo=new THREE.BufferGeometry();geo.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));geo.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));geo.setIndex(idx);geo.computeVertexNormals();
  const rowW=yy=>{const [ ,a,b]=rowAt(Math.round(yy));return [((a+b+1)/2-128)*px,(b-a+1)/2*px];};
  return {geo,h:(y1-y0)*px,rowW:(f)=>rowW(y0+(y1-y0)*f)};}
// IK de 2 huesos
export function ik(a,t,l1,l2,pole){const d=t.clone().sub(a);let L=Math.max(1e-4,Math.min(d.length(),l1+l2-1e-3));const dir=d.clone().normalize();
  const x=(l1*l1-l2*l2+L*L)/(2*L),h=Math.sqrt(Math.max(0,l1*l1-x*x));const pl=pole.clone().sub(dir.clone().multiplyScalar(pole.dot(dir))).normalize();
  return a.clone().add(dir.multiplyScalar(x)).add(pl.multiplyScalar(h));}
class Limb{constructor(par,r,mat,end){this.r=r;this.mesh=new THREE.Mesh(new THREE.BufferGeometry(),mat);this.mesh.castShadow=true;par.add(this.mesh);this.end=end;if(end)par.add(end);}
  set(a,k,b){const cv=new THREE.CatmullRomCurve3([a,a.clone().lerp(k,.5),k,k.clone().lerp(b,.5),b],false,'catmullrom',.25);this.mesh.geometry.dispose();this.mesh.geometry=new THREE.TubeGeometry(cv,20,this.r,8,false);if(this.end)this.end.position.copy(b);}}
// cinta con inercia (fajín, cintas del sombrero)
export class Ribbon{constructor(par,n,len,w,c){this.n=n;this.seg=len/n;this.w=w;this.p=[];this.v=[];for(let i=0;i<=n;i++){this.p.push(V(0,-i*this.seg,0));this.v.push(V(0,0,0));}
  this.mesh=new THREE.Mesh(new THREE.BufferGeometry(),plain(c));this.mesh.material.side=THREE.DoubleSide;this.mesh.castShadow=true;par.add(this.mesh);}
  step(anchor,dt,acc){this.p[0].copy(anchor);for(let i=1;i<=this.n;i++){const P=this.p[i],Vv=this.v[i];Vv.y-=9.8*dt*.5;Vv.add(acc.clone().multiplyScalar(dt));Vv.multiplyScalar(.9);P.add(Vv.clone().multiplyScalar(dt));
    const d=P.clone().sub(this.p[i-1]);d.setLength(this.seg);const np=this.p[i-1].clone().add(d);P.copy(np);}
    const pos=[],idx=[];for(let i=0;i<=this.n;i++){const P=this.p[i];const w=this.w*(1-i/this.n*.3);pos.push(P.x-w/2,P.y,P.z,P.x+w/2,P.y,P.z);if(i<this.n)idx.push(i*2,i*2+1,i*2+2,i*2+1,i*2+3,i*2+2);}
    const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setIndex(idx);g.computeVertexNormals();this.mesh.geometry.dispose();this.mesh.geometry=g;}}
// ===== personaje =====
// o: {tipo:'normal'|'gordo'|'flaco'|'bajito'|'pera'|'fuerte', ropa, pal (nombre de paleta en tex/meta.json), base (color de la espalda), R (radio de cabeza), hat:'gorra'|'tricornio'|'cocinero', hatC, face}
export async function personaje(scene,o){
  const R=o.R??.72,k=R/375,M=await meta(),key=`${o.tipo}:${o.ropa}:${o.pal}`,bb=M[key];const side=bb[4];
  const im=await img(`tex/body_${o.tipo}_${o.ropa}_${o.pal}.png`);const tex=new THREE.Texture(im);tex.needsUpdate=true;tex.colorSpace=THREE.NoColorSpace;tex.anisotropy=8;
  const B=bodyGeo(im,side/1024*k,o.depth??.78,o.exp??2.6);
  const root=new THREE.Group();scene.add(root);const hips=new THREE.Group();root.add(hips);const torso=new THREE.Group();hips.add(torso);
  const body=new THREE.Mesh(B.geo,bodyMat(tex,o.base));body.castShadow=true;torso.add(body);hull(body,R*.06);
  const cu=CU[o.tipo];const legL=cu.pierna*k,hipW=cu.lx*k;
  // la cabeza se apoya en el cuerpo igual que en el 2D: centro 291 u por encima del borde de arriba
  const neck=new THREE.Group();neck.position.set(0,B.h+291*k-R*.62,0);torso.add(neck);
  const hg=new THREE.Group();hg.position.set(0,R*.62,0);neck.add(hg);
  const head=new THREE.Mesh(new THREE.SphereGeometry(R,72,48),headMat());head.castShadow=true;hg.add(head);hull(head,R*.065);
  const dg=new THREE.SphereGeometry(R*1.003,72,48,Math.PI*.5-1.4,2.8,.2,2.74);const dp=dg.attributes.position,duv=dg.attributes.uv;
  for(let i=0;i<dp.count;i++)duv.setXY(i,.5+dp.getX(i)/(2*R),.5+dp.getY(i)/(2*R));
  const fm=new THREE.MeshBasicMaterial({map:faceTex(o.face||'k_chulo'),transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2,toneMapped:false});
  const face=new THREE.Mesh(dg,fm);face.renderOrder=2;hg.add(face);
  const mats=[body.material,head.material];
  // sombreros
  const hatM=h=>{const m=plain(h);mats.push(m);return m;};
  if(o.hat==='gorra'){const c=o.hatC??'#d62834';const cap=new THREE.Mesh(new THREE.SphereGeometry(R*1.0,56,28,0,Math.PI*2,0,Math.PI*.5),hatM(c));cap.position.set(0,R*.4,-R*.03);cap.scale.set(.96,.72,.98);cap.rotation.x=-.06;hg.add(cap);hull(cap,R*.04);
    const vg=new THREE.CylinderGeometry(R*.78,R*.8,R*.07,48,1,false,-1.0,2.0);const brim=new THREE.Mesh(vg,hatM(c));brim.position.set(0,R*.44,R*.3);brim.rotation.x=-.12;hg.add(brim);hull(brim,R*.03);
    const kn=new THREE.Mesh(new THREE.SphereGeometry(R*.08,16,10),hatM(c));kn.position.set(0,R*1.13,-R*.03);hg.add(kn);hull(kn,R*.03);
    const hm=hatM('#1a1214');[[-.93,.3,-.2,1.9],[.93,.3,-.2,-1.9],[-.7,.3,-.68,2.4],[.7,.3,-.68,-2.4],[0,.28,-.95,3.14]].forEach(([x,y,z,rz])=>{const s=new THREE.Mesh(new THREE.ConeGeometry(R*.18,R*.45,6),hm);s.position.set(x*R,y*R,z*R);s.rotation.z=rz;s.rotation.x=z<-.3?-.7:0;hg.add(s);});}
  if(o.hat==='tricornio'){const c='#1c1826';const t=new THREE.Group();t.position.set(0,R*.55,0);t.rotation.x=-.1;hg.add(t);
    const crown=new THREE.Mesh(new THREE.SphereGeometry(R*.8,48,24,0,Math.PI*2,0,Math.PI*.5),hatM(c));crown.scale.set(1,.9,1);t.add(crown);hull(crown,R*.04);
    const tri=(g,lift)=>{const p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i);const th=Math.atan2(x,z),r=Math.hypot(x,z);const f=1+.2*Math.cos(3*th);const e=Math.max(0,(r-R*.8)/(R*.55));p.setXYZ(i,x*f,y+e*e*lift*(1.25-f),z*f);}g.computeVertexNormals();return g;};
    const prof=[new THREE.Vector2(R*.75,-R*.02),new THREE.Vector2(R*1.0,0),new THREE.Vector2(R*1.2,R*.06),new THREE.Vector2(R*1.32,R*.3),new THREE.Vector2(R*1.3,R*.36),new THREE.Vector2(R*1.18,R*.1),new THREE.Vector2(R*.95,R*.05),new THREE.Vector2(R*.75,R*.05)];
    const brim=new THREE.Mesh(tri(new THREE.LatheGeometry(prof,96),R*1.2),hatM(c));brim.material.side=THREE.DoubleSide;t.add(brim);hull(brim,R*.03);
    const gp=[];for(let i=0;i<=192;i++){const th=i/192*Math.PI*2;const f=1+.2*Math.cos(3*th);const r=R*1.31*f;const e=(R*1.31-R*.8)/(R*.55);gp.push(V(Math.sin(th)*r,R*.33+e*e*R*1.2*(1.25-f),Math.cos(th)*r));}
    const gold=new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(gp,true),192,R*.035,6,true),hatM('#e0b848'));t.add(gold);}
  if(o.hat==='cocinero'){const c='#fbf8f2';const g=new THREE.Group();g.position.set(0,R*.75,0);hg.add(g);const band=new THREE.Mesh(new THREE.CylinderGeometry(R*.62,R*.58,R*.5,40),hatM(c));g.add(band);hull(band,R*.04);
    [[0,.55,0,.62],[-.38,.45,0,.45],[.38,.45,0,.45],[0,.45,-.35,.45],[0,.45,.35,.45]].forEach(([x,y,z,r])=>{const p=new THREE.Mesh(new THREE.SphereGeometry(R*r,28,18),hatM(c));p.position.set(x*R,y*R,z*R);g.add(p);hull(p,R*.04);});}
  if(o.bigote){const b=new THREE.Mesh(new THREE.SphereGeometry(R*.16,20,12),hatM(o.bigote));b.position.set(0,-R*.2,R*.95);b.scale.set(2.1,.55,.6);hg.add(b);hull(b,R*.03);}
  // brazos y piernas: trazo negro del 2D (legs #261717, 30 u) y manos blancas
  const limbM=plain('#261717');mats.push(limbM);
  const handM=headMat();mats.push(handM);
  const mkHand=()=>{const h=new THREE.Mesh(new THREE.SphereGeometry(R*.115,24,16),handM);h.castShadow=true;hull(h,R*.035);return h;};
  const mkShoe=()=>{const s=new THREE.Mesh(new THREE.SphereGeometry(R*.12,20,12),plain('#1e1416'));s.scale.set(1,.6,1.5);s.castShadow=true;return s;};
  const legs=[new Limb(root,15*k*1.1,limbM,mkShoe()),new Limb(root,15*k*1.1,limbM,mkShoe())];
  const arms=[new Limb(root,13*k,limbM,mkHand()),new Limb(root,13*k,limbM,mkHand())];
  const P={R,k,B,legL,hipW,root,hips,torso,body,neck,head:{mesh:head,group:hg,face,setFace(n){if(fm.map!==faceTex(n)){fm.map=faceTex(n);fm.needsUpdate=true;}}},legs,arms,mats,
    shoulder:(s)=>{const [cx,w]=B.rowW(.24);return V(cx+s*(w*.97),B.h*(1-.24),0);},hip:(s)=>V(s*hipW,B.h*0+30*k,0),
    setDim(d){mats.forEach(m=>m.uniforms&&(m.uniforms.dim.value=d));}};
  if(o.sash){const [cx,w]=B.rowW(.66);const s=new THREE.Mesh(new THREE.TorusGeometry(1,.1,12,64),plain(o.sash));s.rotation.x=Math.PI/2;s.scale.set(w*1.03,w*(o.depth??.78)*1.1,R*1.3);s.position.set(cx,B.h*(1-.66),0);torso.add(s);hull(s,R*.03);P.sashY=B.h*(1-.66);P.sashW=w;}
  return P;}
// pose (cada fotograma). p: {pos,rotY,hipY (altura de la base del cuerpo),hipX,lean (z, rad),pitch (x),flip,squash,headNod,headTurn,headTilt,
//   feet:[[x,y,z],[x,y,z]] mundo | feetLocal, hands mundo | handsLocal, face}
export function pose(P,p){const {root,hips,torso,neck,legs,arms}=P;
  root.position.set(...p.pos);root.rotation.set(0,p.rotY||0,0);
  hips.position.set(p.hipX||0,p.hipY,0);hips.rotation.set((p.pitch||0)+(p.flip||0),0,p.lean||0);
  const sq=p.squash||0;torso.scale.set(1+sq*.5,1-sq,1+sq*.5);
  neck.rotation.set(p.headNod||0,p.headTurn||0,p.headTilt||0);
  if(p.face)P.head.setFace(p.face);
  root.updateMatrixWorld(true);
  const inv=root.matrixWorld.clone().invert();const toL=v=>V(...v).applyMatrix4(inv);const tw=v=>v.clone().applyMatrix4(torso.matrixWorld).applyMatrix4(inv);
  const fq=new THREE.Quaternion();torso.getWorldQuaternion(fq);const rq=root.quaternion.clone().invert();
  const fwd=V(0,0,1).applyQuaternion(fq).applyQuaternion(rq),down=V(0,-1,0).applyQuaternion(fq).applyQuaternion(rq);
  [0,1].forEach(i=>{const s=i?1:-1;const a=tw(P.hip(s));const f=p.feetLocal?V(...p.feetLocal[i]):toL(p.feet[i]);
    const kn=ik(a,f,P.legL*.5,P.legL*.5,fwd);legs[i].set(a,kn,f);legs[i].end.position.y+=P.R*.03;legs[i].end.rotation.y=0;});
  [0,1].forEach(i=>{const s=i?1:-1;const a=tw(P.shoulder(s));const h=p.handsLocal?V(...p.handsLocal[i]):toL(p.hands[i]);
    const pole=down.clone().multiplyScalar(.6).add(V(s,0,0).applyQuaternion(fq).applyQuaternion(rq).multiplyScalar(.5)).add(fwd.clone().multiplyScalar(-.4));
    const L=P.R*1.3;const kk=ik(a,h,L*.5,L*.5,pole.normalize());arms[i].set(a,kk,h);});}
