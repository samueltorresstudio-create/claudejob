const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files']});
const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('PAGE ERROR',e.message));p.on('console',m=>{if(m.type()==='error')console.log(m.text())});
await p.goto('file://'+__dirname+'/page_q.html?s=scene_queso');await p.waitForFunction(()=>window.DONE,null,{timeout:120000});
const info=await p.evaluate('window.INFO'),N=await p.evaluate('window.NFRAMES');const list=process.argv[2]?process.argv[2].split(',').map(Number):[...Array(N).keys()];
fs.mkdirSync(__dirname+'/fr',{recursive:true});const meta=fs.existsSync(__dirname+'/fr/meta.json')?JSON.parse(fs.readFileSync(__dirname+'/fr/meta.json')):{frames:{}};meta.info=info;meta.N=N;
for(const f of list){const d=await p.evaluate(`window.RENDER(${f})`);fs.writeFileSync(__dirname+`/fr/bg_${String(f).padStart(4,'0')}.jpg`,Buffer.from(d.img.split(',')[1],'base64'));meta.frames[f]={cam:d.cam,wx:d.wx,wt:d.wt};}
fs.writeFileSync(__dirname+'/fr/meta.json',JSON.stringify(meta));console.log('ok',list.length);await b.close()})();
