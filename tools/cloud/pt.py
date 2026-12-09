import asyncio, sys, json, os, time
from playwright.async_api import async_playwright
PAGE=os.environ.get('PAGE','http://127.0.0.1:8765/index.html')
async def main(script):
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required'])
        VW=[int(x) for x in os.environ.get('VP','1280x720').split('x')]; pg=await b.new_page(viewport={'width':VW[0],'height':VW[1]},has_touch=bool(os.environ.get('TOUCH')),is_mobile=bool(os.environ.get('TOUCH')),device_scale_factor=float(os.environ.get('DPR','1')))
        logs=[]
        pg.on('console',lambda m: logs.append(f'[{m.type}] {m.text}'))
        pg.on('pageerror',lambda e: logs.append(f'[PAGEERROR] {e}'))
        await pg.add_init_script(os.environ.get('INIT',''))
        await pg.goto(PAGE)
        ns={'pg':pg,'logs':logs,'asyncio':asyncio,'json':json,'time':time}
        exec('async def _f():\n'+'\n'.join('    '+l for l in script.split('\n')),ns)
        try:
            await ns['_f']()
        finally:
            errs=[l for l in logs if ('error' in l.lower() or 'PAGEERROR' in l) and '404' not in l]
            print('--- console errors:',len(errs)); print('\n'.join(errs[:30]))
            if os.environ.get('ALLLOGS'): print('\n'.join(logs[-60:]))
        await b.close()
asyncio.run(main(open(sys.argv[1]).read()))
