// Captions that follow the spoken word, screen graphics, film grain. All sizes are for a picture W wide.
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), hs = n => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
export const back = k => k <= 0 ? 0 : k >= 1 ? 1 : 1 + 2.2 * (k - 1) ** 3 + 1.2 * (k - 1) ** 2;
// reels: big condensed caps, the word being said turns yellow. soft: rounded sentence case, white with a black edge, sits low and quiet. paper: ink on a torn paper strip.
export const STYLES = {
  reels: { font: s => `${s}px AN`, size: .089, upper: true, fill: '#fff', now: '#FFC62E', later: 'rgba(255,255,255,.82)', edge: 'rgba(3,7,16,.96)', edgeW: .23, y: .79, max: .79, words: 4, pop: .16 },
  soft: { font: s => `800 ${s}px BL`, size: .078, fill: '#fff', now: '#fff', later: '#fff', edge: 'rgba(12,8,6,.94)', edgeW: .20, y: .775, max: .80, words: 3, pop: .06 },
  paper: { font: s => `800 ${s}px BL`, size: .070, fill: '#2a1a12', now: '#B3261E', later: 'rgba(42,26,18,.55)', paper: '#f4e9d2', y: .80, max: .80, words: 4, pop: .10 },
};
let CH, KEY;
const strip = w => w.replace(/[,.]+$/, '');
function chunk(x, TL, S, W) {
  const px = S.size * W, sp = px * .27, width = c => c.reduce((a, q) => a + x.measureText(q.t).width, 0) + sp * (c.length - 1); CH = []; x.font = S.font(px);
  for (const l of TL.L) {
    const P = [[]]; for (const q of l.words) { let t = strip(q.w.replace(/_/g, ' ')); if (S.upper) t = t.toUpperCase(); P[P.length - 1].push({ t, s: l.s + q.s, e: l.s + q.e }); if (/[.,?!]$/.test(q.w)) P.push([]); }
    for (const p of P) { if (!p.length) continue; const n = Math.max(Math.ceil(p.length / S.words), Math.ceil(width(p) / (S.max * W))), goal = width(p) / n; let c = [], left = n; p.forEach((w, i) => { c.push(w); const rest = p.length - i - 1; if (left > 1 && rest > 0 && (width(c) >= goal * .92 || c.length >= S.words || rest < left || width(c.concat([p[i + 1]])) > S.max * W)) { CH.push(Object.assign(c, { who: l.who, line: l.id })); c = []; left--; } }); if (c.length) CH.push(Object.assign(c, { who: l.who, line: l.id })); }
  }
  CH.forEach((c, i) => { const n = CH[i + 1]; c.a = c[0].s - .05; c.b = Math.min(n ? n[0].s - .05 : 1e9, c[c.length - 1].e + .45, TL.dur - .3); });
}
export function captions(x, TL, t, o = {}) {
  const S = { ...STYLES[o.style || 'reels'], ...o }, { W, H } = o; if (KEY !== (o.style || 'reels')) { KEY = o.style || 'reels'; CH = null; } x.save(); if (!CH) chunk(x, TL, S, W); const c = CH.find(c => t >= c.a && t < c.b); if (!c) { x.restore(); return; }
  const px = S.size * W, sp = px * .27; x.font = S.font(px); x.textAlign = 'left'; x.lineJoin = 'round'; const ws = c.map(q => x.measureText(q.t).width), tot = ws.reduce((a, b) => a + b, 0) + sp * (c.length - 1), k = back((t - c.a) / .14), y = S.y * H; let X = W / 2 - tot / 2; x.globalAlpha = 1 - cl((t - c.b + .1) / .1);
  if (S.paper) { const w = tot + px * 1.1, h = px * 1.5, n = 46; x.save(); x.translate(W / 2, y - px * .33); x.rotate(-.012); x.scale(lerpK(k), lerpK(k)); x.shadowColor = 'rgba(0,0,0,.5)'; x.shadowBlur = px * .3; x.shadowOffsetY = px * .1; x.fillStyle = S.paper; x.beginPath(); for (let i = 0; i <= n; i++) x.lineTo(-w / 2 + w * i / n, -h / 2 + (hs(i + c.a * 7) - .5) * px * .12); for (let i = 0; i <= n; i++) x.lineTo(w / 2 - w * i / n, h / 2 + (hs(i + 60 + c.a * 7) - .5) * px * .12); x.closePath(); x.fill(); x.restore(); }
  c.forEach((q, i) => { const on = t >= q.s - .03 && t < (c[i + 1] ? c[i + 1].s - .03 : q.e + .12), said = t >= q.s - .03, z = (1 - S.pop + S.pop * k) * (on && S.pop > .08 ? 1.07 : 1); x.save(); x.translate(X + ws[i] / 2, y - px * .35); x.scale(z, z); x.translate(-ws[i] / 2, px * .35); if (S.edge) { x.strokeStyle = S.edge; x.lineWidth = px * S.edgeW; x.strokeText(q.t, 0, 0); } x.fillStyle = on ? S.now : said ? S.fill : S.later; x.fillText(q.t, 0, 0); x.restore(); X += ws[i] + sp; }); x.restore();
}
const lerpK = k => .9 + .1 * k;
export const text = (x, s, X, Y, font, col, o = {}) => { x.save(); x.font = font; x.textAlign = o.al || 'center'; x.letterSpacing = (o.ls || 0) + 'px'; if (o.edge) { x.lineJoin = 'round'; x.lineWidth = o.edgeW || 14; x.strokeStyle = o.edge; x.strokeText(s, X, Y); } x.fillStyle = col; x.fillText(s, X, Y); const w = x.measureText(s).width; x.restore(); return w; };
export const popIn = (x, X, Y, k, fn, r = 0) => { if (k <= 0) return; x.save(); x.translate(X, Y); x.rotate(r); const s = back(k); x.scale(s, s); x.globalAlpha *= cl(k * 3); fn(); x.restore(); };
export const chip = (x, k, X, Y, s, col = '#FFC62E', o = {}) => popIn(x, X, Y, k, () => { const S = o.s || 84; x.font = S + 'px AN'; const w = x.measureText(s).width + S * .76, h = S * 1.42; x.shadowColor = 'rgba(0,0,0,.55)'; x.shadowBlur = 30; x.shadowOffsetY = 10; x.fillStyle = o.bg || 'rgba(6,12,24,.90)'; x.beginPath(); x.roundRect(-w / 2, -h / 2, w, h, 22); x.fill(); x.shadowColor = 'transparent'; x.strokeStyle = col; x.lineWidth = 6; x.stroke(); text(x, s, 0, S * .37, S + 'px AN', col); }, o.r || 0);
export const foot = (x, k, s, X, Y, px = 34) => { if (k <= 0) return; x.save(); x.globalAlpha = k * .92; text(x, s, X, Y, `600 ${px}px BC`, 'rgba(236,243,251,.92)', { edge: 'rgba(3,8,18,.85)', edgeW: px * .26 }); x.restore(); };
let G; export function grain(x, t, W, H, k = 1) { if (!G) { G = document.createElement('canvas'); G.width = 480; G.height = 270; const g = G.getContext('2d'), d = g.createImageData(480, 270); for (let i = 0; i < 480 * 270; i++) { d.data[i * 4] = d.data[i * 4 + 1] = d.data[i * 4 + 2] = hs(i * 1.37 + 9) * 255; d.data[i * 4 + 3] = 255; } g.putImageData(d, 0, 0); } x.save(); x.globalCompositeOperation = 'overlay'; x.globalAlpha = .045 * k; const f = Math.round(t * 24), ox = -Math.floor(hs(f) * 200), oy = -Math.floor(hs(f + 3) * 200); for (let a = ox; a < W; a += 960) for (let b = oy; b < H; b += 540) x.drawImage(G, a, b, 960, 540); x.restore(); }
