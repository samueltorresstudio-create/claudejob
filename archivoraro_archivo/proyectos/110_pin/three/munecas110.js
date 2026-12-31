// munecas110.js — LA MANSIÓN SE ABRE COMO UNA CASA DE MUÑECAS (estado.munecas 0..1). Con 0 no existe: se ve la mansión de siempre. La primera vez que pasa de 0 se corta la mansión:
//   dos hojas (fachada con ventanas, media puerta, balcón y columnas) que giran sobre las esquinas, x 9 y x 22, y el cuerpo con tejado. Dentro: abajo la cocina de la nevera de oro (se trae el grupo G.cocina), arriba el dormitorio.
//   COCINA = sitio del grupo de la cocina; un punto de la cocina de E10 [x,y,z] pasa a [x-60+15.5, y+.26, z-9.75].
export const COCINA=[15.5,.26,-9.75],GIRO=112;
export function munecas({T3,scene,G,OBJ,MAT,cal}){
 const S=(a,b,x)=>{const t=Math.max(0,Math.min(1,(x-a)/(b-a)));return t*t*(3-2*t);},X0=9,X1=22,XM=15.5,ZF=-3.2,ZC=ZF-.22,YB=.256,YT=9.83;let R=null;
 // corta triángulos sin índice (posición, normal y uv seguidas) por el plano k*eje < k*v; devuelve [dentro, fuera]
 const corta=(T,w,e,v)=>{const A=[],B=[],n=w*3;for(let i=0;i<T.length;i+=n){const P=[0,1,2].map(j=>T.slice(i+j*w,i+j*w+w)),d=P.map(p=>p[e]-v);if(d.every(q=>q<=1e-6)){A.push(...P[0],...P[1],...P[2]);continue;}if(d.every(q=>q>=-1e-6)){B.push(...P[0],...P[1],...P[2]);continue;}
   const a=[],b=[];for(let j=0;j<3;j++){const k=(j+1)%3;if(d[j]<=0)a.push(P[j]);if(d[j]>=0)b.push(P[j]);if(d[j]*d[k]<0){const t=d[j]/(d[j]-d[k]),q=P[j].map((c,m)=>c+(P[k][m]-c)*t);a.push(q);b.push(q);}}
   for(const [L,O] of [[a,A],[b,B]])for(let j=1;j<L.length-1;j++)O.push(...L[0],...L[j],...L[j+1]);}return [A,B];};
 const haz=()=>{R=new T3.Group();R.name='munecas';scene.add(R);const hoja=[X0,X1].map(x=>{const q=new T3.Group(),d=new T3.Group();q.name='munecas';q.position.set(x,0,ZF);d.position.set(-x,0,-ZF);q.add(d);R.add(q);return [q,d];}),cue=new T3.Group();R.add(cue);
  for(const gr of [G.mansion,G.baranda])gr.children.forEach(m=>{const g=m.geometry,p=g.attributes.position,n=g.attributes.normal,u=g.attributes.uv,w=u?8:6,T=[];for(let i=0;i<p.count;i++){T.push(p.getX(i),p.getY(i),p.getZ(i),n.getX(i),n.getY(i),n.getZ(i));if(u)T.push(u.getX(i),u.getY(i));}
   const pon=(t,par)=>{if(!t.length)return;const h=new T3.BufferGeometry(),N=t.length/w,P=new Float32Array(N*3),Q=new Float32Array(N*3),U=u&&new Float32Array(N*2);for(let i=0;i<N;i++){for(let k=0;k<3;k++){P[i*3+k]=t[i*w+k];Q[i*3+k]=t[i*w+3+k];}if(u){U[i*2]=t[i*w+6];U[i*2+1]=t[i*w+7];}}h.setAttribute('position',new T3.BufferAttribute(P,3));h.setAttribute('normal',new T3.BufferAttribute(Q,3));if(u)h.setAttribute('uv',new T3.BufferAttribute(U,2));const q=new T3.Mesh(h,m.material);q.name='munecas';q.castShadow=q.receiveShadow=true;par.add(q);};
   const [bajo,a1]=corta(T,w,1,YB),[a2,alto]=corta(a1,w,1,YT),[fondo,fre]=corta(a2,w,2,ZC);pon(bajo,cue);pon(alto,cue);pon(fondo,cue);
   // la columna del medio va entera con la hoja derecha: por delante de la pared se corta en x 15,1
   const [pared,vuelo]=corta(fre,w,2,ZF+1.2);for(const [t,x] of [[pared,XM],[vuelo,XM-.42]]){const [i,d]=corta(t,w,0,x);pon(i,hoja[0][1]);pon(d,hoja[1][1]);}});
  Object.assign(MAT,{muI:{map:cal('#ffe9c8','#f2d3a4')},muD:{map:cal('#8fd0f5','#74bdea')},muC:{color:0x7a3fd0}});
  // el grueso de cada hoja, por dentro, y el relleno del balcón (si no, se vería hueco por el corte)
  hoja.forEach(([,d],i)=>{const a=i?XM+.004:X0+.02,b=i?X1-.02:XM-.004,o=OBJ('munecasH',2);o.caja([(a+b)/2,(YB+YT)/2,ZC+.09],[b-a,YT-YB-.02,.20],'muI');const c=i?XM-.40:X0-.2,e=i?X1+.2:XM-.44;o.box([(c+e)/2,4.72,ZF+1.75],[e-c,.26,2.6],'bla');o.fin(null,d);});
  // la caja de la casa vista por el corte: costados, suelo entre pisos, techo y zócalo
  const o=OBJ('munecasC',2);for(const s of [-1,1]){o.caja([XM+s*5.90,2.48,-8.3],[1.16,4.46,9.74],'bla');o.caja([XM+s*5.86,7.32,-8.3],[1.24,5.06,9.74],'muD');o.caja([XM+s*5.90,7.32,ZC-.04],[1.16,5.06,.03],'bla');}o.caja([XM,4.86,-8.3],[12.9,.34,9.76],'bla');o.caja([XM,9.80,-8.3],[12.9,.30,9.74],'bla');o.caja([XM,.13,-8.3],[12.9,.24,9.7],'blaS');
  o.caja([XM,9.90,ZF-.06],[13.02,.18,.18],'bla');   // remate: tapa la tira de pared morada que queda sobre el corte
  // dormitorio de arriba: pared, suelo de madera, cama morada con cabecero de oro y una lámpara
  o.caja([XM,7.35,-11.0],[10.6,4.7,.2],'muD');o.caja([XM,5.05,-7.3],[10.5,.05,7.6],'pos1');o.box([XM+1.6,5.50,-8.6],[3.0,.55,3.9],'bla',undefined,.12);o.box([XM+1.6,5.72,-8.1],[3.1,.42,3.0],'muC',undefined,.14);for(const s of [-1,1])o.box([XM+1.6+s*.72,5.92,-10.0],[1.15,.32,.7],'bla',undefined,.14);o.box([XM+1.6,6.30,-10.72],[3.3,2.3,.22],'oro6',undefined,.10);for(const s of [-1,0,1])o.ell([XM+1.6+s*1.3,7.55+(s?0:.18),-10.72],[.20,.20,.20],'oro7');
  o.cyl([XM-3.0,5.07,-9.2],[XM-3.0,7.0,-9.2],.05,'oro7',.05,12);o.torno([[.62,0],[.60,.02],[.34,.62],[.32,.62]],[XM-3.0,6.75,-9.2],'am1',[0,0,0],28);o.cyl([XM-3.0,5.07,-9.2],[XM-3.0,5.14,-9.2],.34,'oro6',.30,24);o.fin(null,cue);
  R.userData.hoja=hoja;};
 // el árbol de detrás (9.6, -13) mete la copa en la mansión: con la casa abierta se quita
 let AR=null;const arbol=on=>{if(!AR){if(!on)return;AR=[];scene.traverse(q=>{if(q.isInstancedMesh&&q.name.startsWith('arbol')){const m=new T3.Matrix4();for(let i=0;i<q.count;i++){q.getMatrixAt(i,m);if(Math.abs(m.elements[12]-9.6)<.01&&Math.abs(m.elements[14]+13)<.01)AR.push([q,i,m.clone()]);}}});}const c=new T3.Matrix4().makeScale(0,0,0);for(const [q,i,m] of AR){q.setMatrixAt(i,on?c:m);q.instanceMatrix.needsUpdate=true;}};
 const M={pon(s,cam){const u=Math.max(0,Math.min(1,s.munecas||0)),on=u>1e-4;if(on&&!R)haz();if(R)R.visible=on;G.mansion.visible=G.baranda.visible=!on;arbol(on);G.escaP.rotation.y=-GIRO*u*Math.PI/180;G.bojP.rotation.y=-Math.max(0,GIRO*u-45)*Math.PI/180;G.cocina.position.set(...(on?COCINA:[60,0,0]));if(!on)return 0;const a=GIRO*u*Math.PI/180;R.userData.hoja[0][0].rotation.y=-a;R.userData.hoja[1][0].rotation.y=a;G.cocina.visible=true;
   return cam?.5*S(3.5,-2.2,cam.position.z)*S(.3,.8,u):0;},   // devuelve la luz cálida de dentro según lo que haya entrado la cámara
  luz(s){const u=s.munecas||0;return u>.02?[{p:[11.4,3.3,-5.6],c:'#ffe2b0',i:5*S(.02,.5,u),d:10},{p:[12.2,7.4,-6.0],c:'#fff0d8',i:4*S(.02,.5,u),d:9}]:[];}};
 return M;
}
