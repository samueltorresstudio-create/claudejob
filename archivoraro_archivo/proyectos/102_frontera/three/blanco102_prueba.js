// PRUEBA: estilo «papel blanco y tinta». window.PB: 0 nada · 1 cara blanca · 2 + tinta gorda y ropa lisa
{const _p=PJ82;PJ82=ch=>{let s=_p(ch);const B=ch.pb??window.PB??0;if(!B||ch.svg)return s;const id=ch.id||ch.who;
 // cara de papel: blanca, con una sombra suave a un lado
 s=s.replace(new RegExp(`(<radialGradient id="${id}H"[^>]*>)[\\s\\S]*?</radialGradient>`),'<radialGradient id="'+id+'H" gradientUnits="userSpaceOnUse" cx="535" cy="710" r="470"><stop offset="0" stop-color="#ffffff"/><stop offset=".66" stop-color="#ffffff"/><stop offset=".86" stop-color="#ece9f1"/><stop offset="1" stop-color="#cdc8d8"/></radialGradient>');
 s=s.replace(new RegExp(`(<radialGradient id="${id}V3h"[^>]*>)[\\s\\S]*?</radialGradient>`),'$1<stop offset="0" stop-opacity="0"/></radialGradient>');
 s=s.replace(new RegExp(`(<linearGradient id="${id}Ksk"[^>]*>)[\\s\\S]*?</linearGradient>`),'$1<stop offset="0" stop-opacity="0"/></linearGradient>');
 s=s.replace(new RegExp(`(<(?:radial|linear)Gradient id="${id}M[ab]"[^>]*>)([\\s\\S]*?)(</)`,'g'),(m,a,b,c)=>a+b.replace(/#f0dcb8|#ead0aa/g,'#ffffff').replace(/#d3ac88/g,'#d9d4e2').replace(/#b87a62/g,'#8f88a8')+c);
 s=s.replace(/<ellipse cx="590" cy="600" rx="330" ry="40"[^>]*>/g,'').replace(/<path d="M232,640 C214,780[^>]*>/g,'').replace(/<circle cx="560" cy="700" r="375" fill="none" stroke="#c89c8c"[^>]*>/g,'');
 if(B<2)return s;
 // tinta: contorno y brazos del mismo grosor, sin botas de plastico
 s=s.replace(/stroke-width="26" fill="none" stroke-linecap="round" stroke-linejoin="round"/g,'stroke-width="46" fill="none" stroke-linecap="round" stroke-linejoin="round"').replace(/stroke="#261717" stroke-width="30"/g,'stroke="#15101a" stroke-width="50"').replace(/stroke="#0e0c10" stroke-width="92"/g,'stroke="#15101a" stroke-width="58"').replace(/stroke="#1c1616" stroke-width="76"/g,'stroke="#15101a" stroke-width="50"').replace(/<path d="[^"]*" stroke="#4a4040" stroke-width="7"[^>]*>/g,'').replace(/#261717/g,'#15101a').replace(/<circle r="52"/g,'<circle r="58"');
 s=s.replace(/(r="375" fill="none" stroke="#0e0c10" stroke-width=")20"/g,'$134"').replace(/(stroke="#0e0c10" stroke-width=")22(" stroke-linejoin="round"\/>)/g,'$134$2').replace(/operator="dilate" radius="10\.0"/g,'operator="dilate" radius="13"');
 // ropa lisa: fuera barro, trama, brillos
 s=s.replace(/<ellipse[^>]*fill="#4a3420"[^>]*>/g,'').replace(new RegExp(`<rect[^>]*fill="url\\(#${id}V3m\\)"[^>]*>`,'g'),'').replace(/<rect[^>]*fill="url\(#rv\d+t\)"[^>]*>/g,'').replace(/<path d="M\d+,1026 L\d+,1746" stroke="#704a22"[^>]*>/g,'').replace(/<path d="M250,330 C360,250[^>]*>/g,'');
 return s;};}
