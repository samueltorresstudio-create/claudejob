global.window=global;
for(const f of ['/home/user/claudejob/.claude/skills/archivoraro/engine_3d/pjT/mov.js','/tmp/claude-0/-home-user-claudejob/8cea376d-f800-5b44-9806-5327cac5d35c/scratchpad/v82/voice82.js',__dirname+'/sc82.js'])(0,eval)(require('fs').readFileSync(f,'utf8'));
SC82.build();let n=0;
for(let t=0;t<69.3;t+=1/30){const p=SC82.CAMOF(t).p;for(const L of [[-2.6,1.6,.73],[4.2,1.6,.73],[-1.6,.5,.5]]){const d=Math.hypot(p[0]-L[0],p[1]-L[1],p[2]-L[2]);if(d<.5){n++;console.log('near',t.toFixed(2),d.toFixed(2))}}
if(p[1]<2.9&&Math.abs(p[2])>0.95&&p[2]>-1.15){n++;console.log('wall',t.toFixed(2),p.map(v=>v.toFixed(2)).join(','))}}
console.log('prob',n);
