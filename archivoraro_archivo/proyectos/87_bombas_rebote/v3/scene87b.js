// scene87b.js — segunda parte: acorazado con el desayuno, red antitorpedos, hongo de fuego, lago del «Verás», objetos sueltos y SHOT
const {THREE,scene,FI,LA,Lote,inkOf,toon,VC,VC2,inkM,ink2,tex,rnd,h2,vn,fbm,cl,ss,mix,V3,PI,cam,r,W,H,terreno,colT,bosque,casa,AV,BO,PROPS,WASH,washU,WU,water,sun,SUND,sky,CLOUDS,spl,SPL,drop,DROPS,resetDrops,getNd,GN,wave,foamS,splM,NF}=window.__P1;
// ================= ACORAZADO ================= eje largo z; cubierta y=6; costado que ve el avión: x<0
const SH=new THREE.Group();SH.name='barco';FI.add(SH);const DK=6;
const hb=z=>9.4*(1-Math.pow(Math.min(Math.abs(z/56),1),3.5)),dky=z=>DK+2.4*Math.pow(Math.max(0,(z-22)/34),2)+.8*Math.pow(Math.max(0,(-z-30)/26),2);
const G1='#9cc0ea',G2='#7ea6d8',G3='#5c80b4',GO='#33507e',BL='#ffffff',RJ='#f0342a',AM='#ffd23a',MAD='#c9803c';
const POR=[-9.4,-1.75,12.0,.72];   // ojo de buey bajo el agua donde se asoma el marinero
{const p=[],c=[],K=new THREE.Color();const NZ=110,LV=[[1,1.0],[.86,1.0],[.80,1.0],[.45,1.0],[.12,.995],[-.02,.99],[-.35,.97],[-.62,.86],[-.85,.55],[-1,.0]];
 const P=(i,j,s)=>{const z=-56+112*i/NZ,[v,k]=LV[j];const y=v>0?v*dky(z):v*6.2;return[s*Math.max(.02,hb(z))*k*(v>0?1:1),y,z+(z>40?(v>0?v*1.6:0)*(z-40)/16:0)];};
 for(const s of [-1,1])for(let i=0;i<NZ;i++)for(let j=0;j<LV.length-1;j++){const a=P(i,j,s),b=P(i+1,j,s),d=P(i,j+1,s),e=P(i+1,j+1,s);const z=(a[2]+b[2])/2,y=LV[j][0];let col=y>.12?(j===0?G1:(fbm(z*.07+2,j*.25+s,2)>.5?'#86ade0':'#a8cbf2')):(y>-.02?'#1c2a4a':(j===4?'#f4f7ff':'#e0322c'));K.set(col);
  const T=s<0?[a,d,b,b,d,e]:[a,b,d,b,e,d];T.forEach(t=>{p.push(...t);c.push(K.r,K.g,K.b);});}
 const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setAttribute('color',new THREE.Float32BufferAttribute(c,3));let gs=mergeV(g);
 const M=toon({vertexColors:true,side:THREE.DoubleSide});M.onBeforeCompile=sh=>{sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 lp;').replace('#include <begin_vertex>','#include <begin_vertex>\nlp=position;');
  sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 lp;').replace('#include <clipping_planes_fragment>',`#include <clipping_planes_fragment>\nif(lp.x<0.&&distance(lp.yz,vec2(${POR[1].toFixed(2)},${POR[2].toFixed(2)}))<${POR[3].toFixed(2)})discard;`);};
 const m=new THREE.Mesh(gs,M);m.castShadow=m.receiveShadow=true;m.name='casco';SH.add(m);const ik=inkOf(g);const im=inkM.clone();im.uniforms=inkM.uniforms;ik.material=im;ik.name='tinta_casco';SH.add(ik);
 im.onBeforeCompile=()=>{};im.vertexShader=inkM.vertexShader.replace('void main(){','varying vec3 lp;void main(){lp=position;');im.fragmentShader=`uniform vec3 col;varying vec3 lp;void main(){if(lp.x<0.&&distance(lp.yz,vec2(${POR[1].toFixed(2)},${POR[2].toFixed(2)}))<${(POR[3]+.05).toFixed(2)})discard;gl_FragColor=vec4(col,1.);}`;
 // cubierta de tablas
 const pt=tex(1024,1024,(q,w,h)=>{const N=16;for(let i=0;i<N;i++){q.fillStyle=['#e9a963','#dd9a52','#f2b873','#e4a159'][Math.floor(h2(i,3)*4)];q.fillRect(i*w/N,0,w/N,h);q.fillStyle='#8a5528';q.fillRect(i*w/N,0,4,h);for(let k=0;k<2;k++){const y=(h2(i,k+5)*h)|0;q.fillRect(i*w/N,y,w/N,4);q.beginPath();q.arc(i*w/N+16,y+14,4,0,7);q.arc(i*w/N+46,y+14,4,0,7);q.fill();}q.strokeStyle='rgba(150,90,40,.28)';q.lineWidth=3;for(let k=0;k<3;k++){const x=i*w/N+14+k*17;q.beginPath();q.moveTo(x,h2(i,k)*h);q.lineTo(x+5*Math.sin(k),h2(i,k)*h+260);q.stroke();}}});
 const dp=[],du=[];for(let i=0;i<NZ;i++){const z0=-56+112*i/NZ,z1=-56+112*(i+1)/NZ;const Q=(z,s)=>[s*(hb(z)-.05),dky(z),z+(z>40?1.6*(z-40)/16:0)];const a=Q(z0,-1),b=Q(z0,1),d=Q(z1,-1),e=Q(z1,1);[a,d,b,b,d,e].forEach(t=>{dp.push(...t);du.push(t[0]/4,t[2]/4);});}
 const dg=new THREE.BufferGeometry();dg.setAttribute('position',new THREE.Float32BufferAttribute(dp,3));dg.setAttribute('uv',new THREE.Float32BufferAttribute(du,2));dg.computeVertexNormals();const dm=new THREE.Mesh(dg,toon({map:pt,side:THREE.DoubleSide}));dm.receiveShadow=true;dm.name='cubierta';SH.add(dm);}
function mergeV(g){g.computeVertexNormals();return g;}
const torre=(L,x,y,z,dir,s=1)=>{L.cyl(3.4*s,3.4*s,1.6,G3,[x,y+.4,z]);const sp=new THREE.Shape();sp.moveTo(-3.1*s,-3.2*s);sp.lineTo(3.1*s,-3.2*s);sp.lineTo(3.4*s,1.2*s);sp.lineTo(2.2*s,3.6*s);sp.lineTo(-2.2*s,3.6*s);sp.lineTo(-3.4*s,1.2*s);const g=new THREE.ExtrudeGeometry(sp,{depth:2.0*s,bevelEnabled:true,bevelSize:.22,bevelThickness:.22,bevelSegments:2});g.rotateX(-PI/2);g.rotateY(dir>0?PI:0);L.add(g,G1,[x,y+1.3,z]);
 for(const q of [-1.6,0,1.6]){L.bar([x+q*s,y+2.4*s,z+dir*3.4*s],[x+q*s,y+3.3*s,z+dir*10.5*s],.34*s,G2,14,.27*s);L.bar([x+q*s,y+3.24*s,z+dir*10*s],[x+q*s,y+3.42*s,z+dir*11*s],.36*s,GO,14);L.sph(.62*s,BL,[x+q*s,y+2.4*s,z+dir*3.6*s],[1,1,.8]);}
 for(const q of [-1,1]){L.box(.9*s,.8*s,1.0*s,G3,[x+q*3.5*s,y+2.5*s,z-dir*1.6*s]);L.box(.05,.4*s,.6*s,AM,[x+q*3.98*s,y+2.5*s,z-dir*1.6*s]);}L.cyl(.45*s,.45*s,.4,G3,[x,y+3.7*s,z-dir*1.0*s]);};
{const L=new Lote();torre(L,0,DK,27,1,.95);torre(L,0,DK+.3,-37,-1,.95);
 // superestructura por pisos, con ventanas doradas, puertas, aros, escalas, puente, mástil, chimenea
 const pis=[[-13,17,30,3.0,G1],[-13,14.4,24,2.8,'#8cb4e6'],[-10,10,15,2.6,G1],[-8.5,7.4,9,2.6,'#8cb4e6']];let y=DK;pis.forEach(([z,wx,wz,h,c],k)=>{wx*=.62;L.box(wx,h,wz,c,[1.6,y+h/2,z]);L.box(wx+.7,.22,wz+.7,G3,[1.6,y+h,z]);
  for(let i=0;i<wz/1.7-1;i++){const zz=z-wz/2+1.4+i*1.7;for(const s of [-1,1]){if(k===0&&i%5===2){L.box(.12,1.9,.9,GO,[1.6+s*wx/2,y+1.0,zz]);L.tor(.14,.03,AM,[1.6+s*(wx/2+.07),y+1.0,zz],[0,PI/2,0],12);}else{L.cyl(.36,.36,.14,BL,[1.6+s*wx/2,y+h*.58,zz],[0,0,PI/2],16);L.cyl(.26,.26,.18,'#2c5c9c',[1.6+s*wx/2,y+h*.58,zz],[0,0,PI/2],16);}}}
  for(let i=0;i<=wx/1.4;i++){const xx=1.6-wx/2+.5+i*1.3;if(xx>1.6+wx/2-.3)continue;L.box(.7,.8,.12,k>1?'#ffe26a':'#2c5c9c',[xx,y+h*.6,z+wz/2+.02]);}
  // barandilla del piso
  const X=wx/2+.3,Z=wz/2+.3,yy=y+h+.1;for(const s of [-1,1]){for(const e of [.45,.85])L.bar([1.6+s*X,yy+e,z-Z],[1.6+s*X,yy+e,z+Z],.025,BL,5);for(let q=0;q<=wz/2;q++)L.bar([1.6+s*X,yy,z-Z+q*2*Z/(wz/2)],[1.6+s*X,yy+.85,z-Z+q*2*Z/(wz/2)],.03,BL,5);for(const e of [.45,.85])L.bar([1.6-X,yy+e,z+s*Z],[1.6+X,yy+e,z+s*Z],.025,BL,5);}
  y+=h;});
 L.lathe([[1.9,0],[1.9,6.2],[2.1,6.3],[2.1,7.2],[1.9,7.2]],G2,[1.6,DK+5.8,-21],[-.12,0,0],24);L.cyl(2.02,2.02,1.2,'#1c2a4a',[1.6,DK+12.6,-21.9],[-.12,0,0]).cyl(2.06,2.06,.7,RJ,[1.6,DK+10.9,-21.7],[-.12,0,0]);
 L.bar([1.6,y,-8.5],[1.6,y+13,-8.5],.28,G3,10,.12);for(const h of [4,8])L.bar([-2.6,y+h,-8.5],[5.8,y+h,-8.5],.09,G3,6);for(const s of [-1,1])L.bar([1.6+s*2.6,y,-10.5],[1.6,y+8,-8.5],.12,G3,6);L.box(.2,2.2,4.2,G3,[1.6,y+10.4,-8.4]);for(let k=0;k<5;k++)L.box(.26,.08,4.2,BL,[1.6,y+9.5+k*.45,-8.4]);
 for(const s of [-1,1]){L.cyl(.8,.8,.5,G3,[1.6+s*2.4,y+.5,-5.2]).cyl(.75,.75,.9,G1,[1.6+s*2.4,y+1.2,-5.2],[PI/2,0,0]).cyl(.66,.66,.1,'#fff7b0',[1.6+s*2.4,y+1.2,-4.7],[PI/2,0,0]);}
 // antiaéreos dobles y ventiladores de trompeta
 for(const [x,z] of [[-6.6,1.2],[6.8,1.2],[-6.6,-20],[6.8,-20],[6.6,18]]){L.cyl(1.25,1.25,.35,G3,[x,DK+.15,z]).cyl(.5,.35,1,G2,[x,DK+.8,z]).box(1.3,1.0,.12,G1,[x,DK+1.6,z+.5]);for(const q of [-.3,.3]){L.bar([x+q,DK+1.5,z+.3],[x+q,DK+2.7,z+2.6],.09,GO,8,.07);L.cyl(.13,.13,.3,'#1c2a4a',[x+q,DK+2.72,z+2.64],[1.09,0,0],8);}L.tor(1.2,.07,BL,[x,DK+1.0,z],[PI/2,0,0],24);}
 for(const [x,z,ry] of [[-3.6,8.3,-.8],[4.6,8.2,.6],[-3.4,19.2,-.9],[4.4,21,.7]]){L.cyl(.34,.34,1.5,G1,[x,DK+.75,z]);const q=new THREE.Quaternion().setFromEuler(new THREE.Euler(0,ry,0));L.add(new THREE.TorusGeometry(.5,.34,12,14,PI/2),G1,[x+.5*Math.cos(ry)*0,DK+1.5,z],q.toArray());const d=new V3(0,0,1).applyAxisAngle(new V3(0,1,0),ry+PI/2);L.add(new THREE.CylinderGeometry(.62,.34,.5,18),G1,[x+d.x*.1,DK+2.0,z+d.z*.1],new THREE.Quaternion().setFromUnitVectors(new V3(0,1,0),d).toArray());L.add(new THREE.CylinderGeometry(.52,.52,.52,18),RJ,[x+d.x*.115,DK+2.0,z+d.z*.115],new THREE.Quaternion().setFromUnitVectors(new V3(0,1,0),d).toArray());}
 // bitas, cabestrante, escotilla, cajas, rollos de cabo
 for(const z of [4.5,20.5])for(const x of [-7.9,7.9])for(const q of [-.35,.35])L.cyl(.2,.2,.75,GO,[x,DK+.37,z+q]).cyl(.29,.29,.12,G2,[x,DK+.78,z+q]);
 L.box(2.2,.5,2.2,G2,[2.6,DK+.25,13]).box(1.9,.12,1.9,G3,[2.6,DK+.55,13]).tor(.4,.06,AM,[2.6,DK+.68,13],[PI/2,0,0]);
 for(const [x,z,k] of [[-3.0,17.4,0],[-2.0,17.5,1],[-2.5,17.4,2],[5.4,11,3],[5.4,12.1,4],[5.4,11.5,5]]){const yy=DK+.36+(k%3===2?.72:0);L.box(.92,.7,.92,'#e0a04c',[x,yy,z],[0,k*.2,0]).box(.96,.12,.96,'#b87430',[x,yy,z],[0,k*.2,0]);}
 for(const [x,z] of [[-8.0,8.0],[-3.6,14.9]])for(let k=0;k<4;k++)L.tor(.42-.03*k,.07,'#f6e2a8',[x,DK+.08+.12*k,z],[PI/2,0,0],22);
 L.done(SH,{name:'barco_det'});
 // barandilla de cubierta con aros salvavidas, banderines de señales
 const R=new Lote();for(const s of [-1,1]){for(let z=-50;z<=50;z+=2){const x=s*(hb(z)-.18),y0=dky(z);R.bar([x,y0,z],[x,y0+1.05,z],.045,BL,6);R.sph(.075,BL,[x,y0+1.07,z],1,8);if(z<50){const x2=s*(hb(z+2)-.18),y2=dky(z+2);for(const e of [.38,.72,1.05])R.bar([x,y0+e,z],[x2,y2+e,z+2],.022,BL,5);}}
  for(const z of [-28,-12,5,19,33]){const x=s*(hb(z)-.05),y0=dky(z)+.6;R.tor(.36,.10,BL,[x,y0,z],[0,PI/2,0],24);for(let k=0;k<4;k++)R.tor(.36,.105,RJ,[x,y0,z],[0,PI/2,k*PI/2+.4],6,.5);}
  for(let z=-46;z<=46;z+=3.1){R.cyl(.30,.30,.12,AM,[s*(hb(z)+.02),dky(z)*.62,z],[0,0,PI/2],16);R.cyl(.21,.21,.16,'#2c5c9c',[s*(hb(z)+.03),dky(z)*.62,z],[0,0,PI/2],16);}}
 const FL=[RJ,AM,'#2f7ff0',BL,'#22b45a'];const flag=(a,b,n)=>{for(let i=1;i<n;i++){const u=i/n,p=a.map((v,k)=>mix(v,b[k],u));p[1]-=Math.sin(u*PI)*1.2;const g=new THREE.BufferGeometry();const w=.55;const d=new V3(b[0]-a[0],0,b[2]-a[2]).normalize();g.setAttribute('position',new THREE.Float32BufferAttribute([p[0]-d.x*w,p[1],p[2]-d.z*w,p[0]+d.x*w,p[1],p[2]+d.z*w,p[0]+(h2(i,2)-.5)*.3,p[1]-1.15,p[2]],3));g.computeVertexNormals();R.add(g,FL[i%5]);}let q=null;for(let i=0;i<=16;i++){const u=i/16,p=a.map((v,k)=>mix(v,b[k],u));p[1]-=Math.sin(u*PI)*1.2;if(q)R.bar(q,p,.025,'#f6e2a8',5);q=p;}};
 flag([1.6,y+12,-8.5],[-1,DK+4,24],26);flag([1.6,y+12,-8.5],[1.6,DK+3,-45],24);flag([1.6,y+12,-8.5],[-7,dky(46)+1,46],34);
 // botalones que sujetan la red
 for(const z of [-34,-14,2,22,40]){R.bar([-hb(z),3.2,z],[-23,2.6,z],.16,'#ffb52e',8);R.bar([-hb(z),7,z],[-22.6,2.7,z],.03,BL,5);R.bar([-23,2.6,z],[-23,.2,z],.04,'#f6e2a8',5);}
 R.done(SH,{ink:ink2,mat:VC2,name:'barandilla'});
 // ojo de buey grande: marco de latón y camarote iluminado detrás
 const O=new Lote();O.tor(POR[3]+.04,.13,'#ffc53a',[POR[0]-.03,POR[1],POR[2]],[0,PI/2,0],36);for(let k=0;k<10;k++){const a=k/10*2*PI;O.sph(.06,'#e0982a',[POR[0]-.15,POR[1]+Math.cos(a)*(POR[3]+.05),POR[2]+Math.sin(a)*(POR[3]+.05)],1,8);}O.box(.1,2.6,3.6,'#ffd98a',[POR[0]+1.5,POR[1],POR[2]]).box(1.4,.1,3.6,'#c9803c',[POR[0]+.8,POR[1]-1.25,POR[2]]).box(.12,.5,.7,'#e8402f',[POR[0]+1.4,POR[1]+.3,POR[2]-.9]);O.done(SH,{name:'ojobuey'});}
// ---- el desayuno del capitán ----
const DES=new THREE.Group();DES.name='desayuno';SH.add(DES);const MX=-5.95,MZ=12.0;
{const L=new Lote();
 {const g=new THREE.CylinderGeometry(.86,.98,.44,64,4,true),a=g.attributes.position;for(let i=0;i<a.count;i++){const y=a.getY(i),k=(.22-y)/.44,an=Math.atan2(a.getZ(i),a.getX(i));const f=1+.07*k*Math.sin(an*12);a.setX(i,a.getX(i)*f);a.setZ(i,a.getZ(i)*f);}L.add(g,'#ffffff',[MX,DK+.62,MZ]);}
 L.cyl(.86,.86,.04,'#ffffff',[MX,DK+.84,MZ],[0,0,0],48);L.tor(.70,.022,'#3a8cf0',[MX,DK+.862,MZ],[PI/2,0,0],48).tor(.80,.014,'#3a8cf0',[MX,DK+.862,MZ],[PI/2,0,0],48);
 L.lathe([[.0,0],[.34,.0],[.36,.05],[.12,.12],[.07,.25],[.09,.55]],MAD,[MX,DK,MZ]);
 // cafetera de plata, cruasanes, huevo en huevera, mermelada, jarrón con flores
 L.lathe([[0,0],[.13,0],[.17,.1],[.15,.22],[.09,.32],[.10,.36],[0,.41]],'#cfe2f4',[MX+.10,DK+.86,MZ-.46]).sph(.03,'#ffc53a',[MX+.10,DK+1.29,MZ-.46]).tor(.11,.022,'#1c2a4a',[MX+.10,DK+1.05,MZ-.64],[0,PI/2,0],16).bar([MX+.10,DK+.98,MZ-.32],[MX+.10,DK+1.17,MZ-.18],.03,'#cfe2f4',8,.018);
 L.cyl(.24,.17,.03,'#ffffff',[MX-.28,DK+.88,MZ-.12],[PI,0,0],28).tor(.215,.010,'#ffc53a',[MX-.28,DK+.90,MZ-.12],[PI/2,0,0],28);
 for(const [dx,dz,ry] of [[-.28,-.15,.3],[-.22,.0,1.9]]){for(let k=-2;k<=2;k++)L.sph(.062-.012*Math.abs(k),k%2?'#e08a28':'#f2a640',[MX+dx+Math.cos(ry+k*.5)*.085,DK+.94,MZ+dz+Math.sin(ry+k*.5)*.085],[1,.8,1],10);}
 L.lathe([[0,0],[.06,0],[.02,.05],[.05,.12],[.055,.13]],'#3a8cf0',[MX-.35,DK+.86,MZ+.28]).sph(.052,'#fff2dc',[MX-.35,DK+1.01,MZ+.28],[1,1.3,1]);L.cyl(.06,.06,.12,'#e0322c',[MX-.05,DK+.92,MZ+.36]).cyl(.065,.065,.03,'#ffffff',[MX-.05,DK+.99,MZ+.36]);
 L.lathe([[0,0],[.05,0],[.075,.09],[.03,.18],[.045,.21]],'#ffffff',[MX+.30,DK+.86,MZ+.28]);for(let k=0;k<5;k++){const a=k*1.26,q=[MX+.30+.09*Math.cos(a),DK+1.24+.05*(k%2),MZ+.28+.09*Math.sin(a)];L.bar([MX+.3,DK+1.05,MZ+.28],q,.009,'#22a04a',5);for(let j=0;j<5;j++)L.sph(.028,['#ff5a8a','#ffd23a','#ff5a8a'][k%3],[q[0]+.035*Math.cos(j*1.26),q[1]+.012,q[2]+.035*Math.sin(j*1.26)],1,7);L.sph(.022,'#ffffff',[q[0],q[1]+.02,q[2]],1,7);}
 // silla de lona a rayas
 const sx=-4.55,sz=13.0;for(const q of [-.32,.32]){L.bar([sx-.3,DK,sz+q],[sx+.28,DK+.62,sz+q],.03,MAD).bar([sx+.3,DK,sz+q],[sx-.28,DK+.62,sz+q],.03,MAD).bar([sx+.28,DK+.5,sz+q],[sx+.38,DK+1.25,sz+q],.03,MAD).bar([sx-.32,DK+.78,sz+q],[sx+.33,DK+.78,sz+q],.035,MAD);}for(let k=0;k<6;k++){const z=sz-.27+.108*k;L.box(.58,.025,.108,k%2?BL:RJ,[sx,DK+.60,z]);L.box(.025,.42,.108,k%2?BL:RJ,[sx+.36,DK+1.03,z],[0,0,-.13]);}
 // sombrilla roja y blanca de ocho gajos con faldón de ondas
 const ux=-4.2,uz=10.5,uy=DK+2.75;L.cyl(.34,.34,.14,G3,[ux,DK+.07,uz]).bar([ux,DK,uz],[ux,uy+.55,uz],.04,BL,8).sph(.08,'#ffc53a',[ux,uy+.62,uz],1,10);
 for(let k=0;k<10;k++){const c=k%2?BL:RJ,g=new THREE.ConeGeometry(1.75,.62,4,3,true,k*PI/5,PI/5);const a=g.attributes.position;for(let i=0;i<a.count;i++){const y=a.getY(i),R=Math.hypot(a.getX(i),a.getZ(i))/1.75;a.setY(i,y+.10*Math.sin(R*PI));}g.computeVertexNormals();L.add(g,c,[ux,uy+.25,uz]);const f=new THREE.CylinderGeometry(1.75,1.79,.24,6,1,true,k*PI/5,PI/5),b=f.attributes.position;for(let i=0;i<b.count;i++)if(b.getY(i)<0){const an=Math.atan2(b.getX(i),b.getZ(i));b.setY(i,b.getY(i)-.09*Math.abs(Math.sin(an*5)));}f.computeVertexNormals();L.add(f,c,[ux,uy-.18,uz]);}
 L.done(DES,{mat:VC2,ink:ink2});}
// ================= RED ANTITORPEDOS =================
const RED=new THREE.Group();RED.name='red';FI.add(RED);const RX=-23;
const netT=tex(512,512,(g,w)=>{g.clearRect(0,0,w,w);const n=4;for(const [col,lw] of [['#10203c',44],['#dfe9f4',25]]){g.strokeStyle=col;g.lineWidth=lw;g.lineCap='round';for(let i=-n;i<=2*n;i++){g.beginPath();g.moveTo(i*w/n,0);g.lineTo((i+n)*w/n,w);g.stroke();g.beginPath();g.moveTo(i*w/n,w);g.lineTo((i+n)*w/n,0);g.stroke();}}g.fillStyle='#ffc53a';g.strokeStyle='#10203c';g.lineWidth=7;for(let i=0;i<=n;i++)for(let j=0;j<=n;j++)for(const q of [0,.5]){g.beginPath();g.arc((i+q)*w/n,(j+q)*w/n,20,0,7);g.fill();g.stroke();}});
const TORP=[[7.6,-1.5,1.05,.30],[10.8,-2.5,-.95,-.25],[8.6,-3.9,.80,-.35],[12.8,-1.4,-1.1,.35],[12.2,-4.4,-1.0,.30],[6.2,-3.1,1.0,-.1],[15.4,-3.0,-.8,.1]];   // [z,y,giro,cabeceo]
{const NZ=150,NY=34,Z0=-46,Z1=50,D=9;const g=new THREE.PlaneGeometry(1,1,NZ,NY),a=g.attributes.position,uv=g.attributes.uv;for(let i=0;i<a.count;i++){const z=mix(Z0,Z1,a.getX(i)+.5),v=.5-a.getY(i),y=.15-v*D;let x=RX+.35*Math.sin(z*.5+v*3)+.5*Math.sin(v*PI)+.12*Math.sin(z*1.7);for(const [tz,ty] of TORP){const d=Math.hypot(z-tz,(y-ty)*1.1);x+=1.7*Math.exp(-d*d*1.1);}a.setXYZ(i,x,y,z);uv.setXY(i,(z-Z0)/1.9,v*D/1.9);}g.computeVertexNormals();
 const m=new THREE.Mesh(g,new THREE.MeshBasicMaterial({map:netT,alphaTest:.5,side:THREE.DoubleSide}));m.name='malla';RED.add(m);
 const L=new Lote();for(let z=Z0;z<=Z1;z+=1.6){const k=Math.round((z-Z0)/1.6);L.sph(.42,k%2?'#ff7a1e':'#ffe03a',[RX,.10,z],[1,1,1.25],14);L.tor(.42,.05,'#ffffff',[RX,.10,z],[0,0,0],16);}L.bar([RX,.1,Z0],[RX,.1,Z1],.07,'#26304c',6);for(let z=Z0;z<Z1;z+=6)L.cyl(.3,.3,.35,'#26304c',[RX+.3,-9,z]);L.done(RED,{name:'boyas'});
 // balsa del marinero
 const B=new Lote();for(let k=0;k<6;k++)B.cyl(.22,.22,3.0,k%2?'#d98f45':'#c47a34',[-20.9+.44*k-.6,.08,10.4],[PI/2,0,0],12);for(const z of [9.3,11.5])B.box(2.9,.10,.24,'#9a5c26',[-20.4,.32,z]);for(const z of [9.35,11.45])B.tor(.24,.05,'#f6e2a8',[-20.4,.3,z],[0,0,0],14);B.done(RED,{name:'balsa'});}
const TOR=[];for(const [z,y,ry,rx] of TORP){const G=new THREE.Group();const L=new Lote();L.lathe([[0,1.75],[.16,1.68],[.29,1.45],[.32,1.1],[.32,-1.0],[.24,-1.5],[.12,-1.85],[0,-1.86]],'#e4edf6',[0,0,0],[0,0,-PI/2],20).lathe([[.325,1.12],[.325,.86],[.33,.86]],'#f0342a',[0,0,0],[0,0,-PI/2],20).cyl(.33,.33,.22,'#f0342a',[1.0,0,0],[0,0,PI/2]).cyl(.33,.33,.1,'#ffd23a',[-.7,0,0],[0,0,PI/2]);for(let k=0;k<4;k++)L.box(.5,.42,.05,'#3f7fe0',[-1.45,Math.cos(k*PI/2)*.30,Math.sin(k*PI/2)*.30],[k*PI/2,0,0]);
 // ojitos no: solo remaches y punta roja
 L.sph(.17,'#f0342a',[1.62,0,0],[1,1,1],12);L.done(G);const P=new THREE.Group();const Q=new Lote();for(let k=0;k<4;k++)Q.box(.07,.42,.18,'#ffc53a',[0,Math.cos(k*PI/2)*.22,Math.sin(k*PI/2)*.22],[k*PI/2,.5,0]);Q.done(P);P.position.x=-1.95;G.add(P);G.position.set(RX+.15,y,z);G.userData={z,y,ry,rx,P};RED.add(G);TOR.push(G);}
// ================= HONGO DE FUEGO (dibujo: bolas de coliflor con colores planos) =================
const NH=620;const hoG=new THREE.IcosahedronGeometry(1,4);const hoU={t:{value:0},sd:{value:SUND},cool:{value:0}};
const HO=new THREE.InstancedMesh(hoG,new THREE.ShaderMaterial({uniforms:hoU,vertexShader:GN+`attribute float heat;varying vec3 n,wp;varying float ht;uniform float t;void main(){vec3 p=position;float b=vn(p.xy*2.3+heat*17.)+vn(p.yz*2.3+heat*9.);p*=1.+.16*(b-1.);vec4 w=instanceMatrix*vec4(p,1.);n=normalize(mat3(modelMatrix)*mat3(instanceMatrix)*normal);wp=w.xyz;ht=heat;gl_Position=projectionMatrix*modelViewMatrix*w;}`,
 fragmentShader:GN+`varying vec3 n,wp;varying float ht;uniform vec3 sd;uniform float t,cool;void main(){float l=dot(n,sd)*.5+.5;float q=vn(wp.xy*.11+vec2(0.,-t*.7))*.5+vn(wp.zy*.17+vec2(3.,-t*.9))*.5;float k=ht*.95+(q-.5)*1.15-n.y*.22-cool*.6;
  vec3 c=k>.86?vec3(1.,1.,.72):k>.66?vec3(1.,.80,.05):k>.44?vec3(1.,.42,.01):k>.22?vec3(.90,.10,.02):vec3(.42,.07,.09);c*=l>.62?1.12:l>.34?.98:.80;gl_FragColor=vec4(c,1.);}`}),NH);
const HA=new THREE.InstancedBufferAttribute(new Float32Array(NH),1);hoG.setAttribute('heat',HA);HO.frustumCulled=false;HO.name='hongo';FI.add(HO);
const HOI=new THREE.InstancedMesh(hoG,new THREE.ShaderMaterial({side:THREE.BackSide,vertexShader:'void main(){vec4 m=modelViewMatrix*instanceMatrix*vec4(position*1.045,1.);gl_Position=projectionMatrix*m;}',fragmentShader:'void main(){gl_FragColor=vec4(.10,.01,.02,1.);}'}),NH);HOI.instanceMatrix=HO.instanceMatrix;HOI.frustumCulled=false;FI.add(HOI);
const _m=new THREE.Matrix4(),_q=new THREE.Quaternion(),_I=new THREE.Quaternion();
function hongo(e){HO.visible=HOI.visible=!!e&&e.u>0;if(!HO.visible)return;const {u,p}=e,S=e.s||1,gr=1-Math.exp(-u*1.25),top=(8+92*gr+3.2*u)*S,Rc=(6+30*(1-Math.exp(-Math.max(0,u-.1)*1.0))+1.2*u)*S,rt=Rc*.50;hoU.t.value=u;hoU.cool.value=cl(.06*u,0,.35);let i=0;const put=(x,y,z,s,h)=>{HO.setMatrixAt(i,_m.compose(new V3(p[0]+x,p[1]+y,p[2]+z),_I,new V3(s,s,s)));HA.setX(i,h);i++;};
 for(let k=0;k<330;k++){const a=h2(k,1)*2*PI,b=h2(k,2)*2*PI+u*1.9;const R=Rc*.62,x=R+Math.cos(b)*rt*(.75+.35*h2(k,5)),y=Math.sin(-b)*rt*.80;put(Math.cos(a)*x,top+y,Math.sin(a)*x,rt*(.40+.26*h2(k,3)),.50+.42*Math.max(0,-Math.sin(-b))+.22*h2(k,4)-.12);}
 for(let k=0;k<60;k++){const a=h2(k,21)*2*PI,q=Math.sqrt(h2(k,22))*Rc*.75;put(Math.cos(a)*q,top+rt*.62*(1-.4*(q/Rc)),Math.sin(a)*q,rt*(.45+.25*h2(k,23)),.32+.3*h2(k,24));}
 for(let k=0;k<130;k++){const v=(h2(k,11)+u*.28)%1,a=h2(k,12)*2*PI+v*3,R=Rc*(.17+.10*Math.pow(1-v,3)+.12*Math.pow(v,6));put(Math.cos(a)*R,v*top,Math.sin(a)*R,Rc*(.115+.07*h2(k,13)),.55+.40*h2(k,14));}
 for(let k=0;k<100;k++){const a=h2(k,31)*2*PI,R=Rc*(.30+.50*(1-Math.exp(-u*1.1)))*(.7+.4*h2(k,32));put(Math.cos(a)*R,Rc*.10*h2(k,33),Math.sin(a)*R,Rc*(.08+.08*h2(k,34)),.42+.50*h2(k,35));}
 HO.count=HOI.count=i;HO.instanceMatrix.needsUpdate=true;HA.needsUpdate=true;}
// trozos con cola de fuego que salen disparados: con las gotas en naranja (abajo, en SHOT)
// ================= LAGO DEL «VERÁS» ================= orilla del montañero en z≈0; agua hacia -z
const dL=(x,z)=>{const a=Math.atan2(z+46,x);return Math.hypot(x*.92,z+46)-(45.4+4*Math.sin(3*a+.5)*(a>1?.0:1)+2.2*Math.sin(5*a+1)*(Math.abs(a-1.57)<.6?0:1));};
const hL=(x,z)=>{const d=dL(x,z);if(d<0)return Math.max(-3,d*.35);const n=fbm(x*.02+2,z*.02+6,5),rd=1-Math.abs(2*fbm(x*.010+3,z*.010+9,4)-1);return .10*Math.min(d,4)+.32*ss(0,1.2,d)+ss(46,185,d)*(34+120*rd*rd)*(.5+n)+ss(4,30,d)*2.6*n;};window.HL=hL;
terreno(LA,-260,260,-270,240,150,150,hL,(x,y,z,n)=>{const d=dL(x,z);if(d<2.2)return h2(Math.round(x*4),Math.round(z*4))<.5?'#f0dcae':'#dcc48e';return colT(x,y+2,z,n,54);});
{const m=new THREE.Group();LA.add(m);const P=[];let k=0;while(P.length<1100&&k++<40000){const x=(rnd()-.5)*330,z=-46+(rnd()-.5)*330,d=dL(x,z);if(d<9||d>120)continue;if(z>0&&z<26&&Math.abs(x)<9+z*.40)continue;const y=hL(x,z);if(y>40||h2(k,3)<d/170)continue;P.push([x,y,z,(z>0?1.0:2.0)+rnd()*(z>0?.8:2.2)]);}
 for(const [x,z,s] of [[-8.5,9.5,1.7],[-11,7,1.5],[-10.5,16,2.0],[8.2,11,1.8],[9.8,8,1.5],[11.5,17,2.0],[14,12,2.0],[-14,13,2.0]])P.push([x,hL(x,z),z,s]);bosque(LA,P,true);
 const L=new Lote();for(let i=0;i<150;i++){const a=(h2(i,1)-.5)*PI*1.1+PI/2,R=45.6+h2(i,2)*3.4;const x=Math.cos(a)*R/.92,z=-46+Math.sin(a)*R;const s=.06+.22*Math.pow(h2(i,3),3);const g=new THREE.IcosahedronGeometry(1,1);L.add(g,['#b8c2da','#98a4c4','#d6dcec','#c8a888'][i%4],[x,hL(x,z)+s*.2,z],[h2(i,4)*3,h2(i,5)*3,0],[s*1.3,s*.7,s]);}
 for(const [x,z,s] of [[-3.4,-.2,.8],[-4.4,.7,.55],[4.0,.2,.95],[5.2,-.4,.6],[-9,1,1.2],[9,1.2,1.3]]){L.add(new THREE.IcosahedronGeometry(1,1),'#8f9cc0',[x,hL(x,z)+s*.25,z],[x,z,1],[s*1.2,s*.85,s]);L.add(new THREE.IcosahedronGeometry(1,1),'#5fd03a',[x,hL(x,z)+s*.72,z],[x,z,1],[s*.9,s*.45,s*.75]);}
 for(let i=0;i<120;i++){const x=(h2(i,7)-.5)*17,z=2.6+h2(i,8)*9;if(Math.abs(x)<1.2&&z<4)continue;const y=hL(x,z),c=['#ff5a8a','#ffe03a','#ffffff','#ff7a1e','#b46af0'][i%5];L.bar([x,y,z],[x,y+.24,z],.012,'#2f9a3a',4);for(let j=0;j<5;j++)L.sph(.045,c,[x+.055*Math.cos(j*1.256),y+.26,z+.055*Math.sin(j*1.256)],[1,.6,1],6);L.sph(.035,'#ffc53a',[x,y+.275,z],1,6);}
 for(let i=0;i<260;i++){const x=(h2(i,17)-.5)*20,z=2.2+h2(i,18)*10,y=hL(x,z);for(let j=0;j<3;j++){const g=new THREE.ConeGeometry(.022,.28+.14*h2(i,j),4);g.translate(0,.12,0);L.add(g,j%2?'#48bd34':'#7bdc48',[x+.05*j,y,z],[(h2(i,j+3)-.5)*.7,0,(h2(i,j+6)-.5)*.7]);}}
 // juncos con espadañas
 for(let i=0;i<46;i++){const sd=i%2?1:-1,x=sd*(5.6+h2(i,40)*4.5),z=-.9+h2(i,41)*1.4,h=1.0+h2(i,42)*.9;L.bar([x,-.2,z],[x+.15*(h2(i,43)-.5),h,z],.022,'#3aa83c',5,.010);if(i%3===0)L.cyl(.05,.05,.28,'#8a4a20',[x+.1*(h2(i,43)-.5),h-.05,z],[0,0,0],8);}
 // mochila, tienda de campaña y hoguera del montañero
 const tx=-3.9,tz=5.0,ty=hL(tx,tz);const T=new THREE.CylinderGeometry(.01,1.75,2.0,4,1);T.rotateY(PI/4);T.scale(1.0,1,1.35);L.add(T,'#ff8a1e',[tx,ty+.95,tz],[0,.5,0]);const P2=new THREE.CylinderGeometry(.01,.75,1.4,3,1);L.add(P2,'#8a3a10',[tx+.62,ty+.65,tz-1.12],[-.25,.6,0],[1,1,.35]);L.bar([tx,ty+1.9,tz],[tx,ty+2.4,tz],.025,MAD).add(new THREE.ConeGeometry(.16,.45,3),'#ffe03a',[tx+.2,ty+2.25,tz],[0,0,-PI/2]);
 const mx=2.1,mz=1.8,my=hL(mx,mz);L.box(.62,.78,.42,'#e0322c',[mx,my+.42,mz],[-.12,.4,0]).box(.5,.34,.18,'#ffb52e',[mx-.12,my+.30,mz-.26],[-.12,.4,0]).box(.66,.16,.46,'#b8201c',[mx,my+.86,mz+.03],[-.12,.4,0]).cyl(.13,.13,.8,'#3f7fe0',[mx,my+1.04,mz+.05],[0,.4,PI/2]);
 for(let k=0;k<7;k++){const a=k/7*2*PI;L.sph(.13,'#98a4c4',[-1.9+.42*Math.cos(a),hL(-1.9,4.4)+.06,4.4+.42*Math.sin(a)],[1,.7,1],8);}for(let k=0;k<4;k++)L.bar([-1.9+.3*Math.cos(k*1.6),hL(-1.9,4.4),4.4+.3*Math.sin(k*1.6)],[-1.9,hL(-1.9,4.4)+.42,4.4],.05,'#9a5c26',6);for(const [s,c] of [[.24,'#ff5a14'],[.15,'#ffd23a']])L.add(new THREE.ConeGeometry(s,s*2.6,8),c,[-1.9,hL(-1.9,4.4)+.3+s*.6,4.36-(.2-s)]);
 L.done(LA,{ink:ink2,name:'orilla'});}
// ================= OBJETOS SUELTOS =================  {k, p, r:[x,y,z], s, a}
const O3={taza:()=>{const L=new Lote();L.lathe([[0,0],[.09,0],[.10,.02],[.16,.10],[.18,.24],[.165,.24],[.14,.10],[0,.05]],'#ffffff',[0,-.12,0]).tor(.075,.024,'#ffffff',[.205,.02,0],[0,0,0],18).tor(.175,.012,'#ffc53a',[0,.12,0],[PI/2,0,0],24).cyl(.176,.17,.05,'#3a8cf0',[0,.05,0]).cyl(.15,.15,.01,'#6a3410',[0,.09,0]);return L;},
 pez:()=>{const L=new Lote();L.sph(.2,'#ff8a1e',[0,0,0],[1.5,1,.62],20);for(const x of [-.02,.13])L.add(new THREE.TorusGeometry(.175-(x+.02)*.25,.026,8,24),'#ffffff',[x,0,0],[0,PI/2,0],[.64,1,1]);L.add(new THREE.ConeGeometry(.17,.24,4),'#ff5a14',[-.37,0,0],[0,0,-PI/2],[1,1,.28]);L.add(new THREE.ConeGeometry(.13,.2,4),'#ff5a14',[-.02,.23,0],[0,0,.35],[1,1,.25]);for(const s of [1,-1]){L.sph(.07,'#ffffff',[.17,.06,s*.10],1,12).sph(.036,'#10182c',[.20,.065,s*.155],1,10);L.add(new THREE.ConeGeometry(.07,.15,4),'#ff5a14',[-.02,-.06,s*.15],[s*1.2,0,.9],[1,1,.4]);}L.tor(.045,.018,'#d8400e',[.295,-.03,0],[0,PI/2,0],12);return L;},
 bombita:()=>{const L=new Lote();L.lathe([[0,-.8],[.17,-.72],[.30,-.42],[.32,0],[.24,.42],[.12,.72]],'#2fa34a',[0,0,0],[0,0,0],18).tor(.31,.035,'#ffd23a',[0,-.2,0],[PI/2,0,0],20);for(let k=0;k<4;k++)L.box(.40,.42,.04,'#1c7a38',[.2*Math.cos(k*PI/2),.78,.2*Math.sin(k*PI/2)],[0,-k*PI/2,0]);L.tor(.3,.03,'#1c7a38',[0,.85,0],[PI/2,0,0],20);return L;},
 piedra:()=>{const L=new Lote();L.sph(.24,'#8f9cc0',[0,0,0],[1,.24,.86],22).sph(.15,'#b4c0de',[.03,.032,.02],[1,.22,.8],14);L.add(new THREE.TorusGeometry(.17,.016,6,24),'#ffffff',[0,.012,0],[PI/2,0,0],[1.18,1,1]);return L;},
 mesita:()=>{const L=new Lote();L.cyl(.98,.98,.08,'#ffffff',[0,0,0],[0,0,0],40).tor(.8,.03,'#3a8cf0',[0,.05,0],[PI/2,0,0],40).cyl(.06,.06,.7,MAD,[0,-.4,0]);return L;},
 sardina:()=>{const L=new Lote();L.sph(.12,'#d6ecfa',[0,0,0],[2.1,.8,.45],12).sph(.12,'#3f8fe0',[0,.03,0],[1.95,.72,.40],12).add(new THREE.ConeGeometry(.11,.17,3),'#3f8fe0',[-.31,0,0],[0,0,-PI/2],[1,1,.3]).sph(.022,'#10182c',[.16,.03,.045],1,6).sph(.022,'#10182c',[.16,.03,-.045],1,6);return L;},
 paraguas:()=>{const L=new Lote();for(let k=0;k<8;k++){const g=new THREE.SphereGeometry(1.0,4,8,k*PI/4,PI/4,0,PI*.40);L.add(g,k%2?'#ffffff':'#2f7ff0',[0,0,0],[0,0,0],[1,.8,1]);}L.bar([0,-.35,0],[0,.9,0],.025,MAD,6);return L;},
 avioncito:()=>{const L=new Lote();L.lathe([[0,-3],[.4,-2],[.55,0],[.4,2],[0,2.6]],'#5a7a4a',[0,0,0],[0,0,-PI/2],14).box(1.4,.14,9,'#6a8c56',[.2,0,0]).box(.7,.1,3,'#6a8c56',[-2.6,.1,0]).box(.8,1.1,.1,'#f0342a',[-2.7,.6,0]);return L;},
 humo:null};
const POOL={};function obj3(list){for(const k in POOL)POOL[k].forEach(o=>o.visible=false);const n={};for(const e of list||[]){const q=POOL[e.k]||(POOL[e.k]=[]),i=n[e.k]=n[e.k]||0;n[e.k]++;if(!q[i]){const G=new THREE.Group();O3[e.k]().done(G,{mat:VC2,ink:e.k==='sardina'?ink2:inkM});G.name='o3_'+e.k;scene.add(G);q[i]=G;}const o=q[i];o.visible=true;o.position.set(...e.p);o.rotation.order=e.o||'YXZ';o.rotation.set(...(e.r||[0,0,0]));o.scale.setScalar(e.s??1);}}
// ================= RENDER =================
const RT=new THREE.WebGLRenderTarget(W,H,{samples:4,type:THREE.HalfFloatType,depthTexture:new THREE.DepthTexture(W,H,THREE.UnsignedIntType)});
const GC=new THREE.OrthographicCamera(-1,1,1,-1,0,1),DS=new THREE.Scene(),PS=new THREE.Scene();const VQ='varying vec2 vU;void main(){vU=uv;gl_Position=vec4(position.xy,0.,1.);}';
const DQ=new THREE.ShaderMaterial({depthTest:false,depthWrite:false,uniforms:{tD:{value:RT.depthTexture},cn:{value:.08},cf:{value:2600}},vertexShader:VQ,fragmentShader:`#include <packing>
uniform sampler2D tD;uniform float cn,cf;varying vec2 vU;void main(){float z=texture2D(tD,vU).x;float d=z>=1.?400.:-perspectiveDepthToViewZ(z,cn,cf);float v=clamp(d/400.,0.,1.)*16777215.;float R=floor(v/65536.),G=floor((v-R*65536.)/256.),B=v-R*65536.-G*256.;gl_FragColor=vec4(R/255.,G/255.,B/255.,1.);}`});
DS.add(new THREE.Mesh(new THREE.PlaneGeometry(2,2),DQ));
const PU={tC:{value:RT.texture},tD:{value:RT.depthTexture},cn:{value:.08},cf:{value:2600},iv:{value:new THREE.Matrix4()},cp:{value:new V3()},t:{value:0},dome:{value:0},flash:{value:0},warm:{value:0}};
const PM=new THREE.ShaderMaterial({depthTest:false,depthWrite:false,uniforms:PU,vertexShader:VQ,fragmentShader:`#include <packing>
`+GN+`uniform sampler2D tC,tD;uniform float cn,cf,t,dome,flash,warm;uniform mat4 iv;uniform vec3 cp;varying vec2 vU;
void main(){vec2 uv=vU;vec4 a=iv*vec4(uv*2.-1.,1.,1.);vec3 dir=normalize(a.xyz/a.w-cp);float dm=max(dome,.02);vec3 g=cp+dir*dm;float wl=.10*sin(g.x*.42+t*1.5)+.08*sin(g.z*.55-t*1.2+g.x*.2)+.04*sin((g.x+g.z)*1.3+t*2.1);
 float sub=wl-g.y;if(sub>0.)uv+=vec2(sin(uv.y*26.+t*2.6),cos(uv.x*20.+t*2.1))*.0022;
 vec3 c=texture2D(tC,uv).rgb;float z=texture2D(tD,uv).x;float d=z>=1.?400.:-perspectiveDepthToViewZ(z,cn,cf);
 // aire: un velo azul muy suave a lo lejos (nada de gris)
 if(sub<=0.){float f=smoothstep(140.,900.,d)*.42*step(z,.9999999);c=mix(c,vec3(.36,.72,1.),f);}
 else{float f=1.-exp(-d*.052);vec3 deep=mix(vec3(.0,.30,.62),vec3(.02,.66,.86),clamp(dir.y*1.3+.62,0.,1.));c=mix(c*vec3(.72,1.02,1.10)+vec3(.0,.04,.06),deep,f);float ry=vn(vec2((dir.x+dir.z*.7)*13.+dir.y*4.+t*.25,1.))*vn(vec2((dir.x+dir.z)*31.+dir.y*8.-t*.4,4.));c+=vec3(.30,.50,.45)*smoothstep(.28,.62,ry)*clamp(.75+dir.y,0.,1.)*.55;}
 if(dome>0.){float e=abs(sub);c=mix(c,vec3(.92,1.,1.),1.-smoothstep(.012*dome,.026*dome,e));}
 c=mix(c,c*vec3(1.18,.92,.68)+vec3(.10,.03,.0),warm);
 float L=dot(c,vec3(.25,.65,.10));c=max(vec3(0.),mix(vec3(L),c,1.16));c=mix(c,vec3(1.,.98,.90),flash);
 c=pow(clamp(c,0.,1.),vec3(1./2.2));c=mix(c,c*c*(3.-2.*c),.22);gl_FragColor=vec4(c,1.);}`});PS.add(new THREE.Mesh(new THREE.PlaneGeometry(2,2),PM));
const FQ=[];
window.SHOT=s=>{const t=s.t||0,L=s.w==='lago';FI.visible=!L;LA.visible=L;resetDrops();
 cam.position.set(...s.p);cam.up.set(Math.sin(s.roll||0),Math.cos(s.roll||0),0);if(s.roll){const f=new V3(...s.l).sub(cam.position).normalize();const rt=new V3().crossVectors(f,new V3(0,1,0)).normalize();cam.up.set(0,1,0).addScaledVector(rt,Math.tan(s.roll));}else cam.up.set(0,1,0);cam.lookAt(...s.l);cam.fov=s.fov||40;cam.updateProjectionMatrix();cam.updateMatrixWorld();
 const zf=Math.min(1.25,Math.tan((s.fov||40)*PI/360)/Math.tan(PI/9));inkM.uniforms.k.value=.0027*zf;ink2.uniforms.k.value=.0013*zf;
 sky.position.copy(cam.position);CLOUDS.forEach(([c,p0])=>{c.position.copy(p0).add(cam.position).setY(p0.y);c.position.x+=t*5;});
 WU.t.value=t;WU.cp.value.copy(cam.position);WU.lago.value=L?1:0;WU.ship.value=(L||s.noShipFoam)?0:1;WU.dome.value=s.dome||0;
 WU.wake.value.set(0,0,0,0);washU.t.value=t;
 // avión
 const a=s.av;AV.visible=!!a;WASH.visible=false;if(a){AV.position.set(...a.p);AV.rotation.order='YZX';AV.rotation.set(a.r?a.r[0]:0,a.r?a.r[1]:0,a.r?a.r[2]:0);PROPS.forEach((p,i)=>p.rotation.x=(a.prop??t*47)*(i?1:-1));AV.traverse(o=>{if(o.name==='horquilla')o.visible=!a.sinH;});
  if(a.wash>0){WASH.visible=true;WASH.position.set(a.p[0],wave(a.p[0],a.p[2],t)-.05,a.p[2]);WASH.rotation.y=a.r?a.r[1]:0;washU.A.value=a.wash;const sg=Math.cos(a.r?a.r[1]:0)>0?1:-1;if(sg>0)WU.wake.value.set(a.p[0]+1.6,a.p[2]-3.3,a.p[2]+3.3,a.wash);
   for(let k=0;k<110;k++){const c=1/(.55+.5*h2(k,2)),n=Math.floor(t*c+h2(k,1)*9),u=(t*c+h2(k,1)*9)%1,sd=k%2?1:-1,z0=sd*3.3+(h2(k,n)-.5)*.8,vz=(h2(k,n+3)-.5)*4.4,vy=4+4.2*h2(k,n+5),d=u/c;const x=(1.2-d*15*(.7+.5*h2(k,n+7))),y=vy*d-7.5*d*d*1.0;if(y<-.2)continue;const z=z0+vz*d;drop([a.p[0]+sg*x,y+.1,a.p[2]+z],[-sg*12,vy-15*d,vz],(.05+.07*h2(k,n+9))*a.wash);}}}
 BO.visible=!!s.bo;if(s.bo){BO.position.set(...s.bo.p);BO.rotation.order='YXZ';BO.rotation.set(0,s.bo.ry||0,s.bo.a||0);}
 // salpicaduras + espuma en el agua
 SPL.forEach(S=>{S.m.visible=S.col.visible=false;});const F=WU.foam.value;F.forEach(f=>f.set(0,0,0,0));let nf=0;(s.spl||[]).forEach((e,i)=>{spl(i,e);if(nf<NF&&e.u>=0&&e.u<(e.F||3.2)){const q=e.u/(e.F||3.2);F[nf++].set(e.p[0],e.p[2],e.s*(.6+5.5*Math.pow(q,.6)),1-q*q);}});(s.foam||[]).forEach(f=>{if(nf<NF)F[nf++].set(...f);});
 // barco
 const sh=s.sh||{};SH.position.set(...(sh.p||[0,0,0]));SH.rotation.set(...(sh.r||[0,0,0]));DES.visible=!sh.sinDes;RED.visible=!sh.sinRed;RED.position.set(...(sh.redP||[0,0,0]));
 TOR.forEach((G,i)=>{const q=G.userData,w=t*7+i*1.9;G.rotation.order='YZX';G.rotation.set(.12*Math.sin(w*1.3),q.ry+.10*Math.sin(w),q.rx+.09*Math.sin(w*.8+1));G.position.set(-23.15+.12*Math.sin(w*.9)+.55,q.y+.05*Math.sin(w*.7),q.z);q.P.rotation.x=t*31+i;});
 hongo(s.ho);if(s.ho&&s.ho.u>0){const u=s.ho.u,p=s.ho.p;for(let k=0;k<120;k++){const th=h2(k,51)*2*PI,v=(26+50*h2(k,52)),vy=34+52*h2(k,53),y=vy*u-16*u*u;if(y<0||u>5)continue;drop([p[0]+Math.cos(th)*v*u,y,p[2]+Math.sin(th)*v*u],[Math.cos(th)*v,vy-32*u,Math.sin(th)*v],.35+.75*h2(k,54),k%3===0?'#ffd23a':k%3===1?'#ff6a14':'#ffffff');}}
 for(const g of s.gotas||[])drop(g.p,g.v||[0,1,0],g.s||.05,g.c);
 obj3(s.o3);DROPS.count=getNd();DROPS.instanceMatrix.needsUpdate=true;DROPS.instanceColor.needsUpdate=true;
 // sombra: caja que sigue a la zona que se mira
 const F0=new V3(...(s.foco||s.l)),R=s.somb||16;Object.assign(sun.shadow.camera,{left:-R,right:R,top:R,bottom:-R});sun.shadow.camera.updateProjectionMatrix();sun.position.copy(F0).addScaledVector(SUND,120);sun.target.position.copy(F0);sun.target.updateMatrixWorld();
 r.setRenderTarget(RT);r.render(scene,cam);r.setRenderTarget(null);
 PU.t.value=t;PU.cp.value.copy(cam.position);PU.iv.value.copy(cam.projectionMatrix).premultiply(new THREE.Matrix4()).multiply(cam.matrixWorldInverse).invert();PU.dome.value=s.dome||0;PU.flash.value=0;PU.warm.value=s.warm||0;
 let depth=null;if(s.depth){r.render(DS,GC);depth=r.domElement.toDataURL('image/png');}r.render(PS,GC);
 return {img:r.domElement.toDataURL('image/jpeg',.93),depth,sun:SUND.toArray(),cam:{m:cam.matrixWorldInverse.toArray(),pr:cam.projectionMatrix.toArray()}};};
window.HGT=(x,z)=>FI.visible?6:hL(x,z);
const cnt=[0,0];scene.traverse(o=>{if(o.isMesh){cnt[0]++;const g=o.geometry;cnt[1]+=((g.index?g.index.count:g.attributes.position.count)/3)*(o.isInstancedMesh?o.count:1);}});console.log('mallas',cnt[0],'triángulos',Math.round(cnt[1]));
window.DONE=true;
