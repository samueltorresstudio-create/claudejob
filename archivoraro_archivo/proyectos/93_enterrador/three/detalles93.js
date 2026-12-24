// detalles93.js — capa de detalles del 93 (24-12: «tiene poquísimos detalles el vídeo entero»). Todo cuelga de los decorados que ya existían.
export function detallar(E){
 const {THREE,scene,MAT,OBJ,hf,sm,rnd,CZ,CH,hc,TPOS,NOM,cruz,monton,X0,X1,DT,G,barril}=E;
 Object.assign(MAT,{ama:{color:0xe0402e},amaO:{color:0x2a1a18},marg:{color:0xfdf8ea},margC:{color:0xf2b830},lila:{color:0x9a78c8},azulF:{color:0x5a86d8},tallo:{color:0x6d8a3c},hojaP:{color:0x5c7a34},pino:{color:0x4f7240},pino2:{color:0x62864a},arb:{color:0x7c9a48},arb2:{color:0x93ac56},piedraG:{color:0xa39c90},piedraO:{color:0x7d776e},lataA:{color:0xb8b4a8},lataR:{color:0xc84a38},lataV:{color:0x5f8a58},lataB:{color:0x4f7ea8},vidrio:{color:0x4f8a64},vidrioM:{color:0x9a6a34},cascoV:{color:0x6d7a52},cascoM:{color:0x8a7d58},bota:{color:0x3a2a22},papel:{color:0xf0e4c4},papel2:{color:0xe4c89a},cuero:{color:0x8e5a34},lona:{color:0xd8c79a,side:THREE.DoubleSide},lonaR:{color:0xc85a48,side:THREE.DoubleSide},lonaB:{color:0xf0e6cc,side:THREE.DoubleSide},banA:{color:0xf2c23c,side:THREE.DoubleSide},banB:{color:0x3a86c8,side:THREE.DoubleSide},banC:{color:0xe0483e,side:THREE.DoubleSide},agua93:{color:0x7fb0c8},hueso:{color:0xf0e6cc},huesoO:{color:0xcdbf9e},cristalA:{color:0x7fd0e0},cristalB:{color:0xb58ae0},raiz:{color:0x6a4a30},oroM:{color:0xf0c040},barro:{color:0xb8683e},barroO:{color:0x8a4a2c},cafe2:{color:0x5a3a20},alfom:{color:0xa8343a},alfomB:{color:0xe8c878},palm:{color:0x4f9a4a},palmT:{color:0xa07a4a},nieve:{color:0xf4f4f0},hierbaA:{color:0x86a04c},hierbaB:{color:0xa4b05c},hierbaC:{color:0x6c8a3e},tiza:{color:0xdadada},globo:{color:0xd89a4a},rojoV:{color:0xd8483c},llamaD:MAT.flame,alamb:{color:0x5a4c40},cuerdaD:{color:0xe8d9b0}});
 const R=(a,b)=>a+(b-a)*rnd(),pick=a=>a[Math.floor(rnd()*a.length)];
 // ---------- piezas ----------
 const flor=(o,x,y,z,k=1,c='ama')=>{const h=.16*k+rnd()*.10*k,dx=R(-.04,.04);o.cyl([x,y-.03,z],[x+dx,y+h,z],.009*k,'tallo',.007*k,4);if(c==='marg'){for(let i=0;i<5;i++){const a=i*1.257;o.ell([x+dx+Math.cos(a)*.035*k,y+h+Math.sin(a)*.035*k,z],[.024*k,.024*k,.012*k],'marg',[0,0,0],6);}o.ell([x+dx,y+h,z+.012*k],[.02*k,.02*k,.012*k],'margC',[0,0,0],6);}else{o.ell([x+dx,y+h,z],[.052*k,.042*k,.05*k],c,[0,0,0],7);o.ell([x+dx,y+h+.012*k,z+.035*k],[.018*k,.018*k,.018*k],'amaO',[0,0,0],5);}o.ell([x+dx*.5+.03*k,y+h*.45,z],[.035*k,.012*k,.016*k],'hojaP',[0,0,.5],5);};
 const mata=(o,x,y,z,k=1,n=6)=>{for(let i=0;i<n;i++){const a=(i/(n-1)-.5)*1.3+R(-.12,.12),L=k*R(.16,.34);o.cyl([x+a*.05*k,y-.03,z+R(-.03,.03)*k],[x+Math.sin(a)*L,y+Math.cos(a)*L,z+R(-.05,.05)*k],.017*k,pick(['hierbaA','hierbaB','hierbaC']),.002,4);}};
 const arbusto=(o,x,y,z,k=1,c)=>{for(let i=0;i<6;i++)o.ell([x+R(-.42,.42)*k,y+R(.16,.46)*k,z+R(-.2,.2)*k],[R(.24,.36)*k,R(.2,.32)*k,R(.22,.3)*k],c||pick(['arb','arb2','pino2']),[0,0,0],8);if(rnd()<.45)for(let i=0;i<6;i++)o.ell([x+R(-.45,.45)*k,y+R(.25,.6)*k,z+.28*k],[.05*k,.05*k,.03*k],pick(['ama','marg','lila']),[0,0,0],5);};
 const pino=(o,x,y,z,k=1)=>{o.cyl([x,y-.1,z],[x,y+.6*k,z],.09*k,'tree',.07*k,7);for(let i=0;i<4;i++)o.cono([x+R(-.03,.03),y+(.4+i*.42)*k,z],(.62-i*.13)*k,.72*k,i%2?'pino2':'pino',9);};
 const piedra=(o,x,y,z,k=1)=>o.rock([x,y+.04*k,z],[R(.10,.2)*k,R(.07,.13)*k,R(.10,.17)*k],pick(['piedraG','piedraO','piedraG']),[rnd()*3,rnd()*3,0]);
 const casco=(o,x,y,z,k=1,c='cascoV',r=[0,0,0])=>{o.ell([x,y+.05*k,z],[.15*k,.12*k,.16*k],c,r,10);o.cyl([x,y+.02*k,z],[x,y+.04*k,z],.23*k,c,.20*k,16);};
 const lata=(o,x,y,z,k=1)=>{const c=pick(['lataA','lataR','lataV','lataB']);o.cyl([x,y,z],[x,y+.13*k,z],.05*k,c,.05*k,10);o.cyl([x,y+.13*k,z],[x,y+.14*k,z],.052*k,'lataA',.052*k,10);o.cyl([x,y+.04*k,z],[x,y+.09*k,z],.053*k,'papel',.053*k,10);};
 const botella=(o,x,y,z,k=1,c)=>{c=c||pick(['vidrio','vidrioM']);o.cyl([x,y,z],[x,y+.17*k,z],.045*k,c,.045*k,10);o.cyl([x,y+.17*k,z],[x,y+.23*k,z],.045*k,c,.018*k,10);o.cyl([x,y+.23*k,z],[x,y+.30*k,z],.018*k,c,.018*k,8);o.cyl([x,y+.06*k,z],[x,y+.13*k,z],.047*k,'papel',.047*k,10);};
 const vela=(o,l,x,y,z,k=1)=>{o.cyl([x,y,z],[x,y+.12*k,z],.03*k,'candle',.028*k,8);l.ell([x,y+.165*k,z],[.016*k,.036*k,.016*k],'flame',[0,0,0],7);};
 const taza2=(o,x,y,z,k=1,c='lataB')=>{o.cyl([x,y,z],[x,y+.10*k,z],.05*k,c,.055*k,12);o.cyl([x,y+.095*k,z],[x,y+.102*k,z],.046*k,'cafe2',.046*k,12);o.tor([x+.06*k,y+.05*k,z],.03*k,.009*k,c);};
 const obus=(o,x,y,z,k=1,m='laton')=>{o.cyl([x,y,z],[x,y+.34*k,z],.07*k,m,.07*k,10);o.cyl([x,y+.34*k,z],[x,y+.40*k,z],.07*k,'cobre' in MAT?'cobre':'barroO',.06*k,10);o.cono([x,y+.40*k,z],.06*k,.17*k,'piedraO',10);};
 const caja=(o,x,y,z,k=1,ry=0)=>{o.box([x,y+.16*k,z],[.56*k,.32*k,.36*k],'crate',[0,ry,0],.02);o.box([x,y+.31*k,z],[.60*k,.04*k,.40*k],'cruzO',[0,ry,0],.01);o.tor([x,y+.17*k,z+.19*k],.05*k,.01*k,'mantel');};
 const bota=(o,x,y,z,k=1,ry=0)=>{const c=Math.cos(ry),s=Math.sin(ry);o.cyl([x,y+.02*k,z],[x,y+.24*k,z],.055*k,'bota',.065*k,10);o.ell([x+s*.06*k+c*.04*k,y+.045*k,z+c*.06*k],[.06*k,.045*k,.10*k],'bota',[0,ry,0],8);};
 const libro=(o,x,y,z,c,r=0)=>{o.box([x,y,z],[.2,.045,.15],c,[0,r,0],.006);o.box([x+.01,y,z+.004],[.19,.03,.15],'papel',[0,r,0],.004);};
 const rueda=(o,x,y,z,k=1,r=[0,0,0])=>{o.tor([x,y,z],.42*k,.05*k,'goma',r);const m=new THREE.Euler(...r);for(let i=0;i<8;i++){const a=i/8*6.283,v=new THREE.Vector3(Math.cos(a)*.40*k,Math.sin(a)*.40*k,0).applyEuler(m);o.cyl([x,y,z],[x+v.x,y+v.y,z+v.z],.022*k,'cruzO',.022*k,5);}o.ell([x,y,z],[.08*k,.08*k,.08*k],'canonO',[0,0,0],8);};
 const alambre=(o,P,h=.62)=>{for(let i=0;i<P.length;i++){const [x,y,z]=P[i];o.cyl([x-.02,y-.1,z],[x+.03,y+h+.1,z],.028,'cruzO',.022,6);if(i<P.length-1){const [a,b,c]=P[i+1];for(const q of [.3,.6,.9]){const M=[(x+a)/2,(y+b)/2+h*q-.06,(z+c)/2];o.cyl([x,y+h*q,z],M,.010,'alamb',.010,4);o.cyl(M,[a,b+h*q,c],.010,'alamb',.010,4);for(let j=1;j<4;j++){const u=j/5,px=x+(a-x)*u,py=y+(b-y)*u+h*q-.04,pz=z+(c-z)*u;o.cyl([px-.03,py-.03,pz],[px+.03,py+.03,pz],.007,'alamb',.007,3);}}}}};
 const tienda=(o,x,y,z,k=1,c='lona')=>{const g=new THREE.ConeGeometry(1.0*k,1.25*k,4);g.rotateY(Math.PI/4);g.scale(1.15,1,.95);g.translate(x,y+.62*k,z);o.put(g,c);o.box([x,y+.30*k,z+.58*k],[.34*k,.62*k,.06*k],'dark',[-.52,0,0],.01);o.cyl([x,y+1.2*k,z],[x,y+1.55*k,z],.02*k,'cruzO');const b=new THREE.BufferGeometry();b.setAttribute('position',new THREE.Float32BufferAttribute([x,y+1.55*k,z,x+.36*k,y+1.45*k,z,x,y+1.34*k,z],3));b.computeVertexNormals();if(!MAT.banC_t)MAT.banC_t=MAT.banC;o.put(b,'banC_t');for(const s of [-1,1])o.cyl([x+s*.75*k,y+.35*k,z+.5*k],[x+s*1.2*k,y,z+.8*k],.012*k,'mantel');};
 const tri=(o,a,b,c,m)=>{const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute([...a,...b,...c],3));g.computeVertexNormals();if(!MAT[m+'_t'])MAT[m+'_t']=Object.assign({},MAT[m],{side:THREE.DoubleSide});o.put(g,m+'_t');};
 const guirnalda=(o,oo,a,b,n=9,caida=.35,k=1)=>{let p=a;for(let i=1;i<=n;i++){const u=i/n,q=[a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u-caida*4*u*(1-u),a[2]+(b[2]-a[2])*u];oo.cyl(p,q,.007*k,'cuerdaD',.007*k,4);const mx=(p[0]+q[0])/2,my=(p[1]+q[1])/2,mz=(p[2]+q[2])/2;tri(o,[mx-.10*k,my,mz],[mx,my-.24*k,mz],[mx+.10*k,my,mz],['banA','banB','banC','mantel'][i%4]);p=q;}};
 const enCampo=(x,z,r=.95)=>!(Math.abs(x)<1.9&&z>-2.2&&z<1.3)&&!TPOS.some(([a,b])=>Math.abs(a-x)<r&&Math.abs(b-z)<r*1.2);

 // ================= PRADO =================
 {const o=OBJ('d_prado',2,{sh:0}),p=OBJ('d_prado2');
  for(let i=0;i<760;i++){const x=R(-14,14),z=1.05-rnd()*13.5;if(!enCampo(x,z,.72))continue;mata(o,x,hf(x,z),z,z>-3?1:1.35,5);}
  for(let i=0;i<330;i++){const x=R(-12,12),z=1.0-rnd()*12;if(!enCampo(x,z,.8))continue;flor(o,x,hf(x,z),z,z>-3?1.0:1.5,pick(['ama','ama','ama','marg','marg','azulF','lila']));}
  for(let i=0;i<130;i++){const x=R(-13,13),z=1.0-rnd()*13;if(!enCampo(x,z))continue;piedra(p,x,hf(x,z),z,R(.7,1.5));}
  // tablas de paso entre las tumbas
  for(let i=0;i<22;i++){const z=-1.9-i*.42,x=-1.02+.12*Math.sin(i*.7);p.box([x,hf(x,z)+.04,z],[.56,.05,.30],'duck',[0,R(-.12,.12),0]);}
  // cosas caídas: proyectiles sin explotar, ruedas, cascos, cajas, latas
  for(const [x,z,r] of [[-2.55,-4.6,.5],[4.9,-5.2,-.6],[-5.6,-8.2,.3],[2.1,-9.6,-.4]]){const y=hf(x,z);p.cyl([x,y-.1,z],[x+Math.sin(r)*.7,y+.62,z+.1],.14,'canonO',.14,12);for(let i=0;i<4;i++){const a=i*1.57;p.box([x+Math.sin(r)*.74+Math.cos(a)*.12,y+.70,z+.1+Math.sin(a)*.12],[.16,.24,.03],'canon',[0,-a,-r],.005);}for(let i=0;i<9;i++){const a=i*.7;p.rock([x+Math.cos(a)*.26,y+.03,z+Math.sin(a)*.26],[.09,.07,.08],'tierra',[i,i,0]);}}
  rueda(p,3.55,hf(3.55,-1.9)+.33,-1.95,.85,[-.35,.3,0]);rueda(p,-6.6,.3,-3.2,1,[-1.2,0,0]);
  for(const [x,z,c] of [[2.55,-2.0,'cascoV'],[-3.1,-1.35,'cascoM'],[5.2,-3.4,'cascoV'],[-1.9,-6.8,'cascoM'],[3.1,-7.4,'cascoV']])casco(p,x,hf(x,z),z,1.15,c,[.3,0,.2]);
  for(let i=0;i<26;i++){const x=R(-7,7),z=R(-9,.4);if(enCampo(x,z))lata(p,x,hf(x,z),z,1);}
  // charcos con borde de barro
  for(const [x,z,k] of [[-9,-9,1.2],[10.5,-7,1.5],[-3.3,-.55,.42],[3.9,-.15,.36],[-5.2,-5.4,.5],[6.3,-1.2,.5]]){const y=hf(x,z)+.015;p.cyl([x,y-.02,z],[x,y+.02,z],k,'agua93',k*.96,26);for(let i=0;i<16;i++){const a=i/16*6.28;p.rock([x+Math.cos(a)*k*1.04,y+.02,z+Math.sin(a)*k*1.04],[.10,.05,.09],'tierra',[i,i,0]);}}
  // carretilla con tierra azul, cruces a medio hacer, caballete y caja de herramientas
  const cx=-2.35,cz=-1.15;p.box([cx,.42,cz],[.72,.24,.52],'cuero',[0,.3,.06],.03);p.ell([cx,.55,cz],[.32,.16,.24],'tierraA');for(let i=0;i<10;i++)p.rock([cx+R(-.25,.25),.62+R(0,.08),cz+R(-.15,.15)],[.08,.06,.07],'tierraA',[i,i,0]);p.tor([cx+.42,.18,cz-.1],.16,.035,'goma');for(const s of [-.2,.2])p.cyl([cx+.3,.32,cz+s],[cx-.85,.50,cz+s+.12],.022,'post',.022,6);for(const s of [-.2,.2])p.cyl([cx-.28,.32,cz+s],[cx-.32,0,cz+s],.022,'post',.022,6);
  for(let i=0;i<5;i++){p.box([2.85+i*.05,.06+i*.075,-1.45-i*.03],[1.15,.06,.13],'cruz',[0,.25+R(-.12,.12),0]);}for(let i=0;i<3;i++)p.box([2.95+i*.11,.50,-1.75],[.10,1.05,.05],'cruz',[-.22,0,.06*i],.01);
  p.box([3.85,.13,-.85],[.46,.24,.24],'lataR',[0,-.2,0],.02);p.tor([3.85,.29,-.85],.09,.015,'aro');p.cyl([3.7,.27,-.82],[4.05,.31,-.80],.018,'cruzO');p.box([4.06,.32,-.80],[.06,.06,.16],'canonO');
  // cañones viejos rotos y árbol partido
  for(const [x,z,s] of [[-6.8,-6.4,1],[7.4,-8.6,1.15],[-11,-5.5,1.2],[8.6,-3.6,.9]]){const y=hf(x,z);p.cyl([x,y-.1,z],[x+.12*s,y+1.5*s,z],.17*s,'tree',.12*s,8);for(let i=0;i<4;i++)p.cono([x+.12*s+R(-.08,.08),y+1.45*s,z+R(-.06,.06)],.05*s,R(.2,.42)*s,'cruzO',5);p.cyl([x+.05,y+.8*s,z],[x+.65*s,y+1.25*s,z+.1],.055*s,'tree',.02*s,6);p.cyl([x+.05,y+1.05*s,z],[x-.5*s,y+1.5*s,z],.05*s,'tree',.015*s,6);}
  // alambradas con trapos y latas colgando
  for(const z of [-11.2]){const P=[];for(let i=0;i<20;i++){const x=-13+i*1.37;P.push([x,hf(x,z),z+.3*Math.sin(i*2)]);}alambre(p,P,.8);}
  for(let i=0;i<14;i++){const x=-12+i*1.8,y=hf(x,-11.2)+.42;if(i%2)lata(p,x,y-.14,-11.1,1.3);else tri(o,[x-.12,y,-11.1],[x+.12,y,-11.1],[x+R(-.1,.1),y-.35,-11.1],pick(['lonaR','lona','banB']));}
  o.fin();p.fin();}
 // un objeto personal en cada tumba (cuelga de la tumba: brota y bota con ella)
 {const L=[(o,l)=>{bota(o,-.18,.30,.35,1.2,.3);bota(o,.10,.31,.38,1.2,-.2);flor(o,-.18,.56,.35,1.1,'ama');flor(o,.10,.57,.38,1.1,'marg');},
   (o)=>{o.ell([.05,.46,.30],[.17,.17,.17],'mantel',[0,0,0],14);for(let i=0;i<6;i++){const a=i*1.05;o.ell([.05+Math.cos(a)*.12,.46+Math.sin(a)*.11,.41],[.045,.045,.03],'dark',[0,0,0],6);}},
   (o,l)=>{casco(o,.0,.33,.25,1.25,'cascoV',[.2,0,0]);vela(o,l,-.34,.18,.55,1.3);vela(o,l,.36,.17,.52,1.0);},
   (o)=>{o.ell([0,.42,.36],[.19,.17,.07],'vidrioM',[-.5,0,.5],12);o.ell([.14,.56,.28],[.13,.12,.065],'vidrioM',[-.5,0,.5],12);o.cyl([.16,.58,.28],[.46,.95,.10],.022,'cruzO',.022,6);o.box([.49,.99,.08],[.08,.13,.04],'cuero',[0,0,-.68]);o.ell([.03,.46,.43],[.05,.05,.02],'dark',[0,0,0],8);},
   (o)=>{botella(o,-.12,.32,.32,1.4,'vidrio');botella(o,.12,.31,.40,1.2,'vidrioM');taza2(o,.32,.22,.45,1.2,'lataR');},
   (o)=>{o.cyl([0,.36,.35],[0,.40,.35],.18,'canonO',.20,16);o.cyl([.18,.39,.35],[.5,.46,.35],.02,'cruzO');o.ell([-.02,.41,.35],[.09,.012,.08],'marg');o.ell([-.01,.42,.35],[.035,.02,.03],'margC');},
   (o)=>{o.cyl([0,.42,.36],[0,.42,.44],.14,'lataR',.14,18);o.cyl([0,.42,.44],[0,.42,.45],.115,'papel',.115,18);o.cyl([0,.42,.455],[.0,.50,.455],.008,'dark');o.cyl([0,.42,.455],[.055,.40,.455],.008,'dark');for(const s of [-1,1])o.ell([s*.09,.57,.40],[.05,.04,.04],'laton');},
   (o)=>{libro(o,0,.36,.38,'lataB',.2);libro(o,.02,.41,.38,'lataR',-.1);libro(o,-.01,.46,.38,'lataV',.35);},
   (o)=>{o.ell([0,.36,.32],[.20,.13,.18],'cuero');o.cyl([0,.31,.32],[0,.33,.32],.32,'cuero',.32,20);o.cyl([0,.34,.32],[0,.38,.32],.19,'dark',.19,18);},
   (o)=>{for(let i=0;i<5;i++)o.box([-.16+i*.08,.40+.02*Math.sin(i),.40],[.12,.17,.008],i%2?'papel':'mantel',[-.5,0,.4-i*.2],.002);}];
  for(let k=0;k<18;k++){const g=G['tumba'+String(k).padStart(2,'0')],nm='tumba'+String(k).padStart(2,'0'),o=OBJ(nm),l=OBJ(nm,0,{sh:0});(L[k]||((o,l)=>{vela(o,l,-.2,.28,.42,1.2);for(let i=0;i<5;i++)flor(o,-.05+i*.09,.24,.45+.04*(i%2),1.2,pick(['ama','marg','lila','azulF']));}))(o,l);
   const o2=OBJ(nm,2,{sh:0});for(let i=0;i<6;i++)flor(o2,R(-.55,.55),.10,R(.5,.85),1.0,pick(['ama','marg','lila']));for(let i=0;i<4;i++)mata(o2,pick([-1,1])*R(.55,.72),.0,R(-.5,.8),1,4);
   const keep=G[nm];o.fin(g);l.fin(g);o2.fin(g);G[nm]=keep;}}
 // ================= TRINCHERA =================
 {const o=OBJ('d_trin'),l=OBJ('d_trin_l',0,{sh:0});
  for(let k=-4;k<=4;k++){const x=k*3.05+(k<0?-.2:.2);
   if(k){o.box([x,-.52,1.92],[.95,.05,.24],'cruzO');for(const s of [-.4,.4])o.cyl([x+s,-.75,1.80],[x+s,-.54,1.98],.018,'aro');for(let i=0;i<5;i++)i%2?lata(o,x-.36+i*.18,-.495,1.92,1):botella(o,x-.36+i*.18,-.495,1.92,.85);}
   // papeles clavados: fotos y mapas (sin letras)
   for(let i=0;i<3;i++){const a=x+.95+i*.27,b=-.40-.16*(i%2);o.box([a,b,1.80],[.21,.26,.012],i%2?'papel2':'papel',[0,0,R(-.15,.15)],.002);o.ell([a,b+.10,1.815],[.014,.014,.01],'lataR',[0,0,0],5);if(i%2)o.ell([a,b-.01,1.81],[.055,.07,.006],'cuero',[0,0,0],8);else for(let j=0;j<3;j++)o.box([a,b+.03-j*.05,1.81],[.13,.012,.006],'cuero',[0,0,R(-.1,.1)],.001);}
   // farol colgado del poste, cantimplora y máscara
   const px=x-1.0;o.cyl([px,.02,1.90],[px,-.10,2.02],.012,'aro');o.cyl([px,-.12,2.02],[px,-.16,2.02],.03,'aro',.09);o.cyl([px,-.36,2.02],[px,-.40,2.02],.09,'aro',.09);for(let i=0;i<4;i++){const a=i*1.57;o.cyl([px+Math.cos(a)*.075,-.16,2.02+Math.sin(a)*.075],[px+Math.cos(a)*.075,-.37,2.02+Math.sin(a)*.075],.008,'aro');}l.cyl([px,-.35,2.02],[px,-.18,2.02],.05,'flame',.04);
   o.ell([px-.32,-.45,1.86],[.10,.12,.05],'cascoV');o.cyl([px-.32,-.33,1.86],[px-.32,-.29,1.86],.03,'aro');o.tor([px-.32,-.38,1.84],.13,.01,'cuero');
   casco(o,px-.62,-.36,1.92,.9,k%2?'cascoV':'cascoM',[1.2,0,0]);
   // en el suelo y apoyado
   caja(o,x+.2,-1.66,2.02,1.05,.1);caja(o,x+.25,-1.32,2.02,.9,-.1);o.cyl([x+.95,-1.66,2.0],[x+.75,-.55,1.84],.022,'post');o.box([x+.74,-.50,1.84],[.42,.05,.05],'canonO',[0,0,.2]);o.cyl([x-.55,-1.66,2.02],[x-.42,-.70,1.84],.02,'riflew');o.cyl([x-.42,-.70,1.84],[x-.36,-.25,1.80],.014,'rifle');
   o.cyl([x-1.5,-1.66,2.05],[x-1.5,-1.34,2.05],.15,'lataA',.18,14);o.tor([x-1.5,-1.30,2.05],.16,.01,'aro',[0,0,0]);
  }
  // cable del teléfono y cuerda con ropa tendida
  for(let i=0;i<26;i++){const x=-13+i;o.cyl([x,-.13-.05*(i%2),1.80],[x+1,-.13-.05*((i+1)%2),1.80],.008,'alamb',.008,4);}
  // sobre los sacos de delante
  const S=[[-1.45,'c'],[-1.95,'t'],[-2.6,'v'],[-3.4,'c2'],[1.45,'v'],[1.95,'b'],[2.7,'c'],[3.3,'t'],[4.2,'v'],[-4.4,'b'],[5.2,'c2'],[-5.4,'t'],[-6.4,'c'],[6.3,'v']];
  for(const [x,q] of S){const y=.42,z=1.44;q==='c'?casco(o,x,y,z,1.1,'cascoV'):q==='c2'?casco(o,x,y,z,1.1,'cascoM'):q==='t'?taza2(o,x,y,z,1.3,pick(['lataB','lataR','mantel'])):q==='b'?(botella(o,x-.1,y,z,1),lata(o,x+.12,y,z,1.1)):vela(o,l,x,y,z,1.5);}
  // saco de atrás (primer término)
  for(const [x,q] of [[-2.7,'t'],[-1.75,'c'],[-1.1,'b'],[1.0,'t'],[1.7,'l'],[2.5,'c2'],[3.3,'b'],[-3.6,'l'],[0.28,'l']]){const y=.29,z=3.98;q==='t'?taza2(o,x,y,z,1.2,'lataR'):q==='c'?casco(o,x,y,z,1.05,'cascoV'):q==='c2'?casco(o,x,y,z,1.05,'cascoM'):q==='b'?botella(o,x,y,z,.8):(libro(o,x,y+.03,z,'lataB',.3),o.box([x+.2,y+.02,z],[.10,.008,.14],'mantel',[0,.4,0],.001),o.box([x+.27,y+.025,z+.03],[.10,.008,.14],'mantel',[0,-.2,0],.001));}
  // orejas y costuras de los sacos
  for(let r=0;r<2;r++)for(let i=0;i<34;i++){const x=-13.6+i*.82+(r%2)*.4;if(Math.abs(x)<1.1)continue;for(const s of [-1,1])o.ell([x+s*.37,.17+r*.19,1.60],[.035,.05,.03],'mantel',[0,0,s*.6],5);}
  o.fin();l.fin();}
 // ropa tendida (se mueve con el viento): cuelga de una cuerda entre dos palos, a los lados
 for(const [n,x,z,c] of [['A',-4.9,.35,['lona','lonaR','banB','mantel']],['B',4.9,.35,['mantel','lona','banC','lona']]]){const o=OBJ('d_palo'+n);for(const s of [-1.1,1.1])o.cyl([x+s,-.1,z],[x+s,1.75,z],.03,'post');o.cyl([x-1.1,1.68,z],[x+1.1,1.68,z],.010,'mantel',.010,4);o.fin();const r=OBJ('d_ropa'+n,1);c.forEach((m,i)=>{const a=-.78+i*.52;if(i%2){r.box([a,-.24,0],[.34,.44,.02],m,[0,0,0],.004);for(const s of [-1,1])r.box([a+s*.21,-.11,0],[.14,.16,.02],m,[0,0,s*.4],.004);}else{for(const s of [-1,1])r.box([a+s*.09,-.27,0],[.12,.50,.02],m,[0,0,s*.06],.004);r.box([a,-.06,0],[.31,.12,.022],m,[0,0,0],.004);}for(const s of [-.1,.1])r.box([a+s,.01,.01],[.022,.07,.03],'cruz',[0,0,0],.002);});r.fin(scene,[x,1.68,z]);}

 // ================= LADERA DE LA COLINA =================
 const gr=G.colina93,HC=(x,z)=>hc(Math.hypot(x/1.12,z));
 {const o=OBJ('d_lad',1),f=OBJ('d_lad2',2,{sh:0}),l=OBJ('d_lad_l',0,{sh:0});
  // camino en zigzag con escalones y barandilla
  const Z=[[1.2,12.9],[-3.6,11.6],[3.9,10.2],[-3.4,8.9],[-4.6,7.1]];for(let i=0;i<Z.length-1;i++){const [a,b]=Z[i],[c,d]=Z[i+1],n=Math.round(Math.hypot(c-a,d-b)/.42);for(let j=0;j<=n;j++){const u=j/n,x=a+(c-a)*u,z=b+(d-b)*u;o.box([x,HC(x,z)+.10,z+.05],[.44,.12,.62],j%2?'duck':'post',[0,R(-.1,.1),0],.02);if(j%4==0){o.cyl([x,HC(x,z)-.1,z+.42],[x,HC(x,z)+.62,z+.42],.035,'cruzO',.03,6);}}o.cyl([a,HC(a,b)+.60,b+.42],[c,HC(c,d)+.60,d+.42],.016,'cuerdaD',.016,4);}
  // líneas de sacos escalonadas con refugios (puerta de madera y luz)
  for(const [r,a0,a1] of [[7.4,.60,1.02],[7.4,1.9,2.55],[9.6,.42,.86],[9.6,2.02,2.62],[11.3,.75,1.25],[11.3,1.95,2.45]]){for(let a=a0;a<a1;a+=.72/r){for(let k=0;k<2;k++){const b=a+(k%2)*.36/r,x=Math.cos(b)*r*1.12,z=Math.sin(b)*r;o.box([x,HC(x,z)+.18+k*.25,z],[.76,.28,.46],k%2?'sandbag2':'sandbag',[0,Math.PI/2-b,0],.10);}}}
  for(const [x,z,k] of [[-6.6,6.6,1.1],[6.4,6.9,1.1],[-4.9,10.1,1.2],[5.6,9.6,1.2],[-9.4,5.6,1.1],[9.6,5.2,1.1]]){const y=HC(x,z);o.box([x,y+.55*k,z],[1.35*k,1.25*k,.5*k],'cruzO',[0,0,0],.03);o.box([x,y+.48*k,z+.26*k],[.80*k,1.02*k,.06],'dark',[0,0,0],.01);for(const s of [-1,1])o.box([x+s*.50*k,y+.52*k,z+.30*k],[.16*k,1.2*k,.12],'post');o.box([x,y+1.14*k,z+.32*k],[1.5*k,.18*k,.16],'post');for(let i=0;i<4;i++)o.box([x-.6*k+i*.4*k,y+1.34*k,z+.1],[.5*k,.24*k,.6*k],i%2?'sandbag':'sandbag2',[0,0,0],.09);l.ell([x+.62*k,y+.86*k,z+.42*k],[.09*k,.12*k,.09*k],'flame');o.cyl([x+.62*k,y+.98*k,z+.42*k],[x+.62*k,y+1.1*k,z+.42*k],.05*k,'aro',.02*k);}
  // tiendas, reflectores, chimeneas, cajas
  tienda(o,-8.6,HC(-8.6,8.2),8.2,1.25,'lona');tienda(o,8.4,HC(8.4,8.4),8.4,1.25,'lonaB');tienda(o,-6.9,HC(-6.9,10.6),10.6,1.0,'lonaB');tienda(o,-2.0,HC(-2,9.0),9.0,.9,'lonaR');tienda(o,7.4,HC(7.4,11),11,1.0,'lona');
  for(const [x,z] of [[-5.6,4.9],[5.9,4.6]]){const y=HC(x,z);o.cyl([x,y,z],[x,y+.8,z],.06,'canonO');o.cyl([x,y+.95,z-.15],[x,y+1.05,z+.28],.30,'canon',.38,16);l.cyl([x,y+1.05,z+.27],[x,y+1.056,z+.30],.33,'flame',.33,16);}
  for(let i=0;i<16;i++){const a=R(.35,2.8),r=R(6.4,11.5),x=Math.cos(a)*r*1.12,z=Math.sin(a)*r;caja(o,x,HC(x,z),z,1.2,R(-.6,.6));}
  // alambre en tres vueltas
  for(const r of [9.3,12.7]){const P=[];for(let a=.22;a<2.95;a+=.17){const x=Math.cos(a)*r*1.12,z=Math.sin(a)*r;P.push([x,HC(x,z),z]);}alambre(o,P,.72);}
  // cráteres
  for(const [x,z,k] of [[-1.6,11.0,.8],[1.1,8.4,.65],[-6.2,8.6,.8],[4.3,11.6,.9],[-8,11,.8],[2.7,7.4,.5]]){const y=HC(x,z);o.ell([x,y+.03,z],[k,.10,k*.8],'tierra');o.ell([x,y+.09,z],[k*.68,.07,k*.52],'cafe2');for(let i=0;i<14;i++){const a=i/14*6.28;o.rock([x+Math.cos(a)*k,y+.07,z+Math.sin(a)*k*.8],[.14*k+.04,.10,.13],'tierra',[i,i*2,0]);}}
  for(let i=0;i<46;i++){const a=R(.1,3.04),r=R(5.6,13),x=Math.cos(a)*r*1.12,z=Math.sin(a)*r;if(Math.abs(x)<2.4&&z<9)continue;arbusto(o,x,HC(x,z)-.05,z,R(.6,1.1));}
  for(let i=0;i<22;i++){const a=pick([R(.05,.75),R(2.4,3.1)]),r=R(6,13),x=Math.cos(a)*r*1.12,z=Math.sin(a)*r;pino(o,x,HC(x,z),z,R(.9,1.5));}
  for(let i=0;i<90;i++){const a=R(.1,3.04),r=R(5.2,13.2),x=Math.cos(a)*r*1.12,z=Math.sin(a)*r;piedra(o,x,HC(x,z),z,R(1,2.4));}
  for(let i=0;i<420;i++){const a=R(.05,3.09),r=R(4.9,13.4),x=Math.cos(a)*r*1.12,z=Math.sin(a)*r;mata(f,x,HC(x,z)+.02,z,1.7,4);}
  for(let i=0;i<260;i++){const a=R(.1,3.04),r=R(5.0,13),x=Math.cos(a)*r*1.12,z=Math.sin(a)*r;flor(f,x,HC(x,z)+.03,z,r<8?1.3:2.0,pick(['ama','ama','marg','lila','azulF']));}
  // guirnaldas de banderines de lado a lado y mástiles
  const M=[[-9.6,7.6],[-5.6,8.8],[-1.0,7.4],[3.6,8.7],[8.6,7.9]].map(([x,z])=>{const y=HC(x,z);o.cyl([x,y-.1,z],[x,y+2.0,z],.045,'post');o.ell([x,y+2.05,z],[.08,.08,.08],'laton');return [x,y+1.95,z];});for(let i=0;i<M.length-1;i++)guirnalda(f,o,M[i],M[i+1],11,.55,1.7);
  o.fin(gr);f.fin(gr);l.fin(gr);}
 // ================= CIMA DEL GENERAL =================
 {const o=OBJ('d_cima'),f=OBJ('d_cima2',2,{sh:0}),l=OBJ('d_cima_l',0,{sh:0});const Y=CH;
  // delante de los sacos (el prado vacío que se veía abajo)
  for(const [x,z] of [[-2.3,5.9],[-1.2,6.6],[1.6,6.1],[2.6,6.9],[.3,7.3],[-3.2,7.0],[3.4,5.8]]){const y=HC(x,z);arbusto(o,x,y-.06,z,.42);}
  for(let i=0;i<26;i++){const x=R(-3.4,3.4),z=R(5.3,8.6);piedra(o,x,HC(x,z),z,R(.7,1.4));}
  for(let i=0;i<120;i++){const x=R(-3.8,3.8),z=R(5.2,9);flor(f,x,HC(x,z)+.02,z,1.15,pick(['ama','marg','lila','azulF','ama']));}for(let i=0;i<130;i++){const x=R(-3.8,3.8),z=R(5.1,9);mata(f,x,HC(x,z)+.02,z,1,5);}
  for(const [x,z] of [[-1.7,5.5],[.9,5.6],[2.2,5.5]]){const y=HC(x,z);for(let i=0;i<5;i++)o.cyl([x+i*.15,y+.05,z+.05*(i%2)],[x+i*.15+.03,y+.07,z+.36],.055,'laton',.055,10);}   // vainas gastadas
  casco(o,1.1,HC(1.1,7),7,1,'canon');
  // primer término de la cima: bien poblado
  for(let i=0;i<230;i++){const x=R(-2.6,2.6),z=R(6.2,10);mata(f,x,HC(x,z)+.03,z,R(.9,1.4),6);}for(let i=0;i<150;i++){const x=R(-2.6,2.6),z=R(6.2,10);flor(f,x,HC(x,z)+.05,z,1.35,pick(['ama','ama','marg','lila','azulF']));}
  for(const [x,z,k] of [[-1.5,7.6,.5],[1.2,8.0,.45],[-.2,8.9,.4],[2.1,7.2,.5],[-2.2,8.6,.5]])arbusto(o,x,HC(x,z)-.02,z,k);
  for(let i=0;i<7;i++){const x=-1.0+i*.12,z=6.9+.08*(i%2);o.cyl([x,HC(x,z)+.09,z],[x+.05,HC(x,z)+.11,z+.38],.06,'laton',.06,10);}caja(o,.75,HC(.75,6.8)+.02,6.8,1.1,.3);obus(o,.62,HC(.75,6.8)+.36,6.75,.8);obus(o,.84,HC(.75,6.8)+.36,6.8,.8);casco(o,-.55,HC(-.55,7.6)+.05,7.6,1.1,'cascoM');
  // alrededor del sillón: alfombra, gramófono, cubo con botella, macetas, cesta
  o.box([.1,Y+.015,2.75],[3.1,.02,2.1],'alfom',[0,0,0],.004);o.box([.1,Y+.026,2.75],[2.8,.012,1.8],'alfomB',[0,0,0],.003);o.box([.1,Y+.034,2.75],[2.55,.010,1.55],'alfom',[0,0,0],.003);for(let i=0;i<32;i++)for(const s of [-1,1])o.box([.1+s*1.60,Y+.02,1.75+i*.064],[.10,.01,.02],'alfomB',[0,0,0],.001);
  o.box([-1.12,Y+.36,2.1],[.52,.72,.46],'cruzO',[0,.25,0],.03);o.box([-1.12,Y+.80,2.1],[.46,.18,.40],'cuero',[0,.25,0],.02);o.cyl([-1.12,Y+.89,2.1],[-1.12,Y+.91,2.1],.19,'dark',.19,20);o.cyl([-1.12,Y+.915,2.1],[-1.12,Y+.92,2.1],.06,'lataR',.06,12);{let p=[-1.12,Y+.92,1.92],r=.03;const C=[[-1.14,Y+1.14,1.86],[-1.12,Y+1.30,1.96],[-1.06,Y+1.40,2.14]];const Rr=[.05,.10,.27];C.forEach((q,i)=>{o.cyl(p,q,r,'laton',Rr[i],14);p=q;r=Rr[i];});o.ell([-1.055,Y+1.405,2.15],[.20,.20,.05],'dark',[-.35,.4,0],14);}
  o.cyl([1.62,Y,3.25],[1.62,Y+.55,3.25],.03,'laton');o.cyl([1.62,Y+.52,3.25],[1.62,Y+.80,3.25],.13,'lataA',.17,16);botella(o,1.62,Y+.70,3.25,1.1,'vidrio');for(let i=0;i<7;i++)o.box([1.62+Math.cos(i)*.09,Y+.80,3.25+Math.sin(i)*.09],[.06,.06,.06],'cristalA',[i,i,0],.01);
  // en la mesa: pastel, tetera, azucarero
  {const o=OBJ('d_mesita');o.cyl([1.30,Y+.78,2.42],[1.30,Y+.80,2.42],.16,'loza',.16,18);o.cyl([1.30,Y+.80,2.42],[1.30,Y+.90,2.42],.12,'cafe2',.12,18);o.cyl([1.30,Y+.90,2.42],[1.30,Y+.925,2.42],.125,'marg',.125,18);o.ell([1.30,Y+.95,2.42],[.03,.03,.03],'ama');o.ell([1.18,Y+.88,2.28],[.10,.09,.10],'loza');o.cyl([1.26,Y+.88,2.28],[1.36,Y+.95,2.28],.02,'loza',.014);o.ell([1.18,Y+.98,2.28],[.02,.02,.02],'laton');o.fin(gr);}
  for(const x of [-1.75,2.2]){o.cyl([x,Y,3.55],[x,Y+.28,3.55],.13,'barro',.18,14);arbusto(o,x,Y+.22,3.55,.38,'arb2');for(let i=0;i<7;i++)flor(o,x+R(-.16,.16),Y+.36,3.62,1.1,pick(['ama','marg','lila']));}
  // pirámides de proyectiles, cajas, cubo y escobillón junto a cada cañón
  for(const [x,z] of [[-2.85,2.2],[2.95,2.2],[-4.9,1.9],[4.9,1.9]]){for(let i=0;i<4;i++)obus(o,x-.3+i*.2,Y,z,1.1);for(let i=0;i<3;i++)obus(o,x-.2+i*.2,Y,z-.2,1.1);}
  for(const [x,z] of [[-3.0,1.2],[3.0,1.1],[-5.2,.9],[5.2,.9]]){caja(o,x,Y,z,1.4,.1);caja(o,x+.1,Y+.44,z,1.2,-.15);}
  o.cyl([-2.55,Y,3.5],[-2.55,Y+.28,3.5],.13,'lataA',.16,14);o.cyl([-2.55,Y+.1,3.5],[-2.75,Y+1.25,3.2],.022,'cruzO');o.cyl([-2.77,Y+1.25,3.2],[-2.80,Y+1.45,3.15],.07,'cuero',.07,10);
  // telescopio, mapa con chinchetas, tienda grande de rayas, faroles
  o.cyl([2.75,Y+1.12,3.3],[2.75,Y+1.32,3.95],.07,'laton',.10,14);for(let i=0;i<3;i++){const a=i*2.1;o.cyl([2.75,Y+1.15,3.5],[2.75+Math.cos(a)*.38,Y,3.5+Math.sin(a)*.38],.022,'cruzO');}
  o.box([-1.95,Y+1.05,1.35],[.95,.75,.04],'papel',[-.15,.35,0],.005);for(let i=0;i<9;i++)o.ell([-2.3+i*.09,Y+.86+rnd()*.4,1.45-i*.03],[.02,.02,.02],pick(['lataR','lataB']),[0,0,0],5);for(const s of [-.4,.4])o.cyl([-1.95+s,Y,1.38],[-1.95+s,Y+1.45,1.30],.025,'cruzO');
  for(const [tx,tz,k] of [[-4.3,-1.6,1.5],[4.6,-1.7,1.6],[-.9,-2.9,1.7]]){const n=12;for(let i=0;i<n;i++){const a=i/n*6.283,b=(i+1)/n*6.283,c=i%2?'lonaR':'lonaB';const P=(q,r,h)=>[tx+Math.cos(q)*r*k,Y+h*k,tz+Math.sin(q)*r*k];tri(f,P(a,1.15,.95),P(b,1.15,.95),[tx,Y+1.95*k,tz],c);tri(f,P(a,1.05,0),P(b,1.05,0),P(a,1.05,1.0),c);tri(f,P(b,1.05,0),P(b,1.05,1.0),P(a,1.05,1.0),c);tri(f,P(a,1.17,.96),P((a+b)/2,1.19,.78),P(b,1.17,.96),i%2?'lonaB':'lonaR');}o.box([tx,Y+.42*k,tz+1.05*k],[.5*k,.84*k,.05],'dark',[0,0,0],.01);o.cyl([tx,Y+1.9*k,tz],[tx,Y+2.5*k,tz],.03,'cruzO');tri(f,[tx,Y+2.5*k,tz],[tx+.5*k,Y+2.36*k,tz],[tx,Y+2.2*k,tz],'banA');}
  const P=[[-5.4,Y+2.9,.2],[-2.6,Y+3.5,.4],[.95,Y+3.0,1.55],[3.6,Y+3.1,.3],[5.6,Y+2.7,.2]];for(const [x,y,z] of [P[0],P[3],P[4]]){o.cyl([x,Y,z],[x,y+.05,z],.035,'cruzO');l.ell([x,y-.35,z+.1],[.08,.10,.08],'flame');}{const g=OBJ('d_guir',0,{sh:0});for(let i=0;i<4;i++)guirnalda(g,g,P[i],P[i+1],12,.4,1.0);g.fin(gr);}
  for(let i=0;i<70;i++){const x=R(-5,5),z=R(-1,4.3);if(Math.abs(x)<1.9&&z>1.3)continue;mata(f,x,Y,z,.9,4);if(i%3==0)flor(f,x+.1,Y,z,1,pick(['ama','marg']));}
  const keep=[];o.fin(gr);f.fin(gr);l.fin(gr);}

 // ================= FONDOS: pueblo, molino, globo, aviones, chopos, vuelta de atrás =================
 {const o=OBJ('d_lejos',2,{sh:0}),l=OBJ('d_lejos_l',0,{sh:0});
  const casa=(x,y,z,k,c='wall')=>{o.box([x,y+1.2*k,z],[2.6*k,2.4*k,2.2*k],c);for(const s of [-1,1])o.box([x+s*.68*k,y+2.85*k,z],[1.8*k,.14*k,2.5*k],'roof',[0,0,-s*.72]);l.box([x-.6*k,y+1.4*k,z+1.12*k],[.42*k,.5*k,.05],'flame');l.box([x+.6*k,y+1.4*k,z+1.12*k],[.42*k,.5*k,.05],'flame');o.box([x,y+.6*k,z+1.12*k],[.5*k,1.1*k,.06],'cruzO');o.box([x+.7*k,y+3.4*k,z],[.3*k,.8*k,.3*k],'barroO');};
  const iglesia=(x,y,z,k)=>{casa(x,y,z,k*1.2);o.box([x-2.2*k,y+2.4*k,z],[1.5*k,4.8*k,1.5*k],'wall');o.cono([x-2.2*k,y+4.8*k,z],1.2*k,2.6*k,'roof',4);l.box([x-2.2*k,y+3.7*k,z+.77*k],[.5*k,.8*k,.05],'flame');};
  // detrás de la colina, asomando por encima (z -62..-110)
  for(const [x,z,k] of [[-13,-66,2.2],[-7,-70,2.0],[7,-68,2.1],[13,-72,2.4],[21,-70,2.0],[-21,-72,2.2],[-30,-80,2.4],[30,-82,2.4]])casa(x,hf(x,z)-.2,z,k,pick(['wall','papel2']));iglesia(1,hf(1,-74),-74,2.6);
  for(let i=0;i<64;i++){const x=-62+i*2+R(-.6,.6),z=-58-14*rnd(),k=R(2.2,4);const y=hf(x,z);if(i%3)pino(o,x,y,z,k);else{o.cyl([x,y,z],[x,y+1.6*k,z],.12*k,'tree',.08*k,6);o.ell([x,y+2.0*k,z],[.55*k,1.0*k,.5*k],pick(['arb','arb2','pino2']),[0,0,0],8);}}
  // laterales: vallas, almiares, postes de telégrafo
  for(let i=0;i<16;i++){const x=pick([-1,1])*R(15,34),z=-R(6,40),y=hf(x,z);o.ell([x,y+.55,z],[1.1,1.0,1.1],'banA' in MAT?'papel2':'lona',[0,0,0],10);o.cono([x,y+1.0,z],1.0,.9,'papel2',10);}
  for(const s of [-1,1])for(let i=0;i<9;i++){const x=s*(13.5+i*2.2),z=-8-i*5,y=hf(x,z);o.cyl([x,y,z],[x,y+3.6,z],.08,'post',.06,7);o.box([x,y+3.3,z],[1.1,.09,.09],'post');if(i<8){const X2=s*(13.5+(i+1)*2.2),Z2=-8-(i+1)*5,Y2=hf(X2,Z2);for(const q of [-.45,.45])o.cyl([x+q,y+3.35,z],[X2+q,Y2+3.35,Z2],.012,'dark',.012,4);}}
  o.fin();l.fin();
  const m=OBJ('d_molino',2,{sh:0});m.cyl([0,0,0],[0,6.4,0],1.7,'wall',1.15,14);m.cono([0,6.4,0],1.45,1.6,'roof',14);m.box([0,1.0,1.66],[.8,1.7,.1],'cruzO');for(const y of [2.8,4.6])m.box([0,y,1.45-.1*(y-2.8)],[.5,.6,.1],'dark');const mp=[-24,hf(-24,-52),-52];m.fin(scene,mp);const a=OBJ('d_aspas',2,{sh:0});for(let i=0;i<4;i++){const q=i*1.5708,c=Math.cos(q),s=Math.sin(q);a.cyl([0,0,0],[c*4,s*4,0],.09,'cruzO',.06,6);const P=(u,v)=>[c*u-s*v,s*u+c*v,.05];tri(a,P(.9,0),P(3.9,0),P(3.9,.95),'lonaB');tri(a,P(.9,0),P(3.9,.95),P(.9,.95),'lonaB');for(const u of [1.6,2.4,3.2])a.cyl(P(u,0),P(u,.95),.03,'cruzO',.03,4);}a.ell([0,0,0],[.25,.25,.3],'laton');a.fin(scene,[mp[0],mp[1]+6.2,mp[2]+1.75]);
  // nubes de bulto, bajas, para que el cielo no quede vacío (se mueven despacio)
  MAT.nube={color:0xffffff};MAT.nubeS={color:0xdfe6f0};for(const [n,x,y,z,k] of [['1',-20,27,-88,3.4],['2',13,33,-92,3.8],['3',-5,43,-96,3.6],['4',30,25,-96,3.6],['5',-38,37,-98,4]]){const c=OBJ('d_nube'+n,0,{sh:0});for(const [a,b,r] of [[-2.1,0,.7],[-1.1,.35,1.05],[.1,.6,1.3],[1.2,.3,1.0],[2.1,0,.65]]){c.ell([a*k,b*k*.8,0],[r*k,r*k*.72,r*k*.5],'nube',[0,0,0],18);c.ell([a*k,-.18*k,.05*k],[r*k*.98,.34*k,r*k*.5],'nubeS',[0,0,0],14);}c.fin(scene,[x,y,z]);}
  // globo cautivo y aviones
  const g=OBJ('d_globo',2,{sh:0});g.ell([0,0,0],[3.4,1.5,1.5],'globo',[0,0,.12],16);for(let i=0;i<5;i++)g.tor([-2.2+i*1.1,.02*i,0],1.2+.27*Math.sin((i+.5)/5*3.14),.04,'mantel',[0,Math.PI/2,0]);g.ell([-3.3,-.5,0],[.9,.7,.7],'papel2');g.box([0,-2.9,0],[.7,.55,.55],'wicker');for(const s of [-1,1])g.cyl([s*.3,-2.6,0],[s*1.1,-1.3,0],.02,'dark',.02,4);g.cyl([0,-3.1,0],[1.5,-20,0],.025,'dark',.025,4);g.fin(scene,[17,21,-60]);
  for(const [n,c] of [['1','ama'],['2','lataB']]){const v=OBJ('d_avion'+n,2,{sh:0});v.cyl([-1.5,0,0],[1.1,0,0],.12,c,.24,10);v.box([.45,.42,0],[.7,.05,4.0],'mantel');v.box([.45,-.2,0],[.7,.05,3.6],'mantel');for(const s of [-1.5,1.5])for(const q of [.2,.7])v.cyl([q,-.2,s],[q,.42,s],.02,'cruzO',.02,4);v.box([-1.4,.05,0],[.45,.04,1.1],c);v.box([-1.45,.28,0],[.4,.5,.04],c);v.ell([.05,.24,0],[.14,.14,.12],'papel');for(const s of [-.3,.3])v.cyl([.55,-.55,s],[.55,-.55,s*1.2],.17,'goma',.17,12);v.cyl([1.13,-.6,0],[1.13,.6,0],.03,'cruzO',.03,5);v.fin(scene,[0,-80,0]);}
  // la vuelta de atrás de la trinchera (se ve desde la colina)
  const t=new THREE.PlaneGeometry(260,130,90,44);t.rotateX(-Math.PI/2);t.translate(0,0,84);const p=t.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i);p.setY(i,-.06+3.6*sm(40,95,z)*(1.1+Math.sin(x*.05+1)+.4*Math.sin(x*.13)));}t.computeVertexNormals();E.boxUV(t,.2);const tm=new THREE.Mesh(t,new THREE.MeshToonMaterial({map:E.terT,color:0x9cab5c,gradientMap:E.GRAD}));tm.name='d_atras';tm.receiveShadow=true;scene.add(tm);
  const b=OBJ('d_atrasB',2),bl=OBJ('d_atrasB_l',0,{sh:0});for(const [x,z,k,c] of [[-6,8.5,1.5,'lona'],[-2.6,9.5,1.4,'lonaB'],[1.4,8.8,1.5,'lona'],[5.2,9.6,1.6,'lonaB'],[-9.5,10.5,1.5,'lona'],[9.4,9,1.5,'lona'],[-4.4,13.5,1.5,'lonaB'],[3.4,14,1.5,'lona']])tienda(b,x,.08,z,k,c);
  for(let i=0;i<30;i++){const x=R(-13,13),z=R(5.4,17);caja(b,x,.05,z,1.3,R(-1,1));}for(let i=0;i<16;i++)barril(b,R(-12,12),.05,R(6,16),1.1);
  for(let i=0;i<60;i++){const x=R(-40,40),z=R(18,56);rnd()<.5?pino(b,x,.0,z,R(1.6,3)):arbusto(b,x,0,z,R(1.4,2.6));}
  for(const [x,z,k] of [[-14,34,1.8],[-6,40,2],[5,36,1.9],[13,42,2.1],[22,34,1.8],[-24,42,2]]){b.box([x,1.2*k,z],[2.6*k,2.4*k,2.2*k],'wall');for(const s of [-1,1])b.box([x+s*.68*k,2.85*k,z],[1.8*k,.14*k,2.5*k],'roof',[0,0,-s*.72]);bl.box([x-.6*k,1.4*k,z-1.12*k],[.42*k,.5*k,.05],'flame');b.box([x+.2*k,.6*k,z-1.12*k],[.5*k,1.1*k,.06],'cruzO');}
  // cocina de campaña y camino
  b.box([-4.3,.5,7.2],[1.3,.7,.8],'canonO',[0,.2,0],.04);b.cyl([-4.7,.8,7.2],[-4.7,2.2,7.2],.09,'canonO');b.cyl([-4.1,.85,7.2],[-4.1,1.15,7.2],.28,'lataA',.30,16);for(let i=0;i<40;i++)b.box([-1+2.2*Math.sin(i*.22),.06,6+i*1.0],[1.2,.05,.62],'duck',[0,.2*Math.cos(i*.22),0]);b.fin();bl.fin();}

 // ================= TÚNEL EN CORTE =================
 {const o=OBJ('d_corte',1,{sh:0}),h=OBJ('d_corteA',2,{sh:0});
  const hueco=(x,y)=>(x>1.1&&x<2.9&&y>-5.2)||(x>1.1&&x<24.6&&y>-5.2&&y<-2.45)||(x>23.9&&x<31.9&&y>-5.2&&y<-1.2);
  const en=(x,y)=>[X0+x,y,.0];
  for(let i=0;i<520;i++){const x=R(-6,38),y=R(-9,DT(x)-.35);if(hueco(x,y)||y>DT(x)-.3)continue;const k=R(.07,.2);o.ell(en(x,y),[k*R(1,1.6),k,.05],pick(['piedraG','piedraO','tierraA','papel2','barroO']),[0,0,R(-.6,.6)],8);}
  // raíces que bajan de la hierba
  for(let i=0;i<44;i++){const x=-5+i*1.0+R(-.3,.3);if(x>1.0&&x<3)continue;let p=[x,DT(x)-.05],r=.05,n=5+Math.floor(rnd()*3);for(let j=0;j<n;j++){const q=[p[0]+R(-.16,.16),p[1]-R(.14,.26)];if(hueco(q[0],q[1]))break;o.cyl([X0+p[0],p[1],.02],[X0+q[0],q[1],.02],r,'raiz',r*.75,6);if(j>0)o.cyl([X0+q[0],q[1],.02],[X0+q[0]+pick([-1,1])*R(.12,.26),q[1]-R(.05,.16),.02],r*.5,'raiz',.008,5);p=q;r*=.75;}}
  // fósiles, vasijas, cofre, espada, engranajes, cristales
  const amon=(x,y,k)=>{for(let i=0;i<26;i++){const a=i*.42,r=k*(1-i/30);o.ell([X0+x+Math.cos(a)*r*.62,y+Math.sin(a)*r*.62,.03],[.17*k*(1.05-i/32),.17*k*(1.05-i/32),.06],i%2?'hueso':'huesoO',[0,0,0],7);}};
  amon(5.2,-1.35,.42);amon(12.6,-1.2,.38);amon(19.6,-1.5,.45);amon(23.0,-6.0,.42);amon(30.2,1.0,.55);amon(25.5,.0,.4);amon(8.6,-6.9,.4);amon(3.4,-6.3,.38);
  const vasija=(x,y,k)=>{o.ell([X0+x,y,.03],[.26*k,.28*k,.10],'barro',[0,0,.2],14);o.cyl([X0+x-.05*k,y+.24*k,.05],[X0+x-.08*k,y+.42*k,.05],.12*k,'barro',.17*k,14);o.box([X0+x,y+.03*k,.125],[.48*k,.06*k,.02],'barroO',[0,0,.2]);};vasija(9.2,-1.2,1);vasija(26.3,-6.0,1.1);vasija(28.6,2.3,1.2);vasija(16.8,-1.0,.9);
  const cofre=(x,y,k)=>{o.box([X0+x,y,.03],[.8*k,.42*k,.24],'cuero',[0,0,.08],.03);o.box([X0+x-.02*k,y+.30*k,.03],[.84*k,.22*k,.26],'cruzO',[0,0,.16],.05);for(const s of [-.3,0,.3])o.box([X0+x+s*k,y+.05*k,.16],[.07*k,.52*k,.02],'laton',[0,0,.08],.004);for(let i=0;i<16;i++)o.cyl([X0+x+R(-.35,.5)*k,y+R(.12,.28)*k-.02*i*k*.6,.14],[X0+x+R(-.35,.5)*k,y+R(.12,.28)*k-.02*i*k*.6,.17],.045*k,'oroM',.045*k,10);};cofre(6.6,-5.95,1.1);cofre(27.6,-6.2,1.1);cofre(26.3,2.9,1);
  const cris=(x,y,k)=>{for(let i=0;i<7;i++){const a=-1+i*.33+R(-.1,.1),L=k*R(.3,.6);o.cyl([X0+x+a*.12*k,y,.03],[X0+x+Math.sin(a)*L,y+Math.cos(a)*L,.06],.07*k,i%2?'cristalA':'cristalB',.05*k,6);o.cono([X0+x+Math.sin(a)*L,y+Math.cos(a)*L-.02,.06],.05*k,.1*k,i%2?'cristalA':'cristalB',6);}};cris(4.6,-7.2,1.2);cris(10.3,-6.1,1);cris(24.6,-6.5,1.2);cris(29.6,-6.4,1.2);cris(27.2,.4,1.1);cris(18.6,-5.9,1);
  amon(4.0,-1.75,.34);vasija(5.6,-2.0,.8);cofre(3.6,-.75,.8);cris(7.1,-2.2,.9);amon(10.6,-2.1,.32);cris(15.4,-2.3,.9);amon(17.0,-6.6,.4);cofre(21.0,-7.0,1);vasija(23.2,-7.2,1);
  for(const [x,y,r] of [[4.7,-.75,.5],[9.9,-.6,-.6],[13.8,-1.9,.3],[18.2,-.7,-.4],[8.2,-5.7,.4],[16.2,-6.9,-.5],[25.4,-7.2,.5],[29.0,-7.0,-.3],[2.2,-5.9,.3]]){const c=Math.cos(r)*.26,s=Math.sin(r)*.26;o.cyl([X0+x-c,y-s,.04],[X0+x+c,y+s,.04],.045,'hueso',.045,8);for(const q of [-1,1])for(const w of [-1,1])o.ell([X0+x+q*c-w*s*.22,y+q*s+w*c*.22,.05],[.075,.075,.06],'hueso',[0,0,0],8);}   // huesos
  // esqueleto de dinosaurio bajo las vías y calavera de otro en la subida
  const dino=(x,y,k,fl=1)=>{const P=(a,b)=>[X0+x+a*k*fl,y+b*k,.04];for(let i=0;i<22;i++){const u=i/21,a=-2.6+u*4.6,b=.25*Math.sin(u*3.2)+(u>.78?(u-.78)*2.6:0)-(u<.25?(.25-u)*1.4:0);o.ell(P(a,b),[.10*k*(.55+u*.6),.09*k*(.6+u*.5),.06],'hueso',[0,0,0],7);if(u>.34&&u<.74){o.cyl(P(a,b-.04),P(a+.06,b-.40),.030*k,'hueso',.022*k,5);o.cyl(P(a+.06,b-.40),P(a+.18,b-.62),.022*k,'huesoO',.014*k,5);}}for(const [a,d] of [[-.75,-.1],[.75,.1]]){o.cyl(P(a,.05),P(a+.18+d,-.55),.05*k,'hueso',.045*k,7);o.cyl(P(a+.18+d,-.55),P(a+.02+d,-1.0),.045*k,'hueso',.035*k,7);o.ell(P(a+.12+d,-1.02),[.16*k,.05*k,.06],'hueso');}
   o.ell(P(2.35,.98),[.34*k,.21*k,.09],'hueso',[0,0,.1*fl],12);o.ell(P(2.72,.90),[.24*k,.12*k,.08],'hueso',[0,0,-.1*fl],10);o.ell(P(2.55,.72),[.30*k,.07*k,.07],'huesoO',[0,0,.12*fl],8);o.ell(P(2.28,1.03),[.075*k,.075*k,.10],'dark');for(let i=0;i<6;i++)o.cono([P(2.45+i*.08,.80)[0],y+.74*k,.08],.022*k,.07*k,'nieve',4);};dino(13.4,-5.75,.72);dino(26.6,1.35,.66,-1);
  for(const [x,y] of [[7.9,-1.6],[14.6,-1.5],[21.6,-.6]]){o.tor([X0+x,y,.05],.2,.05,'laton');for(let i=0;i<8;i++){const a=i*.785;o.box([X0+x+Math.cos(a)*.26,y+Math.sin(a)*.26,.05],[.09,.09,.06],'laton',[0,0,a],.01);}}
  for(const [x,y,r] of [[11.0,-1.6,.6],[20.8,-6.0,-.5],[29.2,2.9,.7]]){o.box([X0+x,y,.05],[1.0,.09,.04],'lataA',[0,0,r],.01);o.box([X0+x-.42*Math.cos(r),y-.42*Math.sin(r),.06],[.08,.34,.06],'laton',[0,0,r],.01);o.box([X0+x-.58*Math.cos(r),y-.58*Math.sin(r),.05],[.26,.07,.06],'cuero',[0,0,r],.01);}
  for(const [x,y] of [[-1.2,-1.4],[-2.4,-3.2],[-1.0,-4.6],[17.6,-1.9],[22.4,.6]]){bota(o,X0+x,y,.02,1.5,.8);}
  o.fin();
  // arriba: hierba, flores, vallas, cementerio detrás, árboles
  for(let i=0;i<420;i++){const x=R(-7,37),z=-rnd()*rnd()*12-.05;if(x>1.2&&x<2.8&&z>-1.3)continue;mata(h,X0+x,DT(x)*(1-.55*sm(-6,-30,z))+.03,z,1.1,5);}
  for(let i=0;i<230;i++){const x=R(-7,37),z=-rnd()*rnd()*11-.05;if(x>1.2&&x<2.8&&z>-1.3)continue;flor(h,X0+x,DT(x)*(1-.55*sm(-6,-30,z))+.03,z,1.3,pick(['ama','ama','marg','lila','azulF']));}
  for(let i=0;i<26;i++){const x=R(-10,40),z=-R(8,22),y=DT(x)*(1-.55*sm(-6,-30,z));i%2?pino(h,X0+x,y,z,R(1,1.8)):arbusto(h,X0+x,y,z,R(.8,1.5));}
  h.fin();
  let q=0;for(const [x,z] of [[-2.2,-4.2],[0.2,-5.0],[5.4,-4.4],[7.6,-5.2],[-4.6,-5.4],[3.0,-7.0],[9.8,-4.6],[12.2,-5.4],[-1.2,-7.6],[6.2,-7.8]]){const nm='d_ct'+q,c=cruz(nm,NOM[q++],1.05);c.position.set(X0+x,DT(x)+.02,z-.8);c.rotation.z=R(-.08,.08);const mo=OBJ('d_cm'+q);monton(mo,X0+x,z,1,'tierraA');mo.fin();}
  // dentro de la galería
  const i1=OBJ('d_gal'),il=OBJ('d_gal_l',0,{sh:0});for(let k=0;k<8;k++){const x=X0+4.4+k*2.45,z=-2.42;
   if(k%2){i1.box([x,-3.55,z+.05],[1.1,.05,.26],'cruzO');for(let i=0;i<6;i++)i%2?lata(i1,x-.42+i*.17,-3.52,z+.05,1.1):botella(i1,x-.42+i*.17,-3.52,z+.05,.95);caja(i1,x-.2,-4.84,z+.16,1.1,0);caja(i1,x-.1,-4.49,z+.14,.9,.2);taza2(i1,x+.05,-4.19,z+.18,1.3,'lataR');}
   else{for(const s of [-.3,.05]){i1.cyl([x+s,-4.8,z+.1],[x+s+.25,-3.6,z+.02],.024,'post');}i1.box([x+.0,-3.60,z+.03],[.5,.06,.06],'canonO',[0,0,.25]);i1.box([x+.31,-3.52,z+.03],[.22,.28,.03],'lataA',[0,0,-.2]);casco(i1,x+.7,-3.55,z+.08,1,'cascoV',[1.2,0,0]);casco(i1,x+1.05,-3.50,z+.08,1,'cascoM',[1.2,0,0]);
    i1.box([x+.75,-4.5,z+.2],[.75,.34,.5],'cuero',[0,0,0],.03);for(let i=0;i<12;i++)i1.rock([x+.75+R(-.3,.3),-4.30+R(0,.12),z+.2+R(-.18,.18)],[.10,.08,.09],'tierraA',[i,i,0]);i1.cyl([x+.5,-4.74,z+.48],[x+.5,-4.74,z+.52],.11,'goma',.11,12);i1.cyl([x+1.0,-4.74,z+.48],[x+1.0,-4.74,z+.52],.11,'goma',.11,12);}
   for(let i=0;i<3;i++){i1.box([x+1.35+i*.24,-3.45-.1*(i%2),z-.10],[.19,.25,.012],i%2?'papel2':'papel',[0,0,R(-.15,.15)],.002);i1.ell([x+1.35+i*.24,-3.36-.1*(i%2),z-.085],[.013,.013,.01],'lataR',[0,0,0],5);}}
  for(let i=0;i<30;i++){const x=X0+2.8+i*.72;if(x>X0+24)break;i1.cyl([x,-2.95-.06*(i%2),-2.3],[x+.72,-2.95-.06*((i+1)%2),-2.3],.010,'alamb',.010,4);if(i%3==0)il.ell([x,-3.06,-2.28],[.045,.06,.045],i%2?'flame':'flame',[0,0,0],8);}
  for(let i=0;i<34;i++){const x=X0+3+i*.63;if(x>X0+24)break;i1.cyl([x,-2.76,R(-2.2,-.3)],[x+R(-.1,.1),-2.76-R(.12,.4),R(-1.6,-.6)],.016,'raiz',.004,5);}
  for(let i=0;i<90;i++){const x=X0+R(2.7,31),z=pick([R(-2.5,-1.7),R(-.45,-.1)]);i1.rock([x,-4.84,z],[R(.04,.10),R(.03,.07),R(.04,.09)],pick(['tierraA','piedraG','tierra']),[rnd()*3,rnd()*3,0]);}
  // cámara de la pólvora: cuerdas, sacos, herramientas y cadenas
  for(const x of [27.5,31.0]){for(let i=0;i<7;i++)i1.box([X0+x+(i%3)*.12,-4.7+Math.floor(i/3)*.24,-2.25+(i%2)*.1],[.6,.26,.4],i%2?'sandbag':'sandbag2',[0,.1*i,0],.09);}
  for(const x of [26.5,28.5,30.4]){for(let i=0;i<9;i++)i1.tor([X0+x,-1.72-i*.09,-1.7],.05,.014,'aro',[0,i%2?1.57:0,0]);i1.tor([X0+x,-2.62,-1.7],.12,.03,'canonO');}
  i1.fin();il.fin();
  // arriba, junto al sillón del corte
  const c=OBJ('d_arribaT');const Y=4.6;arbusto(c,X0+25.0,Y-.1,-1.6,.8);c.cyl([X0+26.0,Y,-1.9],[X0+26.0,Y+.28,-1.9],.13,'barro',.18,14);arbusto(c,X0+26.0,Y+.24,-1.9,.4,'arb2');for(let i=0;i<5;i++)obus(c,X0+30.3+i*.2,Y,-1.4,1.2);caja(c,X0+31.4,Y-.02,-1.9,1.5,.1);tienda(c,X0+32.4,Y-.1,-5.5,2.0,'lonaR');tienda(c,X0+24.4,Y-.2,-6.0,2.0,'lonaB');c.box([X0+27.6,Y+.012,-1.0],[3.6,.02,1.7],'alfom',[0,0,0],.004);c.box([X0+27.6,Y+.024,-1.0],[3.3,.012,1.45],'alfomB',[0,0,0],.003);c.box([X0+27.6,Y+.032,-1.0],[3.1,.01,1.25],'alfom',[0,0,0],.003);botella(c,X0+27.24,Y+.78,-.95,1.1,'vidrio');c.cyl([X0+26.78,Y+.78,-1.0],[X0+26.78,Y+.88,-1.0],.10,'cafe2',.10,16);c.cyl([X0+26.78,Y+.88,-1.0],[X0+26.78,Y+.90,-1.0],.105,'marg',.105,16);c.ell([X0+26.78,Y+.93,-1.0],[.03,.03,.03],'ama');
  c.box([X0+29.3,Y+.35,-1.1],[.5,.7,.45],'cruzO',[0,-.3,0],.03);c.cyl([X0+29.3,Y+.71,-1.1],[X0+29.3,Y+.73,-1.1],.18,'dark',.18,18);c.cyl([X0+29.3,Y+.75,-1.25],[X0+29.25,Y+1.1,-1.25],.03,'laton',.08,12);c.cyl([X0+29.25,Y+1.1,-1.25],[X0+29.05,Y+1.32,-1.0],.08,'laton',.28,16);const cf=OBJ('d_arribaT2',2,{sh:0});guirnalda(cf,c,[X0+24.4,Y+3.6,-6],[X0+29.2,Y+3.0,-1.8],12,.5,1.1);guirnalda(cf,c,[X0+29.2,Y+3.0,-1.8],[X0+32.6,Y+3.4,-5.5],9,.4,1.1);cf.fin();c.fin();}

 // ================= DESPUÉS DE LA EXPLOSIÓN (prefijo «crater»: solo se ve al final) =================
 {const cl=(src,name,pos,rot,k=1)=>{const c=G[src].clone();c.traverse(o=>{o.name=name;o.visible=true;});c.position.set(...pos);c.rotation.set(...rot);c.scale.setScalar(k);const w=new THREE.Group();w.name=name;w.add(c);scene.add(w);G[name]=w;};
  cl('canon1','craterA',[-3.9,.55,-4.6],[1.15,.5,.25]);cl('canon2','craterB',[4.0,.45,-6.6],[-2.7,.4,.35]);cl('cama0','craterC',[2.7,.55,-3.9],[.5,-.5,.75]);cl('canon3','craterD',[-7.2,.6,-8.6],[2.0,-.6,.2]);cl('cama1','craterE',[-6.4,2.2,-6.2],[.3,.9,-.5]);
  const o=OBJ('craterF');for(const [x,z,k] of [[2.05,-1.75,1],[-2.45,-1.9,.8],[-1.95,-5.2,1],[5.2,-3.2,1.1]])rueda(o,x,.32*k,z,.9*k,[-.3,R(-.6,.6),0]);for(let i=0;i<60;i++){const x=R(-7,7),z=R(-9,.4);if(Math.abs(x)<.8&&z>-1.3)continue;o.rock([x,.06,z],[R(.08,.26),R(.06,.18),R(.08,.22)],pick(['tierra','tierraA','piedraG']),[rnd()*3,rnd()*3,0]);}for(let i=0;i<26;i++){const x=R(-6,6),z=R(-8,-1.6);o.box([x,.12+R(0,.2),z],[R(.4,1.1),.05,.12],pick(['duck','cruzO','plank']),[R(-.3,.3),rnd()*3,R(-.6,.6)]);}casco(o,1.55,.02,.35,1.2,'canon',[.4,0,.3]);obus(o,2.3,.05,-.7,1.2);
  const f=OBJ('craterG',0);const n=12,sx=2.9,sy=1.4,sz=-2.4;for(let i=0;i<n;i++){const a=i/n*6.283,b=(i+1)/n*6.283;tri(f,[sx,sy-.95,sz],[sx+Math.cos(a)*1.1,sy-.2+.2*Math.sin(a*3),sz+Math.sin(a)*1.1],[sx+Math.cos(b)*1.1,sy-.2+.2*Math.sin(b*3),sz+Math.sin(b)*1.1],i%2?'lonaR':'lonaB');}f.cyl([sx,sy-1.0,sz],[sx-.4,sy+1.0,sz+.2],.03,'mantel');f.fin();o.fin();}

 // ================= PLAYA =================
 {const o=OBJ('d_playa'),f=OBJ('d_playa2',2,{sh:0}),s0=OBJ('d_playa3',0);const S=(x,z)=>-1.1*sm(-6.5,-15,z)+.03;
  const sombri=(x,z,a,b,k=1,inc=.12)=>{o.cyl([X1+x,0,z],[X1+x+inc*2.4*k,2.3*k,z],.03*k,'mantel');for(let i=0;i<10;i++){const p=i/10*6.283,q=(i+1)/10*6.283,cx=X1+x+inc*2.4*k;tri(s0,[cx,2.55*k,z],[cx+Math.cos(q)*1.2*k,2.05*k,z+Math.sin(q)*1.2*k],[cx+Math.cos(p)*1.2*k,2.05*k,z+Math.sin(p)*1.2*k],i%2?a:b);tri(s0,[cx+Math.cos(p)*1.2*k,2.05*k,z+Math.sin(p)*1.2*k],[cx+Math.cos(q)*1.2*k,2.05*k,z+Math.sin(q)*1.2*k],[cx+Math.cos((p+q)/2)*1.22*k,1.9*k,z+Math.sin((p+q)/2)*1.22*k],i%2?b:a);}};
  const toalla=(x,z,r,a,b)=>{o.box([X1+x,.05,z],[.85,.03,1.7],a,[0,r,0],.005);for(let i=0;i<5;i++){const u=-.64+i*.32;o.box([X1+x+Math.sin(r)*u,.068,z+Math.cos(r)*u],[.85,.012,.10],b,[0,r,0],.002);}};
  sombri(-1.75,-2.9,'plastY','espu',.95);toalla(-1.6,-2.0,.25,'plastY','espu');sombri(4.4,-3.4,'plastR','espu',1);toalla(4.3,-2.3,-.2,'plastR','espu');sombri(-5.6,-4.6,'plastR','plastY',1);sombri(7.4,-5.2,'plastB','plastY',1);sombri(1.2,-5.4,'palm','espu',.95,-.1);toalla(1.35,-4.7,.1,'palm','espu');toalla(6.9,-4.0,.4,'lila','espu');sombri(-8.8,-3.6,'plastB','espu',1.1);
  // pelota, nevera, radio, chanclas, cubo y moldes, tabla de surf, flotador
  o.ell([X1+2.55,.22,-1.15],[.22,.22,.22],'espu',[0,0,0],16);for(let i=0;i<3;i++)o.ell([X1+2.55,.22,-1.15],[.226,.226,.075],['plastR','plastB','plastY'][i],[0,i*1.05,.3],14);
  o.box([X1-1.2,.20,-2.6],[.5,.34,.34],'plastB',[0,.3,0],.03);o.box([X1-1.2,.39,-2.6],[.53,.07,.37],'espu',[0,.3,0],.02);botella(o,X1-.85,.04,-2.5,1,'vidrioM');
  o.box([X1-1.95,.18,-1.05],[.46,.26,.14],'plastR',[0,.25,0],.03);for(const s of [-.12,.12])o.cyl([X1-1.95+s,.18,-.97],[X1-1.95+s,.18,-.955],.07,'dark',.07,14);o.cyl([X1-1.78,.30,-1.05],[X1-1.62,.66,-1.05],.008,'lataA');
  for(const [x,z,r] of [[1.95,.75,.3],[2.15,.72,.2],[-1.35,1.55,-.4],[-1.18,1.62,-.3]]){o.box([X1+x,.045,z],[.10,.03,.24],'plastB',[0,r,0],.012);o.tor([X1+x,.07,z-.04],.045,.012,'plastY',[1.2,0,0]);}
  o.cyl([X1-.62,.02,1.15],[X1-.62,.26,1.15],.11,'plastR',.14,14);o.tor([X1-.62,.27,1.15],.13,.010,'espu');for(const [x,z,c] of [[-.28,1.25,'plastY'],[-.05,1.42,'plastB']]){for(let i=0;i<5;i++){const a=i*1.257;o.ell([X1+x+Math.cos(a)*.07,.06,z+Math.sin(a)*.07],[.06,.035,.035],c,[0,-a,0],7);}}
  for(const [x,z,c] of [[5.4,-4.6,'plastY'],[5.9,-4.7,'plastB'],[-4.2,-5.2,'plastR']]){const g=new THREE.SphereGeometry(1,14,10);g.scale(.24,1.15,.05);g.translate(X1+x,1.05,z);o.put(g,c);o.box([X1+x,1.05,z+.05],[.05,2.0,.02],'espu');}
  o.tor([X1+3.25,.10,.35],.30,.10,'plastR',[1.5708,0,0]);for(let i=0;i<4;i++){const a=i*1.57+.5;o.tor([X1+3.25+Math.cos(a)*.30,.10,.35+Math.sin(a)*.30],.105,.022,'espu',[0,-a,0]);}
  // castillo con banderas junto al niño
  const cx=X1-2.3,cz=.15;o.box([cx,.22,cz],[.8,.42,.62],'arenaH',[0,.1,0],.02);for(const [a,b] of [[-.42,-.32],[.42,-.32],[-.42,.32],[.42,.32]]){o.cyl([cx+a,0,cz+b],[cx+a,.56,cz+b],.15,'arenaH',.14,14);for(let i=0;i<6;i++){const q=i*1.047;o.box([cx+a+Math.cos(q)*.12,.60,cz+b+Math.sin(q)*.12],[.06,.09,.06],'arenaH',[0,-q,0],.005);}o.cyl([cx+a,.56,cz+b],[cx+a,.95,cz+b],.008,'cruzO');tri(s0,[cx+a,.95,cz+b],[cx+a+.18,.89,cz+b],[cx+a,.82,cz+b],pick(['plastR','plastY','plastB']));}o.box([cx,.16,cz+.33],[.18,.26,.03],'dark',[0,0,0],.01);for(let i=0;i<9;i++)o.ell([cx-.35+i*.09,.40,cz+.33],[.025,.02,.015],'espu',[0,0,0],5);
  // conchas, estrellas, algas, piedras y pisadas en la arena de delante
  for(let i=0;i<90;i++){const x=R(-5,7),z=R(-5,3.2);if(x>-.7&&x<2.3&&z>-1&&z<.9)continue;const c=pick(['espu','marg','corona2','papel2','lila']);f.ell([X1+x,.045,z],[.055,.03,.045],c,[0,rnd()*3,0],7);for(let j=0;j<3;j++)f.box([X1+x-.02+j*.02,.075,z],[.006,.006,.07],'cuero',[0,R(-.3,.3),0],.001);}
  for(const [x,z,k] of [[.35,2.0,1],[2.6,1.5,1.2],[-1.9,2.3,1.1],[1.5,2.9,.9],[4.1,-.8,1.2]]){for(let i=0;i<5;i++){const a=i*1.257;o.cyl([X1+x,.05,z],[X1+x+Math.cos(a)*.15*k,.04,z+Math.sin(a)*.15*k],.045*k,'corona2',.012*k,7);}o.ell([X1+x,.06,z],[.05*k,.03*k,.05*k],'plastR');}
  for(let i=0;i<34;i++){const u=i*.32,x=-3.2+u+.1*Math.sin(i),z=1.35+.35*Math.sin(u*.8)+(i%2)*.16;if(Math.abs(x-.2)>.2||1)f.ell([X1+x,.035,z],[.085,.012,.045],'arenaH',[0,.2,0],8);}
  for(let i=0;i<26;i++){const x=R(-6,8),z=R(-5.8,-4.2);for(let j=0;j<4;j++)f.cyl([X1+x+j*.03,.03,z],[X1+x+R(-.12,.12),.05+R(0,.10),z+R(-.1,.1)],.012,'palm',.004,4);}
  for(let i=0;i<40;i++){const x=R(-6,8),z=R(-5,3);if(x>-.7&&x<2.3&&z>-1&&z<.9)continue;f.ell([X1+x,.03,z],[.05,.02,.04],pick(['espu','papel2']),[0,rnd()*3,0],7);}
  for(let i=0;i<70;i++){const x=R(-3,4.5),z=R(1.1,4.2);f.ell([X1+x,.04,z],[.06,.035,.05],pick(['espu','marg','corona2','lila','papel2']),[0,rnd()*3,0],7);}
  for(const [x,z,r] of [[-.9,2.5,.5],[1.9,2.1,-.7],[.7,3.1,.2]]){o.box([X1+x,.05,z],[.34,.035,.09],'plastB',[0,r,0],.01);o.box([X1+x+.24*Math.cos(r),.05,z-.24*Math.sin(r)],[.17,.035,.16],'plastR',[0,r,0],.02);}
  for(let j=0;j<3;j++){const a=X1-.6+j*1.5,z=2.7+.4*(j%2);for(let i=0;i<16;i++){const q=i*.5,r=.05+i*.017;f.ell([a+Math.cos(q)*r,.034,z+Math.sin(q)*r*.8],[.028,.010,.028],'arenaH',[0,0,0],6);}}
  // olas, boyas, isla con palmeras, faro, velas, casetas y cometas
  const m=OBJ('d_playaM',0,{sh:0});for(let r=0;r<7;r++)for(let i=0;i<18;i++){const x=-60+i*7+(r%2)*3.4+R(-1,1),z=-17-r*r*2.2;m.box([X1+x,-.50,z],[R(1.4,3.6)*(1+r*.18),.03,.16+r*.05],r%2?'espu':'marB',[0,R(-.05,.05),0],.01);}m.fin();
  for(let i=0;i<16;i++){const x=-16+i*2.2;o.ell([X1+x,-.38,-16.5],[.22,.22,.22],i%2?'plastR':'espu',[0,0,0],10);o.cyl([X1+x,-.42,-16.5],[X1+x+2.2,-.42,-16.5],.03,'mantel',.03,4);}
  const palmera=(x,y,z,k)=>{let p=[X1+x,y,z];for(let i=0;i<6;i++){const q=[p[0]+.13*k*(1-i*.1),p[1]+.62*k,z];o.cyl(p,q,(.16-i*.012)*k,'palmT',(.14-i*.012)*k,8);p=q;}for(let i=0;i<9;i++){const a=i/9*6.283;let q=p;for(let j=1;j<=4;j++){const u=j/4,n=[p[0]+Math.cos(a)*1.7*k*u,p[1]+(.55*u-1.15*u*u)*k,z+Math.sin(a)*1.7*k*u];o.cyl(q,n,(.17-.03*j)*k,'palm',(.14-.03*j)*k,5);q=n;}}for(let i=0;i<3;i++)o.ell([p[0]+Math.cos(i*2)*.18*k,p[1]-.12*k,z+Math.sin(i*2)*.18*k],[.13*k,.13*k,.13*k],'cafe2',[0,0,0],8);};
  palmera(-4.3,0,-4.0,1);palmera(-6.6,0,-2.6,1.15);palmera(8.4,0,-4.2,1.1);palmera(6.0,0,-6.0,.95);
  o.ell([X1+30,-1.2,-90],[17,4.4,8],'arb',[0,0,0],16);o.ell([X1+22,-1.0,-88],[9,3,6],'arb2',[0,0,0],14);palmera(24,1.4,-86,3.2);palmera(29,2.6,-86,3.6);o.cyl([X1+36,2.0,-88],[X1+36,13,-88],1.5,'espu',1.0,14);for(const y of [4,8])o.cyl([X1+36,y,-88],[X1+36,y+2,-88],1.42-.045*(y-2),'plastR',1.33-.045*(y-2),14);o.cyl([X1+36,13,-88],[X1+36,14.6,-88],.8,'margC',.8,12);o.cono([X1+36,14.6,-88],1.3,1.5,'plastR',12);
  for(const [x,z,k,c] of [[-6,-70,2,'plastY'],[6,-95,2.8,'plastR'],[-32,-85,2.6,'espu'],[13,-55,1.5,'espu']]){o.box([X1+x,-.1,z],[4*k,.7*k,1.2*k],'cruzO',[0,0,0],.2);o.cyl([X1+x,.2,z],[X1+x,5*k,z],.08*k,'cruzO');tri(s0,[X1+x+.15*k,.7*k,z],[X1+x+2.1*k,.8*k,z],[X1+x+.15*k,4.8*k,z],c);tri(s0,[X1+x-.15*k,.8*k,z],[X1+x-.15*k,4.4*k,z],[X1+x-1.6*k,.9*k,z],'espu');}
  for(let i=0;i<4;i++){const x=X1+9.6+i*1.5,z=-5.5-.6*i;for(let j=0;j<5;j++)o.box([x-.5+j*.25,.95,z],[.25,1.9,1.1],j%2?'espu':['plastR','plastB','plastY','palm'][i],[0,0,0],.004);o.cono([x,1.9,z],.95,.7,['plastR','plastB','plastY','palm'][i],4);}
  s0.fin();o.fin();f.fin();
  for(const [n,x,y,z,a,b] of [['1',-2.6,5.6,-14,'plastR','plastY'],['2',5.0,6.6,-20,'plastB','espu'],['3',1.0,8.0,-26,'lila','plastY']]){const c=OBJ('d_cometa'+n,2,{sh:0});tri(c,[0,.8,0],[.55,.15,0],[0,-.8,0],a);tri(c,[0,.8,0],[0,-.8,0],[-.55,.15,0],b);let p=[0,-.8,0];for(let i=0;i<6;i++){const q=[.18*(i%2?1:-1),-1.1-i*.3,0];c.cyl(p,q,.012,'mantel',.012,4);c.box(q,[.22,.09,.02],i%2?a:b,[0,0,.4],.004);p=q;}c.cyl([0,0,0],[2.4,-y*.9,4],.006,'mantel',.006,3);c.fin(scene,[X1+x,y,z]);}}
}
