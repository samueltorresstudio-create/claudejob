// reparto91_v3.js · golpes de los cascos y un rasgo propio por personaje (va después de pj_v3.js)
mas3('sj',()=>abolla3([[760,330,.9,28]])+aranazo3([[430,360,50,-30],[462,372,36,-24]]),[]);
mas3('fr',null,['cicatriz']);
for(const w of ['bu','buK','buC'])if(CAST82[w])mas3(w,null,['barbaDias']);
for(const w of ['bl','blS'])if(CAST82[w])mas3(w,null,[]);
mas3('e1',()=>abolla3([[720,350,.8,24]]),[]);
mas3('e2',null,['tizne']);
// hasta dónde bajan casco, gorro o pelo (medir_tope.js): las cejas no se quedan escondidas
for (const [w, t] of Object.entries({ bb: 553, sj: 571, fr: 675, bu: 508, buK: 546, buC: 490, bl: 650, blS: 650, e1: 595, e2: 593 })) if (CAST82[w]) CAST82[w].tope = t;
// la espuma, un poco más baja en el centro: no le tapa las pupilas al barbero
window.__ESPBAJA = 34;
