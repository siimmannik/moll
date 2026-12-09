/* ================= v52: kombo, kondiplahvatus, võimekaardid, muusika, ilm, lemmikloom ================= */
const V52=(()=>{
  const PL=()=>state.players;
  /* ---------- KOMBO + TAPUSEERIA ---------- */
  const CB={n:0,t:0,best:0,streak:0,streakT:0};
  const TIERS=[[50,'JUMALIK MÖLL!!!','#ff4fa3'],[30,'ÜLIMÖLL!!','#ff7a1a'],[20,'MEGA!','#ffd23f'],[10,'SUPER!','#3fc9ff'],[5,'HEA!','#5ee06b']];
  const STREAK=['','','KAKSIK!','KOLMIK!','NELIK!','VIISIK!'];
  function comboHit(){ CB.n++; CB.t=2.4; if(CB.n>CB.best)CB.best=CB.n; state.score+=Math.min(CB.n,40);
    const el=$('#combo'); if(!el)return; el.querySelector('b').textContent=CB.n+'×'; const tier=TIERS.find(t=>CB.n>=t[0]);
    el.querySelector('span').textContent=tier?tier[1]:'KOMBO'; el.style.setProperty('--cc',tier?tier[2]:'#fff'); el.classList.add('show'); el.classList.remove('pop'); void el.offsetWidth; el.classList.add('pop');
    if(TIERS.some(t=>t[0]===CB.n)){ const t=TIERS.find(t=>t[0]===CB.n); state.score+=CB.n*10; sfx('super'); for(const p of PL())if(p.alive){ ringFx(p.pos,4,parseInt(t[2].slice(1),16)); puff(p.pos,{color:parseInt(t[2].slice(1),16),size:1.4,n:10,add:true,speed:2,rise:1.5,life:.6,y:p.pos.y+1}); }
      if(CB.n>=10)state.slowmo=Math.max(state.slowmo,.3); } }
  function streakKill(pos){ CB.streak=CB.streakT>0?CB.streak+1:1; CB.streakT=1.3; if(CB.streak>=2){ const w=CB.streak<STREAK.length?STREAK[CB.streak]:'MÖLLMEISTER!'; floatText(V3(pos.x,3.6,pos.z),w,'big'); state.score+=CB.streak*40; if(CB.streak>=3)sfx('ready'); } }

  /* ---------- KONDIPLAHVATUS (vastased lagunevad tükkideks) ---------- */
  const gibs=[]; const _gm={}; let _gg=null; /* üks jagatud kast kõigile tükkidele, suurus tuleb mõõtkavast */
  function gibMat(c){ return _gm[c]||(_gm[c]=new THREE.MeshStandardMaterial({color:c,roughness:.7})); }
  const BONES=['h_bone_A','h_bone_B','h_bone_C'];
  function addGib(obj,pos,vel,life,sc){ obj.position.copy(pos); obj.scale.setScalar(sc||1); obj.traverse(o=>{ if(o.isMesh){ o.castShadow=true; } }); scene.add(obj);
    gibs.push({m:obj,v:vel,av:V3(rand(-9,9),rand(-9,9),rand(-9,9)),life,max:life,sc:sc||1,rest:false}); if(gibs.length>140){ const g=gibs.shift(); scene.remove(g.m); } }
  function isSkeleton(e){ const k=e.cfg&&e.cfg.model; return !!(k&&/^skeleton/.test(k)); }
  function shatter(e,power){ const c=V3(e.pos.x,(e.pos.y||0)+(e.height||2.2)*.5,e.pos.z); const out=(a,s)=>V3(Math.sin(a)*s,rand(5,10)*power,Math.cos(a)*s);
    const sk=isSkeleton(e)&&GLTF.h_bone_A; const n=e.type==='kuningas'?14:(sk?7:9); const M=MODELS[e.cfg.model]; const s0=(M?M.scale:1)*(e.type==='kuningas'?.8:1);
    if(sk){ if(GLTF.h_skull)addGib(GLTF.h_skull.scene.clone(),c.clone().add(V3(0,.6,0)),out(rand(0,6.3),rand(2,5)*power),5,.42*s0);
      if(GLTF.h_ribcage&&Math.random()<.8)addGib(GLTF.h_ribcage.scene.clone(),c.clone(),out(rand(0,6.3),rand(1,3)*power),5,.55*s0);
      for(let i=0;i<n;i++){ const k=pick(BONES); if(GLTF[k])addGib(GLTF[k].scene.clone(),c.clone().add(V3(rand(-.3,.3),rand(-.5,.5),rand(-.3,.3))),out(rand(0,6.3),rand(2,7)*power),rand(3.5,5.5),rand(.42,.6)*s0); } }
    else { const cols=[...new Set(entCols(e))].slice(0,4); if(!cols.length)cols.push(0xcccccc);
      for(let i=0;i<n;i++){ const s=rand(.18,.42)*s0; if(!_gg){ _gg=new THREE.BoxGeometry(1,1,1); _gg.userData.shared=true; } const m=new THREE.Mesh(_gg,gibMat(pick(cols))); addGib(m,c.clone().add(V3(rand(-.4,.4),rand(-.6,.6),rand(-.4,.4))),out(rand(0,6.3),rand(2,7)*power),rand(3,4.5),s); } }
    burst(c,8,0xfff1c8,.09,7); puff(c,{color:0xd8cfb8,size:1.3,n:5,speed:1.6,life:.8,y:c.y}); }
  function updateGibs(dt){ for(let i=gibs.length-1;i>=0;i--){ const g=gibs[i]; g.life-=dt;
      if(!g.rest){ g.v.y-=24*dt; g.m.position.addScaledVector(g.v,dt); g.m.rotation.x+=g.av.x*dt; g.m.rotation.y+=g.av.y*dt; g.m.rotation.z+=g.av.z*dt;
        const fl=groundAt(g.m.position.x,g.m.position.z,.1,g.m.position.y-g.v.y*dt)+.08; if(g.m.position.y<fl){ g.m.position.y=fl; if(Math.abs(g.v.y)>2.2){ g.v.y*=-.42; g.v.x*=.6; g.v.z*=.6; g.av.multiplyScalar(.5); } else { g.v.set(0,0,0); g.rest=true; } }
        if(blocked&&blocked(g.m.position.x,g.m.position.z,.1)){ g.v.x*=-.5; g.v.z*=-.5; g.m.position.addScaledVector(g.v,dt*2); } }
      if(g.life<1){ const s=g.sc*Math.max(.01,g.life); g.m.scale.setScalar(s); }
      if(g.life<=0){ scene.remove(g.m); gibs.splice(i,1); } } }
  function clearGibs(){ for(const g of gibs)scene.remove(g.m); gibs.length=0; }

  /* ---------- VÕIMEKAARDID ("vali üks kolmest") ---------- */
  const CARDS=[
    {k:'power',ic:'💪',nm:'JÕUD',d:'Kõik sinu löögid +30%',r:0,max:4},
    {k:'speed',ic:'👟',nm:'TUULEJALAD',d:'Jooksed 15% kiiremini',r:0,max:3},
    {k:'heart',ic:'❤️',nm:'SUUR SÜDA',d:'+25% elusid ja elud täis',r:0,max:4},
    {k:'magnet',ic:'🧲',nm:'MAGNET',d:'Mündid ja asjad lendavad ise sinu juurde',r:0,max:3},
    {k:'luck',ic:'🍀',nm:'ÕNNESÕLG',d:'Vastastest kukub rohkem münte',r:0,max:3},
    {k:'gift',ic:'🎁',nm:'KINGITUS',d:'Kohe: aardekirst ja hunnik münte',r:0,max:9},
    {k:'jump',ic:'🦘',nm:'TOPELTHÜPE',d:'Saad õhus veel korra hüpata',r:1,max:2},
    {k:'vamp',ic:'🧛',nm:'VAMPIIR',d:'Iga vastane, kelle maha võtad, annab elusid',r:1,max:3},
    {k:'thorn',ic:'🌵',nm:'OKKASOOMUS',d:'Kes sind lööb, saab ise ka pihta',r:1,max:3},
    {k:'cool',ic:'⚡',nm:'KIIRLAADIJA',d:'Z, X ja super laevad kiiremini',r:1,max:3},
    {k:'crit',ic:'🎯',nm:'KRIIT',d:'Mõni löök teeb TOPELTKAHJU',r:1,max:3},
    {k:'orbs',ic:'🔥',nm:'TULEKERAD',d:'Sinu ümber tiirlevad tulekerad, mis põletavad vastaseid',r:2,max:3},
    {k:'storm',ic:'🌩️',nm:'ÄIKESEKIVI',d:'Välk lööb ise lähimat vastast',r:2,max:3},
    {k:'quake',ic:'💥',nm:'MAANDUMISPAUK',d:'Hüppest maandudes lööklaine',r:2,max:3},
  ];
  const RAR=[{nm:'TAVALINE',c:'#5ee06b',w:10},{nm:'HARULDANE',c:'#3fc9ff',w:5},{nm:'LEGENDAARNE',c:'#ff4fa3',w:2.2}];
  const PICK={on:false,delay:0,queue:[],opts:[],sel:0,acceptT:0,p:null};
  function lv(p,k){ return (p&&p.up&&p.up[k])||0; }
  function rollCards(p){ const pool=CARDS.filter(c=>lv(p,c.k)<c.max); const out=[];
    while(out.length<3&&pool.length){ let tot=0; for(const c of pool)tot+=RAR[c.r].w; let r=Math.random()*tot; let i=0; for(;i<pool.length;i++){ r-=RAR[pool[i].r].w; if(r<=0)break; } out.push(pool.splice(Math.min(i,pool.length-1),1)[0]); }
    return out; }
  function openPicker(){ if(!PL().length)return; PICK.queue=PL().slice(); nextPick(); }
  function nextPick(){ const p=PICK.queue.shift(); if(!p){ closePicker(); return; } PICK.p=p; PICK.opts=rollCards(p); if(!PICK.opts.length){ nextPick(); return; } PICK.sel=1; PICK.acceptT=.7; PICK.on=true; $('#msg').classList.remove('show');
    if(document.pointerLockElement)document.exitPointerLock(); renderPicker(); $('#cards').classList.add('show'); sfx('ready'); }
  function renderPicker(){ const el=$('#cards'); const p=PICK.p; const who=PL().length>1?`<b style="color:${p.hero.color}">${p.hero.name}</b> VALIB`:'VALI ÜKS KAART';
    el.innerHTML=`<div class="ch">${who}<small>1 · 2 · 3 või nooled + tühik</small></div><div class="crow">`+PICK.opts.map((c,i)=>{ const R=RAR[c.r]; const l=lv(p,c.k);
      const stars=c.max<9?Array.from({length:c.max},(_,j)=>`<i class="${j<l?'h':(j===l?'n':'')}"></i>`).join(''):'';
      return `<div class="cc${i===PICK.sel?' sel':''}" data-i="${i}" style="--rc:${R.c}"><div class="cn">${i+1}</div><div class="ci">${c.ic}</div><div class="ct">${c.nm}</div><div class="cd">${c.d}</div><div class="cs">${stars}</div><div class="cr">${R.nm}</div></div>`; }).join('')+'</div>';
    el.querySelectorAll('.cc').forEach(d=>d.addEventListener('click',()=>{ if(PICK.acceptT<=0)choose(+d.dataset.i); })); }
  function choose(i){ if(PICK.lock)return; const c=PICK.opts[i]; const p=PICK.p; if(!c||!p)return; p.up=p.up||{}; p.up[c.k]=(p.up[c.k]||0)+1; applyCard(p,c.k);
    sfx('super'); const el=$('#cards').querySelectorAll('.cc')[i]; if(el)el.classList.add('took');
    floatText(V3(p.pos.x,(p.height||2.6)+.6,p.pos.z),c.nm+'!','big'); ringFx(p.pos,3,parseInt(RAR[c.r].c.slice(1),16)); puff(p.pos,{color:parseInt(RAR[c.r].c.slice(1),16),size:1.3,n:10,add:true,speed:1.8,rise:2,life:.7,y:p.pos.y+1});
    PICK.lock=true; setTimeout(()=>{ PICK.lock=false; if(PICK.queue.length)nextPick(); else closePicker(); },380); }
  function closePicker(){ PICK.on=false; PICK.p=null; PICK.closedAt=performance.now(); $('#cards').classList.remove('show'); if(state.mode==='play')tryLock(); }
  function applyCard(p,k){ if(k==='heart'){ const old=p.maxHp; p.maxHp=Math.round(p.maxHp*1.25); p.hp=p.maxHp; floatText(p.pos,'+'+(p.maxHp-old)+' ELU','heal'); }
    if(k==='gift'){ spawnChest(); for(let i=0;i<8;i++)spawnPickup('coin',p.pos.clone().add(V3(rand(-3,3),0,rand(-3,3)))); }
    if(k==='orbs')buildOrbs(p); }
  function pickerInput(dt){ if(!PICK.on||PICK.lock)return; PICK.acceptT-=dt; const n=PICK.opts.length; const gp=(navigator.getGamepads?navigator.getGamepads():[])[0];
    const press=c=>{ const v=!!keys[c]; const was=PICK['k'+c]; PICK['k'+c]=v; return v&&!was; };
    let mv=0; if(press('ArrowLeft')||press('KeyA'))mv=-1; if(press('ArrowRight')||press('KeyD'))mv=1;
    if(gp){ const ax=gp.axes[0]||0; const d=ax<-.5?-1:ax>.5?1:0; if(d!==PICK.gax&&d)mv=d; PICK.gax=d; }
    if(mv){ PICK.sel=(PICK.sel+mv+n)%n; renderPicker(); sfx('hit'); }
    if(PICK.acceptT>0){ for(const c of ['Space','Enter','Digit1','Digit2','Digit3','Period'])PICK['k'+c]=!!keys[c]; return; }
    for(let i=0;i<n;i++){ if(press('Digit'+(i+1))||press('Numpad'+(i+1))){ choose(i); return; } }
    if(press('Space')||press('Enter')||press('Period')||(gp&&gp.buttons[0]&&gp.buttons[0].pressed&&!PICK.gb)){ choose(PICK.sel); }
    PICK.gb=!!(gp&&gp.buttons[0]&&gp.buttons[0].pressed); }

  /* ---------- võimete mõju ---------- */
  function outDmg(src,e,amt,big){ if(!src.up)return amt; amt*=1+.3*lv(src,'power');
    const cr=lv(src,'crit'); if(cr&&!e.peaceful&&Math.random()<.12+.08*cr){ amt*=2.2; floatText(V3(e.pos.x,(e.height||2)+.8,e.pos.z),'KRIIT!','big'); state.hitStop=Math.max(state.hitStop,.04); burst(V3(e.pos.x,1.2,e.pos.z),8,0xffd23f,.15,8); }
    return Math.round(amt); }
  function onHurt(p,amt,src){ const t=lv(p,'thorn'); if(t&&src&&src.alive&&src.team==='e'&&!src.peaceful){ const r=Math.round(amt*1.5*t+60*t); setTimeout(()=>{ if(src.alive){ damage(src,r,p); puff(src.pos,{color:0x7bd651,size:.9,n:4,speed:1.5,life:.4,y:1.2}); } },0); } }
  function cdMul(p){ return Math.pow(.75,lv(p,'cool')); }
  function spdMul(p){ return 1+.15*lv(p,'speed'); }
  function buildOrbs(p){ if(p.orbs){ scene.remove(p.orbs.g); } const g=new THREE.Group(); const n=Math.min(6,lv(p,'orbs')*2); const col=new THREE.Color(p.hero.color||'#ff7a1a');
    const list=[]; for(let i=0;i<n;i++){ const o=new THREE.Mesh(new THREE.SphereGeometry(.26,14,10),new THREE.MeshStandardMaterial({color:0xffe0a0,emissive:col,emissiveIntensity:1.1,roughness:.3}));
      const s=new THREE.Sprite(new THREE.SpriteMaterial({map:TEX_SOFT,color:col,transparent:true,opacity:.6,depthWrite:false,blending:THREE.AdditiveBlending})); s.scale.set(1.1,1.1,1); o.add(s); g.add(o); list.push(o); }
    scene.add(g); p.orbs={g,list,a:0,hit:new Map()}; }
  function updateUpgrades(p,dt){ if(!p.up||!p.alive){ if(p.orbs)p.orbs.g.visible=p.alive; return; }
    // tulekerad
    if(p.orbs){ const O=p.orbs; O.g.visible=true; O.a+=dt*(2.6+.4*lv(p,'orbs')); const R=2.3; const n=O.list.length;
      O.list.forEach((o,i)=>{ const a=O.a+i/n*Math.PI*2; o.position.set(p.pos.x+Math.sin(a)*R,p.pos.y+1.2+Math.sin(O.a*2+i)*.2,p.pos.z+Math.cos(a)*R);
        for(const e of foes('p')){ if(e.peaceful)continue; if(Math.hypot(e.pos.x-o.position.x,e.pos.z-o.position.z)<e.radius+.45&&o.position.y<(e.pos.y||0)+(e.height||2.2)+.4){ const last=O.hit.get(e)||-9; if(state.time-last>.45){ O.hit.set(e,state.time); damage(e,180+90*lv(p,'orbs'),p); e.burnT=Math.max(e.burnT||0,1); burst(o.position,4,0xff9a3c,.12,5); } } } });
      if(Math.random()<dt*20){ const o=pick(O.list); puff(o.position,{color:p.hero.color?parseInt(p.hero.color.slice(1),16):0xff7a1a,size:.5,add:true,speed:0,rise:.3,life:.3,y:o.position.y,spread:.05}); } }
    // äike
    const st=lv(p,'storm'); if(st){ p.stormT=(p.stormT||2)-dt; if(p.stormT<=0){ p.stormT=Math.max(1.1,3.6-.9*st); let best=null,bd=15; for(const e of foes('p')){ if(e.peaceful)continue; const d=Math.hypot(e.pos.x-p.pos.x,e.pos.z-p.pos.z); if(d<bd){bd=d;best=e;} }
        if(best){ bolt(best.pos,0xbfe6ff); damage(best,650+450*st,p,true); best.stun=Math.max(best.stun||0,.6); } } }
    // magnet
    const mg=lv(p,'magnet'); if(mg){ const R=4+3*mg; for(const it of pickups){ if(it.I.trap)continue; const dx=p.pos.x-it.pos.x,dz=p.pos.z-it.pos.z,d=Math.hypot(dx,dz); if(d<R&&d>.3){ const s=Math.min(d,dt*(10+4*mg)); it.pos.x+=dx/d*s; it.pos.z+=dz/d*s; if(it.g)it.g.position.set(it.pos.x,it.g.position.y,it.pos.z); } } }
    // topelthüpe: maandudes taastub
    if(p.onGround)p.airJumps=lv(p,'jump');
    // maandumispauk
    const qk=lv(p,'quake'); if(!p.onGround){ p.fallV=Math.min(p.fallV||0,p.vy||0); } else { if(qk&&(p.fallV||0)<-8){ quake(p,qk); } p.fallV=0; } }
  function quake(p,l){ const R=3+.8*l; ringFx(p.pos,R,0xffb347); shake(.3); sfx('smash'); puff(p.pos,{color:0xb8a488,size:1.6,n:10,speed:2.2,rise:.4,life:.6,y:p.pos.y+.2}); burst(V3(p.pos.x,.3,p.pos.z),12,0xffb347,.18,8);
    for(const e of foes('p')){ if(e.peaceful)continue; const d=Math.hypot(e.pos.x-p.pos.x,e.pos.z-p.pos.z); if(d<R+e.radius){ damage(e,300+250*l,p,true); e.kb.set((e.pos.x-p.pos.x)/(d||1)*10,0,(e.pos.z-p.pos.z)/(d||1)*10); e.stun=Math.max(e.stun||0,.4); } } hitBarrelsRadius(p.pos.x,p.pos.z,R*.8); hitBreakablesRadius(p.pos.x,p.pos.z,R*.8,true); }
  function airJump(p){ if(!(p.airJumps>0))return false; p.airJumps--; p.vy=JUMP_V*.95; sfx('woosh'); ringFx(V3(p.pos.x,p.pos.y+.1,p.pos.z),1.6,0xffffff); puff(p.pos,{color:0xffffff,size:.9,n:6,add:true,speed:1.6,rise:0,life:.35,y:p.pos.y+.1}); return true; }
  /* välgunool */
  const bolts=[]; const _bm={core:new THREE.MeshBasicMaterial({color:0xffffff,transparent:true}),glow:new THREE.MeshBasicMaterial({color:0x9fd8ff,transparent:true,opacity:.5,blending:THREE.AdditiveBlending,depthWrite:false})};
  function bolt(at,col){ const g=new THREE.Group(); const pts=[]; const sx=at.x+rand(-2,2),sz=at.z+rand(-2,2); const top=22;
    for(let i=0;i<=12;i++){ const k=i/12; pts.push(V3(sx*(1-k)+at.x*k+(i&&i<12?rand(-.9,.9):0),top*(1-k),sz*(1-k)+at.z*k+(i&&i<12?rand(-.9,.9):0))); }
    const core=_bm.core.clone(), glow=_bm.glow.clone(); glow.color.setHex(col||0x9fd8ff);
    const seg=(p0,p1,r,m)=>{ const d=p1.clone().sub(p0); const L=d.length(); const c=new THREE.Mesh(new THREE.CylinderGeometry(r,r,L,5,1,true),m); c.position.copy(p0).addScaledVector(d,.5); c.quaternion.setFromUnitVectors(V3(0,1,0),d.normalize()); g.add(c); };
    for(let i=0;i<pts.length-1;i++){ seg(pts[i],pts[i+1],.07,core); seg(pts[i],pts[i+1],.28,glow); if(i>2&&i<10&&Math.random()<.35){ const q=pts[i].clone().add(V3(rand(-2,2),rand(-2.5,-1),rand(-2,2))); seg(pts[i],q,.04,core); seg(pts[i],q,.16,glow); } }
    scene.add(g); bolts.push({g,core,glow,t:0}); ringFx(V3(at.x,.1,at.z),2.5,0x9fd8ff); burst(V3(at.x,1,at.z),12,0xcfefff,.1,10); puff(V3(at.x,1,at.z),{color:col||0x9fd8ff,size:2.2,n:5,add:true,speed:1.5,life:.35,y:1});
    screenFlash(.1); shake(.25); thunder(.25); }
  function updateBolts(dt){ for(let i=bolts.length-1;i>=0;i--){ const b=bolts[i]; b.t+=dt; const on=b.t<.06||(b.t>.1&&b.t<.16)?1:Math.max(0,1-(b.t-.16)/.2); b.core.opacity=on; b.glow.opacity=.5*on; if(b.t>.4){ scene.remove(b.g); b.g.traverse(o=>{ if(o.geometry)o.geometry.dispose(); }); bolts.splice(i,1); } } }

  /* ---------- MUUSIKA (sünteesitud chiptune) ---------- */
  const MU={gain:null,next:0,step:0,mode:'off',timer:null,noise:null,bar:0};
  const NOTE=n=>440*Math.pow(2,(n-69)/12);
  const PROG={menu:[[57,60,64],[53,57,60],[48,52,55],[55,59,62]],fight:[[57,60,64],[53,57,60],[48,52,55],[55,59,62]],boss:[[57,60,64],[58,62,65],[55,59,62],[52,56,59]],calm:[[57,60,64],[50,53,57],[53,57,60],[52,56,59]]};
  const MEL=[0,null,2,1, 0,null,1,2, 2,null,1,0, 1,null,null,null, 0,null,2,null, 1,2,1,0, 2,1,0,1, 0,null,null,null];
  const BPM={menu:96,calm:104,fight:132,boss:150};
  function musicMode(){ if(state.mode==='menu'||state.mode==='over')return 'menu'; if(state.mode==='pause')return 'pause'; if(PICK.on)return 'calm';
    if(ents.some(e=>e.alive&&e.type==='kuningas'))return 'boss'; return state.waveState==='fight'?'fight':'calm'; }
  function ensureMusic(){ const c=AC; if(!c||MU.gain)return !!MU.gain; MU.gain=c.createGain(); MU.gain.gain.value=0; MU.gain.connect(c.destination);
    const b=c.createBuffer(1,c.sampleRate*.5,c.sampleRate); const d=b.getChannelData(0); for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1; MU.noise=b; MU.next=c.currentTime+.1; return true; }
  function tone(t,f,dur,type,vol,dest){ const c=AC; const o=c.createOscillator(), g=c.createGain(); o.type=type; o.frequency.setValueAtTime(f,t); g.gain.setValueAtTime(0.0001,t); g.gain.exponentialRampToValueAtTime(vol,t+.008); g.gain.exponentialRampToValueAtTime(0.0001,t+dur); o.connect(g); g.connect(dest||MU.gain); o.start(t); o.stop(t+dur+.02); }
  function drum(t,kind,vol){ const c=AC; if(kind==='k'){ const o=c.createOscillator(),g=c.createGain(); o.frequency.setValueAtTime(150,t); o.frequency.exponentialRampToValueAtTime(40,t+.12); g.gain.setValueAtTime(vol,t); g.gain.exponentialRampToValueAtTime(.0001,t+.16); o.connect(g); g.connect(MU.gain); o.start(t); o.stop(t+.18); return; }
    const s=c.createBufferSource(); s.buffer=MU.noise; const f=c.createBiquadFilter(); f.type=kind==='h'?'highpass':'bandpass'; f.frequency.value=kind==='h'?7000:1800; const g=c.createGain(); const d=kind==='h'?.04:.14; g.gain.setValueAtTime(vol,t); g.gain.exponentialRampToValueAtTime(.0001,t+d); s.connect(f); f.connect(g); g.connect(MU.gain); s.start(t,Math.random()*.3); s.stop(t+d+.02); }
  function schedStep(t,m,st){ const P=PROG[m]||PROG.fight; const bar=Math.floor(st/16)%4; const ch=P[bar]; const s=st%16; const sp=60/BPM[m]/4;
    const hot=m==='fight'||m==='boss';
    if(s%2===0)tone(t,NOTE(ch[0]-24+(s%8===4?12:0)),sp*1.8,'triangle',m==='menu'?.16:.22);
    if(m!=='menu'||s%2===0)tone(t,NOTE(ch[(s>>(m==='menu'?1:0))%3]+12+(s>=8&&hot?12:0)),sp*.9,'square',m==='menu'?.025:.035);
    if(hot||m==='calm'){ const mi=MEL[(Math.floor(st/2))%32]; if(st%2===0&&mi!==null&&(hot||bar%2===1)){ tone(t,NOTE(ch[mi]+24),sp*1.7,'square',hot?.045:.03); } }
    if(hot){ if(s%4===0)drum(t,'k',.55); if(s%8===4)drum(t,'s',.22); if(s%2===1||m==='boss')drum(t,'h',.06); if(m==='boss'&&s%16===14)drum(t,'k',.5); }
    else if(m==='calm'&&s%8===0)drum(t,'k',.25); }
  function updateMusic(){ const c=AC; const want=SET.music!==false&&SET.sound; if(!c||!want){ if(MU.gain&&c)MU.gain.gain.setTargetAtTime(0,c.currentTime,.2); return; } if(c.state!=='running')return; ensureMusic();
    let m=musicMode(); const vol=(SET.musicVol==null?.55:SET.musicVol)*(m==='pause'?.25:1); MU.gain.gain.setTargetAtTime(vol*.9,c.currentTime,.3); if(m==='pause')m='calm';
    if(m!==MU.mode){ MU.mode=m; if(c.currentTime>MU.next)MU.next=c.currentTime+.05; }
    while(MU.next<c.currentTime+.18){ schedStep(MU.next,m,MU.step); MU.step++; MU.next+=60/BPM[m]/4; } }
  function thunder(v){ const c=AC; if(!c||!SET.sound||!MU.noise)return; const t=c.currentTime+rand(.05,.4); const s=c.createBufferSource(); s.buffer=MU.noise; s.loop=true; const f=c.createBiquadFilter(); f.type='lowpass'; f.frequency.setValueAtTime(900,t); f.frequency.exponentialRampToValueAtTime(120,t+1.6); const g=c.createGain(); g.gain.setValueAtTime(.0001,t); g.gain.exponentialRampToValueAtTime(v,t+.03); g.gain.exponentialRampToValueAtTime(.0001,t+2); s.connect(f); f.connect(g); g.connect(c.destination); s.start(t); s.stop(t+2.1); }

  /* ---------- ILM ---------- */
  const WX={kind:'none',obj:null,n:0,flashT:0,nextBolt:6,base:null};
  const AUTO_WX={krupt:['ember','none','rain'],linn:['rain','storm','none'],farm:['none','snow','rain'],kosmos:['stars'],piraat:['storm','rain','none'],volur:['snow','ember'],tallinn:['snow','snow','none'],_:['ember','none','rain']};
  function pickWeather(){ const s=SET.weather||'auto'; if(s!=='auto')return s; const T=currentTheme(); const key=T?Object.keys(THEMES).find(k=>THEMES[k]===T):'krupt'; return pick(AUTO_WX[key]||AUTO_WX._); }
  function dotTex(){ const c=document.createElement('canvas'); c.width=c.height=32; const g=c.getContext('2d'); const gr=g.createRadialGradient(16,16,0,16,16,16); gr.addColorStop(0,'rgba(255,255,255,1)'); gr.addColorStop(.4,'rgba(255,255,255,.8)'); gr.addColorStop(1,'rgba(255,255,255,0)'); g.fillStyle=gr; g.fillRect(0,0,32,32); return new THREE.CanvasTexture(c); }
  let DOT=null;
  function setWeather(kind){ if(WX.obj){ scene.remove(WX.obj); WX.obj.geometry.dispose(); WX.obj=null; } WX.kind=kind; WX.nextBolt=rand(4,9); if(kind==='none')return; DOT=DOT||dotTex();
    const BX=46,BY=26; if(kind==='rain'||kind==='storm'){ const n=kind==='storm'?2600:1700; const pos=new Float32Array(n*6); const sp=new Float32Array(n);
      for(let i=0;i<n;i++){ const x=rand(-BX/2,BX/2),y=rand(0,BY),z=rand(-BX/2,BX/2); pos.set([x,y,z,x+.05,y+.75,z],i*6); sp[i]=rand(26,34); }
      const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(pos,3)); const m=new THREE.LineSegments(g,new THREE.LineBasicMaterial({color:0xaac4ff,transparent:true,opacity:.42,depthWrite:false}));
      m.userData={n,sp,BX,BY,line:true}; m.frustumCulled=false; WX.obj=m; }
    else { const n=kind==='snow'?1600:kind==='stars'?500:420; const pos=new Float32Array(n*3); const sp=new Float32Array(n); for(let i=0;i<n;i++){ pos.set([rand(-BX/2,BX/2),rand(0,BY),rand(-BX/2,BX/2)],i*3); sp[i]=rand(.6,1.4); }
      const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(pos,3));
      const col=kind==='snow'?0xffffff:kind==='stars'?0xfff0c0:0xff8a3c; const m=new THREE.Points(g,new THREE.PointsMaterial({map:DOT,color:col,size:kind==='snow'?.32:kind==='stars'?.5:.22,transparent:true,opacity:kind==='snow'?.9:1,depthWrite:false,blending:kind==='snow'?THREE.NormalBlending:THREE.AdditiveBlending,sizeAttenuation:true}));
      m.userData={n,sp,BX,BY}; m.frustumCulled=false; WX.obj=m; }
    scene.add(WX.obj); }
  function updateWeather(dt){ const o=WX.obj; if(o){ const u=o.userData; const P=PL().filter(p=>p.alive); const c=P.length?P.reduce((a,p)=>a.add(p.pos),V3()).multiplyScalar(1/P.length):V3(); o.position.set(c.x,0,c.z);
      const a=o.geometry.attributes.position.array; const t=state.time; const H2=u.BX/2;
      if(u.line){ for(let i=0;i<u.n;i++){ const j=i*6; const d=u.sp[i]*dt; a[j+1]-=d; a[j+4]-=d; a[j]-=d*.08; a[j+3]-=d*.08; if(a[j+1]<0){ const x=rand(-H2,H2),z=rand(-H2,H2),y=u.BY+rand(0,4); a[j]=x;a[j+1]=y;a[j+2]=z;a[j+3]=x+.05;a[j+4]=y+.75;a[j+5]=z; } } }
      else if(WX.kind==='snow'){ for(let i=0;i<u.n;i++){ const j=i*3; a[j+1]-=u.sp[i]*1.6*dt; a[j]+=Math.sin(t*.8+i)*.6*dt; a[j+2]+=Math.cos(t*.6+i*1.3)*.4*dt; if(a[j+1]<0){ a[j]=rand(-H2,H2); a[j+1]=u.BY; a[j+2]=rand(-H2,H2); } } }
      else if(WX.kind==='ember'){ for(let i=0;i<u.n;i++){ const j=i*3; a[j+1]+=u.sp[i]*1.1*dt; a[j]+=Math.sin(t*1.7+i)*.8*dt; if(a[j+1]>u.BY*.6){ a[j]=rand(-H2,H2); a[j+1]=0; a[j+2]=rand(-H2,H2); } } o.material.opacity=.75+Math.sin(t*3)*.2; }
      else if(WX.kind==='stars'){ for(let i=0;i<u.n;i++){ const j=i*3; a[j]+=u.sp[i]*14*dt; a[j+1]-=u.sp[i]*5*dt; if(a[j]>H2||a[j+1]<4){ a[j]=-H2; a[j+1]=rand(10,u.BY+10); a[j+2]=rand(-H2,H2); } } }
      o.geometry.attributes.position.needsUpdate=true; }
    if(WX.kind==='storm'&&state.mode==='play'){ WX.nextBolt-=dt; if(WX.nextBolt<=0){ WX.nextBolt=rand(7,14); WX.flashT=.5; screenFlash(.18); thunder(.35); } }
    if(WX.flashT>0){ WX.flashT-=dt; if(WX.base===null)WX.base=hemi.intensity; const k=WX.flashT>.35||(WX.flashT<.25&&WX.flashT>.18)?1:0; hemi.intensity=WX.base+k*2.2; if(WX.flashT<=0){ hemi.intensity=WX.base; WX.base=null; } } }

  /* ---------- LEMMIKLOOM ---------- */
  const pets=[];
  function makePet(p){ const key=p.hero.key==='kapi'?'kild':'kapi'; if(!GLTF[key])return; const m=buildModel(key); if(!m)return; m.scale.setScalar(.36); m.traverse(o=>{ if(o.isMesh){ o.castShadow=true; } }); scene.add(m);
    const pet={p,m,e:{mesh:m},pos:p.pos.clone().add(V3(1.5,0,1.5)),hop:0,biteT:0,coinT:0,name:key==='kapi'?'PISI-KAPI':'PISI-KILD',target:null,face:0,said:0};
    animLoop(pet.e,'idle'); pets.push(pet); floatText(V3(pet.pos.x,1.6,pet.pos.z),pet.name+' ♥',''); }
  function clearPets(){ for(const q of pets)scene.remove(q.m); pets.length=0; }
  function updatePets(dt){ for(const q of pets){ const p=q.p; const u=q.m.userData; u.mixer.update(dt); if(!p.alive){ q.m.visible=false; continue; } q.m.visible=true;
      q.coinT-=dt; q.biteT-=dt; let goal=null;
      if(!q.target||!pickups.includes(q.target)){ q.target=null; if(q.coinT<=0){ q.coinT=.4; let bd=7; for(const it of pickups){ if(it.I.trap||!(it.kind==='coin'||it.kind==='coins'))continue; const d=Math.hypot(it.pos.x-q.pos.x,it.pos.z-q.pos.z); if(d<bd&&Math.hypot(it.pos.x-p.pos.x,it.pos.z-p.pos.z)<12){ bd=d; q.target=it; } } } }
      if(q.target){ goal=q.target.pos; if(Math.hypot(goal.x-q.pos.x,goal.z-q.pos.z)<.8){ const it=q.target; it.I.on(p,it); sfx('coin'); floatText(V3(q.pos.x,1.2,q.pos.z),it.I.name,''); scene.remove(it.g); pickups.splice(pickups.indexOf(it),1); q.target=null; } }
      else { const back=p.facing+Math.PI+.7; goal=V3(p.pos.x+Math.sin(back)*1.9,0,p.pos.z+Math.cos(back)*1.9); }
      let foe=null; if(q.biteT<=0){ for(const e of foes('p')){ if(e.peaceful)continue; if(Math.hypot(e.pos.x-q.pos.x,e.pos.z-q.pos.z)<1.6){ foe=e; break; } } }
      if(foe){ q.biteT=1.6; damage(foe,90+20*state.wave,p); floatText(V3(foe.pos.x,(foe.height||2)+.3,foe.pos.z),pick(['HAMM!','NÄKS!','KRÕMPS!']),''); animOnce(q.e,'attack',.4); q.hop=.01; }
      const dx=goal.x-q.pos.x,dz=goal.z-q.pos.z,d=Math.hypot(dx,dz); const far=d>12; if(far){ q.pos.set(p.pos.x,0,p.pos.z); }
      const moving=d>.35; if(moving){ const sp=Math.min(d,(q.target?9:Math.max(4,d*3.2))*dt); q.pos.x+=dx/d*sp; q.pos.z+=dz/d*sp; resolve(q.pos,.3); q.face=Math.atan2(dx,dz); }
      if(moving){ if(u.cur!==u.actions.run&&!u.oneShot)animLoop(q.e,'run',1.4); q.hop+=dt*9; } else { if(u.cur!==u.actions.idle&&!u.oneShot)animLoop(q.e,'idle'); q.hop=0; }
      if(u.oneShot){ u.oneShotT-=dt; if(u.oneShotT<=0){ u.oneShot=null; animLoop(q.e,'idle'); } }
      const gy=Math.max(0,groundAt(q.pos.x,q.pos.z,.3,9)); q.m.position.set(q.pos.x,gy+Math.abs(Math.sin(q.hop))*.25,q.pos.z);
      let dr=q.face-q.m.rotation.y; dr=Math.atan2(Math.sin(dr),Math.cos(dr)); q.m.rotation.y+=dr*Math.min(1,dt*10);
      if(p.celebrate>0&&Math.random()<dt*3)puff(V3(q.pos.x,1.1,q.pos.z),{color:0xff6fa8,size:.5,n:1,add:true,speed:.3,rise:1.2,life:.6,y:1.1}); } }

  /* ---------- hookid ---------- */
  function reset(){ CB.n=0; CB.t=0; CB.best=0; CB.streak=0; CB.streakT=0; clearGibs(); clearPets(); PICK.on=false; PICK.queue=[]; $('#cards').classList.remove('show'); $('#combo').classList.remove('show');
    for(const p of PL()){ p.up={}; p.airJumps=0; if(p.orbs){ scene.remove(p.orbs.g); p.orbs=null; } if(SET.pet!==false)makePet(p); } setWeather(pickWeather()); }
  function leave(){ clearPets(); clearGibs(); PICK.on=false; $('#cards').classList.remove('show'); $('#combo').classList.remove('show'); for(const e of ents){ if(e.orbs){ scene.remove(e.orbs.g); e.orbs=null; } } }
  function onHit(e,amt,src,big){ if(src&&src.team==='p'&&e.team==='e'&&!e.peaceful)comboHit(); if(e.team==='e')e.lastBig=big||amt>=900; if(e.team==='p'&&src&&src.team==='e')onHurt(e,amt,src); }
  function onKill(e,src){ if(e.team!=='e'||e.peaceful)return; streakKill(e.pos);
    const P=src&&src.team==='p'?src:null; const owner=P||PL().find(p=>p.alive);
    if(owner){ const v=lv(owner,'vamp'); if(v){ const h=Math.round(owner.maxHp*.035*v); owner.hp=Math.min(owner.maxHp,owner.hp+h); floatText(owner.pos,'+'+h,'heal'); puff(owner.pos,{color:0xd6304f,size:.8,n:4,add:true,speed:.8,rise:1.5,life:.5,y:owner.pos.y+1.2}); }
      const l=lv(owner,'luck'); if(l&&Math.random()<.3*l)spawnPickup(Math.random()<.25?'coins':'coin',e.pos.clone().add(V3(rand(-.8,.8),0,rand(-.8,.8)))); }
    const boom=e.type==='kuningas'||e.lastBig||CB.n>=8||Math.random()<.35;
    if(boom){ shatter(e,e.type==='kuningas'?1.3:1); if(e.dying>0){ e.dying=.001; e.mesh.visible=false; } if(e.type!=='kuningas'&&Math.random()<.5)floatText(V3(e.pos.x,2.8,e.pos.z),pick(['KONDIPLAHVATUS!','PUHH!','TÜKKIDEKS!','KLÕKS-KLÕKS!']),''); }
    else if(isSkeleton(e)&&GLTF.h_bone_A){ for(let i=0;i<2;i++)addGib(GLTF[pick(BONES)].scene.clone(),V3(e.pos.x,1.4,e.pos.z),V3(rand(-3,3),rand(5,8),rand(-3,3)),4,.5); } }
  function waveCleared(){ if(SET.cards===false||!PL().length)return; PICK.delay=1.7; }
  function duelWon(){ if(SET.cards===false)return; if(state.wave%2===0)PICK.delay=1.5; }
  function paused(){ return PICK.on||PICK.delay>0&&false; }
  function bossIntro(){ for(const e of ents){ if(e.type!=='kuningas'||!e.alive||e._v52in)continue; e._v52in=true; const nm=(e.label||e.bot&&e.bot.name||'BOSS').toUpperCase();
      setTimeout(()=>{ if(!e.alive||state.mode!=='play')return; showMsg(nm,'BOSS SAABUS – hoia kinni!',2.6); shake(.9); screenFlash(.25); thunder(.6); ringFx(V3(e.pos.x,.1,e.pos.z),7,0xff3b3b); ringFx(V3(e.pos.x,.1,e.pos.z),4,0xffd23f);
        puff(e.pos,{color:0x8a2be2,size:3,n:14,add:true,speed:3,rise:1.5,life:.9,y:1}); state.slowmo=Math.max(state.slowmo,.6); for(let i=0;i<3;i++)setTimeout(()=>bolt(V3(e.pos.x+rand(-5,5),0,e.pos.z+rand(-5,5)),0xff6b6b),200+i*260); },700); } }
  function update(dt,rdt){ updateMusic(); updateWeather(rdt); updateGibs(dt); updateBolts(rdt); if(state.mode==='play')bossIntro();
    if(state.mode==='play'){ if(PICK.delay>0){ PICK.delay-=rdt; if(PICK.delay<=0)openPicker(); } pickerInput(rdt);
      if(!PICK.on){ if(CB.t>0){ CB.t-=dt; if(CB.t<=0){ if(CB.n>=5)floatText(PL()[0]?V3(PL()[0].pos.x,3.4,PL()[0].pos.z):V3(),'KOMBO '+CB.n,''); CB.n=0; $('#combo').classList.remove('show'); } } if(CB.streakT>0)CB.streakT-=dt;
        for(const p of PL())updateUpgrades(p,dt); updatePets(dt); }
      const el=$('#combo'); if(el&&CB.n>0){ el.querySelector('i').style.width=(CB.t/2.4*100)+'%'; } } }
  function initUI(){
    const g=document.querySelector('.setgrid'); if(!g)return;
    g.insertAdjacentHTML('beforeend',`<label>Muusika</label><input type="checkbox" id="sMusic"><span></span>
      <label>Muusika valjus</label><input type="range" id="sMusicVol" min="0" max="1" step="0.05"><output id="oMusicVol">0.55</output>
      <label>Ilm</label><div class="seg" id="sWeather"><button data-v="auto">AREENI JÄRGI</button><button data-v="none">SELGE</button><button data-v="rain">VIHM</button><button data-v="storm">ÄIKE</button><button data-v="snow">LUMI</button></div><span></span>
      <label>Lemmikloom (pisike sõber, kes korjab münte)</label><input type="checkbox" id="sPet"><span></span>
      <label>Võimekaardid lainete vahel</label><input type="checkbox" id="sCards"><span></span>`);
    $('#sMusic').checked=SET.music!==false; $('#sMusic').addEventListener('change',e=>{ SET.music=e.target.checked; saveSettings(); });
    const mv=$('#sMusicVol'); mv.value=SET.musicVol==null?.55:SET.musicVol; $('#oMusicVol').textContent=(+mv.value).toFixed(2); mv.addEventListener('input',()=>{ SET.musicVol=+mv.value; $('#oMusicVol').textContent=SET.musicVol.toFixed(2); saveSettings(); });
    $('#sWeather').querySelectorAll('button').forEach(b=>{ b.classList.toggle('on',b.dataset.v===(SET.weather||'auto')); b.addEventListener('click',()=>{ SET.weather=b.dataset.v; $('#sWeather').querySelectorAll('button').forEach(x=>x.classList.toggle('on',x===b)); saveSettings(); }); });
    $('#sPet').checked=SET.pet!==false; $('#sPet').addEventListener('change',e=>{ SET.pet=e.target.checked; saveSettings(); });
    $('#sCards').checked=SET.cards!==false; $('#sCards').addEventListener('change',e=>{ SET.cards=e.target.checked; saveSettings(); });
    // muusika käivitub esimesest klõpsust/klahvist (brauseri reegel)
    const kick=()=>{ ac(); }; addEventListener('pointerdown',kick); addEventListener('keydown',kick);
  }
  return {outDmg,onHit,onKill,cdMul,spdMul,airJump,update,reset,leave,waveCleared,duelWon,initUI,get picking(){return PICK.on||performance.now()-(PICK.closedAt||-1e9)<1500;},CB,PICK,choose,setWeather,WX,gibs,pets,shatter,bolt,openPicker,CARDS,lv,MU};
})();
