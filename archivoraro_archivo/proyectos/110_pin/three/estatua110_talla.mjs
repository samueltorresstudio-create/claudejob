// estatua110_talla.mjs — TALLA la estatua del rico: volúmenes fundidos entre sí (campo de distancias) convertidos en una sola malla lisa, con los rasgos tallados. Tarda ~30 s, por eso se hace una vez y se guarda en estatua110_malla.js.
//   Para cambiarla: tocar aquí y  node estatua110_talla.mjs TALLER/node_modules/three/build/three.module.js   (y pintar ESTATUA de boc110.py)
//   Cada vértice de la malla: salto de celda (2 bytes), esquinas de dentro (1), sitio en la celda (3), normal (3), hueco/sombra (1).
import fs from 'fs';import path from 'path';import {fileURLToPath,pathToFileURL} from 'url';
const T3=await import(pathToFileURL(path.resolve(process.argv[2])).href),PASO=.0075;
const PI=Math.PI,{abs,min,max,hypot,sin,cos,atan2,sqrt}=Math,cl=(x,a=0,b=1)=>max(a,min(b,x)),S=(a,b,x)=>{const t=cl((x-a)/(b-a));return t*t*(3-2*t);},mz=(a,b,t)=>a+(b-a)*t;
 const u=(a,b,k)=>{const h=max(k-abs(a-b),0)/k;return min(a,b)-h*h*k*.25;},res=(a,b,k)=>-u(-a,b,k);   // unir / restar con canto blando
 const el=(x,y,z,a,b,c,p,q,r)=>{x-=a;y-=b;z-=c;const k0=sqrt(x*x/p/p+y*y/q/q+z*z/r/r),k1=sqrt(x*x/p/p/p/p+y*y/q/q/q/q+z*z/r/r/r/r);return k1<1e-6?-min(p,q,r):k0*(k0-1)/k1;};
 const cap=(x,y,z,A,B,ra,rb)=>{const bx=B[0]-A[0],by=B[1]-A[1],bz=B[2]-A[2],px=x-A[0],py=y-A[1],pz=z-A[2],h=cl((px*bx+py*by+pz*bz)/(bx*bx+by*by+bz*bz));return hypot(px-bx*h,py-by*h,pz-bz*h)-(ra+(rb-ra)*h);};
 // tira: curva de grosor variable; se guarda con su esfera para saltársela de lejos
 const tira=(P,R,n=14)=>{const c=new T3.CatmullRomCurve3(P.map(p=>new T3.Vector3(...p)),false,'centripetal'),Q=[];for(let i=0;i<=n;i++){const t=i/n,q=c.getPoint(t),f=t*(R.length-1),a=min(R.length-2,Math.floor(f));Q.push([q.x,q.y,q.z,mz(R[a],R[a+1],f-a)]);}
  let cx=0,cy=0,cz=0;for(const q of Q){cx+=q[0]/Q.length;cy+=q[1]/Q.length;cz+=q[2]/Q.length;}const rr=max(...Q.map(q=>hypot(q[0]-cx,q[1]-cy,q[2]-cz)+q[3]));
  return (x,y,z)=>{const e=hypot(x-cx,y-cy,z-cz)-rr;if(e>.12)return e;let d=9;for(let i=0;i<n;i++)d=min(d,cap(x,y,z,Q[i],Q[i+1],Q[i][3],Q[i+1][3]));return d;};};
 // ---------- cabeza: cráneo, carrillos anchos y papada
 const cara=(x,y,z)=>{let d=u(el(x,y,z,0,1.60,0,.275,.29,.25),el(x,y,z,0,1.425,.015,.325,.235,.262),.10);return u(d,el(x,y,z,0,1.235,.075,.262,.090,.190),.085);};
 const cuerpo=(x,y,z)=>{let d=u(el(x,y,z,0,.80,.045,.345,.31,.295),el(x,y,z,0,1.05,0,.275,.20,.205),.14);d=max(d,.555-y);return d;};
 const pega=(f,x,y,z=.6)=>{for(let i=0;i<60;i++){const d=f(x,y,z);if(d<.0008)break;z-=d*.8;}return z;};
 const enC=(x,y,o=0)=>[x,y,pega(cara,x,y)+o],enB=(x,y,o=0)=>[x,y,pega(cuerpo,x,y)+o];
 const OJO=.118,oz=pega(cara,OJO,1.555),pzN=pega(cara,0,1.51)+.022;
 const cejas=[-1,1].map(s=>tira([enC(s*.205,1.668,.004),enC(s*.13,1.708,.010),enC(s*.055,1.684,.012)],[.010,.026,.020])),
  bigote=[-1,1].map(s=>tira([enC(s*.004,1.452,.026),enC(s*.070,1.436,.024),enC(s*.128,1.440,.016),enC(s*.172,1.466,.010)],[.024,.032,.021,.008])),
  parp=[-1,1].map(s=>tira([enC(s*(OJO-.082),1.566,.012),enC(s*OJO,1.590,.038),enC(s*(OJO+.082),1.566,.006)],[.012,.026,.012])),
  boca=tira([enC(-.095,1.375,.004),enC(-.02,1.348,.006),enC(.07,1.365,.004),enC(.125,1.410,.004)],[.010,.017,.016,.012]),labio=tira([enC(-.05,1.318,-.004),enC(.02,1.312,-.002),enC(.075,1.325,-.004)],[.010,.020,.010]),
  mof=[-1,1].map(s=>tira([enC(s*.215,1.465,.002),enC(s*.232,1.405,.002),enC(s*.205,1.350,.002)],[.004,.010,.004]));
 // ---------- tupé: mechones gordos que cruzan de un lado al otro, el de delante el más alto
 // abanico de mechones que nace en la sien izquierda, sube y cruza la cabeza; w = 0 el flequillo … 1 la nuca
 const MECH=[...Array(9)].map((_,i)=>{const w=i/8,al=[1.800,1.875,1.950,2.005,2.015,1.985,1.930,1.855,1.76][i],z=[.196,.200,.150,.085,.015,-.060,-.130,-.195,-.245][i],r=[.036,.046,.054,.060,.062,.064,.066,.066,.062][i],zz=k=>z*k;
  return tira([[-.292,1.565-.02*w,mz(.085,-.12,w)],[-.300,mz(1.665,1.70,min(1,w*2)),mz(.165,-.17,w)],[-.235,al-.050,zz(.96)],[-.08,al,zz(1.10)],[.09,al-.045,zz(1.10)],[.215,al-.120,zz(.92)],[.298,1.660,mz(.10,-.15,w)],[.300,1.555-.02*w,mz(.06,-.12,w)]],[r*.35,r*.75,r*1.05,r*1.1,r,r*.85,r*.62,r*.30],42);});
 const pelo=(x,y,z)=>{let d=el(x,y,z,0,1.69,-.03,.292,.255,.250);d=max(d,1.745-y-(.10-z)*.75-(z<0?.0:0),1.47-y);for(const m of MECH)d=u(d,m(x,y,z),.010);return d;};
 const cabeza=(x,y,z)=>{let d=cara(x,y,z);for(const s of [-1,1]){let o=el(x,y,z,s*.338,1.485,-.005,.046,.088,.060);o=res(o,el(x,y,z,s*.372,1.49,.030,.026,.052,.034),.012);d=u(d,o,.020);
   d=res(d,el(x,y,z,s*OJO,1.555,oz+.035,.090,.068,.045),.030);d=u(d,el(x,y,z,s*OJO,1.550,oz-.002,.074,.060,.042),.012);}   // ojo: cuenca y globo
  for(const s of [-1,1])d=res(d,el(x,y,z,s*OJO-.010,1.545,oz+.046,.027,.028,.024),.010);   // pupila hundida
  for(const f of parp)d=u(d,f(x,y,z),.012);for(const f of cejas)d=u(d,f(x,y,z),.012);for(const f of mof)d=res(d,f(x,y,z),.014);
  d=u(d,el(x,y,z,0,1.515,pzN,.046,.050,.050),.022);d=res(d,boca(x,y,z),.012);d=u(d,labio(x,y,z),.018);for(const f of bigote)d=u(d,f(x,y,z),.014);return u(d,pelo(x,y,z),.018);};
 // ---------- chaqueta: abertura, botones, solapas, medalla y bolsillos
 const BOT=[.70,.80,.90].flatMap(y=>[-1,1].map(s=>enB(s*.078,y,.002))),MED=enB(0,1.005,.022),cad=[-1,1].map(s=>tira([[s*.17,1.17,.13],enB(s*.115,1.09,.016),MED],[.016,.016,.016],12)),
  raya=tira([enB(0,.60,.006),enB(0,.76,.006),enB(0,.95,.006)],[.009,.009,.009],10),bols=[-1,1].map(s=>tira([enB(s*.155,.715,.004),enB(s*.245,.728,.004)],[.016,.016],4)),fald=[-1,1].map(s=>tira([enB(0,.60,.004),enB(s*.05,.555,.004)],[.010,.022],4));
 const EU=[tira([...Array(8)].map((_,i)=>{const a=.75+i/7*4.8;return [MED[0]+.004+.026*cos(a),MED[1]-.05+.030*sin(a),MED[2]+.026];}),[.007,.007],12),...[-.007,.009].map(o=>tira([[MED[0]-.038,MED[1]-.05+o,MED[2]+.026],[MED[0]+.010,MED[1]-.05+o,MED[2]+.026]],[.0055,.0055],2))];
 // ---------- armiño: rollo gordo de borlas alrededor de los hombros hasta el pecho
 const ARM=[];for(const s of [-1,1]){const c=new T3.CatmullRomCurve3([[0,1.13,-.25],[s*.20,1.14,-.19],[s*.325,1.115,-.02],[s*.285,1.075,.15],enB(s*.195,.985,.012),enB(s*.165,.885,.016)].map(p=>new T3.Vector3(...p))),n=9;for(let i=s>0?0:1;i<=n;i++){const p=c.getPointAt(i/n);ARM.push([p.x,p.y,p.z,.076+.010*sin(i*2.4)]);}}
 // ---------- capa: paño que cae por detrás, con pliegues que se abren hacia abajo y ribete de armiño en los dos cantos
 const CR=(y,a)=>{const t=S(1.16,.06,y);return [mz(.285,.485,t)+.034*S(1.05,.35,y)*sin(a*7.5)+.012*S(.9,.3,y)*sin(a*13+1),mz(.80,.74,t)];},AM=1.72;   // a = ángulo desde la espalda
 const capa=(x,y,z)=>{if(y>1.24||z>.42)return .1+max(y-1.24,z-.42,0);const [,e]=CR(y,0),zz=z/e,a=atan2(x,-zz),r=hypot(x,zz),[R]=CR(y,a);return max((abs(r-R)-.020)*.62,y-1.17,.045-y,(abs(a)-AM)*r*.8);};
 const RIB=[-1,1].map(s=>tira([1.05,.85,.65,.45,.25,.075].map(y=>{const [R,e]=CR(y,s*AM);return [R*sin(s*AM),y,-R*cos(AM)*e];}),[.026,.033,.035,.037,.039,.036],22));
 // ---------- brazos, piernas y zapatos
 const H1=[-.555,1.60,.13],H2=[.350,.775,.165],br1=tira([[-.235,1.075,.02],[-.40,1.10,.06],[-.505,1.215,.095],[-.548,1.50,.125]],[.088,.086,.076,.055],26),br2=tira([[.235,1.075,.02],[.42,1.01,.0],[.565,.885,.0],[.50,.805,.07],[.415,.775,.145]],[.088,.084,.074,.060,.052],28);
 const pu1=tira([[-.545,1.475,.122],[-.550,1.515,.126]],[.070,.070],2),pu2=tira([[.460,.787,.105],[.428,.778,.135]],[.066,.066],2);
 const D1=[0,1,2,3].map(i=>tira([[-.612,1.560+i*.030,.135],[-.598,1.560+i*.030,.195],[-.545,1.562+i*.030,.212],[-.500,1.564+i*.030,.185]],[.017,.019,.019,.016],7)),pul1=tira([[-.505,1.575,.09],[-.488,1.630,.120],[-.510,1.662,.165]],[.022,.021,.017],6);
 const D2=[0,1,2,3].map(i=>{const y=.812-i*.033;return tira([[.372,y,.175],enB(.300,y-.006,.008),enB(.232+abs(i-1.2)*.010,y-.020,.006)],[.020,.021,.016],7);});
 const pier=[-1,1].map(s=>tira([[s*.135,.62,.03],[s*.160,.36,.045],[s*.172,.135,.02]],[.108,.074,.070],8));
 const total=(x,y,z)=>{let d=9;
  if(y>1.08)d=cabeza(x,y,z);
  if(y<1.32){let b=cuerpo(x,y,z);b=res(b,raya(x,y,z),.012);for(const f of fald)b=res(b,f(x,y,z),.010);for(const f of bols)b=u(b,f(x,y,z),.012);for(const q of BOT)b=u(b,el(x,y,z,q[0],q[1],q[2],.025,.025,.018),.010);
   for(const f of cad)b=u(b,f(x,y,z),.012);{const a=el(x,y,z,MED[0],MED[1]-.05,MED[2]+.004,.066,.066,.020),o=hypot(hypot(x-MED[0],y-MED[1]+.05)-.058,z-MED[2]-.010)-.010;b=u(b,u(a,o,.01),.012);if(a<.06)for(const f of EU)b=u(b,f(x,y,z),.006);}
   if(y<.75){for(const f of pier)b=u(b,f(x,y,z),.030);for(const s of [-1,1])b=u(b,u(el(x,y,z,s*.190,.052,.135,.088,.074,.125),el(x,y,z,s*.176,.055,.015,.080,.078,.095),.05),.012);b=max(b,-y);}
   d=u(d,b,.018);let k=capa(x,y,z);for(const f of RIB)k=u(k,f(x,y,z)-.0035*sin(y*70),.016);d=u(d,k,.014);let a=9;if(y>.75)for(const q of ARM){const e=hypot(x-q[0],y-q[1],z-q[2])-q[3];a=u(a,e,.022);}d=u(d,a,.010);}
  if(x<-.15&&y>.95){let a=br1(x,y,z);a=u(a,pu1(x,y,z),.010);a=u(a,el(x,y,z,H1[0],H1[1]+.005,H1[2],.056,.070,.050),.016);for(const f of D1)a=u(a,f(x,y,z),.013);a=u(a,pul1(x,y,z),.012);d=u(d,a,.014);}
  if(x>.12&&y<1.3){let a=br2(x,y,z);a=u(a,pu2(x,y,z),.010);a=u(a,el(x,y,z,H2[0]+.018,H2[1]-.005,H2[2]+.005,.052,.064,.042),.016);for(const f of D2)a=u(a,f(x,y,z),.013);d=u(d,a,.012);}
  return d;};
 // ---------- de campo a malla (surface nets, solo cerca de la superficie)
 const M=[-.74,-.02,-.58],nx=Math.ceil(1.46/PASO/8)*8,ny=Math.ceil(2.12/PASO/8)*8,nz=Math.ceil(1.06/PASO/8)*8,NX=nx+1,NY=ny+1,NZ=nz+1,id=(i,j,k)=>i+NX*(j+NY*k),D=new Float32Array(NX*NY*NZ).fill(NaN),VI=new Int32Array(NX*NY*NZ).fill(-1),B=[],dg=PASO*4*1.733*1.25+.012;
 for(let k=0;k<nz;k+=8)for(let j=0;j<ny;j+=8)for(let i=0;i<nx;i+=8)if(abs(total(M[0]+(i+4)*PASO,M[1]+(j+4)*PASO,M[2]+(k+4)*PASO))<dg)B.push([i,j,k]);
 for(const [a,b,c] of B)for(let k=c;k<=c+8;k++)for(let j=b;j<=b+8;j++)for(let i=a;i<=a+8;i++){const q=id(i,j,k);if(D[q]!==D[q])D[q]=total(M[0]+i*PASO,M[1]+j*PASO,M[2]+k*PASO);}
 const O=[],e=.0055,ED=[];for(let a=0;a<8;a++)for(const b of [1,2,4])if(!(a&b))ED.push([a,a|b]);const by=v=>Math.round(cl(v)*255);let ant=-1,n0=0;
 for(let k=0;k<nz;k++)for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const v=[];let s=0,mas=0,mal=0;for(let q=0;q<8;q++){const d=D[id(i+(q&1),j+(q>>1&1),k+(q>>2&1))];if(d!==d){mal=1;break;}v.push(d);if(d<0){s++;mas|=1<<q;}}if(mal||!s||s===8)continue;
  let x=0,y=0,z=0,n=0;for(const [p,q] of ED)if((v[p]<0)!==(v[q]<0)){const t=v[p]/(v[p]-v[q]);x+=mz(p&1,q&1,t);y+=mz(p>>1&1,q>>1&1,t);z+=mz(p>>2&1,q>>2&1,t);n++;}x=M[0]+(i+x/n)*PASO;y=M[1]+(j+y/n)*PASO;z=M[2]+(k+z/n)*PASO;
  const d=total(x,y,z);let gx=total(x+e,y,z)-total(x-e,y,z),gy=total(x,y+e,z)-total(x,y-e,z),gz=total(x,y,z+e)-total(x,y,z-e);const l=hypot(gx,gy,gz)||1,m=cl(d/(l/(2*e)||1),-PASO*.5,PASO*.5);gx/=l;gy/=l;gz/=l;x-=gx*m;y-=gy*m;z-=gz*m;
  const ao=cl(.5*total(x+gx*.022,y+gy*.022,z+gz*.022)/.022+.5*total(x+gx*.075,y+gy*.075,z+gz*.075)/.075),c=i+nx*(j+ny*k);let sal=c-ant;ant=c;while(sal>65534){O.push(255,255,0,0,0,0,0,0,0,0);sal-=65535;}
  O.push(sal&255,sal>>8,mas,by((x-M[0])/PASO-i),by((y-M[1])/PASO-j),by((z-M[2])/PASO-k),by(gx/2+.5),by(gy/2+.5),by(gz/2+.5),by(ao));n0++;}
 fs.writeFileSync(path.join(path.dirname(fileURLToPath(import.meta.url)),'estatua110_malla.js'),`// malla de la estatua: la escribe estatua110_talla.mjs, no tocar a mano\nexport const M={paso:${PASO},o:${JSON.stringify(M)},n:[${nx},${ny},${nz}],b:'${Buffer.from(O).toString('base64')}'};\n`);
 console.log(n0,'vértices',(O.length*4/3/1e6).toFixed(2),'MB');
