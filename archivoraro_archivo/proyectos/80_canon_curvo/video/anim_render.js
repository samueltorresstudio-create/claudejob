// node anim_render.js palo,disparo,impacto [fps] → anim/<nombre>/f0000.png … y anim/<nombre>.mp4
let c;try{({chromium:c}=require('/opt/node-tools/node_modules/playwright'))}catch(e){({chromium:c}=require('playwright'))}
const fs=require('fs'),{execFileSync}=require('child_process');
(async()=>{const b=await c.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+__dirname+'/bocetos.html',{timeout:600000});await p.evaluate(async()=>{await window.READY;});
const fps=+(process.argv[3]||30);for(const n of (process.argv[2]||'palo').split(',')){const D=await p.evaluate(n=>ANIM_D[n],n),dir=__dirname+'/anim/'+n;fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir,{recursive:true});
 for(let i=0;i<Math.round(D*fps);i++){await p.evaluate(([n,t])=>window.animFrameRender(n,t),[n,i/fps]);await p.screenshot({path:`${dir}/f${String(i).padStart(4,'0')}.png`});}
 execFileSync('ffmpeg',['-v','error','-y','-framerate',String(fps),'-i',`${dir}/f%04d.png`,'-vf','scale=540:960','-c:v','libx264','-pix_fmt','yuv420p','-crf','20',`${__dirname}/anim/${n}.mp4`]);console.log('ok',n);}
await b.close()})();
