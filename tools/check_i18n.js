// node tools/check_i18n.js [--write-allow]
// Tõlkekontroll: 1) iga koodis kasutatud võti on olemas tabelis src/i18n/et.json, 2) kõigis keeltes on samad võtmed ja samad {kohatäited},
// 3) ehitatud koodis (src/index.html) pole nähtavat teksti väljaspool tabelit. Teadaolevad erandid (nimed, mida mängija ei näe) on failis tools/i18n_allow.json.
const fs=require('fs'),path=require('path'),acorn=require('./vendor/acorn.js');
const root=path.join(__dirname,'..'), dir=path.join(root,'src','i18n'); const errs=[], warns=[];
const tables={}; for(const f of fs.readdirSync(dir).filter(f=>f.endsWith('.json')))tables[f.slice(0,-5)]=JSON.parse(fs.readFileSync(path.join(dir,f),'utf8'));
const et=tables.et; if(!et){ console.error('puudub src/i18n/et.json'); process.exit(1); }
const html=fs.readFileSync(path.join(root,'src','index.html'),'utf8').replace('/*__THEMES__*/',()=>fs.readFileSync(path.join(root,'src','themes.js'),'utf8')); // build.mjs paneb themes.js samasse kohta
const scripts=[]; { const re=/<script(?![^>]*src=)[^>]*>([\s\S]*?)<\/script>/g; let m; while((m=re.exec(html)))if(!/var I18N=/.test(m[1]))scripts.push(m[1]); }
const markup=html.replace(/<(script|style)\b[\s\S]*?<\/\1>/g,'');
const used=new Map(); const use=(k,kind)=>{ if(!used.has(k))used.set(k,new Set()); used.get(k).add(kind); };
for(const m of markup.matchAll(/\{\{([\w.]+)\}\}/g))use(m[1],'s');
const ph=s=>[...String(s).matchAll(/\{(\w+)\}/g)].map(m=>m[1]).sort().join(',');
const est=/[õäöüÕÄÖÜšžŠŽ]/;
function looksText(x){ x=x.replace(/\{\{[\w.]+\}\}/g,' ').replace(/<[^>]*>/g,' ').replace(/&\w+;/g,' ').trim(); if(x.length<2||!/[A-Za-zõäöüÕÄÖÜ]{2}/.test(x))return false;
  if(est.test(x))return true; if(/^[A-ZÕÄÖÜ][A-ZÕÄÖÜ0-9 !?.,:+\-…']{2,}$/.test(x)&&/[A-Z]{3}/.test(x))return true;
  if(/[a-zA-Z]{3,} [a-zA-Z]{2,}/.test(x)&&!/[{};=<>]|\bpx\b|rgba?\(|^\s*(uniform|varying|#include|precision)/.test(x))return true;
  if(/^[A-ZÕÄÖÜ][a-zõäöü]{2,}[!?.…]*$/.test(x))return true; return false; }
const found=new Map();
function walk(n,skip){ if(Array.isArray(n)){ for(const c of n)walk(c,skip); return; } if(!n||typeof n.type!=='string')return;
  if(n.type==='CallExpression'){ const c=n.callee;
    if(c.type==='Identifier'&&(c.name==='TX'||c.name==='TXL')){ const a=n.arguments[0]; if(!a||a.type!=='Literal'||typeof a.value!=='string'){ errs.push(c.name+'(): võti peab olema tekstina kirjas'); }
      else { use(a.value,c.name==='TXL'?'l':'s'); if(n.arguments[1]&&n.arguments[1].type==='ObjectExpression'&&typeof et[a.value]==='string'){ const want=new Set(ph(et[a.value]).split(',')); for(const p of n.arguments[1].properties){ const nm=p.key.name||p.key.value; if(!want.has(nm))errs.push('võti '+a.value+': koodis on muutuja {'+nm+'}, mida tekstis pole'); } } }
      walk(n.arguments.slice(1),skip); return; }
    if(c.type==='Identifier'&&c.name==='TXD'){ const a=n.arguments[0]; if(!a||a.type!=='Literal'||typeof a.value!=='string')errs.push('TXD(): eesliide peab olema tekstina kirjas'); else for(const k of Object.keys(et))if(k.startsWith(a.value))use(k,'s'); walk(n.arguments.slice(1),skip); return; }
    if(c.type==='MemberExpression'&&c.object.type==='Identifier'&&c.object.name==='console'){ walk(n.arguments,true); return; } }
  if(n.type==='NewExpression'&&n.callee.type==='Identifier'&&/Error$/.test(n.callee.name)){ walk(n.arguments,true); return; }
  if(n.type==='Property'&&!n.computed&&n.key.type==='Literal'){ walk(n.value,skip); return; }
  if(n.type==='Literal'&&typeof n.value==='string'){ for(const m of n.value.matchAll(/\{\{([\w.]+)\}\}/g))use(m[1],'s'); if(!skip&&looksText(n.value))found.set(n.value,(found.get(n.value)||0)+1); return; }
  if(n.type==='TemplateElement'){ const v=n.value.cooked||''; for(const m of v.matchAll(/\{\{([\w.]+)\}\}/g))use(m[1],'s'); if(!skip&&looksText(v))found.set(v,(found.get(v)||0)+1); return; }
  for(const k of Object.keys(n)){ const v=n[k]; if(v&&typeof v==='object')walk(v,skip); } }
for(const s of scripts)walk(acorn.parse(s,{ecmaVersion:'latest'}),false);
for(const [k,kinds] of used){ if(!(k in et)){ errs.push('võti puudub tabelist et.json: '+k); continue; } const isList=Array.isArray(et[k]); if(kinds.has('l')&&!isList)errs.push('võti '+k+': TXL tahab loendit, tabelis on tekst'); if(kinds.has('s')&&isList)errs.push('võti '+k+': TX tahab teksti, tabelis on loend'); }
for(const k of Object.keys(et))if(!used.has(k))errs.push('võtit ei kasutata (kustuta tabelist): '+k);
for(const [lang,t] of Object.entries(tables)){ if(lang==='et')continue;
  for(const k of Object.keys(et)){ if(!(k in t)){ errs.push(lang+'.json: puudub võti '+k); continue; } const a=et[k],b=t[k];
    if(Array.isArray(a)!==Array.isArray(b))errs.push(lang+'.json: '+k+' peab olema '+(Array.isArray(a)?'loend':'tekst'));
    else if(Array.isArray(b)){ if(!b.length||b.some(x=>typeof x!=='string'||!x.trim()))errs.push(lang+'.json: '+k+' loend on tühi või sisaldab tühja rida'); }
    else { if(typeof b!=='string'||(!b.trim()&&a.trim()))errs.push(lang+'.json: '+k+' on tühi'); else if(ph(a)!==ph(b))errs.push(lang+'.json: '+k+' kohatäited ei klapi ({'+ph(a)+'} vs {'+ph(b)+'})'); } }
  for(const k of Object.keys(t))if(!(k in et))errs.push(lang+'.json: üleliigne võti '+k); }
const allowPath=path.join(__dirname,'i18n_allow.json');
if(process.argv.includes('--write-allow')){ fs.writeFileSync(allowPath,JSON.stringify([...found.keys()].sort(),null,1)+'\n'); console.log('i18n_allow.json: '+found.size+' erandit'); }
const allow=new Set(fs.existsSync(allowPath)?JSON.parse(fs.readFileSync(allowPath,'utf8')):[]);
for(const [v] of found)if(!allow.has(v))errs.push('tekst koodis väljaspool tabelit: '+JSON.stringify(v.length>90?v.slice(0,90)+'…':v)+'  → pane see faili src/i18n/et.json ja kasuta TX(\'võti\') (või lisa erandina tools/i18n_allow.json)');
if(errs.length){ console.error('TÕLKEKONTROLL: '+errs.length+' viga\n - '+errs.join('\n - ')); process.exit(1); }
console.log('tõlkekontroll OK: '+Object.keys(et).length+' võtit, keeled: '+Object.keys(tables).join(', '));
