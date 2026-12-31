// escenario110.js — LA CALLE DEL PIN. UN solo mundo, 1 unidad = 1 m. La cámara está casi siempre en +z mirando a −z.
//   CASA BLANCA fachada z 0, x −5…5 (PORCHE x 5…8,4) · JARDÍN z 0…10 · VALLA z 10 · ACERA z 10,5…14 · CALZADA z 14…21 · ACERA DE ENFRENTE z 21…24,5
//   MANSIÓN MORADA x 11…25, fachada z −3, terraza a y 4,6 · BANCO CON CAJERO x −26…−13, fachada z 7 · casas de vecinos detrás y enfrente
// JARDÍN DEL RICO x 10,6…22, z 0…10: trono de oro (trono {p,ry}), coche, fuente con su estatua, reja (hide ['reja'] para verlo desde la acera)
// CLAVES del estado: todas en ../CLAVES_ESCENARIO.md (cero, pintado, tarjeta, fiesta 1 o {pisc,barb,sofa,luces}, munecas 0..1, cocina, tarjetas, obra, camion, fuegos, cajeroTxt…)
import {ayudas} from './ayudas110.js';
import {txt,std,suelo110,hoja,MK} from './acabado110.js';
import {coche} from './coche110.js';
import {trono} from './trono110.js';
import {estatua} from './estatua110.js';
import {munecas} from './munecas110.js';
import {fachada,DX} from './casa110.js';
import {banco} from './cajero110.js';
import {camion} from './camion110.js';
import {fuegos} from './fuegos110.js';
const S=(a,b,x)=>{const t=Math.max(0,Math.min(1,(x-a)/(b-a)));return t*t*(3-2*t);},P2=Math.PI*2;
const suelo=(x,z)=>(z>14&&z<21)?-.13:0;
window.SUELO=suelo;
export function construir(E){
 const {THREE:T3,scene,MAT,GRAD,tex}=E,Y=ayudas(E),{V,G,PI,RAD,rn,mez,mancha,grieta,veta,ladrT,losaT,tabla6,mader6,yesoT,OBJ,r7,r7a,mat,plano}=Y;
 const L=(c,x={})=>Object.assign({color:c},x),cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));G.RIN.value=0;G.dentro=0;G.suelo=suelo;
 const hs=(x,y)=>{const q=Math.sin(x*127.1+y*311.7)*43758.5453;return q-Math.floor(q);},rui=(x,y)=>{const i=Math.floor(x),j=Math.floor(y),a=x-i,b=y-j,u=a*a*(3-2*a),v=b*b*(3-2*b);return (hs(i,j)*(1-u)+hs(i+1,j)*u)*(1-v)+(hs(i,j+1)*(1-u)+hs(i+1,j+1)*u)*v;};
 const _m=new T3.Matrix4(),_q=new T3.Quaternion(),lot=(nom,g,m,L,o={})=>{const out=[],mk=(ge,ma,n2,sh)=>{const q=new T3.InstancedMesh(ge,ma,L.length);q.name=n2;L.forEach(([p,r,s,c],i)=>{_m.compose(V(...p),_q.setFromEuler(new T3.Euler(...r)),Array.isArray(s)?V(...s):V(s,s,s));q.setMatrixAt(i,_m);if(c&&ma===m)q.setColorAt(i,new T3.Color(c));});q.castShadow=sh;q.receiveShadow=sh||!!o.rec;q.computeBoundingSphere();(o.par||scene).add(q);out.push(q);return q;};if(L.length){mk(g,m,nom,o.sh!==0);if(0)mk(g,inkDe({color:o.ink},o.fina),nom+'_t',false);}return out;};G.lot=lot;
 const ico=(r,d,x,y,z,sy=1)=>{const g=new T3.IcosahedronGeometry(r,d);const p=g.attributes.position;for(let i=0;i<p.count;i++){const a=p.getX(i)/r,b=p.getY(i)/r,c=p.getZ(i)/r,k=1+.07*Math.sin(a*5+x*3)+.07*Math.sin(b*6+c*4+z*5);p.setXYZ(i,x+a*r*k,y+b*r*k*sy,z+c*r*k);}g.userData.b=[x,y,z,r];return g;};
 const junta=(L,cen)=>{let n=0;L=L.map(g=>{if(!g.index)return g;const q=g.toNonIndexed();q.userData=g.userData;return q;});for(const g of L)n+=g.attributes.position.count;const P=new Float32Array(n*3),N=new Float32Array(n*3),U=new Float32Array(n*2),C=new Float32Array(n*3);let k=0,y0=1e9,y1=-1e9;for(const g of L){const p=g.attributes.position;for(let i=0;i<p.count;i++){y0=Math.min(y0,p.getY(i));y1=Math.max(y1,p.getY(i));}}for(const g of L){const p=g.attributes.position,uv=g.userData.uv?g.attributes.uv:null;for(let i=0;i<p.count;i++,k++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),v=V(x-cen[0],(y-cen[1])*1.1,z-cen[2]).normalize(),bb=g.userData.b;if(bb){const u=V(x-bb[0],y-bb[1],z-bb[2]).normalize();v.multiplyScalar(.45).addScaledVector(u,.75).normalize();};P.set([x,y,z],k*3);N.set([v.x,v.y,v.z],k*3);if(uv)U.set([uv.getX(i),uv.getY(i)],k*2);else U.set([(x+z*.7)*.55,(y+z*.35)*.55],k*2);let q=.60+.42*(y-y0)/(y1-y0);if(bb)q*=.62+.44*cl((y-bb[1])/bb[3]*.62+.5);C.set([q,q,q*.97],k*3);}}const g=new T3.BufferGeometry();g.setAttribute('position',new T3.BufferAttribute(P,3));g.setAttribute('normal',new T3.BufferAttribute(N,3));g.setAttribute('uv',new T3.BufferAttribute(U,2));g.setAttribute('color',new T3.BufferAttribute(C,3));return g;};
 const planoS=(s,x,y,z,a,b,c)=>{const g=new T3.PlaneGeometry(s,s);g.rotateZ(c);g.rotateX(a);g.rotateY(b);g.translate(x,y,z);g.userData.uv=1;return g;};
 const planoN=(s,x,y,z,n)=>{const g=new T3.PlaneGeometry(s,s);g.rotateZ(r7()*6.3);g.applyQuaternion(new T3.Quaternion().setFromUnitVectors(V(0,0,1),V(...n).normalize()));g.translate(x,y,z);g.userData.uv=1;return g;};
 const arbol=(B,nc,sc,dt=1)=>{const bl=junta(B.map(b=>ico(b[3]*.70,dt,b[0],b[1],b[2],b[4]||.86)),[0,sc,0]),ho=[];for(let i=0;i<nc;i++){const b=B[i%B.length],a=r7()*6.3,e=r7a(-.55,1.3),r=b[3]*(.62+.38*r7());const nx=Math.cos(a)*Math.cos(e),ny=Math.sin(e),nz=Math.sin(a)*Math.cos(e),j=i%5?.55:.95,q=planoN(b[3]*r7a(.70,1.02),b[0]+r*nx,b[1]+r*ny*.86,b[2]+r*nz,[nx+r7a(-j,j),ny+r7a(-.35,j),nz+r7a(-j,j)]);q.userData.b=b;ho.push(q);}return [bl,junta(ho,[0,sc,0])];};
 const troncoG=(P,r0,r1,seg=9)=>{const g=new T3.TubeGeometry(new T3.CatmullRomCurve3(P.map(p=>V(...p))),seg,1,7),p=g.attributes.position,c=new T3.CatmullRomCurve3(P.map(p=>V(...p)));for(let i=0;i<=seg;i++){const q=c.getPointAt(i/seg),r=r0+(r1-r0)*Math.pow(i/seg,.6);for(let j=0;j<=7;j++){const k=i*8+j,w=1+.22*Math.sin(j*2.7+i*1.1);p.setXYZ(k,q.x+(p.getX(k)-q.x)*r*w,q.y+(p.getY(k)-q.y)*r*w,q.z+(p.getZ(k)-q.z)*r*w);}}g.computeVertexNormals();return g;};
 const hM=(n,c,b)=>[varHoj(std({color:b,vertexColors:true,roughness:.9})),hoja(std({map:txt(n,1,1),color:c,vertexColors:true,alphaTest:.42,side:T3.DoubleSide,roughness:.55}),{luz:.60})],varHoj=m=>hoja(m,{luz:.15}),HO=hM('olivo','#f4ffe8','#5d7a3c'),HE=hM('encina','#e8ffd0','#2c5c1a'),CI=hoja(std({map:txt('encina',1,0),color:'#4f8a4a',vertexColors:true,roughness:.8}),{luz:.2});
 const cal=(b,o,rep=.22)=>yesoT(b,o,rep,0);
 Object.assign(MAT,{
  casa:{map:cal('#fff6e6','#efe0c6')},casaS:{map:cal('#f6ead2','#dcc8a6')},zoca:{map:ladrT({b:['#d9b48a','#e6c49a','#cda478'],j:'#a98660',f:4,c:3,irr:1,rep:.5,ma:.12,gr:1})},
  tejA:{color:0xe8793a},tejB:{color:0xd8622a},tejC:{color:0xf29a55},ver:{color:0x1f9a5c},verO:{color:0x14693f},verC:{color:0x47c084},
  roj:{color:0xe3242f},mans:{color:0x8a2be8},rojO:{color:0xb9141f},bla:{color:0xffffff},blaS:{color:0xe9e4f0},tejN:{color:0x4a5a7a},tejN2:{color:0x5d7096},
  cri6:{color:0x8fd4f2,emissive:0x1d4a70,emissiveIntensity:.25},cort:{color:0xfff0c8},valla:{color:0xffffff},pos1:{map:mader6(['#b8743c','#8a5226','#d49a5c'],1,.6)},
  asf1:{map:txt('asfalto',.30)},ace:{map:losaT('#e8e0d4','#dcd2c4','#b3a898',4,.5,{rota:.02})},bor:{color:0xcfc8c0},pinz:{color:0xe0a860},cuer:{color:0xf3e2bc},
  am1:{color:0xffd23c},am2:{map:cal('#ffc93a','#e8a820')},az1:{map:cal('#4fb6f0','#2f94d4')},ros1:{map:cal('#ff9ec0','#e87aa2')},men1:{map:cal('#6fdcb4','#48b890')},lil1:{map:cal('#b99af0','#9676d6')},nar1:{map:cal('#ffa04a','#e8802a')},
  banc:{map:cal('#dfe8f4','#b8c6da')},bancA:{color:0x1f5fd0},bancO:{color:0x123a86},ace2:{color:0xc4ccd8},ace3:{color:0x7d8798},pant:{color:0x0f2a5a,emissive:0x2f7fe8,emissiveIntensity:1.0},neg1:{color:0x23212c},tro:{map:mader6(['#a8764a','#7c5230','#c69a68'],1,.5)},
  sof1:{color:0xff8a2a},sof2:{color:0xd86410},pis1:{color:0x2fb4ff},pis2:{color:0xffe04a},pis3:{color:0xff5a7a},agu1:{color:0x7fe4ff},bar1:{color:0x2a2a34},bra1:{color:0xff6a1a,emissive:0xff4a00,emissiveIntensity:1.4},car1:{color:0xa04a22},man1:{color:0xffffff},
  flA:{color:0xff4f7a},flB:{color:0xffc93a},flC:{color:0xa45cff},tie1:{color:0x7a4a2c},bomb:{color:0xffe9a0,emissive:0xffc040,emissiveIntensity:0},far1:{color:0x2b2f3f},ora:{color:0xffc93a}});
 // ================= SUELO: césped de verdad, asfalto y aceras =================
 const enC=(x,z)=>x>-5.3&&x<8.8&&z>-14&&z<.15||x>8.7&&x<22.6&&z<-2.8&&z>-16||x<-12.6&&x>-26.6&&z>-6&&z<10.4,cam_=(x,z)=>z>.2&&z<10.2&&Math.abs(x-DX)<.86;
 const verde=(x,z,m=0)=>{if(m&&x>8.9&&z>-2&&z<10.6)return 1;if(z>9.95&&z<25)return 0;if(enC(x,z)||cam_(x,z)||Math.hypot(x-13.2,z-8)<1.95||(x>9.8&&x<14.95&&z<7.5)||Math.hypot(x-16.4,z-4.0)<1.95)return 0;return .85+.3*rui(x*.4,z*.4);};
 const mk=(()=>{const c=document.createElement('canvas');c.width=1112;c.height=280;const g=c.getContext('2d'),im=g.createImageData(1112,280),D=im.data;for(let j=0;j<280;j++)for(let i=0;i<1112;i++){const x=MK.x0+(i+.5)/4,z=MK.z0+(j+.5)/4,k=(j*1112+i)*4;D[k]=255*cl(z>9.8&&z<10.7?1:verde(x,z,1));D[k+1]=0;D[k+2]=0;D[k+3]=255;}g.putImageData(im,0,0);const t=new T3.CanvasTexture(c);t.colorSpace=T3.NoColorSpace;t.anisotropy=8;return t;})();
 {const ms=suelo110(std({color:0x7fb53a,roughness:1}),mk);for(const [a,b] of [[-700,10.42],[24.4,700]]){const m=new T3.Mesh(new T3.PlaneGeometry(1400,b-a,1,1).rotateX(-PI/2),ms);m.position.set(0,-.012,(a+b)/2);m.name='suelo';m.receiveShadow=true;scene.add(m);}
  const o=OBJ('calle',0);o.caja([0,-.20,17.5],[260,.14,7],'asf1');for(const z of [12.15,22.75])o.caja([0,-.09,z],[260,.20,z<20?3.5:3.4],'ace');for(const z of [13.93,21.07])o.box([0,-.10,z],[260,.24,.24],'bor',undefined,.04);for(let x=-90;x<90;x+=4.2)o.caja([x,-.128,17.5],[2.1,.01,.17],'bla');
  for(let i=0;i<7;i++)o.caja([-10+0*i,-.127,14.5+i*.98],[3.2,.01,.5],'bla');o.fin();}
 // camino de losas del jardín a la puerta
 {const o=OBJ('losas',0);for(let z=1.86;z<10.3;z+=.92){const x=DX;o.box([x+r7a(-.05,.05),.012,z],[1.46,.07,.80],'ace',[0,r7a(-.06,.06),0],.03);}o.fin();}
 {const br=(nb,al,an,cu,ab)=>{const P=[],C=[],I=[],N=[];for(let b=0;b<nb;b++){const a=b*2.4+.3,r0=ab*Math.sqrt((b+.5)/nb),l=al*(.55+.45*hs(b,3)),x0=r0*Math.cos(a*1.7),z0=r0*Math.sin(a*1.7),dx=Math.cos(a),dz=Math.sin(a),o=P.length/3;for(let k=0;k<3;k++){const u=k/2,y=l*u*(1-.16*u),d=cu*l*u*u,w=an*(1-.35*u),c=.42+.72*u;for(const s of k<2?[-1,1]:[0]){P.push(x0+dx*d-dz*w*s,y,z0+dz*d+dx*w*s);C.push(c*(.92+.10*u),c,c*(.80-.18*u));N.push(dx*.25,1,dz*.25);}}I.push(o,o+1,o+2,o+1,o+3,o+2,o+2,o+3,o+4);}const g=new T3.BufferGeometry();g.setAttribute('position',new T3.Float32BufferAttribute(P,3));g.setAttribute('color',new T3.Float32BufferAttribute(C,3));g.setAttribute('normal',new T3.Float32BufferAttribute(N,3));g.setIndex(I);return g;};
  const M=hoja(std({color:0xffffff,vertexColors:true,side:T3.DoubleSide,roughness:.62}),{viento:.10,luz:.40}),GA=br(14,.17,.0095,.55,.14),GB=br(7,.17,.018,.6,.16),HIE=[],col=new T3.Color(),TA=5;
  for(let X=-30;X<30;X+=TA)for(let Z=-20;Z<10;Z+=TA){const H=[[],[]],pr=(n,k)=>{for(let i=0;i<n;i++){const x=X+r7()*TA,z=Z+r7()*TA;if(verde(x,z)<.5)continue;let e=1;for(const [a,b] of [[.12,0],[-.12,0],[0,.12]])if(verde(x+a,z+b)<.5)e=.6;H[k].push([x,z,(.7+.6*r7())*e]);}};pr(Z<0?200:620,0);pr(Z<0?160:260,1);
   H.forEach((l,k)=>{if(!l.length)return;const q=new T3.InstancedMesh([GA,GB][k],M,l.length);q.name='hierba';l.forEach(([x,z,s],i)=>{_m.compose(V(x,-.012,z),_q.setFromEuler(new T3.Euler(0,r7()*6.3,0)),V(s,s,s));q.setMatrixAt(i,_m);const t=rui(x*.35,z*.35),a=r7();q.setColorAt(i,col.setHSL(.255+.045*t+.02*(a-.5),.72,.29+.13*a));});q.receiveShadow=true;q.castShadow=false;q.computeBoundingSphere();scene.add(q);HIE.push([q,X+TA/2,Z+TA/2,k?70:32]);});}
  G.hierba=c=>{for(const [q,x,z,d] of HIE)q.visible=Math.hypot(x-c.x,z-c.z)<d+3;};}
 // ================= PIEZAS DE CASA =================
 // tejado a dos aguas con la cumbrera a lo largo de z (hastial hacia la calle): tejas en hileras
 const tejado=(o,cx,y,z0,z1,w,h,A='tejA',B='tejB',paso=.42)=>{const a=Math.atan2(h,w/2),La=Math.hypot(w/2,h)+.55,n=Math.round((z1-z0)/paso);for(const s of [-1,1]){const mx=cx+s*(La/2)*Math.cos(a),my=y+h-(La/2)*Math.sin(a);o.box([mx,my,(z0+z1)/2],[La,.16,z1-z0],B,[0,0,-s*a],.03);for(let i=0;i<n;i++){const z=z0+(i+.5)*(z1-z0)/n;o.cyl([cx+s*.05,y+h+.10,z],[cx+s*La*Math.cos(a),y+h+.10-La*Math.sin(a),z],.13,i%3===1?'tejC':A,.14,8);}}
   o.cyl([cx,y+h+.18,z0-.06],[cx,y+h+.18,z1+.06],.19,A,.19,10);};
 // ventana con marco, cristal, cortina y contraventanas. Mira a +z
 const ventana=(o,x,y,z,w,h,c='ver',cv=1,c2='verO')=>{o.box([x,y,z+.03],[w+.24,h+.24,.12],'bla',undefined,.03);o.caja([x,y,z+.085],[w,h,.04],'cri6');for(const s of [-1,1])o.pris([[0,0],[s*w*.17,0],[s*w*.13,h*.3],[s*w*.20,h*.96],[0,h*.96]],.03,[x-s*w*.5,y-h*.48,z+.115],'cort');o.box([x,y,z+.13],[.07,h,.06],'bla');o.box([x,y,z+.13],[w,.07,.06],'bla');o.box([x,y-h/2-.17,z+.14],[w+.5,.13,.34],'bla',undefined,.03);
   if(cv)for(const s of [-1,1]){const X=x+s*(w/2+.14+w*.24);o.box([X,y,z+.07],[w*.46,h+.16,.09],c,undefined,.02);for(let i=0;i<Math.floor(h/.17);i++)o.box([X,y-h/2+.14+i*.17,z+.125],[w*.36,.10,.04],i%2?c:c2,[.35,0,0],.01);}};
 const maceta=(o,x,y,z,k=1,fl='flA')=>{o.torno([[0,0],[.17*k,0],[.24*k,.30*k],[.27*k,.30*k],[.27*k,.38*k],[0,.38*k]],[x,y,z],'tejB');for(let i=0;i<9;i++){const a=i*2.4,r=.20*k*Math.sqrt(i/9);o.ell([x+r*Math.cos(a),y+(.50+.12*Math.sin(i*3))*k,z+r*Math.sin(a)],[.13*k,.12*k,.13*k],i%2?'ver':'verC',[0,0,0],8);}for(let i=0;i<8;i++){const a=i*2.4+1,r=.24*k*Math.sqrt((i+1)/9);o.ell([x+r*Math.cos(a),y+(.66+.08*Math.sin(i*5))*k,z+r*Math.sin(a)+.03],[.075*k,.07*k,.075*k],i%3?fl:'flB',[0,0,0],8);}};
 // ================= LA CASA BLANCA =================
 {const o=OBJ('casa',2);const EA=8.7,PK=12.3;
  o.pris([[-5,0],[5,0],[5,EA],[0,PK-.12],[-5,EA]],11,[0,0,-5.5],'casa');o.box([0,.30,0],[10.14,.62,.16],'zoca',undefined,.03);
  tejado(o,0,EA-.02,-11.4,.62,10,PK-EA);for(const s of [-1,1]){const a=Math.atan2(PK-EA,5),La=Math.hypot(5,PK-EA)+.6;o.box([s*(La/2)*Math.cos(a),PK-.06-(La/2)*Math.sin(a),.60],[La,.34,.12],'bla',[0,0,-s*a],.03);}
  o.cyl([0,10.35,.02],[0,10.35,.14],.62,'bla',.62,28);o.cyl([0,10.35,.10],[0,10.35,.17],.48,'cri6',.48,28);o.box([0,10.35,.18],[.07,.96,.05],'bla');o.box([0,10.35,.18],[.96,.07,.05],'bla');
  // chimenea
  o.box([-2.9,11.4,-5],[1.0,2.6,1.0],'casa');o.box([-2.9,12.75,-5],[1.25,.22,1.25],'tejB');
  // porche con la puerta: x 5…8,4
  o.fin();const gv=new T3.Group();gv.position.set(5.0,0,-3.4);gv.rotation.y=PI/2;scene.add(gv);const ol=OBJ('ventL',2);ventana(ol,0,6.3,0,1.5,1.7);ol.fin(null,gv);}
 {const o=OBJ('porche',2);
  o.caja([6.7,1.75,-2.2],[3.4,3.5,4.4],'casaS');o.box([6.7,.10,1.0],[3.5,.20,2.1],'ace',undefined,.03);for(const x of [5.35,8.15])o.box([x,1.75,1.75],[.22,3.4,.22],'bla');
  o.box([6.7,3.62,.55],[3.9,.18,3.2],'tejB',[.16,0,0],.03);for(let i=0;i<9;i++){const x=4.95+i*.44;o.cyl([x,3.98,-1.0],[x,3.45,2.2],.12,i%3===1?'tejC':'tejA',.13,8);}
  ventana(o,6.7,1.85,0,1.05,1.45,'ver',1);maceta(o,5.62,.2,.75,1.15);maceta(o,7.85,.2,.7,1.0,'flC');
  o.fin();}
 {const o=OBJ('viga',2);
  // viga con polea en el alero, de donde cuelga el pintor
  o.box([3.72,9.75,.35],[.24,.24,1.9],'pos1',undefined,.03);o.cyl([3.62,9.52,1.05],[3.82,9.52,1.05],.20,'ace3',.20,18);o.fin();}
 // ================= LA PINTADA: PIN 2580, a trazos, con goterones =================
 const FW=10,FH=8.7,PX=205,CW=Math.round(FW*PX),CH=Math.round(FH*PX);
 // trazos en metros de la fachada (x −5…5, y 0…8,7). Cada letra: lista de curvas
 const cur=(P,n=26)=>{const c=new T3.CatmullRomCurve3(P.map(([x,y])=>V(x,y,0)),false,'centripetal');return c.getPoints(P.length*n).map(p=>[p.x,p.y]);},rec=P=>{const R=[];for(let i=1;i<P.length;i++)for(let k=0;k<=24;k++)R.push([P[i-1][0]+(P[i][0]-P[i-1][0])*k/24,P[i-1][1]+(P[i][1]-P[i-1][1])*k/24]);return R;};
 const y0=1.02,y1=4.12,Y0=5.08,Y1=8.02;
 const oval=(cx,cy,a,b,s0,s1)=>[...Array(90)].map((_,i)=>{const t=s0+(s1-s0)*i/89;return [cx+a*Math.cos(t),cy+b*Math.sin(t)];});
 const TR=[rec([[-3.55,Y1],[-3.62,Y0]]),cur([[-3.55,Y1-.02],[-2.35,Y1+.02],[-1.62,Y1-.85],[-2.35,Y1-1.72],[-3.5,Y1-1.70]]),rec([[-.28,Y1+.02],[-.20,Y0-.02]]),rec([[1.35,Y0],[1.28,Y1]]),rec([[1.30,Y1],[3.45,Y0+.02]]),rec([[3.48,Y0-.02],[3.40,Y1+.02]]),
  cur([[-4.42,y1-.72],[-3.95,y1-.06],[-3.05,y1-.10],[-2.72,y1-.95],[-3.35,y1-1.85],[-4.45,y0+.05]]),rec([[-4.45,y0+.02],[-2.62,y0-.02]]),
  rec([[-.38,y1-.02],[-1.90,y1]]),rec([[-1.92,y1],[-2.02,y1-1.40]]),cur([[-2.0,y1-1.35],[-1.15,y1-1.22],[-.40,y1-1.85],[-.62,y0+.32],[-1.30,y0-.03],[-2.08,y0+.30]]),
  oval(1.16,y1-.72,.66,.70,PI*.5,PI*2.5),oval(1.14,y0+.84,.82,.86,PI*.5,PI*2.5),oval(3.52,(y0+y1)/2,.92,1.60,PI*.42,PI*2.45)];
 const LAR=TR.map(P=>P.slice(1).reduce((a,p,i)=>a+Math.hypot(p[0]-P[i][0],p[1]-P[i][1]),0)),TOT=LAR.reduce((a,b)=>a+b,0);G.TRZ=TR;
 const cv=document.createElement('canvas');cv.width=CW;cv.height=CH;const cg=cv.getContext('2d'),bv=document.createElement('canvas');bv.width=CW>>1;bv.height=CH>>1;const bg=bv.getContext('2d');
 const pT=new T3.CanvasTexture(cv);pT.colorSpace=T3.SRGBColorSpace;pT.anisotropy=8;const bT=new T3.CanvasTexture(bv);bT.anisotropy=8;
 const pM=new T3.MeshPhysicalMaterial({map:pT,bumpMap:bT,bumpScale:5,transparent:false,alphaTest:.5,roughness:.30,clearcoat:.9,clearcoatRoughness:.10});const pin=new T3.Mesh(new T3.PlaneGeometry(FW,FH),pM);pin.position.set(0,FH/2,.022);pin.name='pinta';pin.receiveShadow=true;scene.add(pin);
 let UV=-1;const X=x=>(x+5)*PX,YY=y=>(FH-y)*PX,GR=.64;   // GR = ancho de la brocha en metros
 G.pinta=u=>{u=cl(u);if(Math.abs(u-UV)<1e-4)return;UV=u;cg.clearRect(0,0,CW,CH);let q=u*TOT,sd=1;const az=k=>{const v=Math.sin(k*127.1+3.7)*43758.5453;return v-Math.floor(v);};G.punta=null;
  TR.forEach((P,j)=>{if(q<=0)return;const l=LAR[j];let n=P.length;if(q<l){let a=0;for(n=1;n<P.length;n++){a+=Math.hypot(P[n][0]-P[n-1][0],P[n][1]-P[n-1][1]);if(a>=q)break;}}const Q=P.slice(0,n+(q<l?1:0));const ent=q>=l;q-=l;G.punta=Q[Q.length-1];cg.lineCap=cg.lineJoin='round';
   const nor=i=>{const a=Q[Math.max(0,i-1)],b=Q[Math.min(Q.length-1,i+1)],d=Math.hypot(b[0]-a[0],b[1]-a[1])||1;return [-(b[1]-a[1])/d,(b[0]-a[0])/d];};
   // cuerpo del brochazo: muchas cerdas; las de los bordes salen antes o después (extremos rasgados)
   const M=34;for(let k=0;k<M;k++){const e=(k/(M-1)-.5)*2,o=e*GR*.5,w=GR/M*2.1,bo=Math.abs(e)>.82,i0=Math.floor(az(j*7+k)*(bo?6:3)),i1=Q.length-Math.floor(az(j*11+k+50)*(bo?7:4));if(i1-i0<2)continue;cg.strokeStyle=['#8a2be8','#8126dc','#9436f0','#7a22d2'][Math.floor(az(k+j*3)*4)];cg.lineWidth=w*PX;cg.beginPath();for(let i=i0;i<i1;i++){const [nx,ny]=nor(i),t=o+.012*Math.sin(i*.35+k),x=X(Q[i][0]+nx*t),y=YY(Q[i][1]+ny*t);i===i0?cg.moveTo(x,y):cg.lineTo(x,y);}cg.stroke();}
   cg.globalAlpha=.40;for(let k=0;k<11;k++){const o=(az(k+j*9)-.5)*GR*.86,i0=Math.floor(az(k*3+j)*Q.length*.6),i1=Math.min(Q.length,i0+Math.floor(Q.length*(.2+.4*az(k+j))));cg.strokeStyle=k%2?'#bd8aff':'#5512a4';cg.lineWidth=(k%2?.018:.022)*PX;cg.beginPath();for(let i=i0;i<i1;i++){const [nx,ny]=nor(i),x=X(Q[i][0]+nx*o),y=YY(Q[i][1]+ny*o);i===i0?cg.moveTo(x,y):cg.lineTo(x,y);}cg.stroke();}cg.globalAlpha=1;
   // goterones que resbalan por la pared
   const D=Math.round(l*(1.7));for(let k=0;k<D;k++){const f=(k+.3+.5*az(k+j*17))/D,i=Math.floor(f*(P.length-1));if(i>=Q.length-2)continue;const [x,y]=Q[i],[nx,ny]=nor(i),baj=GR*.5*Math.abs(ny)+.10,la=(.16+1.05*Math.pow(az(k*5+j*3+1),2.0))*(ent?1:.35+.65*(1-i/Q.length)),w=.055+.055*az(k+j),x2=X(x+(az(k*9+j)-.5)*GR*.5*Math.abs(ny)),yb=YY(y)+(baj-.18)*PX,yf=yb+la*PX;cg.strokeStyle='#8126dc';cg.lineWidth=w*PX;cg.beginPath();cg.moveTo(x2,yb);cg.lineTo(x2,yf);cg.stroke();cg.fillStyle='#8a2be8';cg.beginPath();cg.ellipse(x2,yf,w*.78*PX,w*1.15*PX,0,0,7);cg.fill();cg.strokeStyle='rgba(214,180,255,.75)';cg.lineWidth=.014*PX;cg.beginPath();cg.moveTo(x2-w*.24*PX,yb+.2*PX);cg.lineTo(x2-w*.24*PX,yf);cg.stroke();}
   // salpicaduras alrededor
   for(let k=0;k<l*5;k++){const i=Math.floor(az(k*2+j*5)*(Q.length-1)),[x,y]=Q[i],a=az(k+j*31)*6.3,r=GR*.5+.05+.42*Math.pow(az(k*7+j),1.6),s=.012+.040*Math.pow(az(k*3+j*2),3);cg.fillStyle='#8a2be8';cg.beginPath();cg.ellipse(X(x+r*Math.cos(a)),YY(y+r*Math.sin(a)),s*PX,s*1.25*PX,0,0,7);cg.fill();}});
  // chorretón al zócalo
  bg.setTransform(1,0,0,1,0,0);bg.fillStyle='#000';bg.fillRect(0,0,bv.width,bv.height);bg.filter='blur(7px) grayscale(1) brightness(1.9)';bg.drawImage(cv,0,0,bv.width,bv.height);bg.filter='none';pT.needsUpdate=true;bT.needsUpdate=true;};
 fachada({OBJ,MAT,mat,pT,FW,FH});
 // ================= VALLA, CORDEL Y TARJETA =================
 const CX=[-.98,1.98],CZ=10.1,CK=13.45;
 {const o=OBJ('valla',2),pue=[DX-.95,DX+.95];for(let x=-10.4;x<10.6;x+=.30){if(x>pue[0]&&x<pue[1])continue;o.pris([[-.10,0],[.10,0],[.10,.86],[0,1.02],[-.10,.86]],.06,[x,0,CZ],'valla');}for(const [a,b] of [[-10.5,pue[0]],[pue[1],10.5]])for(const y of [.28,.68])o.box([(a+b)/2,y,CZ-.06],[b-a,.10,.05],'valla',undefined,.01);o.cyl([DX-1.42,0,CZ+.16],[DX-1.42,1.12,CZ+.16],.05,'pos1',.05,8);o.box([DX-1.42,1.22,CZ+.16],[.30,.24,.52],'am1',undefined,.02);o.cyl([DX-1.42,1.33,CZ-.10],[DX-1.42,1.33,CZ+.42],.15,'am1',.15,20);o.box([DX-1.25,1.42,CZ+.22],[.02,.22,.05],'roj');for(const x of [-10.5,pue[0],pue[1],10.5]){o.box([x,.62,CZ],[.17,1.24,.17],'valla');o.ell([x,1.30,CZ],[.12,.12,.12],'valla');}o.fin();
  const c=OBJ('cordel',2);for(const x of CX){c.box([x,.86,CK],[.10,1.72,.10],'pos1',undefined,.02);c.ell([x,1.74,CK],[.085,.07,.085],'pos1');}c.tubo([...Array(13)].map((_,i)=>{const u=i/12;return [CX[0]+(CX[1]-CX[0])*u,1.64-.12*Math.sin(PI*u),CK+.02];}),.018,'cuer',40);c.fin();}
 const tarT=tex(1024,646,(g,w,h)=>{const q=g.createLinearGradient(0,0,w,h);q.addColorStop(0,'#2f8cff');q.addColorStop(.55,'#1f5fe0');q.addColorStop(1,'#3a2fc0');g.fillStyle=q;g.fillRect(0,0,w,h);g.fillStyle='rgba(255,255,255,.10)';for(const [x,y,r] of [[880,60,330],[940,600,240]]){g.beginPath();g.arc(x,y,r,0,7);g.fill();}g.fillStyle='#ffd24a';g.beginPath();g.roundRect(78,210,170,130,22);g.fill();g.strokeStyle='#a87a10';g.lineWidth=7;g.beginPath();g.moveTo(78,252);g.lineTo(140,252);g.moveTo(78,298);g.lineTo(140,298);g.moveTo(186,252);g.lineTo(248,252);g.moveTo(186,298);g.lineTo(248,298);g.moveTo(140,210);g.lineTo(140,340);g.moveTo(186,210);g.lineTo(186,340);g.stroke();
   g.fillStyle='#fff';g.font='900 96px Inter, Arial Black, sans-serif';g.textBaseline='middle';g.fillText('BANCO',76,112);g.font='900 82px Inter, Arial Black, sans-serif';g.fillText('4417 9032 6158 7204',76,436,880);g.fillStyle='#dfeaff';g.font='800 50px Inter, Arial, sans-serif';g.fillText('CADUCA 12/29',76,556);g.strokeStyle='#ffd24a';g.lineWidth=15;g.lineCap='round';for(const q of [30,62,94]){g.beginPath();g.arc(850,112,q,-.75,.75);g.stroke();}},1);
 {const gr=new T3.Group(),w=.86,h=.54,r=.045,sh=new T3.Shape();sh.moveTo(-w/2+r,-h/2);sh.lineTo(w/2-r,-h/2);sh.quadraticCurveTo(w/2,-h/2,w/2,-h/2+r);sh.lineTo(w/2,h/2-r);sh.quadraticCurveTo(w/2,h/2,w/2-r,h/2);sh.lineTo(-w/2+r,h/2);sh.quadraticCurveTo(-w/2,h/2,-w/2,h/2-r);sh.lineTo(-w/2,-h/2+r);sh.quadraticCurveTo(-w/2,-h/2,-w/2+r,-h/2);
  const g=new T3.ExtrudeGeometry(sh,{depth:.022,bevelEnabled:false,curveSegments:8});g.translate(0,0,-.011);const p=g.attributes.position,uv=g.attributes.uv;for(let i=0;i<p.count;i++)uv.setXY(i,p.getX(i)/w+.5,p.getY(i)/h+.5);tarT.wrapS=tarT.wrapT=T3.ClampToEdgeWrapping;const m=new T3.Mesh(g,[new T3.MeshPhysicalMaterial({map:tarT,roughness:.30,clearcoat:1,clearcoatRoughness:.08}),std({color:0xeaf2ff,roughness:.4})]);m.castShadow=true;m.position.y=-h/2-.03;m.name='tarjeta';gr.add(m);
  const o=OBJ('pinza',2);for(const s of [-1,1])o.box([0,.015,s*.032],[.085,.24,.030],'pinz',[s*.10,0,0],.01);o.tor([0,.03,0],.032,.012,'ace3',[0,PI/2,0]);o.fin(null,gr);gr.name='tarjeta';scene.add(gr);G.tarj=gr;}
 // ================= LA MANSIÓN MORADA (la pista) =================
 {const o=OBJ('mansion',2),mx=15.5,w=13,zf=-3.2;o.caja([mx,5.0,zf-5],[w,10,10],'mans');o.box([mx,.35,zf],[w+.3,.75,.3],'blaS');o.box([mx,4.72,zf+1.5],[w+.6,.30,3.4],'bla',undefined,.04);o.box([mx,10.05,zf-4.9],[w+.9,.42,11],'bla',undefined,.05);o.box([mx,4.55,zf+.05],[w+.12,.26,.2],'bla');
  o.pris([[-w/2-.4,0],[w/2+.4,0],[w/2-2.4,2.7],[-w/2+2.4,2.7]],9.6,[mx,10.2,zf-5],'tejN');for(let i=0;i<9;i++)o.box([mx,10.42+i*.29,zf-.13-0*i],[w+.7-i*.55,.10,.10],i%2?'tejN2':'tejN',undefined,.02);
  for(let i=0;i<5;i++){const x=mx-w/2+.5+i*(w-1)/4;o.cyl([x,.1,zf+2.8],[x,4.55,zf+2.8],.27,'bla',.24,18);o.box([x,.24,zf+2.8],[.72,.34,.72],'bla');o.box([x,4.42,zf+2.8],[.74,.28,.74],'bla');o.torno([[.27,0],[.38,.16],[.36,.24],[.24,.24]],[x,4.08,zf+2.8],'ora');o.tor([x,.46,zf+2.8],.29,.05,'ora',[PI/2,0,0]);}
  o.box([mx,.12,zf+2],[w+.6,.26,4.4],'blaS');const ba=OBJ('baranda',2);for(let x=mx-w/2-.2;x<=mx+w/2+.25;x+=.42)ba.torno([[.05,0],[.10,.10],[.05,.22],[.11,.42],[.05,.64],[.09,.74],[0,.74]],[x,4.87,zf+3.05],'bla',[0,0,0],8);ba.box([mx,5.68,zf+3.05],[w+.6,.16,.26],'bla',undefined,.03);ba.fin();
  for(const x of [mx-4.6,mx+4.6]){ventana(o,x,2.45,zf,1.5,2.2,'bla',0);ventana(o,x,7.3,zf,1.5,2.4,'bla',0);}ventana(o,mx,7.0,zf,2.6,3.2,'bla',0);o.box([mx,1.75,zf+.04],[2.6,3.4,.16],'bla');o.box([mx,1.65,zf+.12],[2.2,3.1,.14],'pos1');for(const s of [-1,1])o.ell([mx+s*.16,1.6,zf+.24],[.08,.08,.08],'ora');
  for(const x of [mx-w/2-.0,mx+w/2])o.torno([[0,0],[.34,0],[.42,.5],[.52,.55],[.52,.70],[0,.70]],[x,0,zf+4.6],'bla');for(const x of [mx-w/2,mx+w/2])for(let i=0;i<3;i++)o.ell([x,1.0+i*.52,zf+4.6],[.42-i*.10,.36,.42-i*.10],'ver',[0,0,0],10);o.fin();
 }
 // ================= EL JARDÍN DEL RICO: trono, coche de oro, fuente con su estatua, reja =================
 {Object.assign(MAT,{oro6:{color:0xf6b21c,emissive:0x5a3200,emissiveIntensity:.35},oro7:{color:0xffd45a,emissive:0x5a3a00,emissiveIntensity:.30},terc:{color:0x0f8a5a},tercO:{color:0x0a5f40},tercC:{color:0x2fb880},marm:{map:losaT('#ffffff','#f1ecf4','#d8cfdc',3,.45,{rota:.0})},marB:{color:0xfaf6fb},alf6:{color:0xc4122a},gomN:{color:0x1c1a22},cuB:{color:0xfff4e0},crisO:{color:0x9fdcf4}});
  for(const k of ['oro6','oro7']){const m=mat(k);m.roughness=.22;m.metalness=.55;m.envMapIntensity=1.5;}
  // trono (trono110.js)
  G.trono=trono({T3,tex});scene.add(G.trono);G.trono.position.set(13.2,0,8.0);
  // alfombra roja y camino de mármol hasta la puerta
  const l=OBJ('lujo',2);l.caja([13.2,.02,3.6],[3.3,.05,8.8],'marm');l.caja([10.85,.015,3.9],[2.2,.05,7.0],'marm');l.caja([13.2,.05,3.6],[1.35,.03,8.8],'alf6');for(const s of [-1,1])l.caja([13.2+s*.64,.068,3.6],[.07,.012,8.8],'oro7');
  // copas de piedra con bolas de boj
  {const boj=(l,x,z)=>{l.torno([[0,0],[.30,0],[.30,.10],[.14,.18],[.14,.42],[.34,.62],[.42,.80],[0,.80]],[x,0,z],'marB');l.tor([x,.80,z],.40,.035,'oro6',[PI/2,0,0]);l.ell([x,1.18,z],[.48,.46,.48],'ver',[0,0,0],14);};boj(l,14.5,.9);const q=new T3.Group(),d=new T3.Group(),b=OBJ('lujoB',2);q.name='lujoB';q.position.set(9,0,-3.2);d.position.set(-9,0,3.2);q.add(d);scene.add(q);G.bojP=q;boj(b,11.9,.9);b.fin(null,d);}   // la copa de la izquierda está en el camino de la hoja: al abrirse la mansión, la hoja la empuja
  // fuente de tres platos y, arriba, la estatua de oro de él mismo
  const F=[16.4,4.0];l.torno([[0,0],[1.65,0],[1.75,.12],[1.60,.42],[1.72,.52],[1.50,.52],[1.45,.36],[0,.36]],[F[0],0,F[1]],'marB',[0,0,0],44);l.cyl([F[0],.36,F[1]],[F[0],.43,F[1]],1.46,'agu1',1.46,40);l.tor([F[0],.53,F[1]],1.61,.045,'oro6',[PI/2,0,0],6.2832,44);
  l.torno([[.26,.3],[.16,.6],[.20,1.0],[.85,1.22],[.92,1.32],[.80,1.30],[.2,1.24],[0,1.24]],[F[0],0,F[1]],'marB',[0,0,0],36);l.cyl([F[0],1.26,F[1]],[F[0],1.30,F[1]],.80,'agu1',.80,30);l.tor([F[0],1.33,F[1]],.88,.03,'oro6',[PI/2,0,0],6.2832,36);
  for(let i=0;i<14;i++){const a=i/14*P2,c=Math.cos(a),s=Math.sin(a);l.tubo([[F[0]+.86*c,1.30,F[1]+.86*s],[F[0]+1.02*c,1.20,F[1]+1.02*s],[F[0]+1.12*c,.80,F[1]+1.12*s],[F[0]+1.16*c,.42,F[1]+1.16*s]],.030,'agu1',10);}
  G.estatua=estatua({T3});G.estatua.position.set(F[0],1.36,F[1]);G.estatua.rotation.y=-.30;scene.add(G.estatua);   // estatua110.js
  l.fin();
  // la berlina de lujo (coche110.js), aparcada junto al trono
  G.coche=coche({T3,tex});G.coche.position.set(11.0,.045,3.9);G.coche.rotation.y=-1.30;scene.add(G.coche);
  // reja negra con puntas de oro
  const rj=OBJ('reja',2);for(let x=10.75;x<22;x+=.26){rj.cyl([x,.1,CZ],[x,1.45,CZ],.022,'neg1',.022,6);rj.cyl([x,1.45,CZ],[x,1.64,CZ],.045,'oro6',.004,8);}for(const y of [.22,1.28])rj.box([16.35,y,CZ],[11.4,.06,.05],'neg1');rj.fin();}
 // ================= CASAS DE VECINOS =================
 {const vec=(nom,x,z,w,h,m,co,ry=0,k=0)=>{const g=new T3.Group();g.position.set(x,0,z);g.rotation.y=ry;scene.add(g);const o=OBJ(nom,2),p=h+w*.30;o.pris([[-w/2,0],[w/2,0],[w/2,h],[0,p-.1],[-w/2,h]],8,[0,0,-4],m);tejado(o,0,h-.02,-8.3,.5,w,p-h,k%2?'tejN':'tejA',k%2?'tejN2':'tejB',.55);o.box([-w*.22,1.15,.04],[1.3,2.3,.14],'bla');o.box([-w*.22,1.10,.10],[1.05,2.05,.12],co);ventana(o,w*.20,1.7,0,1.3,1.4,co,1,co);ventana(o,-w*.20,h-1.5,0,1.1,1.3,co,1,co);ventana(o,w*.20,h-1.5,0,1.1,1.3,co,1,co);maceta(o,-w*.22+1.1,0,.4,1);o.fin(null,g);};
  vec('vecA',-14.2,-8.5,8,6.4,'am2','bancA',.10,1);vec('vecB',-24,-13,8,6.8,'ros1','lil1',.05,0);vec('vecC',33,-7,8.4,6.6,'men1','sof2',-.12,0);vec('vecD',-3,-26,9,7.4,'az1','bla',0,0);vec('vecE',10.5,-24,8,8.4,'nar1','ver',0,1);
  // enfrente
  let k=0;for(const [x,m,c] of [[-27,'lil1','am1'],[-17,'nar1','bancA'],[-7,'men1','sof2'],[3.5,'ros1','lil1'],[14,'az1','sof1'],[24.5,'am2','ver']])vec('enf'+(k),x,28.5,8.2,6+((k*7)%3)*.7,m,c,PI,k++);}
 // ================= BANCO CON CAJERO =================
 banco({T3,scene,tex,G,OBJ,ventana,mat});   // cajero110.js
 // farolas
 {const o=OBJ('farolas',2);for(const x of [-11.6,10.9]){o.cyl([x,0,13.4],[x,4.3,13.4],.07,'far1',.05,10);o.cyl([x,0,13.4],[x,.5,13.4],.13,'far1',.10,10);o.torno([[.05,0],[.24,.10],[.28,.55],[0,.60]],[x,4.25,13.4],'bomb');o.torno([[.34,0],[.10,.26],[0,.34]],[x,4.84,13.4],'far1');}o.fin();}
 // ================= ÁRBOLES, SETOS Y FLORES =================
 {const HE=hM('encina','#d9ffb0','#2f7a22'),EG={h:arbol([[-1.3,3.4,.2,1.5],[1.2,3.6,-.3,1.6],[0,4.5,.1,1.6],[.2,3.2,1.2,1.25],[2.1,2.9,.4,1.0],[-2.0,2.9,-.4,1.0]],340,3,2),t:[troncoG([[0,-.2,0],[.1,.9,.05],[-.1,1.7,0],[-.9,2.8,.1]],.42,.16),troncoG([[0,.6,0],[.2,1.5,-.1],[.9,2.8,-.2]],.28,.13)]};
  const I=[[-8.6,2.2,.86,1],[-9.6,-9,1.35,2],[9.6,-13,1.5,4],[27.5,3.2,1.05,2.2],[-30,3,1.2,3],[-20,-22,1.5,1],[20,-24,1.7,5],[2,-36,1.8,3],[-10,-34,1.7,1],[34,-20,1.6,2],[-34,-16,1.6,4],[8,41,1.5,3],[-12,41,1.5,1],[24,41,1.6,2]].map(([x,z,s,r])=>[[x,-.03,z],[0,r,0],s,new T3.Color().setHSL(.20+r7()*.07,.5,.84+r7()*.12)]);
  lot('arbol',EG.h[0],HE[0],I);lot('arbol',EG.h[1],HE[1],I);for(const t of EG.t)lot('arbol',t,mat('tro'),I.map(q=>q.slice(0,3)));
  const [ga,gb]=arbol([[-.3,.38,0,.44,.9],[.3,.38,.05,.44,.9],[0,.52,-.05,.42,.9]],110,.1),B=[];for(let x=-10;x<-5.4;x+=.85)B.push([x,-.2,.95]);for(let z=.6;z<9.6;z+=.85){B.push([-10.35,z,.9]);B.push([9.5,z,.8]);}const J=B.map(([x,z,s])=>[[x,-.05,z],[0,r7()*6.3,0],[s*1.1,s*1.05,s],new T3.Color().setHSL(.22+r7()*.06,.45,.88)]);lot('seto',ga,HE[0],J);lot('seto',gb,HE[1],J);
  // margaritas en el césped
  const F=[[],[],[],[]],T=[];for(let i=0;i<0;i++){const x=r7a(-4.75,4.35),z=r7a(.18,.66),h=r7a(.24,.46);if(Math.abs(x-DX)<1.2)continue;T.push([[x,h/2,z],[r7a(-.1,.1),0,r7a(-.1,.1)],[.010,h/2,.010]]);F[(r7()*4)|0].push([[x,h,z],[r7a(.5,1.1),r7()*6,r7a(-.3,.3)],r7a(.07,.105)]);}
  for(let i=0;i<150;i++){const x=r7a(-9.8,9.8),z=r7a(1.2,9.6);if(verde(x,z)<.5)continue;const h=r7a(.14,.22);T.push([[x,h/2,z],[0,0,0],[.006,h/2,.006]]);F[r7()<.7?3:1].push([[x,h,z],[r7a(.3,.8),r7()*6,0],r7a(.035,.055)]);}
  const fl=c=>{const P=[0,.05,0],K=[1,.75,.1],Q=[],n=7,cc=new T3.Color(c);for(let i=0;i<n*2;i++){const a=i/(n*2)*P2,r=i%2?.55:1;P.push(r*Math.cos(a),i%2?.02:.16,r*Math.sin(a));K.push(cc.r,cc.g,cc.b);}for(let i=0;i<n*2;i++)Q.push(0,1+(i+1)%(n*2),1+i);const g=new T3.BufferGeometry();g.setAttribute('position',new T3.Float32BufferAttribute(P,3));g.setAttribute('color',new T3.Float32BufferAttribute(K,3));g.setIndex(Q);g.computeVertexNormals();return g;};
  F.forEach((l,i)=>lot('flores',fl(['#ff4f7a','#ffc93a','#a45cff','#ffffff'][i]),std({vertexColors:true,side:T3.DoubleSide,roughness:.6}),l,{sh:0,rec:1}));lot('flores',new T3.CylinderGeometry(1,1,2,5),mat('verC'),T,{sh:0,rec:1});}
 // ================= LA FIESTA DEL JARDÍN =================
 // cada cosa en su grupo, con el origen en el suelo de la propia cosa: G.piscina, G.barbacoa, G.sofa, G.guirnalda. Se construyen en coordenadas del mundo y el grupo de dentro las devuelve a su sitio (así las texturas no cambian)
 {const fi=new T3.Group();fi.name='fiesta';scene.add(fi);G.fiesta=fi;const pieza=(nom,p)=>{const q=new T3.Group(),d=new T3.Group();q.name='fiesta_'+nom;q.position.set(...p);d.position.set(-p[0],-p[1],-p[2]);q.add(d);fi.add(q);G[nom]=q;return d;};let o=OBJ('piscinaM',2);
  // piscina hinchable con agua
  for(const [y,m] of [[.14,'pis1'],[.38,'pis2'],[.62,'pis3']])o.tor([-2.75,y,6.9],1.75,.16,m,[PI/2,0,0],6.2832,44);const dP=pieza('piscina',[-2.75,0,6.9]);o.fin(null,dP);o=OBJ('piscinaA',2);o.cyl([-2.75,.02,6.9],[-2.75,.52,6.9],1.72,'agu1',1.72,40);o.fin(null,dP);
  // sofá naranja en mitad del césped
  o=OBJ('sofaM',2);o.box([0,.40,3.2],[2.9,.42,1.05],'sof1',undefined,.10);o.box([0,.92,2.78],[2.9,.95,.32],'sof1',[-.12,0,0],.12);for(const s of [-1,1])o.box([s*1.5,.60,3.2],[.34,.66,1.1],'sof2',undefined,.12);for(const x of [-.7,.7])o.box([x,.64,3.28],[1.32,.18,.92],'sof2',undefined,.08);o.fin(null,pieza('sofa',[0,0,3.2]));
  // barbacoa
  o=OBJ('barbacoaM',2);o.put(new T3.SphereGeometry(.58,24,12,0,P2,PI/2,PI/2).translate(2.9,1.0,7.2),'bar1');for(let i=0;i<3;i++){const a=i*2.09;o.cyl([2.9+.34*Math.cos(a),.62,7.2+.34*Math.sin(a)],[2.9+.55*Math.cos(a),0,7.2+.55*Math.sin(a)],.035,'ace3');}o.cyl([2.9,.96,7.2],[2.9,.99,7.2],.55,'bra1',.55,24);for(let i=-5;i<=5;i++){const l=Math.sqrt(Math.max(0,.3364-i*i*.0095));o.cyl([2.9+i*.095,1.03,7.2-l],[2.9+i*.095,1.03,7.2+l],.012,'ace2',.012,5);}for(const [a,b] of [[-.25,.12],[.05,-.2],[.28,.16],[-.05,.22]])o.ell([2.9+a,1.08,7.2+b],[.14,.05,.10],'car1',[0,a*4,0]);o.fin(null,pieza('barbacoa',[2.9,0,7.2]));
  // guirnalda de bombillas de la casa a los postes
  o=OBJ('guirnaldaM',2);for(const [A,B,n] of [[[-5,7.6,.3],[-4.9,3.6,9.6],15],[[4.2,3.6,9.6],[5,7.6,.3],15]]){const P=[...Array(n+1)].map((_,i)=>{const u=i/n;return [A[0]+(B[0]-A[0])*u,A[1]+(B[1]-A[1])*u-.75*Math.sin(PI*u),A[2]+(B[2]-A[2])*u];});o.tubo(P,.014,'neg1',50);P.forEach((p,i)=>{if(i%1===0)o.ell([p[0],p[1]-.10,p[2]],[.075,.10,.075],'bomb',[0,0,0],8);});}
  for(const [x,z] of [[-4.9,9.6],[4.2,9.6]])o.cyl([x,0,z],[x,3.65,z],.05,'pos1',.05,8);o.fin(null,pieza('guirnalda',[0,0,0]));}
 // ================= COCINA DEL RICO (cocina 1): lejos de la calle, en x 60. Nevera de oro con el papel del PIN y la tarjeta debajo del imán =================
 {const g=new T3.Group();g.position.set(60,0,0);g.name='cocina';scene.add(g);G.cocina=g;const o=OBJ('cocinaM',2);Object.assign(MAT,{pared6:{map:cal('#1f8a68','#187255')},encim:{map:losaT('#ffffff','#f3eef6','#d2c8da',2,.5,{rota:.0})},mueb:{color:0xfaf4ea},suB:{color:0xffffff},suN:{color:0x2b2a38}});
  for(let i=-6;i<6;i++)for(let j=-3;j<7;j++)o.caja([i*.9+.45,.03,j*.9],[.9,.06,.9],(i+j)&1?'suB':'suN');
  o.caja([0,3.9,-1.6],[11,8,.3],'pared6');o.box([0,.16,-1.42],[11,.30,.10],'mueb');o.box([0,4.35,-1.40],[11,.12,.12],'oro6');for(const s of [-1,1])o.caja([s*5.4,3.9,2],[.3,8,8],'pared6');
  // muebles bajos y altos, encimera de mármol
  for(const [a,b] of [[-5.2,-.55],[1.75,5.2]]){o.box([(a+b)/2,.55,-1.0],[b-a,1.0,.95],'mueb',undefined,.02);o.box([(a+b)/2,1.10,-.98],[b-a+.06,.11,1.05],'encim',undefined,.02);const n=Math.round((b-a)/.75);for(let i=0;i<n;i++){const x=a+(i+.5)*(b-a)/n;o.box([x,.55,-.515],[(b-a)/n-.08,.80,.03],'blaS',undefined,.01);o.cyl([x-.10,.84,-.47],[x+.10,.84,-.47],.018,'oro7',.018,8);}
   o.box([(a+b)/2,3.05,-1.18],[b-a,1.25,.55],'mueb',undefined,.02);for(let i=0;i<n;i++){const x=a+(i+.5)*(b-a)/n;o.box([x,3.05,-.895],[(b-a)/n-.08,1.08,.03],'blaS',undefined,.01);o.cyl([x-.10,2.62,-.85],[x+.10,2.62,-.85],.018,'oro7',.018,8);}}
  // nevera de oro, dos puertas
  o.box([.60,1.62,-.92],[2.0,3.12,1.15],'oro6',undefined,.10);o.box([.60,2.40,-.33],[1.90,1.50,.09],'oro7',undefined,.05);o.box([.60,.88,-.33],[1.90,1.42,.09],'oro7',undefined,.05);for(const [a,b] of [[1.80,2.75],[.55,1.45]])o.cyl([1.40,a,-.18],[1.40,b,-.18],.035,'marB',.035,12);o.box([.60,3.27,-.6],[.5,.10,.3],'oro6',undefined,.02);for(let i=0;i<5;i++)o.cyl([.40+i*.10,3.3,-.6],[.40+i*.10,3.50+(i%2?0:.08),-.6],.045,'oro7',.004,8);
  // frutero de oro y lámpara
  o.torno([[0,0],[.14,0],[.06,.08],[.30,.24],[.27,.24],[0,.12]],[-1.9,1.16,-.85],'oro7');for(const [x,y,m] of [[-2.0,1.45,'flA'],[-1.8,1.45,'ora'],[-1.9,1.56,'ver']])o.ell([x,y,-.85],[.12,.12,.12],m);
  o.fin(null,g);const pa=tex(700,520,(c,w,h)=>{c.fillStyle='#fffdf4';c.fillRect(0,0,w,h);c.strokeStyle='#bcd7f2';c.lineWidth=5;for(let y=70;y<h;y+=62){c.beginPath();c.moveTo(0,y);c.lineTo(w,y);c.stroke();}c.strokeStyle='#1b2f86';c.lineWidth=25;c.lineCap=c.lineJoin='round';const L=(P,x,y,k)=>{c.beginPath();P.forEach(([a,b],i)=>i?c.lineTo(x+a*k,y+b*k):c.moveTo(x+a*k,y+b*k));c.stroke();};
    const ar=(cx,cy,rx,ry,a,b)=>[...Array(25)].map((_,i)=>{const t=a+(b-a)*i/24;return [cx+rx*Math.cos(t),cy+ry*Math.sin(t)];});
    L([[0,1],[0,0],...ar(.25,.27,.32,.27,-PI/2,PI/2),[0,.54]],150,75,165);L([[0,0],[0,1]],330,75,165);L([[0,1],[0,0],[.6,1],[.6,0]],430,75,165);
    L([...ar(.3,.28,.3,.28,-PI*.95,.35),[0,1],[.65,1]],62,290,175);L([[.58,0],[.08,0],[.03,.42],...ar(.27,.68,.32,.32,-PI*.6,PI*.8)],218,290,175);L([...ar(.3,.24,.23,.24,PI/2,-PI*1.5),...ar(.3,.74,.30,.26,-PI/2,PI*1.5)],376,290,175);L(ar(.3,.5,.30,.5,-PI/2,PI*1.5),532,290,175);},1);
  const q=plano(pa,.98,.73,[.40,2.56,-.268],[0,0,.05]);scene.remove(q);g.add(q);const im=OBJ('iman',2);im.cyl([.40,2.90,-.275],[.40,2.90,-.20],.075,'roj',.075,18);im.fin(null,g);
  // tarjetas=1: cinco sitios con su imán; cuatro tarjetas de otros colores y un hueco (el de la azul, que se la lleva el pintor). G.HUECO = sitio del hueco
  const tn=new T3.Group();tn.name='tarjN';g.add(tn);G.tarjN=tn;const tj=(c1,c2,nom)=>tex(640,404,(c,w,h)=>{const q=c.createLinearGradient(0,0,w,h);q.addColorStop(0,c1);q.addColorStop(1,c2);c.fillStyle=q;c.fillRect(0,0,w,h);c.fillStyle='rgba(255,255,255,.14)';c.beginPath();c.arc(560,40,200,0,7);c.fill();c.fillStyle='#ffd24a';c.beginPath();c.roundRect(50,140,104,80,14);c.fill();c.fillStyle='#fff';c.font='900 62px Inter, Arial Black, sans-serif';c.textBaseline='middle';c.fillText(nom,50,76);c.font='900 50px Inter, Arial Black, sans-serif';c.fillText('•••• •••• ••••',50,290);},1);
  const io=OBJ('imanN',2);G.HUECO=[60.22,1.27,-.27];for(const [x,y,a,c1,c2,n] of [[.98,1.93,-.05,'#1f9a5c','#0f5a38','BANCO'],[1.02,1.27,.06,'#2b2a33','#101016','BANCO'],[.22,1.27,0,0],[.20,.62,-.06,'#ff8a2a','#d9560c','BANCO'],[1.02,.58,.05,'#ff5a9a','#c81e62','BANCO']]){if(c1){const m=plano(tj(c1,c2,n),.70,.44,[x,y,-.262],[0,0,a]);scene.remove(m);tn.add(m);}io.cyl([x+.12,y+.215,-.275],[x+.12,y+.215,-.205],.052,'roj',.052,16);}io.fin(null,tn);}
 // ================= OBRA (obra 1): escalera y botes delante de la mansión recién pintada =================
 {const g=new T3.Group();g.name='obra';scene.add(g);G.obra=g;let o=OBJ('escalera',2);for(const s of [-1,1])o.cyl([11.0+s*.32,0,1.05],[11.0+s*.25,4.62,-.55],.055,'pos1',.05,8);for(let i=1;i<11;i++){const u=i/11;o.cyl([10.70+.06*u,4.62*u,1.05-1.6*u],[11.30-.06*u,4.62*u,1.05-1.6*u],.035,'pos1',.035,8);}
  {const q=new T3.Group(),d=new T3.Group();q.name='obra';q.position.set(9,0,-3.2);d.position.set(-9,0,3.2);q.add(d);g.add(q);G.escaP=q;o.fin(null,d);o=OBJ('obraM',2);}   // la escalera va apoyada en la hoja izquierda: gira con ella
  for(const [x,z,k] of [[11.95,6.9,1],[11.45,7.8,.85]]){o.cyl([x,.02,z],[x,.42*k,z],.20*k,'bla',.23*k,24);o.cyl([x,.42*k,z],[x,.435*k,z],.215*k,'mans',.215*k,24);o.tor([x,.42*k,z],.23*k,.018,'ace2',[PI/2,0,0]);o.cyl([x,.14*k,z],[x,.30*k,z],.216*k,'mans',.226*k,24);}o.fin(null,g);}
 G.camion=camion({T3,tex});scene.add(G.camion);const FUE=fuegos({T3,scene});
 const MUN=munecas({T3,scene,G,OBJ,MAT,cal});
 // ================= LUCES Y ESTADO =================
 // la fiesta por piezas: fiesta 1 = todo puesto; fiesta {pisc,barb,sofa,luces} 0..1 cada una (lo que no se diga, 0)
 const FI=s=>{const f=s.fiesta;return !f?{pisc:0,barb:0,sofa:0,luces:0}:typeof f==='object'?Object.assign({pisc:0,barb:0,sofa:0,luces:0},f):{pisc:1,barb:1,sofa:1,luces:1};};
 const O0={piscina:[-2.75,0,6.9],sofa:[0,0,3.2],barbacoa:[2.9,0,7.2]};
 // cae del cielo (0…0,7), golpe con aplastón en 0,7 y dos botes; en 1, quieto
 const cae=(q,u,o,giro)=>{q.visible=u>.001;let y=0,k=1,g=0;if(u<.7){const e=u/.7;y=12*(1-e*e);g=giro*(1-e);k=1+.10*S(.2,1,e);}else if(u<1){const b=(u-.7)/.3;k=1-.30*Math.exp(-b*7)*Math.cos(b*16)*(1-b);if(b>.16&&b<.62){const e=(b-.16)/.46;y=.62*4*e*(1-e);g=-giro*.25*Math.sin(PI*e);}else if(b>=.66&&b<.92){const e=(b-.66)/.26;y=.12*4*e*(1-e);}}q.position.set(o[0],o[1]+y,o[2]);q.rotation.set(0,0,g);q.scale.set(1+(1-k)*.45,k,1+(1-k)*.45);};
 const ponFiesta=f=>{G.fiesta.visible=f.pisc>0||f.barb>0||f.sofa>0||f.luces>0;cae(G.sofa,f.sofa,O0.sofa,.32);cae(G.barbacoa,f.barb,O0.barbacoa,-.45);
  {const u=cl(f.pisc),q=G.piscina,e=S(.04,.72,u),b=u<1?.09*Math.sin(cl((u-.60)/.4)*PI*3)*(1-u)*2:0;q.visible=u>.001;q.scale.set(.86+.14*S(0,.5,u)-b*.25,Math.max(.05,.05+.95*e+b),.86+.14*S(0,.5,u)-b*.25);const w=S(.45,1,u);G.piscinaA.visible=w>.002;G.piscinaA.scale.y=Math.max(.002,w);}
  {const u=cl(f.luces),q=G.guirnalda;q.visible=u>.001;q.scale.y=Math.max(.01,S(0,.35,u));}};
 G.luces=(s,{t,night})=>{const l=[];if(night>.05){for(const x of [-11.6,10.9])l.push({p:[x,4.3,13.6],c:'#ffcf80',i:14*night,d:13});{const k=FI(s).luces;if(k>.01)for(const p of [[-3.4,3.4,8.2],[3.4,3.4,8.2],[0,4.2,6.4]])l.push({p,c:'#ffc060',i:15*night*S(.35,.75,k),d:13});}l.push({p:[G.CJ[0],1.9,G.CJ[1]+1.3],c:'#8fc4ff',i:7*night,d:7});}for(const e of s.luces||[])l.push(e);l.push(...FUE.luz(s.fuegos),...MUN.luz(s));return l;};
 G.estado=(s,x)=>{const {t=0,night=0,cam}=x||{};G.pinta(s.cero!==undefined?1-(1-s.cero)*LAR[LAR.length-1]/TOT:s.pintado??1);pM.roughness=.30+.55*night;pM.clearcoat=.9*(1-night);const F1=FI(s);ponFiesta(F1);G.saca.visible=!!s.saca;G.vuelan(s.vuelan);G.camion.visible=!!s.camion;if(s.camion){G.camion.position.set(...s.camion.p);G.camion.rotation.y=s.camion.ry||0;for(const [g,q] of G.camion.userData.ruedas||[])g.rotation.z=-q*(s.camion.rueda||0);}FUE.pinta(s.fuegos);G.tarjN.visible=!!s.tarjetas;G.cocina.visible=!!s.cocina;const DEN=MUN.pon(s,cam);G.obra.visible=!!s.obra;G.dentro=s.cocina&&!s.munecas?.5:DEN;const b=mat('bomb');{const u=F1.luces,e=S(.35,.6,u),fl=u<1?2.6*Math.sin(PI*cl((u-.35)/.65)):0;b.emissiveIntensity=(night>.1?2.2:.25)*(u>0?e:1)+fl;}G.pant(s.cajeroTxt||[['HOLA',110],['Meta su tarjeta',60]],night>.05?'22:47':'12:30');
  const c=s.tarjeta;G.tarj.visible=c!==null&&!(c&&c.s!==undefined&&c.s<.01);const d=Object.assign({p:[.5,1.50,13.47],r:[0,0,0],s:1},c||{});G.tarj.position.set(...d.p);G.tarj.rotation.set(...d.r);G.tarj.scale.setScalar(Math.max(.01,d.s));G.cordel.visible=!s.sinCordel;if(s.coche){G.coche.position.set(...s.coche.p);G.coche.rotation.y=s.coche.ry;}else{G.coche.position.set(11.0,.045,3.9);G.coche.rotation.y=-1.30;}{const r=s.trono||{};G.trono.position.set(...(r.p||[13.2,0,8.0]));G.trono.rotation.y=r.ry||0;}G.pinza.visible=!d.vuela;if(cam)G.hierba(cam.position);};
 return G;
}
