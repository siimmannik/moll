"""Lisab src/index.html-i lapse kaartide kangelased (KILD, VIKAT, KAPI), Z/X-võimete süsteemi, stiilivaliku ja paberinukkude kaamerapöörde.
Idempotentne: kontrollib, kas muudatus on juba tehtud."""
import re, sys
P = '/home/claude/moll/src/index.html'
s = open(P, encoding='utf-8').read()
if 'STD_ANIMS' in s:
    print('juba patchitud'); sys.exit(0)

def rep(old, new, count=1):
    global s
    assert s.count(old) >= 1, 'EI LEIDNUD: ' + old[:90]
    if count == 1:
        assert s.count(old) == 1, 'MITU VASTET: ' + old[:90]
    s = s.replace(old, new)

# ---------------------------------------------------------------- CSS
rep(""".hero p .s{color:var(--super)}""",
""".hero p .s{color:var(--super)}
.hero p i{color:var(--muted);font-style:normal}
.hero .thumb{position:absolute;right:10px;top:8px;width:58px;height:58px;object-fit:contain;filter:drop-shadow(0 2px 2px rgba(0,0,0,.7));display:none;pointer-events:none}
.pp .abil{display:flex;gap:6px;margin-top:6px}
.pp .abil:empty{display:none}
.pp .slot{position:relative;flex:1;min-width:0;height:26px;background:rgba(0,0,0,.5);border:1px solid rgba(255,255,255,.15);border-radius:6px;overflow:hidden;font:700 10px/26px var(--body);letter-spacing:.03em;padding:0 22px 0 27px;white-space:nowrap;text-overflow:ellipsis;color:var(--muted)}
.pp .slot b{position:absolute;left:0;top:0;width:22px;height:100%;background:rgba(255,255,255,.12);text-align:center;color:var(--text);font-size:12px}
.pp .slot i{position:absolute;left:0;bottom:0;height:3px;background:var(--super)}
.pp .slot em{position:absolute;right:6px;top:0;font-style:normal;color:var(--accent);font-size:12px}
.pp .slot.ready{color:var(--text);border-color:var(--accent)}
.pp .slot.ready b{background:var(--accent);color:#1b1500}
.pp .slot.ready i{background:var(--accent)}
.pp .slot.passive{color:#5ee06b;padding-right:6px}.pp .slot.passive b{color:#5ee06b}
.lab{color:var(--muted);font:500 12px var(--body);letter-spacing:.12em;text-transform:uppercase}""")

# ---------------------------------------------------------------- HTML
rep("""<div class="pp" id="pp1"><div class="hd"><b class="nm">–</b><span>Mängija 1</span></div><div class="bar"><i></i><em></em></div><div class="sbar"><i></i></div><div class="keys"><kbd>Nooled</kbd>/<kbd>WASD</kbd> liigu · <kbd>hiir</kbd> vaatab · <kbd>klõps</kbd>/<kbd>Tühik</kbd>/<kbd>Shift</kbd> löök · <kbd>parem</kbd>/<kbd>E</kbd>/<kbd>Enter</kbd> super</div><div class="buffs"></div></div>
  <div class="pp hidden" id="pp2"><div class="hd"><b class="nm">–</b><span>Mängija 2</span></div><div class="bar"><i></i><em></em></div><div class="sbar"><i></i></div><div class="keys"><kbd>↑↓</kbd> liigu · <kbd>←→</kbd> pööra · <kbd>.</kbd> löök · <kbd>,</kbd> super</div><div class="buffs"></div></div>""",
"""<div class="pp" id="pp1"><div class="hd"><b class="nm">–</b><span>Mängija 1</span></div><div class="bar"><i></i><em></em></div><div class="sbar"><i></i></div><div class="abil"></div><div class="keys"><kbd>Nooled</kbd>/<kbd>WASD</kbd> liigu · <kbd>hiir</kbd> vaatab · <kbd>klõps</kbd>/<kbd>Tühik</kbd>/<kbd>Shift</kbd> löök · <kbd>parem</kbd>/<kbd>E</kbd>/<kbd>Enter</kbd> super/X · <kbd>Z</kbd>/<kbd>Q</kbd> Z-võime</div><div class="buffs"></div></div>
  <div class="pp hidden" id="pp2"><div class="hd"><b class="nm">–</b><span>Mängija 2</span></div><div class="bar"><i></i><em></em></div><div class="sbar"><i></i></div><div class="abil"></div><div class="keys"><kbd>↑↓</kbd> liigu · <kbd>←→</kbd> pööra · <kbd>.</kbd> löök · <kbd>,</kbd> super/X · <kbd>M</kbd> Z-võime</div><div class="buffs"></div></div>""")

rep("""      <p class="hint" id="modeHint" style="text-align:center;margin:-8px 0 14px">Duell: vastased tulevad ükshaaval, igaühel nimi, iseloom ja suu. Möll: kamp korraga.</p>""",
"""      <p class="hint" id="modeHint" style="text-align:center;margin:-8px 0 10px">Duell: vastased tulevad ükshaaval, igaühel nimi, iseloom ja suu. Möll: kamp korraga.</p>
      <div class="row" style="margin-bottom:12px"><span class="lab">Joonistatud tegelased</span><div class="seg" id="styleSeg"><button data-s="paper">PABERINUKK</button><button data-s="poly">3D</button></div><span class="hint" style="margin:0">KILD, VIKAT ja KAPI on lapse joonistuste järgi – vali, kumb kuju areenil on.</span></div>""")

rep("""        <div><b>Mängija 2</b><kbd>↑</kbd><kbd>↓</kbd> liigu · <kbd>←</kbd><kbd>→</kbd> pööra · <kbd>.</kbd> löök · <kbd>,</kbd> super<br>Pult on mugavam: vasak kepp liigu, parem kepp vaata, <kbd>A</kbd>/<kbd>RT</kbd> löök, <kbd>B</kbd>/<kbd>LT</kbd> super. Kahekesi = jagatud ekraan. <kbd>Esc</kbd> paus.</div>""",
"""        <div><b>Mängija 2</b><kbd>↑</kbd><kbd>↓</kbd> liigu · <kbd>←</kbd><kbd>→</kbd> pööra · <kbd>.</kbd> löök · <kbd>,</kbd> super/X · <kbd>M</kbd> Z-võime<br>Pult on mugavam: vasak kepp liigu, parem kepp vaata, <kbd>A</kbd>/<kbd>RT</kbd> löök, <kbd>B</kbd>/<kbd>LT</kbd> super/X, <kbd>X</kbd>/<kbd>Y</kbd> Z-võime. Kahekesi = jagatud ekraan. <kbd>Esc</kbd> paus.<br><b style="display:inline;color:var(--super)">Z ja X</b> on uute kangelaste võimed – neil on ooteaeg sekundites (kaartidel kirjas), mitte superlaeng.</div>""")

# ---------------------------------------------------------------- SEADED
rep("""const SET={sens:1,camDist:8,diff:1,bloom:true,sound:true,ssao:true,torchShadow:true,night:true,gameMode:'duel',voice:'auto',voiceVol:0.9};""",
"""const SET={sens:1,camDist:8,diff:1,bloom:true,sound:true,ssao:true,torchShadow:true,night:true,gameMode:'duel',voice:'auto',voiceVol:0.9,heroStyle:'paper'};""")

# ---------------------------------------------------------------- MUDELID
rep("""  skeleton_mage:{dance:'Taunt',scale:1.9,height:5.2,prefix:'Skeleton_Mage_',attach:[{key:'skeleton_staff',bone:'handslot.r'}],anims:{idle:'Idle',run:'Running_A',attack:'Spellcast_Shoot',sup:'Spellcast_Summon',hit:'Hit_A',death:'Death_C_Skeletons',spawn:'Spawn_Ground_Skeletons'}},
};""",
"""  skeleton_mage:{dance:'Taunt',scale:1.9,height:5.2,prefix:'Skeleton_Mage_',attach:[{key:'skeleton_staff',bone:'handslot.r'}],anims:{idle:'Idle',run:'Running_A',attack:'Spellcast_Shoot',sup:'Spellcast_Summon',hit:'Hit_A',death:'Death_C_Skeletons',spawn:'Spawn_Ground_Skeletons'}},
  /* lapse joonistatud kangelased (blender/paper.py + blender/lowpoly.py): paper = paberinukk, mis pöörab end alati kaamera poole */
  kild:{scale:1.2,height:3.1,prefix:'Kild_',anims:STD_ANIMS}, kild_paper:{scale:1.2,height:3.1,prefix:'Kild_',paper:true,anims:STD_ANIMS},
  vikat:{scale:1.2,height:3.3,prefix:'Vikat_',anims:STD_ANIMS}, vikat_paper:{scale:1.2,height:3.3,prefix:'Vikat_',paper:true,anims:STD_ANIMS},
  kapi:{scale:1.2,height:2.9,prefix:'Kapi_',anims:STD_ANIMS}, kapi_paper:{scale:1.2,height:2.9,prefix:'Kapi_',paper:true,anims:STD_ANIMS},
};""")
rep("""const MODELS={
  barbarian:""", """const STD_ANIMS={idle:'Idle',run:'Run',attack:'Attack',sup:'Super',hit:'Hit',death:'Death',win:'Win',dance:'Dance',spawn:'Spawn'};
const MODELS={
  barbarian:""")

# ---------------------------------------------------------------- KANGELASED
rep("""    doSuper(p,aim){ sfx('super'); let tgt=null,best=11; for(const e of foes(p.team)){ const d=e.pos.distanceTo(p.pos); if(d<best){best=d;tgt=e;} }
      const at=tgt?tgt.pos.clone():p.pos.clone().add(aim.clone().multiplyScalar(5)); at.y=0; meteor(at,p); }
  }
};""",
"""    doSuper(p,aim){ sfx('super'); let tgt=null,best=11; for(const e of foes(p.team)){ const d=e.pos.distanceTo(p.pos); if(d<best){best=d;tgt=e;} }
      const at=tgt?tgt.pos.clone():p.pos.clone().add(aim.clone().multiplyScalar(5)); at.y=0; meteor(at,p); }
  },
  /* ---- LAPSE KAARTIDE KANGELASED: rünnak + Z (ooteaeg) + X (ooteaeg) või passiiv. use() tagastab false = ei kasutatud, 'nocd' = kasutatud, ooteaeg veel ei alga ---- */
  kild:{ key:'kild', name:'KILD', role:'Kildumaag · kaugvõitlus', color:'#ff6fd8', hp:3400, speed:6.0, radius:.7, build:buildSade, model:'kild', modelPaper:'kild_paper',
    stats:{elud:3,kiirus:4,joud:3},
    attack:{name:'Maagiline kuul',cd:.42,range:12, desc:'roosa kuul (500) – laseb tihedamini kui teised'},
    z:{name:'Triple Warp',cd:15, desc:'3 roosat kildu keerlevad ümber; iga järgmine Z kulutab killu ja teleporteerib', anim:'sup'},
    x:{name:'Shockwave',cd:25, desc:'lööklaine enda ümber – lükkab vastased eemale (1000)', anim:'sup'},
    doAttack(p,aim){ p.anim.swing=.15; sfx('laser'); const from=p.pos.clone().add(V3(0,1.4,0)).add(aim.clone().multiplyScalar(.9)); puff(from,{color:0xff6fd8,size:.7,n:2,add:true,speed:.5,life:.25,y:from.y,spread:.1});
      spawnProj({pos:from,dir:aim,speed:22,range:12,dmg:500,radius:.3,color:0xff6fd8,team:'p',owner:p,emissive:true}); },
    doZ(p,aim,inp){ if(!p.shards){ summonShards(p); return 'nocd'; } return warp(p,inp); },
    doX(p,aim){ shockwave(p,6.5,1000,0xff6fd8); }
  },
  vikat:{ key:'vikat', name:'VIKAT', role:'Vikatimees · lähivõitlus', color:'#c9cfe0', hp:4400, speed:5.6, radius:.75, build:buildKalju, model:'vikat', modelPaper:'vikat_paper',
    stats:{elud:4,kiirus:3,joud:4},
    attack:{name:'Vikatilöök',cd:.7,range:3.4, desc:'lõikab lähedal olevaid vastaseid (800)'},
    z:{name:'Dash',cd:15, desc:'sööstab lähima vastase poole (1000) ja saab iga tabamuse eest +250 elu', anim:'attack'},
    x:{name:'Lock',cd:30, desc:'lähim vastane ei saa 5 s rünnata – pea kohal on lukk'},
    doAttack(p,aim){ meleeArc(p,aim,3.4,800,1.35,0xc9cfe0); },
    doZ(p,aim){ let tgt=null,best=14; for(const e of foes(p.team)){ if(e.peaceful)continue; const d=e.pos.distanceTo(p.pos); if(d<best){best=d;tgt=e;} }
      const dir=tgt?V3(tgt.pos.x-p.pos.x,0,tgt.pos.z-p.pos.z).normalize():aim.clone(); const dist=tgt?best:7; sfx('super'); p.dash={t:clamp(dist/26,.2,.5),dir,hit:new Set(),dmg:1000,heal:250,color:0xc9cfe0}; p.invuln=Math.max(p.invuln,.35); },
    doX(p,aim){ let tgt=null,best=13; for(const e of foes(p.team)){ if(e.peaceful)continue; const d=e.pos.distanceTo(p.pos); if(d<best){best=d;tgt=e;} } if(!tgt){ floatText(p.pos,'POLE SIHTMÄRKI','hurt'); return false; } lockEnemy(tgt,5,p); }
  },
  kapi:{ key:'kapi', name:'KAPI', role:'Kapibaara · keskmaa · tervendaja', color:'#e0894f', hp:4600, speed:5.2, radius:.8, build:buildKalju, model:'kapi', modelPaper:'kapi_paper',
    stats:{elud:4,kiirus:3,joud:3}, passiveHeal:50,
    attack:{name:'Veelaine',cd:.85,range:7, desc:'löök + veest lööklaine (750)'},
    z:{name:'Water Shield',cd:13, desc:'veekilp, mis blokeerib 3 vastase lööki', anim:'sup'},
    passive:{name:'Tervendus', desc:'iga tabamus annab Kapile ja tiimikaaslastele +50 elu'},
    doAttack(p,aim){ p.anim.swing=.25; sfx('wave'); const from=p.pos.clone().add(V3(0,.9,0)).add(aim.clone().multiplyScalar(1.0)); puff(from,{color:0x3fc9ff,size:1.2,n:5,add:true,speed:1.2,life:.35,y:from.y});
      spawnProj({pos:from,dir:aim,speed:13,range:7,dmg:750,radius:.9,splash:1.7,color:0x3fc9ff,team:'p',owner:p,emissive:true,wave:true}); },
    doZ(p){ giveWaterShield(p,3,12); }
  }
};
function heroModel(H){ return (SET.heroStyle==='paper'&&H.modelPaper&&GLTF[H.modelPaper])?H.modelPaper:H.model; }
/* ---------------- Z/X VÕIMETE ABILISED ---------------- */
function meleeArc(p,aim,range,dmg,cone,color){ p.anim.swing=.3; sfx('smash'); const a0=Math.atan2(aim.x,aim.z); arcFx(p.pos,aim,range,color); let hits=0;
  for(const e of foes(p.team)){ const dx=e.pos.x-p.pos.x,dz=e.pos.z-p.pos.z; const d=Math.hypot(dx,dz); if(d>range+e.radius)continue; let da=Math.atan2(dx,dz)-a0; da=Math.atan2(Math.sin(da),Math.cos(da)); if(Math.abs(da)<cone){ damage(e,dmg,p); e.kb.set(dx/(d||1)*6,0,dz/(d||1)*6); state.hitStop=Math.max(state.hitStop,.05); hits++; } }
  slashFx(p.pos,aim,1.3,color); return hits; }
function summonShards(p){ const g=new THREE.Group(); const meshes=[]; for(let i=0;i<3;i++){ const m=new THREE.Mesh(new THREE.OctahedronGeometry(.32,0),new THREE.MeshStandardMaterial({color:0xff6fd8,emissive:0xff3fc0,emissiveIntensity:1.3,roughness:.3})); m.castShadow=true; g.add(m); meshes.push(m); }
  scene.add(g); p.shards={g,meshes,n:3,t:0,life:12}; sfx('ready'); showMsg('','3 KILDU · Z = TELEPORT',1.0); puff(p.pos,{color:0xff6fd8,size:1.2,n:8,add:true,speed:1.5,rise:1.5,life:.6,y:p.pos.y+1.2}); }
function removeShards(p,startCd){ if(!p.shards)return; scene.remove(p.shards.g); p.shards=null; if(startCd)p.cdZ=p.hero.z.cd; }
function updateShards(p,dt){ const s=p.shards; if(!s)return; s.t+=dt; s.life-=dt; s.g.position.set(p.pos.x,p.pos.y+1.5,p.pos.z);
  s.meshes.forEach((m,i)=>{ m.visible=i<s.n; const a=s.t*3+i*Math.PI*2/3; m.position.set(Math.cos(a)*1.5,Math.sin(s.t*4+i)*.25,Math.sin(a)*1.5); m.rotation.x+=dt*3; m.rotation.y+=dt*4; });
  if(Math.floor(s.t*8)%4===0)puff(s.g.position,{color:0xff6fd8,size:.5,n:1,add:true,speed:.3,rise:.5,life:.4,y:s.g.position.y,spread:1.5,opacity:.5});
  if(s.life<=0||s.n<=0){ removeShards(p,true); floatText(p.pos,'KILLUD OTSAS',''); } }
function warp(p,inp){ const s=p.shards; if(!s||s.n<=0)return false;
  const f=fwd(p), rt=V3(-f.z,0,f.x); let d=f.clone().multiplyScalar(-inp.mz).add(rt.multiplyScalar(inp.mx)); if(d.lengthSq()<.01)d=f.clone(); d.normalize(); // liikumissuunas, muidu vaatesuunas
  const from=p.pos.clone(); let dist=0; const to=p.pos.clone(); for(let k=.5;k<=7;k+=.5){ const x=p.pos.x+d.x*k, z=p.pos.z+d.z*k; if(blockedMove(x,z,p.radius)||Math.abs(x)>ARENA-p.radius||Math.abs(z)>ARENA-p.radius)break; to.set(x,0,z); dist=k; }
  if(dist<1){ floatText(p.pos,'SEIN EES','hurt'); return false; }
  s.n--; burst(from,10,0xff6fd8,.2,6); puff(from,{color:0xff6fd8,size:1.4,n:6,add:true,speed:1,life:.4,y:from.y+1});
  p.pos.copy(to); p.invuln=Math.max(p.invuln,.3); ringFx(to,3,0xff6fd8); puff(to,{color:0xff6fd8,size:1.4,n:8,add:true,speed:1.2,life:.4,y:to.y+1}); sfx('super'); floatText(to,'WARP!','big'); p.fovKick=.6;
  if(s.n<=0){ removeShards(p,true); return true; } return 'nocd'; }
function shockwave(p,r,dmg,color){ sfx('boom'); shake(.7); p.fovKick=1.2; ringFx(p.pos,r,color); ringFx(p.pos,r*.6,0xffffff); burst(p.pos,30,color,.3,9); puff(p.pos,{color,size:2.5,n:16,add:true,speed:3,rise:.3,life:.7,spread:1.5,y:p.pos.y+.5}); state.hitStop=Math.max(state.hitStop,.05);
  for(const e of foes(p.team)){ const dx=e.pos.x-p.pos.x,dz=e.pos.z-p.pos.z; const d=Math.hypot(dx,dz); if(d<r+e.radius){ damage(e,dmg,p,true); e.kb.set(dx/(d||1)*16,0,dz/(d||1)*16); e.stun=Math.max(e.stun,.7); } } }
const LOCK_TEX=(()=>{ const c=document.createElement('canvas'); c.width=c.height=128; const g=c.getContext('2d'); g.lineCap='round';
  g.lineWidth=20; g.strokeStyle='#000'; g.beginPath(); g.arc(64,52,24,Math.PI,0); g.stroke(); g.lineWidth=11; g.strokeStyle='#ffd23f'; g.beginPath(); g.arc(64,52,24,Math.PI,0); g.stroke();
  const rr=(x,y,w,h,r)=>{ g.beginPath(); g.moveTo(x+r,y); g.arcTo(x+w,y,x+w,y+h,r); g.arcTo(x+w,y+h,x,y+h,r); g.arcTo(x,y+h,x,y,r); g.arcTo(x,y,x+w,y,r); g.closePath(); };
  g.fillStyle='#ffd23f'; g.strokeStyle='#000'; g.lineWidth=6; rr(22,54,84,64,12); g.fill(); g.stroke(); g.fillStyle='#000'; g.beginPath(); g.arc(64,80,9,0,Math.PI*2); g.fill(); g.fillRect(59,80,10,20); const t=new THREE.CanvasTexture(c); return t; })();
function lockEnemy(e,dur,src){ e.locked=Math.max(e.locked||0,dur); e.windup=null; markHide(e); e.charge=null;
  if(!e.lockSp){ e.lockSp=new THREE.Sprite(new THREE.SpriteMaterial({map:LOCK_TEX,transparent:true,depthTest:false,depthWrite:false})); e.lockSp.renderOrder=971; e.lockSp.scale.set(1.4,1.4,1); scene.add(e.lockSp); } e.lockSp.visible=true;
  sfx('ready'); floatText(e.pos,'LUKUS '+dur+' s','big'); puff(e.pos,{color:0xffd23f,size:1.2,n:6,add:true,speed:1,rise:1,life:.5,y:e.pos.y+1.5}); if(e.persona)sayText(e,pick(['Hei! Mu käed!','Ma ei saa lüüa! Miks ma ei saa lüüa?','See on petmine!','Kes selle luku siia pani?'])); }
function giveWaterShield(p,n,dur){ p.waterShield=n; p.waterT=dur; if(!p.waterMesh){ p.waterMesh=new THREE.Mesh(new THREE.SphereGeometry(1.9,18,12),new THREE.MeshStandardMaterial({color:0x3fc9ff,emissive:0x1a70b0,emissiveIntensity:.6,transparent:true,opacity:.28,roughness:.2,depthWrite:false})); scene.add(p.waterMesh); }
  p.waterMesh.visible=true; sfx('pickup'); puff(p.pos,{color:0x3fc9ff,size:1.5,n:10,add:true,speed:1.5,rise:1.2,life:.6,y:p.pos.y+1.2}); floatText(p.pos,'VEEKILP ×'+n,'big'); }
function updateWaterShield(p,dt){ if(p.waterShield>0){ p.waterT-=dt; if(p.waterT<=0){ p.waterShield=0; floatText(p.pos,'VEEKILP KADUS',''); } if(p.waterMesh){ p.waterMesh.visible=p.waterShield>0; p.waterMesh.position.set(p.pos.x,p.pos.y+1.4,p.pos.z); const sc=(1+Math.sin(state.time*5)*.06)*(p.sizeMul||1); p.waterMesh.scale.set(sc,sc*.85,sc); p.waterMesh.rotation.y+=dt; } } else if(p.waterMesh)p.waterMesh.visible=false; }""")

# ---------------------------------------------------------------- makePlayer, removeEntity
rep("""  const H=HEROES[heroKey]; const p=new Entity(H,'p',H.build); rememberEmissive(p);
  p.hero=H; p.idx=i; p.cdAttack=0; p.superCharge=0; p.superReady=false; p.burst=null; p.dash=null; p.respawn=0; p.aimMode='auto'; p.attackedT=-9;""",
"""  const H=HEROES[heroKey]; const p=new Entity(Object.assign({},H,{model:heroModel(H)}),'p',H.build); rememberEmissive(p);
  p.hero=H; p.idx=i; p.cdAttack=0; p.superCharge=0; p.superReady=false; p.burst=null; p.dash=null; p.respawn=0; p.aimMode='auto'; p.attackedT=-9; p.cdZ=0; p.cdX=0; p.shards=null; p.waterShield=0;""")
rep("""function removeEntity(e){ scene.remove(e.mesh); if(e.shieldSp)scene.remove(e.shieldSp);""",
"""function removeEntity(e){ scene.remove(e.mesh); if(e.shieldSp)scene.remove(e.shieldSp); if(e.waterMesh)scene.remove(e.waterMesh); if(e.shards)scene.remove(e.shards.g); if(e.lockSp)scene.remove(e.lockSp);""")

# ---------------------------------------------------------------- floatText: roheline heal
rep("""g.fillStyle=big?'#ffd23f':(cls.includes('hurt')?'#ff6b6b':'#fff'); g.fillText(txt,128,50);""",
"""g.fillStyle=big?'#ffd23f':(cls.includes('hurt')?'#ff6b6b':(cls.includes('heal')?'#5ee06b':'#fff')); g.fillText(txt,128,50);""")

# ---------------------------------------------------------------- ITEMS.sup
rep("""  sup:{name:'Superjook – super täis!',color:0xff4fa3,model:'d_bottle_A_brown',scale:1.5,on(p){ p.superReady=true; p.superCharge=p.hero.sup.need; sfx('ready');""",
"""  sup:{name:'Superjook – super täis!',color:0xff4fa3,model:'d_bottle_A_brown',scale:1.5,on(p){ if(p.hero.sup){ p.superReady=true; p.superCharge=p.hero.sup.need; } else { p.cdZ=0; p.cdX=0; } sfx('ready');""")

# ---------------------------------------------------------------- damage(): veekilp, superlaeng guard, passiivne tervendus
rep("""  if(e.team==='p'&&e.buffs&&e.buffs.giant>0)amt=Math.round(amt*.5);
  if(e.team==='p'&&e.shieldHp>0){""",
"""  if(e.team==='p'&&e.buffs&&e.buffs.giant>0)amt=Math.round(amt*.5);
  if(e.team==='p'&&e.waterShield>0){ e.waterShield--; sfx('pickup'); ringFx(e.pos,2.5,0x3fc9ff); puff(e.pos,{color:0x3fc9ff,size:1.3,n:6,add:true,speed:1.5,life:.4,y:e.pos.y+1.2}); floatText(e.pos,e.waterShield>0?'BLOKK ('+e.waterShield+')':'BLOKK! kilp kadus',''); return; }
  if(e.team==='p'&&e.shieldHp>0){""")
rep("""  if(src&&src.team==='p'&&src.hero){ if(!src.superReady){ src.superCharge+=amt; if(src.superCharge>=src.hero.sup.need){src.superReady=true;src.superCharge=src.hero.sup.need;sfx('ready');} } }""",
"""  if(src&&src.team==='p'&&src.hero&&src.hero.sup){ if(!src.superReady){ src.superCharge+=amt; if(src.superCharge>=src.hero.sup.need){src.superReady=true;src.superCharge=src.hero.sup.need;sfx('ready');} } }
  if(src&&src.team==='p'&&src.hero&&src.hero.passiveHeal&&e.team!=='p'&&!e.peaceful){ for(const q of state.players){ if(q.alive)q.hp=Math.min(q.maxHp,q.hp+src.hero.passiveHeal); } src.healTick=(src.healTick||0)+1; if(src.healTick%3===1){ floatText(src.pos,'+'+src.hero.passiveHeal,'heal'); puff(src.pos,{color:0x5ee06b,size:.8,n:3,add:true,speed:.8,rise:1.5,life:.5,y:src.pos.y+1.2}); } }""")

# ---------------------------------------------------------------- lasud: veelaine kuju
rep("""  const geo=o.splash?new THREE.SphereGeometry(o.radius,10,10):new THREE.BoxGeometry(o.radius*.6,o.radius*.6,o.radius*3.2);
  const m=new THREE.Mesh(geo,new THREE.MeshStandardMaterial({color:o.color,emissive:o.color,emissiveIntensity:o.emissive?1.6:.9,roughness:.3}));""",
"""  const geo=o.wave?new THREE.TorusGeometry(o.radius,o.radius*.35,8,20):(o.splash?new THREE.SphereGeometry(o.radius,10,10):new THREE.BoxGeometry(o.radius*.6,o.radius*.6,o.radius*3.2));
  const m=new THREE.Mesh(geo,new THREE.MeshStandardMaterial({color:o.color,emissive:o.color,emissiveIntensity:o.emissive?1.6:.9,roughness:.3,transparent:!!o.wave,opacity:o.wave?.85:1})); if(o.wave)m.scale.set(1.7,1,1);""")

# ---------------------------------------------------------------- sisend
rep("""  const i=p.idx; const inp={mx:0,mz:0,atk:false,sup:false};
  if(i===0){ if(keys.KeyW)inp.mz-=1; if(keys.KeyS)inp.mz+=1; if(keys.KeyA)inp.mx-=1; if(keys.KeyD)inp.mx+=1; inp.atk=!!keys.Space||!!once.Space||mouse.l||mouse.lo; inp.sup=!!keys.KeyE||!!once.KeyE||mouse.r||mouse.ro; once.Space=once.KeyE=false; mouse.lo=mouse.ro=false;""",
"""  const i=p.idx; const inp={mx:0,mz:0,atk:false,sup:false,z:false};
  if(i===0){ if(keys.KeyW)inp.mz-=1; if(keys.KeyS)inp.mz+=1; if(keys.KeyA)inp.mx-=1; if(keys.KeyD)inp.mx+=1; inp.atk=!!keys.Space||!!once.Space||mouse.l||mouse.lo; inp.sup=!!keys.KeyE||!!once.KeyE||mouse.r||mouse.ro||!!keys.KeyX||!!once.KeyX; inp.z=!!keys.KeyZ||!!once.KeyZ||!!keys.KeyQ||!!once.KeyQ; once.Space=once.KeyE=once.KeyX=once.KeyZ=once.KeyQ=false; mouse.lo=mouse.ro=false;""")
rep("""  else { if(keys.ArrowUp)inp.mz-=1; if(keys.ArrowDown)inp.mz+=1; if(keys.ArrowLeft)p.yaw+=2.4*dt; if(keys.ArrowRight)p.yaw-=2.4*dt; inp.atk=!!keys.Period||!!once.Period; inp.sup=!!keys.Comma||!!once.Comma; once.Period=once.Comma=false; }""",
"""  else { if(keys.ArrowUp)inp.mz-=1; if(keys.ArrowDown)inp.mz+=1; if(keys.ArrowLeft)p.yaw+=2.4*dt; if(keys.ArrowRight)p.yaw-=2.4*dt; inp.atk=!!keys.Period||!!once.Period; inp.sup=!!keys.Comma||!!once.Comma; inp.z=!!keys.KeyM||!!once.KeyM; once.Period=once.Comma=once.KeyM=false; }""")
rep("""    const b=n=>gp.buttons[n]&&gp.buttons[n].pressed; if(b(0)||b(7))inp.atk=true; if(b(1)||b(6))inp.sup=true; }""",
"""    const b=n=>gp.buttons[n]&&gp.buttons[n].pressed; if(b(0)||b(7))inp.atk=true; if(b(1)||b(6))inp.sup=true; if(b(2)||b(3))inp.z=true; }""")

# ---------------------------------------------------------------- updatePlayer
rep("""p.height=(p.mesh.userData.model?MODELS[p.hero.model].height:3.2)*p.sizeMul;""",
"""p.height=(p.mesh.userData.model?p.mesh.userData.M.height:3.2)*p.sizeMul;""")
rep("""  p.cdAttack-=dt; p.invuln-=dt; p.stun-=dt; p.parryT=(p.parryT||0)-dt;""",
"""  p.cdAttack-=dt; p.invuln-=dt; p.stun-=dt; p.parryT=(p.parryT||0)-dt; p.cdZ=Math.max(0,(p.cdZ||0)-dt); p.cdX=Math.max(0,(p.cdX||0)-dt); updateShards(p,dt); updateWaterShield(p,dt);""")
rep("""  if(p.dash){ p.dash.t-=dt; p.pos.addScaledVector(p.dash.dir,26*dt); p.facing=Math.atan2(p.dash.dir.x,p.dash.dir.z);
    for(let k=0;k<2;k++)burst(p.pos,1,0x22c3e6,.2,3); puff(p.pos,{color:0x22c3e6,size:1.2,add:true,speed:0,rise:0,life:.3,y:p.pos.y+1,spread:.2});
    for(const e of foes(p.team)){ if(p.dash.hit.has(e))continue; if(Math.hypot(e.pos.x-p.pos.x,e.pos.z-p.pos.z)<e.radius+p.radius+.5){ p.dash.hit.add(e); damage(e,1300,p,true); state.hitStop=Math.max(state.hitStop,.04); e.kb.set((e.pos.x-p.pos.x)*5,0,(e.pos.z-p.pos.z)*5);} }
    if(p.dash.t<=0)p.dash=null; }""",
"""  if(p.dash){ p.dash.t-=dt; p.pos.addScaledVector(p.dash.dir,26*dt); p.facing=Math.atan2(p.dash.dir.x,p.dash.dir.z); const dc=p.dash.color||0x22c3e6;
    for(let k=0;k<2;k++)burst(p.pos,1,dc,.2,3); puff(p.pos,{color:dc,size:1.2,add:true,speed:0,rise:0,life:.3,y:p.pos.y+1,spread:.2});
    for(const e of foes(p.team)){ if(p.dash.hit.has(e))continue; if(Math.hypot(e.pos.x-p.pos.x,e.pos.z-p.pos.z)<e.radius+p.radius+.5){ p.dash.hit.add(e); damage(e,p.dash.dmg||1300,p,true); state.hitStop=Math.max(state.hitStop,.04); e.kb.set((e.pos.x-p.pos.x)*5,0,(e.pos.z-p.pos.z)*5); if(p.dash.heal&&!e.peaceful){ p.hp=Math.min(p.maxHp,p.hp+p.dash.heal); floatText(p.pos,'+'+p.dash.heal,'heal'); puff(p.pos,{color:0x5ee06b,size:.9,n:4,add:true,speed:.8,rise:1.5,life:.5,y:p.pos.y+1.2}); } } }
    if(p.dash.t<=0)p.dash=null; }""")
rep("""  if(inp.sup&&p.superReady&&p.stun<=0&&!p.dash){ const a=aimDir(p,12); p.superReady=false; p.superCharge=0; p.attackedT=state.time; showMsg('',H.sup.name.toUpperCase()+'!',.7); p.fovKick=1; heroVoice(p,'sup',1); H.doSuper(p,a); animOnce(p,'sup',p.dash?.35:.8); }""",
"""  if(inp.sup&&H.sup&&p.superReady&&p.stun<=0&&!p.dash){ const a=aimDir(p,12); p.superReady=false; p.superCharge=0; p.attackedT=state.time; showMsg('',H.sup.name.toUpperCase()+'!',.7); p.fovKick=1; heroVoice(p,'sup',1); H.doSuper(p,a); animOnce(p,'sup',p.dash?.35:.8); }
  // Z ja X võimed (ooteajaga) – lapse kaartide kangelased
  if(inp.z&&H.z&&p.cdZ<=0&&p.stun<=0&&!p.dash&&state.time-(p.zT||-9)>.25){ const a=aimDir(p,12); const r=H.doZ(p,a,inp); if(r!==false){ p.zT=state.time; p.attackedT=state.time; if(r!=='nocd')p.cdZ=H.z.cd; showMsg('',H.z.name.toUpperCase()+'!',.6); heroVoice(p,'attack',.7); if(H.z.anim)animOnce(p,H.z.anim,H.z.anim==='attack'?.35:.6); } }
  if(inp.sup&&H.x&&!H.sup&&p.cdX<=0&&p.stun<=0&&!p.dash&&state.time-(p.xT||-9)>.25){ const a=aimDir(p,12); const r=H.doX(p,a,inp); if(r!==false){ p.xT=state.time; p.attackedT=state.time; if(r!=='nocd')p.cdX=H.x.cd; showMsg('',H.x.name.toUpperCase()+'!',.7); p.fovKick=1; heroVoice(p,'sup',1); animOnce(p,H.x.anim||'sup',.7); } }""")

# ---------------------------------------------------------------- botid: lukk
rep("""  // sihtmärk
  let tgt=null,bd=1e9; for(const p of state.players){ if(!p.alive)continue; const d=p.pos.distanceTo(e.pos); if(p.hidden&&d>3.5)continue; if(p.buffs.tiny>0&&d>4)continue; if(d<bd){bd=d;tgt=p;} }""",
"""  // lukk (Vikati X): ei saa rünnata, aga liigub
  if(e.locked>0){ e.locked-=dt; e.cd=Math.max(e.cd,.25); e.abilT=Math.max(e.abilT,.5); if(e.windup){ e.windup=null; markHide(e); } e.charge=null; if(e.lockSp){ e.lockSp.visible=true; e.lockSp.position.set(e.pos.x,e.height+1.3+Math.sin(state.time*10)*.08,e.pos.z); } } else if(e.lockSp)e.lockSp.visible=false;
  // sihtmärk
  let tgt=null,bd=1e9; for(const p of state.players){ if(!p.alive)continue; const d=p.pos.distanceTo(e.pos); if(p.hidden&&d>3.5)continue; if(p.buffs.tiny>0&&d>4)continue; if(d<bd){bd=d;tgt=p;} }""")

# ---------------------------------------------------------------- HUD
rep("""    const sb=el.querySelector('.sbar'); sb.classList.toggle('ready',p.superReady); sb.querySelector('i').style.width=(p.superReady?100:p.superCharge/p.hero.sup.need*100)+'%';
    let bh='';""",
"""    const sb=el.querySelector('.sbar'); const H=p.hero; if(H.sup){ sb.style.display=''; sb.classList.toggle('ready',p.superReady); sb.querySelector('i').style.width=(p.superReady?100:p.superCharge/H.sup.need*100)+'%'; } else sb.style.display='none';
    const ab=el.querySelector('.abil'); { let h=''; const slot=(key,A,cd)=>{ const rdy=cd<=0; return `<div class="slot${rdy?' ready':''}"><b>${key}</b>${A.name}<i style="width:${rdy?100:(1-cd/A.cd)*100}%"></i>${rdy?'':`<em>${Math.ceil(cd)}</em>`}</div>`; };
      if(H.z)h+=slot('Z',H.z,p.cdZ||0); if(H.x)h+=slot('X',H.x,p.cdX||0); if(H.passive)h+=`<div class="slot passive"><b>♥</b>${H.passive.name} +${H.passiveHeal}</div>`; if(ab.innerHTML!==h)ab.innerHTML=h; }
    let bh=''; if(p.shards)bh+=`<span style="background:#ff6fd8">KILLUD ${p.shards.n} · ${Math.ceil(p.shards.life)}s</span>`; if(p.waterShield>0)bh+=`<span style="background:#3fc9ff">VEEKILP ${p.waterShield}</span>`;""")
rep("""function drawBar(e){ const hpF=clamp(e.hp/e.maxHp,0,1); const supF=e.team==='p'?(e.superReady?1:e.superCharge/e.hero.sup.need):0; const key=Math.round(hpF*200)+'|'+Math.round(supF*50)+'|'+(e.superReady?1:0)+(e.hidden?'h':'');""",
"""function drawBar(e){ const hpF=clamp(e.hp/e.maxHp,0,1); const H=e.hero; const supF=e.team==='p'?(H.sup?(e.superReady?1:e.superCharge/H.sup.need):(H.x?1-Math.min(1,(e.cdX||0)/H.x.cd):(H.z?1-Math.min(1,(e.cdZ||0)/H.z.cd):0))):0; const rdy=e.team==='p'&&(H.sup?e.superReady:supF>=1); const key=Math.round(hpF*200)+'|'+Math.round(supF*50)+'|'+(rdy?1:0)+(e.hidden?'h':'');""")
rep("""  if(e.team==='p'){ g.fillStyle='rgba(0,0,0,.65)'; g.fillRect(28,y+h+2,200,7); g.fillStyle=e.superReady?'#ffd23f':'#ff4fa3'; g.fillRect(30,y+h+4,196*supF,3); }""",
"""  if(e.team==='p'){ g.fillStyle='rgba(0,0,0,.65)'; g.fillRect(28,y+h+2,200,7); g.fillStyle=rdy?'#ffd23f':'#ff4fa3'; g.fillRect(30,y+h+4,196*supF,3); }""")

# ---------------------------------------------------------------- kangelasekaardid + pisipildid + stiilivalik + demo
rep("""  <p><b>${H.attack.name}</b> – ${H.attack.desc}<br><b class="s">★ ${H.sup.name}</b> – ${H.sup.desc}</p>`;""",
"""  <p><b>${H.attack.name}</b> – ${H.attack.desc}<br>${H.sup?`<b class="s">★ ${H.sup.name}</b> – ${H.sup.desc}`:[H.z?`<b class="s">Z ${H.z.name}</b> – ${H.z.desc} <i>(${H.z.cd} s)</i>`:'',H.x?`<b class="s">X ${H.x.name}</b> – ${H.x.desc} <i>(${H.x.cd} s)</i>`:'',H.passive?`<b class="s">♥ ${H.passive.name}</b> – ${H.passive.desc}`:''].filter(Boolean).join('<br>')}</p>${H.modelPaper?'<img class="thumb" alt="">':''}`;""")
rep("""function buildDemo(){ demo.forEach(m=>scene.remove(m)); demo.length=0; Object.values(HEROES).forEach((H,i)=>{ const m=(H.model&&buildModel(H.model))||H.build(); m.position.set((i-1)*4,0,2); m.rotation.y=Math.PI*.9; scene.add(m); demo.push(m); if(m.userData.model){ const fake={mesh:m}; animLoop(fake,'idle'); } }); }""",
"""function buildDemo(){ demo.forEach(m=>scene.remove(m)); demo.length=0; const all=Object.values(HEROES); all.forEach((H,i)=>{ const mk=heroModel(H); const m=(mk&&buildModel(mk))||H.build(); m.position.set((i-(all.length-1)/2)*3.4,0,2); m.rotation.y=Math.PI*.9; scene.add(m); demo.push(m); if(m.userData.model){ const fake={mesh:m}; animLoop(fake,'idle'); } }); }
// kangelasekaardi pisipilt lapse joonistusest (paberinuku tekstuur)
function heroThumbs(){ Object.values(HEROES).forEach(H=>{ if(!H.modelPaper||!GLTF[H.modelPaper])return; let tex=null; GLTF[H.modelPaper].scene.traverse(o=>{ if(!tex&&o.isMesh&&o.material&&o.material.map)tex=o.material.map; }); if(!tex||!tex.image)return;
  try{ const img=tex.image; const s=96/Math.max(img.width,img.height); const c=document.createElement('canvas'); c.width=Math.max(1,Math.round(img.width*s)); c.height=Math.max(1,Math.round(img.height*s)); c.getContext('2d').drawImage(img,0,0,c.width,c.height); const url=c.toDataURL(); document.querySelectorAll(`.hero[data-k="${H.key}"] .thumb`).forEach(im=>{ im.src=url; im.style.display='block'; }); }catch(e){ console.warn('pisipilt',e); } }); }
$('#styleSeg').querySelectorAll('button').forEach(b=>{ b.classList.toggle('on',b.dataset.s===SET.heroStyle); b.addEventListener('click',()=>{ SET.heroStyle=b.dataset.s; saveSettings(); $('#styleSeg').querySelectorAll('button').forEach(x=>x.classList.toggle('on',x===b)); buildDemo(); }); });""")
rep("""loadModels((d,n)=>{ startBtn.textContent=`LAADIN MUDELEID… ${d}/${n}`; }).then(n=>{ ensureArena(activeMapRows()); buildDemo(); startBtn.disabled=false;""",
"""loadModels((d,n)=>{ startBtn.textContent=`LAADIN MUDELEID… ${d}/${n}`; }).then(n=>{ ensureArena(activeMapRows()); buildDemo(); heroThumbs(); startBtn.disabled=false;""")

# ---------------------------------------------------------------- paberinukk pöörab kaamera poole (iga vaate jaoks eraldi)
rep("""function renderViews(){
  const W=innerWidth,H=innerHeight;""",
"""function faceCam(cam){ for(const e of ents){ const u=e.mesh.userData; if(u.M&&u.M.paper&&e.mesh.visible){ e.mesh.rotation.y=Math.atan2(cam.position.x-e.pos.x,cam.position.z-e.pos.z); } } }
function renderViews(){
  const W=innerWidth,H=innerHeight;""")
rep("""    if(p.bar)p.bar.sp.visible=false; renderWith(p.cam,'v'+n+'_'+i,x,0,w,H); if(p.bar)p.bar.sp.visible=p.alive; });""",
"""    if(p.bar)p.bar.sp.visible=false; faceCam(p.cam); renderWith(p.cam,'v'+n+'_'+i,x,0,w,H); if(p.bar)p.bar.sp.visible=p.alive; });""")

# ---------------------------------------------------------------- hääled
rep("""  h_sade:{attack:'shout',sup:'sup',hurt:'groan',low:'groan',death:'scream',win:'laugh'},
};""",
"""  h_sade:{attack:'shout',sup:'sup',hurt:'groan',low:'groan',death:'scream',win:'laugh'},
  h_kild:{attack:'shout',sup:'sup',hurt:'groan',low:'groan',death:'scream',win:'laugh'},
  h_vikat:{attack:'shout',sup:'sup',hurt:'groan',low:'groan',death:'scream',win:'laugh'},
  h_kapi:{attack:'shout',sup:'sup',hurt:'groan',low:'groan',death:'scream',win:'laugh'},
};""")
rep("""const VOICE_PROFILE={h_kalju:{base:105,var:.2,syl:.12,gap:.04,wave:'sawtooth',rate:.92},""",
"""const VOICE_PROFILE={h_kild:{base:340,var:.3,syl:.08,gap:.03,wave:'square',rate:1.1},h_vikat:{base:88,var:.2,syl:.14,gap:.05,wave:'sawtooth',rate:.85},h_kapi:{base:170,var:.2,syl:.12,gap:.05,wave:'triangle',rate:.95},h_kalju:{base:105,var:.2,syl:.12,gap:.04,wave:'sawtooth',rate:.92},""")
rep("""function speakTest(){ const fake=Math.random()<.4?{hero:HEROES[pick(['kalju','vilkur','sade'])]}""",
"""function speakTest(){ const fake=Math.random()<.4?{hero:HEROES[pick(['kalju','vilkur','sade','kild','vikat','kapi'])]}""")

# ---------------------------------------------------------------- silumine
rep("""window.MOLL={state,ents,MODELS,HEROES,BOTS,""", """window.MOLL={state,ents,MODELS,HEROES,BOTS,SET,GLTF,heroModel,lockEnemy,summonShards,shockwave,""")

open(P, 'w', encoding='utf-8').write(s)
print('patch OK', len(s))
