"""Pikk simulatsioon: mängija on surematu ja ründab automaatselt; jälgib laineid, vastaste tüüpe, vigu. python3 tools/soak.py [sekundid=150]"""
import sys, subprocess, time, json, os
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SECS = int(sys.argv[1]) if len(sys.argv) > 1 else 150; port = 8771
srv = subprocess.Popen([sys.executable, '-m', 'http.server', str(port), '--bind', '127.0.0.1'], cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(0.8)
STEP = """(o)=>{ const K=MOLL.keys, O=MOLL.once; for(const k in K)K[k]=false; for(const k of (o.keys||[])){ K[k]=true; O[k]=true; } const n=Math.round(o.secs*60); for(let i=0;i<n;i++){ MOLL.tick(1/60); for(const k of (o.keys||[]))O[k]=false; } for(const k in K)K[k]=false; return MOLL.state.time; }"""
AIM = "()=>{ const p=MOLL.state.players[0]; p.hp=p.maxHp; p.invuln=9; let best=null,bd=1e9; for(const e of MOLL.ents){ if(e.team!=='e'||!e.alive||e.peaceful)continue; const d=e.pos.distanceTo(p.pos); if(d<bd){bd=d;best=e;} } if(best){ p.yaw=Math.atan2(best.pos.x-p.pos.x,best.pos.z-p.pos.z); p.facing=p.yaw; } return bd; }"
try:
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        ctx = b.new_context(viewport={'width': 800, 'height': 450})
        ctx.add_init_script("try{localStorage.setItem('moll_settings',JSON.stringify({ssao:false,torchShadow:false,bloom:false,sound:false,voice:'off',heroStyle:'poly',diff:1,gameMode:'horde'})); localStorage.setItem('moll_active',%s);}catch(e){}" % json.dumps(os.environ.get('MAP','Krüpt')))
        pg = ctx.new_page(); msgs = []
        pg.on('console', lambda m: msgs.append(m.type + ': ' + m.text)); pg.on('pageerror', lambda e: msgs.append('PAGEERROR ' + str(e)))
        pg.goto(f'http://127.0.0.1:{port}/dist/index.html?lite')
        pg.wait_for_function("document.getElementById('start') && !document.getElementById('start').disabled", timeout=180000)
        pg.evaluate("MOLL.manual=true; MOLL.noRender=true"); time.sleep(0.3); pg.evaluate("MOLL.tick(1/60)")
        pg.evaluate("document.querySelector('#pick1 .hero[data-k=\"kalju\"]').click()"); pg.click('#start')
        pg.wait_for_function("MOLL.state.mode==='play'", timeout=30000)
        def step(secs, keys=()): return pg.evaluate(STEP, {'secs': secs, 'keys': list(keys)})
        seen = {}; t = 0; lastWave = 0; log = []
        while t < SECS:
            d = pg.evaluate(AIM)
            keys = ['Space'] if d < 4 else (['KeyW'] if d < 40 else [])
            if d < 4 and t % 3 < 0.5: keys.append('ShiftLeft')
            step(0.5, keys); t += 0.5
            st = pg.evaluate("({wave:MOLL.state.wave,mode:MOLL.state.mode,types:MOLL.ents.filter(e=>e.team==='e'&&e.alive).map(e=>e.type),bossPh:(MOLL.ents.find(e=>e.type==='kuningas')||{}).phase,br:MOLL.BREAKABLES.filter(b=>!b.alive).length,ex:MOLL.EXPLOSIVES.filter(b=>!b.alive).length,score:MOLL.state.score})")
            for ty in st['types']: seen[ty] = seen.get(ty, 0) + 1
            if st['wave'] != lastWave: lastWave = st['wave']; log.append(f"t={t:.0f}s LAINE {st['wave']} skoor {st['score']}")
            if st['mode'] != 'play': log.append(f"t={t:.0f}s mode={st['mode']}"); break
        print('\n'.join(log))
        print('nähtud tüübid (tickide arv):', seen, '| boss faas:', st['bossPh'], '| purustatud esemeid', st['br'], 'tünne', st['ex'])
        errs = [m for m in msgs if ('error' in m.lower() and 'ERR_CONNECTION' not in m) or 'PAGEERROR' in m or 'warn' in m.lower()]
        print('konsool:', len(msgs), 'vead:', len(errs)); [print('  ', e[:300]) for e in errs[:8]]
        b.close()
finally:
    srv.terminate()
