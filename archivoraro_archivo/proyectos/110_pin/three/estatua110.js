// estatua110.js — LA ESTATUA DE ORO DEL RICO (la de su fuente): él mismo con tupé, papada, bigote, barriga, capa de armiño, copa en alto y la otra mano en la cadera. Devuelve un grupo; y 0 = base del pedestal.
//   La figura es UNA escultura tallada en estatua110_talla.mjs y guardada en estatua110_malla.js. La copa y el pedestal son tornos. ALT = alto del pedestal.
import {M} from './estatua110_malla.js';
const ALT=.26;
export function estatua({T3}){
 const G=new T3.Group(),PI=Math.PI,H1=[-.555,1.60,.13];G.name='estatua';
 const b=Uint8Array.from(atob(M.b),c=>c.charCodeAt(0)),[nx,ny,nz]=M.n,V=new Int32Array(nx*ny*nz).fill(-1),P=[],N=[],C=[],I=[],CE=[],MA=[],S=x=>{x=Math.min(1,x/.85);return x*x*(3-2*x);};let c=-1;
 for(let q=0;q<b.length;q+=10){c+=b[q]+256*b[q+1];if(!b[q+2])continue;const i=c%nx,j=(c/nx|0)%ny,k=c/(nx*ny)|0,w=.30+.70*S(b[q+9]/255);V[c]=CE.length;CE.push([i,j,k]);MA.push(b[q+2]);P.push(M.o[0]+(i+b[q+3]/255)*M.paso,M.o[1]+(j+b[q+4]/255)*M.paso,M.o[2]+(k+b[q+5]/255)*M.paso);N.push(b[q+6]/127.5-1,b[q+7]/127.5-1,b[q+8]/127.5-1);C.push(w,w*(.86+.14*w),w*(.60+.40*w));}
 const at=(i,j,k)=>i<0||j<0||k<0?-1:V[i+nx*(j+ny*k)],cu=(a,b,c,d,f)=>{if(a<0||b<0||c<0||d<0)return;f?I.push(a,b,c,a,c,d):I.push(a,c,b,a,d,c);};
 CE.forEach(([i,j,k],q)=>{const m=MA[q],o=m&1;if(o!==(m>>1&1))cu(at(i,j-1,k-1),at(i,j,k-1),q,at(i,j-1,k),o);if(o!==(m>>2&1))cu(at(i-1,j,k-1),at(i-1,j,k),q,at(i,j,k-1),o);if(o!==(m>>4&1))cu(at(i-1,j-1,k),at(i,j-1,k),q,at(i-1,j,k),o);});
 const g=new T3.BufferGeometry();g.setAttribute('position',new T3.Float32BufferAttribute(P,3));g.setAttribute('normal',new T3.Float32BufferAttribute(N,3));g.setAttribute('color',new T3.Float32BufferAttribute(C,3));g.setIndex(I);
 // ---------- materiales: el mismo oro del trono
 const ph=o=>new T3.MeshPhysicalMaterial(o),oro=ph({color:'#ffc23c',vertexColors:true,metalness:.74,roughness:.19,clearcoat:.6,clearcoatRoughness:.08,envMapIntensity:1.9,emissive:'#7a4a00',emissiveIntensity:.20}),oroC=ph({color:'#ffd766',metalness:.70,roughness:.14,clearcoat:.8,clearcoatRoughness:.05,envMapIntensity:1.8,emissive:'#7a4d00',emissiveIntensity:.40,side:T3.DoubleSide}),mar=ph({color:'#fbf7f2',roughness:.28,clearcoat:.6,clearcoatRoughness:.15});
 const add=(ge,m,p,r)=>{const q=new T3.Mesh(ge,m);if(p)q.position.set(...p);if(r)q.rotation.set(...r);q.castShadow=q.receiveShadow=true;q.name='estatua';G.add(q);return q;},tor=(L,n=64)=>new T3.LatheGeometry(new T3.SplineCurve(L.map(([x,y])=>new T3.Vector2(x,y))).getPoints(L.length*8),n);
 add(g,oro,[0,ALT,0]);
 // copa: pie, tallo con nudo y cuenco abierto
 add(tor([[.004,-.125],[.085,-.122],[.088,-.112],[.030,-.092],[.016,-.050],[.016,.050],[.034,.075],[.020,.098],[.060,.118],[.108,.175],[.122,.255],[.126,.325],[.120,.328],[.112,.255],[.095,.185],[.040,.135],[.002,.130]],56),oroC,[H1[0]+.006,H1[1]+ALT+.005,H1[2]+.052],[.10,0,.16]);
 // pedestal corto: tambor de mármol con molduras y dos aros de oro
 add(new T3.LatheGeometry([[0,-.40],[.40,-.40],[.40,-.02],[.56,0],[.585,.03],[.565,.06],[.515,.085],[.500,.16],[.520,.185],[.560,.205],[.565,.235],[.545,.258],[0,ALT]].map(p=>new T3.Vector2(...p)),72),mar);
 for(const [r,y,k] of [[.508,.095,.018],[.560,.220,.020]]){const t=new T3.TorusGeometry(r,k,14,88);t.rotateX(PI/2);add(t,oroC,[0,y,0]);}
 return G;
}
