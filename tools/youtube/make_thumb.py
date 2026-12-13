#!/usr/bin/env python3
"""Miniatura YouTube 1280x720 nello stile W//V.
Uso: make_thumb.py frame.png "Titolo" "5 min · chords in CC" out.jpg
Font: Josefin Sans da npm (@fontsource/josefin-sans) in /tmp/fontpkg-josefin."""
import asyncio, pathlib, sys, shutil, subprocess, tempfile
from playwright.async_api import async_playwright
frame,title,sub,out=sys.argv[1:5]
here=pathlib.Path(__file__).parent
fd=pathlib.Path('/tmp/fontpkg-josefin/package/files')
if not fd.exists():
    pathlib.Path('/tmp/fontpkg-josefin').mkdir(exist_ok=True)
    subprocess.run('npm pack @fontsource/josefin-sans --silent >/dev/null && tar xzf *.tgz',shell=True,cwd='/tmp/fontpkg-josefin',check=True)
tmp=pathlib.Path(tempfile.mkdtemp())
shutil.copy(frame,tmp/'frame.png')
html=(here/'thumb.html').read_text().replace('FONTDIR',str(fd)).replace('>Night Ridge<',f'>{title}<').replace('>20 min · C major · chords in CC<',f'>{sub}<')
(tmp/'t.html').write_text(html)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"])
        pg=await b.new_page(viewport={"width":1280,"height":720})
        await pg.goto((tmp/'t.html').as_uri()); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(400)
        await pg.screenshot(path=str(tmp/'t.png')); await b.close()
asyncio.run(main())
from PIL import Image
Image.open(tmp/'t.png').convert('RGB').save(out,quality=90)
