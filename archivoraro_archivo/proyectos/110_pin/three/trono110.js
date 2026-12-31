// trono110.js — EL TRONO DEL RICO: cuero acolchado con brillo, ribetes de oro que siguen la forma, volutas con rubí, medallón del € y corona. Devuelve un grupo.
//   Frente hacia +z; asiento a y .88 (el rico va sentado con los pies en la peana, a y .20). Todo son superficies curvas, sin cajas a la vista.
import {mergeVertices} from 'three/addons/utils/BufferGeometryUtils.js';
export function trono({T3,tex,cuero='#0c8f58'}){
 const G=new T3.Group();G.name='trono';const V=(x,y,z)=>new T3.Vector3(x,y,z),PI=Math.PI,cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),S=(a,b,x)=>{const t=cl((x-a)/(b-a));return t*t*(3-2*t);};
 const hs=(x,y)=>{const q=Math.sin(x*127.1+y*311.7)*43758.5453;return q-Math.floor(q);},ru=(x,y)=>{const i=Math.floor(x),j=Math.floor(y),a=x-i,b=y-j,u=a*a*(3-2*a),v=b*b*(3-2*b);return (hs(i,j)*(1-u)+hs(i+1,j)*u)*(1-v)+(hs(i,j+1)*(1-u)+hs(i+1,j+1)*u)*v;};
 // ---------- materiales. Arrugas finas del cuero en relieve
 const ar=tex(512,512,(c,w,h)=>{c.fillStyle='#8a8a8a';c.fillRect(0,0,w,h);for(let i=0;i<2600;i++){const x=hs(i,1)*w,y=hs(i,2)*h,r=3+hs(i,3)*8;c.strokeStyle=`rgba(${hs(i,4)>.5?'40,40,40':'225,225,225'},.10)`;c.lineWidth=1.6;c.beginPath();c.arc(x,y,r,hs(i,5)*6,hs(i,5)*6+2.2);c.stroke();}},1);ar.colorSpace=T3.NoColorSpace;ar.wrapS=ar.wrapT=T3.RepeatWrapping;
 const ph=o=>new T3.MeshPhysicalMaterial(o),cu=ph({color:cuero,roughness:.46,clearcoat:.70,clearcoatRoughness:.26,envMapIntensity:.45,bumpMap:ar,bumpScale:1.1,vertexColors:true}),
  oro=ph({color:'#ffb521',metalness:.72,roughness:.20,clearcoat:.6,clearcoatRoughness:.08,envMapIntensity:1.7,emissive:'#7a4300',emissiveIntensity:.30}),oroC=ph({color:'#ffd766',metalness:.70,roughness:.14,clearcoat:.8,clearcoatRoughness:.05,envMapIntensity:1.8,emissive:'#7a4d00',emissiveIntensity:.45}),
  mar=ph({color:'#fbf7f2',roughness:.28,clearcoat:.6,clearcoatRoughness:.15}),gema=c=>ph({color:c,roughness:.05,clearcoat:1,clearcoatRoughness:.02,envMapIntensity:2.2,emissive:c,emissiveIntensity:.28}),rub=gema('#e0102f'),zaf=gema('#1f6bff'),per=ph({color:'#fff8ee',roughness:.18,clearcoat:1});
 const add=(g,m,p,r)=>{const q=new T3.Mesh(g,m);if(p)q.position.set(...p);if(r)q.rotation.set(...r);q.castShadow=q.receiveShadow=true;q.name='trono';G.add(q);return q;};
 const bl=g=>{if(!g.attributes.color)g.setAttribute('color',new T3.Float32BufferAttribute(new Float32Array(g.attributes.position.count*3).fill(1),3));return g;};
 const esf=(p,s,m,r)=>{const g=new T3.SphereGeometry(1,28,20);g.scale(...(Array.isArray(s)?s:[s,s,s]));return add(g,m,p,r);};
 const crv=(P,c=false)=>new T3.CatmullRomCurve3(P.map(p=>V(...p)),c,'centripetal'),tubo=(P,r,m,c=false,n=90)=>add(new T3.TubeGeometry(crv(P,c),n,r,12,c),m);
 // tubo que cambia de grosor (patas y roleos)
 const tuboV=(P,R,m,n=48,k=16)=>{const c=crv(P),g=new T3.TubeGeometry(c,n,1,k),p=g.attributes.position;for(let i=0;i<=n;i++){const u=i/n,q=c.getPointAt(u),f=u*(R.length-1),a=Math.min(R.length-2,Math.floor(f)),r=R[a]+(R[a+1]-R[a])*S(0,1,f-a);for(let j=0;j<=k;j++){const e=i*(k+1)+j;p.setXYZ(e,q.x+(p.getX(e)-q.x)*r,q.y+(p.getY(e)-q.y)*r,q.z+(p.getZ(e)-q.z)*r);}}g.computeVertexNormals();return add(g,m);};
 // cojín: caja de malla densa llevada a forma de almohada, con barriga, costuras hundidas (cost) y arrugas junto a los bordes
 const cojinD=(p,[a,h,c],o={})=>{const {ar=1,sem=0,cost=[],n=5.5}=o,g0=new T3.BoxGeometry(2,2,2,Math.round(40+a*60),22,Math.round(40+c*50));g0.deleteAttribute('uv');g0.deleteAttribute('normal');const g=mergeVertices(g0,1e-4),q=g.attributes.position,C=[],U=[],N=.62*n;
  for(let i=0;i<q.count;i++){let x=q.getX(i),y=q.getY(i),z=q.getZ(i);const m=Math.pow(Math.pow(Math.abs(x),n)+Math.pow(Math.abs(z),n)+Math.pow(Math.abs(y),N),-1/n);let X=x*m,Z=z*m,Y=Math.sign(y)*Math.pow(Math.abs(y*m),1);let k=.70+.30*S(-.6,.3,Y),yy=Y*h/2;
   if(Y>0){const bo=Math.max(Math.abs(X),Math.abs(Z));yy+=Y*h*.16*(1-X*X)*(1-Z*Z);let pr=0;for(const s of cost){const d=X-s;yy-=Y*h*.17*Math.exp(-d*d*300);k*=1-.42*Math.exp(-d*d*700);pr=Math.max(pr,Math.exp(-d*d*30));}
    const w=Math.max(S(.55,.95,bo)*(1-S(.96,1,bo)),pr*.7);yy+=ar*Y*w*.011*Math.sin(X*9*(1+sem%2)+Z*21+5*ru(X*3+sem,Z*3+4))*ru(X*3.1+sem,Z*3.7+9);}
   q.setXYZ(i,X*a/2,yy,Z*c/2);C.push(k,k,k);U.push(X*a*1.1,Z*c*1.1+yy);}
  g.setAttribute('uv',new T3.Float32BufferAttribute(U,2));g.setAttribute('color',new T3.Float32BufferAttribute(C,3));g.computeVertexNormals();return add(g,cu,p,o.rot);};
 // ================= PEANA de mármol, dos escalones redondeados con filo de oro =================
 {const L=(P)=>new T3.LatheGeometry(P.map(([x,y])=>new T3.Vector2(x,y)),72);add(L([[1.40,0],[1.74,0],[1.775,.02],[1.775,.075],[1.74,.10],[1.52,.10]]),mar);add(L([[1.52,.10],[1.52,.17],[1.49,.198],[0,.20]]),mar);for(const [r,y,k] of [[1.775,.048,.022],[1.522,.125,.026]]){const g=new T3.TorusGeometry(r,k,14,96);g.rotateX(PI/2);add(g,oroC,[0,y,0]);}}
 // ================= PATAS: cabriolé con garra de león =================
 for(const s of [-1,1]){tuboV([[s*.70,.66,.44],[s*.80,.55,.53],[s*.79,.42,.56],[s*.73,.31,.55],[s*.755,.25,.59]],[.105,.115,.075,.052,.07],oro);
  for(const d of [-1,0,1]){esf([s*.755+d*.062,.245,.655-Math.abs(d)*.02],[.040,.045,.075],oroC);}esf([s*.755,.262,.60],[.095,.062,.075],oro);
  tuboV([[s*.70,.66,-.42],[s*.76,.50,-.50],[s*.74,.34,-.52],[s*.78,.23,-.58]],[.10,.09,.055,.07],oro);}
 // ================= ARMAZÓN DEL ASIENTO: faldón curvo de oro con moldura, perlas y medallón =================
 {const fr=x=>.60+.045*(1-(x/.86)**2),nx=60,rail=(y,r,m)=>tubo([...Array(nx+1)].map((_,i)=>{const x=-.86+1.72*i/nx;return [x,y,fr(x)+.015];}),r,m,false,nx);
  const sh=new T3.Shape();sh.moveTo(-.86,-.56);sh.lineTo(.86,-.56);for(let i=0;i<=nx;i++){const x=.86-1.72*i/nx;sh.lineTo(x,fr(x));}const g=new T3.ExtrudeGeometry(sh,{depth:.15,bevelEnabled:true,bevelSize:.018,bevelThickness:.018,bevelSegments:4});g.rotateX(PI/2);g.translate(0,.78,0);g.scale(1,1,1);add(g,oro);rail(.775,.028,oroC);rail(.625,.024,oroC);
  for(let i=0;i<19;i++){const x=-.78+1.56*i/18;if(Math.abs(x)<.17)continue;esf([x,.700,fr(x)+.022],.021,oroC);}
  // medallón con el €
  const zf=fr(0)+.02;const d=new T3.CylinderGeometry(.150,.158,.05,48);d.rotateX(PI/2);add(d,oro,[0,.690,zf+.012]);const t=new T3.TorusGeometry(.142,.020,14,56);add(t,oroC,[0,.690,zf+.040]);
  const e=new T3.TorusGeometry(.062,.017,12,40,PI*1.42);e.rotateZ(PI*.29);add(e,oroC,[.014,.690,zf+.046]);for(const y of [-.018,.018]){const b=new T3.CapsuleGeometry(.0095,.070,6,10);b.rotateZ(PI/2);add(b,oroC,[-.034,.690+y,zf+.048]);}}
 // ================= ASIENTO: cojín gordo de tres gajos con vivo de oro =================
 cojinD([0,.905,.07],[1.52,.23,1.24],{cost:[-.34,.34],sem:3});
 {const P=[],a=.757,c=.620,e=.34,sg=t=>Math.sign(t)*Math.pow(Math.abs(t),e);for(let i=0;i<96;i++){const t=i/96*2*PI;P.push([a*sg(Math.cos(t)),.893,.07+c*sg(Math.sin(t))]);}tubo(P,.013,oroC,true,260);}
 // ================= RESPALDO: silueta curva, marco de oro con dos molduras y capitoné hondo =================
 const RE=new T3.Group();RE.position.set(0,.80,-.50);RE.rotation.x=-.085;RE.name='trono';G.add(RE);const enR=q=>{G.remove(q);RE.add(q);return q;};
 // media silueta de abajo arriba [x,y]
 const SI=k=>{const c=crv([[.74*k,-.06,0],[.79*k,.40,0],[.86*k,.92,0],[.885*k,1.28,0],[.80*k,1.56,0],[.60*k,1.70,0],[.36*k,1.78,0],[.17*k,1.93,0],[0,2.02,0]]);return c.getSpacedPoints(90).map(p=>[p.x,p.y]);},SIL=SI(1);
 const enc=(P,d)=>{const cy=.95;return P.map(([x,y],i)=>{const a=P[Math.max(0,i-1)],b=P[Math.min(P.length-1,i+1)],dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy)||1;return [Math.max(0,x-dy/l*d),y+dx/l*d];});};
 const cont=P=>[...P,...P.slice(0,-1).reverse().map(([x,y])=>[-x,y])];
 {const sh=new T3.Shape();cont(SIL).forEach(([x,y],i)=>i?sh.lineTo(x,y):sh.moveTo(x,y));const g=new T3.ExtrudeGeometry(sh,{depth:.12,bevelEnabled:true,bevelSize:.035,bevelThickness:.04,bevelSegments:6});g.translate(0,0,-.10);enR(add(g,oro));
  const T=(d,z,r,m)=>enR(add(new T3.TubeGeometry(crv(cont(enc(SIL,d)).map(([x,y])=>[x,y,z])),220,r,12),m));T(-.005,.045,.040,oroC);T(.150,.055,.024,oroC);
  // hilera de tachuelas entre las dos molduras
  const Q=cont(enc(SIL,.078)),c=crv(Q.map(([x,y])=>[x,y,.062])).getSpacedPoints(46);c.forEach((p,i)=>{if(i>1&&i<45)enR(esf([p.x,p.y,p.z],.0215,oroC));});}
 // capitoné: malla densa dentro de la moldura; pliegues en diagonal y botones de oro en los cruces
 {const IN=enc(SIL,.155),yb=.0,yt=IN[IN.length-1][1]-.005,an=y=>{for(let i=1;i<IN.length;i++)if(IN[i][1]>=y&&IN[i-1][1]<=y){const a=IN[i-1],b=IN[i];return a[0]+(b[0]-a[0])*(y-a[1])/((b[1]-a[1])||1);}return 0;};
  const nu=170,nv=260,P=[],U=[],C=[],I=[],dx=.335,dy=.40,y0=.30;const pl=(x,y)=>{const p=x/dx+(y-y0)/dy,q=x/dx-(y-y0)/dy,a=Math.abs(Math.sin(PI*p/1)),b=Math.abs(Math.sin(PI*q));return [a,b];};
  const Z=(x,y,u,v)=>{const bo=Math.pow(cl(1-Math.pow(Math.abs(u),7)),.5)*Math.pow(cl(1-Math.pow(v,16)),.5)*S(0,.05,v);const [a,b]=pl(x,y),t=Math.pow(a*b,.42),ho=Math.exp(-(a*a+b*b)*7);return [(.028+.118*t-.022*ho+.006*(ru(x*7,y*7)-.5))*bo+.062,t,ho,bo];};
  for(let j=0;j<=nv;j++){const v=j/nv,y=yb+(yt-yb)*(1-Math.pow(1-v,1.25)),w=an(y);for(let i=0;i<=nu;i++){const u=-1+2*i/nu,x=u*w,[z,t,ho,bo]=Z(x,y,u,v);P.push(x,y,z);U.push(x*2,y*2);const k=(.38+.62*S(0,.62,t))*(.55+.45*S(0,.5,bo))*(1-.35*ho);C.push(k,k,k);}}
  for(let j=0;j<nv;j++)for(let i=0;i<nu;i++){const q=j*(nu+1)+i;I.push(q,q+1,q+nu+1,q+1,q+nu+2,q+nu+1);}
  const g=new T3.BufferGeometry();g.setAttribute('position',new T3.Float32BufferAttribute(P,3));g.setAttribute('uv',new T3.Float32BufferAttribute(U,2));g.setAttribute('color',new T3.Float32BufferAttribute(C,3));g.setIndex(I);g.computeVertexNormals();enR(add(g,cu));
  for(let m=-3;m<=5;m++)for(let n=-3;n<=3;n++){const p=m,q=n,x=(p+q)/2*dx,y=y0+(p-q)/2*dy;if(y<.12||y>yt-.12)continue;const w=an(y);if(Math.abs(x)>w-.11)continue;enR(esf([x,y,.094],[.037,.037,.024],oroC));}}
 // ================= CIMA: dos roleos, y la corona encima con su cojín =================
 for(const s of [-1,1]){const X=s*.845,Y=1.47,c=new T3.CylinderGeometry(.125,.135,.16,56);c.rotateX(PI/2);enR(add(c,oro,[X,Y,.01]));const t=new T3.TorusGeometry(.116,.023,16,64);enR(add(t,oroC,[X,Y,.092]));enR(esf([X,Y,.088],[.066,.066,.045],rub));}
 {const cr=new T3.Group();cr.position.set(0,2.03,-.03);cr.rotation.x=.085;cr.name='trono';RE.add(cr);const en=q=>{(q.parent||G).remove(q);cr.add(q);return q;},L=(P,m)=>en(add(new T3.LatheGeometry(P.map(([x,y])=>new T3.Vector2(x,y)),64),m));
  L([[.0,-.02],[.21,-.01],[.255,.03],[.255,.055],[.0,.06]],oro);L([[.235,.05],[.262,.055],[.262,.150],[.240,.155]],oro);for(const y of [.055,.152]){const t=new T3.TorusGeometry(.262,.017,12,64);t.rotateX(PI/2);en(add(t,oroC,[0,y,0]));}
  // bonete de cuero hinchado dentro
  {const g=bl(new T3.SphereGeometry(1,48,28));g.scale(.225,.12,.225);en(add(g,cu,[0,.15,0]));}
  const N=8;for(let i=0;i<N;i++){const a=i/N*2*PI,c=Math.cos(a),q=Math.sin(a),sh=new T3.Shape();sh.moveTo(-.088,0);sh.quadraticCurveTo(-.030,.05,-.016,.185);sh.quadraticCurveTo(0,.21,.016,.185);sh.quadraticCurveTo(.030,.05,.088,0);const g=new T3.ExtrudeGeometry(sh,{depth:.022,bevelEnabled:true,bevelSize:.007,bevelThickness:.007,bevelSegments:3,curveSegments:14});g.translate(0,0,-.011);g.rotateX(.16);const m=add(g,oro,[.258*q,.15,.258*c],[0,a,0]);en(m);en(esf([.298*q,.372,.298*c],.034,per));en(esf([.268*q,.103,.268*c],[.030,.030,.030],i%2?zaf:rub));}}
 // ================= BRAZOS: costado acolchado, cojín arriba y voluta de oro con rubí delante =================
 for(const s of [-1,1]){const x=s*.845;
  // costado: cuero hinchado entre dos marcos de oro
  cojinD([x,.985,-.02],[.13,.36,.98],{ar:.4,sem:7});tuboV([[x,.80,-.50],[x,1.0,-.50],[x,1.16,-.50]],[.05,.045,.05],oro,20);
  // montante delantero en S y voluta
  tuboV([[x,.72,.50],[x,.84,.565],[x,.98,.555],[x,1.08,.53]],[.080,.062,.060,.085],oro,36);
  cojinD([x,1.215,.02],[.27,.20,1.10],{ar:.9,sem:5+s});
  {const P=[],e=.32,sg=t=>Math.sign(t)*Math.pow(Math.abs(t),e);for(let i=0;i<80;i++){const t=i/80*2*PI;P.push([x+.132*sg(Math.cos(t)),1.195,.02+.546*sg(Math.sin(t))]);}tubo(P,.011,oroC,true,200);}
  const c=new T3.CylinderGeometry(.150,.160,.10,56);c.rotateX(PI/2);add(c,oro,[x,1.195,.575]);const t=new T3.TorusGeometry(.140,.026,16,64);add(t,oroC,[x,1.195,.628]);const t2=new T3.TorusGeometry(.088,.013,12,48);add(t2,oroC,[x,1.195,.630]);esf([x,1.195,.622],[.066,.066,.045],rub);}
 G.userData.asiento=.88;return G;
}
