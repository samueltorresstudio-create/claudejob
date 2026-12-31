// acabado110.js — EL ACABADO del 109: materiales con luz de verdad (Standard/Physical con el cielo reflejado), texturas de tex110.js, desgaste del camión, suelo por capas, y el revelado (oclusión, fondo desenfocado, brillo y tonos).
// scene110.js lo llama. Nada de aquí mueve geometría ni claves. La luz de los PERSONAJES no pasa por aquí.
import * as THREE from 'three';
import TX from './tex110.js';
const IMG={},TC={};
export async function cargaTex(){await Promise.all(Object.entries(TX).map(async([k,u])=>{const i=new Image();i.src=u;await i.decode();IMG[k]=i;}));}
export function txt(n,rep=1,clamp=0){const k=n+'|'+rep+clamp;if(TC[k])return TC[k];const t=new THREE.Texture(IMG[n]);if(!IMG[n])console.error('textura?',n);t.colorSpace=/_n$|desgaste|grano/.test(n)?THREE.NoColorSpace:THREE.SRGBColorSpace;t.wrapS=t.wrapT=clamp?THREE.ClampToEdgeWrapping:THREE.RepeatWrapping;t.anisotropy=/grano|desgaste/.test(n)?1:2;t.userData.rep=rep;t.needsUpdate=true;return TC[k]=t;}
// ---- los materiales viejos (Toon y Lambert) nacen ya como Standard; con clearcoat, Physical
export const std=(p={})=>{const q=Object.assign({roughness:.80,metalness:0},p);delete q.gradientMap;const pat=q.pat;delete q.pat;const m=q.clearcoat!==undefined?new THREE.MeshPhysicalMaterial(q):new THREE.MeshStandardMaterial(q);if(pat)m.userData.pat=pat;return m;};
export const TH=Object.assign({},THREE,{MeshToonMaterial:function(p){return std(p);},MeshLambertMaterial:function(p){return std(p);}});
export const TIE={value:0};
// ---- parámetros por nombre de material
export const PB={met:{roughness:.45,metalness:.8},metO:{roughness:.55,metalness:.55},metC:{roughness:.16,metalness:1},gom:{roughness:.55},gomC:{roughness:.6},neg8:{roughness:.38},cris:{roughness:.06,metalness:.35},faro:{roughness:.08,metalness:.2},vidB:{roughness:.15},oro:{roughness:.25,metalness:.9},oroO:{roughness:.35,metalness:.9},rojo8:{roughness:.35},nar:{roughness:.4},pil:{roughness:.18},perl:{roughness:.22},bla:{roughness:.45},poli:{roughness:.25,clearcoat:.9,clearcoatRoughness:.08},gra:{roughness:.25,clearcoat:.9,clearcoatRoughness:.08},nev:{roughness:.4},nevA:{roughness:.35},lin:{roughness:.7},asi:{roughness:.45},luzA:{roughness:.15},luzB:{roughness:.15}};
const VAR=`varying vec3 vLo,vNo,vWo;`;
const VERT=s=>{s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\n'+VAR).replace('#include <begin_vertex>',`#include <begin_vertex>
vLo=position;vNo=normal;
#ifdef USE_INSTANCING
vWo=(modelMatrix*instanceMatrix*vec4(position,1.)).xyz;
#else
vWo=(modelMatrix*vec4(position,1.)).xyz;
#endif`);};
const TRI=`vec3 tri3(sampler2D t,vec3 p,vec3 n){vec3 w=pow(abs(n),vec3(5.));w/=w.x+w.y+w.z+1e-4;return texture2D(t,p.zy).rgb*w.x+texture2D(t,p.xz+.37).rgb*w.y+texture2D(t,p.xy+.71).rgb*w.z;}`;
// chapa pintada: óxido y desconchones SOLO en cantos y bajos, polvo abajo, arañazos. d:{oxi,polvo,y0,y1}
export const desgasta=(m,o={})=>{const {oxi=1,polvo=1,y0=.45,y1=1.45,esc=.8}=o;m.onBeforeCompile=s=>{VERT(s);s.uniforms.tD={value:txt('desgaste')};s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\n'+VAR+'uniform sampler2D tD;\n'+TRI+'\nfloat gOx,gPo;').replace('#include <map_fragment>',`#include <map_fragment>
{vec3 n=normalize(vNo),g=tri3(tD,vLo*${esc.toFixed(2)},n),g2=tri3(tD,vLo*2.7+.2,n);float mx=max(abs(n.x),max(abs(n.y),abs(n.z)));float ed=smoothstep(.012,.16,1.-mx)*(1.-smoothstep(.36,.42,1.-mx));float ab=1.-smoothstep(${y0.toFixed(2)},${(y0+.45).toFixed(2)},vLo.y);
 float q=.62*g.r+.38*g2.r;float um=.90-(.30*ed+.12*ab)*${oxi.toFixed(2)};float im=smoothstep(um-.030,um-.018,q);gOx=smoothstep(um-.004,um+.012,q);
 diffuseColor.rgb*=.93+.14*g2.g;diffuseColor.rgb=mix(diffuseColor.rgb,diffuseColor.rgb*1.25+.03,smoothstep(.62,.9,g.b)*.22);
 diffuseColor.rgb*=mix(vec3(1.),vec3(.40,.26,.20),smoothstep(um-.30,um-.04,q)*(.30+.6*g2.g));diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.55,.36,.24),im*.55);diffuseColor.rgb=mix(diffuseColor.rgb,mix(vec3(.13,.035,.012),vec3(.42,.14,.035),g2.g),gOx);
 gPo=(1.-smoothstep(${y0.toFixed(2)}-.1,${y1.toFixed(2)},vLo.y+.7*(g.g-.5)))*(.45+.55*g2.g)*${polvo.toFixed(2)};gPo*=gPo;gPo=clamp(gPo+.14*smoothstep(.7,1.,n.y)*g.g*${polvo.toFixed(2)},0.,.8);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.66,.40,.19),gPo*.62);}`).replace('#include <roughnessmap_fragment>',`#include <roughnessmap_fragment>
roughnessFactor=mix(roughnessFactor,.88,max(gOx,gPo));`).replace('#include <clearcoat_pars_fragment>','#include <clearcoat_pars_fragment>').replace('#include <lights_physical_fragment>',`#include <lights_physical_fragment>
#ifdef USE_CLEARCOAT
material.clearcoat*=1.-max(gOx,gPo);
{float to=smoothstep(.20,.70,normalize(vNo).y);material.clearcoat*=1.-.75*to;material.specularF90*=1.-.75*to;material.clearcoatF90*=1.-.6*to;}
#endif`).replace('#include <lights_fragment_end>',`#include <lights_fragment_end>
#ifdef USE_CLEARCOAT
{vec3 al=max(diffuseColor.rgb,vec3(.0015)),no=normalize(vNo);float L=reflectedLight.indirectDiffuse.r/al.r,mo=max(smoothstep(.15,.8,no.y),smoothstep(.4,.9,no.x));   // la chapa en sombra guarda su color: el azul del cielo solo la roza
reflectedLight.indirectDiffuse=mix(reflectedLight.indirectDiffuse,diffuseColor.rgb*L*vec3(2.1,1.7,1.5)*(1.+.55*mo),${(o.viva??1).toFixed(2)});float e=dot(reflectedLight.indirectSpecular,vec3(.3,.5,.2));reflectedLight.indirectSpecular=mix(reflectedLight.indirectSpecular,vec3(e)*mix(vec3(1.),normalize(al+.02)*1.5,.55),${(o.viva??1).toFixed(2)}*(.35+.55*mo))*(1.-.45*mo);clearcoatSpecularIndirect*=1.-.50*mo;}
#endif`);};m.customProgramCacheKey=()=>'desg'+[oxi,polvo,y0,y1,esc].join();return m;};
// variación suave para lo demás (nada es un color plano): grano grande y pequeño en color y brillo
export const varia=(m,k=1)=>{m.onBeforeCompile=s=>{VERT(s);s.uniforms.tG={value:txt('grano')};s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\n'+VAR+'uniform sampler2D tG;\n'+TRI+'\nfloat gVa;').replace('#include <map_fragment>',`#include <map_fragment>
{vec3 n=normalize(vNo),g=tri3(tG,vLo*.55,n),h=tri3(tG,vLo*2.3,n);gVa=.5*g.g+.5*h.b;diffuseColor.rgb*=1.+${k.toFixed(2)}*(.30*(g.r-.5)+.22*(h.g-.5)+.16*(h.b-.5));}`).replace('#include <roughnessmap_fragment>',`#include <roughnessmap_fragment>
roughnessFactor=clamp(roughnessFactor*(.80+.42*gVa),.04,1.);`);};m.customProgramCacheKey=()=>'var'+k;return m;};
// hojas y hierba: la luz las atraviesa (contraluz) y el viento las mueve un poco. o:{viento, luz}
export const hoja=(m,o={})=>{const {viento=0,luz=.35}=o;m.onBeforeCompile=s=>{s.uniforms.uT=TIE;if(viento)s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nuniform float uT;').replace('#include <project_vertex>',`vec4 mvPosition=vec4(transformed,1.);
#ifdef USE_INSTANCING
mvPosition=instanceMatrix*mvPosition;
#endif
{float h=max(0.,position.y);float a=sin(uT*1.9+mvPosition.x*.9+mvPosition.z*.6)+.5*sin(uT*3.7+mvPosition.x*2.3-mvPosition.z*1.7);mvPosition.x+=${viento.toFixed(3)}*h*h*(a+.6);mvPosition.z+=${viento.toFixed(3)}*.5*h*h*a;}
mvPosition=modelViewMatrix*mvPosition;gl_Position=projectionMatrix*mvPosition;`);
 s.fragmentShader=s.fragmentShader.replace('#include <normal_fragment_begin>','float faceDirection=1.;vec3 normal=normalize(vNormal);vec3 nonPerturbedNormal=normal;').replace('#include <lights_fragment_end>',`#include <lights_fragment_end>
#if NUM_DIR_LIGHTS>0
{float sh=reflectedLight.directDiffuse.g/max(.001,diffuseColor.g);vec3 L=directionalLights[0].direction;float tr=.35+.65*pow(clamp(dot(-L,geometryViewDir)*.5+.5,0.,1.),2.);reflectedLight.directDiffuse+=diffuseColor.rgb*vec3(1.05,1.10,.45)*directionalLights[0].color*${luz.toFixed(2)}*.32*tr;}
#endif`);};m.customProgramCacheKey=()=>'hoj'+viento+','+luz;return m;};
// el suelo por capas: máscara MK (R hierba, G rodera/pisado, B húmedo) en metros x −64…214, z −22…48; lejos, las parcelas pintadas
export const MK={x0:-64,x1:214,z0:-22,z1:48};
export const suelo110=(m,mk,o={})=>{m.onBeforeCompile=s=>{VERT(s);Object.assign(s.uniforms,{tM:{value:mk},tT:{value:txt('tierra')},tTn:{value:txt('tierra_n')},tH:{value:txt('hierba')},tHn:{value:txt('hierba_n')},tG:{value:txt('grano')}});
 s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\n'+VAR+'uniform sampler2D tM,tT,tTn,tH,tHn,tG;vec3 gN;float gHi;').replace('#include <map_fragment>',`#include <map_fragment>
{vec2 p=vWo.xz;float d=distance(cameraPosition,vWo);vec2 q=(p-vec2(${MK.x0}.,${MK.z0}.))/vec2(${MK.x1-MK.x0}.,${MK.z1-MK.z0}.);vec2 e=smoothstep(vec2(0.),vec2(.02,.06),q)*smoothstep(vec2(0.),vec2(.02,.06),1.-q);float den=e.x*e.y;vec3 mk=texture2D(tM,vec2(q.x,1.-q.y)).rgb;
 vec3 g1=texture2D(tG,p*.043).rgb,g2=texture2D(tG,p*.31).rgb;vec3 t1=texture2D(tT,p*.42).rgb,t2=texture2D(tT,p.yx*.137+.3).rgb;vec3 ti=mix(t1,t2,.38);ti*=mix(vec3(1.08,.99,.86),vec3(1.05,1.05,1.02),g1.r);ti*=.80+.42*g1.g;ti*=mix(vec3(1.),vec3(.58,.51,.47),mk.g);ti*=mix(vec3(.74,.70,.66),vec3(1.20,1.19,1.16),smoothstep(.28,.74,.55*g1.b+.45*g1.g));ti*=1.+.24*smoothstep(.06,.28,mk.g)*(1.-smoothstep(.30,.60,mk.g))*mk.b;{float hu=smoothstep(.45,.85,mk.g)*mk.b*(1.-smoothstep(9.,26.,d));ti*=1.-.30*hu*smoothstep(-.1,.5,sin(p.x*30.+sin(p.y*22.)*1.2));}ti*=.86+.30*texture2D(tG,p*1.3).b;ti=mix(ti,ti*vec3(1.14,1.12,1.05),(1.-mk.g)*g2.r*.6);
 vec3 hi=mix(texture2D(tH,p*.62).rgb,texture2D(tH,p.yx*.23+.4).rgb,.4);hi*=mix(vec3(1.20,1.10,.72),vec3(.86,1.06,.92),g1.b);hi*=.78+.5*g1.g;
 gHi=smoothstep(.36,.60,mk.r+(g2.g-.5)*.55+(g2.b-.5)*.25);vec3 c=mix(ti*mix(1.,.72,smoothstep(.12,.42,mk.r)*(1.-gHi)),hi,gHi);
 float a=texture2D(tG,p*.02).g,b=texture2D(tG,p*.13).b;vec3 lej=diffuseColor.rgb*(.78+.26*a+.18*b);diffuseColor.rgb=mix(lej,c,den);
 float kn=den*(1.-smoothstep(14.,46.,d));vec3 n1=texture2D(tTn,p*.42).xyz*2.-1.,n2=texture2D(tHn,p*.62).xyz*2.-1.;gN=mix(n1*1.25,n2*.8,gHi)*kn;}`).replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
normal=normalize(normal+(viewMatrix*vec4(gN.x,0.,-gN.y,0.)).xyz);`);};m.customProgramCacheKey=()=>'sue'+(o.k||'');return m;};
// ================= CIELO QUE SE REFLEJA =================
export function entorno(r,U){const sc=new THREE.Scene(),m=new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,uniforms:{top:U.top,mid:U.mid,hor:U.hor},vertexShader:'varying vec3 vD;void main(){vD=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:`uniform vec3 top,mid,hor;varying vec3 vD;float b(vec3 c,float r){return 1.-smoothstep(r*.45,r,distance(vD,normalize(c)));}
 void main(){float y=vD.y;vec3 c=mix(hor*1.05,mid,smoothstep(0.,.22,y));c=mix(c,top*1.05,smoothstep(.18,.75,y));float n=0.;n=max(n,b(vec3(.7,.42,.6),.34));n=max(n,b(vec3(1.,.38,.2),.26));n=max(n,b(vec3(-.5,.36,.9),.30));n=max(n,b(vec3(-.95,.45,-.1),.32));n=max(n,b(vec3(.15,.55,.85),.26));n=max(n,b(vec3(-.3,.45,-.9),.35));n=max(n,b(vec3(.6,.4,-.8),.3));c=mix(c,vec3(1.75,1.68,1.55),n*step(0.,y)*.9);
  vec3 g=mix(vec3(.56,.36,.17),vec3(.33,.36,.12),smoothstep(-.5,-.12,y));vec3 ar=vec3(.055,.095,.045);float l=.045+.02*sin(vD.x*23.)+.015*sin(vD.z*37.);c=mix(ar,c,smoothstep(l,l+.02,y));c=mix(g,c,smoothstep(-.03,-.01,y));gl_FragColor=vec4(c,1.);}`});sc.add(new THREE.Mesh(new THREE.SphereGeometry(10,48,32),m));const p=new THREE.PMREMGenerator(r),t=p.fromScene(sc,.012,.1,50);p.dispose();return t.texture;}
// ================= REVELADO =================
export function revelado(r,W,H){const HF=THREE.HalfFloatType,A=new THREE.WebGLRenderTarget(W,H,{type:HF,samples:4,generateMipmaps:true,minFilter:THREE.LinearMipmapLinearFilter,depthTexture:new THREE.DepthTexture(W,H,THREE.UnsignedIntType)}),w=W/2,h=H/2,AO=new THREE.WebGLRenderTarget(w,h,{depthBuffer:false}),DO=new THREE.WebGLRenderTarget(w,h,{type:HF,depthBuffer:false});
 const VS='varying vec2 vU;void main(){vU=uv;gl_Position=vec4(position.xy,0.,1.);}',ca=new THREE.OrthographicCamera(-1,1,1,-1,0,1),Q=new THREE.Mesh(new THREE.PlaneGeometry(2,2)),sc=new THREE.Scene();sc.add(Q);Q.frustumCulled=false;
 const com={tD:{value:A.depthTexture},tC:{value:A.texture},cn:{value:.2},cf:{value:1100},tf:{value:new THREE.Vector2()},foc:{value:new THREE.Vector4(20,120,6,0)}};
 const Z=`uniform sampler2D tD,tC;uniform float cn,cf;uniform vec2 tf;uniform vec4 foc;varying vec2 vU;float zz(vec2 u){float d=textureLod(tD,u,0.).x;return cn*cf/(cf-d*(cf-cn));}vec3 pp(vec2 u){float z=zz(u);return vec3((u*2.-1.)*tf*z,-z);}float ign(vec2 p){return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715))));}float coc(float z){return foc.z*smoothstep(foc.x,foc.y,z);}\n`;
 const mk=(f,x={})=>new THREE.ShaderMaterial({depthTest:false,depthWrite:false,toneMapped:false,glslVersion:THREE.GLSL1,uniforms:Object.assign({},com,x),vertexShader:VS,fragmentShader:Z.replace(/textureLod/g,'texture2DLodEXT')+f});
 const mAO=mk(`void main(){vec3 P=pp(vU);float z=-P.z;if(z>140.){gl_FragColor=vec4(1.);return;}vec2 e=vec2(1./${w}.,1./${h}.);vec3 a=pp(vU+vec2(e.x,0.))-P,a2=P-pp(vU-vec2(e.x,0.)),b=pp(vU+vec2(0.,e.y))-P,b2=P-pp(vU-vec2(0.,e.y));if(abs(a2.z)<abs(a.z))a=a2;if(abs(b2.z)<abs(b.z))b=b2;vec3 N=normalize(cross(a,b));
 float o=0.,t=ign(gl_FragCoord.xy)*6.283;for(int i=0;i<14;i++){float k=(float(i)+.5)/14.,R=mix(.10,.95,k*k)*(1.+z*.035);float an=t+float(i)*2.39996;vec2 q=vec2(cos(an),sin(an))*R/(z*tf)*.5;q=clamp(q,-.09,.09);vec3 v=pp(vU+q)-P;float l=length(v)+1e-4;o+=max(0.,dot(v/l,N)-.10)*(1.-smoothstep(R*.9,R*2.2,l));}
 gl_FragColor=vec4(clamp(1.-o/14.*2.5,0.,1.),0.,0.,1.);}`);
 const mDO=mk(`void main(){float z0=zz(vU),c0=coc(z0);if(c0<.3){gl_FragColor=vec4(texture2D(tC,vU).rgb,0.);return;}vec3 s=vec3(0.);float n=0.,t=ign(gl_FragCoord.xy)*6.283;for(int i=0;i<26;i++){float r=sqrt((float(i)+.5)/26.)*c0,a=t+float(i)*2.39996;vec2 u=vU+vec2(cos(a),sin(a))*r/vec2(${w}.,${h}.);float c=coc(zz(u));float w=smoothstep(r-1.,r+.5,c+.001)*step(.3,c);vec3 q=min(texture2DLodEXT(tC,u,1.).rgb,vec3(3.));w*=1.+.6*dot(q,vec3(.33));s+=q*w;n+=w;}gl_FragColor=vec4(n>0.?s/n:texture2D(tC,vU).rgb,c0);}`);
 const mFI=mk(`uniform sampler2D tA,tB;uniform vec4 gr;uniform float sem;
 vec3 curva(vec3 x){vec3 y=x;vec3 q=vec3(.50)+.50*(1.-exp(-(x-.50)/.62));y=mix(x,q,step(.50,x));return y;}
 void main(){float z=zz(vU);vec2 e=vec2(1./${w}.,1./${h}.);float ao=0.,n=0.;for(int j=-2;j<2;j++)for(int i=-2;i<2;i++){vec2 u=vU+(vec2(float(i),float(j))+.5)*e;float k=1./(1.+abs(zz(u)-z)*8./(.4+z*.05));ao+=texture2D(tA,u).x*k;n+=k;}ao/=n;ao=mix(1.,ao,(1.-smoothstep(70.,135.,z)));
 vec3 c=texture2DLodEXT(tC,vU,0.).rgb;float co=coc(z);vec4 b=texture2D(tB,vU);c=mix(c,b.rgb,smoothstep(.3,1.3,co));
 c*=mix(vec3(.13,.09,.20),vec3(1.),pow(ao,1.25));
 vec3 bl=vec3(0.);bl+=max(texture2DLodEXT(tC,vU,4.).rgb-.75,0.)*.5+max(texture2DLodEXT(tC,vU,5.5).rgb-.65,0.)*.4+max(texture2DLodEXT(tC,vU,6.6).rgb-.55,0.)*.3;c+=min(bl,vec3(1.))*.16*vec3(1.,.93,.8);
 c*=gr.x;float l=dot(c,vec3(.25,.65,.10));c=max(vec3(0.),mix(vec3(l),c,gr.y));c=curva(c);
 c=mix(c*12.92,1.055*pow(max(c,vec3(0.)),vec3(1./2.4))-.055,step(.0031308,c));c=mix(c,c*c*(3.-2.*c),gr.z);c=mix(c+vec3(.012,.004,.030)*(1.-c),c,smoothstep(0.,.35,l));
 c+=(fract(sin(dot(gl_FragCoord.xy+sem*37.,vec2(12.9898,78.233)))*43758.5453)-.5)*.020;gl_FragColor=vec4(c,1.);}`,{tA:{value:AO.texture},tB:{value:DO.texture},gr:{value:new THREE.Vector4(1,1.1,.3,0)},sem:{value:0}});
 const pasa=(m,t)=>{Q.material=m;r.setRenderTarget(t);r.render(sc,ca);};
 return {A,mFI,pinta(scene,cam,s,D){com.cn.value=cam.near;com.cf.value=cam.far;const ty=Math.tan(cam.fov*Math.PI/360);com.tf.value.set(ty*cam.aspect,ty);const f=s.foco||[Math.max(17,D*1.45),Math.max(90,D*5.5),4.6];com.foc.value.set(f[0],f[1],s.dof===0?0:f[2],0);mFI.uniforms.sem.value=Math.floor((s.t||0)*30)%17;
  r.setRenderTarget(A);r.render(scene,cam);pasa(mAO,AO);pasa(mDO,DO);pasa(mFI,null);}};}
