/* PERF – sujuvuse mõõtja. Lülitub sisse ainult aadressiga ?perf (nt https://moll.cofoundergame.com/?perf); muidu ei tee midagi.
   Näitab ekraaninurgas: kaadrisagedus (keskmine, halvim 1%, jõnksud), mängu loogika ja joonistamise aeg, joonistuskäsud, kolmnurgad, mälu.
   Nupud lülitavad efekte (bloom, SSAO, varjud, teravus), et päris seadmes näha, mis kui palju maksab. „Raport“ kopeerib mõõdetu tekstina.
   Automaattest: MOLL.PERF.snap() annab viimasest küsimisest saadik kogutud keskmised. */
const PERF=(()=>{
  const m=/[?&]perf(?:=([\w-]*))?(?:&|$)/.exec(location.search); if(!m)return {on:false};
  const now=()=>performance.now();
  /* --- ajavõtt: tiksu osad --- */
  const A={ticks:0,renders:0,tick:0,render:0,shadow:0,calls:0,tris:0,shCalls:0,shTris:0,gpu:0,gpuN:0,sec:{}};
  const W=(k,f)=>function(){ const t=now(); try{ return f.apply(this,arguments); } finally{ A.sec[k]=(A.sec[k]||0)+now()-t; } };
  updateArena=W('areen',updateArena); updatePlayer=W('mangija',updatePlayer); updateBot=W('vastased',updateBot); updateProjs=W('lasud',updateProjs); updatePickups=W('lasud',updatePickups);
  updateFx=W('efektid',updateFx); updateTexts=W('efektid',updateTexts); updatePuffs=W('efektid',updatePuffs); updateBubbles=W('efektid',updateBubbles);
  updateHud=W('hud',updateHud); updateBars=W('hud',updateBars); animateEntity=W('anim',animateEntity); updateCamera=W('kaamera',updateCamera);
  try{ V52.update=W('ilm',V52.update); }catch(e){}
  const _tick=tick; tick=function(dt){ const t=now(); _tick(dt); A.tick+=now()-t; A.ticks++; }; MOLL.tick=tick;
  /* --- ajavõtt: joonistamine --- */
  const info=renderer.info; info.autoReset=false;
  const gl=renderer.getContext(); let tq=null; try{ tq=gl.getExtension('EXT_disjoint_timer_query_webgl2'); }catch(e){} const pend=[]; let qOpen=false;
  function gpuPoll(){ while(pend.length){ const q=pend[0]; if(!gl.getQueryParameter(q,gl.QUERY_RESULT_AVAILABLE))break; pend.shift(); if(!gl.getParameter(tq.GPU_DISJOINT_EXT)){ A.gpu+=gl.getQueryParameter(q,gl.QUERY_RESULT)/1e6; A.gpuN++; } gl.deleteQuery(q); } }
  const _sh=renderer.shadowMap.render; renderer.shadowMap.render=function(){ const t=now(), c=info.render.calls, tr=info.render.triangles; _sh.apply(this,arguments); A.shadow+=now()-t; A.shCalls+=info.render.calls-c; A.shTris+=info.render.triangles-tr; };
  const _rv=renderViews; renderViews=function(){ info.reset(); if(tq){ gpuPoll(); if(pend.length<4){ const q=gl.createQuery(); gl.beginQuery(tq.TIME_ELAPSED_EXT,q); pend.push(q); qOpen=true; } }
    const t=now(); try{ return _rv(); } finally{ A.render+=now()-t; A.renders++; A.calls+=info.render.calls; A.tris+=info.render.triangles; if(qOpen){ gl.endQuery(tq.TIME_ELAPSED_EXT); qOpen=false; } } };
  /* --- kaadrite vahed (päris kaadrisagedus) --- */
  const FR=new Float32Array(300); let fi=0, fn=0, last=0, hitch=0, frames=0;
  requestAnimationFrame(function f(t){ requestAnimationFrame(f); if(last){ const d=t-last; if(d<1000){ FR[fi]=d; fi=(fi+1)%FR.length; fn=Math.min(fn+1,FR.length); frames++; if(d>50)hitch++; } } last=t; });
  function frameStats(){ if(!fn)return {fps:0,low:0,max:0}; const a=Array.from(FR.subarray(0,fn)).sort((x,y)=>x-y); let s=0; for(const d of a)s+=d; const p99=a[Math.min(fn-1,Math.floor(fn*.99))]; return {fps:1000/(s/fn),low:1000/p99,max:a[fn-1]}; }
  /* --- loendused --- */
  function counts(){ let lights=0, shLights=0, objs=0, meshes=0; scene.traverse(o=>{ objs++; if(o.isLight&&o.visible&&!o.isAmbientLight&&!o.isHemisphereLight){ lights++; if(o.castShadow)shLights++; } if((o.isMesh||o.isPoints||o.isSprite)&&o.visible)meshes++; });
    const c=renderer.domElement; return {ents:ents.length,foes:ents.filter(e=>e.team==='e'&&e.alive).length,parts:parts.length,fx:fx.length,projs:projs.length,texts:texts.length,lights,shLights,objs,meshes,
      geo:info.memory.geometries,tex:info.memory.textures,progs:info.programs?info.programs.length:0,w:c.width,h:c.height,dpr:renderer.getPixelRatio(),views:Object.keys(composers).length,
      heap:performance.memory?Math.round(performance.memory.usedJSHeapSize/1048576):0}; }
  /* keskmised viimasest küsimisest saadik (ms kaadri kohta, käsud/kolmnurgad kaadri kohta) */
  let B=null; const copy=()=>({ticks:A.ticks,renders:A.renders,tick:A.tick,render:A.render,shadow:A.shadow,calls:A.calls,tris:A.tris,shCalls:A.shCalls,shTris:A.shTris,gpu:A.gpu,gpuN:A.gpuN,sec:Object.assign({},A.sec)});
  function snap(){ const p=B||{ticks:0,renders:0,tick:0,render:0,shadow:0,calls:0,tris:0,shCalls:0,shTris:0,gpu:0,gpuN:0,sec:{}}; B=copy(); const nt=Math.max(1,B.ticks-p.ticks), nr=Math.max(1,B.renders-p.renders), r=(x,d)=>Math.round(x*(d||100))/(d||100);
    const sec={}; for(const k in B.sec)sec[k]=r((B.sec[k]-(p.sec[k]||0))/nt); const gn=B.gpuN-p.gpuN;
    return Object.assign({tick:r((B.tick-p.tick)/nt),render:r((B.render-p.render)/nr),shadow:r((B.shadow-p.shadow)/nr),gpu:gn?r((B.gpu-p.gpu)/gn):null,calls:Math.round((B.calls-p.calls)/nr),tris:Math.round((B.tris-p.tris)/nr),
      shCalls:Math.round((B.shCalls-p.shCalls)/nr),shTris:Math.round((B.shTris-p.shTris)/nr),sec},counts()); }
  /* --- lülitid (ei salvestu) --- */
  const SW={shadows:renderer.shadowMap.enabled,dpr:0};
  function dropComposers(){ for(const k of Object.keys(composers)){ const c=composers[k]; try{ c.composer.renderTarget1.dispose(); c.composer.renderTarget2.dispose(); if(c.aoRT)c.aoRT.dispose(); }catch(e){} delete composers[k]; } }
  const TOG={
    bloom(){ bloomOn=!bloomOn; return bloomOn; },
    ssao(){ SET.ssao=!SET.ssao; return SET.ssao; },
    shadows(){ SW.shadows=!SW.shadows; renderer.shadowMap.enabled=SW.shadows; scene.traverse(o=>{ const ms=o.material?(Array.isArray(o.material)?o.material:[o.material]):[]; for(const x of ms)x.needsUpdate=true; }); return SW.shadows; },
    dpr(){ const opts=[Math.min(devicePixelRatio,2),1,.75]; SW.dpr=(SW.dpr+1)%opts.length; renderer.setPixelRatio(opts[SW.dpr]); renderer.setSize(innerWidth,innerHeight); dropComposers(); return opts[SW.dpr]; } };
  /* --- logi ja raport --- */
  const LOG=[]; const where=()=>{ let map=''; try{ map=localStorage.moll_active||''; }catch(e){} return state.mode==='play'?(map||'?')+'/'+SET.gameMode+'/'+state.players.length+'p':state.mode; };
  function gpuName(){ try{ const e=gl.getExtension('WEBGL_debug_renderer_info'); return e?gl.getParameter(e.UNMASKED_RENDERER_WEBGL):gl.getParameter(gl.RENDERER); }catch(e){ return '?'; } }
  function report(){ const L=[]; L.push('MOLL PERF '+new Date().toISOString()); L.push('UA: '+navigator.userAgent); L.push('GPU: '+gpuName()); const c=counts();
    L.push('ekraan '+innerWidth+'x'+innerHeight+' dpr '+devicePixelRatio+' -> louend '+c.w+'x'+c.h+' | lite='+LITE+' post='+POST+' bloom='+bloomOn+' ssao='+SET.ssao+' varjud='+renderer.shadowMap.enabled+' saast='+(V56.PF?V56.PF.lvl:'-')+' fpv='+!!SET.fpv);
    const G={}; for(const s of LOG){ const g=G[s.at]||(G[s.at]={n:0,fps:0,low:1e9,max:0,tick:0,render:0,gpu:0,gn:0,calls:0,tris:0,foes:0,hitch:0}); g.n++; g.fps+=s.fps; g.low=Math.min(g.low,s.low); g.max=Math.max(g.max,s.max); g.tick+=s.tick; g.render+=s.render; if(s.gpu!=null){ g.gpu+=s.gpu; g.gn++; } g.calls=Math.max(g.calls,s.calls); g.tris=Math.max(g.tris,s.tris); g.foes=Math.max(g.foes,s.foes); g.hitch+=s.hitch; }
    L.push('--- kokku (koht/reziim: sekundeid, fps keskm, halvim 1%, pikim kaader ms, jonkse, JS ms, joonis ms, GPU ms, max kaske, max kolmnurki, max vastaseid)');
    for(const k in G){ const g=G[k]; L.push(k+': '+g.n+'s fps '+(g.fps/g.n).toFixed(0)+' low '+g.low.toFixed(0)+' max '+g.max.toFixed(0)+'ms jonks '+g.hitch+' js '+(g.tick/g.n).toFixed(1)+' joonis '+(g.render/g.n).toFixed(1)+' gpu '+(g.gn?(g.gpu/g.gn).toFixed(1):'-')+' kaske '+g.calls+' kolmn '+g.tris+' vast '+g.foes); }
    L.push('--- viimased sekundid (koht laine fps low max js joonis gpu kaske kolmn vast osak heapMB)');
    for(const s of LOG.slice(-90))L.push([s.at,s.wave,s.fps.toFixed(0),s.low.toFixed(0),s.max.toFixed(0),s.tick,s.render,s.gpu==null?'-':s.gpu,s.calls,s.tris,s.foes,s.parts+s.fx,s.heap].join(' '));
    return L.join('\n'); }
  /* --- ülekate --- */
  const el=document.createElement('div'); el.id='perfBox'; el.style.cssText='position:fixed;left:6px;top:6px;z-index:99999;font:11px/1.35 ui-monospace,Menlo,Consolas,monospace;color:#d8ffd8;background:rgba(0,0,0,.72);padding:6px 8px;border-radius:6px;pointer-events:none;white-space:pre;max-width:96vw;overflow:hidden';
  const txt=document.createElement('div'), bar=document.createElement('div'); bar.style.cssText='margin-top:4px;pointer-events:auto;display:flex;gap:4px;flex-wrap:wrap'; el.appendChild(txt); el.appendChild(bar);
  const btn=(label,fn)=>{ const b=document.createElement('button'); b.textContent=label; b.style.cssText='font:inherit;color:#fff;background:#2a5;border:0;border-radius:4px;padding:3px 6px;cursor:pointer'; const h=e=>{ e.preventDefault(); e.stopPropagation(); fn(b); }; b.addEventListener('pointerdown',h); b.addEventListener('click',e=>{ e.preventDefault(); e.stopPropagation(); }); bar.appendChild(b); return b; };
  const flag=(b,on)=>{ b.style.background=on?'#2a5':'#733'; };
  btn('bloom',b=>flag(b,TOG.bloom())); btn('ssao',b=>flag(b,TOG.ssao())); btn('varjud',b=>flag(b,TOG.shadows())); btn('teravus',b=>{ b.textContent='teravus x'+TOG.dpr(); });
  btn('raport',b=>{ const r=report(); const show=()=>{ let ta=document.querySelector('#perfTa'); if(!ta){ ta=document.createElement('textarea'); ta.id='perfTa'; ta.style.cssText='position:fixed;left:5vw;top:12vh;width:90vw;height:70vh;z-index:99999;font:11px monospace'; ta.addEventListener('dblclick',()=>ta.remove()); document.body.appendChild(ta); } ta.value=r; ta.select(); };
    if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(r).then(()=>{ b.textContent='kopeeritud'; setTimeout(()=>b.textContent='raport',1500); },show); else show(); });
  let small=false; btn('peida',b=>{ small=!small; txt.style.display=small?'none':''; b.textContent=small?'perf':'peida'; for(const x of bar.children)if(x!==b)x.style.display=small?'none':''; });
  const add=()=>document.body.appendChild(el); if(document.body)add(); else addEventListener('DOMContentLoaded',add);
  const k=n=>n>=1e6?(n/1e6).toFixed(2)+'M':n>=1e3?(n/1e3).toFixed(0)+'k':''+n; let hitchPrev=0;
  setInterval(()=>{ if(MOLL.manual)return; const f=frameStats(), s=snap(); const row=Object.assign({at:where(),wave:state.wave||0,fps:f.fps,low:f.low,max:f.max,hitch:hitch-hitchPrev},s); hitchPrev=hitch; if(LOG.length>=900)LOG.shift(); LOG.push(row);
    const sec=Object.keys(s.sec).filter(x=>s.sec[x]>=.05).sort((a,b)=>s.sec[b]-s.sec[a]).slice(0,5).map(x=>x+' '+s.sec[x].toFixed(1)).join(' ');
    txt.textContent='FPS '+f.fps.toFixed(0)+'  halvim 1% '+f.low.toFixed(0)+'  pikim '+f.max.toFixed(0)+'ms  jonkse '+hitch+'\n'+
      'JS '+s.tick.toFixed(1)+'ms ('+sec+')\njoonis '+s.render.toFixed(1)+'ms (vari '+s.shadow.toFixed(1)+')'+(s.gpu!=null?'  GPU '+s.gpu.toFixed(1)+'ms':'')+'\n'+
      'kaske '+s.calls+' (vari '+s.shCalls+')  kolmn '+k(s.tris)+' (vari '+k(s.shTris)+')\n'+
      'vastaseid '+s.foes+'  osakesi '+(s.parts+s.fx)+'  tulesid '+s.lights+' (varjuga '+s.shLights+')\n'+
      'geo '+s.geo+'  tekstuure '+s.tex+'  shadereid '+s.progs+'  louend '+s.w+'x'+s.h+(s.heap?'  heap '+s.heap+'MB':'')+'  saast '+(V56.PF?V56.PF.lvl:'-'); },1000);
  return {on:true,snap,report,counts,frameStats,TOG,LOG,A};
})();
MOLL.PERF=PERF;
