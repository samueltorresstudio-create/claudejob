// servidor de fotos: lee cola/*.json (estados) y pinta en salida/NOMBRE/
const {chromium}=require('playwright');const fs=require('fs');const D=process.cwd();
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files']});
const p=await b.newPage({viewport:{width:1080,height:1920}}),q=await b.newPage({viewport:{width:1080,height:1920}});for(const [n,x] of [['BG',p],['COMP',q]]){x.on('pageerror',e=>console.log(n,e.message));x.on('console',m=>/error/i.test(m.type())&&!/ERR_FILE/.test(m.text())&&console.log(n,m.text().slice(0,300)));}
await p.goto('file://'+D+'/page_q.html?s=scene110');await p.waitForFunction(()=>window.DONE,null,{timeout:90000});await q.goto('file://'+D+'/comp110.html?pjn&trazo');console.log('LISTO');
const P=require('./pinta110.js');while(!fs.existsSync('cola/FIN')){const L=fs.readdirSync('cola').filter(f=>f.endsWith('.json')).sort();if(!L.length){await new Promise(r=>setTimeout(r,300));continue;}
 const n=L[0].slice(0,-5),S=JSON.parse(fs.readFileSync('cola/'+L[0]));fs.rmSync('salida/'+n,{recursive:true,force:true});fs.mkdirSync('salida/'+n,{recursive:true});const t0=Date.now();
 for(const s of S){try{await P(p,q,s);fs.writeFileSync('salida/'+n+'/'+s.name+'.jpg',Buffer.from(await q.evaluate(()=>document.getElementById('C').toDataURL('image/jpeg',.9).split(',')[1]),'base64'));}catch(e){console.log('MAL',s.name,e.message.slice(0,300));}}
 console.log(n,S.length,'fotos',((Date.now()-t0)/1000/S.length).toFixed(1)+' s/foto');fs.unlinkSync('cola/'+L[0]);}
await b.close();})();
