const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('PAGE ERROR',e.message));p.on('console',m=>{if(m.type()==='error')console.log(m.text())});
await p.goto('file://'+__dirname+'/comp.html');const meta=JSON.parse(fs.readFileSync(__dirname+'/fr/meta.json'));
const list=process.argv[2]?process.argv[2].split(',').map(Number):Object.keys(meta.frames).map(Number).sort((a,b)=>a-b);
for(const f of list){const fm=meta.frames[f];const id=String(f).padStart(4,'0');
  await p.evaluate(([src,fm,I,t])=>new Promise(r=>{const im=document.getElementById('bg');im.onload=()=>r();im.src=src;window.DRAW(fm.cam,CHARS(t,fm,I));}),['fr/bg_'+id+'.jpg',fm,meta.info,f/30]);
  await p.screenshot({path:__dirname+'/fr/c_'+id+'.jpg',type:'jpeg',quality:93});}
console.log('ok',list.length);await b.close()})();
