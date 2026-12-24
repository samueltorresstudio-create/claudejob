// accion93.js — v5 («está muy mal todo: la playa, cuando baja las escaleras, la explosión»): piezas hechas para la ACCIÓN.
// montón de playa con forma de montón, hoyo de verdad, brocal del pozo, vagoneta-ataúd, pared interior de la galería, mecha larga, barril final y la LOMA que sale volando entera y se parte en tres.
export function accion({THREE,scene,MAT,GRAD,OBJ,X0,X1,DT,G,barril,boxUV,terT}){
 let sd=9301;const R=(a=0,b=1)=>{sd=(sd*16807)%2147483647;return a+(b-a)*sd/2147483647;};
 // ---------- PLAYA ----------
 {scene.remove(G.montonP);scene.remove(G.hoyoPl);
  const n=48,m=18,P=[],I=[];const nz=(a,r)=>.09*Math.sin(a*3+r*5)+.06*Math.sin(a*7-r*9)+.035*Math.sin(a*13+r*17);
  for(let j=0;j<=m;j++)for(let i=0;i<n;i++){const a=i/n*6.2832,r=j/m,q=r*(1+nz(a,r)*.9*r);const h=Math.pow(1-r,1.18)*1.06-.10*Math.exp(-r*r*60)+nz(a*1.3,r*2)*.55*r*(1-r);P.push(Math.cos(a)*q,Math.max(-.02,h),Math.sin(a)*q);}
  for(let j=0;j<m;j++)for(let i=0;i<n;i++){const a=j*n+i,b=j*n+(i+1)%n,c=a+n,d=b+n;I.push(a,b,c,b,d,c);}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setIndex(I);g.computeVertexNormals();
  const mo=OBJ('montonP');mo.put(g,'arenaH');for(let i=0;i<26;i++){const a=R(0,6.28),r=R(.35,1.08),h=Math.max(0,Math.pow(Math.max(0,1-r),1.18)*1.02);mo.rock([Math.cos(a)*r,h+.01,Math.sin(a)*r],[R(.04,.09),R(.03,.06),R(.04,.08)],i%3?'arenaH':'cruzO2',[R(0,3),R(0,3),0]);}MAT.cruzO2={color:0xc09c5c};mo.fin(scene,[X1+.95,0,-.45]);
  // hoyo: fondo oscuro + borde levantado de arena por delante (tapa las piernas del que está dentro)
  const hp=OBJ('hoyoPl');hp.cyl([0,-.02,0],[0,.045,0],.60,'dark',.60,36);for(let i=0;i<34;i++){const a=i/34*6.2832,f=Math.max(0,Math.sin(a));hp.rock([Math.cos(a)*.66,.03+.05*f,Math.sin(a)*.62],[.13+R(0,.05),.07+.11*f+R(0,.03),.11+R(0,.03)],'arenaH',[R(-.3,.3),R(0,3),0]);}hp.fin(scene,[X1-.35,0,-.05]);
  const cr=G.cruzP;cr.position.set(X1+.95,0,-.45);}
 // ---------- POZO: brocal de tablas y boca negra ----------
 {const o=OBJ('brocalT');o.box([X0+2,.055,-1.35],[1.1,.02,2.4],'dark',[0,0,0],.004);for(const x of [1.38,2.62])o.box([X0+x,.10,-1.3],[.16,.16,2.7],'post',[0,0,0],.03);o.box([X0+2,.10,-2.62],[1.4,.16,.16],'post',[0,0,0],.03);o.box([X0+2,-.6,-2.56],[1.5,1.3,.05],'tierraA',[0,0,0],.004);o.fin();}
 // ---------- GALERÍA por dentro: la pared de delante solo se ve desde dentro ----------
 {const g=new THREE.PlaneGeometry(21.65,2.15);g.rotateY(Math.PI);g.translate(X0+2.55+21.65/2,-3.825,.0);boxUV(g,.7);const m=new THREE.Mesh(g,new THREE.MeshToonMaterial({map:MAT.tierraA.map,gradientMap:GRAD}));m.name='galF_pared';scene.add(m);
  const o=OBJ('galF');for(let i=0;i<11;i++){const x=X0+3.4+i*1.9;if(x>X0+24)break;o.cyl([x,-4.9,-.14],[x,-2.8,-.14],.085,'post',.085,9);}for(let i=0;i<4;i++)o.box([X0+5+i*5.2,-3.7-.1*(i%2),-.06],[1.5,.10,.05],'plank',[0,0,.03],.01);o.fin();}
 // farol por farol: apagado (cristal oscuro) y encendido
 for(let i=0;i<7;i++){const x=X0+4.35+i*3.8,y=i>5?-2.0:-3.15,o=OBJ('luzT'+i,0,{sh:0});o.cyl([x,y-.065,-.5],[x,y+.135,-.5],.068,'flame',.058);o.fin();}
 // ---------- VAGONETA: un ataúd con ruedas ----------
 {const o=OBJ('carroT'),sh=new THREE.Shape();[[-.98,-.24],[-.35,-.40],[.98,-.23],[.98,.23],[-.35,.40],[-.98,.24]].forEach(([x,y],i)=>i?sh.lineTo(x,y):sh.moveTo(x,y));sh.closePath();const ex=(k,d,y,m)=>{const g=new THREE.ExtrudeGeometry(sh,{depth:d,bevelEnabled:false});g.rotateX(-Math.PI/2);g.scale(k,1,k);g.translate(0,y,0);o.put(g,m);};
  ex(1,.46,.16,'caoba');ex(1.05,.06,.58,'caobaO');ex(.88,.012,.635,'dark');for(const x of [-.6,.6]){o.cyl([x,.14,-.42],[x,.14,.42],.03,'aro');for(const z of [-.33,.33]){o.cyl([x,.14,z-.03],[x,.14,z+.03],.14,'canonO',.14,16);o.cyl([x,.14,z-.045],[x,.14,z+.045],.05,'laton',.05,10);}}
  for(const x of [-.55,0,.5])for(const s of [-1,1])o.tor([x,.42,s*.37],.06,.014,'laton');o.box([.985,.40,0],[.03,.22,.05],'laton');o.box([.985,.42,0],[.03,.05,.16],'laton');o.fin(scene,[X0+2.5,-4.84,-1.2]);}
 // ---------- MECHA LARGA y BARRIL FINAL ----------
 {const o=OBJ('mechaN');const f=u=>{if(u<.8)return [25.36+u/.8*4.09,-4.78,-.20+.10*Math.sin((25.36+u/.8*4.09)*3.1)];const v=(u-.8)/.2,z=-.20+.10*Math.sin(29.45*3.1);if(v<.7){const w=v/.7;return [29.45+.5*w,-4.78+1.06*w,z+(-.42-z)*w];}const w=(v-.7)/.3;return [29.95,-3.72,-.42-.38*w];};G.fMecha=f;let p=f(0);for(let i=1;i<=90;i++){const q=f(i/90);o.cyl([X0+p[0],p[1],p[2]],[X0+q[0],q[1],q[2]],.030,'mantel',.030,7);p=q;}o.fin();
  const b=OBJ('barrilH');barril(b,0,0,0,1.42);b.fin(scene,[X0+29.95,-4.84,-.85]);scene.remove(G.ataudT3);if(G.tapaT3)scene.remove(G.tapaT3);scene.remove(G.mechaT);}
 // ---------- LA LOMA: tres trozos que suben juntos y luego se separan; debajo queda el cráter ----------
 const sup=(a,b)=>{const L=[];for(let x=Math.ceil(a*2)/2;x<b;x+=.5)if(x>a+.05)L.push([x,DT(x)+.05*Math.sin(x*1.3)]);return [[a,DT(a)],...L,[b,DT(b)]];};
 const ab=[[18.4,DT(18.4)],[19.0,.2],[20.2,-.35],[21.3,-1.25],[22.6,-1.2],[23.6,-2.1],[24.2,-1.5]],bc=[[31.5,-1.5],[32.4,-2.0],[33.2,-.9],[34.4,-.75],[35.4,.3],[36.6,.2],[37.4,DT(37.4)]];
 const c1=[[24.7,DT(24.7)],[24.3,3.4],[25.1,2.5],[24.5,1.4],[25.2,.2],[24.8,-.7],[25.1,-1.5]],c2=[[30.7,DT(30.7)],[31.1,3.6],[30.3,2.5],[30.9,1.4],[30.2,.3],[30.6,-.8],[30.2,-1.5]];
 const uw=(sh,d,z,map,k,col)=>{const g=new THREE.ExtrudeGeometry(sh,{depth:d,bevelEnabled:false});g.translate(X0,0,z);boxUV(g,k);return [g,new THREE.MeshToonMaterial({map,gradientMap:GRAD,color:col||0xffffff})];};
 const forma=L=>{const s=new THREE.Shape();L.forEach(([x,y],i)=>i?s.lineTo(x,y):s.moveTo(x,y));s.closePath();return s;};
 const DE=7;MAT.verdeL={color:0x93a550};MAT.verdeO={color:0x74873c};
 const trozo=(name,L,a,b,c)=>{const gr=new THREE.Group();gr.name=name;gr.position.set(X0+c[0],c[1],c[2]);const mete=(g,m)=>{g.translate(-X0-c[0],-c[1],-c[2]);const me=new THREE.Mesh(g,m);me.name=name;me.castShadow=me.receiveShadow=true;gr.add(me);};
  mete(...uw(forma(L),DE,-DE,MAT.estrato.map,.1));
  const s=sup(a,b),cap=[...s.map(([x,y])=>[x,y+.05]),...s.slice().reverse().map(([x,y])=>[x,y-.20-.07*Math.sin(x*5)-.05*Math.sin(x*11)])];mete(...uw(forma(cap),DE+.12,-DE,terT,.2,0x9cab5c));
  const o=OBJ(name+'x');for(let i=0;i<L.length;i++){const p=L[i],q=L[(i+1)%L.length];if(p[1]>=DT(p[0])-.02&&q[1]>=DT(q[0])-.02)continue;o.cyl([p[0]-c[0],p[1]-c[1],.02-c[2]],[q[0]-c[0],q[1]-c[1],.02-c[2]],.035,'filoT',.035,6);}
  // raíces y pedruscos que cuelgan de la parte arrancada
  for(let x=a+.6;x<b-.3;x+=R(.7,1.2)){const y0=x<24.2?-.2-(x-18.4)*.32:x<31.5?-1.5:-1.4+(x-31.5)*.3;let p=[x-c[0],y0-c[1],-R(.1,1.2)-c[2]],r=.075;for(let j=0;j<4;j++){const q=[p[0]+R(-.18,.18),p[1]-R(.16,.34),p[2]];o.cyl(p,q,r,'raiz',r*.65,6);p=q;r*=.65;}if(R()>.35)o.rock([x-c[0]+.3,y0-c[1]-.05,-.25-c[2]],[R(.18,.42),R(.16,.3),.25],R()>.5?'tierraA':'piedraG',[R(0,3),R(0,3),0]);}
  for(let i=0;i<Math.round((b-a)*1.3);i++){const x=R(a+.2,b-.2);if(x>25.6&&x<30.6)continue;const y=DT(x);for(let k=0;k<4;k++)o.cyl([x-c[0]+k*.05,y-c[1],.02-c[2]],[x-c[0]+k*.05+R(-.12,.12),y-c[1]+R(.14,.3),.06-c[2]],.028,k%2?'verdeL':'verdeO',.004,5);}
  o.fin(gr);scene.add(gr);G[name]=gr;return gr;};
 const L1=[...sup(18.4,24.7),...c1.slice(1),...ab.slice(1).reverse()],L2=[...sup(24.7,30.7),...c2.slice(1),...c1.slice(1).reverse()],L3=[...sup(30.7,37.4),...bc.slice(0,-1).reverse(),...c2.slice(1).reverse()];
 const A=trozo('lomaA',L1,18.4,24.7,[22.2,1.2,-2]),B=trozo('lomaB',L2,24.7,30.7,[27.7,1.6,-2]),C=trozo('lomaC',L3,30.7,37.4,[33.6,1.2,-2]);
 const cuelga=(gr,src,name)=>{const c=G[src].clone();c.name=name;c.traverse(o=>{o.name=name;});c.position.sub(gr.position);gr.add(c);G[name]=c;};
 cuelga(B,'arribaT','muebleL');cuelga(B,'d_arribaT','lomaBd');cuelga(B,'mesaT','muebleL2');cuelga(B,'tazaT','muebleL3');
 // cañones de la colina, sueltos: están arriba desde el principio y luego giran por el cielo
 [['canT0','canon0',22.6,-2.2,.5],['canT1','canon3',32.6,-1.7,-.5]].forEach(([n,src,x,z,ry])=>{const c=G[src].clone();c.position.set(0,-.8,0);c.rotation.set(0,ry,0);const w=new THREE.Group();w.add(c);w.traverse(o=>{if(!/^gorroC|^mantaC/.test(o.name))o.name=n;});w.traverse(o=>{if(/^gorroC|^mantaC/.test(o.name))o.visible=false;});w.position.set(X0+x,DT(x)+.8,z);scene.add(w);G[n]=w;const q=[];w.traverse(o=>{if(/^gorroC|^mantaC/.test(o.name))q.push(o);});q.forEach(o=>o.parent&&o.parent.remove(o));});
 // terreno que queda: lo mismo sin la loma
 {const P=[];for(let x=-14;x<=48;x+=.5)P.push([x,DT(x)+.05*Math.sin(x*1.3)]);
  const s1=forma([[-14,-13],...P.filter(p=>p[0]<1.45),[1.45,0],[1.45,-4.9],[31.5,-4.9],[32.0,-3.4],...bc.slice(1),...P.filter(p=>p[0]>37.4),[48,-13]]),s2=forma([[2.55,-2.75],[2.55,0],...P.filter(p=>p[0]>2.55&&p[0]<18.4),...ab.slice(0,-1),[23.8,-2.75]]);
  const [g,m]=uw([s1,s2],2.6,-2.6,MAT.estrato.map,.1);const me=new THREE.Mesh(g,m);me.name='restoT';me.receiveShadow=true;scene.add(me);
  const o=OBJ('restoTf',1,{sh:0});const li=[...ab.slice(0,-1),[23.8,-2.75]];for(const L of [li,[[31.5,-4.9],[32.0,-3.4],...bc.slice(1)]])for(let i=0;i<L.length-1;i++)o.cyl([X0+L[i][0],L[i][1],.012],[X0+L[i+1][0],L[i+1][1],.012],.03,'filoT',.03,6);
  o.box([X0+13.2,-3.8,-2.55],[21.4,2.2,.06],'tierraA',[0,0,0],.004);
  // fondo del cráter: ladera quemada por detrás
  const pg=new THREE.PlaneGeometry(26,12,52,12);pg.rotateX(-Math.PI/2);const p=pg.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i),u=(z+6)/12;p.setX(i,X0+28+x);p.setZ(i,-2.4-(1-u)*9);p.setY(i,-4.7+(1-u)*6.4+Math.pow(Math.abs(x)/13,2.2)*(3.4)*(.4+u)+.25*Math.sin(x*1.7+z)+.2*Math.sin(x*3.1-z*2));}pg.computeVertexNormals();boxUV(pg,.35);const pm=new THREE.Mesh(pg,new THREE.MeshToonMaterial({map:MAT.tierraA.map,color:0xb08a68,gradientMap:GRAD,side:THREE.DoubleSide}));pm.name='restoT';pm.receiveShadow=true;scene.add(pm);
  for(let i=0;i<34;i++){const x=R(19,37),z=-R(.4,4);o.rock([X0+x,(x<23.8||x>32?DT(x)*.1-.4:-4.8)+R(0,.3),z],[R(.15,.6),R(.12,.4),R(.15,.5)],i%3?'tierraA':'piedraG',[R(0,3),R(0,3),0]);}o.fin();
  // hierba de atrás sin la zona del cráter
  const gg=new THREE.PlaneGeometry(62,46,124,46);gg.rotateX(-Math.PI/2);gg.translate(X0+17,0,-23);const q=gg.attributes.position;const sm=(a,b,x)=>{const t=Math.max(0,Math.min(1,(x-a)/(b-a)));return t*t*(3-2*t);};for(let i=0;i<q.count;i++){const x=q.getX(i)-X0,z=q.getZ(i);let y=DT(x)*(1-.55*sm(-6,-30,z))+.05*Math.sin(x*1.3)+(z<-24?2.2*sm(-24,-44,z)*(1+Math.sin(x*.2)):0)+.02;const k=sm(17.6,19.4,x)*(1-sm(36.4,38.2,x))*sm(-12,-9,z);q.setY(i,y);q.fuera=q.fuera||[];q.fuera[i]=k>.25;}{const ix=gg.index.array,N=[];for(let i=0;i<ix.length;i+=3)if(!(q.fuera[ix[i]]||q.fuera[ix[i+1]]||q.fuera[ix[i+2]]))N.push(ix[i],ix[i+1],ix[i+2]);gg.setIndex(N);}gg.computeVertexNormals();boxUV(gg,.2);const gm=new THREE.Mesh(gg,new THREE.MeshToonMaterial({map:terT,color:0x9cab5c,gradientMap:GRAD}));gm.name='restoT';gm.receiveShadow=true;scene.add(gm);}
}
