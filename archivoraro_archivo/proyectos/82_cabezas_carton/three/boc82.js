// node boc82.js [keys] → boc82/bg_*.jpg + boc82/c_*.png + boc82_sheet.jpg
const {chromium}=require('playwright');const fs=require('fs');const D=__dirname;
const src=fs.readFileSync(D+'/boc82_def.js','utf8');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files']});
 // 1) fondos
 const shots=eval(src.replace('const BOC','var BOC').replace(/const (arms|CC|HEADH|FY|CROUCH)/g,'var $1')+';(()=>{const o={};for(const [k,v] of Object.entries(BOC)){o[k]=v.cam;if(v.scope)o[k+"_scope"]=v.scope;}return o;})()');
 const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('PAGE ERROR',e.message));
 await p.goto('file://'+D+'/page_q.html?s=scene82');await p.waitForFunction(()=>window.DONE,null,{timeout:600000});const meta={};
 for(const [k,s] of Object.entries(shots)){const d=await p.evaluate(s=>window.SHOT(s),s);fs.writeFileSync(`${D}/boc82/bg_${k}.jpg`,Buffer.from(d.img.split(',')[1],'base64'));meta[k]=d.cam;}
 fs.writeFileSync(D+'/boc82/meta.json',JSON.stringify(meta));await p.close();
 // 2) composición
 const q=await b.newPage({viewport:{width:1080,height:1920}});q.on('pageerror',e=>console.log('PAGE ERROR',e.message));q.on('console',m=>{if(m.type()==='error')console.log(m.text())});
 await q.goto('file://'+D+'/comp82.html');await q.addScriptTag({content:src.replace('const BOC','window.BOC')});await q.addScriptTag({path:D+'/fx82.js'});
 for(const k of Object.keys(shots).filter(k=>!k.endsWith('_scope')||true)){
  await q.evaluate(([k,m])=>FX82.shot(k,m),[k,meta]);await q.waitForTimeout(150);await q.screenshot({path:`${D}/boc82/c_${k}.png`});}
 await b.close();console.log('ok');})();
