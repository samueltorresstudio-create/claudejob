# Genera scene90.js a partir de scene89.js (mismo motor: cielo, tinta, profundidad): cambia la selva por campo90.js + tanque90.js y añade los objetos del 90.
import re,os
D=os.path.dirname(os.path.abspath(__file__)); s=open(D+'/../../89_pato/three/scene89.js').read()
def sub(a,b,n=1):
    global s
    assert a in s,a[:80]; s=s.replace(a,b,n)
sub("import {build,INFO89,gy,EZ,JX} from './selva89.js';","import {build,gy,HZ,HY,VX,KX} from './campo90.js';\nimport {tanques} from './tanque90.js';")
sub("[[INFO89.hoguera[0],.75,INFO89.hoguera[2],.07]]","[[-4.6,.75,2.7,.07]]"); sub("window.FLAG_POS=[5.6,0,-.9];window.FLAG_ROT=-.35;","window.FLAG_POS=[-6.9,0,-1.9];window.FLAG_ROT=-.12;")
sub("const MOODS={","""const MOODS={
 tarde90:{top:'#5f97cf',mid:'#a9cbe0',hor:'#f7dfae',sun:[-.62,.46,.52],sunCol:'#ffe3a0',sunI:2.5,sunL:'#ffe0ae',hemi:['#e6e8ea','#8a7450',1.15],fog:['#efdcb4',60,260],glow:.4,ss:0,cl:['#fff0d8',1],stars:0,smoke:0},
 noche90:{top:'#101c40',mid:'#22376c',hor:'#4a639a',sun:[-.55,.62,.42],sunCol:'#c8d8ff',sunI:.95,sunL:'#a9beff',hemi:['#6a82c4','#2a2a34',.85],fog:['#34467a',40,230],glow:.12,ss:0,cl:['#7486bc',.75],stars:1,smoke:0},
 alba90:{top:'#86b3d4',mid:'#c0dae5',hor:'#dbe8e8',sun:[.5,.42,-.62],sunCol:'#fff0cc',sunI:2.3,sunL:'#ffeccc',hemi:['#eef0ea','#97895f',1.3],fog:['#f3ecd9',45,240],glow:.12,ss:0,cl:['#fffaf0',.0],stars:0,smoke:0},
 dia90:{top:'#6aa5d8',mid:'#aed2e6',hor:'#f3ecd4',sun:[-.5,.6,.45],sunCol:'#fff2cc',sunI:2.4,sunL:'#fff0d2',hemi:['#e6eef4','#8f8058',1.25],fog:['#ece6cf',60,260],glow:.25,ss:0,cl:['#ffffff',1],stars:0,smoke:0},
 valle90:{top:'#5f9fcf',mid:'#b4d2da',hor:'#f2dfae',sun:[-.45,.5,.6],sunCol:'#ffeab4',sunI:2.45,sunL:'#ffe9c0',hemi:['#e8eaea','#8f7c50',1.2],fog:['#ecdcb0',50,240],glow:.35,ss:0,cl:['#fff4e0',0],stars:0,smoke:0},
 cocina90:{top:'#efe7d6',mid:'#efe7d6',hor:'#efe7d6',sun:[-.45,.7,.75],sunCol:'#fff6e0',sunI:1.9,sunL:'#fff2d8',hemi:['#fff6e6','#c0a880',1.45],fog:['#f4ecdc',60,240],glow:0,ss:0,cl:['#ffffff',0],stars:0,smoke:0},""")
# la noche también vale para noche90 (luna, farol)
s=s.replace("(A===MOODS.noche?1-k:0)+(B===MOODS.noche?k:0)","((A===MOODS.noche||A===MOODS.noche90)?1-k:0)+((B===MOODS.noche||B===MOODS.noche90)?k:0)")
sub("candle.position.set(-.9,.95,2.0);","candle.position.set(6.4,1.9,2.2);candle.distance=11;candle.castShadow=false;")
sub("const LANT=[[-2.4,2.35],[4.4,2.35],[-9.6,.86],[-14.5,-.86]].map(([x,z])=>{const l=new THREE.PointLight(0xffb060,0,6,1.4);l.position.set(x,1.6,z*.85);","const LANT=[[-4.6,2.7,.7],[-14,-3,1.2]].map(([x,z,y])=>{const l=new THREE.PointLight(0xffb060,0,8,1.3);l.position.set(x,y,z);")
sub("candle.intensity=6*(window.__night||0)*","candle.intensity=(s.farol??1)*15*(window.__night||0)*")
sub("moon.position.copy(sd).multiplyScalar(600)","moon.position.set(150,330,-560)")
sub("step(.996,h(q))*stars*","step(.996,h(q))*stars*stars*stars*")
# construir
sub("const SELVA=build(scene,{GRAD,inkM,inkThin,tex,blot});window.INFO89=INFO89;","const SELVA=build(scene,{GRAD,inkM,inkMid,inkThin,tex,blot});const TQ=await tanques(scene,{GRAD,inkM,inkMid,inkThin,tex});window.TQ=TQ;")
objs=r"""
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
"""
sub("const O3POOL={};",objs+"const O3POOL={};")
s=s.replace("abanico3|perdigones3|ondaP3","abanico3|perdigones3|ondaP3|bote3N")
# puntos enganchados a un tanque: {tq:'F', en:'canon'|'torre'|'casco', p:[x,y,z]}
sub("window.SHOT=s=>{","window.PT=q=>{if(!q)return q;if(Array.isArray(q))return q.length===2?[q[0],gy(q[0],q[1]),q[1]]:q;const f=q.en==='canon'?TQ.punto:q.en==='casco'?TQ.enCasco:TQ.enTorre;const r=f(q.tq,...q.p);if(q.m)for(let i=0;i<3;i++)r[i]+=q.m[i];return r;};\nwindow.SHOT=s=>{TQ.set((s.tanks||[]).map(e=>Object.assign({t:s.t},e)));s.p=PT(s.p);s.l=PT(s.l);(s.obj3||[]).forEach(e=>{e.p=PT(e.p);if(e.a){const q=PT(e.a);e.d=[q[0]-e.p[0],q[1]-e.p[1],q[2]-e.p[2]];}});")
s=s.replace("mood(s.mood||'selva')","mood(s.mood||'tarde90')")
s=s.replace("scene.traverse(o=>{if(o.name&&/^(ojo_)/.test(o.name))o.visible=!!(s.show&&s.show.some(h=>o.name.startsWith(h)));});","")
sub("sun.shadow.mapSize.set(4096,4096);Object.assign(sun.shadow.camera,{left:-22,right:22,top:22,bottom:-22,","sun.shadow.mapSize.set(3072,3072);Object.assign(sun.shadow.camera,{left:-17,right:17,top:17,bottom:-17,")
# puffs de la fogata, solo en el campamento (ya están lejos en las otras zonas)
open(D+'/scene90.js','w').write(s); print('scene90.js',len(s))
