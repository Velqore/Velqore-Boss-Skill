// Old brass key. Object module: build(K) returns a group centred on the origin, 1 unit = 1 metre x scale. The key hangs along y, bow on top.
export const meta = { name: 'Old brass key', size: [.030, .092, .008], camera: { p: [.05, .02, .20], t: [0, 0, 0], fov: 28 }, spin: 'y' };
export function build(K, o = {}) {
  const { THREE, group, torus, cyl, ball, extrude, lathe, PI, cos, sin } = K, g = group(0, 0, 0, o.parent || K.scene), M = K.mat('brass', o.color || 0xb9852f, .32, 1), D = K.mat('brass', 0x5a3c14, .6, 1);
  // bow: three rings around a small one, like a leaf
  for (let i = 0; i < 3; i++) { const a = PI / 2 + (i - 1) * 1.95; torus(.0082, .0019, M, cos(a) * .0098, .0315 + sin(a) * .0098, 0, g, { n: 20, m: 72, s: [1, 1, .9] }); }
  torus(.0040, .0016, M, 0, .0315, 0, g, { n: 16, m: 48 }); ball(.0019, D, 0, .0315, 0, g);
  const turned = (P, ...r) => lathe(new THREE.CatmullRomCurve3(P.map(p => new THREE.Vector3(p[0], p[1], 0)), false, 'catmullrom', .35).getPoints(150).map(v => [Math.max(0, v.x), v.y]), ...r); // smooth profile, no facets
  // collar and shaft turned on a lathe
  turned([[0, .022], [.0036, .0215], [.0046, .0200], [.0036, .0185], [.0030, .0178], [.0044, .0165], [.0044, .0150], [.0027, .0138], [.0025, .006], [.0024, -.026], [.0024, -.0368], [.0032, -.0378], [.0032, -.0395], [.0018, -.0415], [0, -.0420]], M, 0, 0, 0, g);
  // bit: a plate with cuts, the part that turns the lock
  extrude(s => { s.moveTo(0, -.0225); s.lineTo(.0135, -.0225); s.lineTo(.0135, -.0262); s.lineTo(.0092, -.0262); s.lineTo(.0092, -.0283); s.lineTo(.0135, -.0283); s.lineTo(.0135, -.0325); s.lineTo(.0105, -.0325); s.lineTo(.0105, -.0345); s.lineTo(0, -.0345); s.closePath(); const h = new THREE.Path(); h.moveTo(.0040, -.0262); h.lineTo(.0066, -.0262); h.lineTo(.0066, -.0308); h.lineTo(.0040, -.0308); h.closePath(); s.holes.push(h); }, .0020, .0004, M, .0012, 0, -.0010, g);
  g.scale.setScalar(o.scale || 1); return g;
}
