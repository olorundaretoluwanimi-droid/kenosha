#!/usr/bin/env python3
"""Score, foley and narration for "What Happened to Kenosha After AMC? The Car Town That Came Back" → out/mix.wav (48 kHz stereo).
Timing from ../film.json and cues.json.

THE SCORE (the plan: "piano and a little brass, starting in a minor key and turning major at Stop 8"): 64 BPM, warmer than Youngstown.
One idea, "the drive" — a rising four-note figure that keeps going (D–E–F–A | G–F–E), like a road unrolling — over Dm – B♭ – F – C.
  cold open     — opens on the first picture (no black, no engine); solo piano, the drive in D minor; stops dead at the title cut
  stop 1        — piano and low cellos, D minor (the last day)
  stops 2–4     — the warm years: piano in eighths, horn and trombone state the drive in F major, a little brighter each stop
  stop 5        — the lakefront: still F major, then it thins as Renault leaves
  stop 6        — the darkest: low brass and a slow piano, D minor; under the quote cards only a held cello note
  stop 7        — minor again, lighter, a little hope for the 2007 money, then a single low note when the plant comes down
  stop 8        — the turn: on the 1963 → 2024 wipe the music lifts into D MAJOR; horn states the drive
  stop 9        — D major, honest: it thins under "what didn't come back", returns under the count, and the horn carries it home
  end           — piano alone under the homecoming cars and the credits
Route cards: a soft air swell, left to right (no engine or car recordings). Melodies land on bar lines and bring their own chords. The Mill Town whistle is in the title clip.
Series foley: soft shutter on picture cut-ins, paper for cards and newspaper pages, low thump on stamps, quiet room tone. Music ducks ≈ 8 dB under the voice."""
import json, os, sys
import numpy as np, soundfile as sf, soxr
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = os.environ.get('LIB') or os.path.expanduser('~/lemo-opuscar'); sys.path.insert(0, LIB)
from core.audio import sampler as S
from core.audio.sfx import SR, add, bp, hp, lp, noise, env_exp, t_, thump, norm, limit, brown
F = json.load(open(os.path.join(D, 'film.json'), encoding='utf-8')); DUR = F['dur']; SC = F['scenes']; VO = {v['id']: v for v in F['voice']}
CU = json.load(open(os.path.join(D, 'audio/cues.json')))
N = int(DUR * SR); S.seed(7); np.random.seed(7)
BPM = 64; BEAT = 60 / BPM; BAR = 4 * BEAT
ev = []
REC = [False]; OV = {}   # pass 0 only places the melodies (and the chords under them); pass 1 records the notes
def E(t, inst, p, d, v=.6, pan=0, g=.3, **k):
    if REC[0]: ev.append(dict(t=t, inst=inst, pitch=p, dur=d, vel=v, pan=pan, gain=g, **k))
def C(t, ch):
    k = int(round(t * 10))
    return OV.get(k, OV.get(k - 1, OV.get(k + 1, ch)))   # a melody's own chords win over the span's cycle
def oc(n, k): return n[:-1] + str(int(n[-1]) + k)
CH = {'Dm': ('D2', ['A3', 'D4', 'F4']), 'Bb': ('A#1', ['A#3', 'D4', 'F4']), 'F': ('F2', ['A3', 'C4', 'F4']), 'C': ('C2', ['G3', 'C4', 'E4']),
      'Gm': ('G1', ['A#3', 'D4', 'G4']), 'A': ('A1', ['A3', 'C#4', 'E4']), 'D': ('D2', ['A3', 'D4', 'F#4']), 'G': ('G1', ['B3', 'D4', 'G4']),
      'Bm': ('B1', ['B3', 'D4', 'F#4']), 'Em': ('E2', ['B3', 'E4', 'G4']), 'Am': ('A1', ['A3', 'C4', 'E4'])}
DRIVE_M = [(0, 'D4', 1), (1, 'E4', 1), (2, 'F4', 1), (3, 'A4', 3), (6, 'G4', 1), (7, 'F4', 1), (8, 'E4', 4)]
MAJ = {'D4': 'D4', 'E4': 'E4', 'F4': 'F#4', 'A4': 'A4', 'G4': 'G4'}
FMAJ = {'D4': 'F4', 'E4': 'G4', 'F4': 'A4', 'A4': 'C5', 'G4': 'A#4'}
GRID = [0.0]
CHORDS = {None: ['Dm', 'Gm', 'A'], 'F': ['F', 'Bb', 'C'], 'D': ['D', 'G', 'A']}
def drive(t0, inst, v=.45, g=.2, pan=0, shift=None, tr=0, tempo=1.0, grid=True):
    if grid:   # land on the next bar line of the span's accompaniment, so the tune and the chords move together
        g0 = GRID[0]; k = max(0, int(np.ceil((t0 - g0 - .05) / BAR))); t0 = g0 + k * BAR
        key = None if not shift else ('F' if shift is FMAJ else 'D')
        for j, ch in enumerate(CHORDS[key]): OV[int(round((t0 + j * BAR) * 10))] = ch
    for b, p, n in DRIVE_M:
        pp = (shift or {}).get(p, p); pp = oc(pp, tr) if tr else pp
        E(t0 + b * BEAT / tempo, inst, pp, n * BEAT / tempo * .95, v, pan, g)
def low(bb): return oc(bb, 1) if bb[-1] == '1' else bb
def bars_in(a, b, length=BAR):
    t, i = a, 0
    while t < b - .5: yield t, i; t += length; i += 1
def line(i): return VO[i]['t'], VO[i]['t'] + VO[i]['d']
title = next(s for s in SC if s['type'] == 'title'); allroutes = [s for s in SC if s['type'] == 'route']
routes = [s for s in allroutes if s['t0'] > title['t0']]; endcard = next(s for s in SC if s['type'] == 'end')
stop_t = {s['stop']: s['t0'] for s in routes}
spans = [('hook', 0.0, title['t0'])] + [(f"s{s['stop']}", s['t0'], (routes[i + 1]['t0'] if i + 1 < len(routes) else endcard['t0'])) for i, s in enumerate(routes)] + [('end', endcard['t0'], DUR)]
def arp(t, ch, n=8, v=.27, g=.11, step=.5):
    bb, cc = CH[ch]; seq = [low(bb)[:-1] + '3'] + cc + [oc(cc[0], 1)]
    for k in range(n): E(t + k * BEAT * step, 'piano', seq[k % len(seq)], .9, v + .03 * (k % 2 == 0), .12, g)

for PASS in (0, 1):
  REC[0] = bool(PASS); ev.clear(); turn = None
  for name, a, b in spans:
    m0 = a + 1.3   # music enters with the stop's first line on the route card
    GRID[0] = m0
    if name == 'hook':
        m0 = VO['h01']['t'] + .2; GRID[0] = m0
        E(m0, 'cellos', 'D2', title['t0'] - m0 - .3, .3, -.2, .1, attack=3.0)
        for t, i in bars_in(m0, title['t0'] - 1.5, BAR):
            ch = C(t, ['Dm', 'Bb', 'F', 'C'][i % 4]); bb, cc = CH[ch]
            E(t, 'piano', low(bb), BAR * 1.1, .34, -.15, .18)
            for k, p in enumerate(cc): E(t + BEAT * (1 + k), 'piano', p, BAR, .26, .1 * k, .11)
        drive(line('h04')[0] + .4, 'piano', v=.4, g=.17, pan=.15)
        E(line('h06')[0], 'horn', 'A3', 5.5, .36, -.1, .13, attack=1.5); E(line('h06')[0], 'trombone', 'D3', 5.5, .33, .1, .12, attack=1.5)
    elif name == 's1':
        for t, i in bars_in(m0, b - .5):
            ch = C(t, ['Dm', 'Bb', 'Gm', 'A'][i % 4]); bb, cc = CH[ch]
            E(t, 'cellos', low(bb), BAR + .3, .38, -.2, .15, attack=.8)
            for k in range(4): E(t + k * BEAT, 'piano', cc[k % 3] if k else low(bb)[:-1] + '3', 1.6, .26, .1, .1)
        drive(line('a07')[0], 'piano', v=.38, g=.15, pan=.2)
    elif name in ('s2', 's3', 's4'):
        lift = {'s2': 0, 's3': 1, 's4': 2}[name]
        for t, i in bars_in(m0, b - .5):
            ch = C(t, ['F', 'C', 'Dm', 'Bb'][i % 4]); arp(t, ch, v=.26 + .02 * lift)
            bb, cc = CH[ch]; E(t, 'cellos', low(bb), BAR + .3, .34, -.2, .11, attack=.6)
            if lift >= 1: E(t, 'violas', cc[0], BAR + .3, .3, .15, .07, attack=.8)
        drive(m0 + BAR * 2, 'horn', v=.44, g=.18, shift=FMAJ, tr=-1)
        if lift == 2: drive(m0 + BAR * 8, 'trombone', v=.42, g=.16, shift=FMAJ, tr=-1)
    elif name == 's5':
        thin = line('e06')[0]
        for t, i in bars_in(m0, b - .5):
            ch = C(t, ['F', 'C', 'Dm', 'Bb'][i % 4] if t < thin else ['Dm', 'Bb', 'Gm', 'A'][i % 4])
            if t < thin: arp(t, ch, v=.27)
            else: bb, cc = CH[ch]; E(t, 'piano', low(bb)[:-1] + '3', 2.5, .26, 0, .1); E(t + 2 * BEAT, 'piano', cc[1], 2, .22, .2, .08)
            bb, cc = CH[ch]; E(t, 'cellos', low(bb), BAR + .3, .32, -.2, .1, attack=.8)
        drive(m0 + BAR * 2, 'horn', v=.42, g=.16, shift=FMAJ, tr=-1)
    elif name == 's6':
        cards = [s for s in SC if s['type'] == 'paper' and s['t0'] >= a and s['t0'] < b and s.get('card')]
        quiet = [(c['t0'] - .3, c['t1'] + .2) for c in cards]
        for t, i in bars_in(m0, b - .5):
            if any(q0 - .5 < t + BAR and t < q1 for q0, q1 in quiet): continue
            ch = C(t, ['Dm', 'Gm', 'Bb', 'A'][i % 4]); bb, cc = CH[ch]
            E(t, 'tuba', low(bb), BAR + .3, .38, 0, .13, attack=.6); E(t, 'trombone', cc[0][:-1] + '3', BAR + .3, .36, -.2, .12, attack=.7)
            for k in (0, 2): E(t + k * BEAT, 'piano', cc[1], 1.8, .24, .2, .09)
        for q0, q1 in quiet: E(q0, 'cellos', 'D2', q1 - q0 + .5, .3, 0, .11, attack=1.0)
    elif name == 's7':
        down = line('g08')[0]
        for t, i in bars_in(m0, b - .5):
            if down - .5 < t + BAR and t < line('g08')[1] + .5: continue
            ch = C(t, ['Dm', 'Bb', 'F', 'A'][i % 4] if t < line('g05')[0] else ['Dm', 'Gm', 'Bb', 'A'][i % 4]); bb, cc = CH[ch]
            E(t, 'cellos', low(bb), BAR + .3, .34, -.2, .12, attack=.8)
            for k in range(4): E(t + k * BEAT, 'piano', cc[k % 3] if k else low(bb)[:-1] + '3', 1.6, .24, .1, .09)
        E(down, 'piano', 'D2', line('g08')[1] - down + 1, .4, 0, .2); E(down, 'contrabass', 'D2', line('g08')[1] - down + 1, .3, 0, .1, attack=1.0)
    elif name == 's8':
        wipe = next(s for s in SC if s.get('line') == 'k03'); turn = wipe['t0'] + 0.3   # the lift lands as the wipe begins
        GRID[0] = turn
        for t, i in bars_in(m0, turn - .3, BAR):
            ch = C(t, ['Dm', 'Bb'][i % 2]); bb, cc = CH[ch]; E(t, 'cellos', low(bb), BAR + .3, .32, -.2, .1, attack=.8); E(t, 'piano', cc[1], 2, .22, .2, .08)
        for t, i in bars_in(turn, b - .5):
            ch = C(t, ['D', 'A', 'Bm', 'G'][i % 4]); arp(t, ch, v=.29, g=.12); bb, cc = CH[ch]
            E(t, 'cellos', low(bb), BAR + .3, .38, -.2, .13, attack=.6); E(t, 'violas', cc[0], BAR + .3, .32, .15, .08, attack=.8)
            E(t, 'violins', cc[2], BAR + .3, .28, .3, .06, attack=1.0)
        drive(turn + .1, 'horn', v=.5, g=.21, shift=MAJ, tr=-1); drive(turn + BAR * 4, 'horn', v=.46, g=.19, shift=MAJ, tr=-1)
    elif name == 's9':
        hard = (line('i02')[0] - .3, line('i06')[1] + .5); count = line('i08')[0]
        for t, i in bars_in(m0, b - .5):
            if hard[0] <= t < hard[1]:
                ch = C(t, ['Bm', 'G', 'D', 'A'][i % 4]); bb, cc = CH[ch]; E(t, 'piano', low(bb)[:-1] + '3', 2.5, .24, 0, .09); E(t + 2 * BEAT, 'piano', cc[1], 2, .2, .2, .07)
            else:
                ch = C(t, ['D', 'A', 'Bm', 'G'][i % 4]); arp(t, ch, v=.28, g=.11); bb, cc = CH[ch]
                E(t, 'cellos', low(bb), BAR + .3, .36, -.2, .12, attack=.6); E(t, 'violas', cc[0], BAR + .3, .3, .15, .07, attack=.8)
        drive(count + .2, 'horn', v=.48, g=.2, shift=MAJ, tr=-1); drive(line('i13')[0], 'trombone', v=.44, g=.17, shift=MAJ, tr=-1)
        drive(line('i13')[0] + BAR * 2, 'horn', v=.46, g=.18, shift=MAJ, tr=-1)
    elif name == 'end':
        te = endcard['t0'] + 3.0
        drive(te, 'piano', v=.4, g=.18, shift=MAJ, grid=False)
        for p in ('D2', 'A3', 'D4', 'F#4'): E(te + 12 * BEAT, 'piano', p, 7, .32, .1, .14)

spans_t = [(a, b) for _, a, b in spans]
def inside(t):
    for a, b in spans_t:
        if a <= t < b: return b
    return DUR
ev = [e for e in ev if e['t'] < DUR - 1]
for e in ev: bnd = inside(e['t']); e['dur'] = None if e['dur'] is None else max(.1, min(e['dur'], bnd - e['t'] - .15))
mus = S.render(ev, dur=DUR, master=False)[:N]
if len(mus) < N: mus = np.pad(mus, ((0, N - len(mus)), (0, 0)))
mus = S.room(mus, size=.7, mix=.26)
# even the score out: no stretch (a horn entry, a thick chord) jumps out — 2 s loudness, pulled toward the film's median within ±4 dB
from scipy.ndimage import uniform_filter1d
_e = np.sqrt(uniform_filter1d((mus ** 2).mean(1), int(2.0 * SR)) + 1e-12); _on = _e > np.percentile(_e, 20) * 1.5
_tg = np.median(_e[_on]); _g = np.where(_on, np.clip(_tg / _e, 10 ** (-4 / 20), 10 ** (3 / 20)), 1.0)
mus *= uniform_filter1d(_g, int(1.5 * SR))[:, None]
# the cold open's music stops dead at the title cut (the clip carries the whistle); nothing under the title
i0 = int((title['t0'] - .02) * SR); mus[i0:int((title['t0'] + 8.0) * SR)] = 0
# each stop: the music breathes out before the route card and comes back under the stop's first line
for s in routes:
    f0, f1, z1, u1 = s['t0'] - 1.6, s['t0'] - .1, s['t0'] + 1.0, s['t0'] + 2.6
    i0, i1, i2, i3 = (int(v * SR) for v in (f0, f1, z1, u1))
    mus[i0:i1] *= (0.5 + 0.5 * np.cos(np.linspace(0, np.pi, i1 - i0)))[:, None]; mus[i1:i2] = 0
    mus[i2:i3] *= (0.5 - 0.5 * np.cos(np.linspace(0, np.pi, i3 - i2)))[:, None]

fx = np.zeros((N, 2), np.float32)
def load_snd(name, a=None, b=None):
    y, sr = sf.read(os.path.join(D, 'raw/snd', name), always_2d=True); y = y.mean(1)
    if sr != SR: y = soxr.resample(y, sr, SR)
    if a is not None: y = y[int(a * SR):int(b * SR)]
    return y.astype(np.float32)
SND = json.load(open(os.path.join(D, 'audio/snd_cuts.json')))   # chosen segments: idle, start, pass (seconds), from tools/snd_pick.py
def seg_(k): c = SND[k]; return load_snd(c['file'], c['a'], c['b'])
def fade(y, fi=.05, fo=.05):
    y = y.copy(); n1, n2 = int(fi * SR), int(fo * SR)
    if n1: y[:n1] *= np.linspace(0, 1, n1)
    if n2: y[-n2:] *= np.linspace(1, 0, n2)
    return y
def lvl(y, rms): return y / (np.sqrt(np.mean(y ** 2)) + 1e-9) * rms
# no engine or car recordings (the user's call): only a soft air swell, left → right, as each route card arrives
def swell(d=2.4):
    n = int(d * SR); tt = np.linspace(0, 1, n); e = np.sin(np.pi * tt) ** 2.2
    y = bp(noise(d), 350, 1800)[:n] * e; return lvl(y, .006)
for c in CU['cues']:
    if c['k'] != 'drive': continue
    yp = swell(); n = len(yp); pan = np.linspace(-.6, .6, n)
    i0 = max(0, int((c['t'] - 1.4) * SR)); i1 = min(N, i0 + n)
    fx[i0:i1, 0] += (yp * np.cos((pan + 1) * np.pi / 4))[:i1 - i0]; fx[i0:i1, 1] += (yp * np.sin((pan + 1) * np.pi / 4))[:i1 - i0]
# the title clip's whistle
W_, wsr = sf.read(os.path.join(D, '../title-sequence/audio/whistle.wav')); W_ = soxr.resample(W_, wsr, SR) if wsr != SR else W_
W_ = W_.astype(np.float32) if W_.ndim == 2 else np.repeat(W_[:, None], 2, 1).astype(np.float32)
add(fx, W_[:, 0], title['t0'], .42, -.1); add(fx, W_[:, 1], title['t0'], .42, .1)   # a little lower than Youngstown: "This is Mill Town." rides over it
# series foley
def shutter(v=1.0):
    d = .09; a_ = hp(noise(d), 2000) * env_exp(d, .006); b_ = np.pad(hp(noise(.05), 1500) * env_exp(.05, .005), (int(.045 * SR), 0))[:len(a_)]; return norm(a_ + b_ * .8) * v
def paper(v=1.0):
    d = .25; return bp(noise(d), 1200, 6000) * env_exp(d, .05) * (1 - np.exp(-t_(d) / .01)) * v
for c in CU['cues']:
    if c['k'] == 'shutter': add(fx, shutter(.6), c['t'], .12, -.2)
    elif c['k'] == 'paper': add(fx, paper(.8), c['t'] + .15, .2, .2)
    elif c['k'] == 'stamp': add(fx, thump(.25, 140), c['t'], .06, .2)
# room tone
fx += np.repeat(lp(brown(DUR), 400)[:N, None] * .008, 2, axis=1).astype(np.float32)
# ── narration ──
voc = np.zeros((N, 2), np.float32); spans_v = []
for k, v in VO.items():
    y, sr = sf.read(os.path.join(D, f'audio/vo/{k}.wav')); y = y if y.ndim == 1 else y.mean(1)
    y = soxr.resample(y, sr, SR); y = y / (np.sqrt(np.mean(y[np.abs(y) > .01] ** 2)) + 1e-9) * .11
    add(voc, y.astype(np.float32), v['t'], 1.0, 0); spans_v.append((v['t'], v['t'] + len(y) / SR))
g = np.ones(N)
for a, b in spans_v: g[int(a * SR):int(b * SR)] = np.minimum(g[int(a * SR):int(b * SR)], .35)
from scipy.ndimage import uniform_filter1d
g = uniform_filter1d(g, int(.5 * SR)); mus *= g[:, None]
# the title whistle sits under "This is Mill Town." (ducked while the line plays)
h7 = VO['h07']; i0, i1 = int(h7['t'] * SR), int((h7['t'] + h7['d'] + .2) * SR); fx[i0:i1] *= .55
out = mus * 10.0 + fx * .7 + voc
tail = int(3.0 * SR); out[-tail:] *= np.linspace(1, 0, tail)[:, None]
def tp_limit(x, ceil):
    from scipy.signal import resample_poly
    from scipy.ndimage import maximum_filter1d, minimum_filter1d
    up = resample_poly(x, 4, 1); n = int(.004 * SR * 4)
    gg = np.minimum(1, ceil / np.maximum(maximum_filter1d(np.abs(up), 2 * n + 1), 1e-9)); gg = uniform_filter1d(minimum_filter1d(gg, 2 * n + 1), n)
    return resample_poly(up * gg, 1, 4)[:len(x)]
out = np.stack([tp_limit(limit(out[:, c], .5), .45) for c in range(2)], 1)
os.makedirs(os.path.join(D, 'out'), exist_ok=True); sf.write(os.path.join(D, 'out/mix.wav'), out.astype(np.float32), SR)
def db(a): return 20 * np.log10(np.sqrt(np.mean(a ** 2)) + 1e-12)
vm = np.zeros(N, bool)
for a, b in spans_v: vm[int(a * SR):int(b * SR)] = True
print('mix', round(DUR, 1), 's | voice', round(db(voc[vm]), 1), 'bed under voice', round(db((mus * 10 + fx * .7)[vm]), 1), "music alone", round(db((mus * 10)[~vm]), 1), '| major turn at', round(turn or 0, 1))
