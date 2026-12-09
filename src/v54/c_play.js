  /* ---------- bossitrikid ---------- */
  const TR={rings:[],strikes:[],hint:{}};
  const BOSSTR={krupt:['bones','ring'],linn:['ring','charge'],farm:['charge','summon:rott:5'],kosmos:['laser','pull'],piraat:['tentacle','ring'],volur:['bolts','teleport'],tallinn:['summon:roomaja:6','ring']};
  const TRMSG={ring:['LÖÖKLAINE!','hüppa sellest üle'],bones:['KONDISADU!','mine punasest ringist välja'],tentacle:['KOMBITSAD!','mine punasest ringist välja'],laser:['LASER!','mine punasest ringist välja'],bolts:['VÄLGULOITS!','mine punasest ringist välja'],charge:['TORMAB!','hüppa eest ära'],pull:['TÕMBEKIIR!','jookse eemale'],teleport:['HOPSTI!','ta ilmub su kõrvale'],summon:['ABIVÄGI!','boss kutsus sõbrad']};
  const hurt=(p,amt)=>damage(p,Math.round(amt*(SET.diff<.5?.15:SET.diff)),null,true);
  function addRing(x,z,col){ const g=new THREE.Group(); const a=new THREE.Mesh(new THREE.RingGeometry(.9,1,72),new THREE.MeshBasicMaterial({color:col,transparent:true,opacity:.95,side:THREE.DoubleSide,depthWrite:false})); a.rotation.x=-Math.PI/2; a.position.y=.08;
    const b=new THREE.Mesh(new THREE.CylinderGeometry(1,1,.55,72,1,true),new THREE.MeshBasicMaterial({color:col,transparent:true,opacity:.4,side:THREE.DoubleSide,depthWrite:false,blending:THREE.AdditiveBlending})); b.position.y=.3; g.add(a,b); g.position.set(x,0,z); scene.add(g); TR.rings.push({g,b,x,z,r:1.2,hit:new Set()}); sfx('boom'); shake(.4); }
  function addStrike(x,z,kind,delay){ warnFx(V3(x,.06,z),2.3,0xff3b3b,delay); TR.strikes.push({x,z,kind,t:delay}); }
  function erupt(s){ const at=V3(s.x,0,s.z); let m=null; const mk=(geo,col,em)=>new THREE.Mesh(geo,new THREE.MeshStandardMaterial({color:col,emissive:em||0,emissiveIntensity:em?1.6:0,roughness:.6}));
    if(s.kind==='tentacle'){ m=new THREE.Group(); const t=mk(new THREE.CylinderGeometry(.28,.75,5.4,10),0x7a3fa0); t.position.y=2.7; const tip=mk(new THREE.SphereGeometry(.36,10,8),0xb06bd8); tip.position.y=5.5; m.add(t,tip); for(let i=0;i<6;i++){ const d=mk(new THREE.SphereGeometry(.13,6,5),0xf2b8e0); d.position.set(.45-i*.03,1+i*.7,.3); m.add(d); } puff(at,{color:0x3fa9d8,size:1.6,n:8,speed:2.2,rise:1.5,life:.6,y:.4}); }
    else if(s.kind==='bones'){ m=new THREE.Group(); for(let i=0;i<5;i++){ const c=mk(new THREE.ConeGeometry(.28,rand(1.8,3.2),6),0xe8e2d0); c.position.set(rand(-1.2,1.2),1.2,rand(-1.2,1.2)); c.rotation.set(rand(-.25,.25),0,rand(-.25,.25)); m.add(c); } }
    else if(s.kind==='laser'){ m=mk(new THREE.CylinderGeometry(1.1,1.1,26,16,1,true),0x59e0ff,0x59e0ff); m.position.y=13; m.material.transparent=true; m.material.opacity=.75; m.material.side=THREE.DoubleSide; }
    else if(s.kind==='bolts'){ V52.bolt(at,0xc59bff); }
    if(m){ if(s.kind!=='laser')m.position.copy(at); scene.add(m); if(s.kind==='laser')m.position.set(s.x,13,s.z); s.m=m; s.life=.75; m.traverse(o=>{ if(o.isMesh)o.castShadow=true; }); }
    ringFx(at,2.6,0xff8a3c); burst(V3(s.x,.6,s.z),12,0xffe0b0,.14,8); shake(.3); sfx('smash');
    for(const p of state.players){ if(p.alive&&Math.hypot(p.pos.x-s.x,p.pos.z-s.z)<2.3+p.radius*.5){ hurt(p,420); p.vy=Math.max(p.vy||0,9); p.onGround=false; } } }
  function bossTrick(e){ const T=currentTheme(); const list=BOSSTR[T?T.key:'krupt']||BOSSTR.krupt; const [k,a1,a2]=pick(list).split(':'); const tg=state.players.filter(p=>p.alive); if(!tg.length)return; const p=pick(tg);
    if(!TR.hint[k]){ TR.hint[k]=1; showMsg(TRMSG[k][0],TRMSG[k][1],2.2); } else floatText(V3(e.pos.x,e.height+1,e.pos.z),TRMSG[k][0],'big');
    if(k==='ring'){ addRing(e.pos.x,e.pos.z,T&&T.key==='piraat'?0x4fc3ff:0xffb347); if(e.phase>=2)setTimeout(()=>{ if(e.alive&&state.mode==='play')addRing(e.pos.x,e.pos.z,0xff6b6b); },900); }
    else if(k==='bones'||k==='tentacle'||k==='laser'||k==='bolts'){ for(const q of tg)addStrike(q.pos.x,q.pos.z,k,1.15); const n=e.phase>=2?5:3; for(let i=0;i<n;i++)addStrike(p.pos.x+rand(-7,7),p.pos.z+rand(-7,7),k,1.3+i*.25); }
    else if(k==='summon'){ for(let i=0;i<+a2;i++){ const a=i/+a2*6.283, x=e.pos.x+Math.sin(a)*3, z=e.pos.z+Math.cos(a)*3; if(blockedMove(x,z,.6))continue; ringFx(V3(x,0,z),2,0xff4fa3); ents.push(makeBot(a1,x,z)); } sfx('wave'); }
    else if(k==='charge'){ const d=V3(p.pos.x-e.pos.x,0,p.pos.z-e.pos.z).normalize(); e.stun=Math.max(e.stun,.75); e.v54c={w:.7,t:.95,d,hit:new Set()}; warnFx(V3(e.pos.x+d.x*5,.06,e.pos.z+d.z*5),1.6,0xff3b3b,.7); warnFx(V3(e.pos.x+d.x*10,.06,e.pos.z+d.z*10),1.6,0xff3b3b,.7); }
    else if(k==='pull'){ e.v54p=1.7; sfx('super'); }
    else if(k==='teleport'){ puff(e.pos,{color:0xb06bff,size:2.4,n:10,add:true,speed:2,life:.5,y:1.5}); for(let i=0;i<14;i++){ const a=rand(0,6.283), x=p.pos.x+Math.sin(a)*6, z=p.pos.z+Math.cos(a)*6; if(!blockedMove(x,z,e.radius+.3)&&Math.abs(x)<ARENA-3&&Math.abs(z)<ARENA-3){ e.pos.set(x,0,z); break; } }
      puff(e.pos,{color:0xb06bff,size:2.4,n:10,add:true,speed:2,life:.5,y:1.5}); ringFx(e.pos,3,0xb06bff); sfx('woosh'); addStrike(p.pos.x,p.pos.z,'bolts',1.2); } }
  function updateTricks(dt){ for(const e of ents){ if(e.type!=='kuningas'||!e.alive||e.team!=='e'||e.spawnAnim>0)continue;
      if(e.v54c){ const c=e.v54c; if(c.w>0){ c.w-=dt; e.stun=Math.max(e.stun,.1); e.facing=Math.atan2(c.d.x,c.d.z); } else { c.t-=dt; e.stun=Math.max(e.stun,.1); const ox=e.pos.x,oz=e.pos.z; e.pos.addScaledVector(c.d,17*dt); resolve(e.pos,e.radius); e.anim.moving=true; if(Math.random()<.5)puff(e.pos,{color:0xb8a488,size:1.4,speed:1,life:.5,y:.3});
          for(const p of state.players){ if(p.alive&&!c.hit.has(p)&&Math.hypot(p.pos.x-e.pos.x,p.pos.z-e.pos.z)<e.radius+p.radius+.5&&p.pos.y<e.height*.7){ c.hit.add(p); hurt(p,480); p.kb.set(c.d.x*14,0,c.d.z*14); p.vy=7; p.onGround=false; } }
          hitBreakablesRadius(e.pos.x,e.pos.z,e.radius+.6,true); if(c.t<=0||Math.hypot(e.pos.x-ox,e.pos.z-oz)<17*dt*.3)e.v54c=null; } continue; }
      if(e.v54p>0){ e.v54p-=dt; e.stun=Math.max(e.stun,.1); for(const p of state.players){ if(!p.alive)continue; const dx=e.pos.x-p.pos.x,dz=e.pos.z-p.pos.z,d=Math.hypot(dx,dz); if(d>2.5&&d<26){ p.pos.x+=dx/d*6.5*dt; p.pos.z+=dz/d*6.5*dt; resolve(p.pos,p.radius); if(Math.random()<.4)puff(V3(p.pos.x+dx*rand(0,1),1.2,p.pos.z+dz*rand(0,1)),{color:0x59e0ff,size:.6,add:true,speed:0,life:.3,y:1.2}); } }
        if(e.v54p<=0)addRing(e.pos.x,e.pos.z,0x59e0ff); continue; }
      if(e.dance>0||e.locked>0||e.slip)continue; e.v54t=(e.v54t===undefined?5:e.v54t)-dt; if(e.v54t<=0){ e.v54t=(e.phase>=3?4.2:6.5)+rand(0,2); bossTrick(e); } }
    for(let i=TR.rings.length-1;i>=0;i--){ const r=TR.rings[i]; r.r+=8.5*dt; r.g.scale.set(r.r,1,r.r); const k=r.r/30; r.b.material.opacity=.4*(1-k); r.g.children[0].material.opacity=.95*(1-k*k);
      for(const p of state.players){ if(!p.alive||r.hit.has(p))continue; const d=Math.hypot(p.pos.x-r.x,p.pos.z-r.z); if(Math.abs(d-r.r)<.65){ r.hit.add(p); if(p.pos.y<.75){ hurt(p,380); p.kb.set((p.pos.x-r.x)/(d||1)*8,0,(p.pos.z-r.z)/(d||1)*8); p.vy=6; p.onGround=false; } else { floatText(V3(p.pos.x,p.pos.y+3,p.pos.z),'ÜLE!','big'); state.score+=25; sfx('ready'); } } }
      if(r.r>30){ scene.remove(r.g); TR.rings.splice(i,1); } }
    for(let i=TR.strikes.length-1;i>=0;i--){ const s=TR.strikes[i]; if(s.m){ s.life-=dt; const k=clamp(s.life/.75,0,1); if(s.kind==='laser'){ s.m.scale.set(k,1,k); } else { const up=Math.min(1,(1-k)*5); s.m.scale.set(1,up*(k<.3?k/.3:1)+.01,1); } if(s.life<=0){ scene.remove(s.m); TR.strikes.splice(i,1); } continue; }
      s.t-=dt; if(s.t<=0){ erupt(s); if(!s.m)TR.strikes.splice(i,1); } } }
  function clearTricks(){ for(const r of TR.rings)scene.remove(r.g); TR.rings.length=0; for(const s of TR.strikes)if(s.m)scene.remove(s.m); TR.strikes.length=0; }

  /* ---------- sõidukid ---------- */
  const RIDES={krupt:['h_coffin','KIRSTUKELK',.45,0],linn:['c_taxi','TAKSO',.93,-Math.PI/2],farm:['f_tractor','TRAKTOR',.62,-Math.PI/2],kosmos:['s_pod','KOSMOSEKAPSEL',.3,0],piraat:['p_boat','PAAT',.35,0],volur:['v_cauldron','LENDAV PADA',.5,0]};
  const RIDES2={krupt:['r_kelk',3.4,0],linn:['r_takso',3.7,0],farm:['r_traktor',3.3,0],kosmos:['r_kapsel',3.3,.35],piraat:['r_paat',3.6,0],volur:['r_pada',2.9,.55]};
  const RD={spot:null,wave:0};
  function rideParts(m){ const P={wheels:[],glow:[],spin:[],flame:[],bubbles:[],wings:[],helm:[],blink:[]}; m.traverse(o=>{ const n=o.name||''; if(/^wheel/.test(n))P.wheels.push(o); else if(/^wing/.test(n))P.wings.push(o); else if(P[n])P[n].push(o);
      if(o.isMesh&&/glow|flame|bubbles|blink/.test(n)){ o.material=o.material.clone(); o.castShadow=false; } });
    for(const w of P.wheels){ const b=new THREE.Box3().setFromObject(w); w.userData.r=Math.max(.05,(b.max.y-b.min.y)/2); } return P; }
  function rideModel(){ const T=currentTheme(); const key=T?T.key:'krupt'; const Q=RIDES2[key];
    if(Q&&GLTF[Q[0]]){ const m=GLTF[Q[0]].scene.clone(); m.traverse(o=>{ if(o.isMesh){ o.castShadow=true; o.receiveShadow=true; } }); m.updateMatrixWorld(true);
      const body=m.getObjectByName('body')||m, seatO=m.getObjectByName('seat'); const bb=new THREE.Box3().setFromObject(body), sa=new THREE.Box3().setFromObject(m).getSize(V3()); const k=Q[1]/Math.max(sa.z,1);
      const g=new THREE.Group(); g.add(m); m.scale.setScalar(k); const lift=Q[2]; m.position.y=-Math.min(0,bb.min.y)*k+lift; if(seatO){ m.position.x=-seatO.position.x*k; m.position.z=-seatO.position.z*k; } const P=rideParts(m); for(const w of P.wheels)w.userData.r*=k;
      const seat=(seatO?seatO.position.y:bb.max.y*.5)*k+lift; const w=new THREE.Group(); w.add(g); return {m:w,seat,name:(RIDES[key]||RIDES.krupt)[1],P,hover:lift,inner:m,spd:0,lx:null,lz:null}; }
    const R=RIDES[key]; if(!R||!GLTF[R[0]])return null; const m=GLTF[R[0]].scene.clone(); m.traverse(o=>{ if(o.isMesh)o.castShadow=true; }); const g=new THREE.Group(); g.add(m);
    const b=new THREE.Box3().setFromObject(m), s=b.getSize(V3()), c=b.getCenter(V3()); const k=3.1/Math.max(s.x,s.z,1.9*s.y/1.9); m.scale.setScalar(k); m.position.set(-c.x*k,-b.min.y*k,-c.z*k); m.rotation.y=0; const w=new THREE.Group(); w.add(g); g.rotation.y=R[3]; return {m:w,seat:s.y*k*R[2],name:R[1]}; }
  function animRide(R,dt,moving,speed){ const P=R.P; if(!P)return; const t=state.time;
    for(const w of P.wheels)w.rotation.x+=speed*dt/(w.userData.r||.4);
    for(const o of P.spin)o.rotation.y+=dt*(2+speed*.4);
    for(const o of P.helm)o.rotation.x=Math.sin(t*1.7)*.5;
    for(const o of P.bubbles)o.rotation.y+=dt*1.5;
    for(const o of P.flame){ const f=1+Math.sin(t*23)*.12+(moving?.25:0); o.scale.set(1,f,1); }
    for(const o of P.glow)o.traverse(q=>{ if(q.isMesh&&q.material.emissive)q.material.emissiveIntensity=1.2+Math.sin(t*5)*.6+(moving?.6:0); });
    for(const o of P.blink)o.visible=Math.floor(t*2.5)%2===0;
    for(const o of P.wings)o.rotation.x=(o.name==='wingL'?1:-1)*Math.sin(t*(moving?11:5))*.45;
    if(R.hover&&R.inner){ R.inner.rotation.z=Math.sin(t*2.1)*.04; R.inner.rotation.x=(moving?-.06:0)+Math.sin(t*1.7)*.03; } }
  function spawnRide(){ if(RD.spot||SET.rides===false)return; const R=rideModel(); if(!R)return; const {x,z}=randomFloorSpot(); R.x=x; R.z=z; R.t=0; R.m.position.set(x,0,z); scene.add(R.m); RD.spot=R; ringFx(V3(x,0,z),3,0xffd23f); showMsg('',R.name+' ILMUS – jookse sisse!',1.8); }
  function endRide(p,quiet){ const r=p.ride; if(!r)return; p.ride=null; scene.remove(r.m); const root=p.mesh.children[0]; if(root)root.position.y=0; if(!quiet){ burst(V3(p.pos.x,1,p.pos.z),18,0xffd23f,.2,9); puff(p.pos,{color:0xcfc6b4,size:2,n:8,speed:2,life:.7,y:.8}); sfx('smash'); floatText(V3(p.pos.x,3,p.pos.z),'SÕIT LÄBI','');} }
  function updateRides(dt){ const S=RD.spot; if(S){ S.t+=dt; S.m.rotation.y+=dt*.8; animRide(S,dt,false,2); S.m.position.y=.25+Math.sin(S.t*3)*.15; if(Math.floor(S.t/1.3)!==Math.floor((S.t-dt)/1.3))ringFx(V3(S.x,0,S.z),2.4,0xffd23f);
      for(const p of state.players){ if(p.alive&&!p.ride&&Math.hypot(p.pos.x-S.x,p.pos.z-S.z)<2){ S.m.rotation.y=0; S.m.position.y=0; p.ride={m:S.m,seat:S.seat,t:15,hit:new Map(),P:S.P,hover:S.hover,inner:S.inner,spd:0,lx:null,lz:null}; RD.spot=null; sfx('super'); showMsg('',S.name+'! sõida vastastest üle',1.6); break; } } }
    for(const p of state.players){ const r=p.ride; if(!r)continue; if(!p.alive){ endRide(p); continue; } r.t-=dt; const sp=r.lx==null?0:Math.hypot(p.pos.x-r.lx,p.pos.z-r.lz)/Math.max(dt,1e-4); r.lx=p.pos.x; r.lz=p.pos.z; r.spd+=(sp-r.spd)*Math.min(1,dt*10); animRide(r,dt,p.anim.moving,r.spd); r.m.position.set(p.pos.x,p.pos.y,p.pos.z); r.m.rotation.y=p.facing; r.m.visible=r.t>3||Math.floor(r.t*8)%2===0; const root=p.mesh.children[0]; if(root)root.position.y=r.seat;
      if(p.anim.moving&&Math.random()<.5)puff(V3(p.pos.x-Math.sin(p.facing)*1.6,.4,p.pos.z-Math.cos(p.facing)*1.6),{color:0x9a9488,size:.9,speed:.6,rise:.8,life:.6,y:.4,opacity:.5});
      for(const e of foes('p')){ if(e.peaceful)continue; const d=Math.hypot(e.pos.x-p.pos.x,e.pos.z-p.pos.z); if(d<e.radius+2&&state.time-(r.hit.get(e)||-9)>.4){ r.hit.set(e,state.time); damage(e,480,p,true); e.kb.set((e.pos.x-p.pos.x)/(d||1)*13,0,(e.pos.z-p.pos.z)/(d||1)*13); e.stun=Math.max(e.stun||0,.5); if(Math.random()<.4)floatText(V3(e.pos.x,e.height+.4,e.pos.z),pick(['TÜÜT!','PLÄRTS!','EEST ÄRA!']),''); } }
      hitBreakablesRadius(p.pos.x,p.pos.z,1.9,true); if(r.t<=0)endRide(p); } }
  function clearRides(){ if(RD.spot){ scene.remove(RD.spot.m); RD.spot=null; } for(const p of state.players)endRide(p,true); }

  /* ---------- seiklus ja mägi ---------- */
  const ST={i:0,start:0,done:false,t:0}; const stages=()=>['Krüpt','Farm','Linn','Piraadisaar','Võlurikool','Kosmos'].filter(n=>PRESETS[n]);
  const isStory=()=>SET.gameMode==='story', isHill=()=>SET.gameMode==='hill';
  function advance(){ const L=stages(); ST.done=false; ST.t=0; BANK.story=Math.max(BANK.story||0,ST.i+1); BANK.coins+=20; saveBank();
    if(ST.i+1>=L.length){ BANK.coins+=100; saveBank(); comicShow('end',()=>{ $('#over b.big').textContent='MAAILM PÄÄSTETUD!'; showMsg('VÕIT!','kõik areenid läbitud · +100 münti',3); sfx('super'); gameOver(); }); return; }
    ST.i++; snowClear(); clearTricks(); clearRides(); for(const e of [...ents])if(e.team!=='p')removeEntity(e); for(const p of projs)scene.remove(p.m); projs.length=0; for(const it of pickups)scene.remove(it.g); pickups.length=0; removeChest();
    setActiveMap(L[ST.i]); ensureArena(activeMapRows()); state.players.forEach((p,i)=>{ p.pos.set(SPAWN_P[i][0],0,SPAWN_P[i][1]); p.kb.set(0,0,0); p.vy=0; p.hp=p.maxHp; if(!p.alive)p.respawn=.05; p.invuln=2.5; p.refYaw=undefined; });
    state.wave=0; state.waveState='break'; state.timer=3.5; state.queue=[]; $('#wave').textContent='VALMISTU'; showMsg(L[ST.i].toUpperCase(),'areen '+(ST.i+1)+' / '+L.length+' · +20 münti',2.6); sfx('wave'); comicShow(L[ST.i]); }
  const HILL={m:null,x:0,z:0,t:0,acc:0,pts:0};
  function hillMove(){ const {x,z}=randomFloorSpot(); HILL.x=x; HILL.z=z; HILL.t=24; HILL.m.position.set(x,0,z); ringFx(V3(x,0,z),5,0xffd60a); }
  function hillStart(){ const g=new THREE.Group(); const d=new THREE.Mesh(new THREE.CircleGeometry(3.6,48),new THREE.MeshBasicMaterial({color:0xffd60a,transparent:true,opacity:.28,depthWrite:false})); d.rotation.x=-Math.PI/2; d.position.y=.07;
    const w=new THREE.Mesh(new THREE.CylinderGeometry(3.6,3.6,3.5,48,1,true),new THREE.MeshBasicMaterial({color:0xffd60a,transparent:true,opacity:.16,side:THREE.DoubleSide,depthWrite:false,blending:THREE.AdditiveBlending})); w.position.y=1.75; g.add(d,w); scene.add(g); HILL.m=g; HILL.pts=0; HILL.acc=0; hillMove(); }
  function hillEnd(){ if(HILL.m){ scene.remove(HILL.m); HILL.m=null; } const s=$('#hillSub'); if(s)s.remove(); }
  function updateHill(dt){ if(!HILL.m)return; HILL.t-=dt; if(HILL.t<=0){ hillMove(); showMsg('','MÄGI LIIKUS – otsi kollane ring',1.6); } HILL.m.children[1].material.opacity=.12+Math.sin(state.time*4)*.05;
    const on=state.players.some(p=>p.alive&&Math.hypot(p.pos.x-HILL.x,p.pos.z-HILL.z)<3.6); if(on){ HILL.acc+=dt; if(HILL.acc>=1){ HILL.acc-=1; HILL.pts++; state.score+=15; if(HILL.pts%5===0)state.coins=(state.coins||0)+1; floatText(V3(HILL.x,2.6,HILL.z),'+15',HILL.pts%5===0?'big':''); } }
    let s=$('#hillSub'); if(!s){ s=document.createElement('div'); s.id='hillSub'; $('#top').appendChild(s); } s.textContent='Mäel '+HILL.pts+' s'; }

  /* ---------- lumekiht ---------- */
  const SNOW={d:0,m:null,said:false,H:[],geo:null,mat:null};
  function snowClear(){ SNOW.d=0; SNOW.said=false; if(SNOW.m){ scene.remove(SNOW.m); SNOW.m.geometry.dispose(); SNOW.m=null; } for(const h of SNOW.H)scene.remove(h.m); SNOW.H.length=0; }
  /* lumi koguneb hangedesse: hang kasvab saju ajal, sees sumpamine on aeglane, läbi käies tallub rada sisse */
  function heapGeo(){ const g=new THREE.IcosahedronGeometry(1,3), a=g.attributes.position; for(let i=0;i<a.count;i++){ const x=a.getX(i), y=a.getY(i), z=a.getZ(i), n=1+.13*Math.sin(x*3.1+z*2.3)+.09*Math.sin(z*5.3-x*4.1+y*2); a.setXYZ(i,x*n,Math.max(0,y)*n,z*n); } g.computeVertexNormals(); return g; }
  function snowHeaps(){ const cells=[]; MAP.forEach((row,r)=>[...row].forEach((ch,c)=>{ if(ch!=='#'&&ch!=='H')cells.push([tileX(c),tileZ(r)]); })); if(!cells.length)return; const n=clamp(Math.round(cells.length/6),8,26);
    SNOW.geo=SNOW.geo||heapGeo(); SNOW.mat=SNOW.mat||new THREE.MeshStandardMaterial({color:0xf3f7ff,roughness:.92,flatShading:true});
    for(let t=0;t<n*10&&SNOW.H.length<n;t++){ const [cx,cz]=cells[(Math.random()*cells.length)|0], x=cx+rand(-1.5,1.5), z=cz+rand(-1.5,1.5), r=rand(1.2,2.1); if(blockedMove(x,z,.7))continue;
      if(SNOW.H.some(h=>Math.hypot(h.x-x,h.z-z)<h.r+r+1))continue; if(state.players.some(p=>Math.hypot(p.pos.x-x,p.pos.z-z)<3.2))continue;
      const m=new THREE.Group(); for(let i=0;i<3;i++){ const b=new THREE.Mesh(SNOW.geo,SNOW.mat), s=i?rand(.45,.7):1, a=rand(0,6.28), d=i?rand(.5,.85):0; b.position.set(Math.cos(a)*d,0,Math.sin(a)*d); b.scale.set(s,s*rand(.75,1.05),s); b.rotation.y=rand(0,6.28); b.castShadow=b.receiveShadow=true; m.add(b); }
      m.position.set(x,0,z); m.visible=false; scene.add(m); SNOW.H.push({x,z,r,h:0,k:rand(.7,1.3),m}); } }
  function heapAt(x,z){ let best=null,s=0; for(const h of SNOW.H){ if(h.h<.1)continue; const d=Math.hypot(x-h.x,z-h.z); if(d<h.r){ const v=h.h*(1-.45*d/h.r); if(v>s){ s=v; best=h; } } } heapAt.h=best; return s; }
  function updateSnow(dt){ const on=V52.WX.kind==='snow'; SNOW.d=clamp(SNOW.d+(on?dt/60:-dt/25),0,1);
    if(on&&!SNOW.H.length&&state.mode==='play')snowHeaps();
    for(const h of SNOW.H){ h.h=clamp(h.h+(on?dt/50*h.k:-dt/12),0,1); h.m.visible=h.h>.03; const s=h.r*(.6+.4*h.h); h.m.scale.set(s,h.r*.85*h.h+.001,s); }
    if(!on&&SNOW.H.length&&SNOW.H.every(h=>h.h<=0)){ for(const h of SNOW.H)scene.remove(h.m); SNOW.H.length=0; }
    if(SNOW.d<=0){ if(SNOW.m)SNOW.m.visible=false; for(const e of ents)e.v54q=null; return; }
    if(!SNOW.m){ const g=new THREE.PlaneGeometry(ARENA*2+50,ARENA*2+50); g.rotateX(-Math.PI/2); SNOW.m=new THREE.Mesh(g,new THREE.MeshStandardMaterial({color:0xf4f8ff,roughness:.95,transparent:true,opacity:0,depthWrite:false})); SNOW.m.receiveShadow=true; SNOW.m.renderOrder=2; scene.add(SNOW.m); }
    SNOW.m.visible=true; SNOW.m.material.opacity=Math.min(.88,SNOW.d*1.25); SNOW.m.position.y=.03+SNOW.d*.06;
    if(!SNOW.said&&SNOW.H.some(h=>h.h>.45)){ SNOW.said=true; showMsg('','LUMI KOGUNEB HANGEDESSE – hanges sumpad aeglaselt, hüppa üle või tallu rada sisse',2.6); }
    for(const e of ents){ if(e.team!=='e'||!e.alive||e.fly!==undefined){ continue; } const hs=heapAt(e.pos.x,e.pos.z), k=.12*SNOW.d+.5*hs, q=e.v54q||(e.v54q=V3().copy(e.pos)); const dx=e.pos.x-q.x, dz=e.pos.z-q.z; if(dx*dx+dz*dz<9){ e.pos.x-=dx*k; e.pos.z-=dz*k; } q.copy(e.pos);
      if(e.anim.moving&&hs>.1){ heapAt.h.h=Math.max(.05,heapAt.h.h-dt*.05); if(Math.random()<dt*7)puff(e.pos,{color:0xffffff,size:.7,speed:1.1,rise:.9,life:.45,y:.3,opacity:.8}); } }
    for(const p of state.players){ if(!p.alive||!p.anim.moving||p.onGround===false)continue; const hs=heapAt(p.pos.x,p.pos.z); if(hs>.1){ heapAt.h.h=Math.max(.05,heapAt.h.h-dt*(p.ride?1.3:.11)); if(Math.random()<dt*(p.ride?40:16))puff(p.pos,{color:0xffffff,size:p.ride?1.1:.8,n:2,speed:p.ride?2.4:1.3,rise:1,life:.5,y:p.pos.y+.25,opacity:.85}); }
      else if(SNOW.d>.3&&Math.random()<dt*6)puff(p.pos,{color:0xffffff,size:.5,speed:.8,rise:.7,life:.35,y:p.pos.y+.15,opacity:.6}); } }
  /* ---------- hookid ---------- */
  function face(cam){ for(const q of V52.pets){ if(q.paper&&q.m.visible)q.m.rotation.y=Math.atan2(cam.position.x-q.pos.x,cam.position.z-q.pos.z); } }
  function onKill(e,src){ if(e.team!=='e'||e.peaceful)return; const n=e.bot&&e.bot.name; if(n){ BANK.st[n]=(BANK.st[n]||0)+1; WAL.dirty=true; } if(isStory()&&e.type==='kuningas'&&e.label!=='LUUPRINTS')ST.done=true; }
  function preStart(){ $('#over b.big').textContent='MÄNG LÄBI'; if(isStory()){ const L=stages(); ST.i=clamp(ST.start,0,L.length-1); ST.done=false; ST.t=0; setActiveMap(L[ST.i]); } }
  function reset(){ WAL.last=0; snowClear(); clearTricks(); clearRides(); hillEnd(); TR.hint={}; RD.wave=0; for(const p of state.players){ attachHat(p); for(const m of p.mats)m.envMapIntensity=.45; } starsReset(); if(isHill())hillStart(); if(isStory())comicShow(stages()[ST.i],null,true); if(isStory())setTimeout(()=>{ if(state.mode==='play')showMsg(stages()[ST.i].toUpperCase(),'areen '+(ST.i+1)+' / '+stages().length+' · boss tuleb 3. lainega',2.6); },300); }
  function leave(){ comicClose(true); starsLeave(); snowClear(); clearTricks(); clearRides(); hillEnd(); if(WAL.dirty)saveBank(); menuRefresh(); }
  function update(dt,rdt){ LOOK.time.value+=rdt; if(state.mode!=='play'){ if(WAL.dirty)saveBank(); return; }
    const c=state.coins||0; if(c>WAL.last){ BANK.coins+=c-WAL.last; WAL.dirty=true; } WAL.last=c; WAL.t+=rdt; if(WAL.dirty&&WAL.t>4){ WAL.t=0; saveBank(); }
    comicTick(rdt); starsTick(dt,rdt);
    if(V52.PICK.on||CM.on)return;
    for(const e of ents){ if(e.skin&&e.skin.drawn&&!e.v54l){ e.v54l=true; if(!e.label){ e.label=e.skin.name; if(e.bar)e.bar.key=''; } } }
    updateTricks(dt); updateRides(dt); for(const e of ents){ const sp=e.mesh&&e.mesh.userData.spin; if(sp&&sp.length)for(const o of sp)o.rotation.y+=dt*1.3; } updateSnow(dt); for(const p of state.players)trail(p,dt);
    if(state.wave!==RD.wave){ RD.wave=state.wave; if(state.wave>=2&&SET.gameMode!=='duel'&&Math.random()<.65)setTimeout(()=>{ if(state.mode==='play')spawnRide(); },2500); }
    if(isHill())updateHill(dt);
    if(isStory()&&ST.done&&state.waveState==='break'){ state.timer=Math.max(state.timer,4); if(!V52.picking&&!(V52.PICK.delay>0)){ ST.t+=rdt; if(ST.t>1)advance(); } } }
  const spdMul=p=>p.ride?1.75:(p.onGround===false?1:1-.12*SNOW.d-.5*heapAt(p.pos.x,p.pos.z));
  const bossWave=n=>isStory()?n===3:n%5===0;

  /* ---------- menüü ---------- */
  const MODEHINT={duel:'Duell: vastased tulevad ükshaaval, igaühel nimi, iseloom ja suu.',horde:'Möll: kamp korraga, lained lähevad järjest suuremaks.',story:'Seiklus: kuus areeni järjest, igas kolm lainet ja boss.',hill:'Mägi: seisa kollases ringis ja kogu punkte – ring liigub.'};
  function menuRefresh(){ const el=$('#bankCoins'); if(el)el.textContent=BANK.coins; const bs=$('#bankStars'); if(bs)bs.textContent=BANK.stars||0; const sm=$('#storyMap'); if(!sm)return; const story=isStory(); sm.style.display=story?'':'none'; const ar=$('#arenaSeg'); if(ar&&ar.parentElement)ar.parentElement.style.display=story?'none':''; $('#modeHint').textContent=MODEHINT[SET.gameMode]||MODEHINT.horde;
    if(story){ const L=stages(), un=Math.min(BANK.story||0,L.length-1); ST.start=clamp(ST.start,0,un); sm.innerHTML=L.map((n,i)=>`<button class="sn${i<(BANK.story||0)?' done':''}${i===ST.start?' on':''}" data-i="${i}"${i>un?' disabled':''}><i>${i+1}</i><span></span></button>`).join('<em></em>'); sm.querySelectorAll('.sn span').forEach((s,i)=>{ s.textContent=L[i]; });
      sm.querySelectorAll('.sn').forEach(b=>b.addEventListener('click',()=>{ ST.start=+b.dataset.i; menuRefresh(); })); } }
  function initUI(){ buildOverlays(); const seg=$('#modeSeg'); for(const [m,t] of [['story','SEIKLUS'],['hill','MÄGI']]){ const b=document.createElement('button'); b.dataset.m=m; b.textContent=t; b.classList.toggle('on',SET.gameMode===m); b.addEventListener('click',()=>{ SET.gameMode=m; saveSettings(); seg.querySelectorAll('button').forEach(x=>x.classList.toggle('on',x===b)); }); seg.appendChild(b); }
    seg.addEventListener('click',()=>setTimeout(menuRefresh,0));
    const sm=document.createElement('div'); sm.id='storyMap'; sm.style.display='none'; const ar=$('#arenaSeg').parentElement; ar.parentElement.insertBefore(sm,ar);
    const row=document.createElement('div'); row.className='row2 v54btns'; row.innerHTML='<button class="btn2 acc" id="oDraw">Joonista oma tegelane</button><button class="btn2" id="oShop">Pood</button><button class="btn2" id="oAlbum">Kleepsud</button><span class="mapname">Mündid: <b id="bankCoins">0</b> · Tähed: <i class="st">★</i> <b id="bankStars">0</b></span>';
    const st=$('#start'); st.parentElement.insertBefore(row,st.nextSibling);
    $('#oDraw').addEventListener('click',()=>{ dbGallery(); $('#drawOv').classList.add('show'); }); $('#oShop').addEventListener('click',()=>{ renderShop(); $('#shopOv').classList.add('show'); }); $('#oAlbum').addEventListener('click',()=>{ renderAlbum(); $('#albumOv').classList.add('show'); });
    const g=document.querySelector('.setgrid'); if(g){ g.insertAdjacentHTML('beforeend','<label>Sõidukid (takso, traktor, paat…)</label><input type="checkbox" id="sRides"><span></span>'); $('#sRides').checked=SET.rides!==false; $('#sRides').addEventListener('change',e=>{ SET.rides=e.target.checked; saveSettings(); }); }
    $('#again').addEventListener('click',()=>setTimeout(menuRefresh,0)); starsInit(); comicInit(); menuRefresh(); }
