const V58=(()=>{
  const S={guest:false,started:false,seedC:1,eid:1000,gs:0,rec:0,ev:[],puffs:0,pk:0,pj:0,sendT:0,known:new Set(),snaps:[],off:null,q:[],lastYawT:-1e9,arenaKey:''};
  const now=()=>performance.now();
  function prng(a){ return ()=>{ a=a+0x6D2B79F5|0; let t=Math.imul(a^a>>>15,1|a); t=t+Math.imul(t^t>>>7,61|t)^t; return ((t^t>>>14)>>>0)/4294967296; }; }
  function hash(s){ let h=2166136261; for(let i=0;i<s.length;i++){ h^=s.charCodeAt(i); h=Math.imul(h,16777619); } return h>>>0; }
  let seeding=0; function seeded(seed,fn){ if(seeding)return fn(); const R=Math.random; Math.random=prng(seed); seeding++; try{ return fn(); } finally{ seeding--; Math.random=R; } }
  const live=()=>!S.guest&&S.started&&V56.hosting()&&(state.mode==='play'||state.mode==='pause');
  const gOn=()=>S.guest&&S.started;
  const byId=id=>id>=100&&id<102?state.players[id-100]:ents.find(e=>e.nid===id);
  const r2=v=>Math.round((+v||0)*100)/100;
  function enc(a){ if(a==null||typeof a!=='object')return a; if(a.isVector3)return {_v:[r2(a.x),r2(a.y),r2(a.z)]}; if(a instanceof Entity)return {_e:a.nid||0}; if(Array.isArray(a))return a.map(enc); const o={}; for(const k in a){ const v=a[k]; if(typeof v!=='function'&&!(v&&v.isObject3D))o[k]=enc(v); } return o; }
  function dec(a){ if(a==null||typeof a!=='object')return a; if(a._v)return V3(a._v[0],a._v[1],a._v[2]); if('_e' in a)return byId(a._e)||null; if(Array.isArray(a))return a.map(dec); const o={}; for(const k in a)o[k]=dec(a[k]); return o; }
  function rec(name,args){ if(S.rec||!live())return; if(name==='puff'){ if(S.puffs>=40)return; S.puffs++; } if(S.ev.length>=140)return; S.ev.push([name,enc(args)]); }

  const F={};
  F.burst=burst; burst=function(...a){ rec('burst',a); return F.burst(...a); };
  F.ringFx=ringFx; ringFx=function(...a){ rec('ringFx',a); return F.ringFx(...a); };
  F.puff=puff; puff=function(pos,o){ if(!(o&&o.grow===.6&&o.spread===.05))rec('puff',[pos,o]); return F.puff(pos,o); };
  F.floatText=floatText; floatText=function(...a){ rec('floatText',a); return F.floatText(...a); };
  F.sfx=sfx; sfx=function(...a){ rec('sfx',a); return F.sfx(...a); };
  F.shake=shake; shake=function(...a){ rec('shake',a); return F.shake(...a); };
  F.screenFlash=screenFlash; screenFlash=function(...a){ rec('screenFlash',a); return F.screenFlash(...a); };
  F.sayText=sayText; sayText=function(e,t,d){ rec('bubble',[e,t,d]); return F.sayText(e,t,d); };
  F.vocal=vocal; vocal=function(e,k){ rec('vocal',[e,k]); return F.vocal(e,k); };
  F.playClips=playClips; playClips=function(e,k){ rec('playClips',[e,k]); return F.playClips(e,k); };
  F.animOnce=animOnce; animOnce=function(e,st,d,h){ if(e&&e.nid)rec('animOnce',[e,st,d,h]); return F.animOnce(e,st,d,h); };
  F.animLoop=animLoop; animLoop=function(e,st,sp){ if(e&&e.nid&&st!=='run'&&st!=='idle'){ const u=e.mesh.userData; if(u.actions&&u.cur!==u.actions[st])rec('animLoop',[e,st,sp]); } return F.animLoop(e,st,sp); };
  F.breakProp=breakProp; breakProp=function(b,src){ if(gOn())return; const i=BREAKABLES.indexOf(b); if(b&&b.alive&&i>=0)rec('breakProp',[i]); S.rec++; try{ return F.breakProp(b,src); } finally{ S.rec--; } };
  F.explodeBarrel=explodeBarrel; explodeBarrel=function(b){ if(gOn())return; const i=EXPLOSIVES.indexOf(b); if(b&&b.alive&&i>=0)rec('explodeBarrel',[i]); S.rec++; try{ return F.explodeBarrel(b); } finally{ S.rec--; } };
  F.spawnProj=spawnProj; spawnProj=function(o){ if(gOn())return; const n=projs.length; const r=F.spawnProj(o); const pr=projs[projs.length-1]; if(projs.length>n&&pr&&!pr.nid){ pr.nid=++S.pj; rec('proj',[pr.nid,{pos:o.pos,dir:o.dir,speed:o.speed,range:o.range,radius:o.radius,splash:o.splash||0,wave:!!o.wave,color:o.color,emissive:!!o.emissive}]); } return r; };
  F.spawnPickup=spawnPickup; spawnPickup=function(k,pos){ if(gOn())return null; const it=F.spawnPickup(k,pos); if(it){ it.nid=++S.pk; rec('pickup',[it.nid,k,pos]); } return it; };
  F.damage=damage; damage=function(...a){ if(gOn())return; return F.damage(...a); };
  F.makeBot=makeBot; makeBot=function(t,x,z){ if(seeding)return F.makeBot(t,x,z); const sd=S.seedC++; const e=seeded(sd,()=>F.makeBot(t,x,z)); e.nseed=sd; e.ntype=t; return e; };
  F.makeMiniBoss=makeMiniBoss; makeMiniBoss=function(x,z){ const sd=S.seedC++; const e=seeded(sd,()=>F.makeMiniBoss(x,z)); e.nseed=sd; e.ntype='kuningas'; e.nmk='mini'; return e; };
  F.makePeeter=makePeeter; makePeeter=function(x,z){ const sd=S.seedC++; const e=seeded(sd,()=>F.makePeeter(x,z)); e.nseed=sd; e.ntype='roomaja'; e.nmk='peeter'; return e; };
  F.ensureArena=ensureArena; ensureArena=function(rows){ const k=rows.join('\n')+'|'+((currentTheme()||{}).key||'krupt'); const r=seeded((hash(k)^S.gs)>>>0,()=>F.ensureArena(rows));
    if(live()&&k!==S.arenaKey){ S.arenaKey=k; V56.send({t:'ar',map:activeMapName(),wx:V52.WX.kind}); } return r; };
  F.tick=tick; tick=function(dt){ if(gOn())apply(dt); return F.tick(dt); };

  function newGame(){ S.gs=(Math.random()*4294967295)>>>0; builtMapKey=''; }
  function hostStart(){ S.started=true; S.known.clear(); S.ev=[]; S.puffs=0; S.sendT=0; S.arenaKey=activeMapRows().join('\n')+'|'+((currentTheme()||{}).key||'krupt');
    V56.send({t:'st',map:activeMapName(),gs:S.gs,mode:SET.gameMode,diff:SET.diff,style:SET.heroStyle,night:!!SET.night,heroes:[state.picks[0],state.picks[1]],wx:V52.WX.kind}); }
  function hostStop(){ S.started=false; }
  function hostTick(rdt){ if(!live())return; S.sendT-=rdt; if(S.sendT>0)return; S.sendT=1/15;
    const sp=[], E=[]; state.players.forEach((p,i)=>p.nid=100+i);
    for(const e of ents){ if(!e.mesh)continue; if(!e.nid){ if(e.nseed==null)continue; e.nid=++S.eid; }
      if(!S.known.has(e.nid)){ S.known.add(e.nid); if(e.team!=='p')sp.push({id:e.nid,t:e.ntype,sd:e.nseed,mk:e.nmk||0,x:r2(e.pos.x),z:r2(e.pos.z),l:e.label||'',pe:e.persona||'',sn:e.shortName||'',pf:e.peaceful?1:0}); }
      const fl=(e.alive?1:0)|(e.anim&&e.anim.moving?2:0)|(e.mesh.visible?4:0)|(e.invuln>0?8:0)|(e.hurtT>0?16:0)|((e.dance>0||e.dancing>0)?32:0);
      E.push([e.nid,r2(e.pos.x),r2(e.pos.y),r2(e.pos.z),Math.round(e.facing*1000)/1000,fl,Math.round(e.hp),Math.round(e.maxHp),r2(e.anim&&e.anim.swing)]); }
    const P=pickups.filter(it=>it.nid).map(it=>[it.nid,r2(it.g.position.x),r2(it.g.position.y),r2(it.g.position.z),it.g.visible?1:0]);
    const J=projs.filter(p=>p.nid).map(p=>p.nid); const p1=state.players[1];
    V56.send({t:'s',h:Math.round(now()),e:E,sp,p:P,j:J,y:p1?Math.round(p1.yaw*1000)/1000:null,ev:S.ev}); S.ev=[]; S.puffs=0; }

  function clearLocal(){ for(const p of projs)scene.remove(p.m); projs.length=0; for(const it of pickups)scene.remove(it.g); pickups.length=0; removeChest(); }
  function guestStart(c){ S.guest=true; S.started=false; S.gs=c.gs>>>0; S.snaps=[]; S.q=[]; S.off=null;
    const keep={mode:SET.gameMode,pet:SET.pet,style:SET.heroStyle,diff:SET.diff,night:SET.night}; const dr=V54.DRAWS; V54.DRAWS=[];
    SET.gameMode='horde'; SET.pet=false; if(c.style)SET.heroStyle=c.style; SET.diff=c.diff; SET.night=!!c.night;
    setActiveMap(c.map); builtMapKey=''; state.nPlayers=2; state.picks[0]=c.heroes[0]; state.picks[1]=c.heroes[1];
    try{ startGame2(); } catch(err){ console.error(err); }
    V54.DRAWS=dr; SET.pet=keep.pet; SET.gameMode=c.mode;
    state.mode='sync'; S.started=true; state.players.forEach((p,i)=>{ p.nid=100+i; p.invuln=0; });
    for(const e of [...ents])if(e.team!=='p')removeEntity(e); clearLocal(); if(c.wx)V52.setWeather(c.wx); }
  function guestArena(d){ setActiveMap(d.map); builtMapKey=''; ensureArena(activeMapRows()); clearLocal(); if(d.wx)V52.setWeather(d.wx); }
  function guestStop(){ if(!S.guest)return; S.started=false; S.snaps=[]; S.q=[]; for(const e of [...ents])removeEntity(e); state.players=[]; clearLocal(); state.mode='menu'; $('#menu').classList.remove('hidden'); $('#hud').classList.add('hidden'); }

  function play(name,A){
    switch(name){
      case 'burst': F.burst(...A); break; case 'ringFx': F.ringFx(...A); break; case 'puff': F.puff(A[0],A[1]||{}); break;
      case 'floatText': F.floatText(...A); break; case 'sfx': F.sfx(...A); break; case 'shake': F.shake(...A); break; case 'screenFlash': F.screenFlash(...A); break;
      case 'bubble': if(A[0])bubble(A[0],A[1],A[2]); break;
      case 'vocal': if(A[0])F.vocal(A[0],A[1]); break; case 'playClips': if(A[0])F.playClips(A[0],A[1]); break;
      case 'animOnce': if(A[0]&&A[0].mesh)F.animOnce(A[0],A[1],A[2],A[3]); break; case 'animLoop': if(A[0]&&A[0].mesh)F.animLoop(A[0],A[1],A[2]); break;
      case 'breakProp': { const b=BREAKABLES[A[0]]; if(b)F.breakProp(b); break; }
      case 'explodeBarrel': { const b=EXPLOSIVES[A[0]]; if(b)F.explodeBarrel(b); break; }
      case 'proj': { const n=projs.length; F.spawnProj(Object.assign({},A[1],{team:'x',owner:null,dmg:0})); if(projs.length>n)projs[projs.length-1].nid=A[0]; break; }
      case 'pickup': { const it=F.spawnPickup(A[1],A[2]); if(it)it.nid=A[0]; break; }
    } }
  function onSnap(d){ if(!gOn())return; const n=now(); const o=n-d.h; if(S.off==null||o<S.off)S.off=o; else S.off+=(o-S.off)*.02;
    for(const s of d.sp||[]){ if(byId(s.id))continue; let e=null; try{ e=seeded(s.sd,()=>s.mk==='mini'?F.makeMiniBoss(s.x,s.z):s.mk==='peeter'?F.makePeeter(s.x,s.z):F.makeBot(s.t,s.x,s.z)); }catch(err){ console.error(err); } if(!e)continue;
      e.nid=s.id; e.spawnAnim=0; if(s.l){ e.label=s.l; if(e.bar)e.bar.key=''; } if(s.pe)e.persona=s.pe; if(s.sn)e.shortName=s.sn; e.peaceful=!!s.pf; ents.push(e); }
    for(const ev of d.ev||[]){ const nm=ev[0]; if(nm==='proj'||nm==='pickup'){ try{ play(nm,dec(ev[1])); }catch(err){} } else S.q.push([n+110,nm,ev[1]]); }
    const ids=new Set(d.e.map(r=>r[0])); for(const e of [...ents]){ if(e.team!=='p'&&e.nid&&!ids.has(e.nid))removeEntity(e); }
    const P=new Map((d.p||[]).map(r=>[r[0],r])); for(let i=pickups.length-1;i>=0;i--){ const it=pickups[i]; const r=P.get(it.nid); if(!r){ scene.remove(it.g); pickups.splice(i,1); continue; } it.g.position.set(r[1],r[2],r[3]); it.g.visible=!!r[4]; }
    const J=new Set(d.j||[]); for(let i=projs.length-1;i>=0;i--){ if(!J.has(projs[i].nid)){ scene.remove(projs[i].m); projs.splice(i,1); } }
    S.snaps.push({h:d.h,e:d.e,m:new Map(d.e.map(r=>[r[0],r])),y:d.y}); if(S.snaps.length>40)S.snaps.shift(); }
  function apply(dt){ const n=now();
    while(S.q.length&&S.q[0][0]<=n){ const [,nm,args]=S.q.shift(); try{ play(nm,dec(args)); }catch(err){} }
    for(const e of [...ents]){ if(e.team!=='p'&&!e.nid)removeEntity(e); }
    for(const it of pickups){ it.t+=dt; it.m.position.y=.55+Math.sin(it.t*2.5)*.15; it.m.rotation.y+=dt*1.6; }
    for(const pr of projs){ const st=pr.speed*dt; pr.pos.addScaledVector(pr.dir,st); pr.trav+=st; pr.m.position.copy(pr.pos); if(pr.trav>pr.range+2)pr.m.visible=false;
      pr.trailT=(pr.trailT||0)-dt; if(pr.trailT<=0){ pr.trailT=.05; F.puff(pr.pos,{color:pr.color,size:pr.splash?.9:.45,add:true,speed:0,rise:0,life:.3,y:pr.pos.y,spread:.05,grow:.6}); } }
    if(!S.snaps.length||S.off==null)return;
    const rt=n-S.off-110; let a=S.snaps[0],b=null; for(let i=S.snaps.length-1;i>=0;i--){ if(S.snaps[i].h<=rt){ a=S.snaps[i]; b=S.snaps[i+1]||null; break; } }
    const k=b?Math.min(1,Math.max(0,(rt-a.h)/Math.max(1,b.h-a.h))):1; const B=b||a;
    for(const row of B.e){ const e=byId(row[0]); if(!e||!e.mesh)continue; const r0=a.m.get(row[0])||row;
      e.pos.set(r0[1]+(row[1]-r0[1])*k,r0[2]+(row[2]-r0[2])*k,r0[3]+(row[3]-r0[3])*k); let df=row[4]-r0[4]; df=Math.atan2(Math.sin(df),Math.cos(df)); e.facing=r0[4]+df*k;
      const fl=row[5], al=!!(fl&1);
      if(e.alive&&!al){ e.alive=false; if(e.team!=='p')e.dying=60; if(e.bar)e.bar.sp.visible=false; }
      else if(!e.alive&&al){ e.alive=true; e.dying=0; const u=e.mesh.userData; if(u.model){ u.hold=false; u.oneShot=null; } }
      if(!al&&!e.mesh.userData.model)e.mesh.visible=!!(fl&4);
      e.anim.moving=!!(fl&2); const inv=!!(fl&8); if(e._inv&&!inv&&e.team==='p'){ e.setOpacity(1); e.mesh.visible=true; } e._inv=inv; e.invuln=inv?.3:0; if(fl&16&&!(e.hurtT>0))e.hurtT=.1; e.dancing=fl&32?.3:0; e.hp=row[6]; e.maxHp=row[7]; if(row[8]>(e.anim.swing||0)+.05)e.anim.swing=row[8]; }
    const p1=state.players[1]; if(p1&&B.y!=null&&n-S.lastYawT>800){ let d=B.y-p1.yaw; d=Math.atan2(Math.sin(d),Math.cos(d)); p1.yaw+=d*Math.min(1,dt*6); } }
  function look(dy,pitch){ if(!gOn())return; const p=state.players[1]; if(!p)return; if(dy){ p.yaw+=dy; S.lastYawT=now(); } p.pitch=pitch; }
  function msg(d){ if(d.t==='st')guestStart(d); else if(d.t==='s')onSnap(d); else if(d.t==='ar'&&gOn())guestArena(d); }
  return {S,newGame,hostStart,hostStop,hostTick,msg,guestStop,look,gOn,live};
})();
