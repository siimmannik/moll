// Teeb repo models/*.js (base64 GLB) failidest models/opt/*.glb, mida build.mjs loeb. Olemasolevat .glb-d üle ei kirjuta.
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const root = path.join(path.dirname(fileURLToPath(import.meta.url)), '..');
const src = path.join(root, 'models'), opt = path.join(src, 'opt'); fs.mkdirSync(opt, { recursive: true });
let n = 0;
for (const f of fs.readdirSync(src).filter(f => f.endsWith('.js'))) {
  const out = path.join(opt, f.replace(/\.js$/, '.glb')); if (fs.existsSync(out)) continue;
  const m = fs.readFileSync(path.join(src, f), 'utf8').match(/\]=("[^"]*");/); if (!m) throw new Error('models/' + f + ': tundmatu kuju');
  fs.writeFileSync(out, Buffer.from(JSON.parse(m[1]), 'base64')); n++;
}
console.log('models/opt: lisatud ' + n + ' .glb');
