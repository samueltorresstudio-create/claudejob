// node traspasos.js estados.json salida.json  (en el taller; K/I reparten entre navegadores) → personajes que se pintan encima de algo más cercano o medio transparentes
const {chromium}=require('playwright'),fs=require('fs');const [,,f,out]=process.argv,K=+process.env.K||1,I=+process.env.I||0;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files']}),D='file://'+process.cwd(),V={viewport:{width:1080,height:1920}};
 const p=await b.newPage(V),q=await b.newPage(V);q.on('pageerror',e=>console.log('COMP',e.message));await p.goto(D+'/page_q.html?s=scene110');await p.waitForFunction(()=>window.DONE);await q.goto(D+'/comp110.html?pjn&trazo');await q.evaluate(()=>{window.AUDT=1;});
 const R=[];let n=0;for(const s of JSON.parse(fs.readFileSync(f,'utf8'))){if((n++)%K!==I)continue;await q.evaluate(()=>{window.__TRAS=[];});await require('./pinta110.js')(p,q,s);
  const r=await q.evaluate(()=>window.__TRAS);fs.mkdirSync('tras',{recursive:true});if(r.length||process.env.TODO)fs.writeFileSync('tras/'+s.name+'.jpg',Buffer.from(await q.evaluate(()=>document.getElementById('C').toDataURL('image/jpeg',.88).split(',')[1]),'base64'));for(const x of r)R.push(Object.assign({f:s.name,t:+(+s.t).toFixed(2)},x));}
 fs.writeFileSync(out+'.'+I,JSON.stringify(R));await b.close();})();
