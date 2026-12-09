// node tools/langtest.js
// Kahe keele proov brauseris (vajab Playwrighti): avab eesti lehe (/) ja inglise lehe (/en/), kontrollib nime, keelt ja keelenuppu,
// mängib kummaski keeles neli režiimi läbi ja vaatab, et ekraanile ei jääks täitmata kohti ega (inglise lehel) eestikeelset teksti.
const http=require('http'),fs=require('fs'),path=require('path'); const { chromium }=require('playwright');
const root=path.join(__dirname,'..'), TYPES={'.html':'text/html; charset=utf-8','.js':'text/javascript','.png':'image/png','.mp3':'audio/mpeg','.webmanifest':'application/manifest+json'};
const srv=http.createServer((q,r)=>{ let p=decodeURIComponent(q.url.split('?')[0]); if(p.endsWith('/'))p+='index.html'; const f=path.join(root,p);
  if(!f.startsWith(root)||!fs.existsSync(f)){ r.writeHead(404); r.end(); return; } r.writeHead(200,{'content-type':TYPES[path.extname(f)]||'application/octet-stream'}); fs.createReadStream(f).pipe(r); });
const errs=[]; const bad=(m)=>{ errs.push(m); console.log('  VIGA: '+m); };
const ready=pg=>pg.waitForFunction(()=>{ const s=document.querySelector('#start'); return s&&!s.disabled&&typeof MOLL==='object'&&MOLL.state; },null,{timeout:240000}).then(()=>pg.waitForTimeout(500));
(async()=>{ await new Promise(r=>srv.listen(0,'127.0.0.1',r)); const base='http://127.0.0.1:'+srv.address().port;
  const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']});
  for(const [lang,url,name] of [['et','/','MÖLL'],['en','/en/','RUMBLE']]){ console.log(lang+' '+url);
    const ctx=await b.newContext({viewport:{width:1280,height:720}}), pg=await ctx.newPage(); pg.on('pageerror',e=>bad(lang+': '+e)); pg.on('console',m=>{ if(/i18n/.test(m.text()))bad(lang+': '+m.text()); });
    pg.on('response',r=>{ if(r.status()===404)bad(lang+': puudub fail '+r.url()); });
    await pg.goto(base+url+'?lite'); await ready(pg);
    const m=await pg.evaluate(()=>({LANG,title:document.title,h1:document.querySelector('#front h1').textContent,manifest:document.querySelector('link[rel=manifest]').href,text:document.querySelector('#menu').innerText}));
    if(m.LANG!==lang)bad('keel on '+m.LANG); if(m.title!==name||m.h1!==name)bad('nimi on '+m.title+' / '+m.h1);
    const man=await (await fetch(m.manifest)).json(); if(man.name!==name)bad('manifesti nimi on '+man.name);
    await pg.evaluate(fs.readFileSync(path.join(root,'tools','helpers.js'),'utf8')+';0'); let seen=m.text;
    for(const [mode,hero,map] of [['duel','kalju','Linn'],['story','kild',undefined],['horde','kapi','Piraadisaar'],['hill','vikat','Kosmos']]){
      const r=await pg.evaluate(async([mode,hero,map])=>{ let t=''; TT.start(hero,mode,map); for(let k=0;k<25;k++){ TT.run(1,{god:true,fight:true}); t+=' '+document.body.innerText; const sk=document.querySelector('#cmSkip'); if(sk&&sk.offsetParent&&k>2)sk.click();
          if(document.querySelector('.cc.sel')){ document.querySelector('.cc.sel').click(); await new Promise(r=>setTimeout(r,1800)); } } return {t,kills:MOLL.state.kills}; },[mode,hero,map]);
      seen+=r.t; console.log('  '+mode+': '+r.kills+' vastast maas'); }
    const raw=seen.match(/\{\{[\w.]+\}\}|\{[a-z]+\}/g); if(raw)bad('täitmata koht '+[...new Set(raw)].join(' '));
    if(lang==='en'){ const est=[...new Set(seen.replace(/SÄDE/g,'').match(/\S*[õäöüÕÄÖÜ]\S*/g)||[])]; if(est.length)bad('eestikeelne tekst inglise lehel: '+est.slice(0,12).join(' ')); }
    await pg.goto(base+url+'?lite'); await ready(pg); await pg.click('#langBtn'); await pg.waitForURL(u=>(lang==='et')===/\/en\/$/.test(u.pathname),{timeout:30000}).catch(()=>bad('keelenupp ei viinud teisele lehele'));
    await ready(pg); const after=await pg.evaluate(()=>LANG); if(after===lang)bad('keelenupp ei vahetanud keelt'); else console.log('  keelenupp: '+lang+' → '+after);
    await ctx.close(); }
  await b.close(); srv.close(); if(errs.length){ console.error('KEELEPROOV: '+errs.length+' viga'); process.exit(1); } console.log('keeleproov OK'); })();
