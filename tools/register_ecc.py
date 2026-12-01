#!/usr/bin/env python3
"""Refine the old film frames (1937–1963) against the aligned 1986 view by image correlation.

  register_ecc.py      → research/H.json entries for the old frames (then tools/register.py renders the views)

Each frame starts from its prior (recorded centre, scale, north up — research/prior_*.jpg show it is within a few hundred
pixels). Both pictures are turned into edge maps (streets and roof edges survive 30 years better than tones do), the shift is
found by phase correlation at 1/4 size, then OpenCV's ECC fits an affine warp coarse-to-fine. The result is accepted when the
ECC correlation is ≥ 0.25 and the warp stays close to the prior (scale within 10 %, rotation within 6°).
"""
import json, os, sys, math
import numpy as np, cv2
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from register_old import grey, prior, OLD, REF_C, M_LON, M_LAT, REF_RES
from register import VIEWS, OUT, view_matrix
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(D)
RW, RH = 9330, 12320
JOBS = [('raw/aerial/Kenosha_WI_XD_2R_19_19560821.jpg', 'mainw'), ('raw/aerial/Kenosha_WI_XD_1DD_008_19630624.jpg', 'mainw'),
        ('raw/aerial/Kenosha_WI_XD_25_2328_19370812.jpg', 'mainw'), ('raw/aerial/Kenosha_WI_XD_1DD_048_19630624.jpg', 'lake'),
        ('raw/aerial/Kenosha_WI_XD_1R_36_19560814.jpg', 'lake')]
HC = json.load(open('research/H.json'))
B86 = os.environ.get('BASEF', 'raw/usgs/NC1NHAP020395119.tif'); H86 = np.array(HC[B86]['H'])
ONLY = os.environ.get('ONLY')

def edges(g):
    g = cv2.createCLAHE(3.0, (8, 8)).apply(g); g = cv2.GaussianBlur(g, (0, 0), 2.0)
    gx, gy = cv2.Sobel(g, cv2.CV_32F, 1, 0), cv2.Sobel(g, cv2.CV_32F, 0, 1); m = cv2.magnitude(gx, gy)
    m = np.clip(m / (np.percentile(m, 99) + 1e-6), 0, 1); return cv2.GaussianBlur(m, (0, 0), 1.5).astype(np.float32)

g86 = grey(B86)
for f, v in JOBS:
    y, res, pr = OLD[f]
    if ONLY and str(y) != ONLY: continue
    g = grey(f)
    sp = (g.shape[1] / 2, g.shape[0] / 2); rp = (RW / 2 + (pr[1] - REF_C[0]) * M_LON / REF_RES, RH / 2 - (pr[2] - REF_C[1]) * M_LAT / REF_RES)
    H0 = prior(sp, rp, res / REF_RES, 0); VM = view_matrix(v)
    # a bigger working canvas around the view (2× each way) so the shift has room
    big = np.array([[.5, 0, 960 * .5], [0, .5, 540 * .5], [0, 0, 1]]) @ VM   # same centre, half scale = twice the ground
    A = cv2.warpPerspective(g, big @ H0, OUT, flags=cv2.INTER_AREA); Bv = cv2.warpPerspective(g86, big @ H86, OUT, flags=cv2.INTER_AREA)
    mask = ((A > 3) & (Bv > 3)).astype(np.uint8)
    eA, eB = edges(A) * mask, edges(Bv) * mask
    # 1) shift by phase correlation at 1/4 size
    q = .25; sA = cv2.resize(eA, None, fx=q, fy=q, interpolation=cv2.INTER_AREA); sB = cv2.resize(eB, None, fx=q, fy=q, interpolation=cv2.INTER_AREA)
    win = cv2.createHanningWindow(sA.shape[::-1], cv2.CV_32F)
    (dx, dy), resp = cv2.phaseCorrelate(sB * win, sA * win); dx, dy = dx / q, dy / q
    if resp < .03: dx = dy = 0   # no clear peak: trust the prior
    W = np.array([[1, 0, dx], [0, 1, dy]], np.float32)   # maps B coords → A coords
    # 2) ECC affine, coarse to fine
    cc = 0
    for s in (.25, .5, 1.0):
        tA = cv2.resize(eA, None, fx=s, fy=s, interpolation=cv2.INTER_AREA); tB = cv2.resize(eB, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
        Ws = W.copy(); Ws[:, 2] *= s
        try:
            cc, Ws = cv2.findTransformECC(tB, tA, Ws, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-6), None, 5)
            W = Ws.copy(); W[:, 2] /= s
        except cv2.error as e: print('  ecc failed at', s, str(e)[:60]); break
    Wf = np.vstack([W, [0, 0, 1]]); sc = math.sqrt(abs(np.linalg.det(Wf[:2, :2]))); rot = math.degrees(math.atan2(Wf[1, 0], Wf[0, 0]))
    ok = cc >= .25 and abs(sc - 1) < float(os.environ.get('SCTOL', .1)) and abs(rot) < 6
    print(y, os.path.basename(f), v, 'phase', round(dx), round(dy), round(resp, 3), '| ecc', round(cc, 3), 'scale', round(sc, 3), 'rot', round(rot, 2), 'OK' if ok else 'REJECT', flush=True)
    if ok:
        H = np.linalg.inv(big) @ np.linalg.inv(Wf) @ big @ H0   # old → reference
        HC[f] = dict(H=H.tolist(), n=int(cc * 1000), via=f'ecc vs 1986 ({v})'); json.dump(HC, open('research/H.json', 'w'))
