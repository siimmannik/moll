// Genereerib VOKAALID ElevenLabs v3 audio-tagidega: skeletid (naer, vingumine, oigamine, karje, ohe, mõmin, lahinguhüüd)
// ja kangelased Kalju/Vilkur/Säde (lööginõksatus, superkarje, valuoie, surmakarje, võidunaer)
// → vocals/<iseloom>_<tüüp>_<nr>.mp3   (6 skeletti × 7 tüüpi + 3 kangelast × 5 tüüpi, 2–3 varianti = 117 klippi, ~1 MB)
// Kasutus (Terminalis MOLL/build kaustas):
//   ELEVENLABS_API_KEY=sk_... node voices.mjs
// Juba olemasolevaid klippe uuesti ei tehta. Pärast: node build.mjs. Ilma klippideta kasutab mäng sünteesitud vokaale.
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.join(here, '..');
const OUT = path.join(ROOT, 'vocals'); fs.mkdirSync(OUT, { recursive: true });
const KEY = process.env.ELEVENLABS_API_KEY;
if (!KEY) { console.error('Puudub ELEVENLABS_API_KEY. Käivita: ELEVENLABS_API_KEY=sk_... node voices.mjs'); process.exit(1); }

// hääled iseloomu järgi (ElevenLabsi valmishääled; kui nime ei leita, võetakse esimene)
const VOICES = {
  uhke:      ['Arnold', 'Brian', 'Daniel'],
  arg:       ['Elli', 'Bella', 'Lily', 'Sarah'],
  kohmakas:  ['Clyde', 'Fin', 'Callum'],
  filosoof:  ['Antoni', 'George', 'Charlie'],
  sportlane: ['Josh', 'Liam', 'Chris'],
  boss:      ['Adam', 'Bill', 'Arnold'],
  // kangelased
  h_kalju:   ['Arnold', 'Bill', 'Brian'],      // barbar – madal, jõhker
  h_vilkur:  ['Josh', 'Chris', 'Liam'],        // vargapoiss – kerge, kiire
  h_sade:    ['Bella', 'Lily', 'Sarah', 'Elli'], // maag – naisehääl
  // lapse joonistatud kangelased
  h_kild:    ['Elli', 'Lily', 'Bella'],         // kildumaag – kõrge, kiire
  h_vikat:   ['Adam', 'Bill', 'Arnold'],        // vikatimees – sügav
  h_kapi:    ['George', 'Charlie', 'Antoni'],   // kapibaara – rahulik
};
const HERO = new Set(['h_kalju', 'h_vilkur', 'h_sade', 'h_kild', 'h_vikat', 'h_kapi']);
// vokaalid v3 audio-tagidega (tekst on meelega mittekeeleline, et ei tuleks "sõnu")
const VOCALS = {
  laugh:   ['[laughs] Ha ha ha ha!', '[laughs] Hah hah hah, hii hii!'],
  whimper: ['[whimpers] Ii-ii-iii… mm-mm…', '[nervously] Ehh… ee… iii…'],
  groan:   ['[groans] Ugh… ooh…', '[pained] Aah… mmh…'],
  scream:  ['[screams] Aaaaah!', '[screams] Eeeeeek!'],
  sigh:    ['[sighs] Ohhh…', '[exhales] Hhhh… ah.'],
  hmm:     ['[thoughtful] Hmmm… hm.', '[curious] Mm-hm? Hmm.'],
  shout:   ['[shouts] Grrrah!', '[angry] Hyaah!'],            // lahinguhüüd rünnakul
};
// kangelaste võitlushääled (lühikesed, jõulised)
const HERO_VOCALS = {
  shout:  ['[grunts] Hah!', '[shouts] Hyaa!', '[grunts] Rah!'],
  sup:    ['[battle cry] RAAAAAH!', '[shouts] HYAAAAA!'],
  groan:  ['[pained] Ugh!', '[grunts] Aah… mmh!'],
  scream: ['[screams] Aaaaargh!', '[pained] Nnnngh… aah!'],
  laugh:  ['[laughs] Ha ha! Yeah!', '[excited] Ha ha ha!'],
};
const BOSS_OVERRIDE = { laugh: ['[evil laugh] Mua ha ha ha ha!', '[laughs] Ho ho ho ho!'] };
const MODEL = 'eleven_v3';

async function api(pathname, opts = {}) {
  const r = await fetch('https://api.elevenlabs.io' + pathname, { ...opts, headers: { 'xi-api-key': KEY, 'Content-Type': 'application/json', ...(opts.headers || {}) } });
  if (!r.ok) throw new Error(pathname + ' → ' + r.status + ' ' + (await r.text()).slice(0, 200));
  return r;
}

const jobs = []; let total = 0;
for (const persona of Object.keys(VOICES)) for (const [kind, texts] of Object.entries(HERO.has(persona) ? HERO_VOCALS : VOCALS)) {
  const list = (persona === 'boss' && BOSS_OVERRIDE[kind]) || texts;
  list.forEach((text, i) => { total++; const name = `${persona}_${kind}_${i}`; if (!fs.existsSync(path.join(OUT, name + '.mp3'))) jobs.push({ name, persona, text }); });
}
console.log(`Vokaale kokku ${total}, teha ${jobs.length}`);
if (!jobs.length) process.exit(0);

const all = (await (await api('/v1/voices')).json()).voices;
const voiceId = {};
for (const [persona, want] of Object.entries(VOICES)) {
  const found = want.map(n => all.find(x => x.name.toLowerCase() === n.toLowerCase())).find(Boolean) || all[0];
  voiceId[persona] = found.voice_id; console.log(`  ${persona.padEnd(10)} → ${found.name}`);
}

let done = 0, bytes = 0;
async function gen({ name, persona, text }) {
  const settings = { stability: 0, similarity_boost: .8 }; // v3: 0 = Creative (kõige ilmekam)
  const r = await api(`/v1/text-to-speech/${voiceId[persona]}?output_format=mp3_22050_32`, { method: 'POST', body: JSON.stringify({ text, model_id: MODEL, voice_settings: settings }) });
  const buf = Buffer.from(await r.arrayBuffer()); if (buf.length < 600) throw new Error('tühi klipp');
  fs.writeFileSync(path.join(OUT, name + '.mp3'), buf); bytes += buf.length; done++;
  if (done % 10 === 0 || done === jobs.length) console.log(`  ${done}/${jobs.length}  (${(bytes / 1e6).toFixed(2)} MB)`);
}
const queue = [...jobs]; const workers = Array.from({ length: 4 }, async () => { while (queue.length) { const j = queue.shift(); try { await gen(j); } catch (e) { console.error('  viga:', j.name, '—', e.message); } } });
await Promise.all(workers);
console.log('Valmis. Nüüd: node build.mjs');
