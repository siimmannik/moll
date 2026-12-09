# Rakendab v52 muudatused: python3 patch_v52.py <sisend.html> <väljund.html> <v52.js> <v52.css>
import sys
src,dst,js,css=sys.argv[1:5]
s=open(src,encoding='utf8').read(); J=open(js,encoding='utf8').read(); C=open(css,encoding='utf8').read()
def R(old,new,count=1):
    global s
    n=s.count(old)
    if n!=count: raise SystemExit(f'ANKUR {n}x (oodati {count}): {old[:90]!r}')
    s=s.replace(old,new)
R('</style>',C+'\n</style>',count=s.count('</style>')) if False else None
i=s.index('</style>'); s=s[:i]+C+'\n'+s[i:]
R('<div id="msg"><b></b><span></span></div>','<div id="msg"><b></b><span></span></div>\n  <div id="combo"><b>0×</b><span>KOMBO</span><em><i></i></em></div>')
R('<div id="diag"></div>','<div id="diag"></div>\n<div id="cards"></div>')
R('<div><b id="oKills">0</b><span>Botti maha</span></div>','<div><b id="oKills">0</b><span>Botti maha</span></div><div><b id="oCombo">0</b><span>Parim kombo</span></div>')
R("if(e.team==='p'&&e.buffs&&e.buffs.giant>0)amt=Math.round(amt*.5);","if(e.team==='p'&&e.buffs&&e.buffs.giant>0)amt=Math.round(amt*.5);\n  if(src&&src.team==='p'&&src.up)amt=V52.outDmg(src,e,amt,big);")
R("e.hp-=amt; e.lastHurt=state.time; e.hurtT=.1;","e.hp-=amt; e.lastHurt=state.time; e.hurtT=.1; V52.onHit(e,amt,src,big);")
R("if(!src.superReady){ src.superCharge+=amt;","if(!src.superReady){ src.superCharge+=amt*(1+.3*V52.lv(src,'cool'));")
R("else removeEntity(e); }\n  else { burst(e.pos,24,0xff5c5c,.3);","else removeEntity(e); V52.onKill(e,src); }\n  else { burst(e.pos,24,0xff5c5c,.3);")
R("y:p.pos.y+.1}); }\n  p.vy-=GRAV*dt;","y:p.pos.y+.1}); }\n  else if(inp.jump&&!p.onGround&&p.stun<=0&&!p.dash)V52.airJump(p);\n  p.vy-=GRAV*dt;")
R("let spdMul=p.buffs.speed>0?1.5:1;","let spdMul=p.buffs.speed>0?1.5:1; spdMul*=V52.spdMul(p);")
R("if(r!=='nocd')p.cdZ=H.z.cd;","if(r!=='nocd')p.cdZ=H.z.cd*V52.cdMul(p);")
R("if(r!=='nocd')p.cdX=H.x.cd;","if(r!=='nocd')p.cdX=H.x.cd*V52.cdMul(p);")
R("if(!state.queue.length&&left===0){ state.waveState='break'; state.timer=4;","if(!state.queue.length&&left===0){ state.waveState='break'; state.timer=4; V52.waveCleared();")
R("if(!foesAlive.length&&state.duelT>1){ state.waveState='break'; state.timer=3.5;","if(!foesAlive.length&&state.duelT>1){ state.waveState='break'; state.timer=3.5; V52.duelWon();")
R("function tick(dt){ if(state.slowmo>0)","function tick(dt){ const rdt=dt; if(state.slowmo>0)")
R("if(state.mode==='play'){ updateFlows(dt);","if(state.mode==='play'&&!V52.PICK.on){ updateFlows(dt);")
R("updateBars(); updateDemo(dt); updateCamera(dt);","updateBars(); updateDemo(dt); V52.update(dt,rdt); updateCamera(dt);")
R("ac(); window.focus(); canvas.focus(); tryLock();\n}","V52.reset(); ac(); window.focus(); canvas.focus(); tryLock();\n}")
R("function exitToMenu(){","function exitToMenu(){ V52.leave();")
R("function gameOver(){ state.mode='over';","function gameOver(){ state.mode='over'; $('#oCombo').textContent=V52.CB.best; V52.leave();")
R("const clock=new THREE.Clock();",J+"\nV52.initUI(); MOLL.V52=V52;\nconst clock=new THREE.Clock();")
R("function setPause(on){ if(state.mode!=='play'&&state.mode!=='pause')return;","function setPause(on){ if(state.mode!=='play'&&state.mode!=='pause')return; if(on&&typeof V52!=='undefined'&&V52.picking)return;")
open(dst,'w',encoding='utf8').write(s); print('patch OK',len(s))
