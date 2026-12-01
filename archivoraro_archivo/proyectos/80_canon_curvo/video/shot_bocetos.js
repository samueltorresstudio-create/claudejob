let c;try{({chromium:c}=require('/opt/node-tools/node_modules/playwright'))}catch(e){({chromium:c}=require('playwright'))}
const fs=require('fs');(async()=>{const b=await c.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>{if(m.type()==='error')console.log('CONSOLE',m.text())});
await p.goto('file://'+__dirname+'/bocetos.html',{timeout:600000});await p.evaluate(async()=>{await document.fonts.ready;await window.READY;});fs.mkdirSync(__dirname+'/bocetos',{recursive:true});
const ids=(process.argv[2]||'0,1,2,3,4,5,6').split(',').map(Number);for(const i of ids){await p.evaluate(i=>window.boceto(i),i);await p.screenshot({path:`${__dirname}/bocetos/b${i+1}.png`});}await b.close();console.log('ok')})();
