#!/usr/bin/env python3
"""raw/ → assets/: every still as an sRGB JPEG, long side ≤ 2400 px (newspaper pages keep their size for the word boxes), pale scans auto-contrasted;
NYPL catalogue pages; aligned aerial views are written by tools/register.py. Then assets/sizes.json (name → [w, h]) for the page loader.
Run with the library Python (Pillow)."""
import os, glob, json
from PIL import Image, ImageOps
Image.MAX_IMAGE_PIXELS = None
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(D); os.makedirs('assets', exist_ok=True)
NYPL = {'jeffery_plant1909': 'raw/nypl/jeffery_plant_1163201.jpg', 'jeffery_plant1910': 'raw/nypl/nypl_1163210.jpg', 'rambler1909_cover': 'raw/nypl/rambler1909_1163191.jpg',
        'rambler1909_44': 'raw/nypl/rambler1909_1163192.jpg', 'rambler1909_title': 'raw/nypl/rambler1909_1163193.jpg', 'rambler1909_tour': 'raw/nypl/rambler1909_1163194.jpg',
        'rambler1910_cover': 'raw/nypl/nypl_1163202.jpg', 'rambler1910_55': 'raw/nypl/nypl_1163206.jpg', 'rambler1905_tucker': 'raw/nypl/nypl_58491665.jpg'}
PALE = {'jeffery_drawing', 'main_park1910', 'nash_share', 'rambler1901'}
def save(src, name, maxs=2400, auto=False):
    im = Image.open(src)
    if getattr(im, 'n_frames', 1) > 1: im.seek(0)
    im = im.convert('RGB')
    if auto: im = ImageOps.autocontrast(im, cutoff=.5)
    if max(im.size) > maxs: im.thumbnail((maxs, maxs), Image.LANCZOS)
    im.save(f'assets/{name}.jpg', quality=88); return im.size
for f in sorted(glob.glob('raw/*.*')):
    n, ext = os.path.splitext(os.path.basename(f))
    if ext.lower() not in ('.jpg', '.jpeg', '.png', '.gif', '.tif', '.tiff', '.webp'): continue
    if n.startswith('paper_'): save(f, n[6:], maxs=4000)   # p1902, p1910 … (sizes must match research/papers.json)
    else: save(f, n, auto=n in PALE)
for n, f in NYPL.items(): save(f, n, auto=False)
sizes = {}
for f in glob.glob('assets/*.jpg'):
    with Image.open(f) as im: sizes[os.path.basename(f)[:-4]] = list(im.size)
json.dump(sizes, open('assets/sizes.json', 'w'), indent=0)
print(len(sizes), 'assets')
