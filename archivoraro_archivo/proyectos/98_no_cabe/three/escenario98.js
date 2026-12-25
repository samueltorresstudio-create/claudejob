import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
import {mergeGeometries,mergeVertices} from 'three/addons/utils/BufferGeometryUtils.js';
// escenario98.js — NO CABE. UN solo mundo: nuestra trinchera (a lo largo de x, en z≈0; la pared de atrás en z=+.55; el enemigo viene de -z), dos cráteres con agua
// y el paso firme entre ellos (z≈-6), el TANQUE (G.tanque, morro hacia +z) y la trinchera de delante ya cruzada (z≈-17). Aparte, X2=300: la calle del «Verás».
// La zanja crece de verdad: estado.zanja = 0 (cabe un hombre) … .39 (un carro) … 1 (una calle). estado.rueda = metros recorridos por las cadenas.
export function construir({THREE,scene,MAT,GRAD,inkM,inkThin,inkDe,boxUV,terT,tex,blot,grain,nz,nz2,ss,rnd}){
 const V=(x,y,z)=>new THREE.Vector3(x,y,z),G={},sm=ss,PI=Math.PI,X2=300;G.X2=X2;
 const maderaT=(cols,vet)=>tex(512,512,(g,w,h)=>{g.fillStyle=cols[0];g.fillRect(0,0,w,h);grain(g,w,h,26,cols.slice(1),false,vet);},.7);
 Object.assign(MAT,{
  ac:{color:0x7d9088},acC:{color:0x93a69c},acO:{color:0x5b6c68},acM:{color:0x6c7f79},hue:{color:0x1d1a1c},hierro8:{color:0x55575a},cad:{color:0x57504a},cadC:{color:0x7b7064},goma:{color:0x3f3d40},rem:{color:0xa3b3a8},oxi:{color:0x9c5c3c},barro8:{color:0x5e4531},barroC:{color:0x77593f},
  dentro:{color:0x7c5a3c,emissive:0x5a3410,emissiveIntensity:.55},luz8:{color:0xffe2a0,emissive:0xffb850,emissiveIntensity:1.1},cris8:{color:0xe8e0bc},
  tab:{map:maderaT(['#75533a','#5a3d29','#8d684a'],.5)},tab2:{map:maderaT(['#664631','#4c3323','#7d5b41'],.5)},tab3:{map:maderaT(['#835f44','#654630','#9b7655'],.5)},lis:{map:maderaT(['#a08a6c','#7e6a50','#b8a384'],.5)},lis2:{map:maderaT(['#8f795d','#6f5c45','#a89274'],.5)},ref1:{map:maderaT(['#a87a50','#85592f','#c2946a'],.5)},ref2:{map:maderaT(['#966a45','#744c2c','#b0845c'],.5)},posteM:{color:0x4a3324},lonaV:{color:0x8f8a66,side:THREE.DoubleSide},lonaO:{color:0x77724f,side:THREE.DoubleSide},negro8:{color:0x241a16},alam:{color:0x4c4644},barroM:{color:0x4e3828},barroM2:{color:0x654a35},
  saco:{color:0xe6d6ae},saco2:{color:0xd4c096},saco3:{color:0xf0e3c2},pal:{color:0xc89a5e},acero8:{color:0xa9b2b4},
  agua:{color:0x7fa9bd},aguaB:{color:0xd6e8ea},tronco8:{color:0x4b3d36},astil:{color:0xc09a6c},cal8:{color:0xcfc3ae},ruiO:{color:0x9c8f80},ladr:{color:0xb8765a},tejaM:{color:0xa8604a},tejaO:{color:0x8a4c3c},aspa:{color:0x8c6f52},lona8:{color:0xe6d9b8,side:THREE.DoubleSide},globo:{color:0xd2b06a},globo2:{color:0xb98f4c},hierba:{color:0x8b7f4e},hierba2:{color:0x756f48},seto:{color:0x7c8a50},seto2:{color:0x93995a},piedra8:{color:0x9a8c7c},
  asf:{color:0x8b9096},losa:{map:tex(512,512,(g,w,h)=>{g.fillStyle='#8f8c86';g.fillRect(0,0,w,h);for(let y=0;y<4;y++)for(let x=-1;x<4;x++){g.fillStyle=['#bdb6a8','#c6bfb0','#b4ad9f'][(x+y*2+9)%3];g.beginPath();g.roundRect(x*128+(y%2)*64+4,y*128+4,120,120,16);g.fill();}},.8)},bord:{color:0xd8d2c2},fachA:{color:0xe8c68e},fachB:{color:0xd99a80},fachC:{color:0x9fb8b0},puer:{color:0x5e7a70},vent:{color:0x5a6a78},marco:{color:0xf2ead8},charco:{color:0x7fb2d0},charcoB:{color:0xd4ecf4},hojaV:{color:0x6f9458}});
 function OBJ(name,ink=1,o={}){const by={};const put=(g,m)=>{g=g.index?g.toNonIndexed():g;for(const k of Object.keys(g.attributes))if(k!=='position'&&k!=='normal')g.deleteAttribute(k);(by[m]=by[m]||[]).push(g);return A;};
  const M=(c,r=[0,0,0])=>new THREE.Matrix4().compose(V(...c),new THREE.Quaternion().setFromEuler(new THREE.Euler(...r)),V(1,1,1));
  const A={put,
   box(c,s,m,r,bev=.02){const b=Math.min(bev,Math.min(...s)*.35);return put(new RoundedBoxGeometry(s[0],s[1],s[2],2,b).applyMatrix4(M(c,r)),m);},
   cyl(a,b,r,m,r1=r,seg=14){const p=V(...a),q=V(...b),d=q.clone().sub(p),L=d.length();const g=new THREE.CylinderGeometry(r1,r,L,seg);g.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(V(0,1,0),d.normalize()));const c=p.add(q).multiplyScalar(.5);g.translate(c.x,c.y,c.z);return put(g,m);},
   ell(c,s,m,r=[0,0,0],n=12){const g=new THREE.SphereGeometry(1,n,Math.round(n*.7));g.scale(...s);return put(g.applyMatrix4(M(c,r)),m);},
   saco8(c,m,r=[0,0,0]){const g=new THREE.SphereGeometry(1,18,12),p=g.attributes.position,q=v=>Math.sign(v)*Math.pow(Math.abs(v),.62);for(let i=0;i<p.count;i++)p.setXYZ(i,q(p.getX(i))*.30,q(p.getY(i))*.125,q(p.getZ(i))*.20);g.computeVertexNormals();return put(g.applyMatrix4(M(c,r)),m);},
   rock(c,s,m,r=[0,0,0]){const g=new THREE.DodecahedronGeometry(1,0);g.scale(...s);return put(g.applyMatrix4(M(c,r)),m);},
   tor(c,R,t,m,r=[0,0,0],arc=6.2832){return put(new THREE.TorusGeometry(R,t,8,28,arc).applyMatrix4(M(c,r)),m);},
   cono(c,r,h,m,seg=12){const g=new THREE.ConeGeometry(r,h,seg);g.translate(c[0],c[1]+h/2,c[2]);return put(g,m);},
   pris(P,d,c,m,r=[0,0,0]){const sh=new THREE.Shape();P.forEach(([x,y],i)=>i?sh.lineTo(x,y):sh.moveTo(x,y));sh.closePath();const g=new THREE.ExtrudeGeometry(sh,{depth:d,bevelEnabled:false});g.translate(0,0,-d/2);return put(g.applyMatrix4(M(c,r)),m);},
   torno(P,c,m,r=[0,0,0],seg=20){const g=new THREE.LatheGeometry(P.map(([x,y])=>new THREE.Vector2(x,y)),seg);return put(g.applyMatrix4(M(c,r)),m);},
   fin(parent=scene,pos){const gr=new THREE.Group();gr.name=name;for(const m in by){const g=mergeGeometries(by[m]);const d=MAT[m]||(console.error('MAT?',m),{color:0xff00ff});if(d.map)boxUV(g,(d.map.userData.rep)||1);
     const mt=new THREE.MeshToonMaterial(Object.assign({color:0xffffff,gradientMap:GRAD},d));const me=new THREE.Mesh(g,mt);me.name=name;me.castShadow=o.sh!==0;me.receiveShadow=true;gr.add(me);
     if(ink){let k=g.clone();['normal','uv'].forEach(a=>k.attributes[a]&&k.deleteAttribute(a));k=mergeVertices(k,1e-3);k.computeVertexNormals();const h=new THREE.Mesh(k,inkDe(d,ink===2));h.name=name+'_t';h.castShadow=h.receiveShadow=false;gr.add(h);}}
    if(pos)gr.position.set(...pos);parent.add(gr);G[name]=gr;return gr;}};return A;}

 // ================= TERRENO =================
 const CRA=[[-4.35,-6.4,2.35],[4.45,-6.2,2.45],[-3.7,-12.0,1.65],[-9.6,-9.5,2.1],[9.5,-4.6,1.9]],WY=-.42;G.CRA=CRA;
 const lej=(x,z)=>{const R=Math.hypot(x,(z+6)*1.05);return sm(48,135,R)*(5+3.6*Math.sin(x*.037+.6)+3*Math.sin(z*.046+1.1)+2.6*Math.sin((x-z)*.08)+1.2*Math.sin(x*.21)*Math.sin(z*.17));};
 const hf=(x,z)=>{const cerca=(1-sm(7,12,Math.abs(x)))*(1-sm(4,9,Math.abs(z+3)));let y=(.07*nz(x*.45,z*.45)+.05*nz(x*1.3+2,z*1.1)*(1-sm(20,40,Math.hypot(x,z))))*(1-cerca*.85)*(1-.7*(1-sm(1.4,2.2,Math.abs(x)))*(1-sm(-4,0,z)))+lej(x,z);
  if(Math.abs(x-X2)<60)y=0;
  for(const [cx,cz,r] of CRA){const a=Math.atan2(z-cz,x-cx),R=r*(1+.05*Math.sin(a*3+cx)+.03*Math.sin(a*5)),d=Math.hypot(x-cx,z-cz);y-=1.15*(1-sm(R*.35,R,d));y+=.20*sm(R*.8,R,d)*(1-sm(R,R*1.35,d));}
  return y;};G.HF=hf;window.HF=hf;
 const C=c=>new THREE.Color(c),TA=C('#8c7355'),TB=C('#7a5f45'),TC=C('#65492f'),TD=C('#8f8068'),TE=C('#9c8262'),TF=C('#573d29');
 const tono=(x,z,col)=>{col.copy(TA).lerp(TB,sm(-.5,.9,nz2(x*.33,z*.33))*.75);let q=0;for(const [cx,cz,r] of CRA)q=Math.max(q,1-sm(r*.8,r*1.45,Math.hypot(x-cx,z-cz)));
  q=Math.max(q,(1-sm(9,15,Math.abs(x)))*(1-sm(2.5,6,Math.abs(z+1)))*.9);q=Math.max(q,(1-sm(1.6,2.7,Math.abs(x)))*sm(-46,-38,z)*(1-sm(-5,-3,z))*.75);q=Math.max(q,(1-sm(1.5,3.5,Math.abs(z+17)))*(1-sm(12,18,Math.abs(x)))*.8);
  col.lerp(TC,q*.85);col.lerp(TD,sm(40,80,Math.hypot(x,z+6))*.8);return col;};
 const matT=new THREE.MeshToonMaterial({map:terT,vertexColors:true,gradientMap:GRAD,side:THREE.DoubleSide});
 const HU=[[-14,14,-6.5,5],[-12,2.5,-19,-15],[2.5,12,-24,-10],[-14,14,5,9]],enH=(x,z)=>HU.some(([a,b,c,d])=>x>a&&x<b&&z>c&&z<d),enN=(x,z)=>x>-40&&x<40&&z>-50&&z<20;
 const suelo=(x0,x1,z0,z1,st,name,hueco)=>{const nx=Math.round((x1-x0)/st),nzz=Math.round((z1-z0)/st),P=[],K=[],I=[],col=new THREE.Color();
  for(let j=0;j<=nzz;j++)for(let i=0;i<=nx;i++){const x=x0+i*st,z=z0+j*st;P.push(x,hf(x,z),z);tono(x,z,col);K.push(col.r,col.g,col.b);}
  for(let j=0;j<nzz;j++)for(let i=0;i<nx;i++){if(hueco(x0+(i+.5)*st,z0+(j+.5)*st))continue;const a=j*(nx+1)+i;I.push(a,a+nx+1,a+1,a+1,a+nx+1,a+nx+2);}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('color',new THREE.Float32BufferAttribute(K,3));g.setIndex(I);g.computeVertexNormals();boxUV(g,.2);const m=new THREE.Mesh(g,matT);m.receiveShadow=true;m.name=name;scene.add(m);};
 suelo(-40,40,-50,20,.25,'campo',enH);suelo(-200,200,-200,150,2.5,'campo_l',enN);suelo(-14,14,5,9,.25,'atr_campo',()=>false);
 // ---- la zanja: cinco tiras (suelo de delante, pared de delante, piso, pared de atrás, suelo de atrás) que se recalculan con el ancho
 const LX=3.35;                                   // medio largo del tramo que se ensancha
 const zc=x=>2.3*sm(5.0,6.5,Math.abs(x)),pend=x=>{const e=.05;return (zc(x+e)-zc(x-e))/(2*e);};
 const ab=x=>1-sm(LX-.55,LX+.25,Math.abs(x));
 const FON=(x,w)=>(.02+1.53*(1-sm(13,13.95,Math.abs(x))))+.65*sm(.25,1,w)*ab(x);     // hondo: 1,55 al principio, 2,20 al final
 const zB=x=>zc(x)+.55*Math.sqrt(1+pend(x)**2),zF=(x,w)=>zc(x)-.55*Math.sqrt(1+pend(x)**2)-3.35*w*ab(x)*(1+.03*Math.sin(x*2.3+1)*w);
 Object.assign(G,{FON,zB,zF,LX});
 const tira=(name,nu,nv)=>{const g=new THREE.BufferGeometry(),n=(nu+1)*(nv+1);g.setAttribute('position',new THREE.BufferAttribute(new Float32Array(n*3),3));g.setAttribute('color',new THREE.BufferAttribute(new Float32Array(n*3),3));g.setAttribute('uv',new THREE.BufferAttribute(new Float32Array(n*2),2));
  const I=[];for(let j=0;j<nv;j++)for(let i=0;i<nu;i++){const a=j*(nu+1)+i;I.push(a,a+nu+1,a+1,a+1,a+nu+1,a+nu+2);}g.setIndex(I);const m=new THREE.Mesh(g,matT);m.name=name;m.receiveShadow=true;m.castShadow=/muro/.test(name);m.frustumCulled=false;scene.add(m);G[name]=m;
  return f=>{const p=g.attributes.position,c=g.attributes.color,u=g.attributes.uv,col=new THREE.Color();for(let j=0;j<=nv;j++)for(let i=0;i<=nu;i++){const k=j*(nu+1)+i,r=f(i/nu,j/nv,col);p.setXYZ(k,r[0],r[1],r[2]);c.setXYZ(k,col.r,col.g,col.b);u.setXY(k,r[3]*.2,r[4]*.2);}p.needsUpdate=c.needsUpdate=u.needsUpdate=true;g.computeVertexNormals();};};
 const ESTR=[[0,'#54402c'],[.13,'#6e4e34'],[.42,'#835f41'],[.72,'#93704e'],[1.02,'#7c5a3e'],[1.5,'#6a4b34'],[2.4,'#5c412d']].map(([d,c])=>[d,C(c)]);
 const capa=(d,x,col)=>{const e=d+.05*Math.sin(x*1.7)+.03*Math.sin(x*4.1+1);let a=ESTR[0];for(const s of ESTR)if(e>=s[0])a=s;return col.copy(a[1]);};   // capas de tierra: se ve que está recién cavada
 const X0=-14,X1=14,NU=224;
 const zanjaDe=(pre,X0,X1,NU,zFf,zBf,D,z0,z1,rug)=>({del:tira(pre+'suelo_f',NU,28),mf:tira(pre+'muro_f',NU,14),pi:tira(pre+'piso',NU,14),mb:tira(pre==='zj_'?'atr_muro_b':pre+'muro_b',NU,8),de:tira(pre==='zj_'?'atr_suelo_b':pre+'suelo_b',NU,16),
  haz(w){const hx=u=>X0+u*(X1-X0),ta=(x,z,col,b)=>{tono(x,z,col);col.lerp(TF,b);return col;};
   const rz=(x,d)=>rug*(.035*Math.sin(x*4.3+1)+.02*Math.sin(x*9.7-d*1.3))*(1+1.2*w);
   this.del((u,v,c)=>{const x=hx(u),zf=zFf(x,w),z=z0+(zf-z0)*v,y=hf(x,z);ta(x,z,c,.55*sm(.9,1,v));return [x,y,z,x,z];});
   this.mf((u,v,c)=>{const x=hx(u),zf=zFf(x,w),y0=hf(x,zf),y1=-D(x,w),y=y0+(y1-y0)*v;capa(-y,x,c);return [x,y,zf+(v>0&&v<1?rz(x,-y):0)+.10*v,x,y];});
   this.pi((u,v,c)=>{const x=hx(u),a=zFf(x,w)+.10,b=zBf(x),z=a+(b-a)*v,y=-D(x,w)+.03*nz(x*1.3,z*1.3)*(v>0&&v<1?1:0);c.copy(TB).lerp(TF,.55+.3*sm(-.6,.8,nz2(x,z)));return [x,y,z,x,z];});
   this.mb((u,v,c)=>{const x=hx(u),zb=zBf(x),y0=hf(x,zb),y1=-D(x,w),y=y1+(y0-y1)*v;capa(-y,x,c);return [x,y,zb,x,y];});
   this.de((u,v,c)=>{const x=hx(u),zb=zBf(x),z=zb+(z1-zb)*v,y=hf(x,z);ta(x,z,c,.5*(1-sm(0,.12,v)));return [x,y,z,x,z];});}});
 const Z=zanjaDe('zj_',X0,X1,NU,zF,zB,FON,-6.5,5,1);
 const Z2=zanjaDe('zv_',-12,2.5,58,x=>-17.55+.3*Math.min(0,Math.sin((x-2.5)*.4)),x=>-16.45+.3*Math.min(0,Math.sin((x-2.5)*.4)),x=>.02+1.28*sm(-11.95,-10.6,x),-19,-15,.6);Z2.haz(0);
 {const pz=z=>sm(-24,-20.6,z)*(1-sm(-13.4,-10,z)),HB=1.55,cara=(n,za,zb,nu)=>tira(n,nu,14)((u,v,c)=>{const z=za+(zb-za)*u,y0=hf(2.5,z),y=y0-(HB*pz(z)+y0)*v;capa(-y,z*.7,c);return [2.5+(v>0&&v<1&&Math.abs(z+17)>.7?.03*Math.sin(z*4.7+v*3):0),y,z,z,y];});
  cara('zv_muro_1',-24,-17.55,40);cara('zv_muro_2',-16.45,-10,40);
  tira('zv_muro_3',6,2)((u,v,c)=>{const z=-17.55+1.1*u,y=-1.27-.30*v;capa(-y,z,c);return [2.5,y,z,z,y];});
  tira('zv_piso_b',56,38)((u,v,c)=>{const z=-24+14*u,x=2.5+9.5*v,k=pz(z)*(1-sm(6.5,12,x)),y=hf(x,z)*(1-k)-HB*k;tono(x,z,c);c.lerp(TB,k*.6);return [v===0?2.49:x,y,z,x,z];});}
 let wAct=-1;G.zanja=w=>{if(w===wAct)return;wAct=w;Z.haz(w);};
 // piso de «casa de muñecas»: solo cuando la cámara está metida detrás y se esconde la pared de atrás (hide 'atr_')
 {const m=tira('piso_corte',40,20);G.piso_corte.visible=false;G.pisoCorte=(on,w)=>{G.piso_corte.visible=!!on;if(on)m((u,v,c)=>{const x=-7+14*u,z=zB(x)+v*8.4,y=-FON(x,w)+.03*nz(x*1.3,z*1.3)*(v>0?1:0);c.copy(TB).lerp(TF,.55+.3*sm(-.6,.8,nz2(x,z)));return [x,y,z,x,z];});};}
 {const a=OBJ('agua',0,{sh:0});for(const [cx,cz,r] of CRA){a.torno([[r*.98,-.05],[r*.98,0],[0,0]],[cx,WY,cz],'agua',[0,0,0],36);for(const [dx,dz,l] of [[-.5,.5,.9],[.4,-.3,.7],[-.1,-.9,.5],[.7,.7,.45]])a.ell([cx+dx*r*.6,WY+.005,cz+dz*r*.6],[l*.5,.012,.05],'aguaB');}a.fin();}

 // ================= EL TANQUE (origen: el suelo, en el centro; morro hacia +z; 5,4 de largo, 3 de ancho, 3,1 de alto) =================
 const TK=new THREE.Group();TK.name='tanque';scene.add(TK);G.tanque=TK;
 {const h=OBJ('tk_casco');
  h.pris([[-2.45,.95],[-2.2,.52],[1.75,.52],[2.32,.98],[2.2,1.36],[-2.45,1.36]],1.78,[0,0,0],'ac',[0,-PI/2,0]);
  h.box([0,.5,-.2],[1.5,.05,3.4],'acO');h.box([0,.47,.6],[.9,.05,.9],'acM');h.box([0,.47,-1.1],[1.0,.05,1.2],'acM');                       // la panza
  for(const s of [-1,1])for(let i=0;i<9;i++)h.ell([s*.68,.475,-1.75+i*.42],[.05,.03,.05],'rem');for(const z of [.25,.95,-.6,-1.6])for(const x of [-.36,.36])h.ell([x,.44,z],[.045,.03,.045],'rem');
  for(const s of [-1,1]){h.box([s*1.21,1.64,-.05],[.72,.07,5.0],'acC');h.pris([[2.42,1.675],[2.86,1.36],[2.86,1.29],[2.42,1.605]],.72,[s*1.21,0,0],'acC',[0,-PI/2,0]);h.pris([[-2.52,1.675],[-2.82,1.44],[-2.82,1.37],[-2.52,1.605]],.72,[s*1.21,0,0],'acC',[0,-PI/2,0]);}
  // cuerpo de arriba: hueco por dentro para que se vea al conductor
  h.box([0,1.62,-.62],[2.3,.62,1.5],'ac',undefined,.05);h.box([0,2.06,-.62],[2.3,.32,1.5],'ac');
  for(const s of [-1,1])h.box([s*.98,1.76,.72],[.34,.80,1.5],'ac',undefined,.04);h.box([0,2.17,.62],[2.3,.10,1.72],'acC',undefined,.03);h.box([0,1.37,1.42],[1.7,.10,.14],'acC');
  h.box([0,1.76,.16],[1.66,.78,.06],'dentro');h.box([0,1.40,.8],[1.66,.05,1.3],'dentro');h.ell([.55,1.86,.21],[.06,.06,.03],'luz8');h.cyl([-.55,1.55,.22],[-.55,1.9,.22],.03,'acero8');h.ell([-.55,1.92,.24],[.06,.06,.06],'oxi');
  h.pris([[1.5,1.34],[1.5,1.52],[2.12,1.38],[2.22,1.30]],1.72,[0,0,0],'acC',[0,-PI/2,0]);
  for(let i=0;i<7;i++)h.ell([-.75+i*.25,1.44,1.84],[.035,.035,.035],'rem');for(let i=0;i<6;i++)h.ell([-.7+i*.28,1.15,2.28],[.04,.04,.035],'rem');
  for(const s of [-1,1])for(let i=0;i<4;i++){h.ell([s*1.16,1.98,-1.2+i*.42],[.03,.035,.035],'rem');h.ell([s*.98,1.98-i*.17,1.48],[.035,.035,.025],'rem');}
  // capó del motor, rejillas, tubos de escape y bártulos
  h.box([0,1.62,-1.9],[1.9,.44,1.05],'acM',undefined,.06);for(let i=0;i<5;i++)h.box([0,1.86,-2.25+i*.17],[1.3,.05,.08],'acO');
  h.box([0,1.05,-2.47],[1.5,.5,.06],'acM');for(let i=0;i<5;i++)for(const y of [.86,1.24])h.ell([-.6+i*.3,y,-2.52],[.04,.04,.03],'rem');
  for(const s of [-1,1]){h.cyl([s*.62,1.62,-2.42],[s*.62,1.62,-2.86],.115,'oxi',.10,16);h.cyl([s*.62,1.62,-2.84],[s*.62,1.62,-2.875],.085,'hue',.085,16);h.box([s*.42,1.0,-2.56],[.16,.2,.12],'hierro8');}
  h.tor([0,.95,-2.58],.12,.03,'hierro8');h.box([1.22,1.80,-1.55],[.5,.28,.95],'tab2');h.box([1.22,1.96,-1.55],[.54,.05,1.0],'tab3');h.cyl([-1.22,1.80,-2.2],[-1.22,1.80,-1.0],.13,'saco2',.13,14);for(const z of [-1.95,-1.3])h.tor([-1.22,1.80,z],.135,.018,'oxi');
  for(const s of [-1,1]){h.cyl([s*1.22,1.66,2.0],[s*1.22,1.80,2.0],.04,'acO');h.cyl([s*1.22,1.90,1.92],[s*1.22,1.90,2.12],.15,'acO',.17,18);h.cyl([s*1.22,1.90,2.10],[s*1.22,1.90,2.135],.14,'cris8',.14,18);}
  h.fin(TK);
  // ventanuco del conductor: la chapa levantada se le ve la cara; bajada queda una rendija
  const v=OBJ('tk_visor');v.box([0,-.36,.03],[1.60,.72,.07],'acC',undefined,.03);v.cyl([-.76,0,0],[.76,0,0],.05,'acO');for(const x of [-.68,0,.68])v.ell([x,-.60,.07],[.035,.035,.02],'rem');v.box([0,-.28,.07],[.84,.08,.02],'hue');v.fin(TK,[0,2.11,1.50]);
  // torreta
  const T=new THREE.Group();T.name='tk_torre';TK.add(T);T.position.set(0,2.22,-.25);G.tk_torre=T;
  const t=OBJ('tk_torreta');t.torno([[0,0],[.98,0],[1.02,.06],[.98,.12],[.95,.14],[.90,.62],[.80,.78],[.55,.84],[0,.86]],[0,0,0],'ac',[0,0,0],30);t.tor([0,.10,0],1.0,.045,'acO',[PI/2,0,0]);
  for(let i=0;i<18;i++){const a=i/18*2*PI;t.ell([Math.sin(a)*.955,.22,Math.cos(a)*.955],[.035,.035,.035],'rem');}
  t.box([0,.42,.80],[.78,.52,.32],'acC',undefined,.06);for(const s of [-1,1])for(const y of [.24,.6])t.ell([s*.31,y,.97],[.035,.035,.03],'rem');t.box([0,.44,-.98],[.9,.36,.34],'acM',undefined,.05);
  t.cyl([0,.84,-.18],[0,.98,-.18],.46,'acO',.44,24);t.fin(T);
  const c=OBJ('tk_canon');c.cyl([0,0,0],[0,0,.5],.20,'acO',.17,20);c.cyl([0,0,.4],[0,0,2.7],.125,'acC',.115,20);c.cyl([0,0,2.62],[0,0,2.98],.175,'acO',.175,20);c.cyl([0,0,2.975],[0,0,2.99],.105,'hue',.105,18);for(const z of [2.66,2.94])c.tor([0,0,z],.175,.02,'acC');c.fin(T,[0,.42,.90]);
  const e=OBJ('tk_trampa');e.cyl([0,0,.40],[0,.075,.40],.42,'acC',.40,26);e.cyl([0,.075,.40],[0,.10,.40],.20,'acO',.19,20);e.box([0,.13,.62],[.26,.04,.05],'hierro8');for(const s of [-1,1])e.box([s*.12,.10,.62],[.04,.07,.05],'hierro8');for(let i=0;i<8;i++){const a=i/8*2*PI;e.ell([Math.sin(a)*.33,.08,.40+Math.cos(a)*.33],[.03,.025,.03],'rem');}for(const s of [-1,1])e.box([s*.16,.04,-.03],[.1,.08,.14],'acO');e.fin(T,[0,.98,-.58]);
 }
 // cadenas: eslabones que dan la vuelta de verdad (estado.rueda = metros)
 const RU=[[2.12,.93,.46],[1.42,.34,.28],[.72,.34,.28],[0,.34,.28],[-.72,.34,.28],[-1.42,.34,.28],[-2.10,.90,.44]],GRE=.06,CAD=[];
 {const pts=[];for(const [z,y,r] of RU)for(let i=0;i<72;i++){const a=i/72*2*PI;pts.push([z+(r+GRE)*Math.cos(a),y+(r+GRE)*Math.sin(a)]);}
  pts.sort((a,b)=>a[0]-b[0]||a[1]-b[1]);const cr=(o,a,b)=>(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0]),lo=[],up=[];for(const p of pts){while(lo.length>1&&cr(lo[lo.length-2],lo[lo.length-1],p)<=0)lo.pop();lo.push(p);}for(const p of pts.slice().reverse()){while(up.length>1&&cr(up[up.length-2],up[up.length-1],p)<=0)up.pop();up.push(p);}
  const H=lo.slice(0,-1).concat(up.slice(0,-1));let L=0;const S=H.map((p,i)=>{const q=H[(i+1)%H.length],l=Math.hypot(q[0]-p[0],q[1]-p[1]),o={p,q,l,s:L};L+=l;return o;});const N=Math.round(L/.27),PA=L/N;G.CADL=L;
  const en=s=>{s=((s%L)+L)%L;let k=S.length-1;for(let i=0;i<S.length;i++)if(S[i].s+S[i].l>=s){k=i;break;}const o=S[k],u=(s-o.s)/o.l;return [o.p[0]+(o.q[0]-o.p[0])*u,o.p[1]+(o.q[1]-o.p[1])*u];};
  const base=new RoundedBoxGeometry(.60,.085,PA*.90,2,.02),garra=new RoundedBoxGeometry(.62,.085,.075,1,.02);garra.translate(0,-.065,0);const di=new RoundedBoxGeometry(.10,.10,.08,1,.015);di.translate(0,.07,0);
  const lim=g=>{g=g.toNonIndexed();for(const k of Object.keys(g.attributes))if(k!=='position'&&k!=='normal')g.deleteAttribute(k);return g;};
  for(const sx of [-1,1]){const gr=new THREE.Group();gr.name='tk_cadena';gr.position.x=sx*1.21;TK.add(gr);const ms=[];
   for(const [g,col] of [[mergeGeometries([lim(base),lim(di)]),0x5a524c],[lim(garra),0x84776a]]){const m=new THREE.InstancedMesh(g,new THREE.MeshToonMaterial({color:col,gradientMap:GRAD}),N);m.castShadow=m.receiveShadow=true;m.frustumCulled=false;let k=g.clone();k.deleteAttribute('normal');k=mergeVertices(k,1e-3);k.computeVertexNormals();const t=new THREE.InstancedMesh(k,inkDe({color:col}),N);t.frustumCulled=false;gr.add(m,t);ms.push(m,t);}CAD.push(ms);}
  const O=new THREE.Object3D();G.cadenas=s=>{for(const ms of CAD){for(let i=0;i<N;i++){const a=en(i*PA-s),b=en(i*PA-s+PA*.5),c=en(i*PA-s-PA*.5),tz=b[0]-c[0],ty=b[1]-c[1];O.position.set(0,a[1],a[0]);O.rotation.set(-Math.atan2(ty,tz),0,0);O.updateMatrix();for(const m of ms)m.setMatrixAt(i,O.matrix);}for(const m of ms)m.instanceMatrix.needsUpdate=true;}
   for(const [g,r] of RUE)g.rotation.x=s/r;};}
 // la fila de abajo de la cadena se queda quieta en el suelo mientras el tanque avanza: por eso los eslabones van hacia -z por abajo (s crece = avanza)
 const RUE=[];RU.forEach(([z,y,r],i)=>{for(const sx of [-1,1]){const o=OBJ('tk_rueda'),gr=(i===0||i===6);o.cyl([-.17,0,0],[.17,0,0],r-.03,gr?'acM':'goma',r-.03,26);o.cyl([.17*sx,0,0],[.21*sx,0,0],r*.72,gr?'ac':'acM',r*.72,24);o.cyl([.2*sx,0,0],[.27*sx,0,0],r*.26,'acO',r*.22,16);const n=gr?8:5;for(let k=0;k<n;k++){const a=k/n*2*PI;if(gr)o.cyl([.205*sx,Math.cos(a)*r*.52,Math.sin(a)*r*.52],[.222*sx,Math.cos(a)*r*.52,Math.sin(a)*r*.52],r*.13,'hue',r*.13,12);else o.ell([.215*sx,Math.cos(a)*r*.46,Math.sin(a)*r*.46],[.025,.035,.035],'rem');}
   const g=o.fin(TK,[sx*1.21,y,z]);RUE.push([g,r]);}});
 G.noche=k=>{matT.emissive.set(0x10468c);matT.emissiveIntensity=.30*k;};G.estado=s=>{G.noche(window.__night||0);G.zanja(s.zanja??0);G.pisoCorte(s.corte,s.zanja??0);G.cadenas(s.rueda??0);G.tk_visor.rotation.x=-(s.visor??2.05);G.tk_torre.rotation.y=s.torre??0;G.tk_canon.rotation.x=s.canon??0;G.tk_trampa.rotation.x=-(s.trampa??0);G.listones.position.y=-FON(0,s.zanja??0);G.escala.visible=!!s.escala;G.puesto.visible=!!s.puesto;{const n=s.ref??((s.zanja??0)>.9?8:0);for(let i=0;i<8;i++){const u=Math.max(0,Math.min(1,n-i)),o=G['atr_ref'+i];o.visible=u>0;o.position.z=-.5*(1-u);}}if(s.corte)scene.traverse(o=>{if(/^atr_/.test(o.name))o.userData.oc=1;});};
 // ================= PAREDES, SACOS =================
 const TB3=['tab','tab2','tab3'],ang=x=>-Math.atan(pend(x));
 for(let k=0;k<7;k++){const p=OBJ('pf'+k);for(let i=0;i<8;i++)p.box([.012*Math.sin(i*3+k),.115+i*.222,.03+.014*((i+k)%2)],[1.02,.205,.06],TB3[(i*2+k)%3],[0,0,.012*Math.sin(i*5+k*2)]);p.cyl([.5,0,.11],[.5,1.94,.11],.062,'posteM',.055,10);p.cyl([-.02,.02,.10],[-.02,1.86,.10],.045,'posteM',.04,10);for(let i=0;i<8;i++)for(const x of [-.44,.42])p.ell([x,.115+i*.222,.07],[.018,.018,.012],'hierro8');p.fin(scene,[-3+k,-1.57,-.40]);
  const s=OBJ('sf'+k);for(let j=0;j<3;j++)for(let i=0;i<2;i++)s.saco8([-.25+i*.5+(j%2?.2:0),.12+j*.19,-.06-.02*j+.03*Math.sin(i*3+j+k)],['saco','saco2','saco3'][(i+j+k)%3],[0,.1*Math.sin(k*2+i),.04*Math.sin(k+i*4)]);s.fin(scene,[-3+k,0,-.72]);}
 {const w=OBJ('ent'),b=OBJ('atr_tablas'),sa=OBJ('sacos_f'),sb=OBJ('atr_sacos'),du=OBJ('pasarela'),PZ=.62;
  // forro de tablones horizontales, por paños que siguen el recodo; postes cada dos paños
  for(let x=-13.0,k=0;x<13.0;x+=PZ,k++){const xm=x+PZ/2,a=ang(xm),c=Math.cos(a),L=PZ/c+.03;
   if(Math.abs(xm)>3.62){for(let i=-1;i<7;i++)w.box([xm,-1.25+i*.222,zF(xm,0)+.20+.012*((i+k)%2)],[L,.205,.06],TB3[(i*2+k+3)%3],[0,a,.008*Math.sin(i*5+k)]);if(k%2)w.cyl([x,-1.56,zF(x,0)+.29],[x,.36,zF(x,0)+.29],.06,'posteM',.055,10);}
   const cerca=Math.abs(xm)<3.7;for(let i=-1;i<7;i++)if(!cerca||i>3||(i+k)%3)b.box([xm,-1.25+i*.222,zB(xm)-.06-.012*((i+k)%2)],[L,.205,.06],TB3[(i*2+k+4)%3],[0,a,.008*Math.sin(i*4+k)]);if(k%2)b.cyl([x,cerca?-2.2:-1.56,zB(x)-.13],[x,.30,zB(x)-.13],.06,'posteM',.055,10);}
  for(let x=-12.55;x<12.8;x+=.95)for(let j=0;j<3;j++)for(let i=0;i<2;i++){const xx=x-.25+i*.5+(j%2?.2:0);if(Math.abs(xx)>3.6)sa.saco8([xx,.12+j*.19+hf(xx,zF(xx,0)-.25),zF(xx,0)-.25-.02*j],['saco','saco2','saco3'][(i+j+Math.round(x*3)+99)%3],[0,ang(xx)+.1*Math.sin(xx*4),0]);if(j<2)sb.saco8([xx,.12+j*.19+hf(xx,zB(xx)+.25),zB(xx)+.27+.02*j],['saco2','saco','saco3'][(i+j+Math.round(x*3)+99)%3],[0,ang(xx),0]);}
  w.fin();b.fin();sa.fin();sb.fin();
  // suelo de listones: la parte del centro baja con el fondo cuando él cava
  const lis=(o,x0,x1,z)=>{for(let x=x0;x<x1;x+=.215){const k=Math.round(x*7+99);o.box([x,.075,z(x)+.02*Math.sin(k*3)],[.15,.045,.74],k%2?'lis':'lis2',[0,ang(x)+.03*Math.sin(k*2),0]);}};
  for(const s of [-1,1])lis(du,s>0?3.5:-13.4,s>0?13.4:-3.5,x=>zc(x));for(let x=-13;x<13;x+=.6)if(Math.abs(x)>3.7)for(const d of [-.24,.24])du.box([x,.025,zc(x)+d/Math.cos(ang(x))],[.62/Math.cos(ang(x)),.06,.06],'tab2',[0,ang(x),0]);du.fin(scene,[0,-1.55,0]);
  const dc=OBJ('listones');lis(dc,-3.4,3.45,()=>.04);for(const d of [-.24,.24])dc.box([0,.025,.04+d],[6.9,.06,.06],'tab2');dc.fin(scene,[0,-1.55,0]);
  // escalera de mano apoyada en la pared de delante
  const es=OBJ('escala');for(const s of [-1,1])es.cyl([s*.21,0,.36],[s*.19,2.15,-.12],.034,'ref1',.03,8);for(let i=0;i<7;i++){const u=(i+.7)/7.3;es.cyl([-.25,2.15*u,.36-.48*u],[.25,2.15*u,.36-.48*u],.026,'ref2',.026,8);}es.fin(scene,[-1.75,-1.55,-.30]);
  // refugio con lona: uno en la pared de atrás y otro en la de delante, ya pegado al recodo
  const refu=(n,x,z,s)=>{const o=OBJ(n);o.box([0,.62,-.03],[1.0,1.24,.06],'negro8');for(const q of [-1,1])o.box([q*.55,.66,.06],[.15,1.36,.17],'posteM');o.box([0,1.36,.08],[1.40,.17,.22],'ref2');o.box([0,1.50,.03],[1.2,.09,.2],'tab3');
   for(let i=0;i<5;i++){const u=i/4;o.pris([[-.12,0],[.12,0],[.115,1.26-.05*u],[-.115,1.26]],.05,[-.42+i*.145,.05+.05*u,.13+.035*(i%2)],i%2?'lonaV':'lonaO',[0,(i%2?-.25:.25),.03*i]);}o.cyl([-.56,1.30,.17],[.56,1.30,.17],.02,'alam');o.cyl([.36,.30,.16],[.36,.30,.17],.01,'alam');
   const g=o.fin(scene,[x,-1.55,z]);g.rotation.y=s;return g;};refu('atr_refu',-2.35,.38,PI);refu('refu',4.35,-.30,0);}
 // refuerzo de la pared de atrás con las tablas derribadas: siete tablones que va clavando (estado.ref = cuántos) y dos puntales en aspa
 {const N=8;for(let i=0;i<N;i++){const r=OBJ('atr_ref'+i);if(i<6){r.box([.05*Math.sin(i*2),-2.02+i*.345,.36-.02*(i%2)],[6.5-.35*(i%2),.315,.09],i%2?'ref1':'ref2',[0,0,.010*Math.sin(i*3)]);for(const x of [-2.9,-1.45,0,1.45,2.9])r.ell([x,-2.02+i*.345,.305-.02*(i%2)],[.035,.035,.02],'hierro8');}
   else for(const x of i===6?[-2.2,.75]:[-.75,2.2])r.box([x,-1.12,.27],[.20,2.35,.09],'tab3',[0,0,i===6?.0:.0]);r.fin();}}

 {const w=OBJ('zv_tablas'),z1=x=>-17.55+.3*Math.min(0,Math.sin((x-2.5)*.4));for(let x=-9,k=0;x<2.4;x+=.6,k++){const xm=Math.min(2.18,x+.3),rota=Math.abs(xm)<1.7;for(const [s,z] of [[1,z1(xm)+.13],[-1,z1(xm)+1.0]]){for(let i=0;i<6;i++)if(!(rota&&i>3))w.box([xm,-1.18+i*.222,z],[.62,.205,.06],TB3[(i*2+k+s+1)%3],[0,0,.012*Math.sin(i*5+k)]);if(k%2)w.cyl([x,-1.3,z+s*.09],[x,rota?-.3:.12,z+s*.09],.055,'posteM',.05,8);}}w.fin();
  for(const y of [-.35,-.95])for(const [s,z] of [[1,z1(0)+.18],[-1,z1(0)+1.0]])w.box([1.0,y,z],[2.8,.11,.05],'tab',[0,0,0]);w.fin();
  const q=OBJ('zv_sacos');for(const x of [-3.2,-3.9,-4.6,-5.4,-6.2,-7])for(const [z,j] of [[-15.95,0],[-15.95,1],[-18.1,0],[-18.1,1]])q.saco8([x+(j?.3:0),.12+j*.2,z],['saco','saco2','saco3'][Math.round(-x*3+j)%3],[0,.1*Math.sin(x*5),0]);for(const [x,z,r] of [[-2.0,-15.7,.5],[-2.3,-15.2,1.2],[1.9,-15.5,.2]])q.saco8([x,.10,z],'saco2',[0,r,0]);
  for(const [x,z,r] of [[1.9,-18.5,.5],[-2.1,-18.8,-.4],[2.0,-14.9,1.0]])q.box([x,.04,z],[1.3,.05,.17],'tab2',[0,r,.04]);q.fin();}
 // rodadas del tanque hasta donde está parado
 {const r=OBJ('rodadas',0,{sh:0});for(const s of [-1,1])for(let z=-40;z<-13.6;z+=.34)if(z<-17.8||z>-16.2)r.box([s*1.21,hf(s*1.21,z)+.012,z],[.58,.03,.2],'barro8');r.fin();}
 // ================= FONDO: molino roto, árboles pelados, globo, casas =================
 {const m=OBJ('molino'),[x,z]=[-7.6,-36],y=hf(x,z)-.2;m.torno([[2.3,0],[2.1,2.5],[1.65,5.4],[1.55,5.7],[0,5.7]],[x,y,z],'cal8',[0,0,0],14);for(const [a,h] of [[.3,1.2],[-.5,3.1],[.6,4.4]])m.box([x+Math.sin(a)*2,y+h,z+Math.cos(a)*1.95],[.5,.35,.3],'piedra8',[0,a,0]);m.box([x+.2,y+.9,z+2.2],[.9,1.8,.3],'puer');m.box([x-.35,y+3.6,z+1.85],[.55,.7,.25],'vent');
  m.torno([[1.85,0],[1.1,1.2],[.2,2.1],[0,2.15]],[x+.12,y+5.6,z],'tejaO',[.05,0,-.16],12);const c=[x+.3,y+5.9,z+2.0];m.cyl([x,y+5.8,z],[c[0],c[1],c[2]+.2],.16,'aspa');
  for(const [a,l] of [[.5,4.3],[2.1,4.3],[3.64,1.5],[5.2,2.6]]){const d=[Math.cos(a),Math.sin(a)],P=k=>[c[0]+d[0]*k,c[1]+d[1]*k,c[2]];m.cyl(P(0),P(l),.09,'aspa',.05,8);for(let k=1.0;k<l-.2;k+=.55)m.box([c[0]+d[0]*k-d[1]*.32,c[1]+d[1]*k+d[0]*.32,c[2]],[.75,.07,.06],'aspa',[0,0,a+PI/2]);if(l>2){const n=l-.7;m.box([c[0]+d[0]*(1+n/2-.2)-d[1]*.68,c[1]+d[1]*(1+n/2-.2)+d[0]*.68,c[2]],[n-.2,.07,.06],'aspa',[0,0,a]);}}m.fin();}
 const arbol=(o,x,z,H,sem)=>{let k=sem;const R=()=>{k=(k*16807)%2147483647;return k/2147483647;};const y=hf(x,z)-.2,h=H*(.42+.22*R()),r=H*.055,t=[x+(R()-.5)*.5,y+h,z];o.cyl([x,y,z],t,r*1.25,'tronco8',r*.8,9);   // tronco partido: punta de astillas claras y un muñón
  for(let i=0;i<5;i++){const a=i*1.26+R(),l=.35+.75*R();o.pris([[-r*.42,0],[r*.42,0],[(R()-.5)*r*.5,l]],r*.5,[t[0]+Math.cos(a)*r*.45,t[1]-.06,t[2]+Math.sin(a)*r*.45],i%3?'tronco8':'astil',[0,a,(R()-.5)*.3]);}
  const n=1+(sem%2);for(let i=0;i<n;i++){const s=(i?-1:1)*(sem%3?1:-1),u=.45+.3*R(),p=[x+(t[0]-x)*u,y+h*u,z],q=[p[0]+s*(.7+.6*R()),p[1]+.5+.6*R(),z+.1];o.cyl(p,q,r*.5,'tronco8',r*.32,7);o.cono(q,r*.30,.28,'astil',5);}};
 const arbolViejo=(o,x,z,H,sem)=>{let k=sem;const R=()=>{k=(k*16807)%2147483647;return k/2147483647;};const r=(p,d,l,g,n)=>{const q=[p[0]+d[0]*l,p[1]+d[1]*l,p[2]+d[2]*l];o.cyl(p,q,g,'tronco8',g*.62,8);if(n<1)return;const m=n>1?3:2;for(let i=0;i<m;i++){const a=R()*6.28,v=V(d[0]+Math.cos(a)*.75,d[1]*.8+.25,d[2]+Math.sin(a)*.45).normalize();r(i?[p[0]+d[0]*l*(.62+.3*R()),p[1]+d[1]*l*(.62+.3*R()),p[2]+d[2]*l*.8]:q,[v.x,v.y,v.z],l*(.5+.15*R()),g*.55,n-1);}};r([x,hf(x,z)-.2,z],[.06*(R()-.5),1,0],H*.5,H*.05,2);};
 {const t=OBJ('arboles');[[4.2,-27.5,6.5,11],[5.6,-27,7.5,23],[-4.4,-22,6.5,38],[-9.5,-20.5,7,37],[-17,-13,6.5,41],[15,-9,7,53],[-13,9,6,61],[12,13,7,71],[3,17,6,83],[-23,-2,7,97],[24,3,7,101],[-28,-36,8,113],[20,-38,8,127],[17,-23,6,131],[-6,24,7,139]].forEach(a=>arbol(t,...a));t.fin();}
 {const g=OBJ('globo'),c=[7.2,15.5,-52];g.ell(c,[4.2,1.75,1.75],'globo',[0,.35,.10],22);for(const [a,s] of [[.35,1]]){g.ell([c[0]-3.6,c[1]+.6,c[2]+1.3],[1.3,1.5,.3],'globo2',[0,.35,.5]);g.ell([c[0]-3.6,c[1]-1.0,c[2]+1.3],[1.2,1.1,.3],'globo2',[0,.35,-.4]);g.ell([c[0]-3.4,c[1]-.1,c[2]+2.2],[1.2,.35,1.3],'globo2',[0,.35,0]);}g.box([c[0]+.2,c[1]-2.6,c[2]],[1.2,.6,.7],'tab2');for(const x of [-.9,.1,1.2])g.cyl([c[0]+x*1.2,c[1]-1.5,c[2]],[c[0]+.2+x*.4,c[1]-2.3,c[2]],.03,'aspa');g.cyl([c[0]+.2,c[1]-2.9,c[2]],[c[0]+1.5,hf(c[0]+1.5,c[2]),c[2]],.03,'aspa');g.fin();}
 // casas en ruinas: muros comidos con huecos de ventana, vigas al aire y escombros
 const ruina=(o,x,z,an,al,ry,f,sem)=>{let k=sem;const R=()=>{k=(k*16807)%2147483647;return k/2147483647;};const y=hf(x,z)-.4,c=Math.cos(ry),s=Math.sin(ry),P=(a,b,d)=>[x+a*c+d*s,y+b,z-a*s+d*c];
  const muro=(L,pts,hu,pos,r,m)=>{const sh=new THREE.Shape();pts.forEach(([a,b],i)=>i?sh.lineTo(a*L,b*al):sh.moveTo(a*L,b*al));sh.closePath();for(const [a,b,w,h] of hu){const q=new THREE.Path();q.moveTo(a*L-w/2,b);q.lineTo(a*L-w/2,b+h);q.lineTo(a*L+w/2,b+h);q.lineTo(a*L+w/2,b);q.closePath();sh.holes.push(q);}const g=new THREE.ExtrudeGeometry(sh,{depth:.34,bevelEnabled:false});g.translate(0,0,-.17);const p=P(...pos);g.applyMatrix4(new THREE.Matrix4().compose(V(...p),new THREE.Quaternion().setFromEuler(new THREE.Euler(0,r,0)),V(1,1,1)));o.put(g,m);};
  muro(an,[[-.5,0],[.5,0],[.5,.42],[.42,.40],[.36,.58],[.24,.55],[.17,.80],[.05,.76],[-.02,1.0],[-.14,1.12],[-.20,1.02],[-.30,1.22],[-.42,1.16],[-.5,1.28]],[[-.30,al*.42,.8,1.0],[.10,al*.30,.8,1.0],[-.08,.05,.9,.05]],[0,0,1.8],ry,f);
  muro(3.6,[[-.5,0],[.5,0],[.5,1.28],[.36,1.24],[.22,1.45],[.02,1.38],[-.12,1.05],[-.30,1.0],[-.38,.70],[-.5,.66]],[[.16,al*.5,.7,.9]],[-an/2+.17,0,0],ry-PI/2+PI,'ruiO');
  muro(an,[[-.5,0],[.5,0],[.5,.30],[.3,.34],[.12,.62],[-.05,.58],[-.2,.9],[-.5,1.0]],[],[0,0,-1.8],ry,'ruiO');
  for(const [a,b] of [[-.36,1.05],[-.12,.92]]){const p=P(an*a,al*b,1.9),q=P(an*a+.5,al*(b-.32),-1.6);o.cyl(p,q,.10,'posteM',.09,7);}
  for(let i=0;i<9;i++)o.rock(P((R()-.35)*an*.95,.38+.1*R(),2.2+1.1*R()),[.25+.35*R(),.18+.2*R(),.25+.25*R()],i%2?f:'ruiO',[R(),R()*3,0]);};
 {const c=OBJ('casas');[[8.6,-38,6.5,3.6,.25,'cal8',5],[18,-50,6,3.4,-.3,'cal8',9],[-17,-42,6.5,3.8,.45,'cal8',13],[-9,27,6.5,3.6,2.8,'cal8',17],[10,31,6,3.4,3.4,'cal8',21],[-26,-15,6.5,3.6,1.45,'cal8',25],[-31,3,6,3.4,1.6,'cal8',29],[31,-13,6,3.4,-1.5,'cal8',33],[33,6,6,3.4,-1.7,'cal8',37]].forEach(a=>ruina(c,...a));c.fin();}
 // alambrada: pocos caballetes grandes con tres vueltas de alambre cada uno
 {const cab=(o,x,z,ry,l=1.5)=>{const y=hf(x,z),c=Math.cos(ry),s=Math.sin(ry),P=(a,b,d)=>[x+a*c+d*s,y+b,z-a*s+d*c];for(const q of [-1,1]){o.cyl(P(q*l/2,-.05,-.42),P(q*l/2,.98,.34),.05,'posteM',.045,8);o.cyl(P(q*l/2,-.05,.42),P(q*l/2,.98,-.34),.05,'posteM',.045,8);}o.cyl(P(-l/2-.15,.52,0),P(l/2+.15,.52,0),.05,'posteM',.05,8);
   const N=66,pt=[];for(let i=0;i<=N;i++){const u=i/N,a=u*2*PI*3.5;pt.push(V(...P(-l/2+l*u,.55+.40*Math.sin(a),.40*Math.cos(a))));}o.put(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pt),130,.014,5),'alam');
   for(let i=2;i<N;i+=5){const p=pt[i];for(const w of [.8,-.8])o.cyl([p.x-.05,p.y-.05*w,p.z-.02],[p.x+.05,p.y+.05*w,p.z+.02],.009,'alam',.009,4);}};
  const o=OBJ('alambrada',2);[[2.55,-4.75,.15],[-2.65,-4.85,-.2],[-6.6,-3.9,.1],[6.9,-3.4,-.15],[-3.4,-9.2,.25],[-5.8,-14.2,.1],[3.0,-9.0,-.2],[-11,-5.5,.3],[12,-8,-.2],[-3.6,-19.8,.1],[-3,6.5,.1],[4,7,-.1]].forEach(a=>cab(o,...a));o.fin();}
 {const h=OBJ('matojos',0,{sh:0});let k=7;const R=()=>{k=(k*16807)%2147483647;return k/2147483647;};for(let i=0;i<46;i++){const x=-34+68*R(),z=-42+60*R();if(Math.abs(x)<2.4&&z<-3||Math.abs(z)<4.6&&Math.abs(x)<9||CRA.some(([a,b,r])=>Math.hypot(x-a,z-b)<r*1.1)||(x>2&&x<17&&z>-24.5&&z<-9.5)||(Math.abs(z+17)<2.4&&Math.abs(x)<12))continue;const y=hf(x,z);for(let j=0;j<4;j++)h.cono([x+(R()-.5)*.34,y-.03,z+(R()-.5)*.25],.05,.24+.2*R(),j%2?'hierba':'hierba2',5);}h.fin();
  const p=OBJ('piedras');for(let i=0;i<26;i++){const x=-22+44*R(),z=-34+46*R();if(Math.abs(x)<2.8||Math.abs(z)<5&&Math.abs(x)<10||(x>2&&x<12&&z>-24&&z<-10))continue;p.rock([x,hf(x,z)+.05,z],[.2+.25*R(),.14+.14*R(),.2+.2*R()],'piedra8',[R(),R()*3,0]);}p.fin();}
 // faroles colgados de un clavo en la pared de atrás y en los recodos
 for(const [i,[x,z]] of [[-2.2,.36],[2.4,.36],[6.6,2.0],[-6.6,2.0]].entries()){const f=OBJ((i<2?'atr_farol':'farol')+i);f.cyl([0,-.13,0],[0,-.10,0],.10,'hierro8',.10,14);f.cyl([0,-.10,0],[0,.10,0],.075,'luz8',.075,14);f.cyl([0,.10,0],[0,.17,0],.10,'hierro8',.04,14);for(let a=0;a<4;a++)f.cyl([.085*Math.cos(a*1.57),-.1,.085*Math.sin(a*1.57)],[.085*Math.cos(a*1.57),.1,.085*Math.sin(a*1.57)],.012,'hierro8');f.tor([0,.21,0],.05,.01,'hierro8');f.fin(scene,[x,-.40,z]);}

 // ================= COSAS SUELTAS (se colocan con pos/rot) =================
 {const m=(n,r,h)=>{const o=OBJ(n);o.torno([[r,0],[r*.86,h*.22],[r*.55,h*.62],[r*.22,h*.93],[0,h]],[0,0,0],'barroC',[0,0,0],14);for(let i=0;i<14;i++){const a=i*2.4,d=r*(.5+.62*((i*.618)%1));o.rock([Math.sin(a)*d,Math.max(.03,h*(1-d/r)*.9),Math.cos(a)*d],[.10+.06*(i%3),.08,.10],i%2?'barro8':'barroC',[i,i*2,0]);}o.fin(scene,[0,-40,0]);};m('monton1',1.15,.95);m('monton2',.8,.6);}
 // ventana que «instalan»: dos estacas, marco y dos postigos con bisagra (vent_i, vent_d)
 {const o=OBJ('ventana'),cy=1.28;for(const s of [-1,1]){o.box([s*.43,.86,0],[.09,1.72,.08],'tab',undefined,.015);o.box([s*.43,1.745,0],[.13,.05,.12],'tab3',undefined,.01);}
  o.box([0,cy+.38,0],[.95,.10,.10],'tab');o.box([0,cy-.38,.03],[1.02,.09,.17],'tab3');o.fin(scene,[0,-40,0]);
  for(const [n,s] of [['vent_i',1],['vent_d',-1]]){const h=OBJ(n);h.box([s*.19,0,0],[.37,.66,.035],'puer',undefined,.01);for(const q of [-1,1])h.box([s*.19,q*.20,.026],[.30,.17,.02],'ref1',undefined,.01);h.ell([s*.33,0,.045],[.022,.022,.022],'hierro8');h.fin(scene,[0,-40,0]);}}
 {const o=OBJ('puente');o.box([0,0,0],[.36,.07,3.0],'tab');o.box([.38,0,.05],[.34,.07,2.9],'tab3');for(const z of [-1.1,1.1])o.box([.19,-.06,z],[.78,.06,.14],'tab2');o.fin(scene,[0,-40,0]);}
 {const o=OBJ('carret');o.pris([[-.42,.62],[.46,.62],[.30,.28],[-.24,.28]],.56,[0,0,0],'oxi');o.ell([0,.64,0],[.36,.14,.24],'barroC');for(const s of [-1,1]){o.cyl([-.98,.50,s*.24],[.42,.26,s*.12],.03,'pal');o.cyl([-.22,.30,s*.22],[-.30,0,s*.22],.028,'hierro8');}o.tor([.62,.2,0],.18,.04,'goma');o.cyl([.62,.2,-.12],[.62,.2,.12],.03,'hierro8');for(const s of [-1,1])o.cyl([.40,.28,s*.12],[.62,.2,s*.1],.025,'hierro8');o.fin(scene,[0,-40,0]);}
 {const o=OBJ('cascotes');for(let i=0;i<30;i++){const a=i*2.4,d=.35+1.5*((i*.618)%1);o.rock([Math.sin(a)*d*1.25,.04,Math.cos(a)*d*.8],[.10+.10*((i*.37)%1),.08+.05*(i%3),.11],i%2?'barro8':'barroC',[i,i*2,0]);}o.fin(scene,[0,-40,0]);}
 // salpicón de barro: corona de goterones alrededor del cañón clavado
 {const o=OBJ('salpM'),N=72,K=7,P=[],I=[];for(let k=0;k<=K;k++)for(let i=0;i<=N;i++){const a=i/N*2*PI,u=k/K,pi=Math.pow(.5+.5*Math.cos(a*7+.8*Math.sin(a*2)),1.5),h=.22+.62*pi*(1+.3*Math.sin(a*3+1)),r=.30*(1+1.0*u*u+.22*pi*u);P.push(Math.cos(a)*r,h*Math.sin(u*1.45)-.03,Math.sin(a)*r);}
  for(let k=0;k<K;k++)for(let i=0;i<N;i++){const a=k*(N+1)+i;I.push(a,a+N+1,a+1,a+1,a+N+1,a+N+2);}MAT.barroD={color:0xa87c55,side:THREE.DoubleSide,emissive:0x3a2614,emissiveIntensity:.5};const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setIndex(I);g.computeVertexNormals();o.put(g,'barroD');
  for(let i=0;i<7;i++){const a=(i*2*PI)/7;o.ell([Math.cos(a)*.86,.84+.12*Math.sin(i*3),Math.sin(a)*.86],[.07,.11,.07],'barro8');}o.torno([[1.25,0],[1.0,.10],[.6,.12],[.3,.16],[0,.16]],[0,-.02,0],'barroM',[0,0,0],24);o.fin(scene,[0,-40,0]);G.salpM.scale.setScalar(1.35);}
 // puesto de los mirones (04): parapeto de tablones y sacos en alto, desde donde miran el tanque
 {const o=OBJ('puesto'),X=12.35,zc0=-14.4;for(let k=0;k<6;k++)for(let i=0;i<4;i++)o.box([X+.012*((i+k)%2),.10+i*.215,zc0-2.5+k*1.0],[.07,.20,1.02],TB3[(i*2+k)%3],[.008*Math.sin(i*5+k),0,0]);for(let k=0;k<4;k++)o.cyl([X+.09,-.1,zc0-2.6+k*1.6],[X+.09,1.0,zc0-2.6+k*1.6],.065,'posteM',.06,10);
  for(let j=0;j<2;j++)for(let i=0;i<11;i++)o.saco8([X-.12,.92+j*.19,zc0-2.7+i*.52+(j?.24:0)],['saco','saco2','saco3'][(i+j*2)%3],[0,PI/2+.1*Math.sin(i*4),0]);
  for(let i=0;i<24;i++)o.box([X+.25+i*.215,.045,zc0],[.15,.045,5.0],i%2?'lis':'lis2',[0,.012*Math.sin(i*3),0]);o.fin();}
 // ================= «VERÁS»: una calle después de llover (X2) =================
 {const c=OBJ('v_suelo',0),X=X2;c.box([X,-.06,.4],[60,.12,6.4],'losa');c.box([X,-.14,8],[60,.12,9],'asf');c.box([X,-.05,3.7],[60,.14,.26],'bord');c.fin();
  const f=OBJ('v_casas');const casaV=(x,an,al,col,ti,k)=>{f.box([x,al/2,-4.0],[an,al,2.4],col,undefined,.03);f.box([x,.22,-2.78],[an,.44,.08],'bord');f.box([x,al+.08,-3.9],[an+.2,.18,2.7],ti);f.box([x,3.05,-2.78],[an,.12,.08],'marco');
    const px=x+(k?-an*.27:an*.27);f.box([px,1.0,-2.79],[1.02,2.0,.10],'marco');f.box([px,.96,-2.75],[.84,1.86,.10],'puer');f.ell([px+.28,1.0,-2.67],[.05,.05,.04],'acC');f.box([px,.06,-2.55],[1.2,.12,.45],'bord');
    const vx=x-(k?-an*.2:an*.2);f.box([vx,1.55,-2.79],[1.42,1.25,.10],'marco');f.box([vx,1.55,-2.75],[1.22,1.05,.10],'vent');f.box([vx,1.55,-2.69],[.06,1.05,.04],'marco');f.box([vx,.86,-2.62],[1.5,.10,.34],'marco');
    for(const q of [-.27,.27])for(let y=4.1;y<al-.5;y+=1.9){f.box([x+an*q,y,-2.79],[1.0,1.25,.10],'marco');f.box([x+an*q,y,-2.75],[.82,1.07,.10],'vent');f.box([x+an*q,y,-2.69],[.05,1.07,.04],'marco');for(const s of [-1,1])f.box([x+an*q+s*.70,y,-2.74],[.34,1.25,.07],k?'puer':'tejaM');}};
  casaV(X-11,5.2,6.4,'fachB','tejaM',1);casaV(X-5.7,5.2,7.0,'fachC','tejaO',0);casaV(X-.4,5.2,6.2,'fachA','tejaM',1);casaV(X+4.9,5.2,7.2,'fachB','tejaO',0);casaV(X+10.2,5.2,6.4,'fachC','tejaM',1);f.fin();
  const j=OBJ('v_cosas');for(const x of [-3.3,3.0]){j.torno([[.26,0],[.34,.5],[.38,.52],[.3,.54],[0,.54]],[X+x,0,-2.1],'ladr',[0,0,0],16);for(let i=0;i<9;i++)j.ell([X+x+.24*Math.sin(i*2.4),.72+.10*(i%3),-2.1+.2*Math.cos(i*2.4)],[.2,.2,.2],'hojaV');}
  j.cyl([X-4.6,0,2.9],[X-4.6,3.5,2.9],.07,'acO',.05,12);j.cyl([X-4.6,3.5,2.9],[X-4.6,3.95,2.9],.2,'luz8',.14,12);j.cono([X-4.6,3.95,2.9],.26,.22,'acO',12);j.cyl([X-4.6,0,2.9],[X-4.6,.3,2.9],.16,'acO',.1,12);j.fin();
  const ch=(n,cx,cz,rx,rz,sd)=>{const o=OBJ(n,0,{sh:0});const P=k=>[...Array(40)].map((_,i)=>{const a=i/40*2*PI,q=k*(1+.07*Math.sin(a*3+sd)+.05*Math.sin(a*5+sd*2));return [Math.cos(a)*rx*q,Math.sin(a)*rz*q];});o.pris(P(1.05),.02,[cx,.004,cz],'charcoB',[-PI/2,0,0]);o.pris(P(.97),.024,[cx,.006,cz],'charco',[-PI/2,0,0]);for(const [a,b,l] of [[-.4,.25,.34],[.3,-.3,.26],[.05,.5,.18]])o.ell([cx+a*rx,.02,cz-b*rz],[rx*l,.006,.035],'charcoB');o.fin();};
  ch('charco1',X-1.55,.55,.40,.42,1);ch('charco2',X+1.35,.55,1.0,.62,2.4);}

 {const o=OBJ('salpica'),N=96,K=9,P=[],I=[];MAT.charcoD={color:0x9fd0ea,side:THREE.DoubleSide,emissive:0x4a90b4,emissiveIntensity:.38};
  for(let k=0;k<=K;k++)for(let i=0;i<=N;i++){const a=i/N*2*PI,u=k/K,del=Math.max(0,Math.sin(a)),pi=Math.pow(.5+.5*Math.cos(a*9+.6*Math.sin(a*2)),1.6),h=(.30+.42*pi*(1+.25*Math.sin(a*2+1)))*(1-.12*del),r=.40*(1+.55*u*u+.10*pi*u);P.push(Math.cos(a)*r,h*Math.sin(u*1.4)-.03,Math.sin(a)*r*.62);}
  for(let k=0;k<K;k++)for(let i=0;i<N;i++){const a=k*(N+1)+i;I.push(a,a+N+1,a+1,a+1,a+N+1,a+N+2);}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setIndex(I);g.computeVertexNormals();o.put(g,'charcoD');
  for(let i=0;i<9;i++){const a=(i*2*PI)/9-.05,del=Math.max(0,Math.sin(a));if(del<.55)o.ell([Math.cos(a)*.80,.80+.10*Math.sin(i*3),Math.sin(a)*.5],[.04,.055,.04],'charcoB');}
  o.tor([0,.005,0],.56,.03,'charcoB',[PI/2,0,0]);o.fin(scene,[0,-40,0]);G.salpica.scale.set(1.1,1,1.1);G.salpica.traverse(o=>{o.castShadow=o.receiveShadow=false;});}
 G.estado({});return G;}
