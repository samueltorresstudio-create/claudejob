// 80 · FUSIL v3 al nivel de la referencia (ficha en ANALISIS_REF §2 y recortes ref1201/hi/rifle_zoom.jpg).
// La referencia es 3D con SOMBREADO DE DIBUJO (cel): 3 tonos limpios por pieza, raya de brillo blanca y nítida a lo largo
// de cada tubo, sombras moradas y contorno fino azul noche. Eso es lo que hacía que el nuestro pareciera «una tubería».
// Sustituye P3D.rifle / P3D.setBend / P3D.mirror y deja P3D.toon para el casco, la ametralladora, etc.
(() => {
  const T = THREE, V3 = (x, y, z) => new T.Vector3(x, y, z), P = window.P3D;
  // ---------- material de dibujo (cel) ----------
  const TV = `varying vec3 vN; varying vec3 vP; varying vec2 vUv;
    void main(){ vUv=uv; vec4 mv=modelViewMatrix*vec4(position,1.); vN=normalize(normalMatrix*normal); vP=mv.xyz; gl_Position=projectionMatrix*mv; }`;
  const TF = `uniform vec3 cL,cM,cD,cS,cR; uniform vec3 L; uniform float tA,tB,sP,sT,sA,rA,chrome,useMap,op; uniform sampler2D map;
    varying vec3 vN; varying vec3 vP; varying vec2 vUv;
    float st(float e,float x){ float w=fwidth(x)*.9+1e-4; return smoothstep(e-w,e+w,x); }
    void main(){ vec3 n=normalize(vN); if(!gl_FrontFacing) n=-n; vec3 v=normalize(-vP); vec3 l=normalize(L);
      float d=dot(n,l); vec3 c=mix(cD, mix(cM,cL,st(tA,d)), st(tB,d));
      if(chrome>.5){ float e=n.y*.9+n.x*.35; c=mix(cD,cM,st(-.45,e)); c=mix(c,cL,st(-.05,e)); c=mix(c,cM*.82,st(.42,e)*(1.-st(.62,e))); c=mix(c,cL*1.05,st(.62,e)); }
      if(useMap>.5){ c*=texture2D(map,vUv).rgb; }
      vec3 h=normalize(l+v); float s=pow(max(dot(n,h),0.),sP); c=mix(c,cS,st(sT,s)*sA);
      float r=1.-max(dot(n,v),0.); c=mix(c,cR,st(.78,r)*rA*st(-.05,d));
      gl_FragColor=vec4(c,op);
      #include <colorspace_fragment>
    }`;
  const SHADE = new T.Color('#2a2244');   // las sombras de la referencia tiran a morado
  const col = c => new T.Color(c);
  function toon(base, o = {}) { const b = col(base), m = o.mid ? col(o.mid) : b.clone().multiplyScalar(.74).lerp(SHADE, .12), d = o.dark ? col(o.dark) : b.clone().multiplyScalar(.46).lerp(SHADE, .3);
    const mt = new T.ShaderMaterial({ vertexShader: TV, fragmentShader: TF, transparent: !!o.transparent, side: o.side || T.FrontSide,
      uniforms: { cL: { value: b }, cM: { value: m }, cD: { value: d }, cS: { value: col(o.spec || '#ffffff') }, cR: { value: col(o.rim || '#ffffff') },
        L: { value: V3(-.42, .78, .46) }, tA: { value: o.tA ?? .28 }, tB: { value: o.tB ?? -.22 }, sP: { value: o.sP ?? 70 }, sT: { value: o.sT ?? .55 }, sA: { value: o.sA ?? .95 },
        rA: { value: o.rA ?? 0 }, chrome: { value: o.chrome ? 1 : 0 }, useMap: { value: o.map ? 1 : 0 }, map: { value: o.map || null }, op: { value: 1 } } });
    return mt; }
  // ---------- contorno fino azul noche (casco invertido) ----------
  const INK = new T.ShaderMaterial({ side: T.BackSide, uniforms: { k: { value: .0021 }, col: { value: col('#1b1a33') } },
    vertexShader: `uniform float k; void main(){ vec4 mv=modelViewMatrix*vec4(position,1.); vec3 nn=normalize(normalMatrix*normal); mv.xyz+=nn*clamp(-mv.z*k,.0009,.03); gl_Position=projectionMatrix*mv; }`,
    fragmentShader: 'uniform vec3 col; void main(){ gl_FragColor=vec4(col,1.);\n#include <colorspace_fragment>\n}' });
  const hull = g => { let h = g.clone(); ['normal', 'uv', 'color', 'uv1', 'uv2'].forEach(a => h.hasAttribute(a) && h.deleteAttribute(a)); h = mergeVertices(h, 1e-3); h.computeVertexNormals(); h.clearGroups(); return h; };
  const mk = (geo, mat, ink = true, k) => { const m = new T.Mesh(geo, mat); m.castShadow = true; if (ink) { const h = new T.Mesh(hull(geo), k ? Object.assign(INK.clone(), {}) : INK); if (k) h.material.uniforms.k.value = k; m.add(h); } return m; };
  // ---------- texturas ----------
  const canvasTex = (w, h, draw, rep) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 8; if (rep) t.wrapS = t.wrapT = T.RepeatWrapping; return t; };
  const rnd = (s => () => (s = (s * 16807) % 2147483647) / 2147483647)(7);
  // veta: base blanca (multiplica el color de la madera), vetas largas finas, alguna más oscura, dos nudos
  const WOODT = canvasTex(1024, 256, (g, w, h) => { g.fillStyle = '#fff'; g.fillRect(0, 0, w, h);
    for (let i = 0; i < 70; i++) { const y0 = rnd() * h, a = .6 + rnd() * 3, ph = rnd() * 6, dark = rnd() < .2; g.strokeStyle = dark ? 'rgba(110,50,20,.55)' : `rgba(150,80,40,${.18 + rnd() * .22})`; g.lineWidth = dark ? 1.6 : .8 + rnd() * 1.2; g.beginPath();
      for (let x = 0; x <= w; x += 8) { const y = y0 + Math.sin(x * .006 + ph) * a * 3 + Math.sin(x * .021 + ph * 2) * a; x ? g.lineTo(x, y) : g.moveTo(x, y); } g.stroke(); }
    [[300, 120], [760, 80]].forEach(([x, y]) => { for (let r = 3; r < 26; r += 4) { g.strokeStyle = `rgba(130,60,25,${.28 - r * .008})`; g.lineWidth = 1.2; g.beginPath(); g.ellipse(x, y, r * 2.6, r * .7, 0, 0, 7); g.stroke(); } g.fillStyle = 'rgba(90,40,15,.6)'; g.beginPath(); g.ellipse(x, y, 7, 2.5, 0, 0, 7); g.fill(); });
    g.fillStyle = 'rgba(255,240,220,.25)'; for (let i = 0; i < 300; i++) g.fillRect(rnd() * w, rnd() * h, 2 + rnd() * 6, 1); });
  // cristal del espejo sin reflejo propio: cielo-calle borrosos y dos rayas de brillo en diagonal
  const GLASST = canvasTex(256, 256, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#cfe0ee'); gr.addColorStop(.45, '#9fb4c8'); gr.addColorStop(.55, '#b09a80'); gr.addColorStop(1, '#7a6250'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
    g.fillStyle = 'rgba(255,255,255,.55)'; g.save(); g.translate(w / 2, h / 2); g.rotate(-.7); g.fillRect(-w, -60, 2 * w, 26); g.fillRect(-w, -20, 2 * w, 9); g.restore(); });
  // boca vista de frente (ref 20.7): estrías como anillos oscuros que se meten hacia dentro, brillo en arco, fondo negro
  const BORET = canvasTex(512, 512, (g, w) => { const c = w / 2; g.fillStyle = '#5a5e6a'; g.fillRect(0, 0, w, w);
    for (let i = 0; i < 9; i++) { const r = c * (1 - i * .085); g.fillStyle = i % 2 ? '#2a2c34' : '#40434e'; g.beginPath(); g.arc(c + i * 3, c - i * 2, r, 0, 7); g.fill(); g.strokeStyle = 'rgba(200,210,225,.35)'; g.lineWidth = 3; g.beginPath(); g.arc(c + i * 3, c - i * 2, r - 2, 3.5, 4.6); g.stroke(); }
    const gr = g.createRadialGradient(c + 30, c - 20, 0, c + 30, c - 20, c * .3); gr.addColorStop(0, '#000'); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.beginPath(); g.arc(c + 30, c - 20, c * .32, 0, 7); g.fill(); });
  const BOREM = new T.MeshBasicMaterial({ map: BORET });
  // ---------- paleta medida en la referencia ----------
  const C = {
    steel: toon('#aab1be', { mid: '#7c8394', dark: '#4a4d60', sP: 80, sT: .5 }),
    steelD: toon('#717787', { mid: '#515566', dark: '#2f3040', sP: 60, sT: .5, sA: .85 }),
    blued: toon('#4c4f5c', { mid: '#33353f', dark: '#1b1b23', sP: 90, sT: .45 }),
    wood: toon('#ffffff', { mid: '#c88a5a', dark: '#8e5a3a', map: WOODT, sP: 30, sT: .82, sA: .35, spec: '#ffe0b8' }),
    woodTint: null,
    leather: toon('#a2602c', { mid: '#7c4620', dark: '#4e2a14', sP: 25, sT: .8, sA: .3, spec: '#e0a870' }),
    stitch: toon('#efc27a', { mid: '#c89a5a', dark: '#8a6a3a', sA: 0 }),
    chrome: toon('#f4f6fa', { mid: '#a9afba', dark: '#4c5060', chrome: true, sP: 120, sT: .45 }),
    darkS: toon('#555966', { mid: '#3a3d48', dark: '#1f2029', sP: 80, sT: .5 }),
    darkSD: toon('#3a3c46', { mid: '#272830', dark: '#141419', sP: 70, sT: .5, sA: .8 }),
    glass: new T.MeshBasicMaterial({ map: GLASST }),
    bore: toon('#0c0c10', { mid: '#08080a', dark: '#040405', sA: 0 }),
    boreW: toon('#4a4e5c', { mid: '#30323e', dark: '#16161e', side: THREE.BackSide, sP: 40, sT: .6, sA: .6 }),
    inner: toon('#2a2b36', { mid: '#1c1c26', dark: '#0e0e14', side: THREE.DoubleSide, sA: 0 }),
  };
  // la madera multiplica la veta por su color: tres tonos naranja medidos (#d8893f luz, #b86a30 lado, #7a4020 sombra)
  C.wood.uniforms.cL.value = col('#dc8a42'); C.wood.uniforms.cM.value = col('#b5672e'); C.wood.uniforms.cD.value = col('#74401f');
  // ---------- piezas ----------
  function rrect(w, h, r) { const s = new T.Shape(), x = -w / 2, y = -h / 2; s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.quadraticCurveTo(x + w, y, x + w, y + r); s.lineTo(x + w, y + h - r); s.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
    s.lineTo(x + r, y + h); s.quadraticCurveTo(x, y + h, x, y + h - r); s.lineTo(x, y + r); s.quadraticCurveTo(x, y, x + r, y); return s; }
  // caja con cantos redondeados: largo en X, alto en Y, ancho en Z
  function rbox(lx, ly, lz, r = .003) { const g = new T.ExtrudeGeometry(rrect(lx - 2 * r, ly - 2 * r, Math.min(lx, ly) * .12), { depth: lz - 2 * r, bevelEnabled: true, bevelThickness: r, bevelSize: r, bevelSegments: 2, curveSegments: 6 }); g.translate(0, 0, -(lz - 2 * r) / 2); return g; }
  // anillo/abrazadera de perfil biselado alrededor del eje Y (torno)
  function collar(r, len, ch = .25) { const c = Math.min(len * .3, r * ch), p = [V3(r * .7, -len / 2, 0), V3(r - c, -len / 2, 0), V3(r, -len / 2 + c, 0), V3(r, len / 2 - c, 0), V3(r - c, len / 2, 0), V3(r * .7, len / 2, 0)];
    return new T.LatheGeometry(p.map(v => new T.Vector2(v.x, v.y)), 28); }
  // cinta plana (correa) a lo largo de una curva: ancho w (en Z), grosor th
  function ribbon(curve, w, th, n = 64) { const pos = [], idx = [], Z = V3(0, 0, 1);
    for (let i = 0; i <= n; i++) { const p = curve.getPoint(i / n), t = curve.getTangent(i / n), nn = new T.Vector3().crossVectors(t, Z).normalize();
      [[-1, -1], [1, -1], [1, 1], [-1, 1]].forEach(([a, b]) => pos.push(p.x + nn.x * w / 2 * a, p.y + nn.y * w / 2 * a, p.z + th / 2 * b)); }
    for (let i = 0; i < n; i++) for (let k = 0; k < 4; k++) { const a = i * 4 + k, b = i * 4 + (k + 1) % 4, c = a + 4, d = b + 4; idx.push(a, d, b, a, c, d); }
    let g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g = g.toNonIndexed(); g.computeVertexNormals(); return g; }
  // culata y guardamanos: perfil de Mauser, plano con chaflán (en la referencia la madera tiene caras planas y una cara de arriba más clara)
  function stockGeo() { const s = new T.Shape();
    s.moveTo(-.665, .034); s.bezierCurveTo(-.6, .043, -.5, .04, -.42, .033); s.bezierCurveTo(-.3, .027, -.22, .02, -.17, .017); s.lineTo(-.115, .016);
    s.lineTo(.37, .013); s.quadraticCurveTo(.385, .006, .374, -.012); s.lineTo(.06, -.017); s.lineTo(.045, -.024); s.lineTo(-.05, -.024); s.lineTo(-.07, -.019);
    s.bezierCurveTo(-.1, -.02, -.12, -.04, -.14, -.068); s.bezierCurveTo(-.15, -.082, -.172, -.086, -.19, -.072); s.bezierCurveTo(-.24, -.06, -.36, -.068, -.46, -.08);
    s.bezierCurveTo(-.56, -.092, -.63, -.1, -.66, -.104); s.bezierCurveTo(-.672, -.06, -.672, 0, -.665, .034);
    const g = new T.ExtrudeGeometry(s, { depth: .026, bevelEnabled: true, bevelThickness: .0045, bevelSize: .0045, bevelSegments: 2, curveSegments: 40 }); g.translate(0, 0, -.013);
    // UV de la veta a lo largo del fusil
    const p = g.attributes.position, uv = g.attributes.uv; for (let i = 0; i < p.count; i++) uv.setXY(i, (p.getX(i) + .7) * 1.0, (p.getY(i) + .12) * 2.2 + p.getZ(i) * 3); return g; }
  const BY = .03, BR = .0135, ELB = .034;
  // side: el codo gira en horizontal (hacia −Z local, rodeando una esquina) en vez de hacia abajo; el fusil sigue derecho
  function barrelCurve(bend, len = .95, at = .52, up = 1, side = 0) { const a = bend * Math.PI / 2, Pt = [], x0 = -.02, R = side ? ELB * 3 : ELB;
    for (let i = 0; i <= 14; i++) Pt.push(V3(x0 + (at - x0) * i / 14, BY, 0));
    for (let i = 1; i <= 24; i++) { const t = a * i / 24, o = R * (1 - Math.cos(t)); Pt.push(side ? V3(at + R * Math.sin(t), BY, -side * o) : V3(at + R * Math.sin(t), BY - up * o, 0)); }
    const ex = Pt[Pt.length - 1].clone(), dir = side ? V3(Math.cos(a), 0, -side * Math.sin(a)) : V3(Math.cos(a), -up * Math.sin(a), 0), rest = Math.max(.05, len - (at - x0) - R * a);
    for (let i = 1; i <= 16; i++) Pt.push(ex.clone().addScaledVector(dir, rest * i / 16));
    return new T.CatmullRomCurve3(Pt, false, 'centripetal', .5); }
  const add = (G, m, x, y, z, rx = 0, ry = 0, rz = 0) => { m.position.set(x, y, z); m.rotation.set(rx, ry, rz); G.add(m); return m; };
  const screw = (G, x, y, z, r = .0042, face = 1) => { const s = add(G, mk(new T.CylinderGeometry(r, r, .002, 16), C.steel, false), x, y, z + face * .001, Math.PI / 2, 0, 0); const sl = add(G, new T.Mesh(new T.BoxGeometry(r * 1.8, r * .35, .0025), C.blued), x, y, z + face * .0016, 0, 0, .6); return s; };
  function rifle(o = {}) { const G = new T.Group(); G.name = 'rifle'; const S = C.steel, SD = C.steelD, AT = o.at || .52; G.userData.at = AT;
    // madera (con el codo adelantado, el guardamanos se encoge para acabar antes del codo)
    const sg = stockGeo(); if (AT < .5) { const k = (AT * (AT < .3 ? 1 : .55) - (AT < .3 ? .14 : 0) + .05) / .42, P = sg.attributes.position; for (let i = 0; i < P.count; i++) { const x = P.getX(i); if (x > -.05) P.setX(i, -.05 + (x + .05) * k); } sg.computeVertexNormals(); }
    const st = mk(sg, C.wood); G.add(st);
    const hg = add(G, mk(rbox(.26, .011, .022, .003), C.wood), .205, BY + BR * .55, 0); hg.visible = AT >= .5;           // guardamanos superior sobre el cañón
    // cantonera (chapa con dos tornillos) y anilla trasera
    const bp = add(G, mk(rbox(.009, .142, .034, .002), SD), -.668, -.035, 0, 0, 0, -.05); screw(G, -.672, .01, .016, .0035); screw(G, -.672, -.07, .016, .0035);
    // cajón, anillo delantero, manguito del cerrojo con su seguro, palanca acodada con bola
    add(G, mk(new T.CylinderGeometry(.0175, .0175, .15, 24), S), -.035, BY, 0, 0, 0, Math.PI / 2);
    add(G, mk(collar(.0195, .032), S), .055, BY, 0, 0, 0, Math.PI / 2);
    add(G, mk(new T.CylinderGeometry(.0145, .016, .045, 20), SD), -.13, BY, 0, 0, 0, Math.PI / 2);
    add(G, mk(rbox(.012, .018, .006, .0015), SD), -.145, BY + .02, 0, 0, 0, .3);
    add(G, mk(rbox(.06, .009, .028, .0025), S), -.135, BY - .012, 0);                              // lengüeta de la culata
    const bolt = new T.Group(); bolt.position.set(-.07, BY, .012); G.add(bolt);
    add(bolt, mk(new T.CylinderGeometry(.0048, .0048, .055, 12), S), 0, -.012, .022, 2.1, 0, 0);
    add(bolt, mk(new T.SphereGeometry(.0105, 20, 14), S), 0, -.026, .046);
    add(G, mk(rbox(.1, .004, .03, .0015), SD), -.015, BY + .0175, 0);                              // ranura del cajón (tapa)
    // alza: base, hoja inclinada con su corredera
    add(G, mk(rbox(.05, .01, .022, .002), S), .125, BY + .015, 0);
    add(G, mk(rbox(.05, .004, .016, .0012), SD), .12, BY + .024, 0, 0, 0, .1);
    add(G, mk(rbox(.012, .008, .02, .0015), S), .13, BY + .027, 0, 0, 0, .1);
    // cargador (chapa) y guardamonte con gatillo
    add(G, mk(rbox(.09, .006, .026, .002), SD), .0, -.027, 0); screw(G, -.035, -.027, .0, .003, -1);
    add(G, mk(new T.TorusGeometry(.021, .0035, 8, 24, Math.PI), S), -.085, -.028, 0, 0, 0, Math.PI); add(G, mk(rbox(.012, .006, .01, .002), S), -.06, -.026, 0);
    const trig = new T.Shape(); trig.moveTo(0, 0); trig.quadraticCurveTo(.004, -.012, -.002, -.022); trig.lineTo(-.006, -.021); trig.quadraticCurveTo(-.001, -.012, -.004, 0);
    add(G, mk(new T.ExtrudeGeometry(trig, { depth: .005, bevelEnabled: false }), SD), -.08, -.026, -.0025);
    // abrazaderas: marco rectangular de chapa alrededor de madera + cañón, con tornillo y anilla
    const bandG = (w, h, bw = .042) => { const s = rrect(bw, h, .007); s.holes.push(rrect(bw - .007, h - .007, .005)); const g = new T.ExtrudeGeometry(s, { depth: w, bevelEnabled: true, bevelThickness: .0012, bevelSize: .0012, bevelSegments: 1 }); g.translate(0, 0, -w / 2); return g; };
    [[.215, .014], [.335, .02]].filter(() => AT >= .5).forEach(([x, w], i) => { const b = add(G, mk(bandG(w, .064), S), x, .012, 0, 0, Math.PI / 2, 0); screw(G, x, .0, .0215, .0028);
      add(G, mk(new T.TorusGeometry(.0105, .0026, 10, 24), S), x - .002, -.034, 0, 0, 0, 0); if (i) add(G, mk(rbox(.02, .008, .01, .002), SD), x + .02, BY - BR - .002, 0); });
    add(G, mk(new T.TorusGeometry(.0105, .0026, 10, 24), S), -.45, -.092, 0, 0, 0, .1); add(G, mk(rbox(.03, .006, .014, .002), SD), -.45, -.082, 0, 0, 0, .1);
    // tornillos de la madera
    screw(G, .05, -.004, .0175); screw(G, -.1, -.002, .0175); if (AT >= .5) screw(G, .27, -.002, .0175, .0034);
    // correa de cuero plana con agujeros cosidos y hebilla
    if (o.sling !== false) { const sc = new T.CatmullRomCurve3([V3(.333, -.044, 0), V3(.24, -.085, .004), V3(.05, -.13, .008), V3(-.18, -.142, .008), V3(-.36, -.118, .004), V3(-.45, -.1, 0)]);
      G.add(mk(ribbon(sc, .022, .004, 80), C.leather));
      for (let i = 0; i < 26; i++) { const u = .05 + i * .036; if (u > .97) break; const p = sc.getPointAt(u), z = sc.getPoint(u).z; [[.0028, 1], [.0028, -1]].forEach(([r, f]) => add(G, new T.Mesh(new T.CircleGeometry(r * .7, 12), C.stitch), p.x, p.y, p.z + f * .0026, 0, f < 0 ? Math.PI : 0, 0)); }
      const bu = sc.getPointAt(.3), bt = sc.getTangentAt(.3), bk = add(G, mk(bandG(.006, .03), S), bu.x, bu.y, bu.z, 0, Math.PI / 2, 0); bk.scale.set(.2, 1, 1); bk.rotateOnWorldAxis(V3(0, 0, 1), Math.atan2(bt.y, bt.x) + Math.PI / 2);
      const kp = sc.getPointAt(.18); add(G, mk(rbox(.012, .03, .009, .002), C.leather), kp.x, kp.y, kp.z, 0, 0, Math.atan2(sc.getTangentAt(.18).y, sc.getTangentAt(.18).x)); }
    // cañón (se reconstruye al doblar), juntas y boca
    const br = BR * (o.fat || 1); G.userData.br = br; const bar = mk(new T.TubeGeometry(barrelCurve(o.bend || 0), 160, br, 24, false), o.fat ? C.darkS : S); bar.name = 'barrel'; G.add(bar); G.userData.barrel = bar;
    const J = new T.Group(); G.add(J); G.userData.joints = J;
    const MZ = new T.Group(); G.add(MZ); G.userData.sight = MZ; MZ.scale.setScalar(o.fat || 1);
    add(MZ, mk(collar(BR * 1.5, .05, .1), C.blued), 0, -.0, 0);                          // casquillo grueso de la boca (eje Y del grupo = eje del cañón)
    add(MZ, mk(collar(BR * 1.18, .014), SD), 0, -.033, 0);
    { const tub = new T.Mesh(new T.CylinderGeometry(BR * .8, BR * .8, .05, 32, 1, true), C.boreW); tub.position.y = .0; MZ.add(tub);
      for (let i = 0; i < 11; i++) { const rg = new T.Mesh(new T.TorusGeometry(BR * .79, BR * .07, 6, 40), i % 2 ? C.blued : C.steelD); rg.rotation.x = Math.PI / 2; rg.position.y = .022 - i * .0045; MZ.add(rg); }
      add(MZ, new T.Mesh(new T.CircleGeometry(BR * .8, 32), new T.MeshBasicMaterial({ color: '#030304' })), 0, -.024, 0, -Math.PI / 2, 0, 0); }
    add(MZ, mk(new T.TorusGeometry(BR * 1.05, BR * .22, 10, 40), C.steelD, false), 0, .0245, 0, Math.PI / 2, 0, 0);
        add(MZ, mk(rbox(.022, .008, .012, .002), C.blued), 0, .002, BR * 1.5 + .001, 0, Math.PI / 2, Math.PI / 2);   // base del punto de mira (lado «de arriba»)
    { const sh = new T.Shape(); sh.moveTo(-.0055, 0); sh.lineTo(.0055, 0); sh.lineTo(.0035, .011); sh.lineTo(-.0035, .011); sh.closePath(); const bl = new T.ExtrudeGeometry(sh, { depth: .012, bevelEnabled: true, bevelThickness: .0008, bevelSize: .0008, bevelSegments: 1 }); bl.translate(0, 0, -.006);
      const b = mk(bl, C.blued); b.position.set(0, .004, BR * 1.5 + .004); b.rotation.set(Math.PI / 2, 0, Math.PI); b.rotateX(Math.PI); MZ.add(b); G.userData.blade = b; }
    const LG = new T.Group(); MZ.add(LG); G.userData.lug = LG;   // resalte de la bayoneta (lado «de abajo»; girable alrededor del cañón)
    add(LG, mk(new T.CylinderGeometry(.0058, .0058, .026, 14), S), 0, -.005, -(BR * 1.42 + .011), Math.PI / 2, 0, 0);
    add(LG, mk(rbox(.012, .016, .006, .0015), SD), 0, -.005, -(BR * 1.42 + .026));
    if (o.mirror) { const mi = mirror(o.mirrorMap); mi.position.x = AT - .52; G.add(mi); }
    G.userData.len = o.len || .95; G.userData.side = o.side || 0; G.userData.up = o.up ? -1 : 1; G.userData.cut = !!o.cut; G.userData.dark = !!o.dark; G.userData.cutR = o.cutR || 1; setBend(G, o.bend || 0); return G; }
  const HATCH = canvasTex(64, 64, (g, w) => { g.fillStyle = '#f4f1e8'; g.fillRect(0, 0, w, w); g.strokeStyle = '#3a3a52'; g.lineWidth = 3; for (let i = -2; i < 4; i++) { g.beginPath(); g.moveTo(i * 22, w); g.lineTo(i * 22 + w, 0); g.stroke(); } }, true);
  const HATCHM = new T.MeshBasicMaterial({ map: HATCH, side: T.DoubleSide });
  function halfTube(curve, r0, r1, n = 160, m = 16) { const Z = V3(0, 0, 1), out = [], inn = [], cut = [], uvc = [];
    const ring = (u, r, k) => { const p = curve.getPointAt(u), t = curve.getTangentAt(u), nn = new T.Vector3().crossVectors(t, Z).normalize(), a = Math.PI + Math.PI * k / m; return p.clone().addScaledVector(nn, r * Math.cos(a)).addScaledVector(Z, r * Math.sin(a)); };
    const quad = (arr, a, b, c, d) => arr.push(...a.toArray(), ...b.toArray(), ...c.toArray(), ...a.toArray(), ...c.toArray(), ...d.toArray());
    for (let i = 0; i < n; i++) { const u0 = i / n, u1 = (i + 1) / n;
      for (let k = 0; k < m; k++) { quad(out, ring(u0, r1, k), ring(u1, r1, k), ring(u1, r1, k + 1), ring(u0, r1, k + 1)); quad(inn, ring(u0, r0, k), ring(u0, r0, k + 1), ring(u1, r0, k + 1), ring(u1, r0, k)); }
      [0, m].forEach(k => { quad(cut, ring(u0, r0, k), ring(u0, r1, k), ring(u1, r1, k), ring(u1, r0, k)); const L = curve.getLength() * 40; uvc.push(u0 * L, 0, u0 * L, 1, u1 * L, 1, u0 * L, 0, u1 * L, 1, u1 * L, 0); }); }
    const geo = (a, uv) => { const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(a, 3)); if (uv) g.setAttribute('uv', new T.Float32BufferAttribute(uv, 2)); g.computeVertexNormals(); return g; };
    const G = new T.Group(); G.add(mk(geo(out), C.steel, false)); G.add(new T.Mesh(geo(inn), C.inner)); G.add(new T.Mesh(geo(cut, uvc), HATCHM));
    // contorno de tinta en los cuatro bordes del corte (como en la referencia)
    const lw = .0016, edge = []; for (let i = 0; i < n; i++) { const u0 = i / n, u1 = (i + 1) / n; [[r1, 0], [r0, 0], [r1, m], [r0, m]].forEach(([r, k]) => { const a0 = ring(u0, r, k), a1 = ring(u1, r, k), d0 = ring(u0, r + (r === r1 ? -lw : lw), k), d1 = ring(u1, r + (r === r1 ? -lw : lw), k); quad(edge, a0, a1, d1, d0); }); }
    const em = new T.Mesh(geo(edge), new T.MeshBasicMaterial({ color: '#16162a', side: T.DoubleSide, polygonOffset: true, polygonOffsetFactor: -2 })); em.position.z = .0003; G.add(em); return G; }
  const darken = G => G.traverse(m => { if (m.material === C.steel || m.material === C.blued) m.material = C.darkS; else if (m.material === C.steelD) m.material = C.darkSD; });
  function setBend(G, bend) { const bar = G.userData.barrel, up = G.userData.up || 1, AT = G.userData.at || .52, c = barrelCurve(bend, G.userData.len || .95, AT, up, G.userData.side || 0);
    bar.geometry.dispose(); bar.geometry = new T.TubeGeometry(c, 160, G.userData.br || BR, 24, false); bar.children[0].geometry = hull(bar.geometry);
    const J = G.userData.joints; while (J.children.length) J.remove(J.children[0]);
    const L = c.getLength(), sA = AT + .02, sE = sA + (G.userData.side ? ELB * 3 : ELB) * bend * Math.PI / 2, ring = (d, r, len, m) => { const u = Math.min(.985, d / L), p = c.getPointAt(u), t = c.getTangentAt(u), j = mk(collar(r, len), m); j.position.copy(p); j.quaternion.setFromUnitVectors(V3(0, 1, 0), t); J.add(j); };
    // anillas como en la referencia: una a la entrada del codo, otra a la salida, un manguito largo y anillas cada vez más juntas hacia la boca
    if (AT >= .5) ring(.46, (G.userData.br || BR) * 1.22, .012, C.steelD);
    if (bend > .05) { ring(sA - .006, (G.userData.br || BR) * 1.24, .012, C.steelD); ring(sE + .014, (G.userData.br || BR) * 1.24, .012, C.steelD); const rest = L - sE - .06; if (rest > .12 && !G.userData.cut) { ring(sE + .03 + rest * .3, (G.userData.br || BR) * 1.2, .07, C.steel); ring(sE + .03 + rest * .3 + .05, (G.userData.br || BR) * 1.24, .01, C.steelD); ring(sE + .03 + rest * .62, (G.userData.br || BR) * 1.22, .03, C.steel); ring(sE + .03 + rest * .82, (G.userData.br || BR) * 1.24, .012, C.steelD); } }
    else for (let d = .62; d < L - .08; d += .1) ring(d, (G.userData.br || BR) * 1.16, .01, C.steelD);
    const p = c.getPoint(1), t = c.getTangent(1).normalize(), MZ = G.userData.sight, under = G.userData.side ? V3(0, -1, 0) : new T.Vector3().crossVectors(t, V3(0, 0, 1)).multiplyScalar(up).normalize();
    // grupo de la boca: Y = eje del cañón, -Z local = «abajo» original del cañón (resalte), +Z = «arriba» (punto de mira)
    const upv = under.clone().negate(), m = new T.Matrix4().makeBasis(new T.Vector3().crossVectors(t, upv).normalize(), t, upv); MZ.quaternion.setFromRotationMatrix(m); MZ.position.copy(p).addScaledVector(t, -.024);
    if (G.userData.cut) { if (G.userData.cutG) G.remove(G.userData.cutG); const f = G.userData.cutR || 1, cg = halfTube(c, BR * 1.05 * f / 1.9, BR * f); cg.position.z = .0005; cg.position.y = (f - 1) * BR * .8; G.add(cg); G.userData.cutG = cg; bar.visible = false; J.visible = false; MZ.visible = false; }
    if (G.userData.dark) darken(G);
    G.userData.bend = bend; G.userData.tip = p; G.userData.tipDir = t; }
  // espejo tipo lupa: abrazadera al cañón junto al codo, brazo corto de dos tramos con rótulas, aro cromado grueso biselado, cristal
  function mirror(map) { const G = new T.Group(); G.name = 'mirror'; G.position.set(0, BY, 0); const S = C.steel;
    add(G, mk(collar(BR * 1.55, .034), S), .47, 0, 0, 0, 0, Math.PI / 2); screw(G, .47, 0, BR * 1.55 + .0005, .0034);
    add(G, mk(rbox(.014, .03, .012, .002), S), .47, BR * 1.4 + .012, 0);
    add(G, mk(new T.SphereGeometry(.0085, 16, 12), C.steelD), .47, BR * 1.4 + .03, 0);
    add(G, mk(new T.CylinderGeometry(.0055, .0055, .035, 12), S), .47, BR * 1.4 + .047, 0);
    add(G, mk(new T.SphereGeometry(.009, 16, 12), C.steelD), .47, BR * 1.4 + .066, 0);
    const H = new T.Group(); H.position.set(.47, BR * 1.4 + .066 + .078, 0); H.rotation.y = -Math.PI / 4; G.add(H); G.userData.head = H;
    // bisel cromado: perfil con cara plana ancha, canto redondo y labio interior (torno alrededor de Z)
    const R = .064, prof = [[R - .013, .004], [R - .011, .009], [R - .002, .011], [R + .006, .008], [R + .009, .0], [R + .006, -.008], [R - .002, -.01], [R - .011, -.008]];
    const bz = new T.LatheGeometry(prof.map(([r, z]) => new T.Vector2(r, z)).concat([new T.Vector2(R - .013, .004)]), 64); bz.rotateX(Math.PI / 2);
    add(H, mk(bz, C.chrome), 0, 0, 0);
    const gm = map ? new T.MeshBasicMaterial({ map }) : C.glass; const face = add(H, new T.Mesh(new T.CircleGeometry(R - .011, 48), gm), 0, 0, .003); G.userData.glass = face;
    add(H, mk(new T.CylinderGeometry(R - .004, R - .004, .006, 48), C.steelD), 0, 0, -.008, Math.PI / 2, 0, 0);
    add(H, mk(rbox(.012, .03, .012, .002), S), 0, -R - .014, -.004); return G; }
  Object.assign(P, { rifle, setBend, mirror, toon, TOON: C, rbox, collar, ribbon, inkMesh: mk });
})();
