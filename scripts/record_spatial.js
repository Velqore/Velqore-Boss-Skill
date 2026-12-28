#!/usr/bin/env node
/* Replay a three.js film and write down the REAL camera, lens and lights of every shot.
     node record_spatial.js --film <film dir> <out.json> [samples per second]                      a film made with this engine
     node record_spatial.js <web root> <page?query> <expression that draws time t, e.g. "renderAt(t)"> <seconds> <out.json> [samples per second]
   Works on any page that imports a local three.module.js and can draw an arbitrary time.
   It serves the page itself and adds one line to three.js in memory, so no project file is touched. */
const http = require('http'), fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
let [,, root, page0, expr, secs, out, rate = '4'] = process.argv; const E = path.join(__dirname, '../engine'); let film = null;
if (root === '--film' && expr) { film = path.resolve(page0); rate = secs || '4'; out = expr; const J = (f, d) => { try { return JSON.parse(fs.readFileSync(path.join(film, f))); } catch { return d; } }, C = J('film.json', {}); secs = J('timeline.json', { dur: C.dur || 10 }).dur; root = E; page0 = `stage.html?w=${C.w || 1080}&h=${C.h || 1920}&s=.1&dur=${secs}`; expr = 'window.go(t)'; }
if (!out) { console.error(fs.readFileSync(__filename, 'utf8').split('*/')[0]); process.exit(1); }
const ty = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.json': 'application/json', '.woff2': 'font/woff2', '.svg': 'image/svg+xml', '.jpg': 'image/jpeg', '.png': 'image/png', '.glb': 'model/gltf-binary' };
const patch = s => s.replace(/this\.isPerspectiveCamera = true;/, '$&(globalThis.__cams||(globalThis.__cams=[])).push(this);').replace(/this\.is(Spot|Directional|Point)Light = true;/g, '$&(globalThis.__lights||(globalThis.__lights=[])).push(this);');
const srv = http.createServer((q, r) => { const u = decodeURIComponent(q.url.split('?')[0]), f = !film ? path.join(root, u) : u.startsWith('/npm/') ? path.join(E, 'node_modules', u.slice(5)) : u.startsWith('/film/') ? path.join(film, u.slice(6)) : u.startsWith('/engine/') ? path.join(E, u.slice(8)) : u.startsWith('/studio/') ? path.join(E, '../studio', u.slice(8)) : path.join(E, u); fs.readFile(f, (e, d) => { r.writeHead(e ? 404 : 200, { 'content-type': ty[path.extname(f)] || 'application/octet-stream', 'cache-control': 'no-store' }); r.end(e ? '' : /three(\.module|\.core)?(\.min)?\.js$/.test(f) ? patch(d.toString()) : d); }); });
const deg = x => Math.round(x * 1800 / Math.PI) / 10, r3 = a => a.map(x => Math.round(x * 100) / 100);
srv.listen(0, '127.0.0.1', async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('pageerror', e => console.error('page:', e.message.slice(0, 200)));
  await p.goto(`http://127.0.0.1:${srv.address().port}/${page0}`, { waitUntil: 'commit' });
  await p.waitForFunction(() => window.READY || window.ready || (globalThis.__cams || []).length && (window.renderAt || window.go), null, { timeout: 90000 }); await p.waitForTimeout(600);
  const N = Math.floor(+secs * +rate), S = [];
  for (let i = 0; i < N; i++) {
    const t = i / +rate + .02; let s;
    try { s = await p.evaluate(async ([ex, t]) => {
      await (new Function('t', 'return ' + ex))(t); let c = (globalThis.__cams || []).filter(c => !c.isArrayCamera && c.far > 5 && Math.abs(c.aspect - 1) > .02);
      if (!c.length) return null; c = globalThis.__main && c.includes(globalThis.__main) ? globalThis.__main : (globalThis.__main = c[0]); c.updateMatrixWorld(true); const e = c.matrixWorld.elements;
      const L = (globalThis.__lights || []).filter(l => l.intensity > .01 && l.visible).map(l => { l.updateMatrixWorld(true); const m = l.matrixWorld.elements; return [l.type.replace('Light', ''), [m[12], m[13], m[14]], '#' + l.color.getHexString(), +l.intensity.toFixed(2)]; }).slice(0, 8);
      return { p: [e[12], e[13], e[14]], f: [-e[8], -e[9], -e[10]], u: [e[4], e[5], e[6]], r: [e[0], e[1], e[2]], fov: c.fov, a: c.aspect, L }; }, [expr, t]); } catch (e) { console.error('t', t, e.message.slice(0, 160)); }
    if (s) S.push({ t, ...s });
  }
  await b.close(); srv.close();
  if (!S.length) { console.error('no perspective camera found: this page is not a three.js film, use decode_video.py on its render'); process.exit(2); }
  const d = (a, b) => Math.hypot(...a.map((x, i) => x - b[i])), ang = (a, b) => Math.acos(Math.max(-1, Math.min(1, a.reduce((s, x, i) => s + x * b[i], 0)))); const cuts = [0];
  const st = S.map((s, i) => i ? d(s.p, S[i - 1].p) + 3 * ang(s.f, S[i - 1].f) + Math.abs(s.fov - S[i - 1].fov) * .05 : 0);
  for (let i = 1; i < S.length; i++) { const nb = [st[i - 2], st[i - 1], st[i + 1], st[i + 2]].filter(x => x !== undefined), m = nb.sort((a, b) => a - b)[Math.floor(nb.length / 2)] || 0; if (st[i] > .55 && st[i] > 4 * m + .3) cuts.push(i); }
  const shots = cuts.map((a, k) => { const e = (cuts[k + 1] ?? S.length) - 1, A = S[a], Z = S[e], v = Z.p.map((x, i) => x - A.p[i]), dot = (x, y) => x.reduce((s, q, i) => s + q * y[i], 0), fw = dot(v, A.f), rt = dot(v, A.r), up = v[1], w = [];
    const yaw = s => Math.atan2(s.f[0], -s.f[2]), pit = s => Math.asin(s.f[1]); let dy = deg(yaw(Z) - yaw(A)); if (dy > 180) dy -= 360; if (dy < -180) dy += 360; const dp = deg(pit(Z) - pit(A)), sc = Math.max(.15, Math.hypot(...A.p) * .03);
    if (fw > sc) w.push('dolly in ' + fw.toFixed(1)); if (fw < -sc) w.push('dolly out ' + (-fw).toFixed(1)); if (Math.abs(rt) > sc) w.push((rt > 0 ? 'truck right ' : 'truck left ') + Math.abs(rt).toFixed(1)); if (Math.abs(up) > sc) w.push((up > 0 ? 'crane up ' : 'crane down ') + Math.abs(up).toFixed(1)); if (Math.abs(dy) > 4) w.push('pan ' + (dy > 0 ? 'right ' : 'left ') + Math.abs(dy) + ' deg'); if (Math.abs(dp) > 3) w.push('tilt ' + (dp > 0 ? 'up ' : 'down ') + Math.abs(dp) + ' deg'); if (Math.abs(Z.fov - A.fov) > 2) w.push(`lens ${A.fov.toFixed(0)} to ${Z.fov.toFixed(0)} deg`);
    const path = Z.t - A.t > 5 ? Array.from({ length: Math.min(13, Math.round((Z.t - A.t) / 2) + 1) }, (_, i, n = Math.min(13, Math.round((Z.t - A.t) / 2) + 1)) => { const s = S[Math.round(a + (e - a) * i / (n - 1))]; return [+s.t.toFixed(1), ...r3(s.p), deg(yaw(s)), deg(pit(s)), +s.fov.toFixed(0)]; }) : undefined;
    return { start: +A.t.toFixed(2), end: +((S[e + 1] || Z).t).toFixed(2), from: { position: r3(A.p), look: r3(A.f), pitch: deg(pit(A)), yaw: deg(yaw(A)), fov: +A.fov.toFixed(1) }, to: { position: r3(Z.p), look: r3(Z.f), pitch: deg(pit(Z)), yaw: deg(yaw(Z)), fov: +Z.fov.toFixed(1) }, move: w.join(', ') || 'locked off', path, lights: A.L.map(l => ({ type: l[0], at: r3(l[1]), color: l[2], power: l[3] })) }; });
  fs.writeFileSync(out, JSON.stringify({ units: 'scene units, y up, -z away from a camera at yaw 0; path rows are [time, x, y, z, yaw, pitch, fov]', aspect: S[0] && +S[0].a.toFixed(4), samples: S.length, shots }, null, 1)); console.log(path.basename(out), 'samples', S.length, 'shots', shots.length);
});
