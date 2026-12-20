#!/usr/bin/env python3
"""Make the wide-screen copy of an opening photograph.

The opening photographs are upright files about 934px wide. On a wide screen the page shows only a band of one,
stretched across the window, and the browser's own enlargement is soft. This cuts that band from the file,
enlarges it to 2000px with a sharper filter and a light unsharp mask, and saves it as images/wide/<name>.jpg.
The page then offers it to wide screens only:

  <picture><source media="(min-width:1100px)" srcset="/images/wide/<name>.jpg" width="2000" height="...">
  <img class="wide-ok" src="/images/<name>.jpg" ...></picture>

Usage, from the repo root (needs Pillow):
  python3 tools/wide-hero.py images/pici-cacio-e-pepe.jpg 0.55            # band centre, as a fraction down the file
  python3 tools/wide-hero.py images/negroni-tray-hands.jpg 0.50 1.36 1800 # taller band (aspect), narrower output

The centre is where the page aims the photograph today (its object-position, worked out for a 1440 by 900 window).
"""
import os, sys
from PIL import Image, ImageFilter

def make(path, centre, aspect=1.9, out_w=2000):
    im = Image.open(path).convert('RGB')
    W, H = im.size
    bh = min(H, round(W / aspect))
    top = round(centre * H - bh / 2)
    top = max(0, min(H - bh, top))
    band = im.crop((0, top, W, top + bh))
    out = band.resize((out_w, round(out_w * bh / W)), Image.LANCZOS)
    out = out.filter(ImageFilter.UnsharpMask(radius=2.2, percent=70, threshold=2))
    os.makedirs('images/wide', exist_ok=True)
    dst = 'images/wide/' + os.path.basename(path)
    out.save(dst, quality=78, optimize=True, progressive=True)
    return dst, out.size

if __name__ == '__main__':
    a = sys.argv
    dst, size = make(a[1], float(a[2]), float(a[3]) if len(a) > 3 else 1.9, int(a[4]) if len(a) > 4 else 2000)
    print(dst, size[0], size[1], os.path.getsize(dst) // 1024, 'KB')
