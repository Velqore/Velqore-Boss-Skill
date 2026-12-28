// Loads a project's film.js and exposes window.go(t). film.js exports build(kit) -> (t) => overlay(ctx) | undefined
const q = new URLSearchParams(location.search), grab = async (f, d) => { try { const r = await fetch('/film/' + f); return r.ok ? await r.json() : d; } catch { return d; } };
window.TL = await grab('timeline.json', { dur: +(q.get('dur') || 10), L: [] }); const M = await grab('mouth.json', []);
window.MOUTH = who => { const a = Array.isArray(M) ? M : M[who] || [], k = (window.GT || 0) * 30, i = Math.floor(k), f = k - i; return (a[i] ?? 0) * (1 - f) + (a[i + 1] ?? 0) * f; };
const line = id => window.TL.L.find(l => l.id === id); window.lineAt = id => line(id).s; window.lineEnd = id => line(id).s + line(id).dur;
window.wordAt = (id, w, n = 0) => { const l = line(id), m = l.words.filter(q => q.w.replace(/[.,?!]+$/, '').toLowerCase() === w.toLowerCase()); if (!m.length) throw new Error(`no word "${w}" in ${id}`); return l.s + m[Math.min(n, m.length - 1)].s; };
// film.json {"flat": true} = drawn 2D film (ink.js), no 3D
const FLAT = q.get('flat') === '1', K = await import(FLAT ? '/engine/ink.js' : '/engine/kit.js'); if (FLAT) await Promise.all(['700 40px BL', '40px AN', '700 40px BC'].map(f => document.fonts.load(f))); const film = await (await import('/film/film.js')).build(K);
window.go = t => { window.GT = t; if (FLAT) { K.frame(t, film); return; } K.LK.t = t; K.draw(t, film(t), window.TL); }; window.info = () => ({ dur: window.TL.dur, w: K.W, h: K.H }); window.ready = 1;
