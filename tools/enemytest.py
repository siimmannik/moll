"""Sihitud test v42: purunevad esemed, pommar, kilbimees, rott, bossi faasid. python3 tools/enemytest.py <välj.png>"""
import sys, subprocess, time, json, os
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = sys.argv[1]; port = 8768
srv = subprocess.Popen([sys.executable, '-m', 'http.server', str(port), '--bind', '127.0.0.1'], cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(0.8)
STEP = """(o)=>{ const K=MOLL.keys, O=MOLL.once; for(const k in K)K[k]=false; for(const k of (o.keys||[])){ K[k]=true; O[k]=true; } const n=Math.round(o.secs*60); for(let i=0;i<n;i++){ MOLL.tick(1/60); for(const k of (o.keys||[]))O[k]=false; } for(const k in K)K[k]=false; return MOLL.state.time; }"""
P = "MOLL.state.players[0]"
def js_spawn(t, x, z): return f"(()=>{{ const e=MOLL.makeBot('{t}',{x},{z}); MOLL.ents.push(e); e.spawnAnim=0; return e.type; }})()"
try:
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        ctx = b.new_context(viewport={'width': 800, 'height': 450})
        ctx.add_init_script("try{localStorage.setItem('moll_settings',JSON.stringify({ssao:false,torchShadow:false,bloom:false,sound:false,voice:'off',heroStyle:'poly',diff:1,gameMode:'horde'}));}catch(e){}")
        pg = ctx.new_page(); msgs = []
        pg.on('console', lambda m: msgs.append(m.type + ': ' + m.text))
        pg.on('pageerror', lambda e: msgs.append('PAGEERROR ' + str(e)))
        pg.goto(f'http://127.0.0.1:{port}/' + os.environ.get('PLAYTEST_PAGE', 'dist/index.html') + '?lite')
        pg.wait_for_function("document.getElementById('start') && !document.getElementById('start').disabled", timeout=180000)
        pg.evaluate("MOLL.manual=true"); time.sleep(0.3); pg.evaluate("MOLL.tick(1/60)")
        pg.evaluate("document.querySelector('#pick1 .hero[data-k=\"kalju\"]').click()"); pg.click('#start')
        pg.wait_for_function("MOLL.state.mode==='play'", timeout=30000)
        def step(secs, keys=()): return pg.evaluate(STEP, {'secs': secs, 'keys': list(keys)})
        def shot(path): pg.evaluate("MOLL.render()"); pg.screenshot(path=path, timeout=180000)
        def aim(x, z): pg.evaluate(f"{P}.yaw=Math.atan2({x}-{P}.pos.x,{z}-{P}.pos.z); {P}.facing={P}.yaw")
        step(0.5)
        # kõik laine-vastased eemale
        pg.evaluate("MOLL.state.queue.length=0; for(const e of MOLL.ents){ if(e.team==='e'){ e.pos.set(40,0,40); } }")
        print('purunevaid:', pg.evaluate("MOLL.BREAKABLES.length"), 'liigid:', pg.evaluate("[...new Set(MOLL.BREAKABLES.map(b=>b.key))]"), 'OBST', pg.evaluate("MOLL.OBST.length"))
        # --- PURUNEV: löö kasti kuni puruneb ---
        bk = pg.evaluate("(()=>{ const b=MOLL.BREAKABLES.find(b=>b.alive&&b.max===2); return b?[b.x,b.z,b.key]:null; })()")
        if bk:
            bx, bz, key = bk
            pg.evaluate(f"{P}.pos.set({bx}-2.6,0,{bz}); {P}.onGround=true; {P}.vy=0"); aim(bx, bz)
            n0 = pg.evaluate("MOLL.OBST.length")
            hps = []
            for i in range(3):
                step(0.05, ['Space']); step(0.45); hps.append(pg.evaluate(f"(MOLL.BREAKABLES.find(b=>b.x==={bx}&&b.z==={bz})||{{}}).hp"))
            print('PURUNEV', key, 'hp jada', hps, 'elus?', pg.evaluate(f"MOLL.BREAKABLES.find(b=>b.x==={bx}&&b.z==={bz}).alive"), 'OBST', n0, '->', pg.evaluate("MOLL.OBST.length"), 'pickups', pg.evaluate("MOLL.pickups.length"))
            pg.evaluate("MOLL.render()"); shot(out.replace('.png', '_break.png'))
        # --- KILBIMEES: eest blokk, tagant mõjub ---
        pg.evaluate(f"{P}.pos.set(0,0,18); {P}.onGround=true; {P}.vy=0"); pg.evaluate(js_spawn('kilp', 0, 14)); step(0.1)
        pg.evaluate("(()=>{ const e=MOLL.ents.find(e=>e.type==='kilp'); e.stun=9; e.facing=0; e.pos.set(0,0,14); })()")   # nägu +Z (mängija poole)
        step(1.0); hp0 = pg.evaluate("MOLL.ents.find(e=>e.type==='kilp').hp"); aim(0, 14)
        pg.evaluate(f"{P}.pos.set(0,0,16.4)"); step(0.05, ['Space']); step(0.4)
        hp1 = pg.evaluate("MOLL.ents.find(e=>e.type==='kilp').hp")
        step(0.5); pg.evaluate(f"{P}.pos.set(0,0,11.6); MOLL.ents.find(e=>e.type==='kilp').facing=0; MOLL.ents.find(e=>e.type==='kilp').stun=9"); aim(0, 14); step(0.05, ['Space']); step(0.4)
        hp2 = pg.evaluate("MOLL.ents.find(e=>e.type==='kilp').hp")
        shield = pg.evaluate("(()=>{ const e=MOLL.ents.find(e=>e.type==='kilp'); let n=0; e.mesh.traverse(o=>{ if(o.isMesh&&/shield/i.test(o.name))n++; }); return n; })()")
        print('KILBIMEES: hp', hp0, '-> eest', hp1, '-> tagant', hp2, '| kilbi meshe:', shield, '| hoiatus näidatud:', pg.evaluate("!!MOLL.state.shieldHint"))
        shot(out.replace('.png', '_kilp.png'))
        # pööramiskiirus
        pg.evaluate("(()=>{ const e=MOLL.ents.find(e=>e.type==='kilp'); e.stun=0; e.facing=0; })()"); pg.evaluate(f"{P}.pos.set(0,0,6)")
        fs = [pg.evaluate("MOLL.ents.find(e=>e.type==='kilp').facing")]
        for i in range(4): step(0.25); fs.append(round(pg.evaluate("MOLL.ents.find(e=>e.type==='kilp').facing"), 2))
        print('   kilbimehe pööre (sihtmärk 180°=3.14) 0.25s sammudega:', fs)
        pg.evaluate("(()=>{ const e=MOLL.ents.find(e=>e.type==='kilp'); e.hp=0; e.alive=false; MOLL.scene.remove(e.mesh); MOLL.ents.splice(MOLL.ents.indexOf(e),1); })()")
        # --- POMMAR ---
        pg.evaluate(f"{P}.pos.set(0,0,18); {P}.hp={P}.maxHp"); pg.evaluate(js_spawn('pommar', 0, 8)); step(0.05)
        hasBomb = pg.evaluate("!!MOLL.ents.find(e=>e.type==='pommar').bomb")
        fuse = None; t = 0
        for i in range(60):
            step(0.1); t += 0.1
            f = pg.evaluate("(()=>{ const e=MOLL.ents.find(e=>e.type==='pommar'); return e?(e.fuse===undefined?null:e.fuse):'DEAD'; })()")
            if f is not None: fuse = f; break
        print('POMMAR: pomm peas', hasBomb, '| jõudis kohale', round(t, 1), 's, fuse', fuse, '| kaugus', pg.evaluate(f"(()=>{{ const e=MOLL.ents.find(e=>e.type==='pommar'); return e?+e.pos.distanceTo({P}.pos).toFixed(2):null; }})()"))
        step(0.4); shot(out.replace('.png', '_pommar.png'))
        php = pg.evaluate(f"{P}.hp"); step(1.0)
        print('   pärast pauku: mängija hp', php, '->', pg.evaluate(f"{P}.hp"), '| pommar alive?', pg.evaluate("!!MOLL.ents.find(e=>e.type==='pommar'&&e.alive)"), 'exploded?', pg.evaluate("(MOLL.ents.find(e=>e.type==='pommar')||{}).exploded"))
        shot(out.replace('.png', '_boom.png'))
        # pommar tapetakse enne: peab plahvatama väikselt, vastased ümber saavad viga, mängija mitte
        pg.evaluate(f"{P}.pos.set(0,0,20); {P}.hp={P}.maxHp"); pg.evaluate(js_spawn('pommar', 0, 8)); pg.evaluate(js_spawn('roomaja', 1.5, 8)); step(0.05)
        pg.evaluate("(()=>{ for(const e of MOLL.ents){ if(e.type==='roomaja'&&Math.abs(e.pos.z-8)<1)e.stun=9; if(e.type==='pommar'){ e.stun=9; } } })()")
        rh0 = pg.evaluate("MOLL.ents.find(e=>e.type==='roomaja'&&Math.abs(e.pos.z-8)<1).hp")
        pg.evaluate("(()=>{ const e=MOLL.ents.find(e=>e.type==='pommar'&&e.alive); e.hp=1; })()")
        pg.evaluate(f"{P}.pos.set(0,0,10.2)"); aim(0, 8); step(0.05, ['Space']); step(0.5)
        print('   tapetud enne: roomaja hp', rh0, '->', pg.evaluate("(MOLL.ents.find(e=>e.type==='roomaja'&&Math.abs(e.pos.z-8)<1)||{hp:'surnud'}).hp"), '| mängija hp', pg.evaluate(f"{P}.hp"))
        # --- ROTT ---
        pg.evaluate(f"{P}.pos.set(0,0,18); {P}.hp={P}.maxHp; for(const e of MOLL.ents){{ if(e.team==='e'&&e.alive&&e.type!=='rott')e.pos.set(40,0,40); }}")
        pg.evaluate(js_spawn('rott', 0, 10)); step(0.05)
        print('ROTT: mudel', pg.evaluate("(()=>{ const e=MOLL.ents.find(e=>e.type==='rott'); return {model:!!e.mesh.userData.model, legs:e.mesh.userData.legs?e.mesh.userData.legs.length:0, h:e.height, r:e.radius}; })()"))
        bites = 0; hpP = pg.evaluate(f"{P}.hp"); ds = []
        for i in range(40):
            step(0.1); h = pg.evaluate(f"{P}.hp")
            if h < hpP: bites += 1; hpP = h
            ds.append(round(pg.evaluate(f"(()=>{{ const e=MOLL.ents.find(e=>e.type==='rott'); return e?e.pos.distanceTo({P}.pos):-1; }})()"), 1))
        print('   4 s jooksul hammustusi', bites, 'mängija hp', pg.evaluate(f"{P}.hp"), '| kaugus iga 0.5s', ds[::5])
        shot(out.replace('.png', '_rott.png'))
        # rott stomp
        pg.evaluate("(()=>{ const e=MOLL.ents.find(e=>e.type==='rott'); e.pos.set(0,0,18); e.stun=5; e.scurry=0; })()"); pg.evaluate(f"{P}.pos.set(0.2,1.6,18); {P}.onGround=false; {P}.vy=-3"); step(0.4)
        print('   rott pärast pealehüpet elus?', pg.evaluate("!!MOLL.ents.find(e=>e.type==='rott'&&e.alive)"))
        # --- BOSSI FAASID ---
        pg.evaluate(f"{P}.pos.set(0,0,20); {P}.hp={P}.maxHp"); pg.evaluate(js_spawn('kuningas', 0, 8)); step(0.1)
        n0 = pg.evaluate("MOLL.ents.filter(e=>e.team==='e'&&e.alive).length")
        pg.evaluate("(()=>{ const e=MOLL.ents.find(e=>e.type==='kuningas'); e.hp=e.maxHp*.45; })()"); step(0.3); time.sleep(1.2); step(0.5)
        n1 = pg.evaluate("MOLL.ents.filter(e=>e.team==='e'&&e.alive).length")
        print('BOSS faas', pg.evaluate("MOLL.ents.find(e=>e.type==='kuningas').phase"), 'vastaseid', n0, '->', n1, '| emissive', pg.evaluate("MOLL.ents.find(e=>e.type==='kuningas').mats[0].emissive.getHexString()"))
        shot(out.replace('.png', '_boss2.png'))
        sp0 = pg.evaluate("MOLL.ents.find(e=>e.type==='kuningas').bot.speed")
        pg.evaluate("(()=>{ const e=MOLL.ents.find(e=>e.type==='kuningas'); e.hp=e.maxHp*.15; })()"); step(0.5)
        print('   faas', pg.evaluate("MOLL.ents.find(e=>e.type==='kuningas').phase"), 'speed', sp0, '->', pg.evaluate("MOLL.ents.find(e=>e.type==='kuningas').bot.speed"), 'slowmo', pg.evaluate("MOLL.state.slowmo"), 'subtitle:', pg.evaluate("(document.getElementById('subs')||document.querySelector('.subtitle')||{textContent:'?'}).textContent").strip()[:80])
        shot(out)
        # laine koosseis
        print('waveComp(3):', pg.evaluate("(()=>{ MOLL.state.wave=3; const q=[]; return null; })()"), pg.evaluate("Object.entries(MOLL.BOTS).map(([k,v])=>k+':'+v.hp).join(' ')"))
        errs = [m for m in msgs if ('error' in m.lower() and 'ERR_CONNECTION' not in m) or 'PAGEERROR' in m or 'warn' in m.lower()]
        print('konsool:', len(msgs), 'vead:', len(errs)); [print('  ', e[:300]) for e in errs[:8]]
        b.close()
finally:
    srv.terminate()
