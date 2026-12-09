"""GLB eelvaade headless Chromiumis: python3 tools/preview.py models/opt/kapi.glb out.png [anims=Idle,Run] [frames=6] [prefix=Kapi_] [spin=1]
Käivitab ajutise http-serveri MOLL kaustas ja pildistab animatsioonikaadrid kontaktlehele."""
import sys, subprocess, time, json, os, urllib.parse
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
glb, out = sys.argv[1], sys.argv[2]
extra = dict(a.split('=', 1) for a in sys.argv[3:])
port = 8765
srv = subprocess.Popen([sys.executable, '-m', 'http.server', str(port), '--bind', '127.0.0.1'], cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(0.8)
try:
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        pg = b.new_page(viewport={'width': 1400, 'height': 1000})
        msgs = []
        pg.on('console', lambda m: msgs.append(m.text))
        pg.on('pageerror', lambda e: msgs.append('PAGEERROR ' + str(e)))
        url = f'http://127.0.0.1:{port}/tools/preview.html?' + urllib.parse.urlencode({'glb': '/' + glb, **extra})
        pg.goto(url)
        pg.wait_for_function('window.DONE===true', timeout=60000)
        rep = pg.evaluate('window.REPORT')
        print(json.dumps(rep, ensure_ascii=False))
        cv = pg.query_selector('canvas:not([style])') or pg.query_selector('canvas')
        pg.query_selector_all('canvas')[-1].screenshot(path=out)
        for m in msgs[:20]:
            print('  konsool:', m[:200])
        b.close()
finally:
    srv.terminate()
