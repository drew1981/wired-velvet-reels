#!/usr/bin/env python3
"""Story version of a reel: same video with three short lines of text near the bottom.

Usage: storytext.py IN.mp4 OUT.mp4
"""
import pathlib
import subprocess
import sys

from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

LINES = [("play over this", 66, 255),
         ("chords on screen · space for your line", 30, 215),
         ("full reel + download on @wired.velvet", 30, 215)]
FONTS = pathlib.Path('/tmp/fontpkg/package/files')


def ttf(weight):
    out = pathlib.Path(f'/tmp/plexmono-{weight}.ttf')
    if not out.exists():
        f = TTFont(FONTS / f'ibm-plex-mono-latin-{weight}-normal.woff2')
        f.flavor = None
        f.save(out)
    return str(out)


def overlay(path):
    img = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    y = 1500
    for text, size, alpha in LINES:
        font = ImageFont.truetype(ttf('600' if size > 40 else '500'), size)
        w = d.textlength(text, font=font)
        x = (1080 - w) / 2
        for dx, dy in ((0, 3), (2, 2), (-2, 2)):
            d.text((x + dx, y + dy), text, font=font, fill=(0, 0, 0, 150))
        d.text((x, y), text, font=font, fill=(236, 230, 214, alpha))
        y += size + (26 if size > 40 else 14)
    img.save(path)


def main(src, dst):
    png = pathlib.Path(dst).with_suffix('.png')
    overlay(png)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-i', str(png), '-filter_complex', '[0:v][1:v]overlay=0:0',
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p',
                    '-c:a', 'copy', '-movflags', '+faststart', dst], check=True)
    png.unlink()


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
