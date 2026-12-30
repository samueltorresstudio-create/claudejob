// reparto90_v3.js · golpes de las gorras y un rasgo propio por personaje (va después de pj_v3.js)
mas3('pi',null,[]);                       // ya lleva sus churretes de pintura
mas3('vb',null,['barbaDias']);
mas3('hz',()=>aranazo3([[430,640,60,14],[700,652,50,-12]]),['cicatriz']);
mas3('me',null,['tizne']);
mas3('ay',()=>abolla3([[760,470,.9,24]])+aranazo3([[430,470,50,-22]]),[]);
// los churretes de pintura ya no bajan ni suben al cambiar de cara (se salían de la cabeza al abrir mucho los ojos)
CAST82.pi.faceTop = () => churrete90('k_chulo');
// el monóculo va en su ojo (lo coloca pj_v4), no pegado al bigote
CAST82.hz.faceTop = (id, f) => bigote90(f);
CAST82.hz.sobreOjos = (I, [x, y]) => `<path d="M${x + 60},${y + 56} Q${x + 170},${y + 250} ${x + 120},${y + 420}" stroke="#c8a850" stroke-width="8" fill="none"/><circle cx="${x}" cy="${y}" r="86" fill="#e8f4f8" fill-opacity=".16" stroke="${TKc}" stroke-width="24"/><circle cx="${x}" cy="${y}" r="86" fill="none" stroke="#d3ab4c" stroke-width="13"/><path d="M${x - 56},${y - 36} q14,-26 40,-32" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round" opacity=".9"/>`;
// hasta dónde bajan casco, boina, visera o pelo (medir_tope.js): las cejas no se quedan escondidas
for (const [w, t] of Object.entries({ pi: 594, vb: 568, hz: 698, me: 641, ay: 637 })) if (CAST82[w]) CAST82[w].tope = t;
