# snd_pick.py: choose the engine segments from the Commons recordings (raw/snd) → audio/snd_cuts.json + a report.
#   idle  — the steadiest 2.5 s after the engine has started (lowest level variation, no revving)
#   start — the start-up: from 0.4 s before the first big rise to 3.2 s after it
#   pass  — a single car passing on the bridge recording: the loudest isolated peak, ±3.5 s
import json, os, glob
import numpy as np, soundfile as sf
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(D)
def env(path):
    import subprocess, tempfile
    y, sr = sf.read(path, always_2d=True) if not path.endswith('.opus') else (None, None)
    if y is None:   # opus → wav via ffmpeg
        tmp = os.path.join(tempfile.gettempdir(), os.path.basename(path) + '.wav')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', path, '-ac', '1', '-ar', '48000', tmp], check=True); y, sr = sf.read(tmp, always_2d=True)
    y = y.mean(1); n = int(.05 * sr); m = len(y) // n
    e = 20 * np.log10(np.sqrt((y[:m * n].reshape(m, n) ** 2).mean(1)) + 1e-9)
    return y, sr, e
out, rep = {}, {}
# start + idle from the Bel Air (or the Thunderbird as a fallback)
for name in ['Chevrolet_Bel_Air_-_engine_and_exhaust_sound__YouTube_h2EslS4y9Ds_.opus', 'Ford_Thunderbird__1955__-_engine_and_exhaust_sound__YouTube_KRMCr2o90FY_.opus',
             'Plymouth_Duster_-_engine_and_exhaust_sound__YouTube_FWzja7TuZiw_.opus']:
    p = 'raw/snd/' + name; y, sr, e = env(p); dur = len(y) / sr
    base = np.percentile(e, 10); rise = np.argmax(e > base + 18) * .05
    win = 50   # 2.5 s
    var = [np.std(e[i:i + win]) + (np.mean(e[i:i + win]) > np.percentile(e, 70)) * 5 + (e[i:i + win].min() < base + 12) * 99 for i in range(int((rise + 2) / .05), len(e) - win)]
    best = int(np.argmin(var)) + int((rise + 2) / .05) if var else None
    rep[name] = dict(dur=round(dur, 1), rise=round(rise, 2), idle_at=round(best * .05, 2) if best is not None else None, idle_std=round(float(min(var)), 2) if var else None)
    # convert opus to wav once so the mixer can read it
    import subprocess; wav = p[:-5] + '.wav'
    if not os.path.exists(wav): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', p, '-ac', '1', '-ar', '48000', wav], check=True)
    if 'start' not in out and rise > .3: out['start'] = dict(file=os.path.basename(wav), a=max(0, rise - .4), b=min(dur, rise + 3.2))
    if 'idle' not in out and best is not None and rep[name]['idle_std'] < 2.5: out['idle'] = dict(file=os.path.basename(wav), a=best * .05, b=best * .05 + 2.5)
y, sr, e = env('raw/snd/Cars_passing_over_bridge.ogg'); dur = len(y) / sr
from scipy.ndimage import uniform_filter1d
es = uniform_filter1d(e, 9); pk = []
for i in range(40, len(es) - 40):
    if es[i] == es[i - 40:i + 40].max() and es[i] > np.percentile(es, 80): pk.append((es[i] - np.percentile(es[max(0, i - 60):i + 60], 20), i))
pk.sort(reverse=True); c = pk[0][1] * .05 if pk else dur / 2
out['pass'] = dict(file='Cars_passing_over_bridge.ogg', a=max(0, c - 3.5), b=min(dur, c + 3.5))
rep['pass'] = dict(dur=round(dur, 1), peaks=[(round(p_[1] * .05, 1), round(float(p_[0]), 1)) for p_ in pk[:6]])
json.dump(out, open('audio/snd_cuts.json', 'w'), indent=1); print(json.dumps(rep, indent=1)); print(json.dumps(out, indent=1))
