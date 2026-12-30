// 80 · Objetos en 3D de verdad (como en la referencia): fusil con el cañón que se dobla, espejito cromado, casco, palo,
// ametralladora en trípode, sacos mullidos, manguera que se curva con su chorro de agua y el papel cuadriculado de las explicaciones.
// Dos capas: lo que está en el decorado va en la escena principal (W2.scene, con profundidad real); lo que llevan en la mano
// va en una CAPA DELANTERA (canvas#gl2, encima de los personajes 2D), con la misma cámara.
window.P3D = (() => {
  const T = THREE, W = 1080, H = 1920, V3 = (x, y, z) => new T.Vector3(x, y, z);
  // ---------- capa delantera ----------
  const cv2 = document.getElementById('gl2');
  const R2 = new T.WebGLRenderer({ canvas: cv2, antialias: true, alpha: true, preserveDrawingBuffer: true });
  R2.setPixelRatio(1); R2.setSize(W, H, false); R2.outputColorSpace = T.SRGBColorSpace; R2.setClearColor(0x000000, 0);
  const FRONT = new T.Scene(); FRONT.add(new T.HemisphereLight('#ffffff', '#8a6a48', 1.4)); const key = new T.DirectionalLight('#fff2dc', 2.2); key.position.set(3, 6, 5); FRONT.add(key);
  { const es = new T.Scene(); es.background = new T.Color('#8aa8c8'); const add = (c, x, y, z, w, h, i = 2) => { const m = new T.Mesh(new T.PlaneGeometry(w, h), new T.MeshBasicMaterial({ color: new T.Color(c).multiplyScalar(i), side: T.DoubleSide })); m.position.set(x, y, z); m.lookAt(0, 0, 0); es.add(m); };
    add('#ffffff', 0, 9, 0, 10, 10, 2.4); add('#ffd9a0', -7, 2, -5, 6, 3); add('#a8d0ff', 7, 3, 4, 6, 3); add('#6a5a48', 0, -6, 0, 12, 12, 1); FRONT.environment = new T.PMREMGenerator(R2).fromScene(es, 0, .1, 100).texture; }
  // ---------- materiales con contorno de tinta (casco invertido) ----------
  const INK = new T.ShaderMaterial({ side: T.BackSide, uniforms: { k: { value: .0042 }, col: { value: new T.Color('#16162a') } },
    vertexShader: `uniform float k; void main(){ vec4 mv=modelViewMatrix*vec4(position,1.); vec3 nn=normalize(normalMatrix*normal); mv.xyz+=nn*clamp(-mv.z*k,.0022,.05); gl_Position=projectionMatrix*mv; }`,
    fragmentShader: 'uniform vec3 col; void main(){ gl_FragColor=vec4(col,1.);\n#include <colorspace_fragment>\n}' });
  const M = (col, rough = .6, metal = 0, extra = {}) => new T.MeshStandardMaterial(Object.assign({ color: col, roughness: rough, metalness: metal, envMapIntensity: .9 }, extra));
  const woodTex = (() => { const c = document.createElement('canvas'); c.width = 512; c.height = 128; const g = c.getContext('2d'); g.fillStyle = '#a4642e'; g.fillRect(0, 0, 512, 128);
    for (let i = 0; i < 46; i++) { g.strokeStyle = `rgba(${90 + (i % 3) * 20},${45 + (i % 4) * 8},15,${.25 + (i % 5) * .06})`; g.lineWidth = 1 + (i % 3); g.beginPath(); let y = (i * 2.9) % 128; g.moveTo(0, y); for (let x = 0; x <= 512; x += 32) g.lineTo(x, y + Math.sin(x * .02 + i) * 3); g.stroke(); }
    const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.wrapS = t.wrapT = T.RepeatWrapping; return t; })();
  const MAT = { wood: M('#ffffff', .5, 0, { map: woodTex }), woodD: M('#7a4a24', .55), steel: M('#4c5058', .35, .75), steelL: M('#8a8e98', .3, .8), chrome: M('#e8ecf2', .08, 1), glass: M('#cfe2f4', .02, 1),
    olive: M('#6e7a3a', .55), oliveD: M('#3e4a26', .75), grey: M('#6a7280', .5), greyD: M('#4a4e58', .5, .3), brass: M('#c89a3a', .35, .8), hose: M('#3aa04a', .45), hoseD: M('#2a7a34', .5), stickM: M('#8a5a30', .7), black: M('#121216', .4) };
  const hull = g => { let h = g.clone(); ['normal', 'uv', 'color', 'uv1'].forEach(a => h.deleteAttribute(a)); h = mergeVertices(h, 2e-3); h.computeVertexNormals(); h.clearGroups(); return h; };
  const ink = (mesh, k) => { const h = new T.Mesh(hull(mesh.geometry), INK); if (k) { h.material = INK.clone(); h.material.uniforms.k.value = k; } mesh.add(h); return mesh; };
  const mesh = (geo, mat, inked = true) => { const m = new T.Mesh(geo, mat); m.castShadow = true; m.receiveShadow = true; if (inked) ink(m); return m; };
  // ---------- FUSIL detallado (ANALISIS_REF §2): culata larga con veta, cantonera, guardamanos superior, cajón y cerrojo, alza, gatillo,
  // dos abrazaderas con anillas, correa de cuero con hebilla, cañón que se dobla con JUNTAS en la curva, boca con punto de mira y resalte ----------
  const MET = M('#9aa2b0', .32, .55), METD = M('#5c6270', .38, .55), LEA = M('#7a4a24', .7), BUCK = M('#c8ccd4', .25, .85);
  function stockGeo() { const s = new T.Shape(); s.moveTo(-.63, .045); s.bezierCurveTo(-.6, .07, -.52, .07, -.44, .055); s.lineTo(-.16, .035); s.bezierCurveTo(-.13, .033, -.11, .03, -.09, .03);
    s.lineTo(.34, .022); s.quadraticCurveTo(.36, .01, .34, -.008); s.lineTo(.06, -.02); s.lineTo(-.06, -.028); s.bezierCurveTo(-.1, -.03, -.12, -.06, -.15, -.085); s.bezierCurveTo(-.17, -.1, -.2, -.1, -.22, -.08);
    s.bezierCurveTo(-.32, -.075, -.48, -.095, -.6, -.115); s.bezierCurveTo(-.64, -.1, -.645, -.03, -.63, .045);
    const g = new T.ExtrudeGeometry(s, { depth: .036, bevelEnabled: true, bevelThickness: .009, bevelSize: .008, bevelSegments: 4, curveSegments: 32 }); g.translate(0, 0, -.018); return g; }
  function rimGeo(r, w) { return new T.TorusGeometry(r, w, 10, 28); }
  // cañón como el de la referencia: sale por encima de la madera, codo cerrado de tubería (bend·90°) y caída larga
  const BY = .036, BR = .016, ELB = .045;
  function barrelCurve(bend, len = .95, at = .52, up = 1) { const a = bend * Math.PI / 2, P = [], x0 = -.02;
    for (let i = 0; i <= 12; i++) P.push(new T.Vector3(x0 + (at - x0) * i / 12, BY, 0));
    for (let i = 1; i <= 20; i++) { const t = a * i / 20; P.push(new T.Vector3(at + ELB * Math.sin(t), BY - up * ELB * (1 - Math.cos(t)), 0)); }
    const ex = P[P.length - 1].clone(), dir = new T.Vector3(Math.cos(a), -up * Math.sin(a), 0), rest = Math.max(.05, len - (at - x0) - ELB * a);
    for (let i = 1; i <= 14; i++) P.push(ex.clone().addScaledVector(dir, rest * i / 14));
    return new T.CatmullRomCurve3(P, false, 'centripetal', .5); }
  function rifle(o = {}) { const G = new T.Group(); G.name = 'rifle';
    const st = mesh(stockGeo(), MAT.wood); G.add(st);
    const bp = mesh(new T.BoxGeometry(.012, .17, .05), METD); bp.position.set(-.635, -.035, 0); bp.rotation.z = -.12; G.add(bp);
    const hg = mesh(new T.CapsuleGeometry(.013, .2, 4, 12), MAT.wood); hg.rotation.z = Math.PI / 2; hg.position.set(.23, .02, 0); G.add(hg);
    const rc = mesh(new T.CylinderGeometry(.021, .021, .2, 16), MET); rc.rotation.z = Math.PI / 2; rc.position.set(.02, .03, 0); G.add(rc);
    const tang = mesh(new T.BoxGeometry(.08, .012, .02), MET); tang.position.set(-.1, .036, 0); G.add(tang);
    const bolt = mesh(new T.CylinderGeometry(.0065, .0065, .055, 10), MET); bolt.position.set(-.04, .03, .035); bolt.rotation.set(Math.PI / 2, 0, .5); G.add(bolt);
    const knob = mesh(new T.SphereGeometry(.013, 14, 10), MET); knob.position.set(-.052, .012, .06); G.add(knob);
    const rsight = mesh(new T.BoxGeometry(.03, .022, .018), METD); rsight.position.set(.1, .055, 0); G.add(rsight); const notch = mesh(new T.BoxGeometry(.006, .012, .02), METD); notch.position.set(.11, .07, 0); G.add(notch);
    const mag = mesh(new T.BoxGeometry(.07, .014, .034), METD); mag.position.set(.01, -.026, 0); G.add(mag);
    const tg = mesh(new T.TorusGeometry(.026, .005, 8, 20, Math.PI * 1.1), MET); tg.rotation.z = Math.PI * 1.05; tg.position.set(-.07, -.028, 0); G.add(tg);
    const trig = mesh(new T.BoxGeometry(.006, .026, .006), METD); trig.position.set(-.065, -.03, 0); trig.rotation.z = .3; G.add(trig);
    const bands = [.2, .33]; bands.forEach(x => { const b = mesh(new T.BoxGeometry(.022, .085, .056), MET); b.position.set(x, .012, 0); G.add(b); const sc2 = mesh(new T.BoxGeometry(.008, .01, .06), METD); sc2.position.set(x, .045, 0); G.add(sc2); });
    const sw1 = mesh(rimGeo(.012, .003), MET); sw1.position.set(.33, -.036, 0); G.add(sw1); const sw2 = mesh(rimGeo(.012, .003), MET); sw2.position.set(-.42, -.09, 0); G.add(sw2);
    if (o.sling !== false) { const sc = new T.CatmullRomCurve3([V3(.33, -.045, 0), V3(.15, -.13, .005), V3(-.1, -.17, .01), V3(-.3, -.14, .005), V3(-.42, -.1, 0)]);
      const sl = mesh(new T.TubeGeometry(sc, 40, .008, 4), LEA); sl.scale.z = 2.6; for (let i = 1; i < 9; i++) { const hp = new T.Mesh(new T.SphereGeometry(.0035, 6, 4), MAT.black); hp.position.copy(sc.getPoint(i / 9)); hp.position.z += .022; G.add(hp); } G.add(sl); const bk = mesh(new T.BoxGeometry(.03, .02, .02), BUCK); bk.position.copy(sc.getPoint(.45)); G.add(bk); }
    const bar = mesh(new T.TubeGeometry(barrelCurve(o.bend || 0), 120, BR, 18, false), MET); bar.name = 'barrel'; G.add(bar); G.userData.barrel = bar;
    const joints = new T.Group(); G.add(joints); G.userData.joints = joints;
    const fs = new T.Group(); const fb = mesh(new T.CylinderGeometry(BR * 1.45, BR * 1.45, .06, 18), MET); fb.rotation.z = Math.PI / 2; fs.add(fb); const fp = mesh(new T.BoxGeometry(.008, .026, .008), METD); fp.position.set(.01, BR * 1.45 + .01, 0); fs.add(fp);
    const lug = mesh(new T.BoxGeometry(.012, .012, .055), METD); lug.position.set(-.012, 0, BR * 1.45 + .02); fs.add(lug); G.add(fs); G.userData.sight = fs;
    if (o.mirror) G.add(mirror(o.mirrorMap));
    G.userData.len = o.len || .95; G.userData.up = o.up ? -1 : 1; setBend(G, o.bend || 0); return G; }
  const boreTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d'); g.fillStyle = '#7a808c'; g.fillRect(0, 0, 256, 256);
    for (let i = 0; i < 7; i++) { g.fillStyle = i % 2 ? '#24262c' : '#3a3e48'; g.beginPath(); g.arc(128, 128, 116 - i * 14, 0, 7); g.fill(); } g.fillStyle = '#030304'; g.beginPath(); g.arc(128, 128, 22, 0, 7); g.fill();
    g.strokeStyle = 'rgba(255,255,255,.45)'; g.lineWidth = 9; g.beginPath(); g.arc(128, 128, 110, 3.6, 4.8); g.stroke(); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; return t; })();
  const JM = M('#4a505c', .4, .5);
  function setBend(G, bend) { if (!G.userData.bore) { const b = new T.Mesh(new T.CircleGeometry(BR * 1.45, 32), new T.MeshBasicMaterial({ map: boreTex })); G.add(b); G.userData.bore = b; }
    const bar = G.userData.barrel, c = barrelCurve(bend, G.userData.len || .95, .52, G.userData.up || 1); bar.geometry.dispose(); bar.geometry = new T.TubeGeometry(c, 120, BR, 18, false); bar.children[0].geometry = hull(bar.geometry);
    const J = G.userData.joints; while (J.children.length) J.remove(J.children[0]);
    const L = c.getLength(), sA = .52 + .02, sE = sA + ELB * bend * Math.PI / 2 + .01, marks = [.44, sE + .03]; for (let d = sE + .12; d < L - .06; d += .09) marks.push(d);
    marks.forEach(d => { const u = Math.min(.99, d / L), p = c.getPointAt(u), t = c.getTangentAt(u), cp = mesh(new T.CylinderGeometry(BR * 1.32, BR * 1.32, .022, 18), JM); cp.position.copy(p); cp.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), t); J.add(cp); });
    const p = c.getPoint(1), t = c.getTangent(1), sg = G.userData.sight; sg.position.copy(p).addScaledVector(t, -.028); sg.rotation.z = Math.atan2(t.y, t.x);
    G.userData.bend = bend; G.userData.tip = p; G.userData.tipDir = t; const bo = G.userData.bore; bo.position.copy(p).addScaledVector(t, .0025); bo.lookAt(bo.position.clone().add(t)); }
  // espejo tipo lupa de dentista: abrazadera al cañón, brazo de dos tramos con rótulas, aro cromado GRUESO y cristal que refleja (map opcional)
  function mirror(map) { const G = new T.Group(); G.name = 'mirror';
    const cl = mesh(new T.CylinderGeometry(BR * 1.5, BR * 1.5, .03, 18), MET); cl.rotation.z = Math.PI / 2; cl.position.set(.47, BY, 0); G.add(cl);
    const arm = mesh(new T.CylinderGeometry(.007, .007, .07, 10), MET); arm.position.set(.47, BY + .05, 0); G.add(arm); const kn = mesh(new T.SphereGeometry(.011, 10, 8), MET); kn.position.set(.47, BY + .085, 0); G.add(kn);
    const H = new T.Group(); H.position.set(.47, BY + .16, 0); H.rotation.y = -Math.PI / 4; G.add(H); G.userData.head = H;
    const rim = mesh(new T.TorusGeometry(.068, .014, 16, 48), MAT.chrome); H.add(rim); const rim2 = new T.Mesh(new T.TorusGeometry(.058, .004, 8, 48), METD); rim2.position.z = .006; H.add(rim2);
    const gm = map ? new T.MeshBasicMaterial({ map }) : new T.MeshStandardMaterial({ color: '#dce8f4', roughness: .02, metalness: 1, envMapIntensity: 1.4 });
    const face = new T.Mesh(new T.CircleGeometry(.058, 48), gm); face.position.z = .002; H.add(face); G.userData.glass = face;
    const shine = new T.Mesh(new T.RingGeometry(.035, .048, 24, 1, 2.2, 1.0), new T.MeshBasicMaterial({ color: '#ffffff', transparent: true, opacity: .45 })); shine.position.z = .004; H.add(shine);
    const back = mesh(new T.CylinderGeometry(.068, .068, .01, 40), METD); back.rotation.x = Math.PI / 2; back.position.z = -.007; H.add(back);
    const stem = mesh(new T.CylinderGeometry(.007, .007, .05, 10), MET); stem.position.set(0, -.09, -.004); H.add(stem); return G; }
  // ---------- CASCO detallado (§3): cúpula con brillo, ala marcada, barboquejo, remaches; agujero = negro + anillo quemado + pétalos ----------
  const holeTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d');
    g.fillStyle = 'rgba(120,120,120,.9)'; g.beginPath(); for (let i = 0; i < 14; i++) { const a = i / 14 * 6.283, r = 70 + (i % 2) * 22; g.lineTo(128 + Math.cos(a) * r, 128 + Math.sin(a) * r); } g.fill();
    g.fillStyle = '#f4f2ea'; for (let i = 0; i < 6; i++) { const a = i / 6 * 6.283 + .3; g.beginPath(); g.moveTo(128 + Math.cos(a - .25) * 40, 128 + Math.sin(a - .25) * 40); g.lineTo(128 + Math.cos(a) * 96, 128 + Math.sin(a) * 96); g.lineTo(128 + Math.cos(a + .25) * 40, 128 + Math.sin(a + .25) * 40); g.fill(); }
    g.fillStyle = '#3a3a3e'; g.beginPath(); g.arc(128, 128, 52, 0, 7); g.fill(); g.fillStyle = '#050505'; g.beginPath(); g.arc(128, 128, 38, 0, 7); g.fill();
    g.strokeStyle = '#1c1c34'; g.lineWidth = 6; g.beginPath(); g.arc(128, 128, 52, 0, 7); g.stroke(); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; return t; })();
  const HOLEM = new T.MeshBasicMaterial({ map: holeTex, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4 });
  function helmet(col = MAT.olive, holes = 0, enemigo = false, o_strap = false) { const G = new T.Group(); G.name = 'helmet';
    const dome = mesh(new T.SphereGeometry(.15, 40, 20, 0, Math.PI * 2, 0, enemigo ? Math.PI * .56 : Math.PI * .5), col); dome.scale.set(1.0, 1.05, 1.1); G.add(dome);
    const rim = mesh(enemigo ? new T.CylinderGeometry(.157, .185, .1, 40, 1, true) : new T.CylinderGeometry(.152, .162, .018, 40, 1, true), col); rim.position.y = enemigo ? -.045 : -.006; rim.scale.set(1.0, 1, 1.1); G.add(rim);
    const lip = mesh(new T.TorusGeometry(enemigo ? .185 : .163, .0075, 8, 48), col); lip.rotation.x = Math.PI / 2; lip.position.y = enemigo ? -.095 : -.017; lip.scale.set(1.0, 1.1, 1); G.add(lip);
    for (const sd of [-1, 1]) { const rv = mesh(new T.SphereGeometry(.007, 8, 6), col, false); rv.position.set(sd * .152, .03, 0); G.add(rv); }
    if (!enemigo) { const strap = mesh(new T.TubeGeometry(new T.CatmullRomCurve3([V3(-.155, -.01, .02), V3(-.13, -.07, .06), V3(0, -.1, .11), V3(.13, -.07, .06), V3(.155, -.01, .02)]), 30, .005, 6), MAT.oliveD); strap.visible = !!(o_strap); G.add(strap); }
    const hl = new T.Mesh(new T.SphereGeometry(.03, 12, 8), new T.MeshBasicMaterial({ color: '#ffffff', transparent: true, opacity: .28 })); hl.position.set(-.05, .11, .06); hl.scale.set(1.6, .6, 1); G.add(hl);
    for (let i = 0; i < holes; i++) { const a = .5 + i * 1.6, el = .6 - i * .15, p = V3(Math.sin(a) * Math.cos(el) * .157, Math.sin(el) * .137, Math.cos(a) * Math.cos(el) * .168);
      const h = new T.Mesh(new T.PlaneGeometry(.11, .11), HOLEM); h.position.copy(p).multiplyScalar(1.05); h.lookAt(p.clone().multiplyScalar(2)); G.add(h); }
    return G; }
  function stick(len = 1.3) { return mesh(new T.CylinderGeometry(.012, .014, len, 8), MAT.stickM); }
  // ---------- AMETRALLADORA en trípode: cajón, camisa de refrigeración con agujeros, cañón, anillo de mira, asas, cinta de balas ----------
  // ametralladora como la de la referencia (tipo Browning en trípode bajo): cajón con tapa y alza, camisa del cañón agujereada en filas,
  // manguito en la boca con punto de mira, empuñadura de madera, manivela con bola, asa cuadrada, trípode de tres patas largas y finas
  function mg() { const G = new T.Group(); G.name = 'mg'; const A = M('#8e949e', .32, .55), B = M('#5e646e', .38, .5), H = M('#1a1a1e', .6);
    const rc = mesh(new T.BoxGeometry(.32, .11, .095), A); rc.position.set(0, .06, 0); G.add(rc);
    const cov = mesh(new T.BoxGeometry(.24, .025, .1), B); cov.position.set(-.02, .125, 0); G.add(cov);
    const rs = mesh(new T.BoxGeometry(.025, .05, .03), B); rs.position.set(-.1, .16, 0); G.add(rs); const rsn = mesh(new T.BoxGeometry(.008, .02, .032), H); rsn.position.set(-.1, .19, 0); G.add(rsn);
    const back = mesh(new T.BoxGeometry(.03, .12, .1), B); back.position.set(-.175, .05, 0); G.add(back);
    const grip = mesh(new T.CylinderGeometry(.022, .026, .14, 12), MAT.woodD); grip.position.set(-.21, -.03, 0); grip.rotation.z = .5; G.add(grip);
    const knobRod = mesh(new T.CylinderGeometry(.008, .008, .09, 8), B); knobRod.rotation.x = Math.PI / 2; knobRod.position.set(-.06, .06, .09); G.add(knobRod);
    const knob = mesh(new T.SphereGeometry(.028, 14, 10), MAT.black); knob.position.set(-.06, .06, .14); G.add(knob);
    const hdl = mesh(new T.BoxGeometry(.09, .05, .05), B); hdl.position.set(-.05, .07, -.08); G.add(hdl);
    const jk = mesh(new T.CylinderGeometry(.032, .032, .5, 24), A); jk.rotation.z = Math.PI / 2; jk.position.set(.41, .055, 0); G.add(jk);
    for (let i = 0; i < 9; i++) for (let k = 0; k < 6; k++) { const a = k / 6 * Math.PI * 2 + (i % 2) * .5, h = new T.Mesh(new T.CircleGeometry(.0085, 10), H); h.position.set(.2 + i * .05, .055 + Math.sin(a) * .0325, Math.cos(a) * .0325); h.lookAt(h.position.clone().add(V3(0, Math.sin(a), Math.cos(a)))); G.add(h); }
    const mz = mesh(new T.CylinderGeometry(.036, .036, .06, 20), B); mz.rotation.z = Math.PI / 2; mz.position.set(.69, .055, 0); G.add(mz);
    const bore = new T.Mesh(new T.CircleGeometry(.03, 24), new T.MeshBasicMaterial({ map: boreTex })); bore.position.set(.721, .055, 0); bore.rotation.y = Math.PI / 2; G.add(bore);
    const fsp = mesh(new T.BoxGeometry(.01, .04, .01), B); fsp.position.set(.64, .1, 0); G.add(fsp);
    const pin = mesh(new T.CylinderGeometry(.018, .022, .12, 10), B); pin.position.set(.02, -.05, 0); G.add(pin);
    const head = mesh(new T.CylinderGeometry(.04, .04, .03, 14), B); head.position.set(.02, -.11, 0); G.add(head);
    for (const [ax, az, len, tilt] of [[.5, .45, .7, .9], [.5, -.45, .7, .9], [-.9, 0, .78, .95]]) { const dir = V3(ax, 0, az).normalize(), L = len, p0 = V3(.02, -.11, 0), p1 = p0.clone().add(dir.clone().multiplyScalar(Math.sin(tilt) * L)).add(V3(0, -Math.cos(tilt) * L, 0));
      const lg = mesh(new T.CylinderGeometry(.011, .009, L, 8), A); lg.position.copy(p0).add(p1).multiplyScalar(.5); lg.quaternion.setFromUnitVectors(V3(0, 1, 0), p1.clone().sub(p0).normalize()); G.add(lg);
      const ft = mesh(new T.BoxGeometry(.05, .012, .03), B); ft.position.copy(p1); G.add(ft); }
    const beltC = new T.CatmullRomCurve3([V3(0, .05, -.06), V3(.02, -.02, -.15), V3(.05, -.12, -.2), V3(.1, -.18, -.18)]);
    for (let i = 0; i <= 12; i++) { const c = mesh(new T.CylinderGeometry(.008, .008, .05, 8), MAT.brass, false); c.position.copy(beltC.getPoint(i / 12)); c.rotation.set(0, 0, Math.PI / 2); G.add(c);
      const tip = mesh(new T.ConeGeometry(.008, .02, 8), MAT.brass, false); tip.position.copy(c.position).add(V3(.035, 0, 0)); tip.rotation.z = -Math.PI / 2; G.add(tip); }
    G.userData.muzzle = V3(.72, .055, 0); return G; }
  // ---------- SACOS mullidos (como almohadas) ----------
  const bagGeo = (() => { const g = new T.SphereGeometry(.5, 24, 12); const p = g.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i); p.setXYZ(i, Math.sign(x) * Math.pow(Math.abs(x) * 2, .35) * .5 * .66, y * .3, Math.sign(z) * Math.pow(Math.abs(z) * 2, .45) * .5 * .4); } g.computeVertexNormals(); return g; })();
  function bags(cx, cz, R = 2.2, rows = 3, n = 11, span = 2.7, face = 0, bagMat) { const G = new T.Group(); G.name = 'bags';
    for (let r = 0; r < rows; r++) for (let k = 0; k < n; k++) { const a = face - span / 2 + k * span / (n - 1) + (r % 2) * span / (n - 1) / 2; if (r % 2 && k === n - 1) continue;
      const b = mesh(bagGeo, bagMat); b.position.set(cx + Math.sin(a) * R, .15 + r * .27, cz + Math.cos(a) * R); b.rotation.y = a; b.rotation.z = (k % 3 - 1) * .04; G.add(b); }
    return G; }
  // muro recto de sacos en pirámide (como el del nido de la referencia): filas escalonadas, cada saco algo girado
  function bagWall(x0, x1, z, rows = 4, ry = 0, bagMat, sc = 1) { const G = new T.Group(), w = .62 * sc; G.name = 'bagwall';
    for (let r = 0; r < rows; r++) { const n = Math.max(1, Math.floor((x1 - x0) / w) - (r > rows - 2 ? 1 : 0)), off = (r % 2) * w / 2 + (r > rows - 2 ? w / 2 : 0);
      for (let k = 0; k < n; k++) { const b = mesh(bagGeo, bagMat); b.position.set(x0 + w / 2 + off + k * w, (.16 + r * .28) * sc, z + (r % 2 ? .03 : 0)); b.rotation.set(0, (k % 3 - 1) * .05, (k % 2 ? .04 : -.03)); b.scale.set(sc, 1.05 * sc, 1.1 * sc); G.add(b); } }
    G.rotation.y = ry; return G; }
  // sillón de orejas granate, redondeado (§4)
  function armchair() { const G = new T.Group(), V = M('#7e2c22', .75), V2 = M('#9a3a2c', .7), rb = (w, h, d, r = .06) => new T.CapsuleGeometry(r, 1, 4, 10);
    const seat = mesh(new T.BoxGeometry(.7, .2, .62), V2); seat.position.set(0, .42, 0); G.add(seat);
    const base = mesh(new T.BoxGeometry(.78, .32, .66), V); base.position.set(0, .18, .0); G.add(base);
    const back = mesh(new T.CapsuleGeometry(.36, .55, 8, 16), V); back.scale.set(1.1, 1, .35); back.position.set(0, .95, -.3); G.add(back);
    for (const sd of [-1, 1]) { const arm = mesh(new T.CapsuleGeometry(.1, .5, 6, 12), V2); arm.rotation.x = Math.PI / 2; arm.position.set(sd * .4, .62, .02); G.add(arm);
      const wing = mesh(new T.CapsuleGeometry(.12, .3, 6, 12), V); wing.scale.set(.6, 1, .9); wing.position.set(sd * .4, 1.1, -.22); G.add(wing);
      for (const z of [-.25, .25]) { const lg = mesh(new T.CylinderGeometry(.03, .022, .1, 8), MAT.woodD); lg.position.set(sd * .33, .02, z); G.add(lg); } }
    return G; }
  // ---------- MANGUERA: tubo que sigue una curva; chorro de agua con gotas ----------
  function hose(points) { const c = new T.CatmullRomCurve3(points.map(p => new T.Vector3(...p)), false, 'centripetal'); const m = mesh(new T.TubeGeometry(c, 120, .022, 12, false), MAT.hose); m.userData.curve = c; return m; }
  function water(from, dir, n = 40, speed = 2.4, grav = 4) { const G = new T.Group(), g = new T.SphereGeometry(.018, 8, 6), mt = M('#bfe8ff', .1, 0, { transparent: true, opacity: .85 });
    for (let i = 0; i < n; i++) { const t = i / n * .55, p = new T.Vector3(...from).addScaledVector(new T.Vector3(...dir).normalize(), speed * t); p.y -= .5 * grav * t * t; const d = new T.Mesh(g, mt); d.position.copy(p); d.scale.setScalar(1 - i / n * .5); G.add(d); }
    const jet = new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3([...Array(10)].map((_, i) => { const t = i / 9 * .4, p = new T.Vector3(...from).addScaledVector(new T.Vector3(...dir).normalize(), speed * t); p.y -= .5 * grav * t * t; return p; })), 40, .012, 8), M('#e8f6ff', .05, 0, { transparent: true, opacity: .7 })); G.add(jet); return G; }
  // ---------- papel cuadriculado (los planos de explicación, en 3D) ----------
  function paperSet() { const G = new T.Group(); G.name = 'paper';
    // papel de la referencia (medido): crema #ece3c8, cuadrícula #d6c8a8, un doblez vertical algo más oscuro; sin luz (color exacto)
    const c = document.createElement('canvas'); c.width = c.height = 1024; const g = c.getContext('2d'); g.fillStyle = '#ece3c8'; g.fillRect(0, 0, 1024, 1024);
    g.strokeStyle = '#d6c8a8'; g.lineWidth = 4; for (let i = 0; i <= 8; i++) { g.beginPath(); g.moveTo(i * 128, 0); g.lineTo(i * 128, 1024); g.stroke(); g.beginPath(); g.moveTo(0, i * 128); g.lineTo(1024, i * 128); g.stroke(); }
    const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(4, 4); t.anisotropy = 8;
    const pm = new T.MeshBasicMaterial({ map: t, toneMapped: false, fog: false });
    const back = new T.Mesh(new T.PlaneGeometry(8, 8), pm); back.position.set(0, 2, -1.2); G.add(back);
    const fold = new T.Mesh(new T.PlaneGeometry(.035, 8), new T.MeshBasicMaterial({ color: '#d9ceb2', toneMapped: false, fog: false })); fold.position.set(.55, 2, -1.19); G.add(fold);
    const floor = new T.Mesh(new T.PlaneGeometry(8, 8), pm); floor.rotation.x = -Math.PI / 2; floor.position.set(0, 0, 2.8); G.add(floor); return G; }
  // ---------- colocar un objeto en la mano: punto de pantalla + profundidad del personaje → mundo ----------
  function atScreen(x, y, d) { const cam = W2.camera, ndc = new T.Vector3(x / W * 2 - 1, 1 - y / H * 2, .5).unproject(cam), dir = ndc.sub(cam.position).normalize();
    const fwd = new T.Vector3(); cam.getWorldDirection(fwd); return cam.position.clone().addScaledVector(dir, d / dir.dot(fwd)); }
  function clearFront() { for (let i = FRONT.children.length - 1; i >= 0; i--) { const o = FRONT.children[i]; if (o.userData.prop) { FRONT.remove(o); o.traverse(c => { if (c.geometry) c.geometry.dispose(); }); } } }   // libera la memoria gráfica
  function front(o) { o.userData.prop = 1; FRONT.add(o); return o; }
  function renderFront() { R2.render(FRONT, W2.camera); }
  return { MAT, bagWall, armchair, rifle, setBend, mirror, helmet, stick, mg, bags, hose, water, paperSet, atScreen, front, clearFront, renderFront, FRONT, R2, ink, mesh };
})();
