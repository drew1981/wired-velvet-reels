#!/usr/bin/env python3
"""Genera un reel con la web app Ambient ASCII in Chrome headless.

Uso: gen.py OUT.mp4 [--dur 60] [--scene N|random] [--variant N] [--no-chords] [--no-sign] [--key K --pad P --harm H] [--air 0.7] [--jam --tone T]
(--key/--pad/--harm/--air richiedono index.html patchato con patchsound.py; vedi sound.py)
--air è il volume dell'aria/rumore: 0.7 di serie, cioè -30% (chiesto da Andrea il 23/12/2026); 1 = originale.
"""
import argparse, asyncio, json, pathlib, time
from playwright.async_api import async_playwright

HERE = pathlib.Path(__import__('os').environ.get('APP_DIR', pathlib.Path(__file__).resolve().parents[2] / 'ascii'))
FONTS = pathlib.Path('/tmp/fontpkg/package/files')
CSS = """
@font-face{font-family:'IBM Plex Mono';font-weight:500;src:url(https://fonts.gstatic.com/plex500.woff2) format('woff2')}
@font-face{font-family:'IBM Plex Mono';font-weight:600;src:url(https://fonts.gstatic.com/plex600.woff2) format('woff2')}
@font-face{font-family:'IBM Plex Sans';font-weight:400 600;src:local('DejaVu Sans')}
"""

async def main(a):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', headless=True,
            args=['--autoplay-policy=no-user-gesture-required', '--enable-unsafe-swiftshader', '--use-gl=swiftshader'])
        ctx = await b.new_context(viewport={'width': 1300, 'height': 1000}, accept_downloads=True)
        page = await ctx.new_page()
        async def fonts(route):
            u = route.request.url
            if 'googleapis' in u:
                await route.fulfill(status=200, content_type='text/css', body=CSS)
            elif 'plex500' in u or 'plex600' in u:
                w = '500' if 'plex500' in u else '600'
                await route.fulfill(status=200, content_type='font/woff2',
                    body=(FONTS / f'ibm-plex-mono-latin-{w}-normal.woff2').read_bytes(), headers={'access-control-allow-origin': '*'})
            else:
                await route.abort()
        await page.route('**/fonts.googleapis.com/**', fonts)
        await page.route('**/fonts.gstatic.com/**', fonts)
        logs = []
        page.on('console', lambda m: logs.append(m.text))
        page.on('pageerror', lambda e: logs.append('PAGEERROR ' + str(e)))
        q = f'?air={a.air}'
        if not (a.key is None and a.pad is None and a.harm is None):
            q += f'&key={a.key or 0}&pad={a.pad or 0}&harm={a.harm or 0}'
        if a.jam:
            q += f'&jam=1&tone={a.tone}'
        await page.goto((HERE / 'index.html').as_uri() + q)
        await page.wait_for_timeout(2500)
        if a.scene == 'random':
            await page.click('#rand')
        else:
            await page.click(f'#picks .pick[data-i="{int(a.scene)}"]')
            if a.variant is not None:
                await page.click(f'#vars [data-v="{a.variant}"]')
            if a.alt:
                await page.click('#alt')
        if a.palette is not None:
            await page.click(f'#pals [data-p="{a.palette}"]')
        for box, on in (('#chordT', a.chords), ('#signT', a.sign)):
            if await page.is_checked(box) != on:
                await page.click(box)
        await page.click(f'#durs [data-d="{a.dur}"]')
        await page.wait_for_timeout(500)
        info = await page.evaluate("document.getElementById('now').textContent")
        scene = await page.evaluate("[...document.querySelectorAll('#picks .pick')].find(b=>b.getAttribute('aria-pressed')==='true').textContent")
        var = await page.evaluate("(document.querySelector('#vars [aria-pressed=true]')||{}).textContent||''")
        pal = await page.evaluate("(document.querySelector('#pals [aria-pressed=true]')||{}).textContent||''")
        t0 = time.time()
        await page.click('#recBtn')
        giro = ''
        while True:
            await page.wait_for_timeout(2000)
            t = await page.text_content('#recT')
            s = await page.text_content('#recS')
            if 'accordi' in (s or '') and 'BPM' in (s or ''):
                giro = s
            if t and ('pronto' in t or 'non riuscita' in t or 'non disponibile' in t):
                break
            if time.time() - t0 > 900:
                raise SystemExit('timeout')
        if 'pronto' not in t:
            raise SystemExit(f'{t}: {s}\n' + '\n'.join(logs[-20:]))
        async with page.expect_download() as dl:
            await page.click('#recB .btn.main')
        d = await dl.value
        await d.save_as(a.out)
        meta = {'file': a.out, 'scene': scene, 'variant': var, 'palette': pal, 'giro': giro, 'result': s,
                'seam': await page.evaluate('window.__lastSeam'), 'sound': await page.evaluate('window.__WVinfo||null'),
                'seconds': round(time.time() - t0)}
        print(json.dumps(meta, ensure_ascii=False))
        await b.close()

ap = argparse.ArgumentParser()
ap.add_argument('out'); ap.add_argument('--dur', type=int, default=60)
ap.add_argument('--scene', default='random'); ap.add_argument('--variant', type=int)
ap.add_argument('--palette', type=int); ap.add_argument('--alt', action='store_true')
ap.add_argument('--no-chords', dest='chords', action='store_false'); ap.add_argument('--no-sign', dest='sign', action='store_false')
ap.add_argument('--key', type=int); ap.add_argument('--pad', type=int); ap.add_argument('--harm', type=int)
ap.add_argument('--air', type=float, default=.7)
ap.add_argument('--jam', action='store_true'); ap.add_argument('--tone', type=int, default=0)
asyncio.run(main(ap.parse_args()))
