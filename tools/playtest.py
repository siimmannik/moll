"""Mängu automaattest headless Chromiumis (deterministlik: MOLL.manual + MOLL.tick).
python3 tools/playtest.py <kangelane> <paper|poly> <väljund.png>
Teeb: menüü pilt → mäng → liigub, ründab, Z, X → pildid + olek + konsoolivead."""
import sys, subprocess, time, json, os
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
hero, style, out = sys.argv[1], sys.argv[2], sys.argv[3]
mode = sys.argv[4] if len(sys.argv) > 4 else 'horde'
port = 8766
srv = subprocess.Popen([sys.executable, '-m', 'http.server', str(port), '--bind', '127.0.0.1'], cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(0.8)

STEP = """(o)=>{ const K=MOLL.keys, O=MOLL.once; for(const k in K)K[k]=false; for(const k of (o.keys||[])){ K[k]=true; O[k]=true; } const n=Math.round(o.secs*60); for(let i=0;i<n;i++){ MOLL.tick(1/60); for(const k of (o.keys||[]))O[k]=false; } for(const k in K)K[k]=false; return MOLL.state.time; }"""
STATE = """()=>({mode:MOLL.state.mode,wave:MOLL.state.wave,time:+MOLL.state.time.toFixed(1),score:MOLL.state.score,players:MOLL.state.players.map(p=>({hero:p.hero.key,model:p.mesh.userData.M?(p.mesh.userData.M.paper?'paper':'poly'):'blocks',hp:Math.round(p.hp),cdZ:+(p.cdZ||0).toFixed(1),cdX:+(p.cdX||0).toFixed(1),shards:p.shards?p.shards.n:null,water:p.waterShield,alive:p.alive,pos:[+p.pos.x.toFixed(1),+p.pos.z.toFixed(1)],anim:p.mesh.userData.cur?p.mesh.userData.cur.getClip().name:null})),foes:MOLL.ents.filter(e=>e.team==='e'&&e.alive).map(e=>({t:e.type,hp:Math.round(e.hp),locked:+(e.locked||0).toFixed(1),d:+e.pos.distanceTo(MOLL.state.players[0].pos).toFixed(1)})),diag:document.getElementById('diag').textContent})"""
try:
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        ctx = b.new_context(viewport={'width': 800, 'height': 450})
        ctx.add_init_script("try{localStorage.setItem('moll_settings',JSON.stringify({ssao:false,torchShadow:false,bloom:false,sound:false,voice:'off',heroStyle:'%s',diff:0.35,gameMode:'%s'}));}catch(e){}" % (style, mode))
        pg = ctx.new_page()
        msgs = []
        pg.on('console', lambda m: msgs.append(m.type + ': ' + m.text))
        pg.on('pageerror', lambda e: msgs.append('PAGEERROR ' + str(e)))
        pg.goto(f'http://127.0.0.1:{port}/' + os.environ.get('PLAYTEST_PAGE', 'moll.html') + '?lite')
        pg.wait_for_function("document.getElementById('start') && !document.getElementById('start').disabled", timeout=180000)
        pg.evaluate("MOLL.manual=true")
        time.sleep(0.3)
        pg.evaluate("MOLL.tick(1/60); MOLL.render()")
        pg.screenshot(path=out.replace('.png', '_menu.png'), timeout=120000)
        print('diag:', pg.evaluate("document.getElementById('diag').textContent"))
        pg.evaluate("h=>{ document.querySelector('#pick1 .hero[data-k=\"'+h+'\"]').click(); }", hero)
        pg.click('#start')
        pg.wait_for_function("MOLL.state.mode==='play'", timeout=30000)
        def shot(path):
            pg.evaluate("MOLL.render()"); pg.screenshot(path=path, timeout=180000)
        def step(secs, keys=()):
            return pg.evaluate(STEP, {'secs': secs, 'keys': list(keys)})
        def state():
            return pg.evaluate(STATE)
        step(3.0)                       # laine algab
        AIM = "()=>{ const p=MOLL.state.players[0]; let best=null,bd=1e9; for(const e of MOLL.ents){ if(e.team!=='e'||!e.alive)continue; const d=e.pos.distanceTo(p.pos); if(d<bd){bd=d;best=e;} } if(best){ p.yaw=Math.atan2(best.pos.x-p.pos.x,best.pos.z-p.pos.z); p.facing=p.yaw; } return bd; }"
        for i in range(30):              # oota, kuni vastane on lähedal
            d = pg.evaluate(AIM)
            if d < 9: break
            step(0.5, ['KeyW'] if d < 30 else [])
        print('vastane kaugusel', round(d, 1))
        pg.evaluate(AIM); step(0.3, ['Space']); step(0.5); pg.evaluate(AIM); step(0.3, ['Space']); step(0.5)
        print('pärast rünnakut:', json.dumps(state(), ensure_ascii=False)[:500])
        pg.evaluate(AIM); step(0.05, ['KeyZ']); step(0.6)  # Z
        shot(out.replace('.png', '_z.png')); print('Z:', json.dumps(state(), ensure_ascii=False)[:500])
        pg.evaluate(AIM); step(0.05, ['KeyZ']); step(0.5)  # Z uuesti (kild: warp)
        pg.evaluate(AIM); step(0.05, ['KeyX']); step(0.5)  # X
        shot(out.replace('.png', '_x.png')); print('X:', json.dumps(state(), ensure_ascii=False)[:700])
        for i in range(12):              # võitle
            pg.evaluate(AIM); step(0.35, ['Space']); step(0.25, ['KeyW'])
        st = state()
        shot(out)
        print('LÕPP:', json.dumps(st, ensure_ascii=False))
        errs = [m for m in msgs if ('error' in m.lower() and 'ERR_CONNECTION' not in m) or 'PAGEERROR' in m or 'Klipp puudub' in m or 'Mudel ei' in m or 'warn' in m.lower()]
        print('konsool:', len(msgs), 'vead/hoiatused:', len(errs))
        for m in errs[:15]:
            print('  ', m[:220])
        b.close()
finally:
    srv.terminate()
