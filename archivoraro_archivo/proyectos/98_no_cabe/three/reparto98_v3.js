// golpes del metal y un rasgo propio por personaje (va después de pj_v3.js)
mas3('al',()=>abolla3([[770,330,.9,28]])+aranazo3([[380,560,50,-24]]),['barbaDias']);
mas3('sg',null,[]);mas3('bu',null,['tizne']);mas3('bv',null,[]);mas3('cn',null,['tizne']);mas3('nc',null,[]);mas3('nd',null,[]);
// hasta dónde baja el gorro (medir_tope.js): las cejas no se quedan escondidas debajo
for (const [w, t] of Object.entries({ al: 624, sg: 626, bu: 620, bv: 470, cn: 590, nc: 620, nd: 620 })) CAST82[w].tope = t;
