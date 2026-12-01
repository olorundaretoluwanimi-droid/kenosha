#!/usr/bin/env python3
"""Guided alignment for the frames the automatic pass could not place (1986 NHAP and the 1937–1963 USDA film).

  register_old.py            → updates research/H.json (then run tools/register.py again to render the views)

The repeating street grid fools free matching, so each frame gets a PRIOR: where one of its points falls on the 2024 reference
(the frame's recorded centre point from the archive index, or a hand-placed point), its scale (metres per pixel) and four
possible rotations. Only matches that land within RADIUS reference pixels of the prior's prediction are kept; RANSAC fits the
homography; the rotation with the most inliers wins. Matching runs on the part of each frame that covers the reference ROI.
"""
import json, os, sys, math
import numpy as np, cv2
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(D)
REF = 'raw/aerial/Kenosha_WI_NAIP_Kenosha_NW_20240926.jpg'; REF_RES = .6; ROI = (2600, 5000, 9330, 9900)
REF_C = (-87.8435, 42.5947)   # the 2024 NAIP NW quarter's recorded centre point = image centre
M_LON = 111320 * math.cos(math.radians(42.59)); M_LAT = 111132
WORK = 2.0; RADIUS = 420
PLANT_REF = (4660, 7860)      # the Main Plant's centre on the reference (measured on the aligned 1999 and 2010 views)
OLD = {   # file: (year, metres/pixel, prior)  — prior: ('lonlat', lon, lat) = the frame's centre, or ('pt', (sx, sy), (rx, ry))
  'raw/usgs/NC1NHAP020395119.tif': (1986, 1.26, ('pt', (3395, 5555), PLANT_REF)),
  'raw/aerial/Kenosha_WI_XD_1DD_008_19630624.jpg': (1963, .25, ('lonlat', -87.8561, 42.5816)),
  'raw/aerial/Kenosha_WI_XD_1DD_048_19630624.jpg': (1963, .25, ('lonlat', -87.8135, 42.5819)),
  'raw/aerial/Kenosha_WI_XD_2R_18_19560821.jpg': (1956, .25, ('lonlat', -87.8548, 42.5912)),
  'raw/aerial/Kenosha_WI_XD_2R_19_19560821.jpg': (1956, .25, ('lonlat', -87.8536, 42.576)),
  'raw/aerial/Kenosha_WI_XD_1R_36_19560814.jpg': (1956, .25, ('lonlat', -87.8176, 42.5852)),
  'raw/aerial/Kenosha_WI_XD_25_2328_19370812.jpg': (1937, .85, ('lonlat', -87.8327, 42.5832)),
  'raw/aerial/Kenosha_WI_XD_25_2303_19370812.jpg': (1937, .85, ('lonlat', -87.8069, 42.5851)),
}

def grey(path):
    im = Image.open(path)
    if im.mode in ('RGB', 'RGBA'):
        a = np.asarray(im.convert('RGB'), dtype=np.float32)
        g = (.55 * a[..., 1] + .45 * a[..., 0]) if 'NHAP' in path else (.3 * a[..., 0] + .59 * a[..., 1] + .11 * a[..., 2])
        return np.clip(g, 0, 255).astype(np.uint8)
    return np.asarray(im.convert('L'))

def sift_on(g, s, off=(0, 0)):
    gs = cv2.resize(g, (max(1, round(g.shape[1] * s)), max(1, round(g.shape[0] * s))), interpolation=cv2.INTER_AREA)
    gs = cv2.createCLAHE(2.5, (16, 16)).apply(gs)
    k, d = cv2.SIFT_create(nfeatures=25000, contrastThreshold=.012).detectAndCompute(gs, None)
    return np.float32([(p.pt[0] / s + off[0], p.pt[1] / s + off[1]) for p in k]), d

def prior(src_pt, ref_pt, k, th):
    c, s = math.cos(th), math.sin(th)
    A = np.array([[k * c, -k * s, 0], [k * s, k * c, 0], [0, 0, 1]])
    T1 = np.array([[1, 0, -src_pt[0]], [0, 1, -src_pt[1]], [0, 0, 1]]); T2 = np.array([[1, 0, ref_pt[0]], [0, 1, ref_pt[1]], [0, 0, 1]])
    return T2 @ A @ T1

def apply(H, P): P = np.c_[P, np.ones(len(P))] @ H.T; return P[:, :2] / P[:, 2:]

if __name__ == '__main__':
    rg = grey(REF); RH, RW = rg.shape
    base = os.environ.get('BASE')   # match against another aligned frame (warped onto the reference) instead of the 2024 frame
    if base:
        Hb = np.array(HC0[base]['H']) if (HC0 := json.load(open('research/H.json'))).get(base) else None
        T = np.array([[1, 0, -ROI[0]], [0, 1, -ROI[1]], [0, 0, 1]])
        roi_img = cv2.warpPerspective(grey(base), T @ Hb, (ROI[2] - ROI[0], ROI[3] - ROI[1]), flags=cv2.INTER_AREA); print('base', base)
    else: roi_img = rg[ROI[1]:ROI[3], ROI[0]:ROI[2]]
    rpts, rdes = sift_on(roi_img, REF_RES / WORK, (ROI[0], ROI[1]))
    print('reference features', len(rpts), flush=True)
    HC = json.load(open('research/H.json')) if os.path.exists('research/H.json') else {}
    flann = cv2.FlannBasedMatcher(dict(algorithm=1, trees=5), dict(checks=64))
    only = os.environ.get('ONLY')
    for f, (y, res, pr) in OLD.items():
        if only and str(y) not in only.split(','): continue
        g = grey(f); k = res / REF_RES
        if pr[0] == 'lonlat': sp = (g.shape[1] / 2, g.shape[0] / 2); rp = (RW / 2 + (pr[1] - REF_C[0]) * M_LON / REF_RES, RH / 2 - (pr[2] - REF_C[1]) * M_LAT / REF_RES)
        else: sp, rp = pr[1], pr[2]
        best = (0, None, None)
        for rot in (0, 90, 180, 270):
            H0 = prior(sp, rp, k, math.radians(rot)); Hi = np.linalg.inv(H0)
            # the part of the frame that covers the reference ROI
            C = apply(Hi, np.float32([[ROI[0], ROI[1]], [ROI[2], ROI[1]], [ROI[2], ROI[3]], [ROI[0], ROI[3]]]))
            x0, y0 = max(0, int(C[:, 0].min())), max(0, int(C[:, 1].min())); x1, y1 = min(g.shape[1], int(C[:, 0].max())), min(g.shape[0], int(C[:, 1].max()))
            if x1 - x0 < 200 or y1 - y0 < 200: print(y, os.path.basename(f), rot, 'no overlap'); continue
            spts, sdes = sift_on(g[y0:y1, x0:x1], res / WORK, (x0, y0))
            if sdes is None or len(spts) < 50: continue
            m = flann.knnMatch(sdes, rdes, k=2)
            good = [a for a, b in (p for p in m if len(p) == 2) if a.distance < .88 * b.distance]
            A_ = spts[[g_.queryIdx for g_ in good]]; B_ = rpts[[g_.trainIdx for g_ in good]]
            near = np.linalg.norm(apply(H0, A_) - B_, axis=1) < RADIUS
            if near.sum() < 12: print(y, os.path.basename(f), rot, 'near', int(near.sum())); continue
            H, inl = cv2.findHomography(A_[near], B_[near], cv2.RANSAC, 10.0, maxIters=20000, confidence=.999)
            n = int(inl.sum()) if inl is not None else 0
            print(y, os.path.basename(f), 'rot', rot, 'near', int(near.sum()), 'inliers', n, flush=True)
            if H is not None and n > best[0] and np.linalg.det(H[:2, :2]) > 0: best = (n, H, rot)
        n, H, rot = best
        if H is not None and n >= 25:
            HC[f] = dict(H=H.tolist(), n=n, via=f'guided rot {rot}'); json.dump(HC, open('research/H.json', 'w')); print('  ALIGNED', y, os.path.basename(f), n, flush=True)
        else: print('  not aligned', y, os.path.basename(f), n, flush=True)
