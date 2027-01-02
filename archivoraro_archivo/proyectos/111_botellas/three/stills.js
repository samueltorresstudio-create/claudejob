// node stills.js estados.json carpeta [nombre,nombre]  → una foto por estado ({name, p, l, fov, t, chars, fx, bgfx, rot, ...})
const {chromium}=require('playwright');const fs=require('fs');const [,,f,out,only]=process.argv;const K=+process.env.K||1,I=+process.env.I||0;fs.mkdirSync(out,{recursive:true});
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files']});const D=process.cwd();
 const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('BG',e.message));p.on('console',m=>/error/i.test(m.type())&&console.log('bg:',m.text().slice(0,300)));let t0=Date.now();await p.goto('file://'+D+'/page_q.html?s=scene111&esc='+(process.env.ESC||1));await p.waitForFunction(()=>window.DONE,null,{timeout:45000});
 const q=await b.newPage({viewport:{width:1080,height:1920}});q.on('pageerror',e=>console.log('COMP',e.message));q.on('console',m=>/error/i.test(m.type())&&console.log('comp:',m.text().slice(0,300)));await q.goto('file://'+D+'/comp111.html'+(process.env.PJN?'?pjn'+(process.env.TRAZO?'&trazo':''):''));console.log('carga',(Date.now()-t0)/1000,JSON.stringify(await p.evaluate(()=>window.INFO91)));
 let n=0;for(const s of JSON.parse(fs.readFileSync(f,'utf8'))){if((n++)%K!==I)continue;if(only&&!only.split(',').includes(s.name))continue;t0=Date.now();
  await require('./pinta111.js')(p,q,s);
  fs.writeFileSync(out+'/'+s.name+'.jpg',Buffer.from(await q.evaluate(()=>document.getElementById('C').toDataURL('image/jpeg',.9).split(',')[1]),'base64'));console.log(s.name,(Date.now()-t0)/1000);}
 await b.close();})();
