const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files']});
const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('PAGE ERROR',e.message));p.on('console',m=>{if(m.type()==='error')console.log(m.text())});
await p.goto('file://'+__dirname+'/page_q.html?s=scene82');await p.waitForFunction(()=>window.DONE,null,{timeout:300000});
const shots=JSON.parse(fs.readFileSync(process.argv[2]));const out=process.argv[3];fs.mkdirSync(out,{recursive:true});const meta={};
for(const [k,s] of Object.entries(shots)){const d=await p.evaluate(s=>window.SHOT(s),s);fs.writeFileSync(`${out}/bg_${k}.jpg`,Buffer.from(d.img.split(',')[1],'base64'));meta[k]=d.cam;}
fs.writeFileSync(out+'/meta.json',JSON.stringify(meta));console.log('ok');await b.close()})();
