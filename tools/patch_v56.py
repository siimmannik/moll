# python3 tools/patch_v56.py <index.html (v54-ga)> <v56.js> <v56.css>   – muudab faili kohapeal
import sys
f,js,css=sys.argv[1:4]
s=open(f,encoding='utf8').read(); J=open(js,encoding='utf8').read(); C=open(css,encoding='utf8').read()
def R(old,new,count=1):
    global s
    n=s.count(old)
    if n!=count: raise SystemExit(f'ANKUR {n}x (oodati {count}): {old[:90]!r}')
    s=s.replace(old,new)
i=s.index('</style>'); s=s[:i]+C+'\n'+s[i:]
R('<meta charset="utf-8">','<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover">\n<meta name="apple-mobile-web-app-capable" content="yes">\n<meta name="mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">\n<meta name="apple-mobile-web-app-title" content="MÖLL">\n<meta name="theme-color" content="#232032">\n<link rel="manifest" href="manifest.webmanifest">\n<link rel="apple-touch-icon" href="apple-touch-icon.png">')
R("return inp;\n}\nfunction fwd(p)","V56.input(p,inp,dt); return inp;\n}\nfunction fwd(p)")
R("function renderViews(){","function renderViews(){ if(V56.render())return;")
R("V54.update(dt,rdt); updateCamera(dt);","V54.update(dt,rdt); V56.update(rdt); updateCamera(dt);")
R("function tryLock(){ ","function tryLock(){ if(V56.touch())return; ")
R("AC=new (window.AudioContext||window.webkitAudioContext)();","AC=new (window.AudioContext||window.webkitAudioContext)(); V56.audio(AC);")
R("const LITE=/[?&]lite/.test(location.search);","const LITE=/[?&]lite/.test(location.search)||(matchMedia('(pointer:coarse)').matches&&!/[?&]full/.test(location.search));")
R("renderer.setPixelRatio(Math.min(devicePixelRatio,2));","renderer.setPixelRatio(Math.min(devicePixelRatio,LITE?1.5:2));")
R("*/ if(state.nPlayers===1){ if(keys.ArrowUp)","*/ if(state.nPlayers===1||V56.hosting()){ if(keys.ArrowUp)")
R("function choose(i){ if(PICK.lock)return;","function choose(i){ if(PICK.lock)return; if(typeof V56!=='undefined'&&V56.blockPick(PICK.p))return;")
R("$('#start').addEventListener('click',startGame);","$('#start').addEventListener('click',()=>{ if(V56.onStart()===false)return; startGame(); });")
R("const clock=new THREE.Clock();",J+"\nV56.initUI(); MOLL.V56=V56;\nconst clock=new THREE.Clock();")
open(f,'w',encoding='utf8').write(s); print('patch v56 OK',len(s))
