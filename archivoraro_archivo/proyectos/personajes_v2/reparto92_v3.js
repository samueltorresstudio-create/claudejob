// ejemplo con el reparto del 92: golpes del casco y rasgo propio de cada uno (va después de pj_v3.js)
mas3('lv',()=>abolla3([[760,390,.8,28]])+aranazo3([[690,450,50,-26]]),['tizne']);
mas3('cp',()=>abolla3([[770,430,1,34]])+aranazo3([[420,480,56,-40],[450,494,40,-30]]),['cicatriz']);
mas3('cpB',()=>abolla3([[770,430,1,34]])+aranazo3([[420,480,56,-40],[450,494,40,-30]]),['cicatriz']);
mas3('gn',()=>aranazo3([[720,330,56,40],[744,322,44,32]]),[]);
mas3('b1',()=>abolla3([[440,400,.9,-30]]),['barbaDias']);
mas3('ni',null,['tizne']);
// hasta dónde baja el casco, el pelo o el ala (medido con medir_tope.js): las cejas no se quedan escondidas debajo
for (const [w, t] of Object.entries({ lv: 651, cp: 582, cpB: 582, b1: 697, b2: 582, ni: 628, gn: 594, ar0: 582, ar1: 697, ar2: 582 })) if (CAST82[w]) CAST82[w].tope = t;
