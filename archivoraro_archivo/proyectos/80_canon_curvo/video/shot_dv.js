// node shot_dv.js <id> '<json globals>' <out.png> [js a evaluar después]
let c;try{({chromium:c}=require('/opt/node-tools/node_modules/playwright'))}catch(e){({chromium:c}=require('playwright'))}
(async()=>{const b=await c.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+__dirname+'/bocetos.html',{timeout:600000});await p.evaluate(async()=>{await document.fonts.ready;await window.READY;});
const G=JSON.parse(process.argv[3]||'{}');for(const [i,g] of (Array.isArray(G)?G:[G]).entries()){await p.evaluate(([g,id])=>{Object.assign(window,g);window.boceto(id);},[g,+process.argv[2]]);
if(process.argv[5])console.log(await p.evaluate(process.argv[5]));await p.screenshot({path:process.argv[4].replace('.png',`_${i}.png`)});}await b.close();})();
