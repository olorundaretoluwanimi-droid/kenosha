#!/usr/bin/env python3
"""Align every aerial to the 2024 USDA frame (Kenosha NW quarter) so then-and-now pairs line up exactly.

  register.py [years…]   → assets/aer_<view>_<year>.jpg (1920×1080 crops of each view, the same ground in every year)
                           + research/register.json + research/regcheck/<view>_<year>.jpg (red/cyan overlay with 2024, to check by eye)

How: every frame is brought to the same ground resolution (1.5 m per pixel), SIFT keypoints are matched (ratio test) and a RANSAC
homography fitted. Frames are taken newest to oldest; each is matched against the reference AND every frame already aligned, and the
best match (most inliers) wins — old film matches the 1980s frames far better than it matches 2024. Manual control points
(research/gcp.json: year → [[src x, src y, ref x, ref y], …] in full-resolution pixels) override the automatic fit for any frame.
"""
import json, os, sys
import numpy as np, cv2
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(D)
REF = 'raw/aerial/Kenosha_WI_NAIP_Kenosha_NW_20240926.jpg'; REF_RES = .6
ROI = (2600, 5000, 9330, 9900)   # the part of the reference the film uses (both plants, downtown)
VIEWS = {'main': (4810, 7700, 2600), 'mainw': (4900, 7600, 4200), 'lake': (8000, 7330, 2600), 'city': (6500, 7400, 5600)}
OUT = (1920, 1080); WORK = 2.0   # metres per pixel for matching
FRAMES = [  # (year, file, metres per pixel)
  (2022, 'raw/aerial/Kenosha_WI_NAIP_Kenosha_NW_20220623.jpg', .6), (2020, 'raw/aerial/Kenosha_WI_NAIP_Kenosha_NW_20200902.jpg', .6),
  (2018, 'raw/aerial/Kenosha_WI_NAIP_Kenosha_NW_20180914.jpg', .6), (2015, 'raw/aerial/Kenosha_WI_NAIP_Kenosha_NW_20150922.jpg', 1.0),
  (2013, 'raw/aerial/Kenosha_WI_NAIP_Kenosha_NW_20130619.jpg', 1.0), (2010, 'raw/aerial/Kenosha_WI_NAIP_Kenosha_NW_20100625.jpg', 1.0),
  (2008, 'raw/aerial/Kenosha_WI_NAIP_Kenosha_NW_20080705.jpg', 1.0), (2005, 'raw/aerial/Kenosha_WI_NAIP_Kenosha_NW_20050608.jpg', 1.0),
  (2000, 'raw/aerial/Kenosha_WI_Kenosha_NW_20000414.jpg', 1.0), (1999, 'raw/usgs/napp1999_N10NAPPW10468040.tif', 2.3),
  (1986, 'raw/usgs/NC1NHAP020395119.tif', 1.26), (1981, 'raw/aerial/Kenosha_WI_Kenosha_19811107.jpg', .75),
  (1963, 'raw/aerial/Kenosha_WI_XD_1DD_008_19630624.jpg', .25), (1963, 'raw/aerial/Kenosha_WI_XD_1DD_048_19630624.jpg', .25),
  (1956, 'raw/aerial/Kenosha_WI_XD_2R_18_19560821.jpg', .25), (1956, 'raw/aerial/Kenosha_WI_XD_2R_19_19560821.jpg', .25),
  (1956, 'raw/aerial/Kenosha_WI_XD_1R_36_19560814.jpg', .25),
  (1937, 'raw/aerial/Kenosha_WI_XD_25_2328_19370812.jpg', .85), (1937, 'raw/aerial/Kenosha_WI_XD_25_2303_19370812.jpg', .85),
]
sift = cv2.SIFT_create(nfeatures=20000, contrastThreshold=.02)

def grey(path):
    im = Image.open(path)
    if im.mode in ('RGB', 'RGBA'):
        a = np.asarray(im.convert('RGB'), dtype=np.float32)
        g = (.55 * a[..., 1] + .45 * a[..., 0]) if ('NHAP' in path or '19811107' in path) else (.3 * a[..., 0] + .59 * a[..., 1] + .11 * a[..., 2])
        return np.clip(g, 0, 255).astype(np.uint8)
    return np.asarray(im.convert('L'))

def prep(g, res):
    s = min(res / WORK, 6000 / max(g.shape)); gs = cv2.resize(g, (max(1, round(g.shape[1] * s)), max(1, round(g.shape[0] * s))), interpolation=cv2.INTER_AREA)
    gs = cv2.createCLAHE(2.5, (16, 16)).apply(gs); k, d = sift.detectAndCompute(gs, None)
    for kp in k: kp.pt = (kp.pt[0] / s, kp.pt[1] / s)   # keypoints back in full-resolution pixels
    return k, d

def match(fa, fb):
    ka, da = fa; kb, db = fb
    if da is None or db is None or len(ka) < 20 or len(kb) < 20: return None, 0
    m = cv2.FlannBasedMatcher(dict(algorithm=1, trees=5), dict(checks=64)).knnMatch(da, db, k=2)
    good = [a for a, b in (p for p in m if len(p) == 2) if a.distance < .8 * b.distance]
    if len(good) < 15: return None, len(good)
    A = np.float32([ka[g.queryIdx].pt for g in good]); B = np.float32([kb[g.trainIdx].pt for g in good])
    H, inl = cv2.findHomography(A, B, cv2.RANSAC, 12.0, maxIters=20000, confidence=.999)
    if H is None: return None, 0
    # sanity: the frame must not be flipped or wildly scaled
    det = np.linalg.det(H[:2, :2])
    if det <= 0: return None, 0
    return H, int(inl.sum())

def view_matrix(view):
    cx, cy, w = VIEWS[view]; h = w * OUT[1] / OUT[0]; k = OUT[0] / w
    return np.array([[k, 0, -(cx - w / 2) * k], [0, k, -(cy - h / 2) * k], [0, 0, 1]])

if __name__ == '__main__':
    only = set(int(a) for a in sys.argv[1:])
    os.makedirs('assets', exist_ok=True); os.makedirs('research/regcheck', exist_ok=True)
    gcp = json.load(open('research/gcp.json')) if os.path.exists('research/gcp.json') else {}
    rg = grey(REF); roi = np.zeros_like(rg); roi[ROI[1]:ROI[3], ROI[0]:ROI[2]] = rg[ROI[1]:ROI[3], ROI[0]:ROI[2]]
    rf = prep(roi, REF_RES)
    HC = json.load(open('research/H.json')) if os.path.exists('research/H.json') else {}
    FE = {REF: rf}; RES = {f: r for _, f, r in FRAMES}
    def feat(f):
        if f not in FE: FE[f] = prep(grey(f), RES[f])
        return FE[f]
    aligned = [(2024, REF, np.eye(3), None, 9999)]   # (year, file, H src→ref, (unused), inliers)
    rep = json.load(open('research/register.json')) if os.path.exists('research/register.json') else {}
    imgs = {REF: rg}
    for y, f, res in FRAMES:
        best = (None, 0, '')
        if f in HC and HC[f]['n'] >= 30:
            H = np.array(HC[f]['H']); n = HC[f]['n']; print(y, os.path.basename(f), 'cached', n, flush=True)
            aligned.append((y, f, H, None, n)); continue
        fs = feat(f)
        if f in gcp or str(y) + ' ' + os.path.basename(f) in gcp:
            P = np.float32(gcp.get(f) or gcp[str(y) + ' ' + os.path.basename(f)]); H, _ = cv2.findHomography(P[:, :2], P[:, 2:], 0); best = (H, 999, 'gcp')
        elif os.environ.get('RENDER_ONLY'): continue
        else:
            for (y2, f2, H2, _, n2) in aligned:
                if abs(y2 - y) > 25 and y2 != 2024 and len(aligned) > 3 and y < 1990 and y2 > 2005: continue   # old film: chain through the 1980s–2000s frames
                H, n = match(fs, feat(f2))
                if H is not None and n > best[1]: best = (H2 @ H, n, str(y2))
        H, n, via = best
        print(y, os.path.basename(f), 'inliers', n, 'via', via, flush=True)
        rep[f'{y} {os.path.basename(f)}'] = dict(inliers=n, via=via)
        if H is not None and n >= 30:
            aligned.append((y, f, H, None, n)); HC[f] = dict(H=H.tolist(), n=n, via=via); json.dump(HC, open('research/H.json', 'w'))
    # every view for every year: the frame of that year that fills the view best
    byyear = {}
    for (y, f, H, fs, n) in aligned: byyear.setdefault(y, []).append((f, H, n))
    for y, lst in sorted(byyear.items()):
        if only and y not in only: continue
        for v in VIEWS:
            best = None
            for (f, H, n) in lst:
                Hf = view_matrix(v) @ H
                if y >= 2005:
                    out = cv2.warpPerspective(np.asarray(Image.open(f).convert('RGB')), Hf, OUT, flags=cv2.INTER_AREA)
                else:
                    o = cv2.warpPerspective(grey(f), Hf, OUT, flags=cv2.INTER_AREA); out = np.dstack([o] * 3)
                fill = float((out.max(2) > 6).mean())
                if best is None or fill > best[0]: best = (fill, out, os.path.basename(f), n)
            if best and best[0] > .75:
                Image.fromarray(best[1]).save(f'assets/aer_{v}_{y}.jpg', quality=90)
                ref = cv2.warpPerspective(rg, view_matrix(v), OUT, flags=cv2.INTER_AREA)
                chk = np.dstack([cv2.cvtColor(best[1], cv2.COLOR_RGB2GRAY), ref, ref]); Image.fromarray(chk).resize((960, 540)).save(f'research/regcheck/{v}_{y}.jpg', quality=80)
                rep[f'view {v} {y}'] = dict(file=best[2], fill=round(best[0], 3), inliers=best[3])
                print('  view', v, y, best[2], 'fill', round(best[0], 3), flush=True)
    json.dump(rep, open('research/register.json', 'w'), indent=1)
