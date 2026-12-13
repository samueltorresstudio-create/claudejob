# Genera scene85.js a partir de scene83.js (83 = campo de minas + Sherman). Cambios del 85 «la mina que no explota»:
# tanque ENEMIGO gris sin rodillo de cadenas, que avanza hacia nuestra trinchera (dir -1), escotilla del jefe abierta,
# carteles «¡PELIGRO MINAS!», minas colocadas para la historia, explosión de una mina concreta (s.mb), sin el tanque quemado.
import sys,re
src=open(sys.argv[1]).read();n=0
def R(a,b,cnt=1):
    global src,n
    k=src.count(a)
    if k!=cnt: raise SystemExit(f'patch {n}: aparece {k} veces: {a[:70]}')
    src=src.replace(a,b);n+=1
# A · pintura gris (Panzergrau envejecido)
R("g.fillStyle='#55701f';g.fillRect(0,0,w,h);blot(g,w,h,90,['#4c641c','#62802a','#526c20','#6c8a30'],8,60,.3);",
  "g.fillStyle='#c4a46c';g.fillRect(0,0,w,h);blot(g,w,h,90,['#b8985e','#d0b27c','#ac8c58','#d8bc88'],8,60,.3);blot(g,w,h,14,['#8a7448','#7a6a44'],30,80,.22);")
R("specks(g,w,h,300,['#6e7448','#333a1c','#7a7c50'],1,3,.35);}),","specks(g,w,h,300,['#8a7450','#4a3c28','#e0cca0'],1,3,.35);}),")
R("estrella:STD({color:0xe4e0d0,roughness:.7})","estrella:null")
R("bidon:STD({map:T.paint,color:0xb8c0a0,roughness:.7,metalness:.2})","bidon:STD({map:T.paint,color:0xb0b0a8,roughness:.7,metalness:.2})")
# B · carteles en español
R("g.fillText('ACHTUNG',256,272);g.fillText('MINEN!',256,338);","g.font='bold 58px \"DejaVu Sans\", sans-serif';g.fillText('¡PELIGRO!',256,272);g.fillText('MINAS',256,338);")
R("u=u/.62*(facesX?sgnN:-sgnN)+.5;","u=u/.62*(facesX?-sgnN:-sgnN)+.5;")
# C · el tanque: sin rodillo ni cadenas; estrella oculta (material del casco); marcas: número blanco; sin tanque quemado
R("if(d){boxUV(m.geometry,n==='cartel'?1:(inTank?.9:.5));m.material=d;}","if(n==='estrella')m.material=MAT.oliva;if(d){boxUV(m.geometry,n==='cartel'?1:(inTank?.9:.5));m.material=d;}")
R("buildTracks();buildChains();","buildTracks();g.scene.traverse(o=>{if(/^(brazos|rotor)/.test(o.name))o.visible=false;});addHatch(g.scene);")
R("WRK.rotation.set(.04,.55,.12);scene.add(WRK);","WRK.rotation.set(.04,.55,.12);")
R("g.scene.traverse(o=>{if(/^(arboles|setos|troncos)/.test(o.name))o.visible=false;});","g.scene.traverse(o=>{if(/^(arboles|setos|troncos|restos_tanque)/.test(o.name))o.visible=false;});")
R("g.fillStyle='#b8241c';g.fillRect(4,4,w-8,h-8);","")
R("g.fillStyle='#b8241c';g.fillRect(28,28,w-56,h-56);}","}")
R("g.fillStyle='#f2efe4';g.font=`bold ${h*.55|0}px","g.fillStyle='#f2efe4';g.strokeStyle='#1a1a1a';g.lineWidth=6;g.font=`bold ${h*.7|0}px")
R("P(sq('52',false),.34,.34,1.55,1.48,s*1.318,ry);","P(sq('7',false),.34,.34,1.55,1.48,s*1.318,ry);")
R("P(ser,.85,.13,.55,1.72,s*1.318,ry);","")
R(" const phi=PARTS.rotor?PARTS.rotor.rotation.z:0;updChains(phi,spin,t);","")
# D · dirección: SC.dir = -1 → el tanque avanza hacia -x (hacia nuestra trinchera)
R("const xAt=t=>SC.x0+distAt(t);","const xAt=t=>SC.x0+(SC.dir||1)*distAt(t);")
R("TANK.rotation.set(roll,Math.sin(t*.7)*.004*(moving?1:0),pitch);","TANK.rotation.set(roll,(SC.dir===-1?Math.PI:0)+(SC.ry||0)+Math.sin(t*.7)*.004*(moving?1:0),pitch*(SC.dir||1)+(SC.tilt||0));TANK.position.y+=SC.dy||0;")
R("const x0=xAt(ts)-3.15,","const x0=xAt(ts)-3.15*(SC.dir||1),")
R("const x0=xAt(ts)-2.6,z0=s*1.1;","const x0=xAt(ts)-2.6*(SC.dir||1),z0=s*1.1;")
R("P(TX.puff,x0-a*(.4+SC.v*.0)-.3,","P(TX.puff,x0-(a*.4+.3)*(SC.dir||1),")
R("P(TX.puff,x0-a*.6,","P(TX.puff,x0-a*.6*(SC.dir||1),")
# E · minas de la historia (window.MINAS85 si está; si no, estas): pasillo z≈±1,25 por donde viene el tanque + campo
R("const MINES=[[-5.2,.6],[-3.5,-1.0],[-1.9,1.2],[4.6,-.4],[9.6,.9],[14.8,-1.2],[19.5,1.1],[23.0,-.4],[27.4,.9],[31.6,-1.3],[36.2,.3]].map(([x,z])=>({x,z,type:0}));",
  "const MINES=[[-7.4,3.4],[-5.9,2.7],[-4.6,3.8],[-3.0,2.8],[1.5,1.25],[4.0,-1.25],[6.5,1.25],[9.0,-1.25],[11.5,1.25],[14.0,-.2],[3.0,-3.6],[7.8,3.9]].map(([x,z])=>({x,z,type:0,off:true,vis:1}));")
R("{for(let i=0;i<40;i++){const x=-7+rnd()*45","{for(let i=0;i<0;i++){const x=-7+rnd()*45")
R("MINES.push({x:-8.3,z:-3.0,off:true,type:0,vis:1},{x:-7.75,z:-3.35,off:true,type:0,vis:1},{x:-8.15,z:-3.75,off:true,type:0,vis:1});","")
R("let exploded=!m.off&&SC.v>0&&t>=te&&te>=(SC.spinT??1e9);","const mb=(MB||[]).find(q=>q[0]===k);if(mb)te=mb[1];let exploded=(!m.off&&SC.v>0&&t>=te&&te>=(SC.spinT??1e9))||(!!mb&&t>=mb[1]);")
R("window.SHOT=s=>{const t=s.t||0;","window.SHOT=s=>{const t=s.t||0;MB=s.mb||null;HATCH&&(HATCH.visible=s.hatch!=null,HATCH.rotation.z=s.hatch??-2.5);")
R("const CHARS={};window.CHARS=CHARS;","""const CHARS={};window.CHARS=CHARS;let MB=null,HATCH=null;window.MINES85=MINES;
// tapa de la cúpula del jefe abierta (gira hacia atrás) para que asome el comandante
function addHatch(root){const g=new THREE.Group();g.position.set(-.55+.3,2.78,.38);const lid=new THREE.Mesh(new THREE.CylinderGeometry(.29,.29,.04,24),MAT.oliva2);lid.position.set(-.3,0,0);lid.castShadow=true;g.add(lid);
 const hd=new THREE.Mesh(new THREE.BoxGeometry(.05,.05,.18),MAT.negro);hd.position.set(-.3,.04,0);g.add(hd);root.add(g);HATCH=g;
 const hole=new THREE.Mesh(new THREE.CylinderGeometry(.24,.24,.02,24),MAT.negro);hole.position.set(-.55,2.765,.38);root.add(hole);
 window.TANK85=TANK;}""")
R("const sc=m.off?1.1:1.3;","const sc=m.vis?2.0:(m.off?1.1:1.3);")
R("tmpP.set(m.x,g0+(m.off&&!m.vis?.0:.025),m.z);","tmpP.set(m.x,g0+(m.off&&!m.vis?.0:.045),m.z);")
R("tmpP.set(m.x,g0,m.z);tmpM.compose(tmpP,tmpQ,isT?tmpS.set(sc,sc*(m.off?1.25:1),sc):Z);","tmpP.set(m.x,g0,m.z);tmpM.compose(tmpP,tmpQ,isT?(m.vis?tmpS.set(sc*.8,sc*.55,sc*.8):tmpS.set(sc,sc*(m.off?1.25:1),sc)):Z);")
R("const soilM=STD({map:soilT,color:0xe0c8a8,roughness:1});","const soilM=STD({map:soilT,color:0xb8a488,roughness:1});")
# F · posición de la cúpula en el mundo (para poner al comandante)
R("return {img:r.domElement.toDataURL('image/jpeg',.92),depth,","const hp=new THREE.Vector3(-.55,2.76,.38);TANK.updateMatrixWorld(true);hp.applyMatrix4(TANK.children[0]?TANK.matrixWorld:TANK.matrixWorld);\n return {hatchW:hp.toArray(),img:r.domElement.toDataURL('image/jpeg',.92),depth,")

# G · DESIERTO (13-12-2026, el usuario: «escenario nuevo, no reutilices»): el decorado sale de desierto85.js (sin el campo del 83)
R("import GCAMPO from './glb83_campo.js';","import {hgt85,buildDesert,CAMP} from './desierto85.js';")
R("function hgt(x,z){let y=2.6*ss(-14,-36,x)","function hgt(x,z){return hgt85(x,z);let y=2.6*ss(-14,-36,x)")
R("const hemi=new THREE.HemisphereLight(0x9cc4f5,0x8a6a3a,.95);","const hemi=new THREE.HemisphereLight(0xb4d0f0,0xd8b888,.8);")
R("r.toneMappingExposure=1.08;","r.toneMappingExposure=.98;")
R("const sun=new THREE.DirectionalLight(0xffcf8a,5.2);","const sun=new THREE.DirectionalLight(0xffe4b8,5.0);")
R("top:{value:new THREE.Color('#2a68d0')},mid:{value:new THREE.Color('#6fa8ea')},hor:{value:new THREE.Color('#dfe3e0')}","top:{value:new THREE.Color('#3a78d0')},mid:{value:new THREE.Color('#8ab8e4')},hor:{value:new THREE.Color('#f0e2c8')}")
R("scene.fog=new THREE.Fog(0xcfd6d8,150,760);","scene.fog=new THREE.Fog(0xead8b8,90,620);")
R("for(let i=0;i<22;i++){const m=new THREE.SpriteMaterial({map:CT[i%3],transparent:true,depthWrite:false,fog:false,opacity:.92});","for(let i=0;i<5;i++){const m=new THREE.SpriteMaterial({map:CT[i%3],transparent:true,depthWrite:false,fog:false,opacity:.45});")
R("const NG=60000;","const NG=0;")
R("const soilT=tex(128,128,(g,w,h)=>{g.fillStyle='#7a5e42';","const soilT=tex(128,128,(g,w,h)=>{g.fillStyle='#c09c70';")
R("const soilM=STD({map:soilT,color:0xb8a488,roughness:1});","const soilM=STD({map:soilT,color:0xf0e0c8,roughness:1});")
R("lane:tex(512,512,(g,w,h)=>{g.fillStyle='#6a4a30';","lane:tex(512,512,(g,w,h)=>{g.fillStyle='#a88660';")
R("L.parse(B64(GCAMPO),'',g=>{prep(g.scene,false);g.scene.traverse(o=>{if(/^(arboles|setos|troncos|restos_tanque)/.test(o.name))o.visible=false;});buildVeg(scene,hgt,MAT);scene.add(g.scene);g.scene.traverse(o=>{if(o.name==='terreno')o.traverse(m=>{if(m.isMesh){m.castShadow=false;}});});if(++ready===2)window.DONE=true;});",
  "window.DES=buildDesert({scene,tex,blot,specks,STD,MAT,rnd,hash});window.CAMP=CAMP;if(++ready===2)window.DONE=true;")
R("window.SHOT=s=>{const t=s.t||0;","window.SHOT=s=>{const t=s.t||0;window.DES&&DES.update(t);")
# H · TANQUE NUEVO (13-12-2026, el usuario: «tanques mucho mejor»): blender/tanque85.py → tanque85.glb (cúpula del jefe en INFO.cupola)
R("import GCRAB from './glb83_crab.js';import INFO0 from './crab83_info.js';","import GCRAB from './glb85_tanque.js';import INFO0 from './tanque85_info.js';")
R("g.position.set(-.55+.3,2.78,.38);","const CU=INFO.cupola;g.position.set(CU[0]+.3,CU[1]+.01,CU[2]);")
R("hole.position.set(-.55,2.765,.38);root.add(hole);","hole.visible=false;")
R("const hp=new THREE.Vector3(-.55,2.76,.38);","const hp=new THREE.Vector3(...INFO.cupola);")
R("P(sq('7',false),.34,.34,1.55,1.48,s*1.318,ry);","{const o=P(sq('7',false),.36,.36,-.62,2.02,s*.905,ry);o.rotation.x=-s*.25;}")
# los dos tanques del fondo enemigo: copias del modelo nuevo (antes, cajas extruidas)
R(" const WRK=new THREE.Group();"," for(const [x,z,ry] of [[57,-9,Math.PI+.15],[60,11,Math.PI-.2]]){const c=g.scene.clone(true);c.traverse(o=>{if(o.name==='antena')o.rotation.z=.05;});const G2=new THREE.Group();G2.add(c);G2.position.set(x,hgt(x,z)-.05,z);G2.rotation.y=ry;scene.add(G2);}\n const WRK=new THREE.Group();")
# I · humo de la gorra del comandante tras el BUM (s.humo=[t0, altura sobre la cúpula])
R("flailSpray(t,tx,spin);trackDust(t,SC.v);","flailSpray(t,tx,spin);trackDust(t,SC.v);if(s.humo&&INFO){const hp=new THREE.Vector3(...INFO.cupola);TANK.updateMatrixWorld(true);hp.applyMatrix4(TANK.matrixWorld);const a0=t-s.humo[0];if(a0>0)for(let j=0;j<16;j++){const a=((a0*.9+j/16)%1);P(TX.puff,hp.x+a*.5+Math.sin(j*3+a*4)*.12,hp.y+s.humo[1]+a*1.7,hp.z+a*.3,.18+a*.8,'#4a4642',(1-a)*.55*Math.min(1,a0*2),false,j);}}")
# J · EFECTOS (85 v2, el usuario: «a cada rato pasa algo distinto»): s.fx=[[tipo,x,y|null,z,t0,escala,dir]] y rueda que sale volando (s.rueda=[t0])
R("flailSpray(t,tx,spin);trackDust(t,SC.v);","flailSpray(t,tx,spin);trackDust(t,SC.v);if(s.fx)for(const f of s.fx){const k=f[0],x=f[1],z=f[3],t0=f[4],sc=f[5]||1,dr=f[6]||1,y=f[2]==null?hgt(x,z)+.04+(f[7]||0):f[2],a=t-t0;if(a<0)continue;"
  "if(k==='polvo'&&a<1.2){for(let j=0;j<22;j++){const an=j/22*6.283+hash(j+t0*7)*.6,rr=(.12+Math.sqrt(a)*.9)*sc*(.7+hash(j*5)*.5);for(let q=0;q<2;q++)P(TX.puff,x+Math.cos(an)*rr,y+.08+a*.4*sc+hash(j*3+t0)*.15*sc,z+Math.sin(an)*rr*.8,(.35+a*.8)*sc*(1-q*.35),j%3?'#9a7448':'#f0dcb4',Math.min(1,a*8)*(1-a/1.2),false,j+q);}}"
  "if(k==='vapor'&&a<1.3){for(let j=0;j<8;j++){const b=a-j*.07;if(b<0||b>1)continue;const sd=j%2?1:-1;for(let q=0;q<4;q++)P(TX.puff,x+sd*(.18+b*.45)*sc,y+b*.9*sc,z,(.18+b*.5)*sc*(1-q*.18),q%2?'#ffffff':'#dfe6ee',Math.min(1,b*6)*(1-b),false,j+q);}}"
  "if(k==='escape'&&a<2.2){for(let j=0;j<14;j++){const b=a-j*.05;if(b<0||b>1.8)continue;P(TX.puff,x+b*.7*dr+(hash(j)-.5)*.3,y+b*1.3+b*b*.3,z+(hash(j+3)-.5)*.4,(.25+b*1.0)*sc,'#2c2824',(1-b/1.8)*.75,false,j);}}"
  "if(k==='tos'&&a<1){for(let j=0;j<5;j++){const b=a-j*.06;if(b<0)continue;P(TX.puff,x+b*.5*dr,y+b*.3,z,(.06+b*.25)*sc,'#2a2622',(1-b)*.8,false,j);}}"
  "if(k==='brillo'&&a<.7){const e=Math.sin(a/.7*Math.PI);P(TX.flash,x,y,z,sc*(.3+e*1.4),'#fff4c8',e,true,a*4);P(TX.flash,x,y,z,sc*(.15+e*.5),'#ffffff',e,true,-a*3);}"
  "if(k==='arena'&&a<.5){for(let j=0;j<6;j++){const b=a*2;P(TX.puff,x+(hash(j+t0)-.5)*.3*sc,y+Math.sin(b*Math.PI)*.08*sc,z+(hash(j*2+t0)-.5)*.3*sc,.05*sc,'#c8a878',(1-b)*.8,false,j);}}"
  "}if(s.rueda&&TANK){const a=t-s.rueda[0];if(!window.__RW){let src=null;TANK.traverse(o=>{if(!src&&/^rueda_2/.test(o.name))src=o;});if(!src)TANK.traverse(o=>{if(!src&&/^rueda_/.test(o.name))src=o;});"
  "if(src){TANK.updateMatrixWorld(true);const W=src.clone(true);const pw=new THREE.Vector3(),qw=new THREE.Quaternion(),sw=new THREE.Vector3();src.matrixWorld.decompose(pw,qw,sw);W.position.copy(pw);W.quaternion.copy(qw);W.scale.copy(sw);scene.add(W);window.__RW={W,src,p0:pw.clone(),q0:qw.clone()};}}"
  "const RW=window.__RW;if(RW){RW.src.visible=a<0;RW.W.visible=a>=0;if(a>=0){const g=hgt(RW.p0.x,RW.p0.z);const air=a<.95?Math.max(0,4.6*a-4.9*a*a):Math.abs(Math.sin((a-.95)*5))*.25*Math.exp(-(a-.95)*2.2);"
  "const d=3.2*(1-Math.exp(-a*.55))/.55;const fall=Math.min(1,Math.max(0,(a-3.2)/.5));RW.W.position.set(RW.p0.x-d*.75,g+.31*(1-fall*.75)+air,RW.p0.z+.4+d*.65);RW.W.quaternion.copy(RW.q0);RW.W.rotateY(-.7);RW.W.rotateZ(d/.31*(1-fall*.2));RW.W.rotateX(fall*1.45+Math.sin(a*7)*.15*(1-fall)*Math.min(1,a));}}}")
# K · TANQUE ANIMADO (85 v4, el usuario: «el tanque grande hazlo mejor, más animado, mira los vídeos»): torreta que gira (grupo
# turpivot con la torreta, el cañón y la tapa de la cúpula), cañón que cabecea (pieza 'canon'), faros encendidos, humo negro al acelerar,
# arena que lanzan las cadenas (SC.sand) y salto de la torreta en el BUM (SC.turY). Campos: SC.tur, SC.gun, SC.rec, SC.faro, SC.exk.
R("function addHatch(root){","let TUR=null,GUN=null,GUN0=null;\nfunction setupTur(root){const T0=INFO.turret||[.1,0,0];TUR=new THREE.Group();TUR.name='turpivot';TUR.position.set(T0[0],0,0);root.add(TUR);const mv=[];root.children.forEach(o=>{if(/^(torreta|torreta_det|canon)$/.test(o.name))mv.push(o);});if(HATCH)mv.push(HATCH);for(const o of mv){o.position.x-=T0[0];TUR.add(o);if(o.name==='canon'){GUN=o;GUN0=o.position.clone();}}}\n"
  "function sandSpray(t,k){const r2=30,l2=.75,m0=Math.floor(t*r2);for(let j=0;j<r2*l2;j++){const id=m0-j,ts=id/r2,a=t-ts;if(a<0)continue;const h=hash(id*2.3),h2=hash(id*5.9),s=id%2?1:-1;const x0=xAt(ts)-2.55*(SC.dir||1),z0=s*(1.18+(h-.5)*.3);const vy=1.4+h2*1.5,vx=.7+h*1.3;const g0=hgt(x0,z0),y=g0+.25+vy*a-4.9*a*a;if(y<g0)continue;"
  "P(TX.puff,x0-vx*a*(SC.dir||1),y,z0+s*a*.45,.06+h*.07+a*.16,h2<.5?'#b8925e':'#dcc092',.95*k*(1-a/l2),false,h*6);}}\n"
  "function addHatch(root){")
R("addHatch(g.scene);","addHatch(g.scene);setupTur(g.scene);")
R("wr.traverse(o=>{if(o.name==='torreta'||o.name==='torreta_det'){o.rotation.y=.9;o.position.y+=.15;}});","wr.traverse(o=>{if(o.name==='turpivot'){o.rotation.y=.9;o.position.y+=.15;}});")
R(" updTracks(dist);\n"," updTracks(dist);\n if(TUR){TUR.rotation.y=SC.tur||0;TUR.position.y=SC.turY||0;TUR.rotation.x=(SC.turY||0)*.3;TUR.rotation.z=-(SC.turY||0)*.15;}if(GUN){GUN.rotation.z=SC.gun||0;GUN.position.x=GUN0.x-(SC.rec||0);}\n"
  " {const fk=SC.faro??1;if(fk>0){TANK.updateMatrixWorld(true);for(const z of[-1.08,1.08]){const p=new THREE.Vector3(2.53,1.38,z);TANK.localToWorld(p);P(TX.flash,p.x,p.y,p.z,.34*fk,'#ffe9a8',.8*fk,true,z);P(TX.flash,p.x,p.y,p.z,.15*fk,'#ffffff',fk,true,-z);}}}\n"
  " if(SC.sand>0)sandSpray(t,SC.sand);\n")
R("exhaust(t,tx,moving?Math.min(1,u0/a0+.3):.25);","exhaust(t,tx,SC.exk!=null?SC.exk:(moving?Math.min(1,u0/a0+.3):.25));")
R("hgt(x0,z0)+.75+a*.7+a*a*.1,z0+a*.35,.35+a*.9,'#8a8a90',","hgt(x0,z0)+.75+a*.7+a*a*.1,z0+a*.35,.35+a*.9*(k>1?1.5:1),k>1?'#3a3430':'#8a8a90',")
R("hp.applyMatrix4(TANK.children[0]?TANK.matrixWorld:TANK.matrixWorld);","if(TUR){hp.x-=(INFO.turret||[.1])[0];TUR.updateMatrixWorld(true);TUR.localToWorld(hp);}else hp.applyMatrix4(TANK.matrixWorld);")
R("hp.applyMatrix4(TANK.matrixWorld);const a0=t-s.humo[0];","if(TUR){hp.x-=(INFO.turret||[.1])[0];TUR.updateMatrixWorld(true);TUR.localToWorld(hp);}else hp.applyMatrix4(TANK.matrixWorld);const a0=t-s.humo[0];")
# L · VARIOS TANQUES (85 v5, frase 17): s.xt=[[x,z,ry,dy,tilt,quemado,turY,roll,dist]] → copias del tanque (sana/quemada), con humo negro y
# llamas cuando revientan; s.sillas muestra las cajas/sombrilla de los que miran sentados (window.__SILLAS de desierto85.js).
R(" if(SC.sand>0)sandSpray(t,SC.sand);\n"," if(SC.sand>0)sandSpray(t,SC.sand);\n xTanks(t,s);if(window.__SILLAS)window.__SILLAS.visible=!!s.sillas;if(window.__LET)window.__LET(s.letrero||0);\n")
R("function addHatch(root){","function xTanks(t,s){const L=window.__XT;if(!s.xt){if(L)L.forEach(o=>{o.n.visible=o.b.visible=false;});return;}\n"
  " if(!L){window.__XT=[];for(let j=0;j<4;j++){const n=TANK.clone(true);const b=TANK.clone(true);b.traverse(o=>{if(o.isMesh&&o.material!==MAT.goma)o.material=MAT.quemado;});scene.add(n);scene.add(b);window.__XT.push({n,b});}}\n"
  " window.__XT.forEach((o,j)=>{const q=s.xt[j];if(!q){o.n.visible=o.b.visible=false;return;}const [x,z,ry,dy,tilt,burn,turY,roll,wd]=q;const g=burn?o.b:o.n;o.n.visible=!burn;o.b.visible=!!burn;\n"
  "  const sl=Math.atan2(hgt(x+2.2,z)-hgt(x-2.2,z),4.4);g.position.set(x,hgt(x,z)-.005+dy,z);g.rotation.set(roll,ry,tilt-sl);\n"
  "  g.traverse(c=>{if(c.name==='turpivot'){c.position.y=turY;c.rotation.x=turY*.5;c.rotation.y=.2*j-.3+turY*.9;}else if(/^(rueda|rodillo|motriz|tensora)/.test(c.name))c.rotation.z=-wd/.3;else if(c.name==='canon')c.rotation.z=burn?-.14:.03*Math.sin(t*3+j);});\n"
  "  if(burn){const top=new THREE.Vector3(-.4,2.6,0);g.updateMatrixWorld(true);g.localToWorld(top);for(let k=0;k<18;k++){const a=((t*.45+k/18+j*.37)%1);P(TX.puff,top.x+a*1.6+Math.sin(k*3+a*5)*.3,top.y+a*5.5,top.z+a*.8,.5+a*2.4,k%3?'#2a2622':'#45403a',(1-a)*.7,false,k+j);}\n"
  "   for(let k=0;k<4;k++){const f=hash(k*7+j+Math.floor(t*12));P(TX.fire,top.x+(f-.5)*.6,top.y-.3+f*.4,top.z+(hash(k+j*3)-.5)*.6,.5+f*.5,'#ffffff',.7,true,f*6);}}});}\n"
  "function addHatch(root){")
# M · CAMIONES DE VERDAD (85 v6, el usuario: «los camiones de fondo parecen juguetes»): camion85.glb en los sitios que apunta desierto85.js (window.__TRUCKS)
R("import INFO0 from './tanque85_info.js';","import INFO0 from './tanque85_info.js';import GCAMION from './glb85_camion.js';")
R(" if(++ready===2)window.DONE=true;});});"," L.parse(B64(GCAMION),'',gt=>{prep(gt.scene,true);const isL=o=>/^lona/.test(o.name)||(o.parent&&/^lona/.test(o.parent.name));\n"
  "  for(const q of (window.__TRUCKS||[])){const c=gt.scene.clone(true);c.traverse(o=>{if(!o.isMesh)return;if(q.burnt){if(isL(o))o.visible=false;else o.material=MAT.quemado;}else if(!q.ene&&(o.material===MAT.oliva||o.material===MAT.oliva2))o.material=(q.mat.__sucio||(q.mat.__sucio=Object.assign(q.mat.clone(),{color:new THREE.Color(o.material===MAT.oliva2?0x8e8c6c:0x9a9674),roughness:.8})));});\n"
  "   const G=new THREE.Group();G.add(c);G.position.set(q.x,hgt(q.x,q.z)-(q.burnt?.12:0),q.z);G.rotation.set(q.burnt?-.06:0,q.ry,q.burnt?.08:0);scene.add(G);}\n"
  " if(++ready===2)window.DONE=true;});});});")
open(sys.argv[2],'w').write(src);print('ok',n,'cambios')
