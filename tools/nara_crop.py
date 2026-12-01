# nara_crop.py: the War Department record cards (raw/nara_*.jpg, originals kept in raw/nara_cards/) → just the photograph.
# The card is pale paper; the photo is the large block whose rows/columns are mostly not paper-coloured.
import glob, os, shutil, numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
ROT = {'nara_gears': 90, 'nara_packing': 90}   # mounted sideways on the card
for f in sorted(glob.glob('raw/nara_*.jpg')):
    n = os.path.basename(f)[:-4]; keep = f'raw/nara_cards/{n}.jpg'
    if not os.path.exists(keep): shutil.copy(f, keep)
    im = Image.open(keep).convert('RGB'); a = np.asarray(im.convert('L'), dtype=np.float32)
    h, w = a.shape; paper = np.median(np.r_[a[:20].ravel(), a[-20:].ravel(), a[:, :20].ravel(), a[:, -20:].ravel()])
    off = np.abs(a - paper) > 28
    cols = off.mean(0); rows = off.mean(1)
    def span(p, n_):
        idx = np.where(p > .45)[0]
        if len(idx) == 0: return 0, n_
        # the longest run of photo rows/columns
        runs, s0 = [], idx[0]
        for i, j in zip(idx, idx[1:]):
            if j - i > 3: runs.append((s0, i)); s0 = j
        runs.append((s0, idx[-1])); a0, a1 = max(runs, key=lambda r: r[1] - r[0]); return a0, a1
    x0, x1 = span(cols, w); y0, y1 = span(rows, h)
    m = int(min(w, h) * .006); box = (x0 + m, y0 + m, x1 - m, y1 - m)
    c = im.crop(box)
    if n in ROT: c = c.rotate(ROT[n], expand=True)
    c.save(f, quality=93); print(n, im.size, '->', c.size, 'box', box)
