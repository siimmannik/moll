// Pakib models/opt/*.glb base64-na src/index.html sisse → ../moll.html (üks fail, töötab kõikjal).
// Käivita: cd build && node build.mjs
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const here = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.join(here, '..');
const src0 = fs.readFileSync(path.join(ROOT, 'src', 'index.html'), 'utf8');
// areenistiilid eraldi failist (src/themes.js) põhiskripti sisse
const themesJs = fs.readFileSync(path.join(ROOT, 'src', 'themes.js'), 'utf8');
if (!src0.includes('/*__THEMES__*/')) throw new Error('src/index.html: placeholder /*__THEMES__*/ puudub');
const cityFiles = fs.readdirSync(path.join(ROOT, 'src')).filter(f => /^city_.*\.json$/.test(f)).sort();
const CITY = {}; for (const f of cityFiles) { const d = JSON.parse(fs.readFileSync(path.join(ROOT, 'src', f), 'utf8')); CITY[d.key] = d; }
const src = src0.replace('/*__THEMES__*/', 'const CITY=' + JSON.stringify(CITY) + ';\n' + themesJs);
const optDir = path.join(ROOT, 'models', 'opt');
const data = {};
let total = 0;
for (const f of fs.readdirSync(optDir).filter(f => f.endsWith('.glb')).sort()) {
  const buf = fs.readFileSync(path.join(optDir, f)); total += buf.length;
  data[f.replace('.glb', '')] = buf.toString('base64');
  console.log(`  + ${f} (${(buf.length/1e3).toFixed(0)} kB)`);
}
const inject = 'window.MODEL_DATA=' + JSON.stringify(data) + ';';
// hääleklipid (voices/*.mp3), kui olemas
const vDir = path.join(ROOT, 'vocals'); // vokaalid (naer, vingumine…); vana voices/ (tekstiklipid) enam ei kasutata
const vdata = {}; let vbytes = 0;
if (fs.existsSync(vDir)) for (const f of fs.readdirSync(vDir).filter(f => f.endsWith('.mp3'))) { const b = fs.readFileSync(path.join(vDir, f)); if (b.length < 600) continue; vbytes += b.length; vdata[f.replace('.mp3', '')] = b.toString('base64'); }
const vinject = Object.keys(vdata).length ? 'window.VOICE_DATA=' + JSON.stringify(vdata) + ';' : '';
console.log(`  vokaale: ${Object.keys(vdata).length} (${(vbytes/1e6).toFixed(2)} MB)`);
if (!src.includes('/*__MODELS__*/')) throw new Error('src/index.html: placeholder /*__MODELS__*/ puudub');
// teegid faili sisse (three + laadijad + järeltöötlus), et võrku poleks vaja
const vendorDir = path.join(here, 'vendor');
const vendorOrder = ['three.min.js','GLTFLoader.js','SkeletonUtils.js','BufferGeometryUtils.js','CopyShader.js','LuminosityHighPassShader.js','EffectComposer.js','RenderPass.js','ShaderPass.js','UnrealBloomPass.js','SimplexNoise.js','SSAOShader.js','SSAOPass.js','peerjs.min.js'];
const vendor = vendorOrder.map(f => { const fp = path.join(vendorDir, f); if (!fs.existsSync(fp)) throw new Error('puudub build/vendor/' + f); return '<script>/* ' + f + ' */\n' + fs.readFileSync(fp, 'utf8').replace(/<\/script/gi, '<\\/script') + '\n</script>'; }).join('\n');
const out = src.replace('/*__MODELS__*/', inject).replace('/*__VOICES__*/', vinject).replace('<!--__VENDOR__-->', vendor).replace('<!--__FILES__-->', '');
const outPath = path.join(ROOT, 'moll.html');
fs.writeFileSync(outPath, out);
console.log(`moll.html: ${(out.length/1e6).toFixed(2)} MB (mudelid ${(total/1e6).toFixed(2)} MB)`);
// dist/: sama mäng eraldi failidena – index.html + models/*.js + vocals/*.js (+ vocals/*.mp3) – artefakti/veebiserveri jaoks.
// Iga models/x.js on väike skript, mis täidab window.MODEL_DATA["x"] (base64 GLB); index.html-is on neile staatilised <script async> tagid.
// Nii ei sõltu laadimine XHR/fetch'ist ega CORS-ist (artefakti liivakastis need ei tööta), ainult skriptide laadimisest, mis töötab kõikjal.
const dist = path.join(ROOT, 'dist'); fs.mkdirSync(path.join(dist, 'models'), { recursive: true }); fs.mkdirSync(path.join(dist, 'vocals'), { recursive: true });
for (const f of fs.readdirSync(path.join(dist, 'models'))) if (!f.endsWith('.js') || !data[f.replace('.js', '')]) fs.unlinkSync(path.join(dist, 'models', f));
for (const f of fs.readdirSync(path.join(dist, 'vocals'))) if (!vdata[f.replace(/\.(mp3|js)$/, '')]) fs.unlinkSync(path.join(dist, 'vocals', f));
const dataScript = (store, k, b64) => `window.${store}=window.${store}||{};window.${store}[${JSON.stringify(k)}]=${JSON.stringify(b64)};\n`;
for (const k of Object.keys(data)) fs.writeFileSync(path.join(dist, 'models', k + '.js'), dataScript('MODEL_DATA', k, data[k]));
for (const k of Object.keys(vdata)) { fs.writeFileSync(path.join(dist, 'vocals', k + '.js'), dataScript('VOICE_DATA', k, vdata[k])); fs.copyFileSync(path.join(vDir, k + '.mp3'), path.join(dist, 'vocals', k + '.mp3')); }
const listInject = 'window.MODEL_LIST=' + JSON.stringify(Object.keys(data)) + ';window.MODEL_BASE="models/";window.MODEL_EXT=".js";';
const vlistInject = Object.keys(vdata).length ? 'window.VOICE_LIST=' + JSON.stringify(Object.keys(vdata)) + ';window.VOICE_BASE="vocals/";window.VOICE_EXT=".js";' : '';
const fileTags = Object.keys(data).map(k => `<script async src="models/${k}.js" data-model="${k}"></script>`).concat(Object.keys(vdata).map(k => `<script async src="vocals/${k}.js" data-voice="${k}"></script>`)).join('\n');
if (!src.includes('<!--__FILES__-->')) throw new Error('src/index.html: placeholder <!--__FILES__--> puudub');
const outDist = src.replace('/*__MODELS__*/', listInject).replace('/*__VOICES__*/', vlistInject).replace('<!--__VENDOR__-->', vendor).replace('<!--__FILES__-->', fileTags);
{ const st = path.join(here, 'static'); if (fs.existsSync(st)) fs.cpSync(st, dist, { recursive: true }); }
const distHtml = (/^<!DOCTYPE/i.test(outDist) ? '' : '<!DOCTYPE html>\n') + outDist;
fs.writeFileSync(path.join(dist, 'index.html'), distHtml);
// en/index.html: sama leht inglise keeles (RUMBLE). Failid (mudelid, hääled) tulevad ülemisest kaustast, manifest ja ikoonid kaustast en/.
{ const sub = (h, a, b) => { if (h.split(a).length !== 2) throw new Error('en/index.html: ei leia kohta ' + a); return h.replace(a, b); };
  let en = sub(distHtml, '<meta charset="utf-8">', '<meta charset="utf-8">\n<base href="../">\n<script>window.MOLL_LANG="en";</script>');
  en = sub(en, '<meta name="apple-mobile-web-app-title" content="MÖLL">', '<meta name="apple-mobile-web-app-title" content="RUMBLE">');
  en = sub(en, 'href="manifest.webmanifest"', 'href="en/manifest.webmanifest"'); en = sub(en, 'href="apple-touch-icon.png"', 'href="en/apple-touch-icon.png"');
  en = sub(en, '<title>MÖLL</title>', '<title>RUMBLE</title>');
  fs.mkdirSync(path.join(dist, 'en'), { recursive: true }); fs.writeFileSync(path.join(dist, 'en', 'index.html'), en); }
console.log(`dist/index.html: ${(outDist.length/1e6).toFixed(2)} MB + ${Object.keys(data).length} mudelit (models/*.js) + ${Object.keys(vdata).length} vokaali (vocals/*.js + .mp3) eraldi failidena`);
