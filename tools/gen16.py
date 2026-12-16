#!/usr/bin/env python3
"""Genera un video 16:9 con la web app Ambient ASCII (index16.html) in Chrome headless.
Uso: gen16.py OUT.mp4 --dur 600 --scene 7 --variant 1 --palette 2 [--no-chords] [--no-sign]
Scrive anche OUT.json con il giro di accordi e i tempi (per i sottotitoli)."""
import argparse, asyncio, json, pathlib, time, os
from playwright.async_api import async_playwright
HERE = pathlib.Path(os.environ.get('APP_DIR', pathlib.Path(__file__).resolve().parents[2] / 'ascii'))
FONTS = pathlib.Path('/tmp/fontpkg/package/files')
CSS = """@font-face{font-family:'IBM Plex Mono';font-weight:500;src:url(https://fonts.gstatic.com/plex500.woff2) format('woff2')}
@font-face{font-family:'IBM Plex Mono';font-weight:600;src:url(https://fonts.gstatic.com/plex600.woff2) format('woff2')}"""
async def fonts(route):
    u = route.request.url
    if 'googleapis' in u: await route.fulfill(status=200, content_type='text/css', body=CSS)
    elif 'plex500' in u or 'plex600' in u:
        w = '500' if 'plex500' in u else '600'
        await route.fulfill(status=200, content_type='font/woff2', body=(FONTS/f'ibm-plex-mono-latin-{w}-normal.woff2').read_bytes(), headers={'access-control-allow-origin':'*'})
    else: await route.abort()
async def main(a):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', headless=True,
            args=['--autoplay-policy=no-user-gesture-required','--enable-unsafe-swiftshader','--use-gl=swiftshader','--js-flags=--max-old-space-size=6000'])
        ctx = await b.new_context(viewport={'width':1600,'height':1000}, accept_downloads=True)
        page = await ctx.new_page()
        await page.route('**/fonts.googleapis.com/**', fonts); await page.route('**/fonts.gstatic.com/**', fonts)
        logs=[]; page.on('console', lambda m: logs.append(m.text)); page.on('pageerror', lambda e: logs.append('PAGEERROR '+str(e)))
        q='' if a.key is None and a.pad is None and a.harm is None else f'?key={a.key or 0}&pad={a.pad or 0}&harm={a.harm or 0}'
        await page.goto((HERE/'index16.html').as_uri()+q); await page.wait_for_timeout(3000)
        await page.click(f'#picks .pick[data-i="{a.scene}"]')
        if a.variant is not None: await page.click(f'#vars [data-v="{a.variant}"]')
        if a.palette is not None: await page.click(f'#pals [data-p="{a.palette}"]')
        for box,on in (('#chordT',a.chords),('#signT',a.sign)):
            if await page.is_checked(box)!=on: await page.click(box)
        await page.click(f'#durs [data-d="{a.dur}"]'); await page.wait_for_timeout(500)
        t0=time.time(); await page.click('#recBtn'); last=''
        while True:
            await page.wait_for_timeout(5000)
            t=await page.text_content('#recT'); s=await page.text_content('#recS')
            msg=f'{t} | {s}'
            if msg!=last: print(round(time.time()-t0), msg, flush=True); last=msg
            if t and ('pronto' in t or 'non riuscita' in t or 'non disponibile' in t): break
            if time.time()-t0>a.timeout: raise SystemExit('timeout')
        if 'pronto' not in t: raise SystemExit(f'{t}: {s}\n'+'\n'.join(logs[-20:]))
        loop=await page.evaluate('window.__lastLoop'); loop['seam']=await page.evaluate('window.__lastSeam'); loop['sound']=await page.evaluate('window.__WVinfo||null')
        async with page.expect_download() as dl: await page.click('#recB .btn.main')
        d=await dl.value; await d.save_as(a.out)
        loop['seconds']=round(time.time()-t0); json.dump(loop, open(a.out.rsplit('.',1)[0]+'.json','w'), ensure_ascii=False)
        print(json.dumps({k:loop[k] for k in ('D','bpm','seam','seconds','sound')}), flush=True)
        await b.close()
ap=argparse.ArgumentParser(); ap.add_argument('out'); ap.add_argument('--dur',type=int,default=600)
ap.add_argument('--scene',type=int,default=7); ap.add_argument('--variant',type=int); ap.add_argument('--palette',type=int)
ap.add_argument('--no-chords',dest='chords',action='store_false'); ap.add_argument('--no-sign',dest='sign',action='store_false')
ap.add_argument('--timeout',type=int,default=7000)
ap.add_argument('--key',type=int); ap.add_argument('--pad',type=int); ap.add_argument('--harm',type=int)
asyncio.run(main(ap.parse_args()))
