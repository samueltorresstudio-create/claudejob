// tanque90.js — 90 · los tanques. Piezas de Blender (tanques90.glb: A = los nuestros, B = el cazador) + cañón, orugas, cornamenta y trofeos hechos aquí.
// Tanque local: +x = morro, +y arriba, +z = costado. tanque(id).set({p, ry, tur, el, dist, …}) lo coloca en cada fotograma.
import * as THREE from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {mergeGeometries,mergeVertices} from 'three/addons/utils/BufferGeometryUtils.js';
import GLB from './glb90.js';
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
export const TINFO={A:{gun:[1.02,2.16],tur:.0,tr:{z:1.1,w:.42,wheelR:.255,wheelY:.315,wheelsX:[-1.84,-1.2,-.37,.27,1.1,1.74],rollR:.085,rollY:.8,rollsX:[1.22,-.25,-1.72],sprocket:[2.56,.7,.34],idler:[-2.76,.43,.27]},hatch:[-.35,2.62,.0]},
 B:{gun:[1.05,1.98],tur:.1,tr:{z:1.18,w:.4,wheelR:.27,wheelY:.3,wheelsX:[-1.86,-1.19,-.52,.15,.82,1.49],rollR:.075,rollY:.8,rollsX:[1.2,.1,-1.0],sprocket:[2.3,.66,.34],idler:[-2.52,.58,.28]},hatch:[-.52,2.6,0]}};
function soft(g){const h=g.clone();for(const k of Object.keys(h.attributes))if(!/position|normal/.test(k))h.deleteAttribute(k);const p=h.attributes.position,n=h.attributes.normal,M=new Map();const key=i=>Math.round(p.getX(i)*700)+','+Math.round(p.getY(i)*700)+','+Math.round(p.getZ(i)*700);
  for(let i=0;i<p.count;i++){const k=key(i),v=M.get(k)||[0,0,0];v[0]+=n.getX(i);v[1]+=n.getY(i);v[2]+=n.getZ(i);M.set(k,v);}for(let i=0;i<p.count;i++){const v=M.get(key(i)),l=Math.hypot(...v)||1;n.setXYZ(i,v[0]/l,v[1]/l,v[2]/l);}return h;}
function hull2(pts){pts.sort((a,b)=>a[0]-b[0]||a[1]-b[1]);const cr=(o,a,b)=>(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0]);const lo=[],up=[];for(const p of pts){while(lo.length>=2&&cr(lo[lo.length-2],lo[lo.length-1],p)<=0)lo.pop();lo.push(p);}for(const p of pts.slice().reverse()){while(up.length>=2&&cr(up[up.length-2],up[up.length-1],p)<=0)up.pop();up.push(p);}up.pop();lo.pop();return lo.concat(up);}
// ---- paletas naturales (sin insignias: no se dicen bandos) ----
const PAL={F:{oliva:'#7f8a58',oliva2:'#6b7549',canon:'#66704a',canon2:'#56603d'},S:{oliva:'#96875a',oliva2:'#80724a',canon:'#7b6e48',canon2:'#695d3b'},V:{oliva:'#86895c',oliva2:'#70744b',canon:'#6d7048',canon2:'#5c5f3c'},H:{oliva:'#6f6a68',oliva2:'#5c5856',canon:'#565150',canon2:'#454140'}};
const FIJO={acero:'#9a9a94',negro:'#35322e',goma:'#403c38',cristal:'#a9c4cc',madera:'#9a7046',lona:'#b3a478',bidon:'#7a6a48',saco:'#cdbb8c',oxido:'#8a6244',estrella:null};
export async function tanques(scene,{GRAD,inkM,inkMid,inkThin,tex}){
  const T3=(c,e)=>new THREE.MeshToonMaterial(Object.assign({color:c,gradientMap:GRAD},e||{}));
  const bin=atob(GLB),buf=new Uint8Array(bin.length);for(let i=0;i<bin.length;i++)buf[i]=bin.charCodeAt(i);
  const gl=await new Promise((ok,ko)=>new GLTFLoader().parse(buf.buffer,'',ok,ko));gl.scene.updateMatrixWorld(true);
  const RAW={};gl.scene.traverse(o=>{if(!o.isMesh)return;if(/estrella/i.test(o.material.name))return;let q=o;while(q&&!/^[AB]_/.test(q.name))q=q.parent;const n=q.name.split('.')[0].replace(/_\d+$/,'');const g=o.geometry.clone();g.applyMatrix4(o.matrixWorld);for(const k of Object.keys(g.attributes))if(!/position|normal/.test(k))g.deleteAttribute(k);(RAW[n]||(RAW[n]=[])).push([o.material.name.replace(/\.\d+$/,''),g.index?g.toNonIndexed():g]);});
  const INKG={};
  function pieza(n,pal){const L=RAW[n].map(([m,g0])=>{const g=g0.clone(),c=new THREE.Color(PAL[pal][m]||FIJO[m]||PAL[pal].oliva),k=g.attributes.position.count,a=new Float32Array(k*3),p=g.attributes.position,q=new THREE.Color();
      for(let i=0;i<k;i++){const y=p.getY(i);q.copy(c);if(/casco/.test(n))q.lerp(new THREE.Color('#8d7a58'),.42*cl(1-(y-.35)/.75));a[i*3]=q.r;a[i*3+1]=q.g;a[i*3+2]=q.b;}g.setAttribute('color',new THREE.BufferAttribute(a,3));return g;});
    const g=mergeGeometries(L,false);if(!INKG[n])INKG[n]=soft(g);return g;}
  const VM=()=>new THREE.MeshToonMaterial({vertexColors:true,gradientMap:GRAD});
  const TK={};
  const ADD=(g,geo,mat,ink=inkMid,p,r)=>{const m=new THREE.Mesh(geo,mat);m.castShadow=m.receiveShadow=true;if(p)m.position.set(...p);if(r)m.rotation.set(...r);if(ink)m.add(new THREE.Mesh(soft(geo.index?geo.toNonIndexed():geo),ink));g.add(m);return m;};
  // cilindro acostado a lo largo de +x, de x0 a x1
  const cx=(x0,x1,r0,r1,seg=22)=>{const g=new THREE.CylinderGeometry(r1,r0,x1-x0,seg,1);g.rotateZ(-Math.PI/2);g.translate((x0+x1)/2,0,0);return g;};
  function cuerpo(id,kind,pal){const I=TINFO[kind],G=new THREE.Group();G.name='tanque_'+id;scene.add(G);const mat=VM();
    const put=(n,par)=>{const m=new THREE.Mesh(pieza(n,pal),mat);m.castShadow=m.receiveShadow=true;m.add(new THREE.Mesh(INKG[n],inkM));par.add(m);return m;};
    const cas=put(kind+'_casco',G);const TUR=new THREE.Group();TUR.position.x=I.tur;G.add(TUR);const tm=put(kind+'_torreta',TUR);tm.position.x=-I.tur;
    // ruedas: instancias que giran de verdad
    const W=[];const inst=(n,L)=>{const g=pieza(n,pal),m=new THREE.InstancedMesh(g,mat,L.length),im=new THREE.InstancedMesh(INKG[n],inkM,L.length);im.instanceMatrix=m.instanceMatrix;m.castShadow=m.receiveShadow=true;m.frustumCulled=im.frustumCulled=false;G.add(m,im);W.push({m,L});};
    const R=I.tr,z=R.z;inst(kind+'_rueda',[-1,1].flatMap(s=>R.wheelsX.map(x=>[x,R.wheelY,s*z,R.wheelR])));inst(kind+'_motriz',[-1,1].map(s=>[R.sprocket[0],R.sprocket[1],s*z,R.sprocket[2]]));inst(kind+'_tensora',[-1,1].map(s=>[R.idler[0],R.idler[1],s*z,R.idler[2]]));inst(kind+'_rodillo',[-1,1].flatMap(s=>R.rollsX.map(x=>[x,R.rollY,s*z,R.rollR])));
    // orugas
    const off=.03,C=[];R.wheelsX.forEach(x=>C.push([x,R.wheelY,R.wheelR]));R.rollsX.forEach(x=>C.push([x,R.rollY,R.rollR]));C.push([R.sprocket[0],R.sprocket[1],R.sprocket[2]*.86]);C.push([...R.idler]);const pts=[];C.forEach(([x,y,rr])=>{for(let k=0;k<64;k++){const a=k/64*Math.PI*2;pts.push([x+Math.cos(a)*(rr+off),y+Math.sin(a)*(rr+off)]);}});
    const hp=hull2(pts),S=[0];for(let i=1;i<=hp.length;i++){const a=hp[i-1],b=hp[i%hp.length];S.push(S[i-1]+Math.hypot(b[0]-a[0],b[1]-a[1]));}const P=S[hp.length],N=Math.round(P/.19),pitch=P/N;
    const at=s=>{s=((s%P)+P)%P;let i=1;while(S[i]<s)i++;const a=hp[i-1],b=hp[i%hp.length],u=(s-S[i-1])/(S[i]-S[i-1]);return [a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u];};
    const lg=mergeGeometries([new THREE.BoxGeometry(pitch*.84,.055,R.w),new THREE.BoxGeometry(.05,.04,R.w*.96).translate(0,-.035,0),new THREE.BoxGeometry(.05,.08,.05).translate(0,.05,0)].map(g=>g.toNonIndexed()));const tm2=new THREE.InstancedMesh(lg,T3(0x77716a),N*2);const ti=new THREE.InstancedMesh(soft(lg),inkMid,N*2);ti.instanceMatrix=tm2.instanceMatrix;tm2.castShadow=tm2.receiveShadow=true;tm2.frustumCulled=ti.frustumCulled=false;G.add(tm2,ti);
    const M=new THREE.Matrix4(),q=new THREE.Quaternion(),e=new THREE.Euler(),v=new THREE.Vector3(),one=new THREE.Vector3(1,1,1);let ld=null;
    const rueda=d=>{if(d===ld)return;ld=d;W.forEach(({m,L})=>{L.forEach((w,i)=>{e.set(w[2]<0?0:Math.PI,0,0);q.setFromEuler(e);const q2=new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0,0,1),-d/w[3]);v.set(w[0],w[1],w[2]);M.compose(v,q2.multiply(q),one);m.setMatrixAt(i,M);});m.instanceMatrix.needsUpdate=true;});
      let k=0;for(const s of [-1,1])for(let i=0;i<N;i++){const sa=i*pitch-d,a=at(sa),b=at(sa+.02);e.set(0,0,Math.atan2(b[1]-a[1],b[0]-a[0]));q.setFromEuler(e);v.set(a[0],a[1],s*z);M.compose(v,q,one);tm2.setMatrixAt(k++,M);}tm2.instanceMatrix.needsUpdate=true;};
    const GUN=new THREE.Group();GUN.position.set(I.gun[0]-I.tur,I.gun[1],0);TUR.add(GUN);
    return {id,G,TUR,GUN,I,mat,rueda,cas,tm};}
  const col=(id,k)=>T3(PAL[id][k]);
  // ---------- EL CAÑÓN LARGO DEL PINTOR ----------  L = 4.9 m desde el eje; mitad = MIT
  const L=4.9,MIT=2.42;
  {const t=cuerpo('F','A','F'),g=t.GUN;const c1=col('F','canon'),c2=col('F','canon2');
    ADD(g,new THREE.SphereGeometry(.3,20,14).scale(.9,1,1.15),c2,inkM,[.08,0,0]);ADD(g,cx(.15,.62,.21,.17),c2,inkM);ADD(g,cx(.55,MIT,.128,.112),c1,inkM);ADD(g,cx(1.25,1.38,.142,.142),c2,inkThin);
    const D=new THREE.Group();g.add(D);                                        // mitad delantera (la que se pinta y se borra contra el cielo)
    const f1=c1.clone(),f2=c2.clone();f1.transparent=f2.transparent=true;const inkF=inkM.clone();inkF.transparent=true;inkF.uniforms={k:inkM.uniforms.k,col:inkM.uniforms.col,al:{value:1}};inkF.fragmentShader='uniform vec3 col;uniform float al;void main(){gl_FragColor=vec4(col,al);}';
    ADD(D,cx(MIT,L,.112,.1),f1,inkF);
    const boca=new THREE.Group();D.add(boca);const mb=[];const MB=(x0,x1,r)=>mb.push(ADD(boca,cx(x0,x1,r,r,24),f2,inkF));MB(L-.02,L+.1,.15);MB(L+.1,L+.2,.105);MB(L+.2,L+.42,.17);const hueco=new THREE.Mesh(new THREE.CircleGeometry(.085,20),new THREE.MeshBasicMaterial({color:0x14110f,transparent:true}));hueco.rotation.y=Math.PI/2;hueco.position.x=L+.425;boca.add(hueco);
    // la pintura: funda blanca que crece con u (de la mitad hacia la punta), con borde irregular, churretes y gotas
    const wm=new THREE.MeshToonMaterial({color:0xfbf8ee,gradientMap:GRAD,transparent:true,emissive:0x8a867c,emissiveIntensity:.35});const NP=40,NS=26,pg=new THREE.BufferGeometry(),pos=new Float32Array((NP+1)*NS*3),ix=[];for(let i=0;i<NP;i++)for(let j=0;j<NS;j++){const a=i*NS+j,b=i*NS+(j+1)%NS;ix.push(a,a+NS,b,b,a+NS,b+NS);}pg.setAttribute('position',new THREE.BufferAttribute(pos,3));pg.setIndex(ix);const pm=new THREE.Mesh(pg,wm);pm.castShadow=pm.receiveShadow=true;pm.frustumCulled=false;D.add(pm);
    const pinta=(u,ul)=>{for(let i=0;i<=NP;i++)for(let j=0;j<NS;j++){const a=j/NS*Math.PI*2,x1=MIT+(L-MIT)*u+(u<.995?(.09*Math.sin(a*3+1)+.06*Math.sin(a*7+u*9)+.05*Math.sin(a*2+u*23)):0),x0=MIT+.015*Math.sin(a*5);const x=x0+(Math.max(x0+.01,x1)-x0)*i/NP,r=.1145-.012*(x-MIT)/(L-MIT)+.0035+.0025*Math.sin(a*4+x*9),k=(i*NS+j)*3;pos[k]=x;pos[k+1]=Math.sin(a)*r;pos[k+2]=Math.cos(a)*r;}pg.attributes.position.needsUpdate=true;pg.computeVertexNormals();};
    const GO=[];for(let i=0;i<5;i++){const gg=new THREE.CapsuleGeometry(.017,.06+.05*(i*7%3)/2,4,10);const m=ADD(D,gg,wm,null);GO.push([m,[.07,.2,.41,.63,.86][i],(i*37%10)/10]);}
    // la lata soldada a mitad del cañón: parece la boca de un cañón corto
    const LA=new THREE.Group();g.add(LA);const lt=T3(0x5d6552),lt2=T3(0x474e40);ADD(LA,cx(-.05,.36,.2,.2,26),lt,inkM);for(const x of [-.03,.1,.2,.34])ADD(LA,cx(x-.018,x+.018,.215,.215,26),lt2,inkThin);{const m=new THREE.Mesh(new THREE.RingGeometry(.115,.2,26),lt2);m.rotation.y=Math.PI/2;m.position.x=.362;LA.add(m);const n=new THREE.Mesh(new THREE.CircleGeometry(.155,24),new THREE.MeshBasicMaterial({color:0x14110f,side:THREE.DoubleSide,transparent:true}));n.rotation.y=Math.PI/2;n.position.x=.368;LA.add(n);LA.userData.n=n;}
    for(let i=0;i<8;i++){const a=i/8*6.28;ADD(LA,new THREE.SphereGeometry(.03,8,6),T3(0x8a8578),inkThin,[-.055,Math.sin(a)*.17,Math.cos(a)*.17]);}      // cordón de soldadura
    // enseres del tanque: rollo de lona atrás, bidón, pala y ristra de botes de pintura
    const cw=T3(0xb3a478);const ro=ADD(t.G,new THREE.CylinderGeometry(.17,.17,1.7,16),cw,inkM,[-2.75,1.86,0],[Math.PI/2,0,0]);for(const z of [-.5,.5])ADD(t.G,new THREE.TorusGeometry(.18,.022,6,18),T3(0x6a4c30),inkThin,[-2.75,1.86,z]);
    // e: u pintura 0..1 · lata 0..1 (cae y encaja) · k borrado 0..1 · el elevación · ret retroceso
    t.arma=e=>{const u=e.u??0,k=e.k??0;g.rotation.z=(e.el??0)+(e.cb||0);g.position.x=(I0(t))-(e.ret||0);pinta(Math.max(.001,u),0);pm.visible=u>.004;const nm=1-cl((k-.25)/.75);f1.opacity=f2.opacity=nm;f1.visible=true;D.children[0].visible=u<.999;wm.opacity=nm;inkF.uniforms.al.value=1-cl(k/.55);const bl=cl((u-.9)/.1);f2.color.copy(new THREE.Color(PAL.F.canon2)).lerp(new THREE.Color(0xfbf8ee),bl);f2.emissive.set(0x8a867c);f2.emissiveIntensity=.35*bl;hueco.material.opacity=1-cl(k/.8);D.visible=k<.995;
      GO.forEach(([m,x,ph])=>{const x1=MIT+(L-MIT)*x;m.visible=u>x+.03&&!e.seca&&k<.9;const c=Math.min(1,((e.t||0)*.3+ph)%1.6);m.position.set(x1,-.095-.045*c,.02);m.scale.set(1,.4+.9*c,1);});
      LA.visible=(e.lata??0)>0;const q=e.lata??0;LA.position.set(MIT-.18,(1-Math.min(1,q))*1.1,0);LA.rotation.x=(1-Math.min(1,q))*2.2;};
    const I0=t=>t.I.gun[0]-t.I.tur;TK.F=t;t.L=L+.42;t.MIT=MIT;}
  // ---------- EL VECINO (cañón corto) y otro igual para el valle ----------
  for(const [id,pal] of [['S','S'],['V','V']]){const t=cuerpo(id,'A',pal),g=t.GUN;ADD(g,new THREE.SphereGeometry(.28,20,14).scale(.9,1,1.15),col(pal,'canon2'),inkM,[.08,0,0]);ADD(g,cx(.1,.5,.19,.15),col(pal,'canon2'),inkM);ADD(g,cx(.45,1.95,.105,.092),col(pal,'canon'),inkM);ADD(g,cx(1.9,2.02,.112,.112),col(pal,'canon2'),inkThin);const h=new THREE.Mesh(new THREE.CircleGeometry(.07,18),new THREE.MeshBasicMaterial({color:0x14110f}));h.rotation.y=Math.PI/2;h.position.x=2.025;g.add(h);
    ADD(t.G,new THREE.CylinderGeometry(.16,.16,1.3,14),T3(id==='S'?0xa5563a:0x8f8462),inkM,[-2.75,1.84,.1],[Math.PI/2,0,0]);
    if(id==='S'){ // cacerola, tendedero con calcetines en la antena y sombrilla vieja: el vecino vive a cuerpo de rey
      ADD(t.G,new THREE.CylinderGeometry(.18,.15,.2,16),T3(0x8f9498),inkM,[-2.95,1.45,-.95]);ADD(t.G,new THREE.BoxGeometry(.5,.34,.6),T3(0x9a7046),inkM,[-2.3,1.86,-.85]);}
    t.arma=e=>{g.rotation.z=(e.el??0)+(e.cb||0);g.position.x=t.I.gun[0]-t.I.tur-(e.ret||0);};t.L=2.02;TK[id]=t;}
  // ---------- EL CAZADOR ----------
  {const t=cuerpo('H','B','H'),g=t.GUN;const c1=col('H','canon'),c2=col('H','canon2');ADD(g,new THREE.BoxGeometry(.4,.5,.75),c2,inkM,[-.02,0,0]);ADD(g,cx(.1,.7,.17,.14),c2,inkM);ADD(g,cx(.6,3.5,.108,.09),c1,inkM);ADD(g,cx(3.46,3.6,.16,.16),c2,inkM);ADD(g,cx(3.6,3.7,.095,.095),c1,inkM);ADD(g,cx(3.7,3.92,.175,.175),c2,inkM);const h=new THREE.Mesh(new THREE.CircleGeometry(.08,18),new THREE.MeshBasicMaterial({color:0x14110f}));h.rotation.y=Math.PI/2;h.position.x=3.925;g.add(h);
    // marcas de caza en el cañón: aros claros, uno por presa
    const aro=T3(0xe2d6b4);const AR=[];for(let i=0;i<12;i++)AR.push(ADD(g,cx(.85+i*.13,.9+i*.13,.112-.0006*i,.112-.0006*i,18),aro,null));
    // escotilla: brocal alto, borde y tapa abierta por detrás (el cazador va metido dentro, no posado en el techo)
    {const EX=-.62,ac=T3(0x575250),a2=T3(0x454140);ADD(t.TUR,new THREE.CylinderGeometry(.47,.53,.42,26,1,true),ac,inkM,[EX,2.60,0]);ADD(t.TUR,new THREE.TorusGeometry(.47,.045,8,28),a2,inkMid,[EX,2.81,0],[Math.PI/2,0,0]);for(let i=0;i<8;i++){const a=i/8*6.283+.4;ADD(t.TUR,new THREE.BoxGeometry(.05,.13,.2),i%2?a2:T3(0x8fa4a6),inkThin,[EX+.505*Math.cos(a),2.62,.505*Math.sin(a)],[0,-a,0]);}
     ADD(t.TUR,new THREE.CylinderGeometry(.45,.45,.06,26),ac,inkM,[EX-.93,2.74,0],[0,0,.16]);ADD(t.TUR,new THREE.TorusGeometry(.13,.02,6,16),a2,inkThin,[EX-.93,2.79,0],[Math.PI/2-.0,.16,0]);}
    // cornamenta de ciervo sobre la torreta
    const hu=T3(0xd9c49a),CO=new THREE.Group();CO.position.set(1.0,2.2,0);CO.scale.setScalar(.8);t.TUR.add(CO);ADD(CO,new THREE.SphereGeometry(.16,14,10).scale(.8,.7,1.2),T3(0xb59d72),inkM,[0,.02,0]);
    const cu=(P,r0,r1)=>{const c=new THREE.CatmullRomCurve3(P.map(p=>new THREE.Vector3(...p))),n=14,gg=[];for(let i=0;i<n;i++){const a=c.getPoint(i/n),b=c.getPoint((i+1)/n),d=b.clone().sub(a),q=new THREE.CylinderGeometry(r0+(r1-r0)*(i+1)/n,r0+(r1-r0)*i/n,d.length()*1.12,9);q.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0,1,0),d.normalize()));q.translate((a.x+b.x)/2,(a.y+b.y)/2,(a.z+b.z)/2);gg.push(q.toNonIndexed());}return mergeGeometries(gg);};
    for(const s of [-1,1]){ADD(CO,cu([[0,.05,s*.1],[-.08,.32,s*.42],[-.02,.62,s*.78],[.1,1.0,s*.82],[.12,1.25,s*.66]],.062,.022),hu,inkM);for(const [a,b] of [[[-.06,.36,s*.46],[.26,.62,s*.42]],[[0,.62,s*.76],[.3,.86,s*.7]],[[.02,.72,s*.8],[.02,1.02,s*1.12]],[[.1,.98,s*.82],[.3,1.2,s*.9]]])ADD(CO,cu([a,[(a[0]+b[0])/2,(a[1]+b[1])/2-.05,(a[2]+b[2])/2+s*.03],b],.042,.014),hu,inkM);}
    // los trofeos: doce puntas de cañón colgadas de una barra en el morro
    const TR=[];const br=new THREE.Group();br.position.set(3.06,1.72,0);t.G.add(br);ADD(br,new THREE.CylinderGeometry(.035,.035,3.1,10),T3(0x6a4c30),inkM,[0,0,0],[Math.PI/2,0,0]);for(const s of [-1,1])ADD(br,new THREE.BoxGeometry(.7,.06,.06),T3(0x454140),inkMid,[-.32,-.02,s*1.2],[0,0,.1]);
    const COL=['#7f8a58','#96875a','#8a9270','#7a7f5a','#8f8a62','#74805a'];for(let i=0;i<12;i++){const pv=new THREE.Group();pv.position.set(0,-.02,-1.43+i*.26);br.add(pv);const m=T3(COL[i%6]),m2=T3(new THREE.Color(COL[i%6]).multiplyScalar(.8));ADD(pv,new THREE.CylinderGeometry(.012,.012,.2,6),T3(0xcdb48a),inkThin,[0,-.1,0]);const l=.34+.05*(i%3);const Y=(a,b,r,mm)=>ADD(pv,new THREE.CylinderGeometry(r,r,b-a,16),mm,inkMid,[0,-(a+b)/2,0]);Y(.18,.18+l,.066,m);Y(.18+l,.24+l,.098,m2);Y(.24+l,.29+l,.066,m);Y(.29+l,.41+l,.105,m2);TR.push(pv);}
    // e.n = cuántos trofeos cuelgan · e.cae = altura (m) desde la que llega el último · e.osc = balanceo
    t.arma=e=>{g.rotation.z=(e.el??0)+(e.cb||0);g.position.x=t.I.gun[0]-t.I.tur-(e.ret||0);const n=e.n??12;TR.forEach((p,i)=>{p.visible=i<n;p.position.y=-.02+(i===n-1?(e.cae||0):0);p.position.x=(i===n-1?(e.cae||0)*.35:0);p.rotation.x=(e.osc||0)*Math.sin((e.t||0)*9+i*.9)+.03*Math.sin((e.t||0)*1.9+i*1.3);p.rotation.z=(e.osc||0)*.6*Math.sin((e.t||0)*8+i*1.7);});AR.forEach((m,i)=>m.visible=i<n);br.visible=!e.sinTrofeos;};t.L=3.92;TK.H=t;}
  // colocar
  const cT=new THREE.Color();
  function set(L){for(const k in TK)TK[k].G.visible=false;for(const e of (L||[])){const t=TK[e.id];t.G.visible=true;t.G.position.set(...e.p);t.G.rotation.set(e.rx||0,e.ry||0,e.rz||0,'YXZ');t.TUR.rotation.set(0,e.tur||0,0);t.TUR.position.set(t.I.tur,0,0);if(e.vuela){t.TUR.position.set(t.I.tur+e.vuela[0],e.vuela[1],e.vuela[2]);t.TUR.rotation.set(e.vuela[3],(e.tur||0)+e.vuela[4],e.vuela[5]);}t.rueda(+(e.dist||0).toFixed(3));t.arma(e);const q=1-.72*(e.tizne||0);t.mat.color.setRGB(q,q*.97,q*.93);t.G.updateMatrixWorld(true);}}
  // punto del mundo sobre el eje del cañón, a x metros del eje (y desplazado en local)
  const V=new THREE.Vector3();
  const punto=(id,x,y=0,z=0)=>{V.set(x,y,z);TK[id].GUN.updateWorldMatrix(true,false);return V.applyMatrix4(TK[id].GUN.matrixWorld).toArray();};
  const enTorre=(id,x,y,z)=>{V.set(x,y,z);TK[id].TUR.updateWorldMatrix(true,false);return V.applyMatrix4(TK[id].TUR.matrixWorld).toArray();};
  const enCasco=(id,x,y,z)=>{V.set(x,y,z);TK[id].G.updateWorldMatrix(true,false);return V.applyMatrix4(TK[id].G.matrixWorld).toArray();};
  return {TK,set,punto,enTorre,enCasco,soft};
}
