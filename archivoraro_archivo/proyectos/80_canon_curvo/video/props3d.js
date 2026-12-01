// 80 · Objetos en 3D de verdad (como en la referencia): fusil con el cañón que se dobla, espejito cromado, casco, palo,
// ametralladora en trípode, sacos mullidos, manguera que se curva con su chorro de agua y el papel cuadriculado de las explicaciones.
// Dos capas: lo que está en el decorado va en la escena principal (W2.scene, con profundidad real); lo que llevan en la mano
// va en una CAPA DELANTERA (canvas#gl2, encima de los personajes 2D), con la misma cámara.
window.P3D = (() => {
  const T = THREE, W = 1080, H = 1920;
  // ---------- capa delantera ----------
  const cv2 = document.getElementById('gl2');
  const R2 = new T.WebGLRenderer({ canvas: cv2, antialias: true, alpha: true, preserveDrawingBuffer: true });
  R2.setPixelRatio(1); R2.setSize(W, H, false); R2.outputColorSpace = T.SRGBColorSpace; R2.setClearColor(0x000000, 0);
  const FRONT = new T.Scene(); FRONT.add(new T.HemisphereLight('#ffffff', '#8a6a48', 1.4)); const key = new T.DirectionalLight('#fff2dc', 2.2); key.position.set(3, 6, 5); FRONT.add(key);
  { const es = new T.Scene(); es.background = new T.Color('#8aa8c8'); const add = (c, x, y, z, w, h, i = 2) => { const m = new T.Mesh(new T.PlaneGeometry(w, h), new T.MeshBasicMaterial({ color: new T.Color(c).multiplyScalar(i), side: T.DoubleSide })); m.position.set(x, y, z); m.lookAt(0, 0, 0); es.add(m); };
    add('#ffffff', 0, 9, 0, 10, 10, 2.4); add('#ffd9a0', -7, 2, -5, 6, 3); add('#a8d0ff', 7, 3, 4, 6, 3); add('#6a5a48', 0, -6, 0, 12, 12, 1); FRONT.environment = new T.PMREMGenerator(R2).fromScene(es, 0, .1, 100).texture; }
  // ---------- materiales con contorno de tinta (casco invertido) ----------
  const INK = new T.ShaderMaterial({ side: T.BackSide, uniforms: { k: { value: .0042 }, col: { value: new T.Color('#050507') } },
    vertexShader: `uniform float k; void main(){ vec4 mv=modelViewMatrix*vec4(position,1.); vec3 nn=normalize(normalMatrix*normal); mv.xyz+=nn*clamp(-mv.z*k,.0022,.05); gl_Position=projectionMatrix*mv; }`,
    fragmentShader: 'uniform vec3 col; void main(){ gl_FragColor=vec4(col,1.);\n#include <colorspace_fragment>\n}' });
  const M = (col, rough = .6, metal = 0, extra = {}) => new T.MeshStandardMaterial(Object.assign({ color: col, roughness: rough, metalness: metal, envMapIntensity: .9 }, extra));
  const woodTex = (() => { const c = document.createElement('canvas'); c.width = 512; c.height = 128; const g = c.getContext('2d'); g.fillStyle = '#a4642e'; g.fillRect(0, 0, 512, 128);
    for (let i = 0; i < 46; i++) { g.strokeStyle = `rgba(${90 + (i % 3) * 20},${45 + (i % 4) * 8},15,${.25 + (i % 5) * .06})`; g.lineWidth = 1 + (i % 3); g.beginPath(); let y = (i * 2.9) % 128; g.moveTo(0, y); for (let x = 0; x <= 512; x += 32) g.lineTo(x, y + Math.sin(x * .02 + i) * 3); g.stroke(); }
    const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.wrapS = t.wrapT = T.RepeatWrapping; return t; })();
  const MAT = { wood: M('#ffffff', .5, 0, { map: woodTex }), woodD: M('#7a4a24', .55), steel: M('#4c5058', .35, .75), steelL: M('#8a8e98', .3, .8), chrome: M('#e8ecf2', .08, 1), glass: M('#cfe2f4', .02, 1),
    olive: M('#5e6e3a', .7), oliveD: M('#3e4a26', .75), grey: M('#7a808a', .6), greyD: M('#4a4e58', .5, .3), brass: M('#c89a3a', .35, .8), hose: M('#3aa04a', .45), hoseD: M('#2a7a34', .5), stickM: M('#8a5a30', .7), black: M('#121216', .4) };
  const hull = g => { let h = g.clone(); ['normal', 'uv', 'color', 'uv1'].forEach(a => h.deleteAttribute(a)); h = mergeVertices(h, 2e-3); h.computeVertexNormals(); h.clearGroups(); return h; };
  const ink = (mesh, k) => { const h = new T.Mesh(hull(mesh.geometry), INK); if (k) { h.material = INK.clone(); h.material.uniforms.k.value = k; } mesh.add(h); return mesh; };
  const mesh = (geo, mat, inked = true) => { const m = new T.Mesh(geo, mat); m.castShadow = true; m.receiveShadow = true; if (inked) ink(m); return m; };
  // ---------- FUSIL: perfil de la culata extruido, cajón, guardamanos, cerrojo, alza y punto de mira; cañón = tubo que se dobla ----------
  function stockGeo() { const s = new T.Shape(); s.moveTo(-.62, -.02); s.bezierCurveTo(-.64, .03, -.62, .07, -.58, .075); s.lineTo(-.2, .035); s.lineTo(-.05, .03); s.lineTo(-.05, -.03);
    s.bezierCurveTo(-.1, -.035, -.13, -.075, -.17, -.08); s.lineTo(-.22, -.06); s.bezierCurveTo(-.35, -.08, -.5, -.1, -.6, -.11); s.bezierCurveTo(-.64, -.1, -.65, -.06, -.62, -.02);
    const g = new T.ExtrudeGeometry(s, { depth: .042, bevelEnabled: true, bevelThickness: .008, bevelSize: .007, bevelSegments: 3, curveSegments: 24 }); g.translate(0, 0, -.021); return g; }
  function guardGeo() { const s = new T.Shape(); s.moveTo(.08, -.028); s.lineTo(.42, -.02); s.quadraticCurveTo(.45, -.005, .42, .012); s.lineTo(.08, .02); s.lineTo(.08, -.028);
    const g = new T.ExtrudeGeometry(s, { depth: .036, bevelEnabled: true, bevelThickness: .006, bevelSize: .005, bevelSegments: 2, curveSegments: 12 }); g.translate(0, 0, -.018); return g; }
  // curva del cañón: recto desde la boca del cajón, luego un arco de «bend·90°» hacia abajo (−y) y otro tramo recto
  function barrelCurve(bend, len = .62, at = .42, up = 1) { const R = .075, a = bend * Math.PI / 2, P = [];
    const x0 = .05; for (let i = 0; i <= 8; i++) P.push(new T.Vector3(x0 + (at - x0) * i / 8, 0, 0));
    for (let i = 1; i <= 16; i++) { const t = a * i / 16; P.push(new T.Vector3(at + R * Math.sin(t), -up * R * (1 - Math.cos(t)), 0)); }
    const ex = P[P.length - 1].clone(), dir = new T.Vector3(Math.cos(a), -up * Math.sin(a), 0), rest = len - (at - x0) - R * a;
    for (let i = 1; i <= 8; i++) P.push(ex.clone().addScaledVector(dir, rest * i / 8));
    return new T.CatmullRomCurve3(P, false, 'centripetal'); }
  function rifle(o = {}) { const G = new T.Group(); G.name = 'rifle';
    G.add(mesh(stockGeo(), MAT.wood)); G.add(mesh(guardGeo(), MAT.wood));
    const rc = mesh(new T.BoxGeometry(.2, .05, .034), MAT.steel); rc.position.set(-.02, .03, 0); G.add(rc);
    const bolt = mesh(new T.CylinderGeometry(.008, .008, .06, 10), MAT.steelL); bolt.rotation.x = Math.PI / 2; bolt.position.set(-.06, .045, .04); G.add(bolt); const knob = mesh(new T.SphereGeometry(.014, 12, 10), MAT.steelL); knob.position.set(-.06, .045, .072); G.add(knob);
    const tg = mesh(new T.TorusGeometry(.03, .006, 8, 18, Math.PI), MAT.steel); tg.rotation.z = Math.PI; tg.position.set(-.1, -.03, 0); G.add(tg);
    const rs = mesh(new T.BoxGeometry(.04, .022, .02), MAT.steel); rs.position.set(.05, .062, 0); G.add(rs);
    [.12, .34].forEach(x => { const b = mesh(new T.TorusGeometry(.03, .006, 8, 18), MAT.steelL); b.rotation.y = Math.PI / 2; b.position.set(x, -.002, 0); G.add(b); });
    const bar = mesh(new T.TubeGeometry(barrelCurve(o.bend || 0), 60, .012, 12, false), MAT.steel); bar.name = 'barrel'; G.add(bar); G.userData.barrel = bar;
    const fs = mesh(new T.BoxGeometry(.012, .026, .008), MAT.steel); fs.name = 'sight'; G.add(fs); G.userData.sight = fs;
    if (o.mirror) G.add(mirror());
    G.userData.len = o.len || .62; G.userData.up = o.up ? -1 : 1; setBend(G, o.bend || 0); return G; }
  const boreTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d'); g.fillStyle = '#6a6e78'; g.fillRect(0, 0, 256, 256);
    for (let i = 0; i < 6; i++) { g.fillStyle = i % 2 ? '#2a2c32' : '#3a3e46'; g.beginPath(); g.arc(128, 128, 112 - i * 16, 0, 7); g.fill(); } g.fillStyle = '#050507'; g.beginPath(); g.arc(128, 128, 22, 0, 7); g.fill();
    g.strokeStyle = 'rgba(255,255,255,.35)'; g.lineWidth = 8; g.beginPath(); g.arc(128, 128, 104, 3.6, 4.6); g.stroke(); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; return t; })();
  function setBend(G, bend) { if (!G.userData.bore) { const b = new T.Mesh(new T.CircleGeometry(.0122, 32), new T.MeshBasicMaterial({ map: boreTex })); G.add(b); G.userData.bore = b; } const bar = G.userData.barrel, c = barrelCurve(bend, G.userData.len || .62, .42, G.userData.up || 1); bar.geometry.dispose(); bar.geometry = new T.TubeGeometry(c, 60, .012, 12, false); bar.children[0].geometry = hull(bar.geometry);
    const p = c.getPoint(1), t = c.getTangent(1); G.userData.sight.position.copy(p).addScaledVector(t, -.02).add(new T.Vector3(-t.y, t.x, 0).multiplyScalar(.016)); G.userData.sight.rotation.z = Math.atan2(t.y, t.x); G.userData.bend = bend; G.userData.tip = p; G.userData.tipDir = t; const bo = G.userData.bore; bo.position.copy(p).addScaledVector(t, .0005); bo.lookAt(bo.position.clone().add(t)); }
  // espejito de dentista: abrazadera en el cañón, varilla y espejo redondo cromado (refleja el entorno)
  function mirror() { const G = new T.Group(); G.name = 'mirror';
    const cl = mesh(new T.CylinderGeometry(.018, .018, .03, 14), MAT.steelL); cl.rotation.z = Math.PI / 2; cl.position.set(.36, 0, 0); G.add(cl);
    const rod = mesh(new T.CylinderGeometry(.004, .004, .13, 8), MAT.steelL); rod.position.set(.36, .07, 0); G.add(rod);
    const rim = mesh(new T.TorusGeometry(.04, .006, 10, 32), MAT.chrome); rim.position.set(.36, .16, 0); rim.rotation.y = Math.PI / 2 - .5; G.add(rim);
    const face = new T.Mesh(new T.CircleGeometry(.04, 32), MAT.glass); face.position.copy(rim.position); face.rotation.copy(rim.rotation); face.rotateY(Math.PI); G.add(face);
    const back = new T.Mesh(new T.CircleGeometry(.04, 32), MAT.greyD); back.position.copy(rim.position); back.rotation.copy(rim.rotation); back.translateZ(-.002); G.add(back); return G; }
  // ---------- CASCO 3D (con agujero opcional) y palo ----------
  function helmet(col = MAT.olive, holes = 0, enemigo = false) { const G = new T.Group();
    const dome = mesh(new T.SphereGeometry(.15, 32, 16, 0, Math.PI * 2, 0, enemigo ? Math.PI * .55 : Math.PI * .46), col); dome.scale.set(1.05, .95, 1.1); G.add(dome);
    const rim = mesh(enemigo ? new T.CylinderGeometry(.165, .19, .06, 32, 1, true) : new T.TorusGeometry(.172, .014, 8, 40), col); if (!enemigo) rim.rotation.x = Math.PI / 2; rim.position.y = enemigo ? -.01 : .018; rim.scale.set(1, 1, 1.08); G.add(rim);
    for (let i = 0; i < holes; i++) { const h = new T.Mesh(new T.CircleGeometry(.022, 16), MAT.black); const a = .4 + i * 1.3; h.position.set(Math.sin(a) * .155, .07 + i * .02, Math.cos(a) * .16); h.lookAt(h.position.clone().multiplyScalar(2)); G.add(h); }
    return G; }
  function stick(len = 1.3) { return mesh(new T.CylinderGeometry(.012, .014, len, 8), MAT.stickM); }
  // ---------- AMETRALLADORA en trípode: cajón, camisa de refrigeración con agujeros, cañón, anillo de mira, asas, cinta de balas ----------
  function mg() { const G = new T.Group(); G.name = 'mg';
    const box = mesh(new T.BoxGeometry(.38, .14, .12), MAT.greyD); G.add(box);
    const jk = mesh(new T.CylinderGeometry(.042, .042, .5, 20), MAT.steel); jk.rotation.z = Math.PI / 2; jk.position.x = .44; G.add(jk);
    for (let i = 0; i < 6; i++) { const h = new T.Mesh(new T.CircleGeometry(.012, 10), MAT.black); h.position.set(.26 + i * .07, 0, .043); G.add(h); }
    const br = mesh(new T.CylinderGeometry(.013, .013, .18, 10), MAT.steel); br.rotation.z = Math.PI / 2; br.position.x = .78; G.add(br);
    const ring = mesh(new T.TorusGeometry(.05, .007, 8, 24), MAT.steel); ring.rotation.y = Math.PI / 2; ring.position.set(.62, .1, 0); G.add(ring); const post = mesh(new T.BoxGeometry(.01, .06, .01), MAT.steel); post.position.set(.62, .06, 0); G.add(post);
    const grip = mesh(new T.BoxGeometry(.05, .12, .04), MAT.woodD); grip.position.set(-.2, -.07, 0); grip.rotation.z = -.3; G.add(grip);
    const tray = mesh(new T.BoxGeometry(.12, .1, .1), MAT.oliveD); tray.position.set(.02, -.1, .14); G.add(tray);
    for (let i = 0; i < 14; i++) { const b = mesh(new T.CylinderGeometry(.008, .008, .07, 8), MAT.brass, false); b.position.set(.02 - i * .012, -.04 - i * .022, .1 + Math.sin(i * .5) * .03); b.rotation.x = Math.PI / 2; G.add(b); }
    for (const a of [0, 2.1, 4.2]) { const l = mesh(new T.CylinderGeometry(.012, .012, .8, 8), MAT.steel); l.position.set(Math.cos(a) * .2, -.36, Math.sin(a) * .2); l.rotation.set(Math.sin(a) * .5, 0, -Math.cos(a) * .5); G.add(l); }
    return G; }
  // ---------- SACOS mullidos (como almohadas) ----------
  const bagGeo = (() => { const g = new T.SphereGeometry(.5, 24, 12); const p = g.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i); p.setXYZ(i, Math.sign(x) * Math.pow(Math.abs(x) * 2, .35) * .5 * .66, y * .3, Math.sign(z) * Math.pow(Math.abs(z) * 2, .45) * .5 * .4); } g.computeVertexNormals(); return g; })();
  function bags(cx, cz, R = 2.2, rows = 3, n = 11, span = 2.7, face = 0, bagMat) { const G = new T.Group(); G.name = 'bags';
    for (let r = 0; r < rows; r++) for (let k = 0; k < n; k++) { const a = face - span / 2 + k * span / (n - 1) + (r % 2) * span / (n - 1) / 2; if (r % 2 && k === n - 1) continue;
      const b = mesh(bagGeo, bagMat); b.position.set(cx + Math.sin(a) * R, .15 + r * .27, cz + Math.cos(a) * R); b.rotation.y = a; b.rotation.z = (k % 3 - 1) * .04; G.add(b); }
    return G; }
  // ---------- MANGUERA: tubo que sigue una curva; chorro de agua con gotas ----------
  function hose(points) { const c = new T.CatmullRomCurve3(points.map(p => new T.Vector3(...p)), false, 'centripetal'); const m = mesh(new T.TubeGeometry(c, 120, .022, 12, false), MAT.hose); m.userData.curve = c; return m; }
  function water(from, dir, n = 40, speed = 2.4, grav = 4) { const G = new T.Group(), g = new T.SphereGeometry(.018, 8, 6), mt = M('#bfe8ff', .1, 0, { transparent: true, opacity: .85 });
    for (let i = 0; i < n; i++) { const t = i / n * .55, p = new T.Vector3(...from).addScaledVector(new T.Vector3(...dir).normalize(), speed * t); p.y -= .5 * grav * t * t; const d = new T.Mesh(g, mt); d.position.copy(p); d.scale.setScalar(1 - i / n * .5); G.add(d); }
    const jet = new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3([...Array(10)].map((_, i) => { const t = i / 9 * .4, p = new T.Vector3(...from).addScaledVector(new T.Vector3(...dir).normalize(), speed * t); p.y -= .5 * grav * t * t; return p; })), 40, .012, 8), M('#e8f6ff', .05, 0, { transparent: true, opacity: .7 })); G.add(jet); return G; }
  // ---------- papel cuadriculado (los planos de explicación, en 3D) ----------
  function paperSet() { const G = new T.Group(); G.name = 'paper';
    const c = document.createElement('canvas'); c.width = c.height = 1024; const g = c.getContext('2d'); g.fillStyle = '#f4efe2'; g.fillRect(0, 0, 1024, 1024); g.strokeStyle = '#ddd4c0'; g.lineWidth = 3; for (let i = 0; i <= 16; i++) { g.beginPath(); g.moveTo(i * 64, 0); g.lineTo(i * 64, 1024); g.stroke(); g.beginPath(); g.moveTo(0, i * 64); g.lineTo(1024, i * 64); g.stroke(); }
    const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(4, 4);
    const back = new T.Mesh(new T.PlaneGeometry(8, 8), new T.MeshStandardMaterial({ map: t, roughness: .95 })); back.position.set(0, 2, -1.2); back.receiveShadow = true; G.add(back);
    const floor = new T.Mesh(new T.PlaneGeometry(8, 8), new T.MeshStandardMaterial({ map: t, roughness: .95 })); floor.rotation.x = -Math.PI / 2; floor.position.set(0, 0, 2.8); floor.receiveShadow = true; G.add(floor); return G; }
  // ---------- colocar un objeto en la mano: punto de pantalla + profundidad del personaje → mundo ----------
  function atScreen(x, y, d) { const cam = W2.camera, ndc = new T.Vector3(x / W * 2 - 1, 1 - y / H * 2, .5).unproject(cam), dir = ndc.sub(cam.position).normalize();
    const fwd = new T.Vector3(); cam.getWorldDirection(fwd); return cam.position.clone().addScaledVector(dir, d / dir.dot(fwd)); }
  function clearFront() { for (let i = FRONT.children.length - 1; i >= 0; i--) { const o = FRONT.children[i]; if (o.userData.prop) FRONT.remove(o); } }
  function front(o) { o.userData.prop = 1; FRONT.add(o); return o; }
  function renderFront() { R2.render(FRONT, W2.camera); }
  return { MAT, rifle, setBend, mirror, helmet, stick, mg, bags, hose, water, paperSet, atScreen, front, clearFront, renderFront, FRONT, R2, ink, mesh };
})();
