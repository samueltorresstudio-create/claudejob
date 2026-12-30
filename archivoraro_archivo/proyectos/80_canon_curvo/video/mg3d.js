// Ametralladora del 80 copiada de la referencia (vista de espaldas, fotograma 47).
// Piezas: cajón gris, tapa con rendijas, alza de dos escalones, asa con bola a la derecha,
// alimentador y cinta de latón a la izquierda, ventana marrón detrás, empuñadura de madera con aro gris,
// camisa del cañón agujereada, boca con aro y trípode.
// Mismo sombreado de dibujo (3 tonos) y contorno de tinta que el fusil (rifle3d.js).
// Mantiene las medidas del mg() anterior: cañón en +X, boca en (.72, .055, 0).
(() => {
  const T = THREE, P = window.P3D, C = P.TOON, mk = P.inkMesh, V3 = (x, y, z) => new T.Vector3(x, y, z);
  const add = (G, m, x, y, z, rx = 0, ry = 0, rz = 0) => { m.position.set(x, y, z); m.rotation.set(rx, ry, rz); G.add(m); return m; };
  const gun = P.toon('#8d939f', { mid: '#666c7a', dark: '#3a3d4c', sP: 70, sT: .5 });
  const gunD = P.toon('#5d626e', { mid: '#434652', dark: '#24252f', sP: 60, sT: .5, sA: .8 });
  const black = P.toon('#26272e', { mid: '#18191e', dark: '#0b0b0e', sP: 90, sT: .4 });
  const brass = P.toon('#f0c45a', { mid: '#c8943a', dark: '#82561e', sP: 60, sT: .5, spec: '#fff4c8' });
  const hole = new T.MeshBasicMaterial({ color: '#15161b' });
  function mg() {
    const G = new T.Group(); G.name = 'mg';
    // cajón y tapa con rendijas
    add(G, mk(P.rbox(.32, .11, .076, .008), gun), 0, .06, 0);
    add(G, mk(P.rbox(.25, .03, .084, .006), gunD), -.015, .128, 0);
    for (let i = 0; i < 5; i++) add(G, new T.Mesh(new T.BoxGeometry(.008, .004, .055), hole), -.1 + i * .035, .144, 0);
    // alza de dos escalones con muesca
    add(G, mk(P.rbox(.04, .03, .05, .004), gunD), -.11, .158, 0);
    add(G, mk(P.rbox(.022, .04, .03, .003), gunD), -.11, .19, 0);
    add(G, new T.Mesh(new T.BoxGeometry(.024, .012, .008), hole), -.11, .206, 0);
    // placa trasera con ventana marrón y empuñadura de madera con aro gris
    add(G, mk(P.rbox(.03, .14, .086, .006), gunD), -.172, .05, 0);
    add(G, mk(P.rbox(.008, .04, .056, .003), C.leather), -.189, .075, 0);
    add(G, mk(new T.CylinderGeometry(.034, .03, .13, 20), C.leather), -.25, .0, 0, 0, 0, Math.PI / 2 - .25);
    add(G, mk(P.collar(.036, .022), gun), -.318, -.018, 0, 0, 0, Math.PI / 2 - .25);
    add(G, new T.Mesh(new T.CircleGeometry(.02, 20), hole), -.33, -.021, 0, 0, -Math.PI / 2, 0);
    // asa de carga: varilla y bola negra a la derecha (+Z)
    add(G, mk(new T.CylinderGeometry(.009, .009, .1, 10), gun), -.05, .07, .1, Math.PI / 2, 0, 0);
    add(G, mk(new T.SphereGeometry(.03, 18, 12), black), -.05, .07, .155);
    // alimentador a la izquierda (-Z) con su tambor
    add(G, mk(P.rbox(.1, .055, .05, .005), gunD), -.04, .07, -.075);
    add(G, mk(new T.CylinderGeometry(.022, .022, .06, 16), gun), -.04, .07, -.11, Math.PI / 2, 0, 0);
    // camisa del cañón agujereada, aros y boca
    add(G, mk(new T.CylinderGeometry(.036, .036, .5, 28), gun), .41, .055, 0, 0, 0, Math.PI / 2);
    for (let i = 0; i < 9; i++) for (let k = 0; k < 6; k++) { const a = k / 6 * Math.PI * 2 + (i % 2) * .5, h = new T.Mesh(new T.CircleGeometry(.009, 12), hole);
      h.position.set(.2 + i * .05, .055 + Math.sin(a) * .0365, Math.cos(a) * .0365); h.lookAt(h.position.x, .055 + Math.sin(a), Math.cos(a)); G.add(h); }
    for (const x of [.17, .655]) add(G, mk(P.collar(.041, .03), gunD), x, .055, 0, 0, 0, Math.PI / 2);
    add(G, mk(new T.CylinderGeometry(.03, .034, .05, 22), gunD), .695, .055, 0, 0, 0, Math.PI / 2);
    add(G, new T.Mesh(new T.CircleGeometry(.022, 22), hole), .7215, .055, 0, 0, Math.PI / 2, 0);
    add(G, mk(P.rbox(.012, .05, .012, .003), gunD), .64, .11, 0);
    // trípode: pivote, cabeza y tres patas
    add(G, mk(new T.CylinderGeometry(.018, .022, .12, 14), gunD), .02, -.05, 0);
    add(G, mk(P.collar(.045, .035), gun), .02, -.11, 0);
    for (const [ax, az, len, tilt] of [[.5, .45, .7, .9], [.5, -.45, .7, .9], [-.9, 0, .78, .95]]) {
      const dir = V3(ax, 0, az).normalize(), p0 = V3(.02, -.11, 0), p1 = p0.clone().add(dir.clone().multiplyScalar(Math.sin(tilt) * len)).add(V3(0, -Math.cos(tilt) * len, 0));
      const lg = mk(new T.CylinderGeometry(.012, .01, len, 10), gunD); lg.position.copy(p0).add(p1).multiplyScalar(.5); lg.quaternion.setFromUnitVectors(V3(0, 1, 0), p1.clone().sub(p0).normalize()); G.add(lg);
      const ft = mk(P.rbox(.06, .014, .035, .004), gun); ft.position.copy(p1); G.add(ft); }
    // cinta de latón saliendo por la izquierda
    const beltC = new T.CatmullRomCurve3([V3(-.04, .07, -.14), V3(-.02, .0, -.2), V3(.02, -.1, -.24), V3(.08, -.18, -.22)]);
    for (let i = 0; i <= 12; i++) { const p = beltC.getPoint(i / 12), c = mk(new T.CylinderGeometry(.009, .009, .055, 10), brass); c.position.copy(p); c.rotation.set(0, 0, Math.PI / 2); G.add(c);
      const tip = mk(new T.ConeGeometry(.009, .018, 10), brass, false); tip.position.set(p.x + .036, p.y, p.z); tip.rotation.set(0, 0, -Math.PI / 2); G.add(tip); }
    return G;
  }
  P.mg = mg;
})();
