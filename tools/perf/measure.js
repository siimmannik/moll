// node tools/perf/measure.js [filter] [--json out.json]
// Mõõdab ehitatud mängu (repo juurkausta index.html, ?perf) kindlates stsenaariumides ja trükib tabeli.
// Pilves on graafika tarkvaraline (SwiftShader): FPS-i siit ei saa. Usaldusväärsed on loendused (joonistuskäsud, kolmnurgad, tuled, mälu)
// ja omavahel võrreldavad JS-ajad (mängu loogika ms tiksu kohta; joonistamise ettevalmistus ms kaadri kohta).
const path = require('path'), fs = require('fs'), http = require('http');
const PW = process.env.PLAYWRIGHT || '/opt/node-tools/node_modules/playwright'; const { chromium } = require(PW);
const ROOT = path.join(__dirname, '..', '..');
const MIME = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.png': 'image/png', '.mp3': 'audio/mpeg', '.webmanifest': 'application/json' };
const serve = () => new Promise(res => { const s = http.createServer((q, r) => { let p = decodeURIComponent(q.url.split('?')[0]); if (p === '/') p = '/index.html'; const f = path.join(ROOT, p);
  if (!f.startsWith(ROOT) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': MIME[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); }).listen(0, () => res({ s, url: 'http://127.0.0.1:' + s.address().port + '/' })); });

// Lehe sees: käivita mäng, mängi `sim` sekundit (ainult loogika), täienda vastased arvuni `foes`, siis joonista `frames` kaadrit ja loe.
function inPage(o) {
  const M = MOLL, P = M.PERF; let sd = 12345; Math.random = () => { sd |= 0; sd = sd + 0x6D2B79F5 | 0; let t = Math.imul(sd ^ sd >>> 15, 1 | sd); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; // sama juhuslikkus igal korral
  M.SET.gameMode = o.mode || 'horde'; M.SET.weather = o.wx || 'none'; M.SET.heroStyle = o.style || 'paper'; M.SET.comics = false; M.SET.cards = false; if (o.rides === false) M.SET.rides = false;
  if (o.map) { localStorage.moll_active = o.map; try { M.setActiveMap(o.map); } catch (e) { } }
  M.state.picks = [o.hero || 'kalju', o.hero2 || 'vilkur']; M.state.nPlayers = o.np || 1; document.querySelector('#start').click(); M.manual = true;
  const god = () => { for (const q of M.state.players) if (q.alive) { q.hp = q.maxHp; q.invuln = 0; } };
  if (o.fpv) { dispatchEvent(new KeyboardEvent('keydown', { code: 'KeyF', key: 'KeyF', bubbles: true })); dispatchEvent(new KeyboardEvent('keyup', { code: 'KeyF', key: 'KeyF', bubbles: true })); }
  TT.run(1, { each: god }); P.snap();
  const t0 = performance.now(); TT.run(o.sim || 10, { fight: true, each: god }); const simMs = performance.now() - t0; const fight = P.snap();
  const p = M.state.players[0]; const live = () => M.ents.filter(e => e.team === 'e' && e.alive && !e.peaceful);
  if (o.boss) M.V61.mk('kuningas', p.pos.x + 3, p.pos.z + 4);
  const types = Object.keys(M.BOTS).filter(k => !M.BOTS[k].boss && k !== 'kuningas'); let i = 0;
  while (live().length < (o.foes || 12) && i < 40) { const a = i * 2.4, r = 4 + (i % 3) * 2; try { M.V61.mk(types[i % types.length], p.pos.x + Math.sin(a) * r, p.pos.z + Math.cos(a) * r); } catch (e) { } i++; }
  if (o.ride && M.V54.spawnRide) try { M.V54.spawnRide(); } catch (e) { }
  TT.run(2.5, { each: god }); for (const k of ['KeyW', 'KeyA', 'KeyS', 'KeyD']) M.keys[k] = false; P.snap();
  const measure = () => { M.render(); M.render(); P.snap(); const n = o.frames || 48; for (let f = 0; f < n; f++) { god(); for (const q of M.state.players) q.yaw = f / n * Math.PI * 2; M.tick(1 / 60); M.render(); } return P.snap(); }; // kaamera teeb täisringi, tulemus on ringi keskmine
  const base = measure(); const out = { fight: { tick: fight.tick, sec: fight.sec, simMs: Math.round(simMs) }, base, wave: M.state.wave, types: types.length };
  if (o.ablate) { const A = {}; for (const k of ['ssao', 'bloom', 'shadows']) { P.TOG[k](); const s = measure(); A[k] = { calls: s.calls, tris: s.tris, shCalls: s.shCalls, render: s.render }; P.TOG[k](); } measure(); out.ablate = A; }
  return out;
}
const DESK = { viewport: { width: 1280, height: 720 } }, PHONE = { viewport: { width: 844, height: 390 }, deviceScaleFactor: 3, hasTouch: true, isMobile: true };
const MAPS = ['Krüpt', 'Avatud õu', 'Labürint', 'Linn', 'Farm', 'Kosmos', 'Piraadisaar', 'Võlurikool', 'Raekoja plats'];
const SC = [];
for (const m of MAPS) SC.push({ name: 'areen ' + m, o: { map: m, ablate: true } });
SC.push({ name: 'boss Krüpt', o: { map: 'Krüpt', boss: true } }, { name: 'boss Raekoja plats', o: { map: 'Raekoja plats', boss: true } });
SC.push({ name: '3D kangelane Linn', o: { map: 'Linn', style: '3d' } });
SC.push({ name: 'kahekesi Linn', o: { map: 'Linn', np: 2, hero2: 'kapi', ablate: true } }, { name: 'kahekesi Farm', o: { map: 'Farm', np: 2, hero2: 'kapi' } });
for (const wx of ['rain', 'storm', 'snow']) SC.push({ name: 'ilm ' + wx + ' Farm', o: { map: 'Farm', wx } });
SC.push({ name: 'silmadest Võlurikool', o: { map: 'Võlurikool', fpv: true } }, { name: 'duell Krüpt', o: { map: 'Krüpt', mode: 'duel', foes: 1 } }, { name: 'mägi Farm', o: { map: 'Farm', mode: 'hill' } });
SC.push({ name: 'lite Linn', q: '&lite', o: { map: 'Linn' } }, { name: 'mobiil Linn', ctx: PHONE, o: { map: 'Linn' } }, { name: 'mobiil Farm', ctx: PHONE, o: { map: 'Farm' } }, { name: 'mobiil Raekoja plats', ctx: PHONE, o: { map: 'Raekoja plats' } });

(async () => {
  const filt = process.argv[2] && !process.argv[2].startsWith('--') ? process.argv[2] : ''; const ji = process.argv.indexOf('--json');
  const { s, url } = await serve(); const launch = () => chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', headless: true,
    args: ['--no-sandbox', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio', '--autoplay-policy=no-user-gesture-required', '--no-proxy-server'] });
  const rows = []; let br; // iga stsenaarium oma brauseris: teine WebGL-leht samas brauseris jääb tarkvaralise graafikaga laadimisel rippuma
  for (const sc of SC) { if (filt && !sc.name.includes(filt)) continue; let r, ctx; const errs = [];
    for (let tryN = 0; tryN < 2; tryN++) { br = await launch(); ctx = await br.newContext(sc.ctx || DESK); const page = await ctx.newPage(); page.on('pageerror', e => errs.push(e.message));
      try { await page.goto(url + '?perf' + (sc.q || ''), { waitUntil: 'load', timeout: 90000 }); await page.addScriptTag({ path: path.join(ROOT, 'helpers.js') });
        await page.waitForFunction(() => window.MOLL && Object.keys(MOLL.GLTF).length >= 190, null, { timeout: 120000 }).catch(() => { });
        r = await Promise.race([page.evaluate(inPage, sc.o), new Promise((_, no) => setTimeout(() => no(new Error('aeg täis (180 s)')), 180000))]); break; } catch (e) { r = { err: String(e).slice(0, 300) }; await br.close().catch(() => { }); } }
    r.name = sc.name; if (errs.length) r.errs = errs.slice(0, 3); rows.push(r); await br.close().catch(() => { });
    if (r.err) { console.log(sc.name.padEnd(24), 'VIGA', r.err); continue; } const b = r.base, a = r.ablate;
    console.log(sc.name.padEnd(24), 'käske', String(b.calls).padStart(5), '(vari', String(b.shCalls).padStart(4) + ')', 'kolmn', String(Math.round(b.tris / 1000)).padStart(5) + 'k', '(vari', String(Math.round(b.shTris / 1000)).padStart(4) + 'k)',
      'tuled', b.lights + '/' + b.shLights, 'vast', b.foes, 'geo', b.geo, 'tex', b.tex, 'prog', b.progs, 'lõuend', b.w + 'x' + b.h, '| JS', r.fight.tick.toFixed(2), 'ms joonisCPU', b.render.toFixed(1), 'ms',
      a ? '| ilma: ssao ' + a.ssao.calls + ' bloom ' + a.bloom.calls + ' varjud ' + a.shadows.calls : '', r.errs ? 'ERR ' + r.errs[0] : ''); }
  if (ji > 0) fs.writeFileSync(process.argv[ji + 1], JSON.stringify(rows, null, 1));
  s.close();
})();
