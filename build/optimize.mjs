// Optimeerib toormudelid: jätab alles ainult vajalikud animatsioonid, kvantiseerib,
// eemaldab kasutamata andmed. Väljund: models/opt/<nimi>.glb
// Käivita: cd build && npm install && node optimize.mjs
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { prune, dedup, resample, quantize, weld } from '@gltf-transform/functions';
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const MODELS = path.join(here, '..', 'models');
const cfg = JSON.parse(fs.readFileSync(path.join(here, 'models.json'), 'utf8'));
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS);
fs.mkdirSync(path.join(MODELS, 'opt'), { recursive: true });

for (const [key, c] of Object.entries(cfg.characters)) {
  const src = path.join(MODELS, c.src);
  const doc = await io.read(src);
  const keep = new Set(c.anims);
  const all = doc.getRoot().listAnimations();
  const missing = c.anims.filter(a => !all.some(x => x.getName() === a));
  if (missing.length) console.warn(`  ! ${key}: puuduvad animatsioonid: ${missing.join(', ')}`);
  for (const a of all) if (!keep.has(a.getName())) { for (const ch of a.listChannels()) ch.dispose(); for (const sm of a.listSamplers()) sm.dispose(); a.dispose(); }
  // orvuks jäänud samplerid/accessorid
  for (const acc of doc.getRoot().listAccessors()) if (acc.listParents().every(p => p.propertyType === 'Root')) acc.dispose();
  await doc.transform(dedup(), resample(), prune(), weld(), quantize({ quantizePosition: 14, quantizeNormal: 10, quantizeTexcoord: 12 }), prune());
  const out = path.join(MODELS, 'opt', key + '.glb');
  await io.write(out, doc);
  console.log(`${key}: ${(fs.statSync(src).size/1e6).toFixed(2)} MB → ${(fs.statSync(out).size/1e3).toFixed(0)} kB  (${doc.getRoot().listAnimations().length} anim)`);
}
// esemed: ei kvantiseeri (geomeetria ühendatakse mängus ühte meshi, vajab float-koordinaate)
for (const [key, srcRel] of Object.entries(cfg.props || {})) {
  const doc = await io.read(path.join(MODELS, srcRel));
  await doc.transform(dedup(), prune(), weld(), prune());
  const out = path.join(MODELS, 'opt', key + '.glb');
  await io.write(out, doc);
}
console.log(`esemed: ${Object.keys(cfg.props||{}).length} tk`);
for (const [key, srcRel] of Object.entries(cfg.weapons || {})) {
  const doc = await io.read(path.join(MODELS, srcRel));
  await doc.transform(dedup(), prune(), weld(), quantize({ quantizePosition: 14 }), prune());
  const out = path.join(MODELS, 'opt', key + '.glb');
  await io.write(out, doc);
  console.log(`${key}: → ${(fs.statSync(out).size/1e3).toFixed(0)} kB`);
}
