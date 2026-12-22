# v16: añade a scene85.js las nubes de tinta (fuego/humo/arena), los trozos que vuelan, la luz del efecto, el tiznado del tanque y la bandera del canal. Idempotente.
import re
s = open('scene85.js').read()
if 'V16' not in s:
    A = r'''// ================= V16: NUBES DE TINTA (fuego, humo, arena), TROZOS, LUZ DEL EFECTO, TIZNE =================
const NUB=(()=>{const n=1500,g=new THREE.SphereGeometry(1,20,14);const mk=mt=>{const o=new THREE.InstancedMesh(g,mt,n);o.setColorAt(0,new THREE.Color('#fff'));o.frustumCulled=false;o.visible=false;o.castShadow=false;scene.add(o);return o;};
 const vs='varying vec3 n,c;void main(){n=normalize(normalMatrix*(mat3(instanceMatrix)*normal));c=instanceColor;gl_Position=projectionMatrix*modelViewMatrix*instanceMatrix*vec4(position,1.);}';
 const fs=(a,b)=>`varying vec3 n,c;void main(){float l=dot(normalize(n),normalize(vec3(-.45,.72,.50)));vec3 q=c;q*=l>.22?vec3(1.):l>-.22?vec3(${a}):vec3(${b});gl_FragColor=vec4(q,1.);
#include <colorspace_fragment>
}`;
 const kb=c=>new THREE.ShaderMaterial({side:THREE.BackSide,uniforms:{col:{value:new THREE.Color(c)}},vertexShader:'void main(){vec4 m=modelViewMatrix*instanceMatrix*vec4(position,1.);gl_Position=projectionMatrix*m;vec4 q=projectionMatrix*(m-vec4(0.,0.,.09,0.));gl_Position.z=q.z/q.w*gl_Position.w;}',fragmentShader:`uniform vec3 col;void main(){gl_FragColor=vec4(col,1.);
#include <colorspace_fragment>
}`});
 return [mk(new THREE.ShaderMaterial({vertexShader:vs,fragmentShader:fs('.80,.70,.58','.62,.50,.42')})),mk(new THREE.ShaderMaterial({vertexShader:vs,fragmentShader:fs('.88,.70,.52','.62,.40,.32')})),mk(kb('#7a5a38')),mk(kb('#33211a'))];})();
// 0 arena clara 1 arena oscura 2 amarillo 3 naranja 4 rojo 5 humo oscuro 6 humo gris 7 humo claro 8 blanco (polvo)
const NUBC=['#e6cb9a','#c49d68','#fff0b8','#f2a044','#c4552c','#5b483f','#8a7a6c','#b5a592','#f3ead6'].map(c=>new THREE.Color(c));const _qo=new THREE.Object3D();
function nubes16(L,w=.07){const n=[0,0];(L||[]).forEach((e,i)=>{const f=e[4]>=2&&e[4]<=6?1:0,k=n[f];if(k>=1500)return;n[f]++;const o=NUB[f];_qo.position.set(e[0],e[1],e[2]);_qo.rotation.set(0,i*2.3,0);_qo.scale.setScalar(e[3]);_qo.updateMatrix();o.setMatrixAt(k,_qo.matrix);o.setColorAt(k,NUBC[e[4]]);const g=Math.min(w,e[3]*.16);_qo.scale.setScalar(e[3]+g);_qo.updateMatrix();NUB[2+f].setMatrixAt(k,_qo.matrix);});
 NUB.forEach((o,i)=>{o.count=n[i%2];o.visible=o.count>0;o.instanceMatrix.needsUpdate=true;if(o.instanceColor)o.instanceColor.needsUpdate=true;});}
// trozos: 0 chapa doblada 1 chapa tiznada 2 eslabón de cadena 3 piedra 4 casquillo 5 tablón 6 terrón grande de arena 7 lata 8 mina 9 tuerca/perno 10 tapa de caja
const TROZ=(()=>{const N=90,plate=(a,b)=>{const g=new THREE.BoxGeometry(a,.05,b,6,1,4),p=g.attributes.position;for(let j=0;j<p.count;j++){const x=p.getX(j),z=p.getZ(j);p.setY(j,p.getY(j)+.45*x*x-.3*x*z);p.setZ(j,z*(1+.3*Math.sin(x*9)));}g.computeVertexNormals();return g;};
 const rock=(r,s)=>{const g=new THREE.DodecahedronGeometry(r,1),p=g.attributes.position;for(let j=0;j<p.count;j++){const x=p.getX(j),y=p.getY(j),z=p.getZ(j),k=1+.16*Math.sin(x*31*s+y*17)+.12*Math.sin(z*27*s+x*11);p.setXYZ(j,x*k,y*k*.75,z*k);}g.computeVertexNormals();return g;};
 const link=mergeGeometries([new THREE.BoxGeometry(.13,.045,.42),new THREE.BoxGeometry(.05,.09,.42),new THREE.CylinderGeometry(.022,.022,.46,8).rotateX(Math.PI/2).translate(.075,0,0)].map(g=>g.toNonIndexed()));
 const cas=mergeGeometries([new THREE.CylinderGeometry(.028,.030,.16,14),new THREE.CylinderGeometry(.018,.027,.03,14).translate(0,.095,0),new THREE.CylinderGeometry(.034,.034,.012,14).translate(0,-.08,0)]);
 const lata=mergeGeometries([new THREE.CylinderGeometry(.05,.05,.12,16),new THREE.TorusGeometry(.05,.005,6,16).rotateX(Math.PI/2).translate(0,.058,0),new THREE.TorusGeometry(.05,.005,6,16).rotateX(Math.PI/2).translate(0,-.058,0)]);
 const nut=new THREE.CylinderGeometry(.04,.04,.03,6);
 const D=[[plate(.8,.5),MAT.oliva],[plate(.62,.42),MAT.quemado],[link,MAT.acero],[rock(.09,1),MAT.piedra],[cas,STD({color:0xc89a4a,roughness:.35,metalness:.75})],[new THREE.BoxGeometry(.9,.05,.14),MAT.madera],[rock(.26,2),STD({map:T.lane,color:0xe6cda0,roughness:1})],[lata,MAT.acero],[mineGeo,MINEMATS],[nut,MAT.acero],[new THREE.BoxGeometry(.7,.05,.5),MAT.madera]];
 return D.map(([g,m])=>{const o=new THREE.InstancedMesh(g,m,N);o.frustumCulled=false;o.castShadow=true;o.receiveShadow=true;o.visible=false;scene.add(o);return o;});})();
function trozos16(L){const n=TROZ.map(()=>0);(L||[]).forEach(e=>{const o=TROZ[e[0]],k=n[e[0]];if(k>=90)return;n[e[0]]++;_qo.position.set(e[1],e[2],e[3]);_qo.rotation.set(e[4],e[5],e[6]);_qo.scale.setScalar(e[7]||1);_qo.updateMatrix();o.setMatrixAt(k,_qo.matrix);});TROZ.forEach((o,i)=>{o.count=n[i];o.visible=n[i]>0;o.instanceMatrix.needsUpdate=true;});}
const LUZ16=new THREE.PointLight(0xff9438,0,70,1.25);scene.add(LUZ16);const SC0=sun.color.clone(),HC0=hemi.color.clone(),HG0=hemi.groundColor.clone(),SI0=sun.intensity,_na=new THREE.Color('#ff9a50'),_nb=new THREE.Color('#ff8a3c');
function luz16(s){const k=Math.min(1,s.nar||0);sun.color.copy(SC0).lerp(_na,k*.8);hemi.color.copy(HC0).lerp(_nb,k*.85);hemi.groundColor.copy(HG0).lerp(_nb,k*.8);sun.intensity=SI0*(1-.35*k);LUZ16.intensity=s.luz||0;if(s.luzp)LUZ16.position.set(...s.luzp);}
const TIZ=new Map();function tizne(k){if(!TANK)return;TANK.traverse(o=>{if(!o.isMesh||o.isInstancedMesh)return;if(!o.userData.m0){if(!k)return;o.userData.m0=o.material;}const m0=o.userData.m0;if(Array.isArray(m0)||!m0||!m0.color)return;if(!k){o.material=m0;return;}let q=TIZ.get(m0);if(!q){q=m0.clone();q.onBeforeCompile=m0.onBeforeCompile;q.userData.c0=m0.color.clone();TIZ.set(m0,q);}q.color.copy(q.userData.c0).multiplyScalar(1-.72*k);o.material=q;});}
'''
    s = s.replace('// ---------- SHOT ----------', A + '// ---------- SHOT ----------', 1)
    s = s.replace("xTanks(t,s);if(window.__SILLAS)", "nubes16(s.nub,s.nubw);trozos16(s.trz);luz16(s);tizne(s.tiz||0);xTanks(t,s);if(window.__SILLAS)", 1)
    # la mina que se hunde bajo la cadena (s.hunde=[k, metros]) y explosión nueva: mb=[k,t,1] ya no saca los humos blandos de antes
    s = s.replace("const isT=m.type===0&&!exploded;tmpP.set(m.x,g0+(m.off&&!m.vis?.0:.045),m.z);", "const isT=m.type===0&&!exploded;tmpP.set(m.x,g0+(m.off&&!m.vis?.0:.045)-((s.hunde&&s.hunde[0]===k)?s.hunde[1]:0),m.z);", 1)
    s = s.replace("if(exploded){const li=explosion(", "if(exploded&&!(mb&&mb[2])){const li=explosion(", 1)
    s = s.replace("(s.boom||[]).forEach((b,i)=>{XS=b[3]||1;", "(s.boom||[]).forEach((b,i)=>{if(b[4])return;XS=b[3]||1;", 1)
    open('scene85.js', 'w').write(s); print('parche puesto')
