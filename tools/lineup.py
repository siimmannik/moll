"""Vastaste rivi pildile (kontrolliks): python3 tools/lineup.py out.png [tüübid=roomaja,laskur,jassakas,pommar,kilp,rott,kuningas]"""
import sys, subprocess, time, os
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = sys.argv[1]; types = (sys.argv[2] if len(sys.argv) > 2 else 'roomaja,laskur,jassakas,pommar,kilp,rott').split(',')
port = 8770
srv = subprocess.Popen([sys.executable, '-m', 'http.server', str(port), '--bind', '127.0.0.1'], cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(0.8)
try:
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        ctx = b.new_context(viewport={'width': 1200, 'height': 560})
        ctx.add_init_script("try{localStorage.setItem('moll_settings',JSON.stringify({ssao:false,torchShadow:false,bloom:false,sound:false,voice:'off',heroStyle:'poly',diff:1,gameMode:'horde',night:true}));}catch(e){}")
        pg = ctx.new_page(); msgs = []
        pg.on('console', lambda m: msgs.append(m.type + ': ' + m.text)); pg.on('pageerror', lambda e: msgs.append('PAGEERROR ' + str(e)))
        pg.goto(f'http://127.0.0.1:{port}/dist/index.html?lite')
        pg.wait_for_function("document.getElementById('start') && !document.getElementById('start').disabled", timeout=180000)
        pg.evaluate("MOLL.manual=true"); time.sleep(0.3); pg.evaluate("MOLL.tick(1/60)")
        pg.evaluate("document.querySelector('#pick1 .hero[data-k=\"kalju\"]').click()"); pg.click('#start')
        pg.wait_for_function("MOLL.state.mode==='play'", timeout=30000)
        pg.evaluate("for(let i=0;i<30;i++)MOLL.tick(1/60); MOLL.state.queue.length=0; for(const e of MOLL.ents){ if(e.team==='e')e.pos.set(40,0,40); }")
        px, pz = pg.evaluate("[MOLL.state.players[0].pos.x, MOLL.state.players[0].pos.z]"); lz = pz - 7
        n = len(types); sp = float(os.environ.get('SP','3.2')); CAMY=float(os.environ.get('CAMY','3.6')); CAMDZ=float(os.environ.get('CAMDZ','2'))
        for i, t in enumerate(types):
            x = (i - (n - 1) / 2) * sp
            pg.evaluate(f"(()=>{{ const e=MOLL.makeBot('{t}',{px+x},{lz}); MOLL.ents.push(e); e.spawnAnim=0; e.stun=99; e.facing=0; e.mesh.position.copy(e.pos); if(e.mesh.userData.model){{ e.mesh.userData.oneShot=null; e.mesh.userData.hold=false; }} }})()")
        pg.evaluate("for(let i=0;i<40;i++){ MOLL.tick(1/60); for(const e of MOLL.ents){ if(e.team==='e'&&Math.abs(e.pos.z-(" + str(lz) + "))<2){ e.stun=99; e.facing=0; e.kb.set(0,0,0); } } }")
        pg.evaluate(f"(()=>{{ const p=MOLL.state.players[0]; p.pos.set({px},0,{pz+1}); }})()")
        pg.evaluate("MOLL.tick(1/60)")
        # fikseeritud kaamera
        pg.evaluate(f"(()=>{{ const p=MOLL.state.players[0]; p.cam.position.set({px},{CAMY},{pz+CAMDZ}); p.cam.lookAt({px},1.1,{lz}); p.cam.updateMatrixWorld(); }})()")
        pg.evaluate("document.body.classList.add('lineup'); const st=document.createElement('style'); st.textContent='.lineup #hud,.lineup .hud,.lineup #msg,.lineup #subs,.lineup #help{display:none!important}'; document.head.appendChild(st)")
        pg.evaluate("MOLL.render()"); pg.screenshot(path=out, timeout=180000)
        if os.environ.get('DEBUG_FLAME'):
            print(pg.evaluate("(()=>{ const e=MOLL.ents.find(e=>e.type==='pommar'); const sp=e.fl.sp; sp.scale.set(2.5,3.5,1); sp.material.color.setHex(0x00ff00); const cam=MOLL.state.players[0].cam; const v=sp.position.clone().project(cam); return {ndc:v.toArray().map(x=>+x.toFixed(2)), frustum:cam.frustumCulled, mat:sp.material.visible, sceneHas:MOLL.scene.children.includes(sp)}; })()"))
            pg.evaluate("MOLL.render()"); pg.screenshot(path=out.replace('.png','_dbg.png'), timeout=180000)
        print('pommar:', pg.evaluate("(()=>{ const e=MOLL.ents.find(e=>e.type==='pommar'); if(!e)return null; const b=e.bomb; const w=new THREE.Vector3(); b.getWorldPosition(w); return {parent:b.parent.name, world:w.toArray().map(v=>+v.toFixed(2)), fl:e.fl?e.fl.sp.position.toArray().map(v=>+v.toFixed(2)):null, flVisible:e.fl?e.fl.sp.visible:null, op:e.fl?e.fl.sp.material.opacity:null, inScene:e.fl?e.fl.sp.parent===MOLL.scene:null}; })()"))
        print('tüübid:', types, '| vead:', [m for m in msgs if 'error' in m.lower() or 'PAGEERROR' in m or 'warn' in m.lower()][:5])
        b.close()
finally:
    srv.terminate()
