// casa110.js — LO QUE HAY EN LA FACHADA DEL PIN: puerta con escalones, dos faroles, molduras y esquinas lisas.
//   La pintada pasa POR ENCIMA de todo: la misma textura (pT, fachada x −5…5, y 0…8,7) se proyecta de frente sobre cada pieza (materiales f…).
export const DX=-.10;   // x de la puerta (entre el 5 y el 8); el camino del jardín y la entrada de la valla van en línea con ella
export function fachada({OBJ,MAT,mat,pT,FW,FH}){
 const D={fBla:{color:0xffffff},fCri:MAT.cri6,fNeg:{color:0x2b2f3f},fLuz:MAT.bomb,fOro:{color:0xffc93a},fVer:{color:0x1f9a5c},fVeO:{color:0x14693f}};
 for(const k in D){MAT[k]=Object.assign({},D[k]);const m=mat(k),v=m.onBeforeCompile,q=m.customProgramCacheKey();m.onBeforeCompile=(s,r)=>{v.call(m,s,r);s.uniforms.tP={value:pT};
   s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nuniform sampler2D tP;float gPin;').replace('#include <roughnessmap_fragment>',`{vec4 p=texture2D(tP,vec2((vWo.x+${(FW/2).toFixed(2)})/${FW.toFixed(2)},vWo.y/${FH.toFixed(2)}));gPin=smoothstep(.35,.65,p.a)*smoothstep(.15,.45,normalize(vNo).z)*step(vWo.z,.60);diffuseColor.rgb=mix(diffuseColor.rgb,p.rgb/max(.02,p.a),gPin);}
#include <roughnessmap_fragment>`).replace('#include <metalnessmap_fragment>','roughnessFactor=mix(roughnessFactor,.26,gPin);\n#include <metalnessmap_fragment>').replace('#include <emissivemap_fragment>','#include <emissivemap_fragment>\ntotalEmissiveRadiance*=1.-gPin;');};m.customProgramCacheKey=()=>'pin110'+q;m.needsUpdate=true;}
 const o=OBJ('casaF',2);
 // SENCILLA, como la del original (el usuario: «no le pongas tantos detalles»): molduras lisas, esquinas lisas, puerta con su marco, dos faroles y un escalón
 for(const y of [4.60,8.60])o.box([0,y,.06],[10.12,.20,.16],'fBla',undefined,.03);for(const s of [-1,1])o.box([s*4.90,4.60,.06],[.30,8.05,.16],'fBla',undefined,.03);
 o.box([DX,.12,.66],[2.10,.24,1.16],'fBla',undefined,.03);o.box([DX,.34,.40],[1.62,.24,.66],'fBla',undefined,.03);
 const y0=.46,h=2.36;for(const s of [-1,1])o.box([DX+s*.73,y0+h/2+.08,.10],[.22,h+.18,.20],'fBla',undefined,.03);o.box([DX,y0+h+.12,.11],[1.74,.24,.24],'fBla',undefined,.03);
 o.box([DX,y0+h/2,.09],[1.24,h,.08],'fVer',undefined,.02);for(const x of [-.27,.27])o.box([DX+x,y0+.60,.135],[.40,.80,.05],'fVeO',undefined,.03);
 o.box([DX,y0+1.72,.130],[.90,.84,.05],'fVeO',undefined,.02);o.box([DX,y0+1.72,.150],[.76,.70,.03],'fCri');o.box([DX,y0+1.72,.170],[.05,.70,.03],'fVeO');o.ell([DX+.48,y0+1.16,.20],[.060,.060,.060],'fOro',[0,0,0],16);
 for(const s of [-1,1]){const x=DX+s*1.14,y=2.35;o.box([x,y,.06],[.16,.36,.08],'fNeg',undefined,.02);o.box([x,y-.02,.14],[.17,.26,.14],'fLuz',undefined,.03);o.box([x,y+.14,.14],[.22,.05,.20],'fNeg',undefined,.02);}
 o.fin();}
