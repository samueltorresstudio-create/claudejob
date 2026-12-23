// escenario91b.js — lo que falta para el vídeo entero: coche con retrovisor grande, carretera, camión que viene por detrás (en x=600) y el frasco de colonia.
export function construirB({OBJ,THREE,scene,G,MAT,GRAD,tex,inkM}){
 let s=9;const rnd=()=>(s=(s*16807)%2147483647)/2147483647;const X0=600;
 Object.assign(MAT,{asfalto:{color:0x74706a},raya:{color:0xf2ead2},campoV:{color:0x9fae62},campoV2:{color:0xb9b66c},chopo:{color:0x7f9a4a},chopo2:{color:0x94aa58},capo:{color:0x2f5d62},capoO:{color:0x23474b},cuerno:{color:0x4a3526},tapiz:{color:0xb89468},camR:{color:0xb5402c},camO:{color:0x7d2a1e},faro:{color:0xfff4c4,emissive:0xffe08a,emissiveIntensity:1.1},goma:{color:0x2c2928},esfera:{color:0xf2ead2}});
 // carretera: se repite cada 24 m y se desplaza
 {const o=OBJ('carretera',2,{sh:0});for(let k=-7;k<8;k++){const z=k*24;o.box([0,-.06,z],[7.4,.1,24.02],'asfalto',[0,0,0],.002);for(const x of [-3.5,3.5])o.box([x,-.0,z],[.14,.02,24.02],'raya',[0,0,0],.002);for(let j=0;j<4;j++)o.box([1.9-1.9*1,-.0,z-9+j*6],[.16,.02,2.6],'raya',[0,0,0],.002);
   for(const sd of [-1,1]){o.box([sd*30,-.12,z],[52.6,.12,24.02],sd>0?'campoV':'campoV2',[0,0,0],.002);for(let j=0;j<2;j++){const x=sd*(6.2+((j*7+k*0+3)%5)*.5),zz=z-8+j*12;o.cyl([x,0,zz],[x,1.6,zz],.13,'post').ell([x,3.6,zz],[.85,2.7,.85],j%2?'chopo':'chopo2');}
    for(let j=0;j<6;j++)o.cyl([sd*4.6,0,z-10+j*4],[sd*4.6,.8,z-10+j*4],.06,'blanco');o.ell([sd*17,.6,z+3],[2.2,1.5,2.0],'chopo');}}
  o.fin(scene,[X0,0,0]);}
 {const o=OBJ('colinasC',0,{sh:0});for(const [x,z,r,h] of [[-90,-190,60,24],[20,-230,80,30],[110,-180,60,22],[-80,200,70,26],[60,220,80,30]])o.ell([x,-1,z],[r,h,r*.6],x>0?'colina':'colina2',[0,0,0],24);o.fin(scene,[X0,0,0]);}
 // coche antiguo por dentro (mirando hacia -z). Retrovisor grande arriba en el centro
 {const o=OBJ('coche');o.box([0,.86,-.72],[1.7,.34,.34],'cuerno',[.15,0,0],.06).box([0,1.03,-.80],[1.74,.06,.42],'tapiz',[0,0,0],.03).box([0,.92,-1.75],[1.35,.2,1.6],'capo',[.03,0,0],.09).box([0,1.03,-1.75],[.12,.05,1.5],'cromo',[.03,0,0],.02).ell([0,1.12,-2.5],[.05,.1,.05],'cromo');
  for(const k of [-1,1]){o.cyl([k*.86,.95,-.95],[k*.74,1.74,-.55],.05,'capoO').box([k*.92,.7,.4],[.1,.62,2.4],'capo',[0,0,0],.05).box([k*.90,1.0,.4],[.14,.07,2.4],'tapiz',[0,0,0],.03).cyl([k*.74,1.74,-.55],[k*.74,1.76,1.6],.05,'capoO').ell([k*.7,.98,-2.42],[.15,.15,.15],'faro');}
  o.cyl([-.76,1.74,-.55],[.76,1.74,-.55],.05,'capoO').box([0,1.80,.5],[1.6,.06,2.2],'tapiz',[0,0,0],.03);
  for(const [x,r] of [[.02,.09],[.24,.07],[.42,.07]])o.cyl([x,.88,-.545],[x,.89,-.525],r,'cromo',r,20).cyl([x,.888,-.53],[x,.893,-.515],r*.82,'esfera',r*.82,20).box([x+.02,.90,-.512],[.008,r*.9,.004],'camR',[0,0,.6],.001);
  o.box([.45,.62,.1],[.62,.2,.6],'cuero',[0,0,0],.07).box([.45,.98,.42],[.6,.62,.16],'cuero',[-.12,0,0],.07);
  o.cyl([0,1.74,-.52],[0,1.6,-.46],.02,'cromo').box([0,1.50,-.44],[.66,.27,.05],'cromoO',[0,0,0],.05);o.fin(scene,[X0,0,0]);
  const v=OBJ('volante');v.tor([0,0,0],.23,.022,'cuerno').cyl([-.21,0,0],[.21,0,0],.016,'cromo').cyl([0,0,0],[0,-.2,0],.016,'cromo').ell([0,0,.01],[.055,.055,.03],'cromo');v.fin(scene,[X0-.42,1.02,-.42]);}
 // camión que se nos echa encima (mira hacia -z)
 {const o=OBJ('camion');o.box([0,1.15,.9],[2.0,1.1,1.8],'camR',[0,0,0],.16).box([0,1.2,-.04],[1.3,1.0,.14],'cromo',[0,0,0],.05);for(let i=0;i<8;i++)o.box([-.52+i*.149,1.2,-.13],[.05,.86,.05],'goma',[0,0,0],.01);
  o.box([0,2.25,2.3],[2.3,1.5,1.5],'camR',[0,0,0],.14).box([0,2.35,1.53],[1.9,.75,.06],'vidrio',[0,0,0],.05).box([0,2.35,1.49],[.07,.78,.05],'camO',[0,0,0],.01).box([0,3.06,2.2],[2.5,.16,1.9],'camO',[0,0,0],.05).box([0,.5,-.2],[2.5,.24,.2],'cromo',[0,0,0],.06);
  for(const k of [-1,1]){o.ell([k*.92,1.2,-.1],[.3,.3,.18],'cromo').ell([k*.92,1.2,-.2],[.235,.235,.13],'faro').cyl([k*1.05,.5,.9],[k*1.35,.5,.9],.52,'goma',.52,20).box([k*1.15,1.06,.8],[.5,.12,1.6],'camO',[0,0,0],.05).cyl([k*1.32,.5,.9],[k*1.38,.5,.9],.2,'cromo',.2,14);}
  o.box([0,2.2,6.2],[2.7,2.6,6],'canvas',[0,0,0],.2);o.fin(scene,[X0,-60,0]);}
 // frasco de colonia grande (tocador): lo revienta la primera bala
 {const o=OBJ('frascoG');o.box([0,.15,0],[.2,.3,.13],'frA',[0,0,0],.04).box([0,.33,0],[.13,.07,.1],'frA',[0,0,0],.02).cyl([0,.35,0],[0,.42,0],.045,'cobre').ell([0,.46,0],[.05,.045,.05],'cobre').box([0,.15,.07],[.13,.15,.012],'papelC',[0,0,0],.004);o.fin(scene,[-.92,-50,.5]);}
}
