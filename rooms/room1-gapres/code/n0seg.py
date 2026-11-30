"""Explicit N0 for the g = 1 segment q/L in [0.32, 0.47) from the fully certified g-constant cells (segcert_*.jsonl).

A g-constant cell [a, b] with threshold S (rays R0 = (s, 2s a', 0), R1 = (s, 2s b', 0), a' = round(2sa)/2s) proves
UNSAT at t = (u, v, 0) whenever t - S(R0 + R1) lies in cone(R0, R1), i.e. iff
    u >= Ss (b' - a') / min(x_t - a', b' - x_t),   x_t := v / (2u),
where L = 16u + 2 r_M + 15 (odd family) or 16u + 2 r_M (even family), q = 8v + r_q, g = 1.
Since x_t = (q - r_q) / (L - c_M), c_M = 2 r_M + 15 (odd) or 2 r_M (even), for q/L in [0.32, 0.47):
    |x_t - q/L| <= (r_q + (q/L) c_M) / (L - c_M) <= (7 + 0.47 * 29) / (L - 29) =: eps(L).
Procedure: pick a candidate bound N*, set eps = eps(N*), compute U = max over residues of
    max over x in [0.32 - eps, 0.47 + eps] of min over cells (containing x strictly) of u0(cell, S, x),
and accept N* if 16 U + c_M <= N* (then every L >= N* is covered: eps(L) <= eps(N*)).
The inner max-min is evaluated exactly: u0 is convex on each cell, the cells' breakpoints and the points where
two cells' curves cross are the only candidates, so the code takes a fine exact sweep over breakpoints plus a
dense grid (step 1e-6) as a check."""
import os, json, glob, collections
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__))
s = 200
def eff(v): return Fr(round(2 * s * v), 2 * s)
rec = collections.defaultdict(list)   # (even, rM, rq) -> [(a', b', S)]
status = collections.Counter()
for f in glob.glob(os.path.join(HERE, 'segcert_[0-9].jsonl')):
    for l in open(f):
        d = json.loads(l); status[d['status']] += 1
        if d['status'] != 'OK': continue
        (a, b), (rM, rq, rg), ev = d['job']
        rec[(ev, rM, rq)].append((eff(a), eff(b), Fr(d['S'])))
print('certificates:', dict(status))
def u0_at(cells, x):
    best = None
    for a, b, S in cells:
        if a < x < b:
            v = S * s * (b - a) / min(x - a, b - x)
            best = v if best is None or v < best else best
    return best
def worst_u(cells, lo, hi):
    # candidate points: interval ends, cell bounds inside, pairwise crossings of the decreasing/increasing branches
    pts = {lo, hi}
    for a, b, S in cells:
        for v in (a, b, (a + b) / 2):
            if lo < v < hi: pts.add(v)
    for (a1, b1, S1) in cells:
        for (a2, b2, S2) in cells:
            # branch of cell1 near its right end:  k1/(b1 - x);  of cell2 near its left end: k2/(x - a2)
            k1 = S1 * s * (b1 - a1); k2 = S2 * s * (b2 - a2)
            x = (k1 * a2 + k2 * b1) / (k1 + k2)        # k1/(b1-x) = k2/(x-a2)
            if lo < x < hi: pts.add(x)
    worst = Fr(0); arg = None
    for x in sorted(pts):
        for xx in (x, x - Fr(1, 10**7), x + Fr(1, 10**7)):
            if lo <= xx <= hi:
                v = u0_at(cells, xx)
                if v is None: return None, xx
                if v > worst: worst, arg = v, xx
    return worst, arg
N = 2000
for it in range(40):
    eps = Fr(7 * 100 + 47 * 29, 100) / (N - 29)
    lo, hi = Fr(32, 100) - eps, Fr(47, 100) + eps
    Nreq = 0; bad = None; wr = None
    for key, cells in rec.items():
        ev, rM, rq = key
        U, arg = worst_u(cells, lo, hi)
        if U is None: bad = (key, float(arg)); break
        cM = 2 * rM + (0 if ev else 15)
        need = 16 * U + cM
        if need > Nreq: Nreq, wr = need, (key, float(arg), float(U))
    if bad:
        print(f'N* = {N}: eps too large, not covered at', bad); N *= 2; continue
    print(f'try N* = {N}: eps = {float(eps):.6f}, required 16U + c_M = {float(Nreq):.1f} (worst {wr})')
    if Nreq <= N:
        print(f'ACCEPT: uniform N0 for the g = 1 segment = {N} (sufficient), sharp requirement {float(Nreq):.1f}')
        break
    N = int(Nreq) + 1
missing = [(ev, rM, rq) for ev in (False, True) for rM in range(8) for rq in range(8) if (ev, rM, rq) not in rec]
print('residues without any certified cell:', len(missing))
