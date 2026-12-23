// node stills.js estados.json carpeta [nombre,nombre]  → una foto por estado ({name, p, l, fov, t, chars, fx, bgfx, rot, ...})
const {chromium}=require('playwright');const fs=require('fs');const [,,f,out,only]=process.argv;fs.mkdirSync(out,{recursive:true});
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files']});const D=process.cwd();
 const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('BG',e.message));p.on('console',m=>/error/i.test(m.type())&&console.log('bg:',m.text().slice(0,300)));let t0=Date.now();await p.goto('file://'+D+'/page_q.html?s=scene91');await p.waitForFunction(()=>window.DONE,null,{timeout:200000});
 const q=await b.newPage({viewport:{width:1080,height:1920}});q.on('pageerror',e=>console.log('COMP',e.message));q.on('console',m=>/error/i.test(m.type())&&console.log('comp:',m.text().slice(0,300)));await q.goto('file://'+D+'/comp91.html');console.log('carga',(Date.now()-t0)/1000);
 for(const s of JSON.parse(fs.readFileSync(f,'utf8'))){if(only&&!only.split(',').includes(s.name))continue;t0=Date.now();
  const d=await p.evaluate(s=>{const r=window.SHOT(Object.assign({},s,{chars:[],depth:true}));r.feet=(s.chars||[]).map(c=>c.foot.length===3?c.foot:[c.foot[0],window.HGT(c.foot[0],c.foot[1])+(c.dy||0),c.foot[1]]);return r;},s);
  const ch=(s.chars||[]).map((c,k)=>Object.assign({},c,{foot:d.feet[k],id:c.id||'p'+k}));
  await q.evaluate(async([img,cam,chars,depth,sun,fx,bg])=>{window.__BGFX=bg;await DRAW2(cam,chars,img,depth,sun);if(fx&&fx.length)FX(cam,fx);},[d.img,d.cam,ch,d.depth,d.sun,s.fx||null,s.bgfx||null]);
  await q.screenshot({path:out+'/'+s.name+'.jpg',type:'jpeg',quality:88});console.log(s.name,(Date.now()-t0)/1000);}
 await b.close();})();
