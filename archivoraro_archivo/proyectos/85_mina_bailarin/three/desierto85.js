// desierto85.js — DECORADO DEL 85: línea defensiva en el desierto del norte de África (1942), el «jardín del diablo».
// Coordenadas (las del 83): x = hacia el enemigo, y = arriba, z = lateral.
//  · Nuestro campamento: x -40..-12 (sacos, red de camuflaje, tiendas, camión, cocina, cajas de minas, radio, tendedero, palmeras).
//  · Alambre de un hilo con triángulos rojos y cartel «¡PELIGRO! MINAS» en x = -10. Campo de minas: x -9..42, |z| < 24.
//  · Huellas del bailarín en la arena, camión quemado en el campo, calavera de camello.
//  · Línea enemiga: cresta de duna en x ≈ 50 (sacos, concertina, tiendas, dos tanques semienterrados, camión).
//  · Lejos: dunas grandes, cantil rocoso, postes de telégrafo a lo largo de la pista, oasis.
import * as THREE from 'three';
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
const ss=(a,b,x)=>{const t=Math.max(0,Math.min(1,(x-a)/(b-a)));return t*t*(3-2*t);};
const dune=(u)=>{const f=u-Math.floor(u);return f<.72?Math.pow(f/.72,1.6):Math.pow((1-f)/.28,.9);};   // perfil de duna: ladera larga y cara de avalancha corta
export function hgt85(x,z){
  let y=1.3*ss(-12,-34,x);                                                     // nuestra loma suave (campamento)
  y+=2.6*ss(41,52,x)*(1-.5*ss(64,80,x));                                       // cresta de duna enemiga
  const inF=(x>-12&&x<44&&Math.abs(z)<26)?.22:1;                               // el campo de minas casi llano
  y+=inF*(.16*Math.sin(x*.21+z*.13)+.1*Math.sin(x*.47-z*.39+1.7)+.05*Math.sin(x*1.3+z*.9));
  const d=Math.hypot(x-5,z*1.15);const far=ss(70,170,d);
  y+=far*(4+9*dune((x*.6+z*.8)*.012+.3*Math.sin(z*.01)))*(.7+.3*Math.sin(x*.007-z*.011));
  y+=ss(260,420,d)*30*(.5+.5*Math.sin(Math.atan2(z,x)*2.0+1.2));               // cordones lejanos
  return y;}
export const CAMP={kitchen:[-19.5,-2.5],truck:[-25,-11],tents:[[-31,-3.5,0.15],[-34.5,-11,-.1],[-28.5,-18.5,.35]],pit:[-14.6,-6.2],crates:[-12.9,-1.2],radio:[-23.5,-6.8],sign:[-11.2,1.4]};
export function buildDesert(C){
  const {scene,tex,blot,specks,STD,MAT,rnd,hash}=C;const hgt=hgt85;const G=new THREE.Group();G.name='desierto85';scene.add(G);
  const UPD=[];
  // ---------- texturas ----------
  const sandT=tex(1024,1024,(g,w,h)=>{g.fillStyle='#ffffff';g.fillRect(0,0,w,h);blot(g,w,h,320,['#efe6d6','#f8f2e6','#e2d6c0','#fffaf0','#e8dcc8'],6,46,.5);
    for(let i=0;i<9000;i++){const c=rnd();g.fillStyle=c<.35?'rgba(110,80,50,.35)':c<.6?'rgba(150,120,90,.3)':'rgba(255,250,236,.4)';const r=.6+rnd()*1.8;g.beginPath();g.ellipse(rnd()*w,rnd()*h,r,r*(.6+rnd()*.4),rnd()*3,0,7);g.fill();}
    for(let i=0;i<260;i++){g.fillStyle=rnd()<.5?'rgba(120,96,70,.55)':'rgba(170,140,110,.5)';const r=2+rnd()*4;g.beginPath();g.ellipse(rnd()*w,rnd()*h,r,r*.7,rnd()*3,0,7);g.fill();}},[1,1]);
  sandT.repeat.set(1,1);
  const ripT=tex(512,512,(g,w,h)=>{g.fillStyle='#808080';g.fillRect(0,0,w,h);for(let y=-20;y<h+20;y+=11){g.beginPath();for(let x=0;x<=w;x+=8){const yy=y+Math.sin(x*.035+y*.3)*4+Math.sin(x*.011+y)*3;x?g.lineTo(x,yy):g.moveTo(x,yy);}g.strokeStyle='rgba(255,255,255,.55)';g.lineWidth=3;g.stroke();g.translate(0,3);g.strokeStyle='rgba(0,0,0,.45)';g.lineWidth=3;g.stroke();g.translate(0,-3);}},[1,1]);
  const canvasT=tex(256,256,(g,w,h)=>{g.fillStyle='#c4ad84';g.fillRect(0,0,w,h);for(let y=0;y<h;y+=3){g.fillStyle='rgba(80,60,30,.08)';g.fillRect(0,y,w,1);}for(let x=0;x<w;x+=3){g.fillStyle='rgba(255,240,210,.06)';g.fillRect(x,0,1,h);}blot(g,w,h,26,['#a8916a','#d6c09a','#9a8460'],10,50,.35);});
  const paintT=tex(512,512,(g,w,h)=>{g.fillStyle='#c8aa74';g.fillRect(0,0,w,h);blot(g,w,h,80,['#bc9c64','#d4b884','#b09060','#dcc494'],10,60,.35);specks(g,w,h,600,['#8a7048','#e8d4a8','#6a5438'],1,3,.35);
    for(let i=0;i<30;i++){g.strokeStyle='rgba(90,70,40,.12)';g.lineWidth=1+rnd()*2;const x=rnd()*w;g.beginPath();g.moveTo(x,rnd()*h*.3);g.lineTo(x+rnd()*4-2,h);g.stroke();}});
  const woodT=tex(256,256,(g,w,h)=>{g.fillStyle='#a07a50';g.fillRect(0,0,w,h);for(let i=0;i<46;i++){g.strokeStyle=rnd()<.5?'#7a5a38':'#bc9466';g.globalAlpha=.5;g.lineWidth=1+rnd()*2;const y=rnd()*h;g.beginPath();g.moveTo(0,y);g.bezierCurveTo(w*.3,y+rnd()*8-4,w*.7,y+rnd()*8-4,w,y);g.stroke();}g.globalAlpha=1;});
  const crateT=(txt,sub)=>tex(512,256,(g,w,h)=>{g.fillStyle='#9c7c52';g.fillRect(0,0,w,h);for(let y=0;y<h;y+=64){g.fillStyle='rgba(50,34,20,.5)';g.fillRect(0,y,w,4);}for(let i=0;i<40;i++){g.strokeStyle=rnd()<.5?'#7a5c38':'#b8946a';g.globalAlpha=.5;const y=rnd()*h;g.beginPath();g.moveTo(0,y);g.lineTo(w,y+rnd()*6-3);g.stroke();}g.globalAlpha=1;
    g.strokeStyle='#5a4028';g.lineWidth=14;g.strokeRect(7,7,w-14,h-14);g.fillStyle='rgba(30,26,22,.85)';g.font='bold 92px "DejaVu Sans", sans-serif';g.textAlign='center';g.fillText(txt,w/2,h*.56);if(sub){g.font='bold 34px "DejaVu Sans", sans-serif';g.fillText(sub,w/2,h*.82);}},[1,1]);
  const netT=tex(512,512,(g,w,h)=>{g.clearRect(0,0,w,h);g.strokeStyle='rgba(70,60,40,1)';g.lineWidth=3;for(let i=-w;i<w*2;i+=26){g.beginPath();g.moveTo(i,0);g.lineTo(i+h,h);g.stroke();g.beginPath();g.moveTo(i,h);g.lineTo(i+h,0);g.stroke();}
    for(let i=0;i<2600;i++){const x=rnd()*w,y=rnd()*h;g.fillStyle=['#a89060','#8a7a4a','#b8a070','#7a6a40','#c4ac7c','#6e6a3e'][i%6];g.save();g.translate(x,y);g.rotate(rnd()*6.28);g.beginPath();g.ellipse(0,0,4+rnd()*6,2+rnd()*3,0,0,7);g.fill();g.restore();}},[1,1]);
  const frondT=tex(256,64,(g,w,h)=>{g.clearRect(0,0,w,h);g.strokeStyle='#5a6a2a';g.lineWidth=5;g.beginPath();g.moveTo(0,h/2);g.lineTo(w,h/2);g.stroke();
    for(let x=6;x<w-6;x+=7){const L=(h/2-3)*Math.sin(Math.PI*x/w)+4;g.strokeStyle=['#5e7a2c','#6e8a34','#4e6a24','#7e8e3a'][(x/7|0)%4];g.lineWidth=4;[-1,1].forEach(s=>{g.beginPath();g.moveTo(x,h/2);g.lineTo(x+9,h/2+s*L);g.stroke();});}},[1,1]);
  const barkT=tex(128,256,(g,w,h)=>{g.fillStyle='#8a7050';g.fillRect(0,0,w,h);for(let y=0;y<h;y+=14){g.fillStyle='rgba(60,44,28,.6)';g.fillRect(0,y,w,4);g.fillStyle='rgba(180,150,110,.35)';g.fillRect(0,y+5,w,3);}specks(g,w,h,300,['#5a4630','#a88a64'],1,3,.5);});
  const signT=tex(512,384,(g,w,h)=>{g.fillStyle='#e8dcb8';g.fillRect(0,0,w,h);blot(g,w,h,24,['#d2c49e','#f4ead0','#c8b48a'],20,60,.4);g.strokeStyle='#a82418';g.lineWidth=18;g.strokeRect(16,16,w-32,h-32);
    g.fillStyle='#1c1814';g.beginPath();g.ellipse(256,118,60,56,0,0,7);g.fill();g.fillRect(224,146,64,38);g.fillStyle='#e8dcb8';[[232,116],[280,116]].forEach(([x,y])=>{g.beginPath();g.ellipse(x,y,16,18,0,0,7);g.fill();});
    g.beginPath();g.moveTo(256,132);g.lineTo(246,154);g.lineTo(266,154);g.fill();for(let i=0;i<4;i++)g.fillRect(230+i*15,170,8,14);
    g.strokeStyle='#1c1814';g.lineWidth=17;g.lineCap='round';g.beginPath();g.moveTo(172,68);g.lineTo(340,196);g.moveTo(340,68);g.lineTo(172,196);g.stroke();
    g.fillStyle='#a82418';g.font='bold 64px "DejaVu Sans", sans-serif';g.textAlign='center';g.fillText('¡PELIGRO!',256,272);g.fillText('MINAS',256,340);},[1,1]);
  const triT=tex(128,128,(g,w,h)=>{g.fillStyle='#d8d0c0';g.fillRect(0,0,w,h);g.fillStyle='#b82818';g.beginPath();g.moveTo(10,14);g.lineTo(118,14);g.lineTo(64,116);g.closePath();g.fill();g.strokeStyle='#f0ead8';g.lineWidth=8;g.stroke();},[1,1]);
  const arrowT=(txt,col)=>tex(512,96,(g,w,h)=>{g.fillStyle=col;g.fillRect(0,0,w,h);for(let i=0;i<20;i++){g.strokeStyle='rgba(60,40,20,.25)';const y=rnd()*h;g.beginPath();g.moveTo(0,y);g.lineTo(w,y+rnd()*4-2);g.stroke();}g.fillStyle='#1c1814';g.font='bold 54px "DejaVu Sans", sans-serif';g.textAlign='center';g.fillText(txt,w/2-14,h*.7);},[1,1]);
  const printT=tex(64,128,(g,w,h)=>{g.clearRect(0,0,w,h);g.fillStyle='rgba(120,90,60,1)';g.beginPath();g.ellipse(32,40,20,30,0,0,7);g.fill();g.beginPath();g.ellipse(32,100,15,20,0,0,7);g.fill();g.fillStyle='rgba(80,60,40,1)';for(let y=20;y<64;y+=9)g.fillRect(16,y,32,3);for(let y=88;y<116;y+=8)g.fillRect(20,y,24,3);},[1,1]);
  const jerryT=tex(128,128,(g,w,h)=>{g.fillStyle='#a8925e';g.fillRect(0,0,w,h);g.strokeStyle='rgba(60,46,26,.6)';g.lineWidth=8;g.beginPath();g.moveTo(14,14);g.lineTo(114,114);g.moveTo(114,14);g.lineTo(14,114);g.stroke();g.strokeRect(6,6,w-12,h-12);},[1,1]);
  const M={
    sand:STD({map:sandT,bumpMap:ripT,bumpScale:1.2,vertexColors:true,roughness:1}),far:STD({map:sandT,vertexColors:true,roughness:1}),
    lona:STD({map:canvasT,roughness:.95,side:THREE.DoubleSide}),lonaOsc:STD({map:canvasT,color:0x9a8a6a,roughness:.95,side:THREE.DoubleSide}),pintura:STD({map:paintT,roughness:.6,metalness:.15}),
    madera:STD({map:woodT,roughness:.9}),oscuro:STD({color:0x1c1814,roughness:.9}),goma:STD({color:0x24221e,roughness:.95}),hierro:STD({color:0x3a3632,roughness:.55,metalness:.6}),
    saco:MAT.saco,red:STD({map:netT,alphaTest:.45,side:THREE.DoubleSide,roughness:1}),hoja:STD({map:frondT,alphaTest:.4,side:THREE.DoubleSide,roughness:.85}),tronco:STD({map:barkT,roughness:1}),
    cartel:STD({map:signT,roughness:.9}),tri:STD({map:triT,roughness:.7,metalness:.2}),oxido:MAT.oxido,quemado:MAT.quemado,roca:STD({color:0xb09070,roughness:1,flatShading:true}),
    roca2:STD({color:0x9a7a5c,roughness:1,flatShading:true}),hueso:STD({color:0xeee4cc,roughness:.8}),bidon:STD({map:paintT,color:0x9aa080,roughness:.6,metalness:.25}),bidonR:STD({map:paintT,color:0xc06a3a,roughness:.6,metalness:.25}),
    jerry:STD({map:jerryT,roughness:.6,metalness:.2}),cristal:STD({color:0x26343a,roughness:.1,metalness:.5}),blanco:STD({color:0xf0ece0,roughness:.9}),cuerda:STD({color:0x6a5a40,roughness:1}),
    olla:STD({color:0x2a2a2a,roughness:.5,metalness:.6}),mina:STD({color:0x5e6048,roughness:.7,metalness:.35}),cinta:STD({color:0xf4f0e6,roughness:.8}),huella:STD({map:printT,transparent:true,opacity:.42,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-4,polygonOffsetUnits:-4}),
    enemigo:STD({map:paintT,color:0xd8c8a0,roughness:.6,metalness:.15}),
  };
  const add=(geo,mat,x,y,z,ry=0,cast=true,par=G)=>{const m=new THREE.Mesh(geo,mat);m.position.set(x,y,z);m.rotation.y=ry;m.castShadow=cast;m.receiveShadow=true;par.add(m);return m;};
  const grp=(x,z,ry=0,dy=0)=>{const g=new THREE.Group();g.position.set(x,hgt(x,z)+dy,z);g.rotation.y=ry;G.add(g);return g;};
  const rod=(a,b,r,mat,par=G,seg=6)=>{const A=new THREE.Vector3(...a),B=new THREE.Vector3(...b),d=B.clone().sub(A);const m=new THREE.Mesh(new THREE.CylinderGeometry(r,r,d.length(),seg),mat);m.position.copy(A).add(B).multiplyScalar(.5);m.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),d.normalize());m.castShadow=true;par.add(m);return m;};
  // ---------- terreno: malla cercana detallada + malla lejana ----------
  const colAt=(x,z,y)=>{const c=new THREE.Color('#e4bf86');
    const n=.5+.5*Math.sin(x*.09+z*.07)*Math.sin(x*.05-z*.11);c.lerp(new THREE.Color('#d2a86e'),n*.6);
    if(x>-12&&x<44&&Math.abs(z)<26)c.lerp(new THREE.Color('#cfa878'),.35);                       // suelo duro con grava del campo
    if(x<-11&&x>-42&&Math.abs(z)<24)c.lerp(new THREE.Color('#c9a778'),.35*(1-ss(16,24,Math.abs(z))));  // pisoteado en el campamento
    c.lerp(new THREE.Color('#f0d29e'),ss(2,10,y)*.5);c.lerp(new THREE.Color('#c08a58'),ss(4,14,y)*(.5+.5*Math.sin(x*.05+z*.03))*.25);                                          // crestas de duna más claras
    if(Math.abs(z+73+Math.sin(x*.02)*3)<2.6)c.lerp(new THREE.Color('#c4a47a'),.45);            // la pista
    return c;};
  function terrain(x0,x1,z0,z1,step,mat,drop){const nx=Math.round((x1-x0)/step),nzz=Math.round((z1-z0)/step);const geo=new THREE.PlaneGeometry(x1-x0,z1-z0,nx,nzz);geo.rotateX(-Math.PI/2);geo.translate((x0+x1)/2,0,(z0+z1)/2);
    const p=geo.attributes.position,col=new Float32Array(p.count*3),uv=geo.attributes.uv;for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i);let y=hgt(x,z);if(drop&&drop(x,z))y-=.6;p.setY(i,y);const c=colAt(x,z,y);col.set([c.r,c.g,c.b],i*3);uv.setXY(i,x/3.2,z/3.2);}
    geo.setAttribute('color',new THREE.BufferAttribute(col,3));geo.computeVertexNormals();const m=new THREE.Mesh(geo,mat);m.receiveShadow=true;G.add(m);return m;}
  terrain(-90,120,-70,70,.5,M.sand);
  const NEARB=(x,z)=>x>-89&&x<119&&z>-69&&z<69;
  terrain(-420,420,-420,420,4,M.far,NEARB).name='lejos';terrain(-1200,1200,-1200,1200,24,M.far,(x,z)=>Math.abs(x)<419&&Math.abs(z)<419).name='lejos2';
  // ---------- piedras y matorrales (instanciados) ----------
  const tm=new THREE.Matrix4(),tq=new THREE.Quaternion(),tsv=new THREE.Vector3(),tp=new THREE.Vector3(),te=new THREE.Euler(),tc=new THREE.Color();
  const inst=(geo,mat,n,place,cast=true)=>{const im=new THREE.InstancedMesh(geo,mat,n);im.castShadow=cast;im.receiveShadow=true;let k=0,guard=0;while(k<n&&guard++<n*40){const r=place(k);if(!r)continue;te.set(r.rx||0,r.ry||0,r.rz||0);tq.setFromEuler(te);tsv.set(...r.s);tp.set(r.x,r.y,r.z);tm.compose(tp,tq,tsv);im.setMatrixAt(k,tm);if(r.c){tc.set(r.c);im.setColorAt(k,tc);}k++;}im.count=k;G.add(im);return im;};
  const clearZone=(x,z)=>(x>-11.5&&x<44&&Math.abs(z)<4.5)||(x>-10&&x<-1.5&&z>1.2&&z<5.4);   // calle del tanque y la mina del bailarín sin estorbos
  const rockG=new THREE.DodecahedronGeometry(1,0);
  inst(rockG,M.roca,900,()=>{const x=-70+rnd()*180,z=-60+rnd()*120;if(clearZone(x,z))return null;const s=.04+Math.pow(rnd(),3)*.35;return {x,y:hgt(x,z)-s*.25,z,s:[s*(1+rnd()*.6),s*.6,s],ry:rnd()*6,rx:rnd(),c:rnd()<.5?'#c4a682':'#9c8264'};});
  inst(rockG,M.roca2,40,()=>{const x=-80+rnd()*200,z=-65+rnd()*130;if(Math.abs(z)<26&&x>-45&&x<60)return null;const s=.6+rnd()*1.4;return {x,y:hgt(x,z)-s*.3,z,s:[s*1.4,s*.7,s],ry:rnd()*6,rx:rnd()*.4};});
  // matorral espinoso del desierto (como un erizo seco) y matas de hierba seca
  const tuft=(()=>{const gs=[];for(let i=0;i<14;i++){const g=new THREE.ConeGeometry(.012,.22+rnd()*.2,3);g.translate(0,.13,0);g.rotateZ((rnd()-.5)*1.6);g.rotateY(rnd()*6.28);gs.push(g);}return mergeGeometries(gs.map(g=>g.toNonIndexed()));})();
  const tuftM=STD({color:0xffffff,roughness:1,flatShading:true});
  inst(tuft,tuftM,1400,()=>{const x=-70+rnd()*170,z=-58+rnd()*116;if(clearZone(x,z))return null;if(x>-42&&x<-11&&Math.abs(z)<20&&rnd()<.85)return null;const s=.5+rnd()*1.1;return {x,y:hgt(x,z)-.02,z,s:[s,s*(.7+rnd()*.6),s],ry:rnd()*6,c:['#8a7a48','#a08a54','#6e6a3a','#b4985c','#7a6440'][Math.floor(rnd()*5)]};});
  const grassG=(()=>{const gs=[];for(let i=0;i<9;i++){const g=new THREE.PlaneGeometry(.02,.18+rnd()*.22,1,2);g.translate(0,.13,0);const p=g.attributes.position;for(let k=0;k<p.count;k++){const y=p.getY(k);p.setX(k,p.getX(k)*(1-y*1.8));p.setZ(k,p.getZ(k)+y*y*.4);}g.rotateY(rnd()*6.28);gs.push(g);}return mergeGeometries(gs);})();
  inst(grassG,STD({color:0xffffff,side:THREE.DoubleSide,roughness:1}),2600,()=>{const x=-70+rnd()*170,z=-58+rnd()*116;if(clearZone(x,z))return null;if(x>-42&&x<-11&&Math.abs(z)<20&&rnd()<.9)return null;const s=.7+rnd()*.9;return {x,y:hgt(x,z)-.02,z,s:[s,s,s],ry:rnd()*6,c:['#cdb47a','#b89c62','#d8c48e','#a8925a'][Math.floor(rnd()*4)]};},false);
  // ---------- sacos terreros (instanciados a lo largo de líneas) ----------
  const BAGS=[];const bagLine=(pts,rows,y0=0)=>{for(let s=0;s<pts.length-1;s++){const [ax,az]=pts[s],[bx,bz]=pts[s+1];const L=Math.hypot(bx-ax,bz-az),n=Math.max(1,Math.round(L/.62)),ry=Math.atan2(-(bz-az),bx-ax);
    for(let r=0;r<rows;r++)for(let k=0;k<n;k++){const u=(k+(r%2?.5:0))/n;if(u>1)continue;const x=ax+(bx-ax)*u,z=az+(bz-az)*u;BAGS.push({x,y:hgt(x,z)+y0+.12+r*.22,z,s:[.34,.13,.21],ry:ry+(rnd()-.5)*.15,rz:(rnd()-.5)*.08,c:['#fff4e0','#efe2c8','#fffaf0','#e4d6bc'][Math.floor(rnd()*4)]});}}};
  const arc=(cx,cz,R,a0,a1,n)=>[...Array(n+1)].map((_,i)=>{const a=a0+(a1-a0)*i/n;return [cx+Math.cos(a)*R,cz+Math.sin(a)*R];});
  bagLine(arc(CAMP.pit[0],CAMP.pit[1],2.6,-2.4,2.4,10),4);                           // nido de la ametralladora con red encima
  bagLine([[-13.2,8],[-13.2,12],[-15,15]],3);bagLine([[-13.4,-11],[-14,-15],[-16,-17]],3);
  bagLine(arc(-20,-17,2.2,0,6.0,12),3);                                               // pozo de mortero detrás
  bagLine([...Array(21)].map((_,i)=>{const z=-26+i*2.6;return [48.5+.004*z*z+.25*Math.sin(z*.4),z];}),3);        // línea enemiga (sacos)
  const bagG=(()=>{const g=new THREE.BoxGeometry(2,2,2,6,3,4);const p=g.attributes.position,v=new THREE.Vector3();for(let i=0;i<p.count;i++){v.fromBufferAttribute(p,i);const n=v.clone().normalize().multiplyScalar(1.25);v.lerp(n,.45);v.y*=1-.25*Math.pow(Math.abs(v.x),3);p.setXYZ(i,v.x,v.y,v.z);}g.computeVertexNormals();return g;})();inst(bagG,M.saco,BAGS.length,k=>BAGS[k]);
  // ---------- red de camuflaje sobre el nido ----------
  {const [px,pz]=CAMP.pit,y=hgt(px,pz);const geo=new THREE.PlaneGeometry(7.5,7,24,24);geo.rotateX(-Math.PI/2);const p=geo.attributes.position;
   for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i);const e=Math.max(Math.abs(x)/3.75,Math.abs(z)/3.5);let yy=2.1-.35*(x*x+z*z)/14+.15*Math.sin(x*2.1+z*1.3);yy-=ss(.8,1,e)*1.7;p.setY(i,yy);}geo.computeVertexNormals();
   add(geo,M.red,px,y,pz,.3);[[-2.6,-2.4],[2.6,-2.4],[2.6,2.4],[-2.6,2.4],[0,0]].forEach(([a,b])=>rod([px+a,y,pz+b],[px+a,y+(a||b?1.85:2.15),pz+b],.04,M.madera));
   const mg=grp(px+1.2,pz,0,.9);add(new THREE.CylinderGeometry(.035,.035,1.3,8).rotateZ(Math.PI/2),M.hierro,.65,0,0,0,true,mg);add(new THREE.BoxGeometry(.36,.18,.14),M.hierro,0,0,0,0,true,mg);
   rod([px+1.0,y,pz-.3],[px+1.2,y+.9,pz],.02,M.hierro);rod([px+1.0,y,pz+.3],[px+1.2,y+.9,pz],.02,M.hierro);}
  // ---------- tiendas de campaña ----------
  function tent(x,z,ry,w=3.2,l=4.2,h=2.0,open=true){const g=grp(x,z,ry);const sl=Math.hypot(w/2,h);
    for(const s of[-1,1]){const pl=new THREE.PlaneGeometry(l,sl,6,4);const p=pl.attributes.position;for(let i=0;i<p.count;i++)p.setZ(i,Math.sin(p.getX(i)*1.7+p.getY(i)*2)*.03);pl.computeVertexNormals();const m=add(pl,M.lona,0,h/2,s*w/4,0,true,g);m.rotation.x=-s*Math.atan2(w/2,h);}
    const tri=new THREE.BufferGeometry();tri.setAttribute('position',new THREE.Float32BufferAttribute([0,0,-w/2,0,0,w/2,0,h,0],3));tri.setAttribute('uv',new THREE.Float32BufferAttribute([0,0,1,0,.5,1],2));tri.computeVertexNormals();
    add(tri,M.lona,-l/2,0,0,0,true,g);add(tri,open?M.oscuro:M.lona,l/2-.02,0,0,0,false,g);
    if(open){const fl=new THREE.BufferGeometry();fl.setAttribute('position',new THREE.Float32BufferAttribute([0,0,0,0,0,w*.5,0,h,0],3));fl.setAttribute('uv',new THREE.Float32BufferAttribute([0,0,1,0,.5,1],2));fl.computeVertexNormals();const f=add(fl,M.lona,l/2,0,0,0,true,g);f.rotation.y=-1.0;}
    rod([-l/2-.15,0,0],[-l/2-.15,h+.25,0],.035,M.madera,g);rod([l/2+.15,0,0],[l/2+.15,h+.25,0],.035,M.madera,g);
    for(const s of[-1,1])for(const u of[-.4,0,.4]){const a=[u*l,h*.55,s*w*.36],b=[u*l,0,s*(w/2+.9)];rod(a,b,.008,M.cuerda,g,3);add(new THREE.CylinderGeometry(.02,.02,.2,4),M.madera,b[0],.06,b[2],0,false,g);}
    rod([-l/2-.15,h+.2,0],[-l/2-1.4,0,0],.008,M.cuerda,g,3);rod([l/2+.15,h+.2,0],[l/2+1.4,0,0],.008,M.cuerda,g,3);return g;}
  CAMP.tents.forEach(([x,z,ry],i)=>tent(x,z,ry,3.2,i==2?3.4:4.4,i==2?1.7:2.05));
  // ---------- camión con lona y bidones ----------
  function truck(x,z,ry,mat,burnt){(window.__TRUCKS=window.__TRUCKS||[]).push({x,z,ry,burnt:!!burnt,ene:mat===M.enemigo,mat});return new THREE.Group();   // v6: el modelo es camion85.glb (scene85); lo de abajo era el de cajas («parecen juguetes»)
    const g=grp(x,z,ry);const P=burnt?M.quemado:mat;
    add(new THREE.BoxGeometry(5.8,.25,1.9),M.oscuro,0,.75,0,0,true,g);
    add(new THREE.BoxGeometry(1.6,1.25,2.0),P,1.9,1.55,0,0,true,g);add(new THREE.BoxGeometry(1.2,.85,1.7),P,3.1,1.25,0,0,true,g);
    add(new THREE.BoxGeometry(.05,.5,1.7),burnt?M.oscuro:M.cristal,2.72,1.82,0,0,false,g);add(new THREE.BoxGeometry(.6,.45,.04),burnt?M.oscuro:M.cristal,1.95,1.85,1.01,0,false,g);
    add(new THREE.BoxGeometry(.06,.55,1.5),M.hierro,3.72,1.1,0,0,true,g);
    add(new THREE.BoxGeometry(3.6,.7,2.2),P,-.9,1.25,0,0,true,g);
    if(!burnt){const tilt=new THREE.CylinderGeometry(1.1,1.1,3.6,14,1,true,0,Math.PI);tilt.rotateZ(Math.PI/2);tilt.rotateX(Math.PI/2);tilt.scale(1,.75,1);const t=add(tilt,M.lona,-.9,1.6,0,0,true,g);
      add(new THREE.BoxGeometry(3.6,.9,2.2),M.lona,-.9,2.0,0,0,true,g);}
    else{for(let i=0;i<4;i++)rod([-2.5+i*1.1,1.6,-1.05],[-2.5+i*1.1+.2,2.4,0],.03,M.oxido,g);}
    for(const wx of[2.6,-1.1,-2.2])for(const s of[-1,1]){if(burnt&&wx==-2.2&&s==1)continue;const wh=new THREE.CylinderGeometry(.48,.48,.32,16);wh.rotateX(Math.PI/2);add(wh,M.goma,wx,.48,s*.95,0,true,g);const hb=new THREE.CylinderGeometry(.22,.22,.34,10);hb.rotateX(Math.PI/2);add(hb,burnt?M.oxido:mat,wx,.48,s*.96,0,false,g);}
    for(const s of[-1,1])add(new THREE.BoxGeometry(1.1,.08,.42),P,2.6,1.0,s*1.0,0,true,g);
    if(burnt){g.rotation.z=.08;g.rotation.x=-.06;const w=new THREE.CylinderGeometry(.48,.48,.32,16);add(w,M.goma,-3.4,.16,2.4,.5,true,g);}
    return g;}
  const tr=truck(CAMP.truck[0],CAMP.truck[1],-.25,M.pintura,false);
  const jerry=new THREE.BoxGeometry(.17,.46,.34);for(let i=0;i<9;i++){const x=CAMP.truck[0]+1.2+(i%3)*.2,z=CAMP.truck[1]+2.1+Math.floor(i/3)*.38;add(jerry,M.jerry,x,hgt(x,z)+.23+(i==4?.46:0),z,(rnd()-.5)*.2);}
  truck(23,-15,2.2,M.pintura,true);                                                     // camión quemado en mitad del campo de minas
  // ---------- cocina de campaña: trípode, olla, fuego y humo ----------
  {const [kx,kz]=CAMP.kitchen,ky=hgt(kx,kz);for(let i=0;i<3;i++){const a=i/3*6.283;rod([kx+Math.cos(a)*.75,ky,kz+Math.sin(a)*.75],[kx,ky+1.45,kz],.025,M.madera);}
   const pot=add(new THREE.CylinderGeometry(.3,.26,.4,16),M.olla,kx,ky+.62,kz);rod([kx,ky+1.45,kz],[kx,ky+.82,kz],.006,M.hierro);
   for(let i=0;i<5;i++){const a=i/5*6.283;rod([kx+Math.cos(a)*.35,ky+.05,kz+Math.sin(a)*.35],[kx-Math.cos(a)*.1,ky+.12,kz-Math.sin(a)*.1],.045,M.quemado);}
   for(let i=0;i<8;i++){const a=i/8*6.283;add(new THREE.DodecahedronGeometry(.11,0),M.roca,kx+Math.cos(a)*.48,ky+.05,kz+Math.sin(a)*.48);}
   const fireT=tex(64,64,(g,w,h)=>{const gr=g.createRadialGradient(32,40,2,32,36,30);gr.addColorStop(0,'rgba(255,250,200,1)');gr.addColorStop(.4,'rgba(255,170,50,.9)');gr.addColorStop(1,'rgba(255,80,0,0)');g.fillStyle=gr;g.fillRect(0,0,w,h);},[1,1]);
   const fires=[...Array(4)].map(()=>{const s=new THREE.Sprite(new THREE.SpriteMaterial({map:fireT,blending:THREE.AdditiveBlending,depthWrite:false,transparent:true}));G.add(s);return s;});
   const smT=tex(128,128,(g,w,h)=>{for(let i=0;i<12;i++){const x=34+rnd()*60,y=34+rnd()*60,rr=16+rnd()*24;const gr=g.createRadialGradient(x,y,1,x,y,rr);gr.addColorStop(0,'rgba(230,226,218,.5)');gr.addColorStop(1,'rgba(230,226,218,0)');g.fillStyle=gr;g.fillRect(0,0,w,h);}},[1,1]);
   const smokes=[...Array(14)].map(()=>{const s=new THREE.Sprite(new THREE.SpriteMaterial({map:smT,depthWrite:false,transparent:true}));G.add(s);return s;});
   UPD.push(t=>{fires.forEach((s,i)=>{const f=.5+.5*Math.sin(t*13+i*2.1);s.position.set(kx+(i-1.5)*.08,ky+.25+f*.06,kz);s.scale.set(.45+f*.15,.55+f*.25,1);});
     smokes.forEach((s,i)=>{const u=((t*.18+i/14)%1);s.position.set(kx+u*1.6+Math.sin(t*.7+i)*.2,ky+.9+u*5,kz+u*.6);const k=.4+u*2.4;s.scale.set(k,k,1);s.material.opacity=.55*(1-u)*ss(0,.08,u);s.material.rotation=i+u;});});
   // mesa de cajas con sacos de harina y latas
   const tb=grp(kx+1.7,kz-.4,.4);add(new THREE.BoxGeometry(1.4,.05,.7),M.madera,0,.78,0,0,true,tb);for(const a of[-.6,.6])for(const b of[-.28,.28])add(new THREE.BoxGeometry(.06,.78,.06),M.madera,a,.39,b,0,true,tb);
   for(let i=0;i<5;i++)add(new THREE.CylinderGeometry(.05,.05,.11,10),M.bidon,-.4+i*.17,.86,(i%2)*.1,0,true,tb);
   for(let i=0;i<3;i++){const s=new THREE.SphereGeometry(.28,10,7);s.scale(1,.75,.7);add(s,M.blanco,kx-1.2+i*.5,ky+.2,kz+1.2+(i%2)*.2,i);}}
  // ---------- cajas de minas (una abierta, con las minas dentro) ----------
  {const [cx,cz]=CAMP.crates;const cm=new THREE.MeshStandardMaterial({map:crateT('MINAS','PELIGRO · NO PISAR'),roughness:.9});const cm2=STD({map:woodT});const box=new THREE.BoxGeometry(.9,.42,.62);
   const mats=[cm2,cm2,cm2,cm2,cm,cm];[[0,0,0],[0,.43,0],[.95,0,.1],[.1,0,.68],[1,.43,.12]].forEach(([a,b,c],i)=>{const m=add(box,mats,cx+a,hgt(cx,cz)+.21+b,cz+c,(rnd()-.5)*.25);});
   const og=grp(cx-1.0,cz+.5,.5);add(new THREE.BoxGeometry(.9,.04,.62),cm2,0,.02,0,0,true,og);for(const [w,d,x,z] of[[.9,.04,0,.29],[.9,.04,0,-.29],[.04,.62,.43,0],[.04,.62,-.43,0]])add(new THREE.BoxGeometry(w,.36,d),cm2,x,.2,z,0,true,og);
   const lid=add(box.clone().scale(1,.12,1),cm,.2,.05,.75,.3,true,og);
   const mg=new THREE.CylinderGeometry(.15,.16,.09,18);for(const [x,z] of[[-.2,-.13],[.2,-.13],[-.2,.15],[.2,.15]])add(mg,M.mina,x,.3,z,0,true,og);}
  // ---------- radio: mástil con vientos y mesa ----------
  {const [rx,rz]=CAMP.radio,ry=hgt(rx,rz);rod([rx,ry,rz],[rx,ry+7,rz],.03,M.hierro);for(let i=0;i<3;i++){const a=i/3*6.283+.4;rod([rx,ry+6.5,rz],[rx+Math.cos(a)*3.2,ry,rz+Math.sin(a)*3.2],.005,M.cuerda,G,3);}
   const tb=grp(rx+1,rz+.6,-.3);add(new THREE.BoxGeometry(1.2,.05,.6),M.madera,0,.75,0,0,true,tb);for(const a of[-.55,.55])for(const b of[-.25,.25])add(new THREE.BoxGeometry(.05,.75,.05),M.madera,a,.37,b,0,true,tb);
   add(new THREE.BoxGeometry(.5,.32,.34),M.pintura,-.2,.94,0,0,true,tb);add(new THREE.BoxGeometry(.3,.2,.3),M.pintura,.3,.88,0,0,true,tb);}
  // ---------- tendedero ----------
  {const a=[-30.5,-8.6],b=[-26.4,-7.0];const ya=hgt(...a),yb=hgt(...b);rod([a[0],ya,a[1]],[a[0],ya+1.9,a[1]],.035,M.madera);rod([b[0],yb,b[1]],[b[0],yb+1.9,b[1]],.035,M.madera);
   const N=7;const ropePts=[...Array(N+1)].map((_,i)=>{const u=i/N;return [a[0]+(b[0]-a[0])*u,ya+1.85+(yb-ya)*u-.22*Math.sin(u*Math.PI),a[1]+(b[1]-a[1])*u];});for(let i=0;i<N;i++)rod(ropePts[i],ropePts[i+1],.006,M.cuerda,G,3);
   const ang=Math.atan2(-(b[1]-a[1]),b[0]-a[0]);const cloth=[[.15,.55,.6,'#c8b48a'],[.32,.32,.5,'#f0ece0'],[.48,.5,.55,'#b8a070'],[.62,.14,.36,'#a8946a'],[.7,.14,.36,'#a8946a'],[.84,.45,.42,'#e8e2d0']];
   cloth.forEach(([u,w,h,c])=>{const i=Math.min(N-1,Math.floor(u*N)),f=u*N-i,P=ropePts[i].map((v,k)=>v+(ropePts[i+1][k]-v)*f);const pl=new THREE.PlaneGeometry(w,h,4,4);pl.translate(0,-h/2,0);const p=pl.attributes.position;for(let k=0;k<p.count;k++)p.setZ(k,Math.sin(p.getX(k)*6+p.getY(k)*4)*.03);pl.computeVertexNormals();
     const m=add(pl,STD({color:c,map:canvasT,side:THREE.DoubleSide,roughness:1}),P[0],P[1],P[2],ang,true);m.userData.u=u;UPD.push(t=>{m.rotation.x=.12*Math.sin(t*2.2+u*9)+.08;});});}
  // ---------- más vida en el campamento: cisterna de agua, toldo con mesa, cajas de munición, ruedas, pasarela ----------
  {const g=grp(-17.8,-10.2,.9);const tk=new THREE.CylinderGeometry(.6,.6,2.2,16);tk.rotateZ(Math.PI/2);add(tk,M.pintura,0,1.05,0,0,true,g);
   for(const s of[-1,1]){const w=new THREE.CylinderGeometry(.42,.42,.25,14);w.rotateX(Math.PI/2);add(w,M.goma,0,.42,s*.72,0,true,g);}
   add(new THREE.BoxGeometry(1.4,.06,.08),M.hierro,1.6,.55,0,0,true,g);const am=STD({map:arrowT('AGUA','#c8aa74')});add(new THREE.PlaneGeometry(.9,.18),am,0,1.05,.61,0,false,g);
   add(new THREE.CylinderGeometry(.04,.04,.3,8),M.hierro,-.3,.55,.55,0,false,g);}
  {const g=grp(-26.5,-0.6,-.2);const aw=new THREE.PlaneGeometry(3.6,2.6,6,4);const p=aw.attributes.position;for(let i=0;i<p.count;i++)p.setZ(i,-.08*Math.sin(p.getX(i)*1.2)*Math.cos(p.getY(i)));aw.rotateX(-Math.PI/2+.12);aw.computeVertexNormals();add(aw,M.lona,0,2.15,0,0,true,g);
   for(const a of[-1.7,1.7])for(const b of[-1.2,1.2])rod([a,0,b],[a,2.15+(b<0?.15:-.15),b],.035,M.madera,g);
   add(new THREE.BoxGeometry(1.6,.05,.8),M.madera,0,.76,0,0,true,g);for(const a of[-.7,.7])for(const b of[-.33,.33])add(new THREE.BoxGeometry(.05,.76,.05),M.madera,a,.38,b,0,true,g);
   for(const [a,b] of[[-.5,.7],[.5,.7],[0,-.75]]){add(new THREE.BoxGeometry(.4,.04,.4),M.lona,a,.45,b,0,true,g);for(const q of[-.17,.17])rod([a+q,0,b-.17],[a-q,.45,b+.17],.012,M.madera,g,4);}
   add(new THREE.CylinderGeometry(.05,.05,.12,10),M.blanco,-.3,.84,.1,0,false,g);add(new THREE.CylinderGeometry(.06,.05,.1,10),M.olla,.35,.83,-.1,0,false,g);add(new THREE.BoxGeometry(.3,.02,.22),M.blanco,.1,.79,.15,.3,false,g);}
  {const am=new THREE.BoxGeometry(.44,.24,.24);for(let i=0;i<10;i++){const x=-16.2+(i%4)*.46,z=-3.3+Math.floor(i/4)*.26;add(am,M.pintura,x,hgt(x,z)+.12+(i>7?.24:0),z,(rnd()-.5)*.1);}
   const ty=new THREE.TorusGeometry(.4,.14,8,16);ty.rotateX(Math.PI/2);for(let i=0;i<3;i++){const x=CAMP.truck[0]-3.6,z=CAMP.truck[1]+2.2;add(ty,M.goma,x,hgt(x,z)+.14+i*.27,z,i);}
   const db=new THREE.BoxGeometry(.6,.04,1.0);for(let i=0;i<12;i++){const x=-29.5+i*1.0,z=-4.4+Math.sin(i*.5)*.4;add(db,M.madera,x,hgt(x,z)+.02,z,Math.PI/2+.05*(rnd()-.5),false);}
   const sp=new THREE.BoxGeometry(.12,1.0,.12);for(let i=0;i<6;i++){const x=-14.0,z=4.5+i*.25;rod([x,hgt(x,z),z],[x+.3,hgt(x,z)+1.0,z+.05],.02+(i%2)*.0,M.madera);}}
  // ---------- bidones y poste indicador ----------
  [[-21.5,-12.5,0],[-21.0,-12.0,1],[-20.6,-12.7,0],[-33,-6.5,1],[-17.2,-0.4,0]].forEach(([x,z,r],i)=>{add(new THREE.CylinderGeometry(.29,.29,.88,16),r?M.bidonR:M.bidon,x,hgt(x,z)+.44,z,i);});
  add(new THREE.CylinderGeometry(.29,.29,.88,16).rotateZ(Math.PI/2),M.bidon,-20.4,hgt(-20.4,-11.4)+.29,-11.4,.6);
  {const [sx,sz]=CAMP.sign,sy=hgt(sx,sz);rod([sx,sy,sz],[sx,sy+2.5,sz],.05,M.madera);
   [['EL CAIRO 240 km','#d8c49a',2.15,-2.6],['COCINA','#c8b48a',1.75,1.2],['¡MINAS!','#c84a2a',1.35,0]].forEach(([t,c,h,a],i)=>{const m=new THREE.MeshStandardMaterial({map:arrowT(t,c),roughness:.9});const pl=add(new THREE.BoxGeometry(1.3,.24,.03),[M.madera,M.madera,M.madera,M.madera,m,m],sx,sy+h,sz,a+Math.PI/2);pl.translateX(.62);});}
  // ---------- palmeras (detrás del campamento y oasis lejano) ----------
  function palm(x,z,H,lean,ry){const g=grp(x,z,ry);const N=10;let prev=[0,0,0];for(let i=1;i<=N;i++){const u=i/N;const p=[lean*u*u*H*.35,u*H,0];const m=rod(prev,p,.17-.06*u,M.tronco,g,8);prev=p;}
    const top=prev;for(let k=0;k<13;k++){const a=k/13*6.283+rnd()*.3,L=2.2+rnd()*.9,droop=.5+rnd()*.5;const geo=new THREE.PlaneGeometry(L,.55,8,1);geo.translate(L/2,0,0);const p=geo.attributes.position;
      for(let i=0;i<p.count;i++){const xx=p.getX(i);p.setY(i,p.getY(i)*.3+0);p.setZ(i,p.getY(i)/.3);p.setY(i,-droop*xx*xx/L+.35*xx/L);}geo.computeVertexNormals();const m=new THREE.Mesh(geo,M.hoja);m.position.set(...top);m.rotation.y=a;m.castShadow=true;g.add(m);}
    for(let k=0;k<6;k++)add(new THREE.SphereGeometry(.07,6,4),STD({color:0x6a3a1a}),top[0]+Math.cos(k)*.18,top[1]-.25,Math.sin(k)*.18,0,true,g);return g;}
  palm(-38,-15,7.5,.6,.3);palm(-40.5,-9,6.2,-.5,1.4);palm(-37,9,6.8,.4,2.2);palm(-23,-25,7,.5,1);
  for(let i=0;i<9;i++)palm(-95-rnd()*30,45+rnd()*25,6+rnd()*3,(rnd()-.5)*1.2,rnd()*6);   // oasis lejano
  // ---------- alambre de un hilo con triángulos rojos y carteles ----------
  {const posts=[];const line=(x0,z0,x1,z1,step)=>{const L=Math.hypot(x1-x0,z1-z0),n=Math.round(L/step);for(let i=0;i<=n;i++){const u=i/n;posts.push([x0+(x1-x0)*u,z0+(z1-z0)*u,i==n]);}};
   line(-10,-24,-10,24,3);line(-10,-24,42,-24,3.4);line(-10,24,42,24,3.4);
   const pg=mergeGeometries([new THREE.CylinderGeometry(.018,.018,1.1,5).translate(0,.55,0),new THREE.TorusGeometry(.05,.012,4,8,4.5).translate(0,1.12,0)]);
   inst(pg,M.hierro,posts.length,k=>{const [x,z]=posts[k];return {x,y:hgt(x,z)-.05,z,s:[1,1,1],ry:k,rz:(hash(k)-.5)*.12};});
   for(let k=0;k<posts.length-1;k++){const [ax,az,e]=posts[k],[bx,bz]=posts[k+1];if(e)continue;for(const h of[.85,.35])rod([ax,hgt(ax,az)+h,az],[bx,hgt(bx,bz)+h-.04,bz],.004,M.hierro,G,3);
     if(k%2==0){const mx=(ax+bx)/2,mz=(az+bz)/2;const tg=new THREE.PlaneGeometry(.34,.34);const m=add(tg,M.tri,mx,hgt(mx,mz)+.72,mz,Math.atan2(bx-ax,bz-az)+Math.PI/2,true);m.material.side=THREE.DoubleSide;m.rotation.z=(hash(k*3)-.5)*.3;}}
   for(const [x,z] of[[-10.25,7.5],[-10.25,-8.5]]){const y=hgt(x,z);rod([x,y,z-.35],[x,y+1.55,z-.35],.045,M.madera);rod([x,y,z+.35],[x,y+1.55,z+.35],.045,M.madera);
     add(new THREE.BoxGeometry(.03,.62,.84),[M.madera,M.cartel,M.madera,M.madera,M.madera,M.madera],x-.05,y+1.2,z,0,true).rotation.z=(z>0?.04:-.05);}
   // calle segura de nuestras patrullas: cinta blanca en estacas bajas
   for(const zz of[-17.2,-15.8]){for(let i=0;i<10;i++){const x=-10+i*2.2;const y=hgt(x,zz);add(new THREE.CylinderGeometry(.015,.015,.45,4),M.madera,x,y+.22,zz);if(i<9)rod([x,y+.4,zz],[x+2.2,hgt(x+2.2,zz)+.4,zz],.012,M.cinta,G,3);}}}
  // ---------- huellas del bailarín en la arena (de la alambrada a las minas, y vueltas alrededor) ----------
  {const P=[];const path=[[-10.6,3.5],[-8.8,3.5],[-7.4,3.4],[-5.9,2.7],[-4.6,3.8],[-3.0,2.8],[-2.0,3.7],[-3.6,4.1],[-5.2,3.2],[-6.8,4.0],[-8.4,4.1],[-10.5,4.3]];
   for(let s=0;s<path.length-1;s++){const [ax,az]=path[s],[bx,bz]=path[s+1];const L=Math.hypot(bx-ax,bz-az),n=Math.max(1,Math.round(L/.42));const a=Math.atan2(bx-ax,bz-az);
     for(let k=0;k<n;k++){const u=k/n,x=ax+(bx-ax)*u,z=az+(bz-az)*u,side=(P.length%2?1:-1)*.11;P.push({x:x+Math.cos(a)*side,z:z-Math.sin(a)*side,a});}}
   const fg=new THREE.PlaneGeometry(.13,.28);fg.rotateX(-Math.PI/2);inst(fg,M.huella,P.length,k=>{const p=P[k];return {x:p.x,y:hgt(p.x,p.z)+.012,z:p.z,s:[1,1,1],ry:p.a+Math.PI};},false);}
  // ---------- calavera de camello y bidón medio enterrado en el campo ----------
  {const g=grp(9,-9,.8,.05);const sk=new THREE.SphereGeometry(.2,10,8);sk.scale(1.9,.8,.9);add(sk,M.hueso,0,0,0,0,true,g);const sn=new THREE.SphereGeometry(.1,8,6);sn.scale(2,.7,.9);add(sn,M.hueso,.45,-.03,0,0,true,g);
   for(const s of[-1,1])add(new THREE.SphereGeometry(.06,8,6),M.oscuro,.12,.05,s*.14,0,false,g);for(let i=0;i<5;i++){const r=new THREE.TorusGeometry(.32,.025,5,10,2.4);add(r,M.hueso,-.6-i*.22,-.08,0,Math.PI/2,true,g).rotation.z=-.4;}}
  add(new THREE.CylinderGeometry(.29,.29,.88,14).rotateZ(1.1),M.oxido,16,hgt(16,9)+.12,9,.4);
  // ---------- línea enemiga: concertina, tiendas, tanques semienterrados, camión, mástil ----------
  for(let k=0;k<70;k++){const z=-27+k*.78,x=44.2+Math.sin(k*.7)*.25;const t=new THREE.TorusGeometry(.45,.012,4,14);add(t,M.hierro,x,hgt(x,z)+.42,z,Math.PI/2,false);}
  // tanque enemigo de fondo (semienterrado tras la cresta): casco con frontal inclinado, orugas con ruedas, torreta, cañón con freno de boca, bidones
  const ext=(pts,depth,bev=.03)=>{const sh=new THREE.Shape(pts.map(([x,y])=>new THREE.Vector2(x,y)));const g=new THREE.ExtrudeGeometry(sh,{depth,bevelEnabled:true,bevelThickness:bev,bevelSize:bev,bevelSegments:1,steps:1});g.translate(0,0,-depth/2);return g;};
  function tankE(x,z,ry,sink=.45){const g=grp(x,z,ry,-sink);const P=M.enemigo;
    add(ext([[-2.7,.45],[2.3,.45],[2.9,.95],[2.5,1.45],[-2.6,1.45],[-2.9,1.0]],2.1),P,0,0,0,0,true,g);
    for(const sd of[-1,1]){add(ext([[-2.75,.15],[2.55,.15],[3.0,.7],[2.7,1.05],[-2.95,1.05],[-3.1,.6]],.5,.04),M.goma,0,0,sd*1.3,0,true,g);
      for(let i=0;i<6;i++){const w=new THREE.CylinderGeometry(.3,.3,.08,14);w.rotateX(Math.PI/2);add(w,M.hierro,-2.2+i*.86,.48,sd*1.57,0,false,g);}
      add(new THREE.BoxGeometry(5.6,.06,.62),P,-.1,1.08,sd*1.3,0,true,g);}
    const T=new THREE.Group();T.position.set(-.3,1.45,0);g.add(T);
    add(ext([[-1.3,0],[1.2,0],[1.0,.72],[-1.15,.72]],1.8,.05),P,0,0,0,0,true,T);
    add(new THREE.CylinderGeometry(.3,.32,.32,14),P,-.55,.86,.45,0,true,T);add(new THREE.CylinderGeometry(.31,.31,.04,14),P,-.55,1.05,.45,0,true,T);
    const gun=new THREE.CylinderGeometry(.06,.075,2.9,10);gun.rotateZ(Math.PI/2);add(gun,P,2.6,.38,0,0,true,T);
    const mz=new THREE.CylinderGeometry(.11,.11,.28,10);mz.rotateZ(Math.PI/2);add(mz,M.hierro,4.05,.38,0,0,true,T);
    add(new THREE.BoxGeometry(.5,.42,.5),P,1.35,.38,0,0,true,T);
    for(let i=0;i<4;i++)add(jerry,M.jerry,-2.3,1.68,-.75+i*.4,0,true,g);add(new THREE.BoxGeometry(.9,.25,1.6),M.lona,-1.9,1.6,0,0,true,g);
    for(let i=0;i<5;i++)add(new THREE.BoxGeometry(.18,.05,.5),M.goma,2.55,1.2-i*.0,-.9+i*.45,0,true,g).rotation.z=-.75;
    return g;}
  // tanques del fondo: ahora son copias del modelo nuevo (scene85, tanque85.glb)
  tent(63,-1,1.4,3,4,1.8,false);tent(66,7,1.7,3,4,1.8,false);truck(64,-15,1.6,M.enemigo,false);
  {const y=hgt(61,3);rod([61,y,3],[61,y+6,3],.03,M.hierro);}
  // ---------- lejos: postes de telégrafo junto a la pista y cantil rocoso ----------
  for(let i=0;i<26;i++){const x=-200+i*16,z=-78+Math.sin(x*.02)*3;const y=hgt(x,z);rod([x,y,z],[x,y+6,z],.09,M.madera);add(new THREE.BoxGeometry(.08,.08,1.2),M.madera,x,y+5.6,z);
    if(i<25){const x2=x+16,z2=-78+Math.sin(x2*.02)*3,y2=hgt(x2,z2);for(const s of[-.5,.5])rod([x,y+5.65,z+s],[x2,y2+5.65,z2+s],.012,M.oscuro,G,3);}}
  {const mesaM=STD({color:0xc89a68,roughness:1});for(let i=0;i<7;i++){const a=-.75+i*.2+rnd()*.06,R=420+rnd()*60;const x=Math.cos(a)*R,z=Math.sin(a)*R;const r0=30+rnd()*30,h=18+rnd()*16;
   const geo=new THREE.CylinderGeometry(r0*.8,r0*1.25,h,40,8);const p=geo.attributes.position,v=new THREE.Vector3();for(let k=0;k<p.count;k++){v.fromBufferAttribute(p,k);const an=Math.atan2(v.z,v.x),yy=v.y/h+.5;const n=1+.12*Math.sin(an*5+i)+.07*Math.sin(an*13+yy*7)+.05*Math.sin(yy*25);
     const sh=yy>.92?1:(yy<.3?1+(.3-yy)*.8:1);v.x*=n*sh;v.z*=n*sh;if(Math.abs(v.y-h/2)<.01)v.y+=Math.sin(an*3)*.6;p.setXYZ(k,v.x,v.y,v.z);}geo.computeVertexNormals();add(geo,mesaM,x,hgt(x,z)+h/2-3,z,rnd()*6,false);}}
  // =================== MÁS DETALLE (13-12-2026, el usuario: «más detalles en los escenarios») ===================
  const ell=(r,sx,sy,sz)=>{const g=new THREE.SphereGeometry(r,14,10);g.scale(sx,sy,sz);return g;};
  // tela que ondea (banderín, manga de viento, toldos): plano con las x>0 moviéndose con t
  function flag(par,x,y,z,w,h,mat,ry=0,amp=.12){const geo=new THREE.PlaneGeometry(w,h,10,4);geo.translate(w/2,0,0);const P0=geo.attributes.position.array.slice();
    const m=add(geo,mat,x,y,z,ry,true,par);m.material.side=THREE.DoubleSide;UPD.push(t=>{const p=geo.attributes.position;for(let i=0;i<p.count;i++){const u=P0[i*3]/w;p.setZ(i,amp*u*Math.sin(t*5.2-u*6+P0[i*3+1]*2)+amp*.4*u*Math.sin(t*3.1-u*3));}p.needsUpdate=true;geo.computeVertexNormals();});return m;}
  const flag2=(par,x,y,z,w,h,t0,ry,amp)=>{const t1=t0.clone();t1.wrapS=THREE.RepeatWrapping;t1.repeat.x=-1;t1.offset.x=1;t1.needsUpdate=true;flag(par,x,y,z,w,h,STD({map:t0,roughness:.95}),ry,amp).material.side=THREE.FrontSide;flag(par,x,y,z,w,h,STD({map:t1,roughness:.95}),ry,amp).material.side=THREE.BackSide;};   // se lee bien por los dos lados
  // v16: bandera del canal (logo Archivo Raro), como en el 86/87/88
  function logoCanvas(g,w,h){const Y='#ecc65a',Y2='#d1a843',INK='#14151a',PAPER='#ece6d6';
 // tela negra con trama
 g.fillStyle='#17181d';g.fillRect(0,0,w,h);for(let y=0;y<h;y+=3){g.fillStyle=`rgba(255,255,255,${.025+.02*Math.random()})`;g.fillRect(0,y,w,1);}for(let x=0;x<w;x+=3){g.fillStyle=`rgba(0,0,0,${.06*Math.random()})`;g.fillRect(x,0,1,h);}
 g.save();g.translate(w*.5,h*.36);const k=h/1080*1.25;g.scale(k,k);
 g.fillStyle=Y;g.fill(new Path2D('M-250,-150 L-90,-150 L-50,-110 L250,-110 L250,170 L-250,170Z'));g.fillStyle=Y2;g.fill(new Path2D('M-250,-80 L250,-80 L250,170 L-250,170Z'));
 g.fillStyle=INK;g.fill(new Path2D('M-150,40 Q0,-70 150,40 Q0,150 -150,40Z'));g.fillStyle=Y;g.beginPath();g.arc(0,40,46,0,7);g.fill();g.fillStyle=INK;g.beginPath();g.arc(0,40,20,0,7);g.fill();g.fillStyle=Y;g.beginPath();g.arc(12,28,7,0,7);g.fill();g.restore();
 g.textAlign='center';const T=(txt,y,sz,col,ls)=>{g.font=`900 ${sz}px Inter, Arial Black, sans-serif`;if(g.letterSpacing!==undefined)g.letterSpacing=ls;g.fillStyle=col;g.fillText(txt,w/2,y);};
 T('ARCHIVO',h*.79,h*.17,PAPER,'-2px');T('RARO',h*.95,h*.16,Y,`${h*.03}px`);
 // dobladillo cosido y bordes algo gastados
 g.strokeStyle='rgba(255,255,255,.18)';g.setLineDash([6,6]);g.lineWidth=2;g.strokeRect(14,14,w-28,h-28);g.setLineDash([]);
 g.fillStyle='#0d0d10';g.fillRect(0,0,26,h);for(let i=0;i<6;i++){g.fillStyle='#2b2c31';g.fillRect(4,h*(i+.5)/6-8,16,16);}}
  const logoT=tex(900,600,logoCanvas,[1,1]);
  const penT=tex(256,128,(g,w,h)=>{g.fillStyle='#b8302a';g.beginPath();g.moveTo(0,0);g.lineTo(w,h/2);g.lineTo(0,h);g.fill();g.fillStyle='#e8dcc0';g.fillRect(0,h*.4,w*.55,h*.2);},[1,1]);
  const penE=tex(256,128,(g,w,h)=>{for(let i=0;i<4;i++)for(let j=0;j<2;j++){g.fillStyle=(i+j)%2?'#e8d040':'#2a2a26';g.fillRect(i*w/4,j*h/2,w/4,h/2);}},[1,1]);
  const sockT=tex(256,64,(g,w,h)=>{for(let i=0;i<5;i++){g.fillStyle=i%2?'#f0ece0':'#e0602a';g.fillRect(i*w/5,0,w/5,h);}},[1,1]);
  const munT=crateT('MUNICIÓN','.303 · 1000 CART.');const comT=crateT('VÍVERES','GALLETA · CORNED BEEF');
  // --- moto con sidecar (nuestra) y moto enemiga
  function moto(x,z,ry,mat,side=true){const g=grp(x,z,ry);const w=new THREE.TorusGeometry(.3,.09,8,18);
    for(const xx of[-.7,.7])add(w,M.goma,xx,.39,0,0,true,g);add(new THREE.BoxGeometry(1.1,.32,.24),mat,0,.66,0,0,true,g);add(new THREE.BoxGeometry(.5,.28,.3),mat,.15,.92,0,0,true,g);
    add(ell(.2,1.3,.5,.9),M.goma,-.3,1.0,0,0,true,g);rod([.62,.7,0],[.55,1.25,0],.03,M.hierro,g);rod([.5,1.25,-.32],[.5,1.25,.32],.02,M.hierro,g);add(new THREE.CylinderGeometry(.09,.09,.08,12).rotateZ(Math.PI/2),M.cristal,.72,1.05,0,0,false,g);
    rod([-.4,.45,.1],[.5,.45,.14],.04,M.hierro,g);
    if(side){add(ell(.38,1.6,.7,.9),mat,-.05,.66,.8,0,true,g);add(w,M.goma,-.05,.39,1.05,0,true,g);rod([-.6,.5,.1],[-.2,.5,.7],.03,M.hierro,g);rod([.4,.5,.1],[.2,.5,.7],.03,M.hierro,g);
      add(new THREE.BoxGeometry(.5,.04,.4),M.lona,-.1,.95,.8,0,true,g);}
    return g;}
  moto(-16.6,-7.6,-.6,M.pintura,true);moto(54.2,7.2,2.6,M.enemigo,true);moto(64.5,-6,1.2,M.enemigo,false);
  // --- banderín del campamento y manga de viento (se mueven con el viento)
  for(const [x,z,ry] of [[-9.2,-1.9,.8],[2.6,-3.4,1.35]]){const y=hgt(x,z);rod([x,y,z],[x,y+4.6,z],.05,M.madera);add(new THREE.SphereGeometry(.08,8,6),M.hierro,x,y+4.65,z);flag2(G,x,y+3.75,z,1.95,1.3,logoT,ry,.16);}
  {const x=-15.6,z=-12.4,y=hgt(x,z);rod([x,y,z],[x,y+5.2,z],.04,M.madera);add(new THREE.SphereGeometry(.07,8,6),M.blanco,x,y+5.25,z);flag(G,x,y+4.85,z,1.3,.6,STD({map:penT,roughness:.9}),.4,.16);
   for(const a of[0,2.1,4.2])rod([x,y+4.6,z],[x+Math.cos(a)*1.6,y,z+Math.sin(a)*1.6],.005,M.cuerda,G,3);}
  {const x=-12.4,z=-14.2,y=hgt(x,z);rod([x,y,z],[x,y+3.6,z],.035,M.hierro);const sg=new THREE.CylinderGeometry(.22,.1,1.3,14,6,true);sg.rotateZ(Math.PI/2);sg.translate(.66,0,0);
   const sm=add(sg,STD({map:sockT,side:THREE.DoubleSide,roughness:.9}),x,y+3.5,z,.4,true);UPD.push(t=>{sm.rotation.z=-.25+.08*Math.sin(t*2.3);sm.rotation.y=.4+.12*Math.sin(t*1.4);});}
  {const x=61,z=3,y=hgt(x,z);flag(G,x,y+5.6,z,1.1,.6,STD({map:penE,roughness:.9}),.4,.14);}
  // --- piedras pintadas de blanco bordeando los caminos del campamento (costumbre del ejército)
  {const P=[];const line=(x0,z0,x1,z1,n)=>{for(let i=0;i<n;i++){const u=i/(n-1);P.push([x0+(x1-x0)*u+(hash(P.length)-.5)*.06,z0+(z1-z0)*u]);}};
   line(-12.5,-4.3,-28.5,-5.2,34);line(-12.5,-2.6,-28.5,-3.0,34);line(-19.5,-5.4,-19.8,-12.5,14);line(-21.2,-5.4,-21.4,-12.5,14);
   inst(new THREE.DodecahedronGeometry(.11,0),M.blanco,P.length,k=>{const [x,z]=P[k];return {x,y:hgt(x,z)+.03,z,s:[1.2,.6,1],ry:k};});}
  // --- pirámide de bidones junto a la cocina, cajas de munición y víveres apiladas
  {const jb=new THREE.BoxGeometry(.17,.46,.34);let k=0;for(let r=0;r<3;r++)for(let i=0;i<4-r;i++){const x=-21.6+i*.36+r*.18,z=-3.6;add(jb,M.jerry,x,hgt(x,z)+.23+r*.46,z,Math.PI/2+(hash(k++)-.5)*.1);}}
  {const box=new THREE.BoxGeometry(.9,.42,.62);const cm=[M.madera,M.madera,M.madera,M.madera,STD({map:munT,roughness:.9}),STD({map:munT,roughness:.9})],vm=[M.madera,M.madera,M.madera,M.madera,STD({map:comT,roughness:.9}),STD({map:comT,roughness:.9})];
   [[-15.8,-9.4,0,cm],[-15.8,-9.4,1,cm],[-14.85,-9.3,0,cm],[-15.3,-9.35,2,cm],[-23.2,-1.8,0,vm],[-23.2,-1.8,1,vm],[-22.3,-1.6,0,vm]].forEach(([x,z,l,m],i)=>add(box,m,x,hgt(x,z)+.21+l*.42,z,(hash(i+50)-.5)*.3));}
  // --- palangana con espejo y toalla, y caseta de letrina lejos
  {const g=grp(-24.4,-3.0,.9);for(const [a,b] of[[-.25,-.2],[.25,-.2],[0,.25]])rod([a,0,b],[a*.6,.85,b*.6],.02,M.madera,g);add(new THREE.CylinderGeometry(.28,.18,.14,16),M.olla,0,.9,0,0,true,g);
   add(new THREE.CylinderGeometry(.26,.26,.02,16),STD({color:0x9ab0b8,roughness:.1,metalness:.3}),0,.95,0,0,false,g);rod([0,.85,-.2],[0,1.6,-.2],.02,M.madera,g);add(new THREE.BoxGeometry(.3,.4,.02),STD({color:0xd8e4e8,roughness:.05,metalness:.8}),0,1.45,-.19,0,false,g);
   add(new THREE.PlaneGeometry(.3,.5),M.blanco,.25,.65,.1,1.2,false,g).material.side=THREE.DoubleSide;}
  {const g=grp(-36.5,-1.5,.3);add(new THREE.BoxGeometry(1.1,2.1,1.1),M.madera,0,1.05,0,0,true,g);add(new THREE.BoxGeometry(1.3,.06,1.3),M.lonaOsc,0,2.14,0,0,true,g);add(new THREE.BoxGeometry(.06,.18,.18),M.oscuro,.56,1.8,0,0,false,g);}
  // --- cañón antitanque en su pozo de sacos con red, junto a la calle de patrulla
  {const g=grp(-15.6,-16.6,1.1);add(new THREE.BoxGeometry(1.3,.9,.06),M.pintura,.4,.75,0,0,true,g).rotation.y=Math.PI/2;
   const br=new THREE.CylinderGeometry(.05,.06,2.4,12);br.rotateZ(Math.PI/2);add(br,M.pintura,1.6,.85,0,0,true,g);add(new THREE.CylinderGeometry(.09,.09,.3,12).rotateZ(Math.PI/2),M.pintura,.3,.85,0,0,true,g);
   for(const s of[-1,1]){add(new THREE.TorusGeometry(.38,.1,8,18),M.goma,.1,.4,s*.6,0,true,g);rod([.1,.4,s*.6],[-1.6,.05,s*.9],.05,M.pintura,g);}
   for(let i=0;i<14;i++){const a=-1.2+i*.18*1.0,R=1.9;add(ell(.3,1.3,.55,.9),M.saco,Math.cos(a)*R,.16+(i%2)*.0,Math.sin(a)*R*1.1,-a,true,g);add(ell(.3,1.3,.55,.9),M.saco,Math.cos(a+.09)*R,.42,Math.sin(a+.09)*R*1.1,-a,true,g);}
   const nt=new THREE.PlaneGeometry(4.2,3.4,8,8);const p=nt.attributes.position;for(let i=0;i<p.count;i++)p.setZ(i,.5-.12*(p.getX(i)**2+p.getY(i)**2)*.3);nt.rotateX(-Math.PI/2);nt.computeVertexNormals();add(nt,M.red,.2,1.35,0,0,true,g);}
  // --- segundo camión (con lona) y bidones con bomba de mano
  truck(-30.5,-15.2,.35,M.pintura,false);
  {const x=-27.2,z=-13.0;for(let i=0;i<6;i++){const xx=x+(i%3)*.62,zz=z+Math.floor(i/3)*.62;add(new THREE.CylinderGeometry(.29,.29,.88,16),i%2?M.bidon:M.bidonR,xx,hgt(xx,zz)+.44,zz,i);}
   rod([x,hgt(x,z)+.88,z],[x,hgt(x,z)+1.35,z],.025,M.hierro);rod([x,hgt(x,z)+1.35,z],[x+.3,hgt(x,z)+1.3,z],.02,M.hierro);}
  // --- camellos tumbados junto a las palmeras (con manta), uno rumiando
  function camello(x,z,ry,head=0){const g=grp(x,z,ry);const C=STD({color:0xb88a5a,roughness:1}),C2=STD({color:0x9a6e44,roughness:1});
    add(ell(.5,1.9,.85,1.05),C,0,.48,0,0,true,g);add(ell(.38,1.1,1.0,.95),C,.05,.92,0,0,true,g);                     // cuerpo y joroba
    add(new THREE.BoxGeometry(1.0,.03,1.15),STD({map:canvasT,color:0xc84a3a,roughness:1}),0,1.0,0,0,true,g).rotation.z=.05;      // manta
    for(const s of[-1,1]){add(ell(.16,1.9,.7,.9),C2,.55,.14,s*.42,0,true,g);add(ell(.16,1.9,.7,.9),C2,-.55,.14,s*.42,0,true,g);}  // patas dobladas
    const nk=new THREE.Group();nk.position.set(.82,.62,0);g.add(nk);const segs=[[.18,.22],[.32,.5],[.4,.78],[.42,1.0]];let pv=[0,0,0];segs.forEach(([a,b])=>{const pp=[a,b,0];rod(pv,pp,.12,C,nk,8);pv=pp;});
    const hd=new THREE.Group();hd.position.set(...pv);nk.add(hd);add(ell(.14,1.9,.9,.85),C,.18,.02,0,0,true,hd);for(const s of[-1,1])add(new THREE.SphereGeometry(.035,6,5),M.oscuro,.16,.08,s*.1,0,false,hd);
    for(const s of[-1,1])add(ell(.04,.6,1.4,.6),C2,.02,.14,s*.08,0,false,hd);
    add(new THREE.CylinderGeometry(.03,.02,.45,6),C2,-.95,.5,0,0,false,g).rotation.z=.6;                                    // cola
    UPD.push(t=>{hd.rotation.z=.15*Math.sin(t*1.3+head)-.1;hd.position.y=pv[1]+.015*Math.sin(t*6+head);nk.rotation.y=.12*Math.sin(t*.7+head);});return g;}
  camello(-33.8,-12.2,1.9,0);camello(-35.6,-14.6,2.6,2);
  // --- tierra de nadie: coche blindado quemado, cráter viejo, casco y restos, rodadas antiguas
  {const g=grp(26,11,.7,-.1);add(new THREE.BoxGeometry(3.6,1.0,1.8),M.quemado,0,.9,0,0,true,g);add(new THREE.BoxGeometry(1.4,.6,1.5),M.quemado,-.3,1.65,0,.2,true,g);
   add(new THREE.CylinderGeometry(.04,.05,1.4,8).rotateZ(Math.PI/2),M.quemado,.8,1.7,.1,.4,true,g);for(const [a,b] of[[-1.3,-.95],[1.3,-.95],[-1.3,.95]])add(new THREE.TorusGeometry(.38,.13,8,16),M.goma,a,.38,b,0,true,g);
   add(new THREE.TorusGeometry(.38,.13,8,16),M.goma,1.9,.14,1.5,0,true,g).rotation.x=Math.PI/2;g.rotation.z=.12;}
  {const x=12.5,z=-6.5,y=hgt(x,z);const cr=new THREE.RingGeometry(.5,1.6,24);cr.rotateX(-Math.PI/2);add(cr,STD({color:0x5a4430,roughness:1,transparent:true,opacity:.55,depthWrite:false}),x,y+.015,z,0,false);
   add(new THREE.CircleGeometry(.6,18).rotateX(-Math.PI/2),STD({color:0x3a2c20,roughness:1}),x,y+.02,z,0,false);for(let i=0;i<10;i++){const a=i*.63,R=1.5+hash(i)*.8;add(new THREE.DodecahedronGeometry(.12+hash(i+9)*.12,0),M.roca2,x+Math.cos(a)*R,y+.05,z+Math.sin(a)*R,i);}}
  add(ell(.22,1,.55,1.15),STD({color:0x6e6a48,roughness:.8,metalness:.3}),19.5,hgt(19.5,6.5)+.06,6.5,.6);                // casco abandonado
  {const tr=[];for(let i=0;i<70;i++){const x=20+i*.4,z=-12+Math.sin(i*.08)*2.5;for(const s of[-1.1,1.1])tr.push([x,z+s,Math.atan2(.4,Math.cos(i*.08)*.2)]);}
   const tg=new THREE.PlaneGeometry(.38,.42);tg.rotateX(-Math.PI/2);inst(tg,STD({color:0x8a6a48,transparent:true,opacity:.35,depthWrite:false,roughness:1}),tr.length,k=>{const [x,z,a]=tr[k];return {x,y:hgt(x,z)+.01,z,s:[1,1,1],ry:a};},false);}
  // --- lado enemigo: cañón antiaéreo con red, pirámide de bidones, toldo con mesa y teléfono de campaña, cajas
  {const g=grp(62.5,-4.5,2.4);for(const a of[0,Math.PI/2])add(new THREE.BoxGeometry(4.2,.18,.3),M.enemigo,0,.15,0,a,true,g);add(new THREE.CylinderGeometry(.45,.6,.6,14),M.enemigo,0,.5,0,0,true,g);
   const T=new THREE.Group();T.position.set(0,.85,0);T.rotation.z=.55;g.add(T);add(new THREE.BoxGeometry(1.6,.45,.5),M.enemigo,.2,0,0,0,true,T);
   const bb=new THREE.CylinderGeometry(.07,.09,4.4,12);bb.rotateZ(Math.PI/2);add(bb,M.enemigo,2.6,.05,0,0,true,T);add(new THREE.BoxGeometry(.06,1.1,1.6),M.enemigo,.9,.2,0,0,true,T);
   for(const s of[-1,1])add(new THREE.CylinderGeometry(.08,.08,.9,10).rotateZ(Math.PI/2),M.hierro,-.2,.25,s*.32,0,true,T);
   for(let i=0;i<12;i++){const a=i/12*6.283,R=3.2;add(ell(.3,1.3,.55,.9),M.saco,Math.cos(a)*R,.16,Math.sin(a)*R,-a,true,g);add(ell(.3,1.3,.55,.9),M.saco,Math.cos(a+.26)*R,.42,Math.sin(a+.26)*R,-a,true,g);}}
  {for(let r=0;r<3;r++)for(let i=0;i<4-r;i++){const x=58.2,z=3.8+i*.6+r*.3;const c=new THREE.CylinderGeometry(.29,.29,.88,16).rotateX(Math.PI/2);add(c,i%2?M.bidon:M.enemigo,x,hgt(x,z)+.29+r*.52,z,Math.PI/2);}}
  {const g=grp(60.5,9.5,1.3);const aw=new THREE.PlaneGeometry(3.2,2.4);aw.rotateX(-Math.PI/2+.1);add(aw,M.lona,0,2.1,0,0,true,g);for(const a of[-1.5,1.5])for(const b of[-1.1,1.1])rod([a,0,b],[a,2.1+(b<0?.12:-.12),b],.035,M.madera,g);
   add(new THREE.BoxGeometry(1.4,.05,.7),M.madera,0,.76,0,0,true,g);for(const a of[-.6,.6])for(const b of[-.3,.3])add(new THREE.BoxGeometry(.05,.76,.05),M.madera,a,.38,b,0,true,g);
   add(new THREE.BoxGeometry(.3,.2,.22),M.enemigo,-.3,.89,0,0,true,g);add(new THREE.BoxGeometry(.5,.02,.35),M.blanco,.25,.8,.05,.2,false,g);}
  {const box=new THREE.BoxGeometry(.8,.4,.55);[[55.5,-3,0],[55.5,-3,1],[56.3,-2.8,0],[57.0,10.5,0],[57.6,10.8,0],[57.3,10.6,1]].forEach(([x,z,l],i)=>add(box,M.madera,x,hgt(x,z)+.2+l*.4,z,(hash(i+80)-.5)*.4));}
  // --- campo de minas visto desde dentro: montoncitos de piedras con la punta pintada de rojo (marcas viejas), estacas con trapos, rueda suelta, matas
  {const cairn=[[2,-9],[5.5,-12],[9,-10.5],[13,-13],[16,-9.5],[-2,-11],[20,-12.5],[3.5,-17]];cairn.forEach(([x,z],k)=>{const y=hgt(x,z);for(let i=0;i<6;i++)add(new THREE.DodecahedronGeometry(.16-.02*i,0),i>3?STD({color:0xb03a2a,roughness:.9}):M.roca,x+(hash(k*7+i)-.5)*.2,y+.08+i*.09,z+(hash(k*5+i)-.5)*.2,i);});
   [[0,-6],[7,-7],[11,-15],[18,-6.5],[-4,-8]].forEach(([x,z],k)=>{const y=hgt(x,z);rod([x,y,z],[x+.05,y+1.1,z],.025,M.madera);flag(G,x+.05,y+1.0,z,.35,.22,STD({color:k%2?0xe8e0cc:0xc84a3a,roughness:1}),k,.06);});
   add(new THREE.TorusGeometry(.4,.14,8,16),M.goma,6.2,hgt(6.2,-14)+.12,-14,0,true).rotation.x=1.35;add(new THREE.CylinderGeometry(.2,.2,.6,12),M.oxido,14.5,hgt(14.5,-7.5)+.12,-7.5,0,true).rotation.z=1.4;
   for(let i=0;i<5;i++){const x=1+i*3.6,z=-19.5-hash(i)*2;add(new THREE.BoxGeometry(.5,.08,.12),M.madera,x,hgt(x,z)+.04,z,hash(i+3)*3,true);}}
  // v16: primer término con trastos de soldado (nunca media pantalla de arena vacía)
  {const caja=(x,z,ry,rz=0)=>{const g=new THREE.Group();g.position.set(x,hgt(x,z)-.06,z);g.rotation.set(0,ry,rz);G.add(g);add(new THREE.BoxGeometry(.62,.3,.36),M.madera,0,.15,0,0,true,g);for(const xx of[-.27,.27])add(new THREE.BoxGeometry(.05,.32,.38),M.oscuro,xx,.15,0,0,false,g);for(const s of[-1,1])add(new THREE.TorusGeometry(.05,.01,6,12,Math.PI).rotateY(Math.PI/2),M.hierro,s*.32,.18,0,0,false,g);};
   const bidon=(x,z,ry,rz)=>{const g=new THREE.Group();g.position.set(x,hgt(x,z),z);g.rotation.set(0,ry,rz);G.add(g);add(new THREE.BoxGeometry(.34,.46,.16),STD({color:0x6d6a44,roughness:.75,metalness:.2}),0,.23,0,0,true,g);add(new THREE.BoxGeometry(.2,.03,.04),M.hierro,0,.5,0,0,true,g);add(new THREE.CylinderGeometry(.04,.04,.05,10),M.hierro,.12,.48,0,0,false,g);for(const s of[-1,1]){const a=add(new THREE.BoxGeometry(.4,.02,.01),M.oscuro,0,.23,.085,0,false,g);a.rotation.z=s*.85;}};
   const casco=(x,z,ry)=>{const y=hgt(x,z);add(new THREE.SphereGeometry(.2,16,8,0,6.283,0,1.5),STD({color:0x8a7c54,roughness:.8}),x,y-.02,z,ry,true);add(new THREE.CylinderGeometry(.29,.31,.025,18),STD({color:0x7a6d48,roughness:.8}),x,y+.01,z,0,true);};
   const cas=(x,z,n)=>{for(let i=0;i<n;i++){const a=hash(i*3.3+x)*6.28,r=.06+.38*hash(i*7.1+z),px=x+Math.cos(a)*r,pz=z+Math.sin(a)*r;const m=add(new THREE.CylinderGeometry(.018,.022,.13,8).rotateZ(Math.PI/2),STD({color:0xc9983a,roughness:.35,metalness:.7}),px,hgt(px,pz)+.02,pz,a*2.7,true);}};
   const pala=(x,z,ry)=>{const y=hgt(x,z);const g=new THREE.Group();g.position.set(x,y,z);g.rotation.set(.18,ry,.25);G.add(g);add(new THREE.CylinderGeometry(.018,.02,.85,8),M.madera,0,.62,0,0,true,g);add(new THREE.BoxGeometry(.2,.26,.02),M.hierro,0,.12,0,0,true,g);add(new THREE.BoxGeometry(.14,.03,.03),M.madera,0,1.05,0,0,true,g);};
   caja(-7.5,6.25,.5);bidon(-6.95,6.6,-.4,.06);cas(-6.5,5.2,14);casco(-6.0,5.7,.3);caja(-3.7,6.15,1.3,.05);casco(-2.0,4.5,0);cas(-2.6,4.5,12);pala(-3.1,6.4,.6);bidon(-10.7,6.5,.9,-1.35);cas(-4.3,5.0,8);
   bidon(9.7,3.6,.3,.05);caja(10.6,4.3,-.5);cas(9.0,3.0,12);casco(12.4,3.8,.5);caja(18.0,3.9,.4);bidon(16.6,1.6,-.4,-1.4);cas(15.5,2.4,14);
   casco(-3.3,.95,.2);cas(-3.4,-.7,14);bidon(-2.7,-1.35,.5,.05);caja(-10.3,6.0,-.3);cas(-7.0,4.6,8);}
  // =================== LETRERO «EL BAILARÍN» (v5): el gordito lo pinta con brocha en la frase 4 (s.letrero de 0 a 1 descubre las letras) ===================
  {const x=-6.47,z=1.22,y=hgt(x,z);const LG=new THREE.Group();LG.position.set(x,y,z);LG.rotation.y=1.05;LG.userData={y,r:1.05};LG.visible=false;window.__LETG=LG;G.add(LG);const W=1.3,H=.48,YB=2.6;
   for(const px of[-.62,.62])add(new THREE.BoxGeometry(.07,2.9,.07),M.madera,px,1.45,-.03,0,true,LG);
   add(new THREE.BoxGeometry(W+.08,H+.08,.04),M.oscuro,0,YB,-.01,0,true,LG);add(new THREE.BoxGeometry(W,H,.03),M.madera,0,YB,.005,0,true,LG);
   const lt=tex(1024,384,(g,w,h)=>{g.clearRect(0,0,w,h);g.font='bold 150px "DejaVu Sans", sans-serif';g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';
     g.strokeStyle='rgba(40,20,10,.55)';g.lineWidth=14;g.strokeText('EL BAILARÍN',w/2,h/2+6);g.fillStyle='#f4ead0';g.fillText('EL BAILARÍN',w/2,h/2);
     g.fillStyle='#f4ead0';for(const dx of[-330,-120,60,260,380]){g.fillRect(w/2+dx,h/2+60,9,30+Math.abs(dx)%40);}
     g.strokeStyle='#c8302a';g.lineWidth=12;g.beginPath();g.moveTo(90,h-60);g.quadraticCurveTo(w/2,h-20,w-90,h-60);g.stroke();},[1,1]);
   add(new THREE.PlaneGeometry(W*.96,H*.9),STD({map:lt,transparent:true,roughness:.8}),0,YB,.022,0,false,LG);
   const cv=add(new THREE.PlaneGeometry(W*.98,H*.94),M.madera,0,YB,.024,0,false,LG);
   window.__LET=u=>{u=Math.max(0,Math.min(1,u));cv.visible=u<.999;cv.scale.x=Math.max(.001,1-u);cv.position.x=W*.98*u/2;};window.__LET(0);}
  // =================== SILLAS DE LOS TRANQUILOS (v5, frase 17): cajas de munición con letras, mesita con tetera y tazas, sombrilla a rayas ===================
  {const SI=new THREE.Group();SI.visible=false;G.add(SI);window.__SILLAS=SI;
   const stT=tex(256,128,(g,w,h)=>{g.clearRect(0,0,w,h);g.fillStyle='rgba(30,26,20,.85)';g.font='bold 40px "DejaVu Sans", sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText('MUNICIÓN',w/2,h/2-14);g.font='bold 26px "DejaVu Sans", sans-serif';g.fillText('7,5 cm',w/2,h/2+26);},[1,1]);
   const stM=STD({map:stT,transparent:true,roughness:.9});
   const crate=(x,z,ry,h=.32)=>{const y=hgt(x,z);const c=new THREE.Group();c.position.set(x,y,z);c.rotation.y=ry;SI.add(c);
     add(new THREE.BoxGeometry(.46,h,.66),M.madera,0,h/2,0,0,true,c);for(const yy of[.04,h-.04])add(new THREE.BoxGeometry(.48,.04,.68),M.oscuro,0,yy,0,0,false,c);
     for(const zz of[-.3,.3])add(new THREE.BoxGeometry(.48,h,.04),M.oscuro,0,h/2,zz,0,false,c);
     add(new THREE.PlaneGeometry(.5,.25).rotateY(-Math.PI/2),stM,-.235,h/2,0,0,false,c);
     for(const zz of[-.2,.2])add(new THREE.TorusGeometry(.04,.008,6,12,Math.PI).rotateY(Math.PI/2),M.hierro,0,h-.06,zz*1.62,0,false,c);return c;};
   crate(-.95,-.98,.06);crate(-.95,1.02,-.05);crate(-.2,0,.08);   // v7: sitios nuevos (SEAT de video85)
   // mesita (caja de pie) con tetera y dos tazas, entre el de los prismáticos y el gordito
   {const x=-1.0,z=-1.95,y=hgt(x,z);crate(x,z,.3,.55);const tp=new THREE.Group();tp.position.set(x,y+.55,z);SI.add(tp);const en=STD({color:0xd8d2c4,roughness:.35,metalness:.2});
    add(new THREE.SphereGeometry(.09,16,12).scale(1,.85,1),en,0,.08,0,0,true,tp);add(new THREE.CylinderGeometry(.03,.05,.03,12),en,0,.16,0,0,false,tp);add(new THREE.SphereGeometry(.015,8,6),M.oscuro,0,.18,0,0,false,tp);
    add(new THREE.CylinderGeometry(.012,.02,.12,8).rotateZ(-.9),en,-.11,.1,0,0,false,tp);add(new THREE.TorusGeometry(.05,.012,6,12,Math.PI).rotateZ(-Math.PI/2),en,.09,.09,0,0,false,tp);
    for(const [cx,cz] of[[.1,.15],[-.06,-.17]]){add(new THREE.CylinderGeometry(.035,.028,.06,12),STD({color:0xf2efe6,roughness:.3}),cx,.03,cz,0,true,tp);add(new THREE.CircleGeometry(.03,12).rotateX(-Math.PI/2),STD({color:0x6a3a18,roughness:.2}),cx,.058,cz,0,false,tp);}}
   // sombrilla de rayas clavada en la arena, inclinada sobre ellos
   {const x=-1.1,z=2.35,y=hgt(x,z);const sm=new THREE.Group();sm.position.set(x,y,z);sm.rotation.set(.22,0,.1);   // v7: en el borde, no tapa los tanques
   SI.add(sm);
    add(new THREE.CylinderGeometry(.025,.025,2.3,8),STD({color:0xe8e0d0,roughness:.6}),0,1.15,0,0,true,sm);
    const stp=tex(512,64,(g,w,h)=>{for(let i=0;i<8;i++){g.fillStyle=i%2?'#f4eee0':'#c8302a';g.fillRect(i*w/8,0,w/8,h);}},[1,1]);
    const can=new THREE.ConeGeometry(.95,.38,16,1,true);add(can,STD({map:stp,side:THREE.DoubleSide,roughness:.8}),0,2.35,0,0,true,sm);add(new THREE.SphereGeometry(.04,8,6),STD({color:0xc8302a}),0,2.56,0,0,false,sm);}}
  // =================== BAÑO (comparación del corte 1): «es como la báscula del baño: con una pluma ni se mueve; necesita el peso de un coche» ===================
  // Decorado aparte, lejos del desierto (window.BANO = origen). Animado con t: la pluma cae de BT0+.3 a BT0+2.6 (la aguja NO se mueve);
  // en BT0+3.6 cae un coche de hierro de juguete: la aguja salta hasta el tope y el cristal se raja.
  {let ym=-1e9;for(let i=-2;i<=2;i++)for(let j=-2;j<=2;j++)ym=Math.max(ym,hgt(-300+i,300+j));const O=[-300,ym+.05,300],BT0=100;window.BANO={o:O,t0:BT0};const R=new THREE.Group();R.position.set(...O);G.add(R);
   const tileT=(c1,c2,n)=>tex(512,512,(g,w,h)=>{const k=w/n;for(let i=0;i<n;i++)for(let j=0;j<n;j++){g.fillStyle=(i+j)%2?c1:c2;g.fillRect(i*k,j*k,k,k);}g.strokeStyle='rgba(120,110,100,.6)';g.lineWidth=3;for(let i=0;i<=n;i++){g.beginPath();g.moveTo(i*k,0);g.lineTo(i*k,h);g.stroke();g.beginPath();g.moveTo(0,i*k);g.lineTo(w,i*k);g.stroke();}
     specks(g,w,h,300,['rgba(255,255,255,.3)','rgba(0,0,0,.08)'],1,3,.5);},[1,1]);
   const fl=tileT('#2a4a6a','#ecebe4',8),wl=tileT('#d8e8e4','#cfe0dc',10);fl.repeat.set(2,2);wl.repeat.set(3,2);
   const fM=STD({map:fl,roughness:.25,metalness:.05}),wM=STD({map:wl,roughness:.3}),pM=STD({color:0xf4f0e6,roughness:.4}),cro=STD({color:0xd8dce0,roughness:.15,metalness:.95});
   const W=3.4,D=3.0,H=3.4;add(new THREE.BoxGeometry(W,.05,D),fM,0,-.025,0,0,false,R);add(new THREE.BoxGeometry(W,.05,D),pM,0,H,0,0,false,R);
   add(new THREE.BoxGeometry(W,H,.05),wM,0,H/2,-D/2,0,false,R);add(new THREE.BoxGeometry(.05,H,D),wM,-W/2,H/2,0,0,false,R);add(new THREE.BoxGeometry(.05,H,D),wM,W/2,H/2,0,0,false,R);add(new THREE.BoxGeometry(W,H,.05),wM,0,H/2,D/2,0,false,R);
   add(new THREE.BoxGeometry(W,.1,.06),STD({color:0x2a4a6a,roughness:.3}),0,1.2,-D/2+.04,0,false,R);                         // cenefa
   // ventana con luz de mañana
   add(new THREE.BoxGeometry(.9,.9,.02),STD({color:0xfff4d8,emissive:0xfff0d0,emissiveIntensity:1.4}),.6,1.75,-D/2+.03,0,false,R);for(const [w,h,x,y] of[[.06,.94,.6,1.75],[.94,.06,.6,1.75]])add(new THREE.BoxGeometry(w,h,.04),pM,x,y,-D/2+.05,0,false,R);
   const L1=new THREE.PointLight(0xfff0d8,9,8,1.6);L1.position.set(.3,2.3,.4);R.add(L1);const L2=new THREE.PointLight(0xffe8c0,4,6,1.8);L2.position.set(.6,1.6,-1.0);R.add(L2);
   // bañera con patas, cortina, patito; lavabo con espejo; toallero con toalla; alfombrilla y zapatillas
   {const b=new THREE.Group();b.position.set(-1.05,0,-.55);R.add(b);const tub=new THREE.CylinderGeometry(.42,.38,.55,24,1,true);tub.scale(2.0,1,1);add(tub,STD({color:0xf8f6f0,roughness:.2,side:THREE.DoubleSide}),0,.42,0,0,true,b);
    add(new THREE.TorusGeometry(.42,.035,8,30).scale(2.0,1,1).rotateX(Math.PI/2),pM,0,.7,0,0,true,b);for(const [x,z] of[[-.6,-.25],[.6,-.25],[-.6,.25],[.6,.25]])add(new THREE.SphereGeometry(.06,8,6),cro,x,.08,z,0,true,b);
    add(new THREE.CylinderGeometry(.4,.4,.02,24).scale(2,1,1),STD({color:0xb8d8e8,roughness:.05,metalness:.2,transparent:true,opacity:.8}),0,.6,0,0,false,b);
    {const dk=new THREE.Group();dk.position.set(.3,.6,.05);b.add(dk);window.__DUCK=dk;add(ell(.07,1.2,1,1),STD({color:0xf0c820,roughness:.4}),0,.06,0,0,true,dk);add(new THREE.SphereGeometry(.05,10,8),STD({color:0xf0c820,roughness:.4}),.06,.14,0,0,true,dk);add(new THREE.ConeGeometry(.02,.05,6).rotateZ(-Math.PI/2),STD({color:0xe0601a}),.12,.13,0,0,false,dk);}
    rod([-.9,0,0],[-.9,.9,0],.015,cro,b);rod([-.9,.9,0],[-.7,1.05,0],.015,cro,b);}
   {const sk=new THREE.Group();sk.position.set(1.15,0,-1.2);R.add(sk);add(new THREE.CylinderGeometry(.08,.12,.8,14),pM,0,.4,0,0,true,sk);add(ell(.3,1.2,.35,1),pM,0,.85,.05,0,true,sk);
    rod([0,.9,-.15],[0,1.05,-.05],.015,cro,sk);add(new THREE.BoxGeometry(.6,.75,.02),STD({color:0xe8f0f4,roughness:.02,metalness:.9}),0,1.55,-.08,0,false,sk);add(new THREE.BoxGeometry(.66,.81,.015),cro,0,1.55,-.09,0,false,sk);
    add(new THREE.CylinderGeometry(.03,.03,.16,10),STD({color:0xd85a4a,roughness:.5}),.2,1.0,.02,0,true,sk);add(new THREE.BoxGeometry(.08,.03,.05),STD({color:0xf4e6c8}),-.2,.97,.02,0,true,sk);}
   rod([W/2-.03,1.1,.1],[W/2-.03,1.1,.9],.015,cro,R);{const tw=new THREE.PlaneGeometry(.6,.7,4,6);const p=tw.attributes.position;for(let i=0;i<p.count;i++)p.setZ(i,.03*Math.sin(p.getY(i)*8));add(tw,STD({color:0xe86a5a,side:THREE.DoubleSide,roughness:1}),W/2-.06,.78,.5,-Math.PI/2,true,R);}
   add(new THREE.BoxGeometry(.9,.015,.6),STD({color:0x7ab0a0,roughness:1}),-.3,.008,.75,0,false,R);
   for(const s of[-1,1]){const zp=new THREE.Group();zp.position.set(-.95+s*.13,0,1.0);zp.rotation.y=.3+s*.1;R.add(zp);add(ell(.07,1.9,.5,1),STD({color:0xc85a8a,roughness:1}),0,.035,0,0,true,zp);add(ell(.05,1.2,.9,1.1),STD({color:0xfff0f6,roughness:1}),.06,.07,0,0,true,zp);}
   // LA BÁSCULA v4 (el usuario: «arregla la báscula que está bugueada»): base gris + tapa esmaltada redondeada que SE HUNDE con el peso,
   // alfombrilla de goma con estrías, esfera hundida con aro cromado y cristal abombado; la aguja parte del 0 y los números no se pisan.
   // Nada la atraviesa: todo se apoya en la alfombrilla (y = TOPY).
   const rrect=(w,d,r)=>{const s=new THREE.Shape(),x=w/2,z=d/2;s.moveTo(-x+r,-z);s.lineTo(x-r,-z);s.quadraticCurveTo(x,-z,x,-z+r);s.lineTo(x,z-r);s.quadraticCurveTo(x,z,x-r,z);s.lineTo(-x+r,z);s.quadraticCurveTo(-x,z,-x,z-r);s.lineTo(-x,-z+r);s.quadraticCurveTo(-x,-z,-x+r,-z);return s;};
   const slab=(w,d,r,h,bev,mat,y0,par,holes)=>{const sh=rrect(w,d,r);if(holes)sh.holes.push(...holes);const g=new THREE.ExtrudeGeometry(sh,{depth:h,bevelEnabled:bev>0,bevelThickness:bev,bevelSize:bev,bevelSegments:4,curveSegments:10});g.rotateX(Math.PI/2);g.translate(0,y0+h+bev,0);return add(g,mat,0,0,0,0,true,par);};
   const DZ=-.125,DR=.068;   // centro y radio de la esfera
   const dialT=tex(512,512,(g,w,h)=>{g.fillStyle='#fbf7ec';g.beginPath();g.arc(256,256,252,0,7);g.fill();
     const A=v=>Math.PI*.75+v/120*Math.PI*1.5;g.strokeStyle='#1a1a1a';g.fillStyle='#1a1a1a';g.textAlign='center';g.textBaseline='middle';
     g.strokeStyle='rgba(200,40,30,.9)';g.lineWidth=26;g.beginPath();g.arc(256,256,226,A(100),A(120));g.stroke();
     for(let v=0;v<=120;v+=2){const a=A(v),r1=238,r2=v%10?222:206;g.strokeStyle='#1a1a1a';g.lineWidth=v%10?3:7;g.beginPath();g.moveTo(256+Math.cos(a)*r1,256+Math.sin(a)*r1);g.lineTo(256+Math.cos(a)*r2,256+Math.sin(a)*r2);g.stroke();}
     g.font='bold 44px "DejaVu Sans", sans-serif';for(let v=0;v<=120;v+=20){const a=A(v);g.fillText(String(v),256+Math.cos(a)*162,256+Math.sin(a)*162);}
     g.fillStyle='#b82820';g.font='bold 40px "DejaVu Sans", sans-serif';g.fillText('kg',256,348);g.fillStyle='#555';g.font='bold 22px "DejaVu Sans", sans-serif';g.fillText('ARCHI-PESO',256,394);},[1,1]);
   const SC=new THREE.Group();R.add(SC);
   const enam=STD({color:0xf1ebde,roughness:.22,metalness:.05}),rub=STD({color:0x3a3836,roughness:.95}),dark=STD({color:0x2a2a2c,roughness:.6});
   slab(.335,.395,.05,.006,.004,dark,0,SC);                                                     // base (queda a la vista cuando la tapa se hunde)
   const LID=new THREE.Group();SC.add(LID);
   const hole=new THREE.Path();hole.absarc(0,DZ,DR+.004,0,Math.PI*2,true);
   slab(.34,.40,.06,.026,.01,enam,.012,LID,[hole]);                                           // tapa esmaltada con el hueco de la esfera
   const TOPY=.058;window.__TOPY=TOPY;
   slab(.29,.2,.035,.004,.002,rub,TOPY-.006,LID).position.z=.065;                                            // alfombrilla (encima: y = TOPY + .002)
   for(let i=0;i<8;i++)add(new THREE.BoxGeometry(.255,.004,.009),rub,0,TOPY+.002,-.02+i*.024,0,false,LID);
   const dg=new THREE.CircleGeometry(DR,48);dg.rotateX(-Math.PI/2);add(dg,STD({map:dialT,roughness:.55}),0,TOPY-.022,DZ,0,false,LID);   // esfera hundida
   add(new THREE.CylinderGeometry(DR+.004,DR+.004,.024,48,1,true),STD({color:0x9a9a9a,roughness:.4,metalness:.6,side:THREE.DoubleSide}),0,TOPY-.01,DZ,0,false,LID);
   add(new THREE.TorusGeometry(DR+.006,.006,10,48).rotateX(Math.PI/2),cro,0,TOPY+.001,DZ,0,true,LID);                              // aro cromado
   const nd=new THREE.Group();nd.position.set(0,TOPY-.019,DZ);LID.add(nd);
   {const ns=new THREE.Shape();ns.moveTo(-.0025,.012);ns.lineTo(.0025,.012);ns.lineTo(.0006,-.056);ns.lineTo(-.0006,-.056);ns.closePath();const ng=new THREE.ExtrudeGeometry(ns,{depth:.0015,bevelEnabled:false});ng.rotateX(Math.PI/2);
    add(ng,STD({color:0xd01c14,roughness:.4}),0,.002,0,0,false,nd);add(new THREE.CylinderGeometry(.006,.006,.004,14),STD({color:0x222222,metalness:.6,roughness:.3}),0,.002,0,0,false,nd);}
   const NEEDLE=v=>-Math.PI*1.25-v/120*Math.PI*1.5;   // ángulo de la aguja para v kg (0 = el 0 de la esfera)
   const crack=tex(256,256,(g,w,h)=>{g.clearRect(0,0,w,h);g.strokeStyle='rgba(255,255,255,.95)';g.lineWidth=2.5;for(let i=0;i<11;i++){g.beginPath();g.moveTo(150,96);let x=150,y=96;const a=i/11*6.28;for(let k=0;k<6;k++){x+=Math.cos(a+(rnd()-.5)*.8)*24;y+=Math.sin(a+(rnd()-.5)*.8)*24;g.lineTo(x,y);}g.stroke();}
     g.lineWidth=1.5;for(let r=20;r<70;r+=22){g.beginPath();g.arc(150,96,r,0,6.28);g.stroke();}},[1,1]);
   const glM=STD({color:0xffffff,transparent:true,opacity:.12,roughness:.02,metalness:.1,depthWrite:false});
   const dome=new THREE.SphereGeometry(DR+.003,40,10,0,Math.PI*2,0,Math.PI*.5);dome.scale(1,.22,1);add(dome,glM,0,TOPY-.002,DZ,0,false,LID);
   const crM=STD({color:0xffffff,map:crack,transparent:true,opacity:0,roughness:.05,depthWrite:false});const cg=new THREE.CircleGeometry(DR,40);cg.rotateX(-Math.PI/2);add(cg,crM,0,TOPY+.013,DZ,0,false,LID);
   // la pluma (curva, con barbas)
   const featT=tex(128,512,(g,w,h)=>{g.clearRect(0,0,w,h);const sh=(y)=>(w/2-8)*Math.pow(Math.sin(Math.PI*Math.min(1,(y-24)/(h-70))),.7);
     g.beginPath();g.moveTo(w/2,24);for(let y=24;y<h-46;y+=4)g.lineTo(w/2-sh(y)*1.0,y+8);for(let y=h-46;y>=24;y-=4)g.lineTo(w/2+sh(y)*.8,y+8);g.closePath();
     const gr=g.createLinearGradient(0,0,0,h);gr.addColorStop(0,'#5d544d');gr.addColorStop(.35,'#8f857c');gr.addColorStop(1,'#d9d2c8');g.fillStyle=gr;g.fill();
     g.strokeStyle='rgba(255,255,255,.35)';g.lineWidth=1.2;for(let y=34;y<h-50;y+=5){const L=sh(y);g.beginPath();g.moveTo(w/2,y);g.quadraticCurveTo(w/2-L*.6,y+2,w/2-L,y+9);g.moveTo(w/2,y);g.quadraticCurveTo(w/2+L*.5,y+2,w/2+L*.8,y+9);g.stroke();}
     g.strokeStyle='rgba(40,30,25,.5)';g.lineWidth=1;for(let y=60;y<h-60;y+=37){g.beginPath();g.moveTo(w/2,y);g.lineTo(w/2-sh(y)*.9,y+12);g.stroke();}
     g.strokeStyle='#f2ece2';g.lineWidth=5;g.beginPath();g.moveTo(w/2,h-4);g.lineTo(w/2,26);g.stroke();},[1,1]);
   const fg=new THREE.PlaneGeometry(.075,.25,1,8);const fp=fg.attributes.position;for(let i=0;i<fp.count;i++)fp.setZ(i,.012*Math.sin(fp.getY(i)*12));const FE=add(fg,STD({map:featT,transparent:true,alphaTest:.35,side:THREE.DoubleSide,roughness:1}),0,1,0,0,true,R);
   // MINI TANQUE DE HOJALATA DE CUERDA (v4, el usuario: «cambia el coche de la báscula por un mini tanque»): casco con franja de chapa
   // pintada, cadenas de eslabones que GIRAN (va dando cuerda en la mano y sigue andando en la báscula), ruedas, torreta con «85»,
   // cañón que cabecea, llave de cuerda que gira, remaches. Mide ~0,25 m: cabe entero en la alfombrilla.
   const MT=new THREE.Group();R.add(MT);const MB=new THREE.Group();MT.add(MB);
   const ol=STD({color:0x434d28,roughness:.42,metalness:.45}),ol2=STD({color:0x353d20,roughness:.5,metalness:.4}),cr3=STD({color:0xe0dcc8,roughness:.35,metalness:.4}),stl=STD({color:0x6a6a66,roughness:.45,metalness:.8}),blk2=STD({color:0x1c1c1a,roughness:.7});
   const ext=(pts,depth,bev,mat,par)=>{const sh=new THREE.Shape();sh.moveTo(pts[0][0],pts[0][1]);for(let k=1;k<pts.length;k++)sh.lineTo(pts[k][0],pts[k][1]);const g=new THREE.ExtrudeGeometry(sh,{depth,bevelEnabled:true,bevelThickness:bev,bevelSize:bev,bevelSegments:3});g.translate(0,0,-depth/2);return add(g,mat,0,0,0,0,true,par);};
   ext([[-.112,.034],[.098,.034],[.124,.054],[.112,.074],[-.098,.074],[-.118,.062]],.092,.005,ol,MB);                               // casco
   for(const z of[-.0515,.0515])add(new THREE.BoxGeometry(.2,.01,.002),cr3,-.005,.058,z,0,false,MB);                                  // franja crema de chapa
   for(const s of[-1,1])add(new THREE.BoxGeometry(.252,.004,.04),ol2,0,.072,s*.066,0,true,MB);                                       // guardabarros
   for(let k=0;k<4;k++)add(new THREE.BoxGeometry(.008,.003,.06),blk2,-.09+k*.014,.0765,0,0,false,MB);                               // rejilla del motor
   for(let k=0;k<7;k++)for(const z of[-.047,.047])add(new THREE.SphereGeometry(.0022,6,4),stl,-.09+k*.03,.07,z,0,false,MB);           // remaches
   // cadenas: eslabones en un óvalo; MT.userData.trk mueve los eslabones
   const TRK=[];{const L=.2,r=.031,yc=.031,per=2*L+2*Math.PI*r,N=40,lk=new THREE.BoxGeometry(per/N*.82,.006,.03);
    for(const z of[-.066,.066]){const im=new THREE.InstancedMesh(lk,blk2,N);im.castShadow=true;MB.add(im);TRK.push({im,z});}
    const at=s=>{s=((s%per)+per)%per;if(s<L)return[-L/2+s,yc-r,0];s-=L;if(s<Math.PI*r){const a=-Math.PI/2+s/r;return[L/2+Math.cos(a)*r,yc+Math.sin(a)*r,a+Math.PI/2];}s-=Math.PI*r;if(s<L)return[L/2-s,yc+r,Math.PI];s-=L;const a=Math.PI/2+s/r;return[-L/2+Math.cos(a)*r,yc+Math.sin(a)*r,a+Math.PI/2];};
    const m4=new THREE.Matrix4(),q=new THREE.Quaternion(),e=new THREE.Euler(),v=new THREE.Vector3(),one=new THREE.Vector3(1,1,1);
    MT.userData.trk=d=>{for(const T of TRK){for(let i=0;i<N;i++){const p=at(i*per/N+d);e.set(0,0,p[2]);q.setFromEuler(e);v.set(p[0],p[1],T.z);m4.compose(v,q,one);T.im.setMatrixAt(i,m4);}T.im.instanceMatrix.needsUpdate=true;}};MT.userData.trk(0);
    const WH=[];for(const z of[-.066,.066]){for(const x of[-.075,-.025,.025,.075]){const w=add(new THREE.CylinderGeometry(.021,.021,.026,18).rotateX(Math.PI/2),stl,x,yc-.004,z,0,true,MB);WH.push([w,.021]);add(new THREE.CylinderGeometry(.008,.008,.028,10).rotateX(Math.PI/2),cr3,x,yc-.004,z,0,false,MB);}
     for(const x of[-L/2,L/2]){const w=add(new THREE.CylinderGeometry(.026,.026,.024,12).rotateX(Math.PI/2),ol2,x,yc,z,0,true,MB);WH.push([w,.026]);}}
    MT.userData.wh=d=>WH.forEach(([w,r])=>w.rotation.z=-d/r);}
   // torreta (gira un poco), con escotilla, «85» y cañón que cabecea
   const TU=new THREE.Group();TU.position.set(-.008,.076,0);MB.add(TU);
   add(new THREE.CylinderGeometry(.047,.055,.038,28),ol,0,.019,0,0,true,TU);add(new THREE.CylinderGeometry(.056,.056,.005,28),ol2,0,.002,0,0,false,TU);
   add(new THREE.CylinderGeometry(.019,.019,.007,16),ol2,-.012,.041,0,0,true,TU);add(new THREE.SphereGeometry(.005,8,6),stl,-.012,.046,0,0,false,TU);
   const n85=tex(128,64,(g,w,h)=>{g.clearRect(0,0,w,h);g.fillStyle='#f4ecd4';g.font='bold 50px "DejaVu Sans", sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText('85',w/2,h/2+2);},[1,1]);
   for(const s of[-1,1]){const pl=add(new THREE.PlaneGeometry(.036,.018),STD({map:n85,transparent:true,roughness:.4}),-.005,.02,s*.0515,0,false,TU);pl.rotation.y=s>0?0:Math.PI;}
   const GN=new THREE.Group();GN.position.set(.045,.022,0);TU.add(GN);add(new THREE.BoxGeometry(.016,.022,.034),ol2,.002,0,0,0,true,GN);
   add(new THREE.CylinderGeometry(.0075,.0075,.12,14).rotateZ(-Math.PI/2),ol,.07,0,0,0,true,GN);add(new THREE.CylinderGeometry(.011,.011,.016,14).rotateZ(-Math.PI/2),ol2,.132,0,0,0,true,GN);add(new THREE.CircleGeometry(.005,10).rotateY(Math.PI/2),blk2,.1405,0,0,0,false,GN);
   // llave de cuerda (detrás) que gira
   const KEY=new THREE.Group();KEY.position.set(-.122,.054,0);MB.add(KEY);add(new THREE.CylinderGeometry(.003,.003,.02,8).rotateZ(Math.PI/2),stl,-.01,0,0,0,false,KEY);
   for(const s of[-1,1])add(new THREE.SphereGeometry(.013,14,10).scale(.25,1,.75),cr3,-.022,s*.011,0,0,true,KEY);
   const MTH=[.22,.92,-.5];window.__CARH=MTH;   // dónde lo sujeta el sargento antes de soltarlo
   const FX0=[.1,1.08,-.88];window.__FX0=FX0;
   const MTP=[-.01,TOPY+.006,.06];   // dónde se posa en la alfombrilla (el ancho de las cadenas cabe entero)
   const lerp=(a,b,u)=>a+(b-a)*u,clamp=(x,a,b)=>Math.max(a,Math.min(b,x));
   UPD.push(t=>{const u=t-BT0,cu=u-3.6,hit=cu>0;
     // impacto: la tapa se hunde y rebota, la aguja salta al tope y vibra, el cristal se raja, el patito salta
     const sink=hit?.009*(1-Math.exp(-cu*30))*(1+.35*Math.exp(-cu*5)*Math.sin(cu*38))+.000:0;LID.position.y=-Math.min(.0115,sink);
     const fe=!hit&&u>2.55?.35*Math.sin((u-2.55)*14)*Math.exp(-(u-2.55)*4):0;   // con la pluma: un temblor de nada (ni se mueve)
     const kg=hit?Math.min(118,140*(1-Math.exp(-cu*9)))+2.5*Math.sin(cu*42)*Math.exp(-cu*2.5):Math.max(0,fe);nd.rotation.y=NEEDLE(kg);
     crM.opacity=hit?clamp((cu-.05)*10,0,1):0;
     const dk=window.__DUCK;if(dk){dk.position.y=.6+(cu>0&&cu<.6?Math.sin(cu/.6*Math.PI)*.35:0);dk.rotation.z=cu>0&&cu<.6?cu*10:0;}
     // pluma: baja balanceándose y se posa en la alfombrilla; con el golpe del tanque sale volando y vuelve a caer al suelo
     const P1=[.03,TOPY+.012,.135],R1=[-Math.PI/2,0,1.2];
     if(!hit){const fu=clamp((u-.3)/2.3,0,1),e=1-Math.pow(1-fu,1.6);FE.position.set(lerp(FX0[0],P1[0],e)+.09*Math.sin(fu*9)*(1-fu),lerp(FX0[1],P1[1],e),lerp(FX0[2],P1[2],e)+.04*Math.cos(fu*7)*(1-fu));
       FE.rotation.set(lerp(0,R1[0],e),lerp(.4,R1[1],e)+(1-fu)*.6*Math.sin(fu*8),lerp(.5,R1[2],e)+(1-fu)*.5*Math.sin(fu*9));}
     else{const a=cu,up=Math.max(0,1.6*a-1.1*a*a),dr=1-Math.exp(-a*1.2);FE.position.set(P1[0]+.45*dr+.05*Math.sin(a*6),P1[1]+up,P1[2]+.25*dr);
       const flo=up<=0&&a>1?1:0;FE.position.y=Math.max(.004,FE.position.y);FE.rotation.set(R1[0]+(1-flo)*.8*Math.sin(a*5),a*2.5*(1-flo),R1[2]+(1-flo)*.6*Math.sin(a*7));}
     FE.visible=u>-50&&u<20;
     // mini tanque: en la mano con las cadenas girando (le han dado cuerda) → cae dando media vuelta → bota y sigue andando un poco
     MT.visible=u>2.0&&u<20;const run=u-2.0,d=run*.09;MT.userData.trk(d);MT.userData.wh(d);KEY.rotation.x=-run*7;
     GN.rotation.z=.04*Math.sin(run*11)+(hit?.12*Math.exp(-cu*5)*Math.sin(cu*22):0);TU.rotation.y=.15*Math.sin(run*1.3);
     MB.position.y=.0012*Math.abs(Math.sin(run*31));MB.rotation.z=.01*Math.sin(run*23);
     if(cu<-.6){MT.position.set(MTH[0],MTH[1]+.004*Math.sin(u*9),MTH[2]);MT.rotation.set(.12,.5,.1);}
     else if(cu<0){const q=(cu+.6)/.6;MT.position.set(lerp(MTH[0],MTP[0],q),lerp(MTH[1],MTP[1],q*q),lerp(MTH[2],MTP[2],q));MT.rotation.set(.12*(1-q)+.5*Math.sin(q*Math.PI),.5-.15*q,.1*(1-q)-.35*Math.sin(q*Math.PI));}
     else{const b=.022*Math.abs(Math.sin(cu*16))*Math.exp(-cu*6),cr=Math.min(.035,cu*.012);MT.position.set(MTP[0]+cr,MTP[1]+b-Math.min(.0115,sink),MTP[2]+cr*.3);MT.rotation.set(.06*Math.exp(-cu*5)*Math.sin(cu*20),.35,.04*Math.exp(-cu*4)*Math.sin(cu*17));}
     });}
  return {update:t=>UPD.forEach(f=>f(t)),G};}
