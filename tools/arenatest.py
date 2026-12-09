"""Areenistiili kontroll: python3 tools/arenatest.py <Kaardi nimi> <välj.png>
Teeb: ülevaatepilt kõrgelt, mängija vaade, vastaste rivi; trükib vead ja kolmnurkade arvu."""
import sys, subprocess, time, json, os
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
name, out = sys.argv[1], sys.argv[2]; port = 8772; theme = sys.argv[3] if len(sys.argv) > 3 else None
srv = subprocess.Popen([sys.executable, '-m', 'http.server', str(port), '--bind', '127.0.0.1'], cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(0.8)
STEP = """(o)=>{ const K=MOLL.keys, O=MOLL.once; for(const k in K)K[k]=false; for(const k of (o.keys||[])){ K[k]=true; O[k]=true; } const n=Math.round(o.secs*60); for(let i=0;i<n;i++){ MOLL.tick(1/60); for(const k of (o.keys||[]))O[k]=false; } for(const k in K)K[k]=false; return MOLL.state.time; }"""
try:
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        ctx = b.new_context(viewport={'width': 1100, 'height': 620})
        ctx.add_init_script("try{localStorage.setItem('moll_settings',JSON.stringify({ssao:false,torchShadow:false,bloom:false,sound:false,voice:'off',heroStyle:'poly',diff:1,gameMode:'horde'})); localStorage.setItem('moll_active',%s); if(%s)localStorage.setItem('moll_map_themes',JSON.stringify({[%s]:%s}));}catch(e){}" % (json.dumps(name), json.dumps(bool(theme)), json.dumps(name), json.dumps(theme)))
        pg = ctx.new_page(); msgs = []
        pg.on('console', lambda m: msgs.append(m.type + ': ' + m.text)); pg.on('pageerror', lambda e: msgs.append('PAGEERROR ' + str(e)))
        pg.goto(f'http://127.0.0.1:{port}/dist/index.html?lite')
        try: pg.wait_for_function("document.getElementById('start') && !document.getElementById('start').disabled", timeout=120000)
        except Exception as ex:
            print('LAADIMINE EBAÕNNESTUS'); [print('  ', m[:400]) for m in msgs if 'error' in m.lower() or 'PAGEERROR' in m][:10]; raise
        pg.evaluate("MOLL.manual=true"); time.sleep(0.3); pg.evaluate("MOLL.tick(1/60)")
        print('aktiivne kaart:', pg.evaluate("document.getElementById('mapNow').textContent"), '| stiil:', pg.evaluate("(MOLL.currentTheme()||{key:'krupt'}).key"), '| tag:', pg.evaluate("document.querySelector('.tag').textContent")[:60])
        pg.evaluate("MOLL.render()"); pg.screenshot(path=out.replace('.png', '_menu.png'), timeout=180000)
        pg.evaluate("document.querySelector('#pick1 .hero[data-k=\"kalju\"]').click()"); pg.click('#start')
        pg.wait_for_function("MOLL.state.mode==='play'", timeout=30000)
        def step(secs, keys=()): return pg.evaluate(STEP, {'secs': secs, 'keys': list(keys)})
        step(2.5)
        # mängija vaade
        pg.evaluate("MOLL.render()"); pg.screenshot(path=out.replace('.png', '_play.png'), timeout=180000)
        # ülevaade kõrgelt (fikseeritud kaamera)
        pg.evaluate("(()=>{ const p=MOLL.state.players[0]; p.cam.position.set(0,34,38); p.cam.lookAt(0,0,2); p.cam.updateMatrixWorld(); })()")
        pg.evaluate("document.body.classList.add('lineup'); const st=document.createElement('style'); st.textContent='.lineup #hud,.lineup .hud,.lineup #msg,.lineup #subs,.lineup #help,.lineup .hudp{display:none!important}'; document.head.appendChild(st)")
        pg.evaluate("MOLL.render()"); pg.screenshot(path=out.replace('.png', '_top.png'), timeout=180000)
        # vastaste rivi
        pg.evaluate("MOLL.state.queue.length=0; for(const e of MOLL.ents){ if(e.team==='e')e.pos.set(60,0,60); }")
        px, pz = 0, float(os.environ.get("PZ","8")); lz = float(os.environ.get("LZ","0"))
        types = ['roomaja', 'laskur', 'jassakas', 'kilp', 'pommar', 'rott', 'kuningas']
        for i, t in enumerate(types):
            x = (i - 3) * 2.5
            pg.evaluate(f"(()=>{{ const e=MOLL.makeBot('{t}',{px+x},{lz}); MOLL.ents.push(e); e.spawnAnim=0; e.stun=99; e.facing=0; e.mesh.position.copy(e.pos); if(e.mesh.userData.model){{ e.mesh.userData.oneShot=null; e.mesh.userData.hold=false; }} }})()")
        pg.evaluate("for(let i=0;i<40;i++){ MOLL.tick(1/60); for(const e of MOLL.ents){ if(e.team==='e'&&Math.abs(e.pos.z-(" + str(lz) + "))<2.5){ e.stun=99; e.facing=0; e.kb.set(0,0,0); } } }")
        pg.evaluate(f"(()=>{{ const p=MOLL.state.players[0]; p.pos.set({px},0,{pz+5}); }})()"); pg.evaluate("MOLL.tick(1/60)")
        pg.evaluate(f"(()=>{{ const p=MOLL.state.players[0]; p.cam.position.set({px},3.6,{pz+1.5}); p.cam.lookAt({px},1.3,{lz}); p.cam.updateMatrixWorld(); }})()")
        pg.evaluate("MOLL.render()"); pg.screenshot(path=out, timeout=180000)
        names = pg.evaluate("MOLL.ents.filter(e=>e.team==='e'&&e.alive).map(e=>e.type+'='+e.bot.name+(e.fly!==undefined?'(lendab)':'')+(e.shieldMesh?'(kilp)':'')+(e.prop?'(müts)':''))")
        print('vastased:', names)
        tri = pg.evaluate("(()=>{ let t=0,n=0; MOLL.arena.traverse(o=>{ if(o.isMesh){ n++; const g=o.geometry; t+=(g.index?g.index.count:g.attributes.position.count)/3; } }); return {meshes:n,ktri:Math.round(t/1000)}; })()")
        print('areen:', tri, '| OBST', pg.evaluate("MOLL.OBST.length"), 'purunevaid', pg.evaluate("MOLL.BREAKABLES.length"), 'tünne', pg.evaluate("MOLL.EXPLOSIVES.length"), 'trampliine', pg.evaluate("MOLL.TRAMPS.length"))
        errs = [m for m in msgs if ('error' in m.lower() and 'ERR_CONNECTION' not in m) or 'PAGEERROR' in m or 'warn' in m.lower()]
        print('konsool:', len(msgs), 'vead:', len(errs)); [print('  ', e[:300]) for e in errs[:8]]
        b.close()
finally:
    srv.terminate()
