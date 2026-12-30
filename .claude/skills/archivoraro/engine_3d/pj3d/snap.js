const {chromium}=require('playwright');(async()=>{const M={};const b=await chromium.launch();const p=await b.newPage({viewport:{width:1024,height:1024}});
p.on('pageerror',e=>console.log('ERR',e.message));
for(const a of process.argv.slice(2)){const [t,r,pal]=a.split(':');await p.goto('file://'+__dirname+'/body.html?t='+t+'&r='+r+'&p='+pal);await p.waitForFunction('window.DONE');
M[a]=await p.evaluate('window.BB');await p.screenshot({path:__dirname+`/body_${t}_${r}_${pal}.png`,omitBackground:true});}await b.close();require('fs').writeFileSync(__dirname+'/meta.json',JSON.stringify(Object.assign(JSON.parse(require('fs').existsSync(__dirname+'/meta.json')?require('fs').readFileSync(__dirname+'/meta.json'):'{}'),M)));})();
