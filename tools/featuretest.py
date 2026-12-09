"""Sihitud test: tants, tünnid, trampliinid, slo-mo, pealehüpe. python3 tools/featuretest.py <välj.png>"""
import sys, subprocess, time, json, os
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = sys.argv[1]
port = 8767
srv = subprocess.Popen([sys.executable, '-m', 'http.server', str(port), '--bind', '127.0.0.1'], cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(0.8)
STEP = """(o)=>{ const K=MOLL.keys, O=MOLL.once; for(const k in K)K[k]=false; for(const k of (o.keys||[])){ K[k]=true; O[k]=true; } const n=Math.round(o.secs*60); for(let i=0;i<n;i++){ MOLL.tick(1/60); for(const k of (o.keys||[]))O[k]=false; } for(const k in K)K[k]=false; return MOLL.state.time; }"""
P = "MOLL.state.players[0]"
try:
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        ctx = b.new_context(viewport={'width': 800, 'height': 450})
        ctx.add_init_script("try{localStorage.setItem('moll_settings',JSON.stringify({ssao:false,torchShadow:false,bloom:false,sound:false,voice:'off',heroStyle:'poly',diff:0.35,gameMode:'horde'}));}catch(e){}")
        pg = ctx.new_page(); msgs = []
        pg.on('console', lambda m: msgs.append(m.type + ': ' + m.text))
        pg.on('pageerror', lambda e: msgs.append('PAGEERROR ' + str(e)))
        pg.goto(f'http://127.0.0.1:{port}/' + os.environ.get('PLAYTEST_PAGE', 'dist/index.html') + '?lite')
        pg.wait_for_function("document.getElementById('start') && !document.getElementById('start').disabled", timeout=180000)
        pg.evaluate("MOLL.manual=true"); time.sleep(0.3); pg.evaluate("MOLL.tick(1/60)")
        pg.evaluate("document.querySelector('#pick1 .hero[data-k=\"kapi\"]').click()"); pg.click('#start')
        pg.wait_for_function("MOLL.state.mode==='play'", timeout=30000)
        def step(secs, keys=()): return pg.evaluate(STEP, {'secs': secs, 'keys': list(keys)})
        def shot(path): pg.evaluate("MOLL.render()"); pg.screenshot(path=path, timeout=180000)
        step(1.0)
        print('tünne:', pg.evaluate("MOLL.EXPLOSIVES.length"), 'trampliine:', pg.evaluate("MOLL.TRAMPS.length"), 'tramp pos:', pg.evaluate("MOLL.TRAMPS.map(t=>[t.x,t.z])"))
        # --- TANTS ---
        pg.evaluate(f"MOLL.keys.KeyV=false")
        step(0.05, ['KeyV']); d0 = pg.evaluate(f"{P}.dancing"); an = pg.evaluate(f"{P}.mesh.userData.cur?{P}.mesh.userData.cur.getClip().name:null")
        step(0.8); shot(out.replace('.png', '_dance.png'))
        print('TANTS: dancing=', d0, 'anim=', an, '-> pärast 0.85s dancing=', pg.evaluate(f"{P}.dancing"), 'anim=', pg.evaluate(f"{P}.mesh.userData.cur?{P}.mesh.userData.cur.getClip().name:null"))
        step(3.0); print('   tants läbi: dancing=', pg.evaluate(f"{P}.dancing"), 'anim=', pg.evaluate(f"{P}.mesh.userData.cur?{P}.mesh.userData.cur.getClip().name:null"))
        # --- TRAMPLIIN: teleporteeri mängija trampliinile ---
        t = pg.evaluate("MOLL.TRAMPS[0]?[MOLL.TRAMPS[0].x,MOLL.TRAMPS[0].z]:null")
        if t:
            pg.evaluate(f"{P}.pos.set({t[0]},0,{t[1]}); {P}.onGround=true; {P}.vy=0")
            ys = []
            for i in range(40): step(1/60); ys.append(round(pg.evaluate(f"{P}.pos.y"), 2))
            print('TRAMPLIIN: y max', max(ys), 'sq=', pg.evaluate("MOLL.TRAMPS[0].sq"), 'y-kõver', ys[::5])
            pg.evaluate(f"{P}.pos.set({t[0]},2,{t[1]})"); step(0.3); shot(out.replace('.png', '_tramp.png'))
            # tavaline hüpe võrdluseks
            step(1.5); pg.evaluate(f"{P}.pos.set(0,0,20); {P}.onGround=true; {P}.vy=0"); ys=[]; step(0.02, ['ShiftLeft'])
            for i in range(50): step(1/60); ys.append(round(pg.evaluate(f"{P}.pos.y"), 2))
            print('   tavahüpe y max', max(ys))
        # --- TÜNN: pane vastane tünni kõrvale ja lõhu tünn ---
        bpos = pg.evaluate("MOLL.EXPLOSIVES.filter(b=>b.alive).map(b=>[b.x,b.z])")
        if bpos:
            bx, bz = bpos[0]
            pg.evaluate(f"const e=MOLL.ents.find(e=>e.team==='e'&&e.alive); if(e){{ e.pos.set({bx}+1.5,0,{bz}); e.mesh.position.copy(e.pos); }}")
            hp0 = pg.evaluate("(MOLL.ents.find(e=>e.team==='e'&&e.alive)||{}).hp")
            pg.evaluate(f"{P}.pos.set({bx}-3.2,0,{bz}); {P}.yaw=Math.PI/2; {P}.facing=Math.PI/2; {P}.onGround=true; {P}.vy=0")
            # ründa tünni suunas (Space) – meleeArc peaks tünni lõhkuma
            step(0.05, ['Space']); step(0.4)
            alive = pg.evaluate("MOLL.EXPLOSIVES.filter(b=>b.alive).length")
            hp1 = pg.evaluate("(MOLL.ents.find(e=>e.team==='e')||{}).hp")
            print('TÜNN: enne', len(bpos), 'elus, pärast rünnakut', alive, '| vastase hp', hp0, '->', hp1, '| mängija vy', pg.evaluate(f"{P}.vy"), 'hitStop/slowmo', pg.evaluate("[MOLL.state.hitStop,MOLL.state.slowmo]"))
            shot(out.replace('.png', '_boom.png'))
            if alive == len(bpos):
                print('   (melee ei tabanud; proovin otse explodeBarrel)'); pg.evaluate("MOLL.explodeBarrel(MOLL.EXPLOSIVES.find(b=>b.alive))"); step(0.3); print('   pärast otse:', pg.evaluate("MOLL.EXPLOSIVES.filter(b=>b.alive).length"))
        # --- PEALEHÜPE + SLO-MO ---
        pg.evaluate("for(const [x,z] of [[0,20],[1.2,20],[30,30]]) MOLL.ents.push(MOLL.makeBot('roomaja',x,z))"); step(1.6)
        pg.evaluate(f"for(const e of MOLL.ents){{ if(e.team==='e'&&e.alive&&Math.abs(e.pos.z-20)<1){{ e.stun=5; }} }}")
        hp0 = pg.evaluate("MOLL.ents.filter(e=>e.team==='e'&&Math.abs(e.pos.z-20)<1).map(e=>e.hp)")
        pg.evaluate(f"{P}.pos.set(0.6,3.5,20); {P}.onGround=false; {P}.vy=-2")
        step(0.5)
        print('PEALEHÜPE: hp', hp0, '->', pg.evaluate("MOLL.ents.filter(e=>e.team==='e'&&Math.abs(e.pos.z-20)<1).map(e=>e.hp)"), 'vy', round(pg.evaluate(f"{P}.vy"),1), 'stompChain', pg.evaluate(f"{P}.stompChain"), 'slowmo', pg.evaluate("MOLL.state.slowmo"))
        # slo-mo: viimane vastane sureb
        pg.evaluate("for(const e of MOLL.ents){ if(e.team==='e'&&e.alive) e.hp=1; }")
        pg.evaluate(f"const e=MOLL.ents.find(e=>e.team==='e'&&e.alive); if(e){{ e.pos.set({P}.pos.x+1.5,0,{P}.pos.z); }}")
        n0 = pg.evaluate("MOLL.ents.filter(e=>e.team==='e'&&e.alive).length")
        pg.evaluate("for(const e of MOLL.ents){ if(e.team==='e'&&e.alive){ MOLL.state.players[0].yaw=Math.atan2(e.pos.x-MOLL.state.players[0].pos.x,e.pos.z-MOLL.state.players[0].pos.z); MOLL.state.players[0].facing=MOLL.state.players[0].yaw; break; } }")
        for i in range(6): step(0.3, ['Space']); step(0.2)
        print('SLO-MO: vastaseid', n0, '->', pg.evaluate("MOLL.ents.filter(e=>e.team==='e'&&e.alive).length"), 'slowmo=', pg.evaluate("MOLL.state.slowmo"))
        shot(out)
        errs = [m for m in msgs if ('error' in m.lower() and 'ERR_CONNECTION' not in m) or 'PAGEERROR' in m or 'warn' in m.lower()]
        print('konsool:', len(msgs), 'vead:', len(errs)); [print('  ', e[:300]) for e in errs[:8]]
        b.close()
finally:
    srv.terminate()
