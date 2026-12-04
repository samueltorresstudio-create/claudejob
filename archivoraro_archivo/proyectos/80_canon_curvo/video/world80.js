// Archivo Raro · mundo 3D del 80 (el cañón curvo): calle de un pueblo en ruinas con un callejón de ladrillo y el nido de la ametralladora; jardín con manguera.
// Decorados de Blender (sets80.glb → glb80.js), sombreado de tebeo, contorno de tinta, texturas pintadas en canvas. Sitios: street (0) · garden (1000).
window.GLC = document.getElementById('gl');
const W2 = (() => {
  const T = THREE, W = 1080, H = 1920, LAY = window.LAYOUT;
  const R = new T.WebGLRenderer({ canvas: GLC, antialias: true, preserveDrawingBuffer: true });
  R.setPixelRatio(1); R.setSize(W, H, false); R.shadowMap.enabled = true; R.shadowMap.type = T.PCFSoftShadowMap;
  R.toneMapping = T.NoToneMapping; R.outputColorSpace = T.SRGBColorSpace;
  const scene = new T.Scene(), camera = new T.PerspectiveCamera(40, W / H, .1, 900);
  const TICK = [], uTime = { value: 0 };

  // ---------- cielo de día con nubes y sol ----------
  const skyU = { top: { value: new T.Color('#3f86e0') }, hor: { value: new T.Color('#d6ecff') }, time: { value: 0 }, sunD: { value: new T.Vector3(.4, .55, -.7).normalize() } };
  const sky = new T.Mesh(new T.SphereGeometry(800, 48, 24), new T.ShaderMaterial({ side: T.BackSide, depthWrite: false, fog: false, uniforms: skyU,
    vertexShader: 'varying vec3 vd; void main(){ vd=normalize(position); gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }',
    fragmentShader: `uniform vec3 top, hor, sunD; uniform float time; varying vec3 vd;
      float h2(vec2 p){ return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453); }
      float n2(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y); }
      float fbm(vec2 p){ float s=0., a=.5; for(int i=0;i<5;i++){ s+=a*n2(p); p*=2.1; a*=.5; } return s; }
      void main(){ float h=vd.y; vec3 c=mix(hor, top, smoothstep(-.02,.5,h)); vec2 q=vd.xz/(h+.25)*1.6+vec2(time*.02,0.);
        float cl=smoothstep(.5,.66,fbm(q))*smoothstep(.0,.18,h); vec3 cc=mix(vec3(1.),vec3(.74,.79,.88),smoothstep(.55,.85,fbm(q*1.3+vec2(.3,.6))));
        c=mix(c,cc,cl*.96); float s=max(0.,dot(vd,sunD)); c+=vec3(1.,.95,.8)*(smoothstep(.9985,.9995,s)+pow(s,60.)*.35); gl_FragColor=vec4(c,1.);
#include <colorspace_fragment>
      }` }));
  sky.frustumCulled = false; sky.renderOrder = -10; scene.add(sky);
  scene.fog = new T.FogExp2('#cfe2f2', .004);
  const hemi = new T.HemisphereLight('#ffffff', '#ffd9a0', 1.2); scene.add(hemi);
  { const es = new T.Scene(); es.background = new T.Color('#8aa8c8'); const add = (c, x, y, z, w, h, i = 2) => { const m = new T.Mesh(new T.PlaneGeometry(w, h), new T.MeshBasicMaterial({ color: new T.Color(c).multiplyScalar(i), side: T.DoubleSide })); m.position.set(x, y, z); m.lookAt(0, 0, 0); es.add(m); };
    add('#ffffff', 0, 9, 0, 10, 10, 2.2); add('#ffd9a0', -7, 2, -5, 6, 3); add('#a8d0ff', 7, 3, 4, 6, 3); add('#a89a80', 0, -6, 0, 12, 12, 1);
    const pm = new T.PMREMGenerator(R); scene.environment = pm.fromScene(es, 0, .1, 100).texture; }
  const SUN = new T.Vector3(-.3, .8, .5).normalize();
  const sun = new T.DirectionalLight('#fff1c9', 1.4); sun.castShadow = true; sun.shadow.mapSize.set(4096, 4096); sun.shadow.bias = -.0004; sun.shadow.normalBias = .06; scene.add(sun, sun.target);

  // ---------- materiales de tebeo + materiales que brillan ----------
  const MATS = {}, SIGN = {};
  const PAINTED = /^(shutter|sign|brick|brickhit|cobble|plaster|plaster2|plaster3|sandbag|crate|rooftile|grass|siding|dirt|poster)$/;
  const TILE = { shutter: .5, brickhit: 3, brick: 3, cobble: 1.6, plaster: 3, plaster2: 3, plaster3: 3, sandbag: .7, rooftile: 1.2, grass: 3, siding: 1.5, dirt: 3 };
  const GLOW = /^(lamp)$/;
  function toon(m) { if (MATS[m.name]) return MATS[m.name]; let o;
    if (GLOW.test(m.name)) { o = new T.MeshBasicMaterial({ color: m.color.clone(), fog: m.name === 'snow' }); o.name = m.name; if (PAINTED.test(m.name)) { o.color.set('#ffffff'); SIGN[m.name] = o; } return (MATS[m.name] = o); }
    const RG = { steel: [.25, .85], galv: [.38, .75], steeld: [.35, .8], iron: [.45, .6], tankl: [.28, .8], lino: [.22, 0], rubber: [.9, 0], wood: [.6, 0], woodd: [.6, 0], rail: [.4, 0], chair: [.45, 0], blue: [.15, .1] }[m.name] || [.8, 0];
    o = new T.MeshStandardMaterial({ color: m.color.clone(), roughness: RG[0], metalness: RG[1], envMapIntensity: .55 }); o.name = m.name;
    if (PAINTED.test(m.name)) { o.color.set('#ffffff'); SIGN[m.name] = o; }
    if (m.name === 'stain') { o.transparent = true; o.depthWrite = false; }
    if (m.name === 'water') { o.roughness = .08; o.metalness = .3; o.color.set('#4a98d8'); }
    o.onBeforeCompile = sh => { sh.vertexShader = 'varying vec3 vWP;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vWP = (modelMatrix * vec4(transformed, 1.0)).xyz;');
      sh.fragmentShader = 'varying vec3 vWP;\nfloat mh(vec3 p){ return fract(sin(dot(p, vec3(127.1, 311.7, 74.7))) * 43758.5453); }\nfloat mn(vec3 p){ vec3 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(mix(mh(i), mh(i + vec3(1,0,0)), f.x), mix(mh(i + vec3(0,1,0)), mh(i + vec3(1,1,0)), f.x), f.y), mix(mix(mh(i + vec3(0,0,1)), mh(i + vec3(1,0,1)), f.x), mix(mh(i + vec3(0,1,1)), mh(i + vec3(1,1,1)), f.x), f.y), f.z); }\n' + sh.fragmentShader
        .replace('#include <color_fragment>', '#include <color_fragment>\n diffuseColor.rgb *= .93 + .12 * mn(vWP * 2.3) + .05 * mn(vWP * 9.);'); };
    return (MATS[m.name] = o); }
  const inkM = new T.ShaderMaterial({ side: T.BackSide, uniforms: { k: { value: .0024 }, col: { value: new T.Color('#1e1418') } },
    vertexShader: `uniform float k; void main(){ vec3 p=position, n=normal; mat4 M=modelViewMatrix; vec4 mv=M*vec4(p,1.); vec3 nn=normalize(mat3(M)*n); mv.xyz+=nn*clamp(-mv.z*k,.006,.08); gl_Position=projectionMatrix*mv; }`,
    fragmentShader: 'uniform vec3 col; void main(){ gl_FragColor=vec4(col,1.);\n#include <colorspace_fragment>\n}' });
  const hullOf = g => { let h = g.clone(); ['normal', 'uv', 'color', 'uv1'].forEach(a => h.deleteAttribute(a)); h = mergeVertices(h, 2e-3); h.computeVertexNormals(); h.clearGroups(); return h; };
  const meshesOf = o => { const L = []; o.traverse(c => { if (c.isMesh && !c.userData.ink) L.push(c); }); return L; };

  // ---------- texturas pintadas ----------
  const KK = '#1e1418';
  const rn0 = s0 => { let s = s0; return () => (s = (s * 16807) % 2147483647) / 2147483647; };
  const REP = c => { const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.wrapS = t.wrapT = T.RepeatWrapping; t.anisotropy = 16; return t; };
  const cv = (w, h, f) => { const c = document.createElement('canvas'); c.width = w; c.height = h; f(c.getContext('2d'), w, h); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 16; return t; };
  const tex = (w, h, f) => { const c = document.createElement('canvas'); c.width = w; c.height = h; f(c.getContext('2d'), w, h); return REP(c); };
  const speck = (g, w, h, n, cols, r0, r1, rn) => { for (let i = 0; i < n; i++) { g.fillStyle = cols[i % cols.length]; g.beginPath(); g.arc(rn() * w, rn() * h, r0 + rn() * (r1 - r0), 0, 7); g.fill(); } };
  const txt = (g, s, x, y, size, col, st = null, sw = 0, wt = 900, font = 'Inter') => { g.font = `${wt} ${size}px ${font}`; g.textAlign = 'center'; g.textBaseline = 'middle'; if (st) { g.strokeStyle = st; g.lineWidth = sw; g.lineJoin = 'round'; g.strokeText(s, x, y); } g.fillStyle = col; g.fillText(s, x, y); };
  let CH = null, CHN = 22, WS = null, NIGHT = 0, TVG = null;
  function drawWin(g, w, h, night) { const gr = g.createLinearGradient(0, 0, 0, h);
    if (night) { gr.addColorStop(0, '#0c1630'); gr.addColorStop(.58, '#25335a'); gr.addColorStop(.59, '#8a9ac0'); gr.addColorStop(1, '#5a6a94'); } else { gr.addColorStop(0, '#9aa6b8'); gr.addColorStop(.55, '#e4eaf2'); gr.addColorStop(.56, '#f4f8fc'); gr.addColorStop(1, '#dde6f0'); }
    g.fillStyle = gr; g.fillRect(0, 0, w, h); if (night) { g.fillStyle = '#fff8d8'; g.beginPath(); g.arc(w * .72, h * .2, 34, 0, 7); g.fill(); g.fillStyle = '#25335a'; g.beginPath(); g.arc(w * .69, h * .18, 30, 0, 7); g.fill(); }
    g.strokeStyle = night ? '#1a2440' : '#5a5048'; g.lineWidth = 6; for (const [x, s] of [[80, 1], [400, .8], [250, .6]]) { g.beginPath(); g.moveTo(x, h * .56); g.lineTo(x, h * .56 - 150 * s); g.stroke(); for (let k = 0; k < 4; k++) { g.beginPath(); g.moveTo(x, h * .56 - (40 + k * 25) * s); g.lineTo(x + (k % 2 ? 40 : -40) * s, h * .56 - (80 + k * 25) * s); g.stroke(); } }
    g.fillStyle = night ? '#9aaad0' : '#ffffff'; const rn = rn0(53); for (let i = 0; i < 120; i++) { g.beginPath(); g.arc(rn() * w, rn() * h * .9, 1.5 + rn() * 3, 0, 7); g.fill(); }
    g.fillStyle = night ? '#6a7aa8' : '#ffffff'; for (const [x, r] of [[60, 90], [300, 130], [480, 80]]) { g.beginPath(); g.ellipse(x, h * .6, r, 30, 0, 0, 7); g.fill(); } }
  function drawTV(g, w, h, t) { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#1a3a7a'); gr.addColorStop(1, '#0a1a40'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
    g.fillStyle = '#2a5ab0'; g.fillRect(260, 30, 160, 100); g.fillStyle = '#fff'; g.beginPath(); g.ellipse(340, 82, 46, 26, 0, 0, 7); g.fill(); g.fillStyle = '#1e1418'; g.fillRect(316, 68, 48, 15);   // recuadro: la vaca con gafas
    const sh = Math.sin(t * 7) * 12;   // niega con la cabeza
    g.fillStyle = '#f6f6f2'; g.beginPath(); g.moveTo(40, h - 64); g.quadraticCurveTo(50, 230, 140, 225); g.quadraticCurveTo(230, 230, 240, h - 64); g.fill();   // bata blanca
    g.strokeStyle = '#1e1418'; g.lineWidth = 5; g.stroke(); g.fillStyle = '#c8342c'; g.beginPath(); g.moveTo(132, 232); g.lineTo(148, 232); g.lineTo(156, 300); g.lineTo(140, 316); g.lineTo(124, 300); g.closePath(); g.fill();   // corbata
    g.fillStyle = '#f2dcb8'; g.beginPath(); g.arc(140 + sh, 160, 62, 0, 7); g.fill(); g.strokeStyle = '#1e1418'; g.lineWidth = 6; g.stroke();
    g.fillStyle = '#5a4a3a'; g.beginPath(); g.ellipse(140 + sh, 106, 60, 22, 0, 0, 7); g.fill();
    g.fillStyle = '#1e1418'; g.beginPath(); g.arc(118 + sh, 162, 7, 0, 7); g.arc(162 + sh, 162, 7, 0, 7); g.fill();
    const up = (Math.sin(t * 2.2) > 0 ? 10 : 0); g.lineWidth = 7; g.beginPath(); g.moveTo(104 + sh, 142); g.lineTo(130 + sh, 140); g.moveTo(150 + sh, 140 - up); g.lineTo(176 + sh, 136 - up); g.stroke();
    g.beginPath(); g.moveTo(122 + sh, 196); g.quadraticCurveTo(140 + sh, 188, 160 + sh, 198); g.stroke();
    g.fillStyle = '#c8342c'; g.fillRect(0, h - 64, w, 64); g.globalAlpha = .9; g.fillStyle = 'rgba(255,255,255,.08)'; for (let y = 0; y < h; y += 4) g.fillRect(0, y, w, 1); g.globalAlpha = 1; }
  function chalkBg(g, w, h) { const rn = rn0(29); g.fillStyle = '#24463a'; g.fillRect(0, 0, w, h); for (let i = 0; i < 26; i++) { g.fillStyle = 'rgba(255,255,255,.045)'; g.beginPath(); g.ellipse(rn() * w, rn() * h, 60 + rn() * 120, 20 + rn() * 40, rn() * 3, 0, 7); g.fill(); } }
  // v: número | {n, w (0–1 cuánto del número está escrito), arrow (0–1)} | {diagram (0–1)}
  function drawChalk(g, w, h, v) { chalkBg(g, w, h); const o = typeof v === 'object' ? v : { n: v };
    if (o.diagram !== undefined) { drawDiagram(g, w, h, o.diagram); return; }
    txt(g, 'LITROS POR VACA', w / 2, 92, 74, '#f4f2ea'); g.strokeStyle = '#f4f2ea'; g.lineWidth = 5; g.beginPath(); g.moveTo(170, 140); g.lineTo(w - 170, 140); g.stroke();
    const n = o.n, ww = o.w ?? 1; if (ww > 0) { g.save(); g.beginPath(); g.rect(0, 150, w * (.3 + .45 * ww), h); g.clip(); txt(g, String(n), w / 2, 330, 300, n > 22 ? '#ffe45a' : '#f4f2ea'); g.restore(); }
    const ar = o.arrow ?? (n > 22 ? 1 : 0); if (ar > 0) { g.strokeStyle = n > 22 ? '#ffe45a' : '#f4f2ea'; g.lineWidth = 12; g.lineCap = 'round'; const y0 = 440, y1 = 440 - 200 * ar; g.beginPath(); g.moveTo(w - 200, y0); g.lineTo(w - 170, y1); g.stroke(); if (ar > .9) { g.beginPath(); g.moveTo(w - 215, y1 + 30); g.lineTo(w - 170, y1); g.lineTo(w - 140, y1 + 36); g.stroke(); } }
    g.fillStyle = '#f4f2ea'; for (let k = 0; k < 5; k++) { g.fillRect(90 + k * 26, h - 110, 8, 60); } g.save(); g.translate(78, h - 80); g.rotate(-.5); g.fillRect(0, 0, 160, 8); g.restore(); }
  // diagrama de tiza: vaca nerviosa (nube con rayo, grifo cerrado, una gota) | vaca tranquila (sol, grifo abierto, chorro al cubo)
  function drawDiagram(g, w, h, k) { const C = '#f4f2ea', Y = '#ffe45a'; g.lineCap = 'round'; g.lineJoin = 'round';
    const cow = (cx, cy, s) => { g.strokeStyle = C; g.lineWidth = 7; g.beginPath(); g.ellipse(cx, cy, 120 * s, 70 * s, 0, 0, 7); g.stroke(); g.beginPath(); g.ellipse(cx - 130 * s, cy - 40 * s, 45 * s, 40 * s, 0, 0, 7); g.stroke();
      for (const dx of [-80, -40, 40, 80]) { g.beginPath(); g.moveTo(cx + dx * s, cy + 60 * s); g.lineTo(cx + dx * s, cy + 140 * s); g.stroke(); } g.beginPath(); g.ellipse(cx + 10 * s, cy + 72 * s, 32 * s, 18 * s, 0, 0, 7); g.stroke(); };
    const tap = (x, y, open) => { g.strokeStyle = open ? Y : C; g.lineWidth = 9; g.beginPath(); g.moveTo(x - 30, y); g.lineTo(x + 30, y); g.moveTo(x, y); g.lineTo(x, y + 30); g.stroke(); g.beginPath(); g.arc(x, y - 18, 14, 0, 7); g.stroke();
      if (open) { g.lineWidth = 14; g.strokeStyle = '#ffffff'; g.beginPath(); g.moveTo(x, y + 34); g.bezierCurveTo(x + 6, y + 90, x - 6, y + 140, x, y + 190); g.stroke(); } else { g.fillStyle = '#ffffff'; g.beginPath(); g.ellipse(x, y + 70, 8, 12, 0, 0, 7); g.fill(); } };
    const L = Math.min(1, k * 2), R = Math.max(0, k * 2 - 1);
    g.strokeStyle = C; g.lineWidth = 4; g.beginPath(); g.moveTo(w / 2, 30); g.lineTo(w / 2, h - 30); g.stroke();
    if (L > 0) { g.globalAlpha = Math.min(1, L * 1.6); cow(260, 330, 1); g.strokeStyle = C; g.lineWidth = 7; g.beginPath(); for (let i = 0; i < 5; i++) g.arc(170 + i * 45, 140, 34, Math.PI, 0); g.stroke(); g.strokeStyle = Y; g.lineWidth = 9; g.beginPath(); g.moveTo(270, 170); g.lineTo(240, 230); g.lineTo(275, 230); g.lineTo(245, 290); g.stroke();
      g.strokeStyle = C; g.lineWidth = 6; for (const [x, y] of [[110, 270], [100, 300]]) { g.beginPath(); g.moveTo(x, y); g.lineTo(x - 30, y - 10); g.stroke(); } tap(270, 470, false); txt(g, '−', 400, 560, 120, C); g.globalAlpha = 1; }
    if (R > 0) { g.globalAlpha = Math.min(1, R * 1.6); cow(780, 330, 1); g.strokeStyle = Y; g.lineWidth = 8; g.beginPath(); g.arc(800, 140, 44, 0, 7); g.stroke(); for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2; g.beginPath(); g.moveTo(800 + Math.cos(a) * 60, 140 + Math.sin(a) * 60); g.lineTo(800 + Math.cos(a) * 86, 140 + Math.sin(a) * 86); g.stroke(); }
      tap(790, 470, true); g.strokeStyle = C; g.lineWidth = 7; g.beginPath(); g.moveTo(740, 650); g.lineTo(840, 650); g.lineTo(825, 700); g.lineTo(755, 700); g.closePath(); g.stroke(); txt(g, '+', 930, 560, 120, Y); g.globalAlpha = 1; } }
  let DG = null, DAYN = 1;
  function drawDay(g, w, h, n) { g.fillStyle = '#b8864e'; g.fillRect(0, 0, w, h); g.fillStyle = '#f4ecd8'; g.fillRect(16, 16, w - 32, h - 32); txt(g, 'DÍA', w / 2, 74, 62, '#7a4a24'); if (n > 0) txt(g, String(n), w / 2, 170, 120, '#c8342c'); }
  const setChalk = n => { CHN = n; if (CH && SIGN.chalk) { drawChalk(CH, 1040, 720, n); SIGN.chalk.map.needsUpdate = true; } };
  function book(g, x, y, bw, bh, col, rn) { g.fillStyle = col; g.fillRect(x, y - bh, bw, bh); g.fillStyle = 'rgba(255,255,255,.22)'; g.fillRect(x + 3, y - bh + 3, 4, bh - 6); g.fillStyle = 'rgba(0,0,0,.25)'; g.fillRect(x + bw - 5, y - bh, 5, bh);
    g.fillStyle = 'rgba(255,240,200,.75)'; g.fillRect(x + 4, y - bh + bh * .2, bw - 8, 5); g.fillRect(x + 4, y - bh * .25, bw - 8, 4); g.strokeStyle = KK; g.lineWidth = 2.5; g.strokeRect(x, y - bh, bw, bh); }
  function paintSigns() {
    const brickTex = (g, w, h, hits) => { const rn = rn0(hits ? 17 : 5); g.fillStyle = '#3c2218'; g.fillRect(0, 0, w, h); const rows = 8, bh = h / rows, bw = w / 3;
      for (let r = 0; r < rows; r++) for (let c = -1; c < 5; c++) { const x = c * bw + (r % 2) * bw / 2, y = r * bh, k = rn();
        g.fillStyle = ['#a8502e', '#94442a', '#b65c34', '#86391f', '#a8583a', '#c4825a', '#7a3420'][Math.floor(k * 7)]; g.fillRect(x + 6, y + 6, bw - 12, bh - 12);
        g.fillStyle = 'rgba(255,220,180,.18)'; g.fillRect(x + 5, y + 5, bw - 10, 6); g.fillStyle = 'rgba(40,10,0,.25)'; g.fillRect(x + 5, y + bh - 11, bw - 10, 6);
        if (rn() < .04) { g.fillStyle = 'rgba(200,160,130,.4)'; g.beginPath(); g.moveTo(x + 10 + rn() * 40, y + 6); g.lineTo(x + 60 + rn() * 40, y + 6); g.lineTo(x + 40 + rn() * 30, y + 26); g.fill(); } }
      speck(g, w, h, 900, ['rgba(60,20,10,.25)', 'rgba(255,230,200,.18)'], .6, 2, rn);
      const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, 'rgba(30,20,20,.12)'); gr.addColorStop(1, 'rgba(30,20,20,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
      if (hits) for (let i = 0; i < 4; i++) { const x = 60 + rn() * (w - 120), y = 60 + rn() * (h - 120), r = 5 + rn() * 5;
        g.fillStyle = 'rgba(200,150,120,.6)'; g.beginPath(); for (let j = 0; j < 9; j++) { const a = j / 9 * 7, rr = r * (1.4 + rn() * .6); g.lineTo(x + Math.cos(a) * rr, y + Math.sin(a) * rr); } g.fill();
        g.fillStyle = '#1e1414'; g.beginPath(); g.arc(x, y, r * .7, 0, 7); g.fill(); g.strokeStyle = 'rgba(30,20,20,.7)'; g.lineWidth = 3; g.beginPath(); g.moveTo(x, y); g.lineTo(x + (rn() - .5) * 90, y + (rn() - .5) * 90); g.stroke(); } };
    // yeso v3 (04-12): crema liso con manchas suaves y algo de suciedad, SIN rayas verticales (parecía cartón)
    const plasterTex = (base, sd) => (g, w, h) => { const rn = rn0(sd); g.fillStyle = base; g.fillRect(0, 0, w, h);
      g.save(); g.filter = 'blur(18px)'; for (let i = 0; i < 26; i++) { g.fillStyle = rn() < .55 ? 'rgba(150,120,85,.10)' : 'rgba(255,248,232,.14)'; g.beginPath(); g.ellipse(rn() * w, rn() * h, 30 + rn() * 90, 20 + rn() * 60, rn() * 3, 0, 7); g.fill(); } g.restore();
      speck(g, w, h, 1400, ['rgba(120,95,65,.10)', 'rgba(255,250,240,.12)'], .6, 2.2, rn); };
    const S = {
      brick: tex(512, 512, (g, w, h) => brickTex(g, w, h, 0)),
      brickhit: tex(512, 512, (g, w, h) => brickTex(g, w, h, 1)),
      cobble: tex(512, 512, (g, w, h) => { const rn = rn0(9); g.fillStyle = '#3a2c22'; g.fillRect(0, 0, w, h); const rows = 8, bh = h / rows, bw = w / 3;
        for (let r = 0; r < rows; r++) for (let c = -1; c < 4; c++) { const x = c * bw + (r % 2) * bw / 2, y = r * bh, k = rn();
          g.fillStyle = ['#a8907a', '#9a826c', '#b49c84', '#8c7460', '#bca690'][Math.floor(k * 5)]; g.beginPath(); g.roundRect(x + 7, y + 7, bw - 14, bh - 14, 8); g.fill();
          g.fillStyle = 'rgba(255,255,255,.14)'; g.fillRect(x + 10, y + 9, bw - 22, 5); g.fillStyle = 'rgba(40,30,20,.16)'; g.fillRect(x + 10, y + bh - 16, bw - 22, 6); }
        speck(g, w, h, 700, ['rgba(40,30,20,.25)', 'rgba(255,240,220,.15)'], .8, 2.5, rn); }),
      plaster: tex(512, 512, plasterTex('#dccaa6', 3)), plaster2: tex(512, 512, plasterTex('#d2bc96', 4)), plaster3: tex(512, 512, plasterTex('#e2d2b2', 6)),
      sandbag: tex(256, 256, (g, w, h) => { const rn = rn0(11); g.fillStyle = '#c8a070'; g.fillRect(0, 0, w, h); for (let i = 0; i < 2200; i++) { g.fillStyle = rn() < .5 ? 'rgba(110,90,50,.25)' : 'rgba(240,225,180,.25)'; g.fillRect(rn() * w, rn() * h, 4, 1.5); }
        g.strokeStyle = 'rgba(90,70,40,.6)'; g.lineWidth = 4; g.setLineDash([10, 8]); g.beginPath(); g.moveTo(0, h * .5); g.lineTo(w, h * .5); g.stroke(); g.setLineDash([]); }),
      crate: cv(512, 512, (g, w, h) => { const rn = rn0(13); g.fillStyle = '#9a6a3a'; g.fillRect(0, 0, w, h); for (let i = 0; i < 5; i++) { g.fillStyle = i % 2 ? '#a8763e' : '#8e6034'; g.fillRect(0, i * h / 5, w, h / 5 - 4); }
        speck(g, w, h, 500, ['rgba(60,30,10,.3)', 'rgba(255,220,170,.2)'], 1, 3, rn); g.strokeStyle = '#5a3a1e'; g.lineWidth = 16; g.strokeRect(8, 8, w - 16, h - 16);
        txt(g, 'FUSILES', w / 2, h * .45, 96, 'rgba(30,20,10,.85)', null, 0, 900); txt(g, 'CAL. 7,92 · 10 UD', w / 2, h * .66, 40, 'rgba(30,20,10,.75)', null, 0, 800); }),
      rooftile: tex(256, 256, (g, w, h) => { g.fillStyle = '#7a3420'; g.fillRect(0, 0, w, h); for (let r = 0; r < 4; r++) for (let c = 0; c < 5; c++) { g.fillStyle = (r + c) % 3 ? '#b4583a' : '#a44c30'; g.beginPath(); g.ellipse(c * w / 4 + (r % 2) * w / 8, r * h / 4 + h / 6, w / 9, h / 7, 0, 0, Math.PI); g.fill(); } }),
      grass: tex(512, 512, (g, w, h) => { const rn = rn0(21); g.fillStyle = '#5aae3e'; g.fillRect(0, 0, w, h); for (let i = 0; i < 2600; i++) { g.strokeStyle = ['#4a9a34', '#6ac24a', '#3e8a2c', '#7ad05a'][i % 4]; g.lineWidth = 2; const x = rn() * w, y = rn() * h; g.beginPath(); g.moveTo(x, y); g.lineTo(x + (rn() - .5) * 8, y - 8 - rn() * 10); g.stroke(); } }),
      siding: tex(256, 256, (g, w, h) => { for (let i = 0; i < 8; i++) { g.fillStyle = i % 2 ? '#a8b8c8' : '#9eaec0'; g.fillRect(0, i * h / 8, w, h / 8); g.fillStyle = 'rgba(20,30,60,.35)'; g.fillRect(0, (i + 1) * h / 8 - 5, w, 5); g.fillStyle = 'rgba(255,255,255,.25)'; g.fillRect(0, i * h / 8, w, 3); } }),
      dirt: tex(512, 512, (g, w, h) => { const rn = rn0(23); g.fillStyle = '#c08a5c'; g.fillRect(0, 0, w, h); speck(g, w, h, 2000, ['rgba(90,60,30,.25)', 'rgba(230,200,150,.25)'], 1, 4, rn); }),
      sign: cv(512, 340, (g, w, h) => { g.fillStyle = '#e8dcbc'; g.fillRect(0, 0, w, h); speck(g, w, h, 500, ['rgba(120,90,50,.25)'], 1, 3, rn0(31)); g.strokeStyle = '#3a2a1a'; g.lineWidth = 14; g.strokeRect(10, 10, w - 20, h - 20); txt(g, 'FUSILES', w / 2, h / 2, 120, '#2a1c12', null, 0, 900, 'Inter'); }),
      poster: cv(360, 500, (g, w, h) => { g.fillStyle = '#e8dcb8'; g.fillRect(0, 0, w, h); g.fillStyle = '#b8342c'; g.fillRect(20, 20, w - 40, 160); txt(g, 'AVISO', w / 2, 100, 80, '#f4ecd8'); txt(g, 'TOQUE DE QUEDA', w / 2, 250, 38, '#2a2020'); txt(g, '21:00', w / 2, 330, 90, '#2a2020'); g.fillStyle = 'rgba(80,60,40,.25)'; g.fillRect(0, h - 90, w, 90); }),
    };
    // v2 (04-12, «los ladrillos y el suelo parecen un PNG raro»): ladrillo y adoquín con RELIEVE (mapa de normales sacado de un mapa de alturas
    // dibujado a la vez que el color), más resolución, colores apagados como la referencia, aristas gastadas y adoquines pequeños grisáceos.
    const H2N = (hc, k = 3) => { const w = hc.width, h = hc.height, src = hc.getContext('2d').getImageData(0, 0, w, h).data, c = document.createElement('canvas'); c.width = w; c.height = h;
      const g = c.getContext('2d'), out = g.createImageData(w, h), d = out.data, H = (x, y) => src[(((y + h) % h) * w + ((x + w) % w)) * 4] / 255;
      for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const nx = -(H(x + 1, y) - H(x - 1, y)) * k, ny = (H(x, y + 1) - H(x, y - 1)) * k, l = Math.hypot(nx, ny, 1), i = (y * w + x) * 4;
        d[i] = (nx / l * .5 + .5) * 255; d[i + 1] = (ny / l * .5 + .5) * 255; d[i + 2] = (1 / l * .5 + .5) * 255; d[i + 3] = 255; }
      g.putImageData(out, 0, 0); const t = new T.CanvasTexture(c); t.wrapS = t.wrapT = T.RepeatWrapping; t.anisotropy = 16; return t; };
    const pair = (w, h, f) => { const c = document.createElement('canvas'), hc = document.createElement('canvas'); c.width = hc.width = w; c.height = hc.height = h; f(c.getContext('2d'), hc.getContext('2d'), w, h); return [REP(c), hc]; };
    const chip = (g, x, y, bw, bh, r, rn) => { g.beginPath(); const n = 22; for (let i = 0; i < n; i++) { const t = i / n, side = Math.floor(t * 4), u = t * 4 - side, j = (rn() - .5) * 3 + (rn() < .06 ? -rn() * 9 : 0);
        const [px, py] = side === 0 ? [x + u * bw, y - j] : side === 1 ? [x + bw + j, y + u * bh] : side === 2 ? [x + bw - u * bw, y + bh + j] : [x - j, y + bh - u * bh]; i ? g.lineTo(px, py) : g.moveTo(px, py); } g.closePath(); };
    // ladrillo v3 (04-12, comparado con la referencia): naranja vivo, junta CLARA gris-beige, ladrillos de tamaño desigual,
    // manchas de hollín grandes y difusas, polvo claro y agujeros de bala pequeños (agujero negro + desconchón claro + halo gris).
    const bulletHole = (g, gh, x, y, r, rn) => { g.save(); g.filter = 'blur(' + (r * .9).toFixed(0) + 'px)'; g.fillStyle = 'rgba(45,38,36,.45)'; g.beginPath(); g.ellipse(x, y + r * .4, r * 2.6, r * 2.2, 0, 0, 7); g.fill(); g.restore();
      g.fillStyle = '#d9a27a'; g.beginPath(); for (let j = 0; j < 11; j++) { const a = j / 11 * 6.283, rr = r * (1.1 + rn() * .7); g.lineTo(x + Math.cos(a) * rr, y + Math.sin(a) * rr); } g.closePath(); g.fill();
      g.fillStyle = '#8e4e34'; g.beginPath(); g.arc(x, y, r * .62, 0, 7); g.fill(); g.fillStyle = '#1a1210'; g.beginPath(); g.arc(x + r * .05, y + r * .08, r * .42, 0, 7); g.fill();
      gh.save(); gh.filter = 'blur(2px)'; gh.fillStyle = '#5a5a5a'; gh.beginPath(); gh.arc(x, y, r * 1.3, 0, 7); gh.fill(); gh.fillStyle = '#000'; gh.beginPath(); gh.arc(x, y, r * .55, 0, 7); gh.fill(); gh.restore(); };
    const brick2 = hits => pair(2048, 2048, (g, gh, w, h) => { const rn = rn0(hits ? 17 : 5), rows = 24, bh = h / rows, M = 7;
      g.fillStyle = '#ab9e8c'; g.fillRect(0, 0, w, h); speck(g, w, h, 16000, ['rgba(80,70,60,.3)', 'rgba(230,222,205,.3)'], .6, 2.4, rn);
      gh.fillStyle = '#000'; gh.fillRect(0, 0, w, h);
      const COL = ['#b8492c', '#c45732', '#a8422a', '#cf6842', '#9c3b27', '#bb5c38', '#8c3526', '#c9744c', '#b04e30', '#d27a50'];
      for (let r = 0; r < rows; r++) { let x = -rn() * 120; while (x < w) { const bw = 200 + rn() * 110, y = r * bh + M + (rn() - .5) * 3, ww = bw - 2 * M, hh = bh - 2 * M + (rn() - .5) * 4, base = COL[Math.floor(rn() * COL.length)];
          for (const ox of [0, -w]) { const X = x + ox + M; if (X + ww < 0) continue;
            g.save(); chip(g, X, y, ww, hh, 0, rn); g.clip(); g.fillStyle = base; g.fillRect(X - 10, y - 10, ww + 20, hh + 20);
            const gr = g.createLinearGradient(X, y, X, y + hh); gr.addColorStop(0, 'rgba(255,225,190,.22)'); gr.addColorStop(.35, 'rgba(0,0,0,0)'); gr.addColorStop(1, 'rgba(50,12,5,.25)'); g.fillStyle = gr; g.fillRect(X, y, ww, hh);
            for (let i = 0; i < 4; i++) { g.fillStyle = rn() < .5 ? 'rgba(70,25,10,.13)' : 'rgba(255,210,170,.12)'; g.beginPath(); g.ellipse(X + rn() * ww, y + rn() * hh, 18 + rn() * 50, 6 + rn() * 14, 0, 0, 7); g.fill(); }
            for (let i = 0; i < 60; i++) { g.fillStyle = rn() < .5 ? 'rgba(50,18,8,.35)' : 'rgba(255,225,195,.28)'; g.fillRect(X + rn() * ww, y + rn() * hh, 1 + rn() * 2.5, 1 + rn() * 2.5); }
            g.restore(); g.strokeStyle = 'rgba(60,25,15,.35)'; g.lineWidth = 2; chip(g, X, y, ww, hh, 0, rn); g.stroke();
            gh.save(); gh.filter = 'blur(4px)'; chip(gh, X + 2, y + 2, ww - 4, hh - 4, 0, rn); gh.fillStyle = '#fff'; gh.fill(); gh.restore();
            gh.fillStyle = 'rgba(0,0,0,.1)'; for (let i = 0; i < 22; i++) { gh.beginPath(); gh.arc(X + rn() * ww, y + rn() * hh, 1 + rn() * 2, 0, 7); gh.fill(); } }
          x += bw; } }
      // hollín y polvo: manchas grandes y difusas por encima de varias hiladas
      g.save(); g.filter = 'blur(40px)'; for (let i = 0; i < (hits ? 14 : 9); i++) { g.fillStyle = rn() < .6 ? 'rgba(35,28,28,.42)' : 'rgba(225,210,190,.24)'; g.beginPath(); g.ellipse(rn() * w, rn() * h, 80 + rn() * 200, 50 + rn() * 140, rn() * 3, 0, 7); g.fill(); } g.restore();
      for (let i = 0; i < (hits ? 16 : 4); i++) bulletHole(g, gh, 80 + rn() * (w - 160), 80 + rn() * (h - 160), 9 + rn() * 8, rn); });
    // adoquín v3 (04-12): piezas rectangulares gris claro a matajunta, junta gris media (no negra), como la referencia
    const cobble2 = () => pair(1024, 1024, (g, gh, w, h) => { const rn = rn0(9), rows = 12, bh = h / rows;
      g.fillStyle = '#77726a'; g.fillRect(0, 0, w, h); speck(g, w, h, 5000, ['rgba(40,35,30,.3)', 'rgba(200,195,185,.3)'], .6, 2, rn); gh.fillStyle = '#000'; gh.fillRect(0, 0, w, h);
      for (let r = 0; r < rows; r++) { let x = -(r % 2) * 90 - rn() * 30; while (x < w) { const bw = 160 + rn() * 50, y = r * bh + 6, hh = bh - 12, ww = bw - 12, k = rn();
          const base = ['#b3afa5', '#a6a298', '#bfbbb1', '#9d998f', '#aea89a', '#bab4a6', '#a29c90'][Math.floor(k * 7)];
          for (const ox of [0, -w]) { if (x + ox + ww < 0) continue; g.save(); g.beginPath(); g.roundRect(x + ox, y, ww, hh, 10); g.clip(); g.fillStyle = base; g.fillRect(x + ox, y, ww, hh);
            const gr = g.createLinearGradient(x + ox, y, x + ox, y + hh); gr.addColorStop(0, 'rgba(255,252,240,.25)'); gr.addColorStop(.4, 'rgba(0,0,0,0)'); gr.addColorStop(1, 'rgba(30,25,20,.22)'); g.fillStyle = gr; g.fillRect(x + ox, y, ww, hh);
            for (let i = 0; i < 50; i++) { g.fillStyle = rn() < .5 ? 'rgba(50,45,40,.28)' : 'rgba(255,250,240,.25)'; g.fillRect(x + ox + rn() * ww, y + rn() * hh, 1 + rn() * 2, 1 + rn() * 2); } g.restore();
            g.strokeStyle = 'rgba(50,45,40,.35)'; g.lineWidth = 2; g.beginPath(); g.roundRect(x + ox, y, ww, hh, 10); g.stroke();
            gh.save(); gh.filter = 'blur(5px)'; gh.beginPath(); gh.roundRect(x + ox + 3, y + 3, ww - 6, hh - 6, 12); gh.fillStyle = '#e0e0e0'; gh.fill(); gh.filter = 'blur(10px)'; gh.beginPath(); gh.ellipse(x + ox + ww / 2, y + hh / 2, ww * .32, hh * .25, 0, 0, 7); gh.fillStyle = '#fff'; gh.fill(); gh.restore(); }
          x += bw; } }
      g.save(); g.filter = 'blur(25px)'; for (let i = 0; i < 18; i++) { g.fillStyle = rn() < .6 ? 'rgba(60,50,40,.12)' : 'rgba(240,235,225,.12)'; g.beginPath(); g.ellipse(rn() * w, rn() * h, 60 + rn() * 120, 30 + rn() * 70, rn() * 3, 0, 7); g.fill(); } g.restore(); });
    // lamas de las contraventanas (gris azulado, como la referencia)
    const louver = () => pair(256, 256, (g, gh, w, h) => { const n = 6, sh = h / n; for (let i = 0; i < n; i++) { const y = i * sh, gr = g.createLinearGradient(0, y, 0, y + sh);
        gr.addColorStop(0, '#9aaabb'); gr.addColorStop(.25, '#7c8ea2'); gr.addColorStop(.85, '#64768a'); gr.addColorStop(1, '#3e4a58'); g.fillStyle = gr; g.fillRect(0, y, w, sh);
        const g2 = gh.createLinearGradient(0, y, 0, y + sh); g2.addColorStop(0, '#fff'); g2.addColorStop(.9, '#404040'); g2.addColorStop(1, '#000'); gh.fillStyle = g2; gh.fillRect(0, y, w, sh); }
      speck(g, w, h, 300, ['rgba(30,40,50,.2)', 'rgba(255,255,255,.15)'], .6, 1.6, rn0(41)); });
    const dirt2 = () => pair(1024, 1024, (g, gh, w, h) => { const rn = rn0(23); g.fillStyle = '#b48a62'; g.fillRect(0, 0, w, h); gh.fillStyle = '#808080'; gh.fillRect(0, 0, w, h);
      for (let i = 0; i < 60; i++) { g.fillStyle = rn() < .5 ? 'rgba(90,60,35,.12)' : 'rgba(235,205,160,.12)'; g.beginPath(); g.ellipse(rn() * w, rn() * h, 40 + rn() * 120, 30 + rn() * 80, rn() * 3, 0, 7); g.fill(); }
      for (let i = 0; i < 900; i++) { const x = rn() * w, y = rn() * h, r = 2 + rn() * 7; g.fillStyle = ['#8e7258', '#a08466', '#6e5844', '#c2a482'][i % 4]; g.beginPath(); g.ellipse(x, y, r, r * .75, rn() * 3, 0, 7); g.fill(); gh.fillStyle = '#fff'; gh.beginPath(); gh.arc(x, y, r * .8, 0, 7); gh.fill(); }
      speck(g, w, h, 5000, ['rgba(70,45,25,.3)', 'rgba(250,230,200,.25)'], .5, 1.8, rn); gh.filter = 'blur(2px)'; gh.drawImage(gh.canvas, 0, 0); });
    { const [bc, bh] = brick2(0), [hc, hh] = brick2(1), [cc, ch] = cobble2(), [dc, dh] = dirt2(), [lc, lh] = louver(); S.brick = bc; S.brickhit = hc; S.cobble = cc; S.dirt = dc; S.shutter = lc;
      // yeso: relieve de enlucido (manchas suaves, grietas finas y desconchones)
      const plasterH = sd => { const c = document.createElement('canvas'); c.width = c.height = 512; const g = c.getContext('2d'), rn = rn0(sd + 40); g.fillStyle = '#808080'; g.fillRect(0, 0, 512, 512);
        for (let i = 0; i < 260; i++) { g.fillStyle = rn() < .5 ? 'rgba(255,255,255,.08)' : 'rgba(0,0,0,.08)'; g.beginPath(); g.ellipse(rn() * 512, rn() * 512, 8 + rn() * 40, 6 + rn() * 30, rn() * 3, 0, 7); g.fill(); }
        speck(g, 512, 512, 4000, ['rgba(0,0,0,.25)', 'rgba(255,255,255,.25)'], .5, 1.6, rn);
        g.strokeStyle = 'rgba(0,0,0,.7)'; g.lineWidth = 1.5; for (let i = 0; i < 6; i++) { let x = rn() * 512, y = rn() * 512; g.beginPath(); g.moveTo(x, y); for (let k = 0; k < 6; k++) { x += (rn() - .5) * 40; y += 8 + rn() * 20; g.lineTo(x, y); } g.stroke(); }
        for (let i = 0; i < 4; i++) { g.fillStyle = 'rgba(0,0,0,.5)'; g.beginPath(); const x = rn() * 512, y = rn() * 512; for (let j = 0; j < 9; j++) { const a = j / 9 * 7, r = 10 + rn() * 22; g.lineTo(x + Math.cos(a) * r, y + Math.sin(a) * r * .7); } g.fill(); }
        const c2 = document.createElement('canvas'); c2.width = c2.height = 512; const g2 = c2.getContext('2d'); g2.filter = 'blur(1.5px)'; g2.drawImage(c, 0, 0); return c2; };
      const NM = { shutter: H2N(lh, 3), brick: H2N(bh, 5), brickhit: H2N(hh, 5), cobble: H2N(ch, 3), dirt: H2N(dh, 2.5), plaster: H2N(plasterH(1), 3), plaster2: H2N(plasterH(2), 3), plaster3: H2N(plasterH(3), 3) };
      for (const k in NM) if (SIGN[k]) { SIGN[k].normalMap = NM[k]; SIGN[k].normalScale = new T.Vector2(1.6, 1.6); SIGN[k].roughness = .85; } }
    for (const k in S) if (SIGN[k]) { SIGN[k].map = S[k]; SIGN[k].needsUpdate = true; }
  }

  // ---------- carga del GLB, sitios, haces de luz y polvo ----------
  const G = {}, SITES = {}; ['street', 'garden'].forEach(n => { SITES[n] = new T.Group(); SITES[n].visible = false; scene.add(SITES[n]); });
  const READY_W = new Promise((resolve, reject) => {
    const b64 = window.GLB80, bin = atob(b64), buf = new Uint8Array(bin.length); for (let i = 0; i < bin.length; i++) buf[i] = bin.charCodeAt(i);
    Promise.resolve(document.fonts && document.fonts.load ? document.fonts.load('900 100px Inter') : 0).then(() => new GLTFLoader().parse(buf.buffer, '', gl => {
      gl.scene.children.slice().forEach(o => { G[o.name] = o; });
      Object.values(G).forEach(o => meshesOf(o).forEach(me => { me.material = Array.isArray(me.material) ? me.material.map(toon) : toon(me.material); me.castShadow = true; me.receiveShadow = true; }));
      Object.values(G).forEach(o => meshesOf(o).forEach(me => { const nm = (Array.isArray(me.material) ? me.material[0] : me.material).name; if (PAINTED.test(nm) && !me.geometry.attributes.uv) { if (TILE[nm]) boxUV(me.geometry, TILE[nm]); else planarUV(me.geometry, nm); } }));
      ['street_floor', 'garden_floor'].forEach(n => G[n] && meshesOf(G[n]).forEach(me => me.castShadow = false));
      // contorno de tinta en todo el decorado (como las referencias): casco invertido con normales suavizadas; sin suelos, cristales, luces ni manchas
      Object.keys(G).forEach(n => { if (/floor|beam|pool/.test(n)) return; meshesOf(G[n]).forEach(me => { const ms = Array.isArray(me.material) ? me.material : [me.material]; if (ms.every(m => /^(stain|glassw|lamp|fire|snow|win_day|win_snow|fluor|tvscreen)$/.test(m.name))) return;
        const h = new T.Mesh(hullOf(me.geometry), inkM); h.userData.ink = 1; h.castShadow = false; h.receiveShadow = false; me.add(h); }); });
      paintSigns(); build(); resolve(); }, e => reject(e)));
  });
  function boxUV(geo, tile) { const p = geo.attributes.position, n = geo.attributes.normal, uv = new Float32Array(p.count * 2);
    for (let i = 0; i < p.count; i++) { const nx = Math.abs(n.getX(i)), ny = Math.abs(n.getY(i)), nz = Math.abs(n.getZ(i)); let u, v;
      if (ny >= nx && ny >= nz) { u = p.getX(i); v = p.getZ(i); } else if (nx >= nz) { u = p.getZ(i); v = p.getY(i); } else { u = p.getX(i); v = p.getY(i); }
      uv[i * 2] = u / tile; uv[i * 2 + 1] = v / tile; }
    geo.setAttribute('uv', new T.BufferAttribute(uv, 2)); }
  // UV plana sobre la cara grande; en cajas finas (carteles en paredes laterales) el eje fino se ignora y se respeta la orientación (texto legible)
  function planarUV(geo, nm) { const p = geo.attributes.position, uv = new Float32Array(p.count * 2); geo.computeBoundingBox(); const bb = geo.boundingBox, sz = bb.getSize(new T.Vector3());
    const ax = nm === 'sack' ? ['x', 'y'] : sz.z <= sz.x && sz.z <= sz.y ? ['x', 'y'] : (sz.x <= sz.y && sz.x <= sz.z ? ['z', 'y'] : ['x', 'z']);
    const flipU = ax[0] === 'z' && bb.min.x > 0;    // pared derecha mirando a −x: invertir para que el texto no salga en espejo
    for (let i = 0; i < p.count; i++) { let u = (p['get' + ax[0].toUpperCase()](i) - bb.min[ax[0]]) / Math.max(1e-6, sz[ax[0]]); if (ax[0] === 'z') u = flipU ? u : 1 - u; uv[i * 2] = u; uv[i * 2 + 1] = (p['get' + ax[1].toUpperCase()](i) - bb.min[ax[1]]) / Math.max(1e-6, sz[ax[1]]); }
    geo.setAttribute('uv', new T.BufferAttribute(uv, 2)); }
  const grad = (stops, w = 64, h = 256) => { const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'), gr = g.createLinearGradient(0, 0, 0, h); stops.forEach(([o, col]) => gr.addColorStop(o, col)); g.fillStyle = gr; g.fillRect(0, 0, w, h);
    const gx = g.createLinearGradient(0, 0, w, 0); gx.addColorStop(0, 'rgba(0,0,0,1)'); gx.addColorStop(.5, 'rgba(0,0,0,0)'); gx.addColorStop(1, 'rgba(0,0,0,1)'); g.globalCompositeOperation = 'destination-out'; g.fillStyle = gx; g.fillRect(0, 0, w, h); return new T.CanvasTexture(c); };
  const beamTex = grad([[0, 'rgba(255,255,255,.9)'], [1, 'rgba(255,255,255,0)']]);
  const dotTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 64; const g = c.getContext('2d'), gr = g.createRadialGradient(32, 32, 0, 32, 32, 32); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(.25, 'rgba(255,255,255,.7)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, 64, 64); return new T.CanvasTexture(c); })();
  const BEAMS = [], MOTES = [];
  function beam(site, from, to, col, w0 = .4, w1 = 1.2, op = .2) { const L = from.distanceTo(to), geo = new T.CylinderGeometry(w0, w1, L, 24, 1, true); geo.translate(0, -L / 2, 0);
    const m = new T.Mesh(geo, new T.MeshBasicMaterial({ map: beamTex, color: col, transparent: true, depthWrite: false, blending: T.AdditiveBlending, opacity: op, side: T.DoubleSide, fog: false }));
    m.position.copy(from); m.lookAt(to); m.rotateX(-Math.PI / 2); m.renderOrder = 3; SITES[site].add(m); return m; }
  function pool(site, x, y, z, r, col, op = .5, sx = 1) { const m = new T.Mesh(new T.CircleGeometry(r, 40), new T.MeshBasicMaterial({ map: dotTex, color: col, transparent: true, depthWrite: false, blending: T.AdditiveBlending, opacity: op, fog: false }));
    m.rotation.x = -Math.PI / 2; m.scale.x = sx; m.position.set(x, y, z); m.renderOrder = 2; SITES[site].add(m); return m; }
  function motes(site, cx, cz, w, d, h, n, col, size = .05) { const geo = new T.BufferGeometry(), pos = new Float32Array(n * 3), rn = rn0(41 + n); for (let i = 0; i < n; i++) pos.set([cx + (rn() - .5) * w, .3 + rn() * h, cz + (rn() - .5) * d], i * 3);
    geo.setAttribute('position', new T.BufferAttribute(pos, 3)); const p = new T.Points(geo, new T.PointsMaterial({ size, map: dotTex, color: col, transparent: true, depthWrite: false, blending: T.AdditiveBlending, fog: false, opacity: .8 })); p.renderOrder = 4; SITES[site].add(p); MOTES.push(p); return p; }
  function build() {
    Object.keys(G).forEach(n => { const st = n.split('_')[0]; if (SITES[st]) SITES[st].add(G[n]); });
    // calle: polvo en el aire, humo lejano de los incendios (columnas suaves), luz cálida de tarde
    motes('street', 4, 6, 10, 14, 3.5, 260, '#fff0d0', .05);
    motes('street', 18, 0, 30, 8, 5, 300, '#ffe8c0', .07);
    { const n = 5; for (let i = 0; i < n; i++) { const m = new T.Mesh(new T.SphereGeometry(1, 16, 12), new T.MeshBasicMaterial({ map: dotTex, color: '#8a7a6a', transparent: true, opacity: .0, depthWrite: false, fog: true })); m.userData.smoke = i; m.visible = false; SITES.street.add(m); } }
    { const smk = new T.CanvasTexture((() => { const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d'); const rn = rn0(77);
        for (let i = 0; i < 40; i++) { const x = 128 + (rn() - .5) * 120, y = 128 + (rn() - .5) * 150, r = 30 + rn() * 50, gr = g.createRadialGradient(x, y, 0, x, y, r); gr.addColorStop(0, 'rgba(70,62,58,.55)'); gr.addColorStop(1, 'rgba(70,62,58,0)'); g.fillStyle = gr; g.fillRect(0, 0, 256, 256); } return c; })());
      // columnas de humo como la referencia: base oscura y estrecha que sube y se abre, inclinada por el viento
      [[-14, -70, 1.0], [16, -78, 1.25], [34, -62, .8], [-30, -44, .7]].forEach(([x, z, k]) => { for (let j = 0; j < 9; j++) { const t = j / 8, sp = new T.Sprite(new T.SpriteMaterial({ map: smk, color: new T.Color().setScalar(.75 + t * .5), transparent: true, opacity: .95 - t * .35, depthWrite: false, fog: false }));
        sp.position.set(x + t * t * 10 * k, (4 + t * 26) * k, z); const sc = (5 + t * 14) * k; sp.scale.set(sc, sc * 1.1, 1); sp.material.rotation = j * 1.3; SITES.street.add(sp); } }); }
    motes('garden', 1000, -2, 12, 8, 2.5, 100, '#ffffff', .05);
    addLights(); }
  const SNOW = [], STOVE = []; let STOVE_ON = 1;
  const POOLS = () => {};
  function addLights() {
    const PL = (site, c, i, x, y, z, d = 18) => { const l = new T.PointLight(c, i, d, 1.6); l.position.set(x, y, z); SITES[site].add(l); return l; };
    PL('street', '#ffe6c0', 4, 0, 2.6, 9, 9); PL('street', '#fff2d8', 3, 1, 2.2, 3, 10); PL('street', '#ffd8a0', 5, 31, 2.4, 0, 9);
    PL('garden', '#fff4d8', 4, 1000, 3, 3, 20); }
  function site(n) { Object.keys(SITES).forEach(k => SITES[k].visible = k === n); sky.visible = true; }
  const doorMode = m => { if (!G.door_real) return; G.door_real.visible = m !== 'mural'; G.door_mural.visible = m === 'mural'; };
  const showBoxes = n => Object.keys(G).forEach(k => { const m = /^barn_bx(\d+)/.exec(k); if (m) G[k].visible = +m[1] < n; });
  const setDay = n => { DAYN = n; if (DG && SIGN.daysign) { drawDay(DG, 360, 260, n); SIGN.daysign.map.needsUpdate = true; } };

  // ---------- ambientes (color según la emoción) ----------
  const MOODS = {
    calle: { sun: '#ffe2b8', sunI: 1.8, dir: [.45, .7, .55], hemi: '#f0e0c8', ground: '#6a4a30', hemiI: .65, fog: '#c8ccd0', fogD: .006, top: '#3a7ad6', hor: '#c4dcf2', bloom: .14, tint: [1.0, .95, .88], sat: 1.08 },
    calleTensa: { sun: '#ffdcb0', sunI: 1.7, dir: [.45, .7, .55], hemi: '#e8d8c0', ground: '#5a3e2a', hemiI: .6, fog: '#c8ccd0', fogD: .007, top: '#3a7ad6', hor: '#c4dcf2', bloom: .12, tint: [1.0, .95, .88], sat: 1.08 },
    nido: { sun: '#ffe6c0', sunI: 2.6, dir: [-.55, .75, .45], hemi: '#d8c8b0', ground: '#4a3424', hemiI: .45, fog: '#c8ccd0', fogD: .004, top: '#3a7ad6', hor: '#c4dcf2', bloom: .12, tint: [1.0, .95, .88], sat: 1.12 },
    papel: { sun: '#ffffff', sunI: 2.0, dir: [.3, .8, .6], hemi: '#ffffff', ground: '#d8d0c0', hemiI: 1.0, fog: '#f4efe2', fogD: 0, top: '#f4efe2', hor: '#f4efe2', bloom: .05, tint: [1.0, 1.0, 1.0], sat: 1.15 },
    jardin: { sun: '#fff4d0', sunI: 1.7, dir: [-.4, .7, .5], hemi: '#d8ecff', ground: '#4caf3a', hemiI: .9, fog: '#e8f0e0', fogD: .002, top: '#3fa0f0', hor: '#bfe4ff', bloom: .2, tint: [1.0, 1.0, 1.0], sat: 1.2 },
    establo: { sun: '#fff4e0', sunI: 1.6, dir: [.5, .7, .6], hemi: '#eaf2ff', ground: '#7a5a38', hemiI: .7, fog: '#e8dcc4', fogD: 0, top: '#8d98a8', hor: '#d4dae2', bloom: .18, tint: [1.0, 1.0, 1.0], sat: 1.25 },
    establo27: { sun: '#ffb870', sunI: 2.0, dir: [.5, .7, .6], hemi: '#ffd8b0', ground: '#7a4a6a', hemiI: .8, fog: '#e0c090', fogD: 0, top: '#8d98a8', hor: '#d4dae2', bloom: .35, tint: [1.14, 1.0, .82], sat: 1.32 },
    noche: { sun: '#4a6fb0', sunI: .12, dir: [-.4, .8, .5], hemi: '#2a3e6a', ground: '#1a1410', hemiI: .35, fog: '#1c2a48', fogD: .022, top: '#0c1630', hor: '#25335a', bloom: .5, tint: [.92, .98, 1.08], sat: 1.0, night: 1 },
    nieve: { sun: '#ffe8c8', sunI: 1.2, dir: [-.5, .4, .5], hemi: '#c8d8f0', ground: '#6e8cc8', hemiI: .8, fog: '#d8dee8', fogD: .004, top: '#2b3f7a', hor: '#f4b98a', bloom: .15, tint: [.98, 1.0, 1.03], sat: 1.2 },
    nieveCub: { sun: '#e8eef8', sunI: .7, dir: [-.3, .8, .4], hemi: '#d8e0ec', ground: '#6e8cc8', hemiI: 1.0, fog: '#c8d0dc', fogD: .012, top: '#8a9ab8', hor: '#d8dee8', bloom: .12, tint: [.98, 1.0, 1.03], sat: 1.15 },
    prado: { sun: '#ffe066', sunI: 1.6, dir: [-.5, .7, .4], hemi: '#cfe8ff', ground: '#4caf3a', hemiI: .9, fog: '#e8f0d8', fogD: .003, top: '#3fa0f0', hor: '#9ad8ff', bloom: .3, tint: [1.0, 1.0, .98], sat: 1.25},
    sueno: { sun: '#ffd9a0', sunI: .9, dir: [.3, .9, .5], hemi: '#1e2b4a', ground: '#1e2b4a', hemiI: .45, fog: '#1e2b4a', fogD: .035, top: '#000', hor: '#000', bloom: .6, tint: [.95, .98, 1.05], sat: 1.15 },
    tele: { sun: '#4a6fb0', sunI: .2, dir: [-.4, .8, .5], hemi: '#2a3e6a', ground: '#1a1410', hemiI: .3, fog: '#1c2a48', fogD: .02, top: '#0c1630', hor: '#25335a', bloom: .5, tint: [.97, 1.0, 1.04], sat: 1.0, night: 1 },
    vecino: { sun: '#ff9a50', sunI: 1.5, dir: [-.4, .8, .4], hemi: '#9ab0e0', ground: '#4a3428', hemiI: .55, fog: '#a89078', fogD: 0, top: '#000', hor: '#000', bloom: .3, tint: [1.04, .99, .94], sat: 1.25},
    vecinoMal: { sun: '#ff8a40', sunI: 1.2, dir: [-.4, .8, .4], hemi: '#7a90c0', ground: '#3a2a20', hemiI: .45, fog: '#a89078', fogD: 0, top: '#000', hor: '#000', bloom: .25, tint: [.98, .97, 1.0], sat: 1.0},
    vecinoFrio: { sun: '#7aa8ff', sunI: 1.1, dir: [.5, .7, .4], hemi: '#6a80c0', ground: '#1e2438', hemiI: .6, fog: '#1e2438', fogD: 0, top: '#000', hor: '#000', bloom: .45, tint: [.9, .98, 1.14], sat: 1.15},
    tienda: { sun: '#ffb45a', sunI: 1.0, dir: [-.3, .9, .5], hemi: '#fff0d8', ground: '#6a4a28', hemiI: .5, fog: '#d8c8b0', fogD: 0, top: '#000', hor: '#000', bloom: .1, tint: [1.03, 1.0, .96], sat: 1.25},
    pasillo: { sun: '#ffc88a', sunI: .3, dir: [-.6, .7, .2], hemi: '#eef0ff', ground: '#a89878', hemiI: .45, fog: '#d8c8b0', fogD: .006, top: '#000', hor: '#000', bloom: .18, tint: [1.03, 1.0, .97], sat: 1.1 },
  };
  let MOOD = 'calle';
  function setMood(m) { if (!MOODS[m]) m = 'calle'; MOOD = m; const Mo = MOODS[m]; sun.color.set(Mo.sun); sun.intensity = Mo.sunI; SUN.set(...Mo.dir).normalize(); hemi.color.set(Mo.hemi); hemi.groundColor.set(Mo.ground); hemi.intensity = Mo.hemiI;
    scene.fog.color.set(Mo.fog); scene.fog.density = Mo.fogD; skyU.top.value.set(Mo.top); skyU.hor.value.set(Mo.hor); bloom.strength = Mo.bloom;
    gradeMat.uniforms.tint.value.set(...(Mo.tint || [1, 1, 1])); gradeMat.uniforms.sat.value = Mo.sat ?? 1.1;
    const nt = Mo.night ? 1 : 0; if (WS && nt !== NIGHT) { NIGHT = nt; drawWin(WS, 512, 512, NIGHT); SIGN.win_snow.map.needsUpdate = true; }
    BARNL.forEach(l => l.intensity = l.userData.base * (Mo.night ? 1.4 : 1)); }
  const BARNL = [];
  function setCam(pos, look, fov = 40, focus = null, ap = .0004) { camera.fov = fov; camera.updateProjectionMatrix(); camera.position.copy(pos); camera.lookAt(look); camera.updateMatrixWorld(); sky.position.copy(camera.position);
    const D = Math.max(14, Math.min(80, pos.distanceTo(look) * 1.3)); const sc = sun.shadow.camera; if (sc.right !== D) { sc.left = -D; sc.right = D; sc.top = D; sc.bottom = -D; sc.near = 1; sc.far = D * 6; sc.updateProjectionMatrix(); }
    sun.position.copy(look).addScaledVector(SUN, D * 3); sun.target.position.copy(look); sun.target.updateMatrixWorld(); dof.uniforms.focus.value = focus ?? pos.distanceTo(look); dof.uniforms.aperture.value = ap; }
  function proj(p) { const v = p.clone(), cs = v.clone().applyMatrix4(camera.matrixWorldInverse), d = -cs.z; v.project(camera); const ppm = (H / 2) / (d * Math.tan(camera.fov * Math.PI / 360)); return { x: (v.x + 1) / 2 * W, y: (1 - v.y) / 2 * H, d, ppm, ok: d > .1 }; }
  // ---------- post: brillo, desenfoque de fondo, color ----------
  const comp = new EffectComposer(R, new T.WebGLRenderTarget(W, H, { samples: 4, type: T.HalfFloatType })); comp.setSize(W, H); comp.addPass(new RenderPass(scene, camera));
  const bloom = new UnrealBloomPass(new T.Vector2(W / 2, H / 2), .5, .45, .93); comp.addPass(bloom);
  const dof = new BokehPass(scene, camera, { focus: 8, aperture: .0004, maxblur: .014 }); comp.addPass(dof); comp.addPass(new OutputPass());
  const gradeMat = new T.ShaderMaterial({ uniforms: { tDiffuse: { value: null }, tint: { value: new T.Vector3(1.03, 1, .97) }, sat: { value: 1.12 } }, depthTest: false, depthWrite: false, vertexShader: 'varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.,1.); }',
    fragmentShader: 'uniform sampler2D tDiffuse; uniform vec3 tint; uniform float sat; varying vec2 vUv; void main(){ vec3 c=texture2D(tDiffuse,vUv).rgb; c=c/(1.+max(c-.85,0.)*.9); c=clamp(c,0.,1.); float l=dot(c,vec3(.299,.587,.114)); c=clamp(mix(vec3(l),c,sat),0.,1.); c=c*c*(3.-2.*c)*.25+c*.75; c*=tint; float v=smoothstep(1.15,.35,length(vUv-.5)*1.6); c*=.7+.3*v; gl_FragColor=vec4(c,1.); }' });
  const gq = new T.Mesh(new T.PlaneGeometry(2, 2), gradeMat); gq.frustumCulled = false; const gScene = new T.Scene(); gScene.add(gq); const gCam = new T.OrthographicCamera(-1, 1, 1, -1, 0, 1);
  comp.addPass({ enabled: true, needsSwap: true, clear: false, renderToScreen: false, setSize() { }, dispose() { }, render(r, write, read) { gradeMat.uniforms.tDiffuse.value = read.texture; r.setRenderTarget(this.renderToScreen ? null : write); r.render(gScene, gCam); } });
  function render() { comp.render(); }
  function setTime(t) { STOVE.forEach(l => l.intensity = STOVE_ON * l.userData.base * (.85 + .15 * Math.sin(t * 8 * 2 * Math.PI))); skyU.time.value = t; uTime.value = t; TICK.forEach(f => f(t)); SNOW.forEach(p => { p.position.y = -((t * .9) % 12); p.position.x = Math.sin(t * .3) * .5; });
    if (TVG && SIGN.tvscreen) { drawTV(TVG, 440, 360, t); SIGN.tvscreen.map.needsUpdate = true; } MOTES.forEach((p, i) => { p.position.y = Math.sin(t * .4 + i) * .15; p.position.x = Math.sin(t * .23 + i * 2) * .3; }); }
  return { stove: v => { STOVE_ON = v; }, setChalk, doorMode, showBoxes, setDay, T, scene, camera, R, comp, setCam, proj, render, setTime, setMood, site, SUN, G, SITES, READY_W, sky, dof, bloom, TICK, get mood() { return MOOD; } };
})();
