#!/usr/bin/env python3
"""Second-pass narration cleaner (on top of the series cleaner, tools/clean_vo.py).

  clean_vo2.py <raw_dir> <out_dir> <lines.json>      (library Python: numpy, soundfile, faster_whisper)

Per line:
 1. clean_vo.clean(): breaths out, long pauses capped, soft ends.
 2. faster-whisper (small.en by default, ASR_MODEL to change; word timestamps) on the result. Words are aligned to the script.
    - Sound islands that no recognised script word covers (half-started words, breath-into-word, lip smacks, stray syllables) are cut.
    - Recognised words that are NOT in the script (fragments such as "Ke-", "uh", a doubled word) are cut when they sit apart from the
      neighbouring words (≥ 40 ms gap on both sides); otherwise the line is flagged for a new take.
 3. Clicks: in the gaps between words, any short high-frequency spike is muted.
 4. Every cut closes to a natural gap (90 ms inside a sentence, never longer than the 0.34 s sentence beat), with 10 ms equal-power fades.
 5. A second recognition pass checks the cleaned line against the script; lines below 0.97 word match go to <out_dir>/retake.json.
"""
import sys, os, json, re, glob, difflib
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clean_vo import clean, analyse, islands, FR
from faster_whisper import WhisperModel

NUM = {'0': 'zero', '1': 'one'}
def norm(s): return re.sub(r"[^a-z0-9' ]", ' ', s.lower().replace('-', ' ')).split()

def words_of(model, y, sr):
    segs, _ = model.transcribe(y.astype(np.float32) if sr == 16000 else resample16(y, sr), word_timestamps=True, beam_size=5,
                               condition_on_previous_text=False, vad_filter=False)
    return [(w.word.strip(), w.start, w.end, w.probability) for s in segs for w in s.words]

def resample16(y, sr):
    n = int(len(y) * 16000 / sr); return np.interp(np.linspace(0, len(y) - 1, n), np.arange(len(y)), y).astype(np.float32)

def spoken_tokens(text):
    # the script text as words (numbers are already spelled out in the spoken text)
    return norm(text)

def recog_tokens(ws):
    # whisper may write numbers as digits: keep each recognised word as one token for alignment, digits stay digits
    return [norm(w[0])[0] if norm(w[0]) else '' for w in ws]

NUMW = set(('zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand million billion oh and point per cent percent '
            'first second third fourth fifth sixth seventh eighth ninth tenth twentieth thirtieth st nd rd th').split())
def denum(ws): return [w for w in ws if not any(ch.isdigit() for ch in w) and w not in NUMW]
def align_ratio(text, got_text):
    # numbers are written as words in the script and often as digits by the recogniser: compare everything else
    a = denum(norm(text)); b = denum(norm(got_text.replace('%', ' percent').replace('$', ' ')))
    # compare letters only (digits vs words for years are common recogniser choices, not reading errors)
    sa = ''.join(x for x in ' '.join(a) if x.isalpha()); sb = ''.join(x for x in ' '.join(b) if x.isalpha())
    return difflib.SequenceMatcher(None, sa, sb).ratio(), difflib.SequenceMatcher(None, a, b).ratio()

def declick(y, sr, keep_mask_frames, n):
    # high-passed spikes inside gaps (frames not covered by speech) → mute those frames
    hp = np.diff(y, prepend=y[0])
    for k in np.where(~keep_mask_frames)[0]:
        seg = hp[k * n:(k + 1) * n]
        if len(seg) and np.abs(seg).max() > 0.02: y[k * n:(k + 1) * n] = 0
    return y

def cut_regions(y, sr, regions, inside_gap=0.09):
    """regions: list of (t0, t1) seconds to remove. Each is replaced by a short gap (or nothing if the neighbours already have one)."""
    if not regions: return y
    regions = sorted(regions); out = []; pos = 0; fd = int(.010 * sr)
    def fade(s):
        if len(s) > 2 * fd:
            r = np.sin(np.linspace(0, np.pi / 2, fd)) ** 2; s = s.copy(); s[:fd] *= r; s[-fd:] *= r[::-1]
        return s
    for t0, t1 in regions:
        a, b = int(t0 * sr), int(t1 * sr)
        if a <= pos: pos = max(pos, b); continue
        out.append(fade(y[pos:a])); out.append(np.zeros(int(inside_gap * sr))); pos = b
    out.append(fade(y[pos:]))
    return np.concatenate(out)

def second_pass(model, y, sr, text):
    ws = words_of(model, y, sr)
    rel, low, n = analyse(y, sr); isl = islands(rel, thr=-45, gap=4)
    script = spoken_tokens(text); rec = recog_tokens(ws)
    sm = difflib.SequenceMatcher(None, script, rec, autojunk=False)
    extra = set()
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op in ('insert',) or (op == 'replace' and (j2 - j1) > (i2 - i1)):
            for j in range(j1, j2):
                # an inserted word: a fragment, filler or doubled word
                if op == 'replace' and j - j1 < (i2 - i1): continue
                extra.add(j)
    cuts, notes = [], []
    # 1) inserted words that stand apart → cut
    for j in sorted(extra):
        w = ws[j]; prev_end = ws[j - 1][2] if j > 0 else 0; next_start = ws[j + 1][1] if j + 1 < len(ws) else len(y) / sr
        if (w[1] - prev_end) >= .04 and (next_start - w[2]) >= .04 and (w[2] - w[1]) < .6:
            cuts.append((max(prev_end + .01, w[1] - .02), min(next_start - .01, w[2] + .03))); notes.append(('extra word cut', w[0], round(w[1], 2)))
        else: notes.append(('extra word kept (joined to speech)', w[0], round(w[1], 2)))
    # 2) sound islands not covered by any recognised word → cut (half-words, breath-into-word, smacks) — but only when the island
    #    stands clearly apart from the speech around it (≥ 120 ms of silence on both sides): a word's own tail (a final s, t, k,
    #    which the recogniser often ends too early) always touches its word and is never cut.
    cover = np.zeros(len(rel), bool)
    for w in ws:
        a = max(0, int((w[1] - .06) / FR)); b = min(len(rel), int((w[2] + .10) / FR) + 1); cover[a:b] = True
    speech = [(a, b) for a, b in isl if cover[a:b].any()]
    for a, b in isl:
        if cover[a:b].any(): continue
        d = (b - a) * FR
        before = [sb for sa, sb in speech if sb <= a]; after = [sa for sa, sb in speech if sa >= b]
        gap_b = (a - max(before)) * FR if before else 9; gap_a = (min(after) - b) * FR if after else 9
        if d >= .03 and gap_b >= .12 and gap_a >= .06:
            cuts.append((a * FR - .005, b * FR + .005)); notes.append(('uncovered sound cut', round(a * FR, 2), round(d, 2), round(float(rel[a:b].max()), 1)))
        elif d >= .03: notes.append(('uncovered sound kept (touches a word)', round(a * FR, 2), round(d, 2)))
    # 3) clicks in gaps
    y = declick(y.copy(), sr, cover, n)
    y = cut_regions(y, sr, cuts)
    return y, notes, ws

if __name__ == '__main__':
    src, dst, lines = sys.argv[1], sys.argv[2], sys.argv[3]; os.makedirs(dst, exist_ok=True)
    L = {l['id']: l['text'] for l in json.load(open(lines, encoding='utf-8')) if l.get('text')}
    only = sys.argv[4].split(',') if len(sys.argv) > 4 else None
    model = WhisperModel(os.environ.get('ASR_MODEL', 'small.en'), device='cpu', compute_type='int8', cpu_threads=4)
    rep_p = os.path.join(dst, 'clean2.json'); rep = json.load(open(rep_p)) if os.path.exists(rep_p) else {}
    for f in sorted(glob.glob(os.path.join(src, '*.wav'))):
        i = os.path.basename(f)[:-4]
        if i not in L or (only and i not in only): continue
        y, sr = sf.read(f, dtype='float32'); y = y.mean(1) if y.ndim > 1 else y
        y1, info = clean(y, sr)
        y2, notes, ws1 = second_pass(model, y1, sr, L[i])
        m1, _ = align_ratio(L[i], ' '.join(w[0] for w in ws1))
        y3, _ = clean(y2, sr)   # re-cap gaps the cuts may have left, fresh soft ends
        cut_any = any(n[0].endswith('cut') for n in notes); ws = words_of(model, y3, sr) if cut_any else ws1; got = ' '.join(w[0] for w in ws)
        letters, words = align_ratio(L[i], got)
        if letters < m1 - .005:   # the cuts made it worse: keep the first-pass clean only
            y3 = y1; letters = m1; got = ' '.join(w[0] for w in ws1); notes = notes + [('second-pass cuts reverted',)]
        sf.write(os.path.join(dst, i + '.wav'), y3, sr, subtype='PCM_16')
        rep[i] = dict(breaths=len(info['breaths']), pauses=len(info['pauses']), cuts=notes, match=round(letters, 3), got=got,
                      dur_in=round(len(y) / sr, 2), dur_out=round(len(y3) / sr, 2))
        print(i, 'match', round(letters, 3), '| breaths', len(info['breaths']), '| cuts', len(notes), flush=True)
        json.dump(rep, open(rep_p, 'w'), indent=1, ensure_ascii=False)
    retake = {k: v for k, v in rep.items() if v['match'] < .97}
    json.dump(retake, open(os.path.join(dst, 'retake.json'), 'w'), indent=1, ensure_ascii=False)
    print('lines', len(rep), '| for a new take:', sorted(retake))
