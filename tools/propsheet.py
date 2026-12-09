"""Esemete kontaktleht: python3 tools/propsheet.py välj.png p_palm,p_rock,... [az=0.7]"""
import sys, subprocess, time, json, os, urllib.parse
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out, lst = sys.argv[1], sys.argv[2]; extra = dict(a.split('=', 1) for a in sys.argv[3:]); port = 8773
srv = subprocess.Popen([sys.executable, '-m', 'http.server', str(port), '--bind', '127.0.0.1'], cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(0.8)
try:
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        pg = b.new_page(viewport={'width': 1400, 'height': 1400}); msgs = []
        pg.on('console', lambda m: msgs.append(m.text)); pg.on('pageerror', lambda e: msgs.append('PAGEERROR ' + str(e)))
        pg.goto(f'http://127.0.0.1:{port}/tools/propsheet.html?' + urllib.parse.urlencode({'list': lst, **extra}))
        try: pg.wait_for_function('window.DONE===true', timeout=90000)
        except Exception: print('TIMEOUT'); [print('  ', m[:300]) for m in msgs[:10]]; raise
        print(json.dumps(pg.evaluate('window.REPORT'), ensure_ascii=False))
        pg.query_selector_all('canvas')[-1].screenshot(path=out)
        for m in msgs[:5]: print('  ', m[:200])
        b.close()
finally: srv.terminate()
