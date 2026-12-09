const V61=(()=>{
  const _v=new THREE.Vector3(), _q=new THREE.Quaternion(), _q2=new THREE.Quaternion(), _m=new THREE.Matrix4();
  const QY=new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0,1,0),Math.PI);
  const bn=(m,n)=>m.getObjectByName(n)||m.getObjectByName(n.replace(/[^\w-]/g,''));
  const guest=()=>state.mode==='sync';
  const gdt=dt=>state.hitStop>0?0:(state.slowmo>0?dt*.25:dt);
  const dirFrom=(src,e)=>{ if(src&&src.pos){ const d=V3(e.pos.x-src.pos.x,0,e.pos.z-src.pos.z); if(d.lengthSq()>.01)return d.normalize(); } const a=Math.random()*6.28; return V3(Math.sin(a),0,Math.cos(a)); };
  function say(e,t){ if(!e.shortName&&!e.label&&e.bot)e.shortName=e.bot.name; try{ sayText(e,t,2.2); }catch(_){ floatText(e.pos,t,''); } }
  const css=document.createElement('style'); css.textContent=`
#v61Splat{position:fixed;inset:0;pointer-events:none;z-index:12;overflow:hidden}
#v61Splat .sp{position:absolute;transition:transform 6s linear,opacity .6s;will-change:transform}
#v61Splat .sp.wipe{transition:transform .25s ease-in,opacity .25s;opacity:0}
#v61Bars:before,#v61Bars:after{content:'';position:fixed;left:0;right:0;height:11vh;background:#000;z-index:30;transition:transform .35s;pointer-events:none}
#v61Bars:before{top:0;transform:translateY(-100%)} #v61Bars:after{bottom:0;transform:translateY(100%)}
#v61Bars.on:before,#v61Bars.on:after{transform:none}
#v61Rec{position:fixed;left:3vw;top:3vh;z-index:31;font:5vh Bangers,Impact,sans-serif;line-height:5vh;color:#fff;letter-spacing:2px;text-shadow:2px 2px 0 #000;display:none;pointer-events:none}
#v61Rec i{display:inline-block;width:2.6vh;height:2.6vh;border-radius:50%;background:#ff3b3b;margin-right:8px;animation:v61b 1s steps(2) infinite}
@keyframes v61b{50%{opacity:0}}
#v61Stamp{position:fixed;left:50%;bottom:1.5vh;z-index:31;font:8vh Bangers,Impact,sans-serif;line-height:8vh;letter-spacing:.4vh;color:#ffd23f;text-shadow:.4vh .4vh 0 #000;transform:translateX(-50%) scale(0);opacity:0;pointer-events:none;transition:transform .25s cubic-bezier(.3,1.8,.5,1),opacity .2s}
#v61Stamp.on{transform:translateX(-50%) scale(1);opacity:1}
#v61Spd{position:fixed;right:3vw;top:3vh;z-index:31;font:5vh Bangers,Impact,sans-serif;line-height:5vh;color:#9fd8ff;letter-spacing:2px;display:none;pointer-events:none}
#v61Skip{position:fixed;right:3vw;bottom:3.6vh;z-index:31;font:600 2.4vh Rubik,sans-serif;color:#aaa;display:none;pointer-events:none}
body.v61play #v61Skip{display:block}
#v61Lines{position:fixed;left:0;right:0;top:11vh;bottom:11vh;z-index:29;pointer-events:none;opacity:0;transition:opacity .6s;background:repeating-conic-gradient(from 0deg at 50% 50%,rgba(255,255,255,0) 0deg 3.2deg,rgba(255,255,255,.55) 3.5deg 3.7deg,rgba(255,255,255,0) 4deg 7deg);-webkit-mask-image:radial-gradient(ellipse at center,transparent 52%,#000 100%);mask-image:radial-gradient(ellipse at center,transparent 52%,#000 100%)}
#v61Lines.on{opacity:.5;transition:opacity .08s}
.v61Pol{position:fixed;right:4vw;top:16vh;z-index:32;background:#fff;padding:10px 10px 34px;box-shadow:6px 8px 0 rgba(0,0,0,.35);transform:translateX(140%) rotate(8deg);transition:transform .45s cubic-bezier(.3,1.3,.5,1);cursor:pointer;pointer-events:auto}
.v61Pol img{display:block;width:min(34vw,300px);border:1px solid #ddd}
.v61Pol b{position:absolute;left:0;right:0;bottom:8px;text-align:center;font:18px Bangers,Impact,sans-serif;color:#333;letter-spacing:1px}
.v61Pol.on{transform:rotate(-5deg)}
#v61Flash{position:fixed;inset:0;background:#fff;z-index:40;opacity:0;pointer-events:none;transition:opacity .45s}
#v61Flash.on{opacity:1;transition:none}
#v61Photo{position:fixed;inset:0;z-index:35;display:none;pointer-events:none}
#v61Photo.on{display:block}
#v61Photo .c{position:absolute;width:56px;height:56px;border:5px solid #fff;filter:drop-shadow(2px 2px 0 #000)}
#v61Photo .c1{left:4vw;top:6vh;border-right:0;border-bottom:0}#v61Photo .c2{right:4vw;top:6vh;border-left:0;border-bottom:0}#v61Photo .c3{left:4vw;bottom:6vh;border-right:0;border-top:0}#v61Photo .c4{right:4vw;bottom:6vh;border-left:0;border-top:0}
#v61Photo .t{position:absolute;left:0;right:0;top:7vh;text-align:center;font:30px Bangers,Impact,sans-serif;color:#fff;letter-spacing:2px;text-shadow:2px 2px 0 #000}
#v61Photo .b{position:absolute;left:0;right:0;bottom:7vh;display:flex;gap:14px;justify-content:center;pointer-events:auto}
#v61Photo button{font:24px Bangers,Impact,sans-serif;letter-spacing:1px;padding:10px 22px;border:3px solid #232032;border-radius:14px;background:#ffd23f;color:#232032;box-shadow:3px 4px 0 rgba(0,0,0,.35);cursor:pointer}
#v61Photo button.n{background:#fdfaf2}
body.v61rep #msg,body.v61rep #starPop,body.v61rep #subs,body.v61play #hud,body.v61play .tb{visibility:hidden}
body.v61photo .tb,body.v61photo #msg,body.v61photo #subs{visibility:hidden}
#tbPhoto{right:calc(258px + env(safe-area-inset-right));bottom:96px}
`; document.head.appendChild(css);
  const el=(id,html='')=>{ const d=document.createElement('div'); d.id=id; d.innerHTML=html; document.body.appendChild(d); return d; };
  const splatBox=el('v61Splat'), bars=el('v61Bars'), rec=el('v61Rec','<i></i>KORDUS'), stamp=el('v61Stamp','SUPER!'), flashEl=el('v61Flash'), lines=el('v61Lines'), spdEl=el('v61Spd','AEGLUUP'), skipEl=el('v61Skip',matchMedia('(pointer:coarse)').matches?'puuduta – jäta vahele':'tühik – jäta vahele');
  const photoUI=el('v61Photo','<div class="c c1"></div><div class="c c2"></div><div class="c c3"></div><div class="c c4"></div><div class="t">PILDIREŽIIM</div><div class="b"><button id="v61Shot">📸 PILDISTA</button><button class="n" id="v61Back">TAGASI</button></div>');
  function flash(){ flashEl.classList.add('on'); requestAnimationFrame(()=>requestAnimationFrame(()=>flashEl.classList.remove('on'))); }

  /* ---------- helid ---------- */
  function noise(dur,shape,freq=1200,q=.8,vol=.5){ if(!SET.sound)return; const c=ac(); if(!c)return; const n=Math.floor(c.sampleRate*dur), b=c.createBuffer(1,n,c.sampleRate), d=b.getChannelData(0);
    shape(d,c.sampleRate); const s=c.createBufferSource(); s.buffer=b; const f=c.createBiquadFilter(); f.type='bandpass'; f.frequency.value=freq; f.Q.value=q; const g=c.createGain(); g.gain.value=vol; s.connect(f); f.connect(g); g.connect(c.destination); s.start(); }
  const splatSnd=()=>noise(.35,(d,sr)=>{ for(let i=0;i<d.length;i++){ const t=i/sr; d[i]=(Math.random()*2-1)*Math.exp(-t*14)*(1+Math.sin(t*90)*.5); } },700,.6,.9);
  const applause=()=>noise(2.4,(d,sr)=>{ for(let k=0;k<90;k++){ const t0=Math.random()*1.9, i0=Math.floor(t0*sr), a=.4+Math.random()*.6, len=Math.floor(sr*.025); for(let j=0;j<len&&i0+j<d.length;j++)d[i0+j]+=(Math.random()*2-1)*a*Math.exp(-j/(sr*.006)); } for(let i=0;i<d.length;i++){ const t=i/sr; d[i]*=Math.min(1,t*4)*Math.min(1,(2.4-t)*1.5); } },1800,.5,.7);
  function squeak(){ sfx('squeak'); setTimeout(()=>sfx('squeak'),90); }

  /* ================= LUUKERED LAGUNEVAD ================= */
  const BONES=['hips','upperleg.l','upperleg.r','upperarm.l','upperarm.r','head'];
  const DELAY={hips:.15,head:.6,'upperarm.l':.38,'upperarm.r':.42,'upperleg.l':0,'upperleg.r':.05};
  const SAY_APART=['Oot-oot, mu jalg!','Kus mu pea on?!','Ära vaata!','Keegi nägi mu kätt?','Aaa, mu kondid!','See ei loe!','Kõik on korras, kõik on korras…','Mu pea veereb ära!'];
  const SAY_WRONG=['Hmm… midagi on valesti.','Miks ma tagurpidi näen?','Kas mu käed olid enne teistpidi?','Ei-ei, see on uus stiil.','Nii on mugavam.'];
  function genParts(e){ let r=e.mesh; while(r.children.length===1&&r.children[0].children.length)r=r.children[0]; const L=r.children.filter(o=>(o.isMesh||o.isGroup||o.type==='Object3D')&&o.visible!==false&&!o.isSprite&&!o.isLight); return L.length>=3?L:null; }
  function canApart(e){ if(!(e&&e.team==='e'&&e.mesh&&e.type!=='kuningas'&&!e.peaceful))return false; return e.mesh.userData.model?!!(bn(e.mesh,'hips')&&bn(e.mesh,'head')):!!genParts(e); }
  function setWorld(b,wp,wq){ const par=b.parent; par.updateWorldMatrix(true,false); _m.copy(par.matrixWorld).invert(); b.position.copy(wp).applyMatrix4(_m); par.getWorldQuaternion(_q2); b.quaternion.copy(_q2.invert().multiply(wq)); b.updateMatrixWorld(true); }
  function apart(e,dir,dead){ if(!canApart(e))return false; if(e.apart){ if(dead)e.apart.dead=true; return true; }
    if(e.selfie)selfieEnd(e,true); e.mesh.position.copy(e.pos); e.mesh.updateMatrixWorld(true); const P=[];
    const mk=(b,name,hips,head,delay)=>{ const sp=hips?1:(head?5.5:3.4); P.push({b,name,hips,head,delay,wp:b.getWorldPosition(new THREE.Vector3()),wq:b.getWorldQuaternion(new THREE.Quaternion()),v:V3(dir.x*sp+rand(-2,2),hips?rand(.5,1.5):rand(4,7.5),dir.z*sp+rand(-2,2)),w:V3(rand(-8,8),rand(-8,8),rand(-8,8)).multiplyScalar(hips?.35:1),r:hips?.32:(head?.3:.2),orig:{p:b.position.clone(),q:b.quaternion.clone()}}); };
    const gen=!e.mesh.userData.model;
    if(!gen){ for(const name of BONES){ const b=bn(e.mesh,name); if(b)mk(b,name,name==='hips',name==='head',DELAY[name]||0); } if(P.length<4)return false; P.sort((a,b)=>(b.hips?1:0)-(a.hips?1:0)); }
    else { const L=genParts(e); if(!L)return false; let top=null,ty=-1e9; L.forEach(o=>{ const y=o.getWorldPosition(_v).y; if(y>ty){ ty=y; top=o; } }); L.forEach((o,i)=>mk(o,'g'+i,false,o===top,(o===top?.55:0)+i*.06)); }
    e.mesh.traverse(o=>{ if(o.isMesh)o.frustumCulled=false; });
    e.apart={t:0,P,gen,dead:!!dead,wrong:dead?null:(Math.random()<.4?(Math.random()<.6?'back':'arms'):null)}; e.wrong=null; e.apartAt=state.time; e.anim.moving=false; e.windup=null; e.charge=null; e.dance=0; e.pied=0; if(typeof markHide==='function')markHide(e);
    sfx('smash'); setTimeout(()=>sfx('hit'),120); burst(V3(e.pos.x,.6,e.pos.z),6,0xe8e2d0,.12,5); floatText(e.pos,pick(['KLÕKS!','KONDID LAIALI!','PRÕKS!','KLÕBIN!']),'big');
    if(!dead&&Math.random()<.85)setTimeout(()=>{ if(e.alive&&e.apart)say(e,pick(SAY_APART)); },450+Math.random()*450);
    return true; }
  function stepApart(e,dt){ const A=e.apart; if(!A)return; A.t+=dt; const crawl=A.dead?99:1.6;
    if(A.t<crawl){ for(const q of A.P){ q.v.y-=22*dt; q.wp.addScaledVector(q.v,dt);
        if(q.wp.y<q.r){ q.wp.y=q.r; if(q.v.y<-3&&!A.dead)sfx('hit'); q.v.y=q.v.y<-2?-q.v.y*.35:0; q.v.x*=.75; q.v.z*=.75; if(q.head){ const sp=Math.hypot(q.v.x,q.v.z); q.w.set(q.v.z,0,-q.v.x).multiplyScalar(1/q.r); if(sp<.2)q.w.multiplyScalar(.8); } else q.w.multiplyScalar(.55); }
        _v.copy(q.wp); resolve(_v,q.r); q.wp.x=_v.x; q.wp.z=_v.z;
        const wl=q.w.length(); if(wl>.01){ _q.setFromAxisAngle(_v.copy(q.w).divideScalar(wl),wl*dt); q.wq.premultiply(_q); }
        if(A.dead&&A.t>1.7)q.wp.y-=dt*.7; }
      for(const q of A.P)setWorld(q.b,q.wp,q.wq); return; }
    if(!A.from){ A.from=true; for(const q of A.P){ q.fp=q.b.position.clone(); q.fq=q.b.quaternion.clone(); q.tp=q.orig.p.clone(); q.tq=q.orig.q.clone(); }
      if(A.wrong==='back'){ const h=A.P.find(q=>q.head); h.tq.multiply(QY); }
      if(A.wrong==='arms'){ let l=A.P.find(q=>q.name==='upperarm.l'), r=A.P.find(q=>q.name==='upperarm.r'); if(A.gen){ const c=A.P.filter(q=>!q.head); l=c[0]; r=c[c.length-1]; } if(l&&r&&l!==r){ const t=l.tp; l.tp=r.tp; r.tp=t; } } }
    const T=A.t-crawl; let done=true;
    for(const q of A.P){ const k=clamp((T-(q.delay||0))/.7,0,1); if(k<1)done=false; const s=k*k*(3-2*k);
      q.b.position.lerpVectors(q.fp,q.tp,s); q.b.quaternion.slerpQuaternions(q.fq,q.tq,s);
      if(k>0&&k<1){ _q.setFromAxisAngle(_v.set(0,0,1),Math.sin(T*28+q.r*40)*.35*(1-s)); q.b.quaternion.multiply(_q); }
      if(k>=1&&!q.arrived){ q.arrived=true; sfx('hit'); } }
    if(done){ const w=A.wrong; e.apart=null; const u=e.mesh.userData; if(u.model){ u.oneShot=null; u.cur=null; animLoop(e,'idle'); } e.stun=Math.max(e.stun||0,.3);
      if(w){ e.wrong=u.model?w:null; floatText(e.pos,'???','big'); setTimeout(()=>{ if(e.alive)say(e,pick(SAY_WRONG)); },300); } } }
  function wrongPose(e){ const m=e.mesh; if(e.wrong==='back'){ const h=bn(m,'head'); if(h)h.quaternion.multiply(QY); }
    else if(e.wrong==='arms'){ const l=bn(m,'upperarm.l'), r=bn(m,'upperarm.r'); if(l&&r){ _v.copy(l.position); l.position.copy(r.position); r.position.copy(_v); } } }
  const DEADG=[];
  function deadGen(e){ if(!e.mesh.parent)scene.add(e.mesh); if(e.bar)e.bar.sp.visible=false; DEADG.push({e,t:0}); }
  function updateDeadG(dt){ for(let i=DEADG.length-1;i>=0;i--){ const d=DEADG[i]; d.t+=dt; stepApart(d.e,dt); if(d.t>2.4){ scene.remove(d.e.mesh); d.e.apart=null; DEADG.splice(i,1); } } }
  function deadMixer(e){ const u=e.mesh.userData, real=u.mixer; if(real.__v61)return; const f=Object.create(real); f.__v61=true; f.update=dt=>stepApart(e,dt); u.mixer=f; }

  /* ================= PIRUKAD ================= */
  const pies=[];
  function pieMesh(){ const src=GLTF.i_pirukas; if(src){ const m=src.scene.clone(); m.traverse(o=>{ if(o.isMesh)o.castShadow=true; }); return m; }
    const g=new THREE.Group(); g.add(new THREE.Mesh(new THREE.CylinderGeometry(.19,.15,.07,16),new THREE.MeshStandardMaterial({color:0xd99a4a}))); const c=new THREE.Mesh(new THREE.SphereGeometry(.16,12,8),new THREE.MeshStandardMaterial({color:0xfffaf0})); c.scale.y=.5; c.position.y=.06; g.add(c); return g; }
  function throwPie(owner,dir,team,tgtPos){ const m=pieMesh(); m.scale.setScalar(team==='p'?1.7:1.5); const pos=owner.pos.clone().add(V3(0,team==='p'?(owner.height||2.6)*.55:(owner.height||2.4)*.6,0)).addScaledVector(dir,.9);
    let v; if(tgtPos){ const dx=tgtPos.x-pos.x, dz=tgtPos.z-pos.z, d=Math.hypot(dx,dz)||1, sp=12, t=d/sp; v=V3(dx/d*sp,(1.4-pos.y+.5*14*t*t)/t,dz/d*sp); } else v=dir.clone().multiplyScalar(17).add(V3(0,2.6,0));
    m.position.copy(pos); scene.add(m); pies.push({m,pos,v,team,owner,t:0,spin:V3(dir.z,0,-dir.x).normalize()}); sfx('woosh'); }
  function cream(e,on){ if(on){ if(e.cream)return; let h=e.mesh.userData.model?bn(e.mesh,'head'):null, sc; if(h)sc=1/((e.mesh.userData.M&&e.mesh.userData.M.scale)||1); else { h=e.mesh; sc=1/(e.mesh.scale.x||1); } const g=new THREE.Group(); const mt=new THREE.MeshStandardMaterial({color:0xfffaf0,roughness:.45});
      const a=new THREE.Mesh(new THREE.IcosahedronGeometry(.42*sc,2),mt); a.scale.set(1.15,.85,1.15); a.position.y=.3*sc; g.add(a);
      for(let k=0;k<5;k++){ const d=new THREE.Mesh(new THREE.SphereGeometry(.1*sc,8,6),mt); const an=k*1.25; d.position.set(Math.sin(an)*.38*sc,(.05-k*.03)*sc,Math.cos(an)*.38*sc); d.scale.y=1.8; g.add(d); }
      const ch=new THREE.Mesh(new THREE.SphereGeometry(.08*sc,10,8),new THREE.MeshStandardMaterial({color:0xd81a2a,roughness:.3})); ch.position.y=.68*sc; g.add(ch); if(h===e.mesh)g.position.y=(e.height||2.4)*.82*sc; h.add(g); e.cream=g; }
    else if(e.cream){ e.cream.parent&&e.cream.parent.remove(e.cream); e.cream=null; } }
  function hitPie(t,pi){ splatSnd(); puff(pi.pos,{color:0xfffaf0,size:1.2,n:8,speed:2.2,life:.6,y:pi.pos.y}); floatText(t.pos,pick(['PLÄRTS!','NÄKKU!','MÕMM!','KOOR!']),'big');
    if(t.team==='e'){ if(t.selfie)selfieEnd(t,true); damage(t,120,pi.owner); if(!t.alive)return; t.pied=4.5; t.dance=0; t.windup=null; t.charge=null; if(typeof markHide==='function')markHide(t); cream(t,true); if(Math.random()<.6)setTimeout(()=>{ if(t.alive)say(t,pick(['Ma ei näe midagi!','Mmmh… kirss?','Kes kustutas tule?','Appi, koor!'])); },300); }
    else { if(t.invuln>0)return; damage(t,SET.diff<.5?20:90,pi.owner); splatAdd(t); } }
  function updatePies(dt){ for(let i=pies.length-1;i>=0;i--){ const pi=pies[i]; pi.t+=dt; pi.v.y-=14*dt; pi.pos.addScaledVector(pi.v,dt); pi.m.position.copy(pi.pos); pi.m.rotateOnWorldAxis(pi.spin,dt*9); let hit=null;
      for(const e of ents){ if(!e.alive||e.team===pi.team||e.peaceful)continue; if(Math.hypot(e.pos.x-pi.pos.x,e.pos.z-pi.pos.z)<e.radius+.45&&pi.pos.y<(e.height||2.5)+.4&&pi.pos.y>-.2){ hit=e; break; } }
      if(hit){ hitPie(hit,pi); scene.remove(pi.m); pies.splice(i,1); continue; }
      if(pi.pos.y<.1||blocked(pi.pos.x,pi.pos.z,.15)||pi.t>4){ splatSnd(); puff(V3(pi.pos.x,Math.max(.1,pi.pos.y),pi.pos.z),{color:0xfffaf0,size:1,n:6,speed:1.6,life:.5,y:Math.max(.2,pi.pos.y)}); scene.remove(pi.m); pies.splice(i,1); } } }
  function pieWander(e,dt){ e.pied-=dt; e.cd=Math.max(e.cd,.4); e.stun-=dt; e.invuln-=dt; if(!e.pw||Math.random()<dt*.7){ const a=Math.random()*6.28; e.pw=V3(Math.sin(a),0,Math.cos(a)); }
    const sp=e.bot.speed*.55, px=e.pos.x, pz=e.pos.z; e.pos.addScaledVector(e.pw,sp*dt); e.pos.addScaledVector(e.kb,dt); e.kb.multiplyScalar(Math.max(0,1-8*dt)); resolve(e.pos,e.radius);
    if(Math.hypot(e.pos.x-px,e.pos.z-pz)<sp*dt*.3&&state.time-(e.bonkT||-9)>.7){ e.bonkT=state.time; floatText(e.pos,'BONK!',''); sfx('hit'); const a=Math.random()*6.28; e.pw.set(Math.sin(a),0,Math.cos(a)); }
    e.facing=Math.atan2(e.pw.x,e.pw.z)+Math.sin(state.time*9)*.4; e.anim.moving=true; if(e.pied<=0){ cream(e,false); e.pw=null; } }

  /* --- koor ekraanil --- */
  const SPLAT_IMG=[0,1,2].map(v=>{ const c=document.createElement('canvas'); c.width=c.height=256; const g=c.getContext('2d'); const R=(a,b)=>a+Math.random()*(b-a);
    g.fillStyle='#fffaf0'; g.shadowColor='rgba(0,0,0,.25)'; g.shadowBlur=10; g.beginPath(); g.arc(128,118,62,0,7); g.fill();
    for(let k=0;k<11;k++){ const a=k/11*6.28+R(-.2,.2), d=R(55,92); g.beginPath(); g.arc(128+Math.cos(a)*d,118+Math.sin(a)*d,R(14,30),0,7); g.fill(); }
    for(let k=0;k<5;k++){ const x=R(70,190); g.beginPath(); g.moveTo(x-9,150); g.lineTo(x+9,150); g.lineTo(x+5,150+R(40,95)); g.arc(x,150+R(40,95),8,0,3.14); g.fill(); }
    g.shadowBlur=0; g.fillStyle='rgba(255,236,200,.7)'; g.beginPath(); g.arc(112,100,26,0,7); g.fill();
    if(v!==2){ g.fillStyle='#d81a2a'; g.beginPath(); g.arc(R(110,150),R(95,125),15,0,7); g.fill(); g.fillStyle='rgba(255,255,255,.7)'; g.beginPath(); g.arc(136,104,4,0,7); g.fill(); }
    return c.toDataURL(); });
  function viewRect(p){ const W=innerWidth,H=innerHeight; if(typeof V58!=='undefined'&&V58.gOn&&V58.gOn())return p.idx===1?[0,0,W,H]:null; const n=state.players.length; const i=state.players.indexOf(p); if(i<0)return null; return [i*W/n,0,W/n,H]; }
  function splatAdd(p){ const r=viewRect(p); if(!r)return; p.splats=p.splats||[]; const n=SET.fpv?2:1;
    for(let k=0;k<n;k++){ const im=document.createElement('img'); im.src=pick(SPLAT_IMG); im.className='sp'; const s=r[2]*rand(.38,.62); im.style.width=s+'px'; im.style.left=(r[0]+rand(-.1,.9)*r[2]-s*.3)+'px'; im.style.top=(rand(-.05,.55)*r[3])+'px'; const rot=rand(-30,30); im.style.transform=`rotate(${rot}deg)`; im.dataset.rot=rot; splatBox.appendChild(im);
      requestAnimationFrame(()=>requestAnimationFrame(()=>{ im.style.transform=`translateY(${rand(30,70)}px) rotate(${rot}deg)`; })); p.splats.push(im);
      setTimeout(()=>splatWipe(p,im),7000+k*600); } }
  function splatWipe(p,im){ if(!p.splats)return; im=im||p.splats[0]; if(!im)return; const i=p.splats.indexOf(im); if(i<0)return; p.splats.splice(i,1); im.classList.add('wipe'); im.style.transform=`translate(${rand(-1,1)>0?'':'-'}120%,10%) rotate(${im.dataset.rot}deg)`; setTimeout(()=>im.remove(),300); }
  function splatClear(){ splatBox.innerHTML=''; for(const p of state.players)p.splats=[]; }

  /* ================= KUMMIKANA JA PIRUKAS (korjatavad) ================= */
  ITEMS.chicken={name:'KUMMIKANA!',color:0xffe25a,model:'i_kummikana',scale:1.6,on(p){ giveWeapon(p,'chicken'); }};
  ITEMS.pie={name:'PIRUKAD ×3',color:0xfff1d0,model:'i_pirukas',scale:1.6,on(p){ giveWeapon(p,'pie'); }};
  DROP_W.chicken=3; DROP_W.pie=3;
  const _swl=spawnWaveLoot; spawnWaveLoot=function(){ _swl(); if(Math.random()<.45)spawnPickup(Math.random()<.5?'chicken':'pie',randomFloorSpot()); };
  function heldMesh(kind){ const src=GLTF[kind==='chicken'?'i_kummikana':'i_pirukas']; if(src){ const m=src.scene.clone(); m.traverse(o=>{ if(o.isMesh)o.castShadow=true; }); return m; } return kind==='pie'?pieMesh():new THREE.Mesh(new THREE.SphereGeometry(.2,10,8),new THREE.MeshStandardMaterial({color:0xffe25a})); }
  function giveWeapon(p,kind){ dropWeapon(p); p.weapon=kind==='chicken'?{kind,t:16}:{kind,n:3,t:30}; const u=p.mesh.userData; const slot=bn(p.mesh,'handslot.l')||bn(p.mesh,'hand.l'); const m=heldMesh(kind);
    if(slot){ const s=1/((u.M&&u.M.scale)||1); m.scale.setScalar((kind==='chicken'?1.3:1.4)*s); if(kind==='chicken')m.rotation.set(Math.PI,0,0); slot.add(m); } else { m.scale.setScalar(kind==='chicken'?1.3:1.4); m.position.set(-.7,(p.height||2.6)*.5,.3); p.mesh.add(m); }
    p.weapon.m=m; showMsg('',kind==='chicken'?'KUMMIKANA! löö vastaseid':'PIRUKAD! viska näkku',1.4); if(kind==='chicken')squeak(); }
  function dropWeapon(p){ if(p.weapon&&p.weapon.m&&p.weapon.m.parent)p.weapon.m.parent.remove(p.weapon.m); p.weapon=null; }
  function weaponAttack(p,a){ const W=p.weapon; if(!W)return; const d=(a&&a.isVector3?a.clone():fwd(p)); d.y=0; if(d.lengthSq()<.001)d.copy(fwd(p)); d.normalize(); p.facing=Math.atan2(d.x,d.z); p.anim.swing=.3;
    if(W.kind==='chicken'){ squeak(); arcFx(p.pos,d,3.6,0xffe25a); let n=0;
      for(const e of foes(p.team)){ if(e.peaceful)continue; const dx=e.pos.x-p.pos.x, dz=e.pos.z-p.pos.z, dd=Math.hypot(dx,dz); if(dd>3.6+e.radius)continue; if(dd>.5&&(dx*d.x+dz*d.z)/dd<.25)continue;
        p._chicken=true; damage(e,e.type==='kuningas'?260:380,p); p._chicken=false; n++; const k=e.type==='kuningas'?4:16; e.kb.set(d.x*k,0,d.z*k); e.stun=Math.max(e.stun||0,.6);
        floatText(e.pos,pick(['PIIKS!','KUÄÄÄK!','KÄGA-KÄGA!','PIIIKS!']),'big'); burst(V3(e.pos.x,1,e.pos.z),5,0xffe25a,.1,6); }
      if(n)shake(.12); }
    else { throwPie(p,d,'p'); W.n--; if(W.n<=0)setTimeout(()=>{ if(p.weapon===W)dropWeapon(p); },150); } }
  function weaponHero(H,W){ const h=Object.create(H); h.attack=Object.assign({},H.attack,{cd:W.kind==='chicken'?.42:.5,range:W.kind==='chicken'?3.6:12}); h.doAttack=weaponAttack; return h; }

  /* ================= TANTSULAHING ================= */
  let D=null;
  function danceStart(p){ if(state.mode!=='play'||D)return; const ds=foes(p.team).filter(e=>!e.peaceful&&e.type!=='kuningas'&&!e.apart&&!e.selfie&&Math.hypot(e.pos.x-p.pos.x,e.pos.z-p.pos.z)<13); if(!ds.length)return;
    for(const e of ds){ e.dance=40; e.think=0; e.pied=0; cream(e,false); }
    const light=new THREE.PointLight(0xff4fd0,2.2,16); scene.add(light); D={p,ds,t:0,next:2.4,light,beat:0,n0:ds.length}; showMsg('','TANTSULAHING!',1.2); }
  function danceTick(p,dt){ if(!D||D.p!==p)return; D.t+=dt; const live=D.ds.filter(e=>e.alive&&e.dance>0); D.ds=live;
    if(live.length&&D.t<15)p.dancing=Math.max(p.dancing,.6);
    const a=D.t*2.2; D.light.position.set(p.pos.x+Math.cos(a)*4,4,p.pos.z+Math.sin(a)*4); D.light.color.setHSL((D.t*.35)%1,1,.55);
    D.beat-=dt; if(D.beat<=0){ D.beat=.46; sfx(Math.floor(D.t/.46)%2?'hit':'coin'); ringFx(p.pos,3.2,new THREE.Color().setHSL((D.t*.35)%1,1,.6).getHex()); }
    for(const e of live){ if(!e.mesh.userData.model){ e.mesh.rotation.z=Math.sin(D.t*10+e.pos.x)*.25; } }
    D.next-=dt; if(D.next<=0&&live.length){ D.next=rand(1.1,1.7); const e=pick(live); e.dance=0; if(!e.mesh.userData.model)e.mesh.rotation.z=0; if(Math.random()<.7)say(e,pick(['Ei jaksa enam!','Mu põlved!','Sa võitsid…','Ma pean istuma.','Liiga hea!','Kondid valutavad!']));
      if(!apart(e,dirFrom(p,e))){ e.stun=Math.max(e.stun||0,1.2); if(e.mesh.userData.model)animOnce(e,'hit',.5); }
      spawnPickup('coin',e.pos.clone()); state.score+=50; floatText(e.pos,'+50','');
      if(live.length===1){ showMsg('TANTSUKUNINGAS!','kõik väsisid ära',1.8); sfx('super'); state.score+=100; p.dancing=Math.min(p.dancing,.8); } } }
  function danceStop(p){ if(!D||D.p!==p)return; for(const e of D.ds){ if(e.alive&&e.dance>0){ e.dance=Math.min(e.dance,.25); if(!e.mesh.userData.model)e.mesh.rotation.z=0; } }
    if(D.ds.length&&Math.random()<.5)say(pick(D.ds),pick(['Hei, miks sa lõpetasid?','Ma alles hakkasin!','Igav.']));
    scene.remove(D.light); D=null; }

  /* ================= SELFIE-LUUKERE ================= */
  let selfieCool=18;
  function phoneMesh(){ const src=GLTF.i_telefon; if(src){ const m=src.scene.clone(); m.scale.setScalar(3); return m; } return new THREE.Mesh(new THREE.BoxGeometry(.25,.5,.05),new THREE.MeshStandardMaterial({color:0xff4fa3})); }
  function selfieTry(){ const p=state.players.find(q=>q.alive); if(!p)return;
    const c=foes('p').filter(e=>e.type!=='kuningas'&&e.type!=='rott'&&e.type!=='pommar'&&!e.peaceful&&!e.apart&&!(e.pied>0)&&!(e.dance>0)&&!e.selfie&&!e.windup).map(e=>{ const dx=e.pos.x-p.pos.x,dz=e.pos.z-p.pos.z,d=Math.hypot(dx,dz); const f=aimFwd(p); return {e,d,dot:(dx*f.x+dz*f.z)/(d||1)}; }).filter(o=>o.d>4.5&&o.d<12&&o.dot>.55).sort((a,b)=>a.d-b.d);
    if(!c.length){ selfieCool=4; return; } const e=c[0].e; selfieCool=rand(28,45);
    const ph=phoneMesh(); const stick=new THREE.Mesh(new THREE.CylinderGeometry(.03,.03,1,6),new THREE.MeshStandardMaterial({color:0x222222,roughness:.5})); scene.add(ph); scene.add(stick);
    e.selfie={t:0,p,ph,stick,step:0}; e.anim.moving=false; if(e.mesh.userData.model)animLoop(e,'dance',.8); say(e,pick(['Selfie!','Oota, teeme pilti!','Naerata!','Hetk, see läheb Instasse!','Ühispilt!'])); }
  function selfiePos(e){ const S=e.selfie, h=e.height||2.4; const f=V3(Math.sin(e.facing),0,Math.cos(e.facing)); const ph=V3(e.pos.x+f.x*2.7,h*1.25,e.pos.z+f.z*2.7); const sh=V3(e.pos.x+f.x*.3,h*.62,e.pos.z+f.z*.3); return {ph,sh,f}; }
  function selfieStep(e,dt){ const S=e.selfie, p=S.p; S.t+=dt; e.cd=Math.max(e.cd,.5); e.stun-=dt; e.invuln-=dt; e.anim.moving=false;
    if(p&&p.alive)e.facing=Math.atan2(e.pos.x-p.pos.x,e.pos.z-p.pos.z); const {ph,sh}=selfiePos(e);
    S.ph.position.copy(ph); S.ph.lookAt(V3(e.pos.x,(e.height||2.4)*.85,e.pos.z)); S.ph.rotateY(Math.PI); S.stick.position.copy(sh).add(ph).multiplyScalar(.5); S.stick.scale.y=sh.distanceTo(ph); S.stick.quaternion.setFromUnitVectors(V3(0,1,0),ph.clone().sub(sh).normalize());
    const marks=[[.6,'3'],[1.2,'2'],[1.8,'1']]; if(S.step<3&&S.t>marks[S.step][0]){ floatText(e.pos,marks[S.step][1],'big'); sfx('coin'); S.step++; }
    if(S.step===3&&S.t>2.4){ S.step=4; selfieShot(e); }
    if(S.t>3.4)selfieEnd(e,false); }
  function selfieShot(e){ const S=e.selfie, p=S.p; flash(); sfx('laser'); const L=new THREE.PointLight(0xffffff,6,10); L.position.copy(S.ph.position); scene.add(L); setTimeout(()=>scene.remove(L),140);
    let url=null; try{ url=snapFrom(S.ph.position,V3(e.pos.x,(e.height||2.4)*.85,e.pos.z).lerp(V3(p.pos.x,(p.height||2.6)*.6,p.pos.z),.28),[S.ph,S.stick]); }catch(err){ console.warn('selfie',err); }
    if(url)polaroid(url,pick(['#luukere #möll','#mina ja mu sõber','#kondid #selfie','#parim päev','#ilma filtrita'])); }
  function selfieEnd(e,ruined){ const S=e.selfie; if(!S)return; scene.remove(S.ph); scene.remove(S.stick); e.selfie=null; if(e.mesh.userData.model&&e.alive){ e.mesh.userData.oneShot=null; animLoop(e,'idle'); }
    if(ruined&&S.step<4&&e.alive)say(e,pick(['Mu pilt!','Ei-ei, ma pilgutasin!','Rikkusid ära!'])); else if(!ruined&&Math.random()<.5&&e.alive)setTimeout(()=>{ if(e.alive)say(e,pick(['Jess! Sa jäid hästi välja.','Hmm, mu parem pool on teine.','Saadan emale.'])); },200); }
  function snapFrom(pos,look,hide){ const w=480,h=360; const cam=new THREE.PerspectiveCamera(55,w/h,.1,200); cam.position.copy(pos); cam.lookAt(look);
    const hidden=[]; const hideIt=o=>{ if(o&&o.visible){ o.visible=false; hidden.push(o); } }; (hide||[]).forEach(hideIt); ents.forEach(o=>{ if(o.bar)hideIt(o.bar.sp); if(o.mark)hideIt(o.mark); if(o.vm)hideIt(o.vm); if(o.bubble)hideIt(o.bubble.sp); }); texts.forEach(t=>hideIt(t.sp));
    const rt=new THREE.WebGLRenderTarget(w,h); rt.texture.encoding=THREE.sRGBEncoding; const tm=renderer.toneMapping; renderer.toneMapping=THREE.ACESFilmicToneMapping;
    renderer.setRenderTarget(rt); renderer.setScissorTest(false); renderer.setViewport(0,0,w,h); renderer.clear(); renderer.render(scene,cam);
    const px=new Uint8Array(w*h*4); renderer.readRenderTargetPixels(rt,0,0,w,h,px); renderer.setRenderTarget(null); renderer.toneMapping=tm; rt.dispose(); hidden.forEach(o=>o.visible=true);
    const cv=document.createElement('canvas'); cv.width=w; cv.height=h; const g=cv.getContext('2d'); const img=g.createImageData(w,h); for(let y=0;y<h;y++)img.data.set(px.subarray((h-1-y)*w*4,(h-y)*w*4),y*w*4); g.putImageData(img,0,0); return cv.toDataURL('image/jpeg',.88); }
  function polaroid(url,cap){ const d=document.createElement('div'); d.className='v61Pol'; d.innerHTML='<img alt=""><b></b>'; d.querySelector('img').src=url; d.querySelector('b').textContent=cap; d.title='Klõpsa, et salvestada';
    d.addEventListener('pointerdown',ev=>{ ev.stopPropagation(); download(url,'moll-selfie'); }); document.body.appendChild(d); requestAnimationFrame(()=>requestAnimationFrame(()=>d.classList.add('on')));
    setTimeout(()=>{ d.classList.remove('on'); setTimeout(()=>d.remove(),600); },3600); }
  let DL=null; try{ if(window.claude&&window.claude.use)window.claude.use('downloads').then(d=>{ DL=d; }).catch(()=>{}); }catch(_){}
  function download(url,name){ if(DL){ const t=new Date(), z=n=>String(n).padStart(2,'0'); const ext=url.startsWith('data:image/png')?'png':'jpg'; const bin=atob(url.split(',')[1]), u8=new Uint8Array(bin.length); for(let i=0;i<bin.length;i++)u8[i]=bin.charCodeAt(i);
      DL.save({filename:`${name}-${t.getFullYear()}${z(t.getMonth()+1)}${z(t.getDate())}-${z(t.getHours())}${z(t.getMinutes())}${z(t.getSeconds())}.${ext}`,data:new Blob([u8])}).catch(()=>{}); return; }
    const a=document.createElement('a'); const t=new Date(); const z=n=>String(n).padStart(2,'0'); a.download=`${name}-${t.getFullYear()}${z(t.getMonth()+1)}${z(t.getDate())}-${z(t.getHours())}${z(t.getMinutes())}${z(t.getSeconds())}.${url.startsWith('data:image/png')?'png':'jpg'}`; a.href=url; document.body.appendChild(a); a.click(); a.remove(); }

  /* ================= AEGLUUBIS KORDUS ================= */
  const RICH=!LITE, R={on:false}, REC=[], REC_MAX=RICH?240:120, NODES=new WeakMap(), LIVE=.95; let GT=0;
  const nodesOf=o=>{ let L=NODES.get(o); if(!L){ L=[]; o.traverse(n=>{ if(!n.isLight&&(n===o||!n.isSprite))L.push(n); }); NODES.set(o,L); } return L; };
  const POOL=new Map(); const take=n=>{ const a=POOL.get(n); return a&&a.length?a.pop():new Float32Array(n); }, give=d=>{ let a=POOL.get(d.length); if(!a)POOL.set(d.length,a=[]); if(a.length<160)a.push(d); };
  const fades=o=>o.material&&!Array.isArray(o.material)&&o.material.transparent;
  function grab(o){ const L=nodesOf(o), d=take(L.length*10); for(let k=0;k<L.length;k++){ const n=L[k], b=k*10; n.position.toArray(d,b); d[b+3]=n.rotation.x; d[b+4]=n.rotation.y; d[b+5]=n.rotation.z; n.scale.toArray(d,b+7); } if(d.length)d[6]=fades(o)?o.material.opacity:1; return {o,inS:!!o.parent,vis:o.visible,d}; }
  function put(f){ const L=nodesOf(f.o), d=f.d; for(let k=0;k<L.length&&k*10<d.length;k++){ const n=L[k], b=k*10; n.position.fromArray(d,b); n.rotation.set(d[b+3],d[b+4],d[b+5]); n.scale.fromArray(d,b+7); } if(d.length&&fades(f.o))f.o.material.opacity=d[6]; }
  const _e=new THREE.Euler();
  function mix(f,g,k){ const L=nodesOf(f.o), a=f.d, c=g.d; if(a.length!==c.length||(a[0]-c[0])**2+(a[2]-c[2])**2>6){ put(f); return; }
    for(let i=0;i<L.length&&i*10<a.length;i++){ const n=L[i], b=i*10; n.position.set(a[b]+(c[b]-a[b])*k,a[b+1]+(c[b+1]-a[b+1])*k,a[b+2]+(c[b+2]-a[b+2])*k);
      if(a[b+3]===c[b+3]&&a[b+4]===c[b+4]&&a[b+5]===c[b+5])n.rotation.set(a[b+3],a[b+4],a[b+5]); else { _q.setFromEuler(_e.set(a[b+3],a[b+4],a[b+5])); _q2.setFromEuler(_e.set(c[b+3],c[b+4],c[b+5])); n.quaternion.copy(_q).slerp(_q2,k); }
      n.scale.set(a[b+7]+(c[b+7]-a[b+7])*k,a[b+8]+(c[b+8]-a[b+8])*k,a[b+9]+(c[b+9]-a[b+9])*k); }
    if(a.length&&fades(f.o))f.o.material.opacity=a[6]+(c[6]-a[6])*k; }
  function tracked(){ const T=[]; for(const e of ents)if(e.mesh)T.push(e.mesh); for(const pi of pies)T.push(pi.m); for(const pr of projs)if(pr.m)T.push(pr.m);
    if(RICH){ for(const g of V52.gibs)T.push(g.m); for(const p of parts)T.push(p.m); } return T; }
  function record(g){ if(!(g>0))return; GT+=g; const F=tracked().map(grab); F.t=GT; REC.push(F); while(REC.length>REC_MAX&&!R.on){ for(const f of REC.shift())give(f.d); } }
  const hideTexts=()=>{ for(const t of texts)t.sp.visible=false; for(const e of ents)if(e.bubble)e.bubble.sp.visible=false; };
  function replayStart(e){ if(state.mode!=='play'||R.on||guest()||online()||state.waveDone===state.wave)return; state.waveDone=state.wave; const p0=state.players[0]; state.slowmo=0;
    Object.assign(R,{on:true,phase:'live',t:0,tg:e.pos.clone(),who:e,pp:p0?p0.pos.clone():null,K:REC.length,hit:false,skip:false,stamped:false,endT:0,stop:0,cut:0,cp:null,shk:0,tr:0}); document.body.classList.add('v61rep'); }
  function replayAbort(){ R.on=false; document.body.classList.remove('v61rep'); }
  function freeze(){ const F=REC.slice(), N=F.length, K=Math.min(N-1,R.K); R.phase='play'; R.t=0; R.frames=F; R.tK=F[K].t; let i0=0; while(i0<K-2&&F[i0].t<R.tK-1.25)i0++; R.i=i0; R.gt=F[i0].t; R.tEnd=F[N-1].t;
    R.all=new Set(); for(let i=i0;i<N;i++){ const m=F[i].map=new Map(); for(const f of F[i]){ m.set(f.o,f); R.all.add(f.o); } } tracked().forEach(o=>R.all.add(o));
    R.now=[...R.all].map(grab); R.cull=[]; for(const o of R.all)o.traverse(n=>{ if(n.isSkinnedMesh&&n.frustumCulled){ n.frustumCulled=false; R.cull.push(n); } }); R.hid=[]; const hide=o=>{ if(o&&o.visible){ o.visible=false; R.hid.push(o); } };
    ents.forEach(o=>{ if(o.bar)hide(o.bar.sp); if(o.mark)hide(o.mark); if(o.bubble)hide(o.bubble.sp); }); texts.forEach(t=>hide(t.sp));
    puffs.forEach(p=>hide(p.sp)); fx.forEach(f=>hide(f.m)); if(!RICH){ parts.forEach(p=>hide(p.m)); for(const g of V52.gibs)hide(g.m); }
    for(const p of state.players){ p.setOpacity(1); } camPlan(); fxOn(); bars.classList.add('on'); rec.style.display='block'; document.body.classList.add('v61rep','v61play'); sfx('woosh'); }
  function showAt(gt){ const F=R.frames; while(R.i<F.length-2&&F[R.i+1].t<=gt)R.i++; const A=F[R.i], B=F[R.i+1], k=B&&B.t>A.t?clamp((gt-A.t)/(B.t-A.t),0,1):0;
    for(const f of A){ if(f.inS&&!f.o.parent)scene.add(f.o); f.o.visible=f.inS&&f.vis; const g=k>0&&B.map.get(f.o); if(g&&g.inS)mix(f,g,k); else put(f); f.o.updateMatrixWorld(true); }
    for(const o of R.all)if(!A.map.has(o))o.visible=false; for(const p of state.players)if(p.alive)p.mesh.visible=true; }
  function unfreeze(){ R.cull.forEach(n=>n.frustumCulled=true); R.cull=null; for(const f of R.now){ if(!f.inS&&f.o.parent)f.o.parent.remove(f.o); f.o.visible=f.vis; put(f); } R.hid.forEach(o=>o.visible=true); R.on=false; R.frames=null; R.now=null; R.all=null; R.who=null; fxOff();
    document.body.classList.remove('v61rep','v61play'); bars.classList.remove('on'); rec.style.display='none'; lines.classList.remove('on'); spdEl.style.display='none'; setTimeout(()=>stamp.classList.remove('on'),900);
    for(const p of state.players){ p.camPos=null; if(p.cam){ p.cam.fov=50; p.cam.updateProjectionMatrix(); } } REC.length=0; }
  const speedAt=t=>t<-.3?1:t<-.04?1-(t+.3)/.26*.9:t<.1?.1:t<.45?.1+(t-.1)/.35*.3:Math.min(1,.4+(t-.45)*1.5);
  function replayTick(dt){ if(!R.on)return; R.t+=dt;
    if(R.phase==='live'){ hideTexts(); if(R.t>LIVE){ if(REC.length<14||R.K<4||REC.length-R.K<4)replayAbort(); else freeze(); } return; }
    if(R.skip){ unfreeze(); return; }
    let sp=speedAt(R.gt-R.tK); if(R.stop>0){ R.stop-=dt; sp=0; } const g=dt*sp; R.gt=Math.min(R.tEnd,R.gt+g); showAt(R.gt);
    if(!R.hit&&R.gt>=R.tK){ R.hit=true; R.stop=.14; impact(); }
    fxStep(g,dt); const tau=R.gt-R.tK; lines.classList.toggle('on',R.hit&&tau<.3); spdEl.style.display=sp<.8?'block':'none';
    if(!R.stamped&&tau>.5){ R.stamped=true; stamp.textContent=pick(['SUPER!','VÕIT!','MÖLL!','VÄGEV!']); stamp.classList.add('on'); applause(); sfx('super'); }
    if(R.gt>=R.tEnd){ R.endT+=dt; if(R.endT>.8)unfreeze(); } }
  /* kaamera: lai plaan → lähivõte madalalt → tiir ümber lendavate tükkide → tagasi kaugele */
  function camPlan(){ const tg=R.tg, F=R.frames[Math.min(R.frames.length-1,R.K)], p0=state.players[0], f=p0&&F.map&&F.map.get(p0.mesh); let pp=f?V3(f.d[0],0,f.d[2]):R.pp;
    let dx=tg.x-(pp?pp.x:tg.x), dz=tg.z-(pp?pp.z:tg.z), L=Math.hypot(dx,dz); if(L<.3){ dx=0; dz=1; L=1; } R.dir=V3(dx/L,0,dz/L); R.dist=Math.min(L,8); R.a0=Math.atan2(-dx,-dz);
    const cost=(a,r,h)=>{ let n=0; for(let k=2;k<=5;k++)if(blockedCam(tg.x+Math.sin(a)*r*k/5,h,tg.z+Math.cos(a)*r*k/5,.3))n+=k; return n; };
    const cl=cost(R.a0+1.9,3.5,.9), cr=cost(R.a0-1.9,3.5,.9); R.side=cl<=cr?1:-1; R.high=Math.min(cl,cr)>4; R.c=V3(tg.x,1.1,tg.z); R.cam=null; R.cut=0; }
  const los=(px,py,pz,lx,ly,lz)=>{ for(let k=1;k<8;k++){ const q=k/8; if(blockedCam(px+(lx-px)*q,py+(ly-py)*q,pz+(lz-pz)*q,.25))return false; } return true; };
  function centre(){ const e=R.who, A=e&&e.apart; if(!A||!A.P.length)return _v.set(R.tg.x,1.1,R.tg.z); let x=0,y=0,z=0; for(const q of A.P){ q.b.getWorldPosition(_v); x+=_v.x; y+=_v.y; z+=_v.z; } const n=A.P.length; return _v.set(x/n,Math.max(.6,y/n),z/n); }
  function replayCam(){ if(!R.on||R.phase!=='play')return; const t=R.gt-R.tK, u=R.t, s=R.side, tg=R.tg; let cut,a,r,h,fov,lx=tg.x,ly=1.1,lz=tg.z;
    if(t<-.3){ cut=1; const m=R.dist*.5; lx=tg.x-R.dir.x*m; lz=tg.z-R.dir.z*m; a=R.a0+s*(1.3-u*.14); r=5+m; h=2.7+u*.2; fov=48; }
    else if(t<.12){ cut=2; if(R.cut!==2)R.u2=u; const w=u-R.u2; a=R.a0+s*(1.9+w*.07); r=3.5-Math.min(.5,w*.14); h=R.high?4.5:.85; ly=R.high?1:1.2; fov=38; R.a2=a; }
    else { cut=3; if(R.cut!==3)R.u3=u; const w=u-R.u3, k=clamp((t-.45)/.4,0,1); R.c.lerp(centre(),.08); lx=R.c.x; ly=R.c.y; lz=R.c.z; a=R.a2+s*w*.42; r=4.3+k*3.4; h=(R.high?4.5:1.5)+w*.25+k*2.2; fov=44+k*6; }
    const hard=cut!==R.cut&&cut<3; if(cut!==R.cut){ R.lift=0; if(cut<3&&!los(lx+Math.sin(a)*r,h,lz+Math.cos(a)*r,lx,ly,lz)){ const a2=2*R.a0-a; if(los(lx+Math.sin(a2)*r,h,lz+Math.cos(a2)*r,lx,ly,lz))R.side=-s; else R.lift=1; } if(R.side!==s){ R.cut=cut; return replayCam(); } }
    R.cut=cut; if(cut===3)R.lift=los(lx+Math.sin(a)*r,h,lz+Math.cos(a)*r,lx,ly,lz)?Math.max(0,R.lift-.02):1; if(R.lift>0){ h=Math.max(h,5.2); r=Math.min(r,cut===2?3:5.5); }
    const C=R.cam||(R.cam={p:V3(),l:V3(),f:fov}), px=lx+Math.sin(a)*r, pz=lz+Math.cos(a)*r, e=hard||!R.camSet?1:.12; R.camSet=true; C.p.x+=(px-C.p.x)*e; C.p.y+=(h-C.p.y)*e; C.p.z+=(pz-C.p.z)*e; C.l.x+=(lx-C.l.x)*e; C.l.y+=(ly-C.l.y)*e; C.l.z+=(lz-C.l.z)*e; C.f+=(fov-C.f)*e;
    const k=R.shk; for(const p of state.players){ if(!p.cam)continue; p.cam.position.set(C.p.x+rand(-k,k),C.p.y+rand(-k,k)*.6,C.p.z+rand(-k,k)); p.cam.lookAt(C.l.x,C.l.y,C.l.z); p.cam.fov=C.f-(R.punch||0)*5; p.cam.updateProjectionMatrix(); } }
  /* korduse oma efektid: sädemed, kondijäljed, lööklaine rõngas */
  const FXN=RICH?900:240; let FX=null;
  function fxOn(){ if(!FX){ const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(new Float32Array(FXN*3),3)); g.setAttribute('color',new THREE.BufferAttribute(new Float32Array(FXN*3),3));
      const m=new THREE.Points(g,new THREE.PointsMaterial({map:TEX_SOFT,size:.2,vertexColors:true,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,sizeAttenuation:true})); m.frustumCulled=false; m.renderOrder=950;
      const rg=new THREE.RingGeometry(.9,1,56); rg.rotateX(-Math.PI/2); const ring=new THREE.Mesh(rg,new THREE.MeshBasicMaterial({color:0xffe2a8,transparent:true,opacity:0,depthWrite:false,blending:THREE.AdditiveBlending,side:THREE.DoubleSide})); ring.renderOrder=949;
      const star=new THREE.Sprite(new THREE.SpriteMaterial({map:TEX_SOFT,color:0xfff3d0,transparent:true,opacity:0,depthWrite:false,depthTest:false,blending:THREE.AdditiveBlending})); star.renderOrder=951;
      FX={m,ring,star,v:new Float32Array(FXN*3),life:new Float32Array(FXN),max:new Float32Array(FXN),c:new Float32Array(FXN*3),gr:new Float32Array(FXN),n:0}; }
    FX.life.fill(0); FX.m.geometry.attributes.color.array.fill(0); FX.m.geometry.attributes.color.needsUpdate=true; FX.ring.visible=FX.star.visible=false; scene.add(FX.m,FX.ring,FX.star); R.camSet=false; R.punch=0; }
  function fxOff(){ if(FX)scene.remove(FX.m,FX.ring,FX.star); }
  function emit(x,y,z,vx,vy,vz,life,r,g,b,gr){ const P=FX, i=P.n, j=i*3; P.n=(i+1)%FXN; const a=P.m.geometry.attributes.position.array; a[j]=x; a[j+1]=y; a[j+2]=z; P.v[j]=vx; P.v[j+1]=vy; P.v[j+2]=vz; P.life[i]=P.max[i]=life; P.c[j]=r; P.c[j+1]=g; P.c[j+2]=b; P.gr[i]=gr; }
  function impact(){ const tg=R.tg, d=R.dir, x=tg.x-d.x*.3, y=1.15, z=tg.z-d.z*.3, n=RICH?170:60;
    for(let i=0;i<n;i++){ const a=rand(0,6.283), el=rand(-.3,1.3), s=rand(2,10), c=Math.cos(el)*s*.6; emit(x,y,z,d.x*s*.55+Math.cos(a)*c,Math.sin(el)*s*.7+1,d.z*s*.55+Math.sin(a)*c,rand(.3,.95),1,rand(.5,.9),rand(.12,.4),13); }
    for(let i=0;i<n/3;i++){ const a=rand(0,6.283), s=rand(.6,2.6); emit(x+rand(-.3,.3),rand(.2,1.6),z+rand(-.3,.3),Math.cos(a)*s,rand(.2,1.4),Math.sin(a)*s,rand(.7,1.3),.5,.48,.42,1.5); }
    FX.ring.position.set(tg.x,.07,tg.z); FX.ring.visible=true; FX.star.position.set(x,y,z); FX.star.visible=true; R.starT=0; R.shk=.22; R.punch=1;
    noise(1.1,(q,sr)=>{ for(let i=0;i<q.length;i++){ const t=i/sr; q[i]=(Math.sin(t*340*Math.exp(-t*5))*1.6+(Math.random()*2-1)*.5)*Math.exp(-t*4.5); } },110,.7,1); sfx('smash'); }
  function fxStep(g,dt){ const P=FX, a=P.m.geometry.attributes.position.array, c=P.m.geometry.attributes.color.array, tau=R.gt-R.tK;
    if(R.hit){ R.tr+=g; const step=RICH?.007:.016; if(R.tr>step){ R.tr=0; const e=R.who, A=e&&e.apart; if(A)for(const q of A.P){ q.b.getWorldPosition(_v); if(_v.y>.3)emit(_v.x,_v.y,_v.z,0,0,0,.2,.3,.42,.62,0); }
        if(RICH)for(const gb of V52.gibs){ const m=gb.m; if(m.visible&&m.parent&&m.position.y>.25)emit(m.position.x,m.position.y,m.position.z,0,0,0,.16,.42,.36,.24,0); } } }
    for(let i=0;i<FXN;i++){ if(P.life[i]<=0)continue; const j=i*3; P.life[i]-=g; if(P.life[i]<=0){ c[j]=c[j+1]=c[j+2]=0; continue; } P.v[j+1]-=P.gr[i]*g; a[j]+=P.v[j]*g; a[j+1]+=P.v[j+1]*g; a[j+2]+=P.v[j+2]*g;
      if(a[j+1]<.04){ a[j+1]=.04; P.v[j+1]*=-.35; P.v[j]*=.6; P.v[j+2]*=.6; } const k=P.life[i]/P.max[i]; c[j]=P.c[j]*k; c[j+1]=P.c[j+1]*k*k; c[j+2]=P.c[j+2]*k*k; }
    P.m.geometry.attributes.position.needsUpdate=true; P.m.geometry.attributes.color.needsUpdate=true;
    if(P.ring.visible){ const s=.4+tau*11; P.ring.scale.set(s,1,s); P.ring.material.opacity=Math.max(0,.4*(1-tau/.5)); if(tau>.5)P.ring.visible=false; }
    if(P.star.visible){ R.starT+=dt; const k=R.starT/.4, s=.6+k*2.6; P.star.scale.set(s,s,1); P.star.material.opacity=Math.max(0,.75*(1-k)); if(k>=1)P.star.visible=false; }
    R.shk=Math.max(0,R.shk-dt*.7); R.punch=Math.max(0,(R.punch||0)-dt*2.2); }
  const trySkip=ev=>{ if(R.on&&R.phase==='play'&&R.t>.5&&!R.skip){ if(ev.type==='keydown'&&!/^(Space|Enter|Escape)$/.test(ev.code))return; R.skip=true; } };
  addEventListener('keydown',trySkip,true); addEventListener('pointerdown',trySkip,true);

  /* ================= PILDIREŽIIM ================= */
  const PH={on:false,t:0};
  function online(){ return (typeof V58!=='undefined'&&V58.gOn&&V58.gOn())||(MOLL.V56&&MOLL.V56.NET&&MOLL.V56.NET.conn); }
  function photoEnter(){ if(PH.on||state.mode!=='play'||R.on||(V52.PICK&&V52.PICK.on))return; if(online()){ photoShot(); return; } PH.on=true; PH.t=0; photoUI.classList.add('on'); document.body.classList.add('v61photo');
    const p0=state.players[0], cp=p0.cam.position;
    for(const e of ents){ if(!e.alive||!e.mesh.userData.model||e.apart)continue; const u=e.mesh.userData; u.oneShot=null; e.facing=Math.atan2(cp.x-e.pos.x,cp.z-e.pos.z); e.mesh.rotation.y=e.facing;
      if(e.team==='p'){ animLoop(e,u.actions.dance?'dance':(u.actions.win?'win':'idle')); } else animLoop(e,u.actions.dance?'dance':'idle',.6); }
    sfx('ready'); }
  function photoStep(dt){ PH.t+=dt; if(PH.t<.8){ for(const e of ents){ if(e.alive&&e.mesh.userData.model&&!e.apart)e.mesh.userData.mixer.update(dt*(PH.t<.5?1:.4)); } } updateTexts(dt); updatePuffs(dt); }
  function photoExit(){ if(!PH.on)return; PH.on=false; photoUI.classList.remove('on'); document.body.classList.remove('v61photo'); for(const e of ents){ if(e.alive&&e.mesh.userData.model){ e.mesh.userData.oneShot=null; e.mesh.userData.cur&&0; } } }
  function photoShot(){ const was=photoUI.classList.contains('on'); photoUI.classList.remove('on'); renderViews(); let url; try{ url=renderer.domElement.toDataURL('image/jpeg',.92); }catch(_){ url=null; } if(was)photoUI.classList.add('on'); if(!url)return;
    const im=new Image(); im.onload=()=>{ const pad=Math.round(im.width*.025), bot=Math.round(im.width*.07); const c=document.createElement('canvas'); c.width=im.width+pad*2; c.height=im.height+pad+bot; const g=c.getContext('2d'); g.fillStyle='#fffdf6'; g.fillRect(0,0,c.width,c.height); g.drawImage(im,pad,pad);
      g.fillStyle='#232032'; g.font=`${Math.round(bot*.55)}px Bangers, Impact, sans-serif`; g.textBaseline='middle'; g.fillText('MÖLL',pad,im.height+pad+bot/2); g.font=`${Math.round(bot*.32)}px Rubik, sans-serif`; g.textAlign='right'; const t=new Date(); g.fillText(t.toLocaleDateString('et-EE')+'  ·  laine '+(state.wave||1),c.width-pad,im.height+pad+bot/2);
      const out=c.toDataURL('image/jpeg',.9); download(out,'moll'); polaroid(out,'salvestatud!'); }; im.src=url; flash(); sfx('laser'); }
  $('#v61Shot')&&$('#v61Shot').addEventListener('click',e=>{ e.stopPropagation(); photoShot(); });
  $('#v61Back')&&$('#v61Back').addEventListener('click',e=>{ e.stopPropagation(); photoExit(); });
  addEventListener('keydown',ev=>{ if(ev.target&&/INPUT|TEXTAREA/.test(ev.target.tagName))return; if(ev.code==='KeyP'){ if(PH.on)photoExit(); else photoEnter(); ev.preventDefault(); } else if(PH.on&&(ev.code==='Escape'||ev.code==='Enter')){ if(ev.code==='Enter')photoShot(); else photoExit(); ev.preventDefault(); ev.stopPropagation(); } },true);
  function addTouchBtn(){ const cam=$('#tbCam'); if(!cam||$('#tbPhoto'))return; const b=document.createElement('button'); b.className='tb sm'; b.id='tbPhoto'; b.textContent='📷'; cam.parentNode.insertBefore(b,cam.nextSibling); b.addEventListener('pointerdown',e=>{ e.preventDefault(); e.stopPropagation(); if(PH.on)photoExit(); else photoEnter(); }); }

  /* ================= ÜHENDUSED TUUMAGA ================= */
  const _dmg=damage; damage=function(e,amt,src,big=false){ if(guest()||!e||!e.alive)return _dmg(e,amt,src,big); const hp0=e.hp;
    e._big=!!(big||amt>=e.maxHp*.3||(src&&src._chicken)); if(e.selfie&&e.team==='e')selfieEnd(e,true); _dmg(e,amt,src,big);
    if(e.alive&&e.team==='e'&&hp0-e.hp>0&&e._big&&!e.apart&&state.time-(e.apartAt||-9)>4&&Math.random()<(src&&src._chicken?.75:.45))apart(e,dirFrom(src,e)); e._big=false; };
  const _kill=kill; kill=function(e,src){ if(guest())return _kill(e,src);
    const last=e.team==='e'&&!e.peaceful&&state.mode==='play'&&!state.queue.length&&ents.filter(x=>x.team==='e'&&x.alive&&!x.peaceful&&x!==e).length===0;
    if(e.selfie)selfieEnd(e,true); if(e.cream)cream(e,false);
    if(e.team==='e'&&e.apart){ const A=e.apart; _kill(e,src); e.apart=A; A.dead=true; if(e.mesh.userData.model){ e.dying=2.4; deadMixer(e); } else deadGen(e); }
    else if(e.team==='e'&&e._big&&canApart(e)&&Math.random()<.55){ _kill(e,src); if(e.mesh.userData.model){ if(e.dying>0){ apart(e,dirFrom(src,e),true); e.dying=2.4; deadMixer(e); } } else if(apart(e,dirFrom(src,e),true))deadGen(e); }
    else _kill(e,src);
    if(last)replayStart(e); };
  const _ae=animateEntity; animateEntity=function(e,dt){ if(e.apart){ e.mesh.position.copy(e.pos); stepApart(e,dt); if(e.hurtT>0){ e.hurtT-=dt; e.flash(e.hurtT>0); if(e.hurtT<=0)for(const mm of e.mats)mm.emissiveIntensity=mm.userData.ei; } return; } _ae(e,dt); if(e.wrong&&e.alive)wrongPose(e); };
  const _ub=updateBot; updateBot=function(e,dt){ if(e.apart){ e.cd=Math.max(e.cd,.6); e.invuln-=dt; return; } if(e.pied>0){ pieWander(e,dt); return; } if(e.selfie){ selfieStep(e,dt); return; }
    if(e.type==='laskur'&&e.cd<=0&&!(e.dance>0)&&!e.windup&&!(e.locked>0)&&!(e.cursed>0)&&Math.random()<.28){ let t=null,bd=13; for(const p of state.players){ if(!p.alive||p.hidden)continue; const d=Math.hypot(p.pos.x-e.pos.x,p.pos.z-e.pos.z); if(d<bd&&d>3.5){ bd=d; t=p; } }
      if(t){ const dir=V3(t.pos.x-e.pos.x,0,t.pos.z-e.pos.z).normalize(); e.facing=Math.atan2(dir.x,dir.z); throwPie(e,dir,'e',t.pos); e.cd=e.bot.cd*1.3; if(e.mesh.userData.model)animOnce(e,'attack',.6); if(Math.random()<.35)say(e,pick(['Pirukat?','Kirsiga!','Püüa kinni!'])); } }
    _ub(e,dt); };
  const _up=updatePlayer; updatePlayer=function(p,dt){ const wasD=p.dancing>0; let H0=null; if(p.weapon&&p.alive){ H0=p.hero; p.hero=weaponHero(H0,p.weapon); } const cd0=p.cdAttack||0;
    try{ _up(p,dt); } finally{ if(H0)p.hero=H0; }
    if((p.cdAttack||0)>cd0+.05&&p.splats&&p.splats.length)splatWipe(p);
    if(p.weapon){ p.weapon.t-=dt; if(p.weapon.t<=0||!p.alive){ if(p.weapon.t<=0)floatText(p.pos,p.weapon.kind==='chicken'?'kana väsis':'pirukad otsas',''); dropWeapon(p); } }
    const isD=p.dancing>0; if(!wasD&&isD)danceStart(p); else if(wasD&&!isD)danceStop(p); if(isD)danceTick(p,dt); };
  const _fh=fpvHide; fpvHide=function(p){ if(R.on&&R.phase==='play'){ if(typeof VM!=='undefined')VM.show(p,false); return false; } return _fh(p); };
  const _uc=updateCamera; updateCamera=function(dt){ _uc(dt); replayCam(); };
  const _tick=tick; tick=function(dt){ if(PH.on){ photoStep(dt); return; } if(R.on&&R.phase==='play'){ replayTick(dt); replayCam(); updateTexts(0); return; } _tick(dt); replayTick(dt); if(state.mode==='play'&&(!R.on||R.phase==='live')&&!guest()&&dt>0)record(gdt(dt));
    if(state.mode==='play'&&!guest()&&!(V52.PICK&&V52.PICK.on)){ const g=gdt(dt); updatePies(g); updateDeadG(g); selfieCool-=g; if(selfieCool<=0&&state.waveState!=='break')selfieTry(); }
    else if(state.mode!=='play'&&state.mode!=='pause'){ if(pies.length){ pies.forEach(pi=>scene.remove(pi.m)); pies.length=0; } if(document.querySelector('#v61Splat img'))splatClear(); if(D){ scene.remove(D.light); D=null; } if(R.on){ if(R.phase==='play')unfreeze(); replayAbort(); } REC.length=0; } };
  MOLL.tick=tick;
  setTimeout(addTouchBtn,500); addEventListener('pointerdown',()=>setTimeout(addTouchBtn,50),{once:true});
  return {hit:(e,a,s)=>damage(e,a,s,true),mk:(t,x,z)=>{ const e=makeBot(t,x,z); ents.push(e); return e; },apart,throwPie,giveWeapon,photoEnter,photoExit,photoShot,selfieTry,replayStart,splatAdd,R,PH,get D(){return D;}};
})();
