# v54 (pärast v52+v53): python3 patch_v54.py <v54.js> <v54.css> <maps.js> <fail> [<fail2> ...]  – muudab faile kohapeal; ankur võib olla ükskõik millises
import sys
js,css,maps=[open(p,encoding='utf8').read() for p in sys.argv[1:4]]; paths=sys.argv[4:]
F={p:open(p,encoding='utf8').read() for p in paths}
def R(old,new):
    hits=[p for p in F if old in F[p]]; n=sum(F[p].count(old) for p in F)
    if n!=1: raise SystemExit(f'ANKUR {n}x: {old[:90]!r}')
    F[hits[0]]=F[hits[0]].replace(old,new)
R("const TILE=4;",maps+"\nconst TILE=4;")
R("sun.shadow.mapSize.set(2048,2048);","sun.shadow.mapSize.set(2048,2048); sun.shadow.normalBias=.02;")
R("applyDaytime(); builtMapKey=key; }","applyDaytime(); builtMapKey=key; if(typeof V54!=='undefined')V54.dress(); }")
R("const skin=T&&T.foes&&T.foes[type];","const skin=(typeof V54!=='undefined'&&V54.drawSkin(type))||(T&&T.foes&&T.foes[type]);")
R("function faceCam(cam){","function faceCam(cam){ V54.face(cam);")
R("V52.onKill(e,src); }","V52.onKill(e,src); V54.onKill(e,src); }")
R("spdMul*=V52.spdMul(p);","spdMul*=V52.spdMul(p)*V54.spdMul(p);")
R("if(n%5===0)add('kuningas',1);","if(V54.bossWave(n))add('kuningas',1);")
R("function startGame2(){","function startGame2(){ V54.preStart();")
R("V52.reset(); ac();","V52.reset(); V54.reset(); ac();")
R("V52.update(dt,rdt);","V52.update(dt,rdt); V54.update(dt,rdt);")
R("if(state.mode==='play'&&!V52.PICK.on){ updateFlows(dt);","if(state.mode==='play'&&!V52.PICK.on&&!V54.frozen()){ updateFlows(dt);")
R("function exitToMenu(){ V52.leave();","function exitToMenu(){ V52.leave(); V54.leave();")
R("const key=p.hero.key==='kapi'?'kild':'kapi'; if(!GLTF[key])return; const m=buildModel(key); if(!m)return; m.scale.setScalar(.36);","const sel=V54.petSel(p); const key=sel.key; const m=sel.mesh||(GLTF[key]&&buildModel(key)); if(!m)return; if(!sel.mesh)m.scale.setScalar(.36);")
R("hop:0,biteT:0,coinT:0,name:key==='kapi'?'PISI-KAPI':'PISI-KILD',","hop:0,biteT:0,coinT:0,name:sel.name,paper:!!sel.mesh,")
R("MOLL.V53=V53;","MOLL.V53=V53;\n"+js+"\nV54.initUI(); MOLL.V54=V54;")
i=[p for p in F if '<div id="game">' in F[p]][0]; s=F[i]; k=s.rindex('</style>',0,s.index('<div id="game">')); F[i]=s[:k]+css+'\n'+s[k:]
for p in F: open(p,'w',encoding='utf8').write(F[p])
print('patch v54 OK',{p.split('/')[-1]:len(F[p]) for p in F})
