const V56=(()=>{
  const Q=new URLSearchParams(location.search);
  let TOUCH=matchMedia('(pointer:coarse)').matches||Q.has('touch'); let built=false; const PORTRAIT=matchMedia('(orientation:portrait)');
  const T={mx:0,mz:0,atk:false,sup:false,z:false,jump:false,turn:false,dance:false,dy:0,dp:0};
  const NET={role:null,peer:null,conn:null,call:null,code:'',aspect:16/9,cv:null,cx:null,adest:null,hudT:0,lastHud:'',lastCards:'',lastMode:'',allow:false,hero:'',
    R:{mx:0,mz:0,atk:false,sup:false,z:false,atkL:false,supL:false,zL:false,jump:false,turn:false,dance:false,dy:0,pitch:null}};
  const G={idx:0,yaw:0,pitch:.32,manualT:0};
  const mk=(tag,id,cls,html)=>{ const e=document.createElement(tag); if(id)e.id=id; if(cls)e.className=cls; if(html!==undefined)e.innerHTML=html; return e; };
  const num=(v,a,b)=>Math.max(a,Math.min(b,+v||0));

  /* ---------- puutejuhtimine ---------- */
  function buildTouch(){ if(built)return; built=true; TOUCH=true; document.body.classList.add('touch');
    const tc=mk('div','tc'); tc.innerHTML='<div id="tcL"></div><div id="tcR"></div><div id="tcStick"><i></i></div>'
      +TXH('<button class="tb" id="tbAtk" data-k="atk">{{touch.attack}}</button><button class="tb" id="tbJump" data-k="jump" data-o="1">{{touch.jump}}</button><button class="tb" id="tbZ" data-k="z">Z</button><button class="tb" id="tbX" data-k="sup">X</button>')
      +'<button class="tb sm" id="tbTurn" data-k="turn" data-o="1">↻</button><button class="tb sm" id="tbDance" data-k="dance" data-o="1">♪</button><button class="tb sm" id="tbCam">👁</button><button class="tb sm" id="tbPause">II</button>';
    document.body.appendChild(tc); document.body.appendChild(mk('div','rot','',TXH('<b>{{touch.rotate}}</b>')));
    const st=tc.querySelector('#tcStick'), nub=st.firstChild, L=tc.querySelector('#tcL'), Rz=tc.querySelector('#tcR'); let jid=null,ox=0,oy=0;
    const jmove=e=>{ if(e.pointerId!==jid)return; const dx=e.clientX-ox, dy=e.clientY-oy, len=Math.hypot(dx,dy), RR=54; const k=Math.min(1,len/RR); if(len<9){ T.mx=T.mz=0; nub.style.transform=''; return; } T.mx=dx/len*k; T.mz=dy/len*k; nub.style.transform='translate('+(dx/len*k*RR)+'px,'+(dy/len*k*RR)+'px)'; };
    const jend=e=>{ if(e.pointerId!==jid)return; jid=null; T.mx=T.mz=0; st.style.display='none'; };
    L.addEventListener('pointerdown',e=>{ e.preventDefault(); if(jid!==null)return; jid=e.pointerId; try{ L.setPointerCapture(jid); }catch(x){} ox=e.clientX; oy=e.clientY; st.style.display='block'; st.style.left=ox+'px'; st.style.top=oy+'px'; nub.style.transform=''; ac(); });
    L.addEventListener('pointermove',jmove); L.addEventListener('pointerup',jend); L.addEventListener('pointercancel',jend);
    let lid=null,lx=0,ly=0; const lend=e=>{ if(e.pointerId===lid)lid=null; };
    Rz.addEventListener('pointerdown',e=>{ e.preventDefault(); if(lid!==null)return; lid=e.pointerId; try{ Rz.setPointerCapture(lid); }catch(x){} lx=e.clientX; ly=e.clientY; });
    Rz.addEventListener('pointermove',e=>{ if(e.pointerId!==lid)return; T.dy+=(e.clientX-lx)*.007; T.dp+=(e.clientY-ly)*.004; lx=e.clientX; ly=e.clientY; });
    Rz.addEventListener('pointerup',lend); Rz.addEventListener('pointercancel',lend);
    tc.querySelectorAll('.tb[data-k]').forEach(b=>{ const k=b.dataset.k, one=!!b.dataset.o; const up=e=>{ e.preventDefault(); b.classList.remove('dn'); if(!one)T[k]=false; };
      b.addEventListener('pointerdown',e=>{ e.preventDefault(); try{ b.setPointerCapture(e.pointerId); }catch(x){} b.classList.add('dn'); T[k]=true; ac(); }); b.addEventListener('pointerup',up); b.addEventListener('pointercancel',up); });
    tc.querySelector('#tbCam').addEventListener('pointerdown',e=>{ e.preventDefault(); setFpv(!SET.fpv); });
    tc.querySelector('#tbPause').addEventListener('pointerdown',e=>{ e.preventDefault(); if(NET.role==='guest')return; setPause(state.mode!=='pause'); });
    document.addEventListener('contextmenu',e=>{ if(TOUCH)e.preventDefault(); }); }
  function input(p,inp,dt){
    if(NET.role==='host'&&p.idx===1&&NET.conn){ const R=NET.R; inp.mx=R.mx; inp.mz=R.mz; inp.atk=R.atk||R.atkL; inp.sup=R.sup||R.supL; inp.z=R.z||R.zL; inp.jump=R.jump; inp.turn=R.turn; inp.dance=R.dance; R.atkL=R.supL=R.zL=R.jump=R.turn=R.dance=false;
      if(R.dy){ p.yaw+=R.dy; p.manualT=state.time; R.dy=0; } if(R.pitch!=null)p.pitch=R.pitch; return; }
    if(p.idx!==0||!built)return;
    if(T.mx||T.mz){ inp.mx=T.mx; inp.mz=T.mz; } if(T.atk)inp.atk=true; if(T.sup)inp.sup=true; if(T.z)inp.z=true; if(T.jump)inp.jump=true; if(T.turn)inp.turn=true; if(T.dance)inp.dance=true; T.jump=T.turn=T.dance=false;
    if(T.dy){ p.yaw-=T.dy; p.manualT=state.time; T.dy=0; } if(T.dp){ p.pitch=clamp(p.pitch+T.dp,.02,1.15); T.dp=0; } }

  /* ---------- võrk ---------- */
  const say=(t,cls)=>{ const m=$('#netMsg'); if(m){ m.innerHTML=t; m.className='hint'+(cls?' '+cls:''); } };
  function peerOpts(){ const o={debug:0}; const c=Q.get('peer'); if(c){ const [h,pt]=c.split(':'); o.host=h; o.port=+pt||9000; o.path='/'; o.secure=false; } return o; }
  const pid=c=>'moll-ee-'+c.toLowerCase();
  function send(d){ const c=NET.conn; if(c&&c.open){ try{ c.send(d); }catch(e){} } }
  function leave(msg){ const was=NET.role; try{ if(NET.peer)NET.peer.destroy(); }catch(e){} NET.peer=NET.conn=NET.call=null; NET.role=null; if(was==='guest'){ location.search.includes('join=')?location.replace(location.pathname):location.reload(); return; } document.body.classList.remove('nethost'); say(msg||''); $('#netHost').textContent=TX('txt.loo_tuba'); }
  function audio(c){ try{ const g=c.createGain(); g.connect(c.destination); NET.adest=c.createMediaStreamDestination(); g.connect(NET.adest); Object.defineProperty(c,'destination',{value:g}); }catch(e){} }

  function host(){ if(NET.role==='host'){ leave(TX('txt.tuba_suletud')); return; } if(!window.Peer){ say(TX('txt.online_ei_ole_selles_versioonis'),'bad'); return; }
    ac(); const A='ABCDEFGHJKLMNPRSTUVXYZ'; let code=''; for(let i=0;i<4;i++)code+=A[Math.floor(Math.random()*A.length)]; NET.code=code; NET.role='host'; say(TX('txt.loon_tuba'));
    let peer; try{ peer=new Peer(pid(code),peerOpts()); }catch(e){ NET.role=null; say(TX('txt.uhendus_ei_onnestu'),'bad'); return; } NET.peer=peer;
    peer.on('open',()=>{ document.body.classList.add('nethost'); $('#netHost').textContent=TX('txt.sulge_tuba'); const url=location.origin+location.pathname+'?join='+code; say(TX('net.room_share',{code:code,url:url}));
      const cp=$('#netCopy'); if(cp)cp.onclick=()=>{ try{ navigator.clipboard.writeText(url); cp.textContent=TX('txt.kopeeritud'); }catch(e){} }; });
    peer.on('error',e=>{ const t=String(e&&e.type||''); if(t==='unavailable-id'){ NET.role=null; try{ peer.destroy(); }catch(x){} host(); return; } if(!NET.conn){ NET.role=null; say(location.protocol==='file:'||t==='network'||t==='server-error'||t==='socket-error'?TX('txt.online_tootab_ainult_veebilehel_mitt'):TX('net.connect_fail_t',{t:t}),'bad'); } });
    peer.on('connection',c=>{ if(NET.conn&&NET.conn.open){ c.on('open',()=>{ try{ c.send({t:'full'}); c.close(); }catch(e){} }); return; } NET.conn=c; NET.lastHud=NET.lastCards=NET.lastMode='';
      c.on('data',d=>{ if(!d||typeof d!=='object')return; const R=NET.R;
        if(d.t==='hello'||d.t==='hero'){ if(HEROES[d.hero]){ NET.hero=d.hero; state.picks[1]=d.hero; } if(d.aspect)NET.aspect=num(d.aspect,.4,3); if(d.t==='hello'){ say(TX('net.friend_joined',{code:NET.code,hero:HEROES[state.picks[1]].name}),'ok'); sfx('ready'); } }
        else if(d.t==='i'){ R.mx=num(d.mx,-1,1); R.mz=num(d.mz,-1,1); R.atk=!!d.a; R.sup=!!d.s; R.z=!!d.z; if(d.a)R.atkL=true; if(d.s)R.supL=true; if(d.z)R.zL=true; if(d.j)R.jump=true; if(d.u)R.turn=true; if(d.d)R.dance=true; R.dy+=num(d.y,-1.5,1.5); R.pitch=num(d.p,.02,1.15); }
        else if(d.t==='p'){ const P=V52.PICK; if(P.on&&P.p&&P.p.idx===1){ const b=document.querySelector('#cards [data-i="'+(d.i|0)+'"]'); if(b){ NET.allow=true; try{ b.click(); }finally{ NET.allow=false; } } } } });
      const gone=()=>{ if(NET.conn!==c)return; NET.conn=null; NET.call=null; Object.assign(NET.R,{mx:0,mz:0,atk:false,sup:false,z:false}); if(NET.role==='host'){ say(TX('net.friend_left',{code:NET.code})); if(state.mode==='play')showMsg('',TX('msg.sober_lahkus_mangust'),2); } };
      c.on('close',gone); c.on('error',gone); }); }
  function startCall(){ if(!NET.conn||!NET.peer)return; if(!NET.cv){ NET.cv=document.createElement('canvas'); NET.cv.width=960; NET.cv.height=540; NET.cx=NET.cv.getContext('2d',{alpha:false}); NET.cx.fillRect(0,0,960,540); }
    const s=NET.cv.captureStream(TOUCH?15:30); try{ s.getVideoTracks()[0].contentHint='motion'; }catch(e){} if(NET.adest)NET.adest.stream.getAudioTracks().forEach(t=>s.addTrack(t));
    const call=NET.peer.call(NET.conn.peer,s); NET.call=call; const tune=()=>{ try{ const pc=call.peerConnection; pc.getSenders().forEach(sd=>{ if(sd.track&&sd.track.kind==='video'){ const pa=sd.getParameters(); if(!pa.encodings||!pa.encodings.length)pa.encodings=[{}]; pa.encodings[0].maxBitrate=TOUCH?1500000:3500000; pa.encodings[0].maxFramerate=TOUCH?15:30; pa.degradationPreference='maintain-framerate'; sd.setParameters(pa).catch(()=>{}); } }); }catch(e){} }; setTimeout(tune,1500); setTimeout(tune,6000); }
  function view(p,key,x,y,w,h){ renderer.setViewport(x,y,w,h); renderer.setScissor(x,y,w,h); p.cam.aspect=w/h; p.cam.updateProjectionMatrix(); if(p.bar)p.bar.sp.visible=false; const fh=fpvHide(p); faceCam(p.cam); renderWith(p.cam,key,x,y,w,h); fpvShow(p,fh); if(p.bar)p.bar.sp.visible=p.alive; }
  function render(){ if(state.players.length<2)return false; const W=innerWidth,H=innerHeight;
    if(V58.gOn()){ renderer.setScissorTest(true); view(state.players[1],'g1',0,0,W,H); renderer.setScissorTest(false); return true; }
    if(NET.role==='host'&&NET.conn&&(state.mode==='play'||state.mode==='pause')){ renderer.setScissorTest(true); view(state.players[0],'n1',0,0,W,H); renderer.setScissorTest(false); return true; }
    return false; }

  function clean(html){ const t=document.createElement('template'); t.innerHTML=html; t.content.querySelectorAll('script,iframe,object,embed,link,meta,base,form,style').forEach(n=>n.remove());
    t.content.querySelectorAll('*').forEach(n=>{ for(const a of [...n.attributes]){ const v=a.value.replace(/\s+/g,'').toLowerCase(); if(/^on/i.test(a.name)||a.name==='srcdoc'||v.startsWith('javascript:')||((a.name==='src'||a.name==='href')&&!v.startsWith('data:image/')))n.removeAttribute(a.name); } }); return t.content; }
  function join(){ if(NET.role)return; if(!window.Peer){ say(TX('txt.online_ei_ole_selles_versioonis'),'bad'); return; } const code=($('#netCode').value||'').trim().toUpperCase().replace(/[^A-Z]/g,''); if(code.length!==4){ say(TX('txt.sisesta_neljataheline_toakood'),'bad'); return; }
    ac(); full(); NET.role='guest'; NET.code=code; say(TX('txt.uhendan')); let peer; try{ peer=new Peer(peerOpts()); }catch(e){ NET.role=null; say(TX('txt.uhendus_ei_onnestu'),'bad'); return; } NET.peer=peer;
    const fail=t=>{ if(NET.role!=='guest')return; if(document.body.classList.contains('netguest')){ wait(TX('txt.uhendus_katkes'),TXH('<button class="btn2" id="netBack">{{net.back_to_menu}}</button>')); const b=$('#netBack'); if(b)b.onclick=()=>leave(); document.body.classList.add('netwait'); } else { try{ peer.destroy(); }catch(e){} NET.role=null; NET.peer=null; say(t,'bad'); } };
    peer.on('error',e=>{ const t=String(e&&e.type||''); fail(t==='peer-unavailable'?TX('txt.sellist_tuba_ei_leitud_kontrolli'):(location.protocol==='file:'||t==='network'||t==='server-error'||t==='socket-error'?TX('txt.online_tootab_ainult_veebilehel_mitt'):TX('net.connect_fail_t',{t:t}))); });
    peer.on('open',()=>{ const c=peer.connect(pid(code),{reliable:true,serialization:'json'}); NET.conn=c;
      c.on('open',()=>{ guestUI(); NET.hero=state.picks[0]; c.send({t:'hello',hero:NET.hero,aspect:innerWidth/innerHeight}); });
      c.on('data',d=>{ if(!d||typeof d!=='object')return;
        if(d.t==='full'){ fail(TX('txt.selles_toas_on_juba_kaks')); }
        else if(d.t==='h'){ const h=$('#hud'); h.className=String(d.c||'').replace(/[^a-z0-9 _-]/gi,''); h.replaceChildren(clean(String(d.h||''))); }
        else if(d.t==='c'){ const k=$('#cards'); k.classList.toggle('show',!!d.d); k.replaceChildren(clean(String(d.h||''))); }
        else if(d.t==='st'||d.t==='s'||d.t==='ar'){ V58.msg(d); }
        else if(d.t==='m'){ const m=d.m; if(m==='menu'||m==='over')V58.guestStop(); document.body.classList.toggle('netwait',m!=='play'&&m!=='pause'); if(m==='pause')wait(TX('txt.paus'),TX('txt.voorustaja_pani_mangu_pausile'),true); else if(m==='over')wait(TX('txt.mang_labi'),TX('net.over_sub',{w:(d.w|0),s:(d.s|0)})); else if(m==='menu')wait(TX('txt.uhendatud'),TX('txt.ootan_kuni_voorustaja_vajutab_alusta')); else wait('',''); } });
      c.on('close',()=>fail(TX('txt.uhendus_katkes_2'))); c.on('error',()=>fail(TX('txt.uhendus_katkes_2'))); });
    peer.on('call',call=>{ call.answer(); call.on('stream',s=>{ const v=$('#netVideo'); if(!v)return; v.srcObject=s; try{ call.peerConnection.getReceivers().forEach(r=>{ if('playoutDelayHint' in r)r.playoutDelayHint=0; }); }catch(e){} const go=()=>v.play().then(()=>{ const t=$('#netTap'); if(t)t.style.display='none'; }).catch(()=>{ const t=$('#netTap'); if(t)t.style.display='flex'; }); go(); const t=$('#netTap'); if(t)t.onclick=go; }); }); }
  function wait(a,b,soft){ const w=$('#netWait'); if(!w)return; w.style.display=a?'flex':'none'; w.classList.toggle('soft',!!soft); w.querySelector('b').textContent=a; w.querySelector('span').innerHTML=b; }
  function guestUI(){ document.body.classList.add('netguest','netwait'); state.nPlayers=1; if(TOUCH)buildTouch();
    const g=mk('div','netG'); g.innerHTML=TXH('<video id="netVideo" autoplay playsinline></video><div id="netWait"><b></b><span></span><div class="nh">{{net.hero_hint}}</div></div><div id="netTap">{{net.tap_start}}</div>'); document.body.appendChild(g); wait(TX('txt.uhendatud'),TX('txt.ootan_kuni_voorustaja_vajutab_alusta'));
    const cv=renderer.domElement; cv.addEventListener('mousedown',e=>{ if(!V58.gOn())return; if(!TOUCH&&!document.pointerLockElement&&cv.requestPointerLock){ try{ const r=cv.requestPointerLock(); if(r&&r.catch)r.catch(()=>{}); }catch(x){} } if(e.button===0){ mouse.l=true; mouse.lo=true; } if(e.button===2){ mouse.r=true; mouse.ro=true; } });
    document.addEventListener('mousemove',e=>{ if(!V58.gOn()||!document.pointerLockElement||Math.abs(e.movementX)>150||Math.abs(e.movementY)>150)return; const k=.0024*SET.sens; G.yaw-=e.movementX*k; G.pitch=clamp(G.pitch+e.movementY*k,.02,1.15); });
    $('#cards').addEventListener('click',e=>{ const c=e.target.closest&&e.target.closest('[data-i]'); if(c)send({t:'p',i:+c.dataset.i}); });
    addEventListener('resize',()=>send({t:'hero',hero:NET.hero,aspect:innerWidth/innerHeight}));
    let last=0; setInterval(()=>{ if(NET.role!=='guest')return; if(state.picks[0]!==NET.hero){ NET.hero=state.picks[0]; send({t:'hero',hero:NET.hero,aspect:innerWidth/innerHeight}); }
      const y0=G.yaw; const inp=readInput(G,.033); let dy=G.yaw-y0; G.yaw=0; V58.look(dy,G.pitch); const idle=!inp.mx&&!inp.mz&&!inp.atk&&!inp.sup&&!inp.z&&!inp.jump&&!inp.turn&&!inp.dance&&!dy; if(idle&&last>2)return; last=idle?last+1:0;
      send({t:'i',mx:+inp.mx.toFixed(2),mz:+inp.mz.toFixed(2),a:inp.atk?1:0,s:inp.sup?1:0,z:inp.z?1:0,j:inp.jump?1:0,u:inp.turn?1:0,d:inp.dance?1:0,y:+dy.toFixed(4),p:+G.pitch.toFixed(3)}); },33); }

  /* Graafika tase PF.lvl: 0 = kõik sees, 1 = ilma pisidetailide ja SSAO-ta, 2 = lisaks ilma ilma ja varjudeta (puuteseadmes väiksem teravus).
     Seadetes „Graafika“: kõrge/keskmine/madal panevad taseme paika. „Automaatne“ mõõdab kaadrisagedust: alla 27 kaadri 4 s jooksul → tase alla;
     20 s järjest vähemalt 50 kaadrit → proovib taset tagasi tõsta. Kui tõstmine kohe hakkima paneb, jääb selleks korraks alumisele tasemele. */
  const PF={lvl:0,t:0,n:0,warm:3,was:'',good:0,tried:false,noUp:false,wx:null}; try{ if(Q.has('full'))localStorage.removeItem('moll_perf'); PF.lvl=Math.min(2,+localStorage.getItem('moll_perf')||0); }catch(e){}
  const GFX={high:0,mid:1,low:2};
  function perfSave(){ try{ localStorage.setItem('moll_perf',PF.lvl); }catch(e){} }
  function perfApply(){ const L=V54.LOOK&&V54.LOOK.scat; if(L)for(const m of L){ const v=PF.lvl<1; if(m.visible!==v)m.visible=v; }
    if(LITE){ const want=PF.lvl>=2?.8:PF.lvl>=1?1:Math.min(devicePixelRatio,1.5); if(Math.abs(renderer.getPixelRatio()-want)>.01)renderer.setPixelRatio(want); }
    else { const sh=PF.lvl<2; if(renderer.shadowMap.enabled!==sh){ renderer.shadowMap.enabled=sh; scene.traverse(o=>{ const ms=o.material?(Array.isArray(o.material)?o.material:[o.material]):[]; for(const x of ms)x.needsUpdate=true; }); } }
    if(PF.lvl>=2){ if(V52.WX.kind&&V52.WX.kind!=='none'){ PF.wx=V52.WX.kind; V52.setWeather('none'); } } else if(PF.wx){ if(V52.WX.kind==='none')V52.setWeather(PF.wx); PF.wx=null; } }
  function perf(){ const t1=performance.now(), rdt=Math.min(1,(t1-(PF.last||t1))/1000); PF.last=t1; const play=state.mode==='play'||state.mode==='sync'; if(state.mode!==PF.was){ PF.was=state.mode; PF.warm=3; PF.t=PF.n=0; PF.good=0; if(state.mode!=='play'&&state.mode!=='pause')PF.wx=null; } if(!play)return;
    const fix=Q.has('full')?0:GFX[SET.gfx]; if(fix!==undefined){ PF.lvl=fix; perfApply(); return; }
    perfApply(); if(PF.warm>0){ PF.warm-=rdt; return; } PF.t+=rdt; PF.n++; if(PF.t<4)return; const fps=PF.n/PF.t; PF.t=PF.n=0;
    if(fps<27){ PF.good=0; if(PF.lvl<2){ if(PF.tried)PF.noUp=true; PF.tried=false; PF.lvl++; PF.warm=2; perfSave(); perfApply(); } }
    else if(fps>=50&&PF.lvl>0&&!PF.noUp){ PF.tried=false; if(++PF.good>=5){ PF.good=0; PF.lvl--; PF.tried=true; PF.warm=3; perfSave(); perfApply(); } }
    else { PF.good=0; PF.tried=false; } }
  function update(rdt){ const play=state.mode==='play'||state.mode==='pause'; document.body.classList.toggle('ingame',play); perf();
    /* telefon püsti: „keera külili“ kate on ees, mäng jääb seniks pausile (külaline pausi panna ei saa) */
    if(TOUCH&&state.mode==='play'&&NET.role!=='guest'&&PORTRAIT.matches)setPause(true);
    if(NET.role!=='host'||!NET.conn)return; const h=$('#hud'); if(play&&state.players.length>1&&h.classList.contains('split')){ h.classList.remove('split'); h.classList.add('p1','net'); }
    if(state.mode!==NET.lastMode){ const was=NET.lastMode; NET.lastMode=state.mode; if(play&&was!=='play'&&was!=='pause')V58.hostStart(); if(!play)V58.hostStop(); send({t:'m',m:state.mode,w:state.wave,s:state.score}); }
    V58.hostTick(rdt);
    NET.hudT-=rdt; if(NET.hudT>0)return; NET.hudT=.12; const s=h.innerHTML; if(s!==NET.lastHud||h.className!==NET.lastHudC){ NET.lastHud=s; NET.lastHudC=h.className; send({t:'h',c:h.className,h:s}); }
    const k=$('#cards'), on=k.classList.contains('show'), ks=on+'|'+k.innerHTML; if(ks!==NET.lastCards){ NET.lastCards=ks; send({t:'c',d:on?1:0,h:k.innerHTML}); } }
  function onStart(){ if(NET.role==='guest')return false; V58.newGame(); if(NET.role==='host'&&NET.conn){ state.nPlayers=2; if(!HEROES[state.picks[1]])state.picks[1]='vilkur'; }
    full(); return true; }
  function full(){ if(!TOUCH)return; try{ const d=document.documentElement; const fn=d.requestFullscreen||d.webkitRequestFullscreen; if(fn&&!document.fullscreenElement){ const r=fn.call(d,{navigationUI:'hide'}); if(r&&r.catch)r.catch(()=>{}); } if(screen.orientation&&screen.orientation.lock)screen.orientation.lock('landscape').catch(()=>{}); }catch(e){} }
  function initUI(){ const cr=mk('div','camRow','row'); cr.innerHTML=TXH('<span class="lab">{{set.view}}</span><div class="seg" id="camSeg"><button data-v="0">{{set.view.third}}</button><button data-v="1">{{set.view.first}}</button></div><span class="hint" style="margin:0">{{set.view.hint}}</span>');
    const sty=$('#styleSeg'); const sr=sty&&sty.closest('.row'); if(sr)sr.parentNode.insertBefore(cr,sr.nextSibling); cr.querySelectorAll('button').forEach(b=>b.addEventListener('click',()=>setFpv(b.dataset.v==='1')));
    cr.querySelectorAll('button').forEach(b=>b.classList.toggle('on',(b.dataset.v==='1')===!!SET.fpv)); document.body.classList.toggle('fpv',!!SET.fpv);
const row=mk('div','netRow','row'); row.innerHTML=TXH('<span class="lab">{{net.online}}</span><button class="btn2" id="netHost">{{net.create_room}}</button><span class="hint" style="margin:0">{{net.or_join}}</span><input id="netCode" maxlength="4" placeholder="{{net.code_ph}}" autocomplete="off" autocapitalize="characters" spellcheck="false"><button class="btn2" id="netJoin">{{net.join}}</button>');
    const msg=mk('p','netMsg','hint',''); const p1=$('#pick1'); p1.parentNode.insertBefore(row,p1); p1.parentNode.insertBefore(msg,p1);
    $('#pMenu').addEventListener('click',()=>document.body.classList.remove('ingame')); $('#netHost').addEventListener('click',host); $('#netJoin').addEventListener('click',join); $('#netCode').addEventListener('keydown',e=>{ e.stopPropagation(); if(e.key==='Enter')join(); }); $('#netCode').addEventListener('keyup',e=>e.stopPropagation());
    const j=(Q.get('join')||'').toUpperCase().replace(/[^A-Z]/g,'').slice(0,4); if(j){ $('#netCode').value=j; row.classList.add('hot'); say(TXH('{{net.pick_and_join}}'),'ok'); }
    if(TOUCH)buildTouch(); else addEventListener('touchstart',()=>buildTouch(),{once:true,passive:true});
    const ios=/iPhone|iPad|iPod/.test(navigator.userAgent)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1); if(ios&&!navigator.standalone&&!/claude/.test(location.hostname)){ const h=mk('p','iosTip','hint',TXH('{{ios.tip}}')); row.parentNode.insertBefore(h,row); }
    addEventListener('beforeunload',()=>{ try{ if(NET.peer)NET.peer.destroy(); }catch(e){} }); }
  return {input,render,update,audio,onStart,initUI,NET,T,send,PF,touch:()=>built,hosting:()=>NET.role==='host'&&!!NET.conn,blockPick:p=>NET.role==='host'&&!!NET.conn&&!!p&&p.idx===1&&!NET.allow};
})();
