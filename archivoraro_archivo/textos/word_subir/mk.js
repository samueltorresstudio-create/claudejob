const fs=require('fs'),d=require('docx');const {Document,Packer,Paragraph,TextRun,Table,TableRow,TableCell,WidthType,ImageRun,HeadingLevel,BorderStyle,ShadingType,LevelFormat,VerticalAlign,Footer,PageNumber}=d;
const D=JSON.parse(fs.readFileSync('d.json')),F='Arial',MO='6A1FB5',W=9638;
const X={'106_puerta_pintada':{n:'La puerta pintada',img:'s_portada_106.jpg',dia:'Viernes 1 de enero',h:'17:00',est:'Listo para subir',f:'106_puerta_pintada_con_voz_SUBIR.mp4',dur:'1:10',por:'portada_106.jpg'},
'108_cajero':{n:'El mismo cajero',img:'s_portada_108.jpg',dia:'Domingo 3 de enero',h:'17:00',est:'Listo para subir',f:'108_cajero_con_voz_SUBIR.mp4',dur:'1:11',por:'portada_108.jpg'},
'102_frontera':{n:'La frontera',img:'s_portada_102.jpg',dia:'Martes 5 de enero',h:'20:00',est:'Listo para subir',f:'102_frontera_con_voz_SUBIR.mp4',dur:'1:07',por:'portada_102.jpg'},
'110_pin':{n:'El PIN en la fachada',img:'s_110.jpg',dia:'Cuando esté terminado',h:'V y D 17:00 · L a X 20:00 · J 19:00 · S 16:00',est:'Sin terminar: falta la voz y animarlo',f:'Aún no existe',dur:'≈1:09',por:'Falta (la foto es un boceto)'}};
const P=(t,o={})=>new Paragraph({spacing:{after:o.a??80,before:o.b??0},alignment:o.al,keepNext:o.kn,children:(Array.isArray(t)?t:[t]).map(q=>typeof q==='string'?new TextRun({text:q,font:F,size:o.s??22,color:o.c,bold:o.bo}):q)});
const B=(t,s=22)=>new TextRun({text:t,bold:true,font:F,size:s});
const H1=(t,pb)=>new Paragraph({heading:HeadingLevel.HEADING_1,pageBreakBefore:pb,children:[new TextRun(t)]}),H2=t=>new Paragraph({heading:HeadingLevel.HEADING_2,children:[new TextRun(t)]});
// caja para copiar: párrafos sombreados (no tabla, para que al copiar salga solo el texto)
const bo={style:BorderStyle.SINGLE,size:18,color:MO,space:8};
const caja=L=>L.map((t,i)=>new Paragraph({shading:{type:ShadingType.CLEAR,fill:'F4EEFB'},border:{left:bo},indent:{left:200},spacing:{before:0,after:i===L.length-1?120:0,line:276},keepLines:true,children:[new TextRun({text:t,font:F,size:22})]}));
const lin={style:BorderStyle.SINGLE,size:4,color:'CFC6DA'},bs={top:lin,bottom:lin,left:lin,right:lin},no={style:BorderStyle.NONE,size:0,color:'FFFFFF'},nb={top:no,bottom:no,left:no,right:no};
const cel=(t,w,o={})=>new TableCell({width:{size:w,type:WidthType.DXA},borders:bs,margins:{top:90,bottom:90,left:120,right:120},verticalAlign:VerticalAlign.CENTER,shading:o.f?{type:ShadingType.CLEAR,fill:o.f}:undefined,children:[P(t,{a:0,s:20,bo:o.bo,c:o.c})]});
const cw=[2900,2500,1900,2338];
const orden=new Table({width:{size:W,type:WidthType.DXA},columnWidths:cw,rows:[new TableRow({tableHeader:true,children:['Vídeo','Día','Hora','Estado'].map((t,i)=>cel(t,cw[i],{f:MO,bo:1,c:'FFFFFF'}))}),...D.map((v,k)=>{const x=X[v.k];return new TableRow({cantSplit:true,children:[x.n,x.dia,v.k==='110_pin'?'Según el día':x.h,v.k==='110_pin'?'Falta la voz y animarlo':'Listo'].map((t,i)=>cel(t,cw[i],{bo:i===0,f:v.k==='110_pin'?'F3F3F3':undefined}))});})]});
const num=t=>new Paragraph({numbering:{reference:'n',level:0},spacing:{after:70},children:(Array.isArray(t)?t:[t]).map(q=>typeof q==='string'?new TextRun({text:q,font:F,size:22}):q)});
const c=[new Paragraph({heading:HeadingLevel.TITLE,children:[new TextRun('Archivo Raro: textos para subir')]}),
 P('Cuatro vídeos con su título, descripción, etiquetas, texto de TikTok, comentario para fijar y portada.',{a:200,c:'555555'}),
 H1('Orden para publicar'),orden,
 P('El cajero y el del PIN tienen los dos un cajero, y la puerta y el PIN tienen los dos pintura. Por eso la frontera va en medio.',{b:140,a:120}),
 H1('Al subir cada uno'),
 num(['Sube el archivo que acaba en ',B('_SUBIR'),'.']),
 num(['Copia los textos y pégalos ',B('sin formato'),': mantén pulsado y elige «Pegar como texto sin formato». Si no, sale el fondo de color.']),
 num(['Portada: sube la imagen. Si solo te deja elegir un momento del vídeo, usa el ',B('segundo 0'),', que no lleva letras.']),
 num('Público: «No, no es contenido creado para niños».'),
 num('Contenido alterado o sintético: «No». Es un dibujo animado y no parece real.'),
 num('Cuando esté publicado, pon el comentario y fíjalo.'),
 num('En TikTok, usa el mismo vídeo y la misma portada con el texto de TikTok.')];
for(const v of D){const x=X[v.k],a=2700,b=W-a,fila=(k,t)=>P([B(k+': '),t],{a:90});
 c.push(H1(x.n,true),new Table({width:{size:W,type:WidthType.DXA},columnWidths:[a,b],borders:Object.assign({insideHorizontal:no,insideVertical:no},nb),rows:[new TableRow({children:[
  new TableCell({width:{size:a,type:WidthType.DXA},borders:nb,children:[new Paragraph({spacing:{after:0},children:[new ImageRun({type:'jpg',data:fs.readFileSync(x.img),transformation:{width:140,height:249},altText:{title:x.n,description:'Portada de '+x.n,name:x.n}})]})]}),
  new TableCell({width:{size:b,type:WidthType.DXA},borders:nb,verticalAlign:VerticalAlign.CENTER,children:[fila('Estado',x.est),fila('Día',x.dia),fila('Hora',x.h),fila('Archivo',x.f),fila('Dura',x.dur),fila('Portada',x.por)]})]})]}),
  H2('Título de YouTube'),...caja([v.titulo]),H2('Descripción de YouTube'),...caja([v.desc[0],'',v.desc[1]]),H2('Etiquetas de YouTube'),...caja([v.tags]),H2('TikTok'),...caja(v.tiktok),H2('Comentario para fijar'),...caja([v.com]));}
const hs=(s,b,a,co)=>({run:{font:F,size:s,bold:true,color:co},paragraph:{spacing:{before:b,after:a},keepNext:true}});
const doc=new Document({creator:'Archivo Raro',title:'Archivo Raro: textos para subir',styles:{default:{document:{run:{font:F,size:22}},title:hs(44,0,100,'1E1230'),heading1:hs(32,240,140,MO),heading2:hs(24,170,80,'1E1230')}},
 numbering:{config:[{reference:'n',levels:[{level:0,format:LevelFormat.DECIMAL,text:'%1.',alignment:'left',style:{paragraph:{indent:{left:500,hanging:360}}}}]}]},
 sections:[{properties:{page:{size:{width:11906,height:16838},margin:{top:1134,bottom:1000,left:1134,right:1134}}},footers:{default:new Footer({children:[new Paragraph({alignment:'center',children:[new TextRun({children:[PageNumber.CURRENT],font:F,size:18,color:'777777'})]})]})},children:c}]});
Packer.toBuffer(doc).then(b=>fs.writeFileSync('Archivo_Raro_textos_para_subir.docx',b));
