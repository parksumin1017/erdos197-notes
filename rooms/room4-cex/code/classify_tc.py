"""classify_tc.py -- classify the minimal AP certificates of logs/theoremC.jsonl as P5 / Q4 / other.
P5 (lemma_drafts.md): y1, d, y2 -> APs (y1-d, y1, y1+d), (y1, y1+d, y1+2d), (2y2-y1-2d, y2, y1+2d),
                       (y2-2d, y1+d, 2y1+4d-y2), (y2, y1+2d, 2y1+4d-y2).
Q4: y1 < y2, y3, u3 -> d = y2-y1, w = y2+d: (y1-d, y1, y2), (y1, y2, w), (2y3-w, y3, w), (u3, w, 2w-u3).
Other certificates get a signature: #APs, block-pattern counts, #points, and the gcd/residue profile of the
dense-block points (det34 lattices)."""
import json, os, sys, collections, math
from functools import reduce
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from theoremC_gen import LOGS


def apset(mus): return {tuple(r[1:4]) for r in mus}


def is_p5(S, pts):
    for y1 in pts:
        for y2 in pts:
            for d in range(1, max(pts)):
                if y1 + 2 * d > max(pts): break
                cand = {(y1 - d, y1, y1 + d), (y1, y1 + d, y1 + 2 * d), (2 * y2 - y1 - 2 * d, y2, y1 + 2 * d),
                        (y2 - 2 * d, y1 + d, 2 * y1 + 4 * d - y2), (y2, y1 + 2 * d, 2 * y1 + 4 * d - y2)}
                cand = {tuple(sorted(c)) for c in cand}
                if cand == S: return dict(y1=y1, d=d, y2=y2)
    return None


def is_q4(S, pts):
    for y1 in pts:
        for y2 in pts:
            if y2 <= y1: continue
            d = y2 - y1; w = y2 + d
            for y3 in pts:
                for u3 in pts:
                    cand = {(y1 - d, y1, y2), (y1, y2, w), tuple(sorted((2 * y3 - w, y3, w))), (u3, w, 2 * w - u3)}
                    if cand == S: return dict(y1=y1, y2=y2, y3=y3, u3=u3)
    return None


def is_l5(S, pts):
    """seam comb: a, a+2d, a+3d, a+4d (dense side, all-disp) and a+5d, a+6d (minority above the seam)."""
    for a in pts:
        for d in range(1, max(pts)):
            if a + 6 * d > max(pts): break
            cand = {(a, a + 2 * d, a + 4 * d), (a + 2 * d, a + 3 * d, a + 4 * d), (a, a + 3 * d, a + 6 * d),
                    (a + 2 * d, a + 4 * d, a + 6 * d), (a + 3 * d, a + 4 * d, a + 5 * d)}
            if cand == S: return dict(a=a, d=d)
    return None


def signature(mus):
    blocks = collections.Counter(tuple(r[4]) for r in mus)
    pts = sorted({p for r in mus for p in r[1:4]})
    diffs = [r[2] - r[1] for r in mus]
    g = reduce(math.gcd, diffs)
    lat7 = sum(1 for r in mus if (r[2] - r[1]) % 7 == 0)
    return dict(n_ap=len(mus), n_pts=len(pts), lat7=lat7, blocks={str(k): v for k, v in sorted(blocks.items())}, gcd_diff=g,
                cross=sum(v for k, v in blocks.items() if len(set(k)) > 1))


def classify(mus):
    S = apset(mus); pts = sorted({p for r in mus for p in r[1:4]})
    if len(mus) == 5:
        p = is_p5(S, pts)
        if p: return ('P5' if p['y2'] != p['y1'] else 'P5deg'), p
        p = is_l5(S, pts)
        if p: return 'L5', p
    if len(mus) == 4:
        q = is_q4(S, pts)
        if q: return 'Q4', q
    return 'new', signature(mus)


def summary(f):
    import collections
    C = collections.defaultdict(collections.Counter)
    for line in open(f):
        r = json.loads(line)
        k = classify(r['mus'])[0] if r.get('mus') else r['result']
        C[(r['M'], r['eps'][:4])][k] += 1
    return C


if __name__ == '__main__':
    f = sys.argv[1] if len(sys.argv) > 1 else os.path.join(LOGS, 'theoremC.jsonl')
    for line in open(f):
        r = json.loads(line)
        if not r.get('mus'): print(r['M'], r['phiA'], r['eps'], r['result']); continue
        k, info = classify(r['mus'])
        print(r['M'], r['phiA'], r['eps'][:5], r['axes_ok'], r['result'], r['secs'], k, info)
    for k, v in sorted(summary(f).items()): print(k, dict(v))
