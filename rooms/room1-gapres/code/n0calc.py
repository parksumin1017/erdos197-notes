"""Uniform N0 for the asymptotic ODD-KILL cover (rigorous upper bound, given the per-(cell, residue) thresholds S).

A cell proof with threshold S holds at t = (u, v, w) iff t - S * sum(non-free rays) lies in cone(rays). Since all
rays have u-coordinate s (= scale), cone(rays) is {u * (1, 2x, 2y) : (x, y) in the cell rectangle}, and the
condition at ratio point (x, y) becomes u >= u0(x, y) with (a, b, c, d = effective rounded cell bounds)
  4 non-free rays : u0 = 2Ss * max((b-a)/min(x-a, b-x), (d-c)/min(y-c, d-y))
  free g (g < dN) : u0 = max(Ss(b-a)/min(x-a, b-x), 2Ss d/(d-y))
  free q (q < bN) : u0 = max(2Ss b/(b-x), Ss(d-c)/min(y-c, d-y))
Each is convex on the open cell, so its maximum over a convex polygon is attained at a vertex.
N = 16u + 2 rM + 15 (odd family) or 16u + 2 rM (even family), so N >= 16 u0 + 29 suffices.
For each residue: polygons = (elementary pieces of the cell edges) clipped to closure(D); a polygon is settled by
the best cell containing all its vertices strictly inside (value = max over vertices), else bisected.
Usage: python3 n0calc.py <prefix> [domain D|asym]  (S sources: state maxS, ssweep_*.jsonl, certall_*.jsonl)"""
import sys, os, json, glob, collections
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__))
prefix = sys.argv[1]; dom = sys.argv[2] if len(sys.argv) > 2 else 'D'
even = 'even' in prefix
SCALE = 200
XMIN, CAP = (0.001, 0.47) if dom == 'D' else (0.0, 0.505)
RES = [(rM, rq, rg) for rM in range(8) for rq in range(8) for rg in (1, 3, 5, 7)]
# per-(cell,residue) S
Sres = {}
for f in glob.glob(os.path.join(HERE, 'ssweep_*.jsonl')):
    for l in open(f):
        d = json.loads(l)
        if d['S'] is not None and d['job'][2] == even: Sres[(tuple(d['job'][0]), tuple(d['job'][1]))] = Fr(d['S'])
for f in glob.glob(os.path.join(HERE, 'certall_[0-9].jsonl')):
    for l in open(f):
        d = json.loads(l)
        if d['status'] == 'OK' and d['job'][3] == even:
            r, cell, free = d['job'][0], d['job'][1], d['job'][2]
            Sres.setdefault((tuple(cell) + (free,), tuple(r)), Fr(d['S']))
cells = collections.defaultdict(list)   # residue -> [(cell, S)]
missing = collections.Counter()
for k in (0, 1):
    for cell, proved, S in json.load(open(os.path.join(HERE, f'{prefix}.{k}')))['done']:
        for r in proved:
            key = (tuple(cell), tuple(r))
            s = Fr(S) if S != '?' else Sres.get(key)
            if s is None: missing[tuple(r)] += 1; continue
            cells[tuple(r)].append((tuple(cell), s))
for extra in glob.glob(os.path.join(HERE, f'asymS_{prefix}_*.jsonl')):   # asymptotic strip cells with S
    for l in open(extra):
        d = json.loads(l); cells[tuple(d['r'])].append((tuple(d['cell']), Fr(d['S'])))
def eff(v): return round(round(2 * SCALE * v) / (2 * SCALE), 9)
def u0(cell, S, x, y):
    a, b, c, d, fr = cell; Ss = float(S) * SCALE
    if fr == 'q':
        b_ = eff(b); c_, d_ = eff(c), eff(d)
        if not (0 <= x < b_ and c_ < y < d_): return None
        return max(2 * Ss * b_ / (b_ - x), Ss * (d_ - c_) / min(y - c_, d_ - y))
    a_, b_ = eff(a), eff(b)
    if fr is True:
        d_ = eff(d)
        if not (a_ < x < b_ and 0 <= y < d_): return None
        return max(Ss * (b_ - a_) / min(x - a_, b_ - x), 2 * Ss * d_ / (d_ - y))
    c_, d_ = eff(c), eff(d)
    if not (a_ < x < b_ and c_ < y < d_): return None
    return 2 * Ss * max((b_ - a_) / min(x - a_, b_ - x), (d_ - c_) / min(y - c_, d_ - y))
def clip(poly, A, B, C):   # keep A x + B y <= C
    out = []
    for i in range(len(poly)):
        P, Q = poly[i], poly[(i + 1) % len(poly)]
        fp, fq = A * P[0] + B * P[1] - C, A * Q[0] + B * Q[1] - C
        if fp <= 0: out.append(P)
        if fp * fq < 0:
            t = fp / (fp - fq); out.append((P[0] + t * (Q[0] - P[0]), P[1] + t * (Q[1] - P[1])))
    return out
def domain_poly(x0, x1, y0, y1):
    p = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    for A, B, C in ((-1, 0, -XMIN), (0, -1, 0), (1, 1, CAP), (-7, -10, -2)):   # x>=XMIN, y>=0, x+y<=CAP, 7x+10y>=2
        if p: p = clip(p, A, B, C)
    if len(p) >= 3:
        area = 0.5 * abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p))))
        if area < 1e-14: return []
    return p
import numpy as np
def u0_vec(cs_arr, S_arr, kind, X, Y):
    """X, Y: (P,) points; returns (P, C) u0 or inf if outside."""
    a, b, c, d = (cs_arr[:, i][None, :] for i in range(4)); x = X[:, None]; y = Y[:, None]
    Ss = (S_arr * SCALE)[None, :]
    with np.errstate(divide='ignore', invalid='ignore'):
        dx4 = np.minimum(x - a, b - x); dy4 = np.minimum(y - c, d - y)
        v_nf = 2 * Ss * np.maximum((b - a) / dx4, (d - c) / dy4)
        in_nf = (dx4 > 1e-9) & (dy4 > 1e-9)
        v_g = np.maximum(Ss * (b - a) / dx4, 2 * Ss * d / (d - y)); in_g = (dx4 > 1e-9) & (y >= -1e-12) & (d - y > 1e-9)
        v_q = np.maximum(2 * Ss * b / (b - x), Ss * (d - c) / dy4); in_q = (x >= -1e-12) & (b - x > 1e-9) & (dy4 > 1e-9)
    k = kind[None, :]
    v = np.where(k == 0, v_nf, np.where(k == 1, v_g, v_q)); ins = np.where(k == 0, in_nf, np.where(k == 1, in_g, in_q))
    return np.where(ins, v, np.inf)
worst = 0; worst_at = None; unsettled = []; WORSTBOX = {}
import time as _t
ONLY = int(os.environ.get('N0_ONLY', '0'))
for r in (RES[:ONLY] if ONLY else RES):
    _t0 = _t.time()
    cs = cells.get(r, [])
    if not cs: unsettled.append((r, 'no cells')); continue
    arr = np.array([[0.0 if c[4] == 'q' else eff(c[0]), eff(c[1]), 0.0 if c[4] is True else eff(c[2]), eff(c[3])] for c, _ in cs])
    kind = np.array([2 if c[4] == 'q' else (1 if c[4] is True else 0) for c, _ in cs])
    Sarr = np.array([float(S) for _, S in cs])
    xs = sorted({round(float(v), 9) for v in [XMIN, CAP, *arr[:, 0], *arr[:, 1]]}); ys = sorted({round(float(v), 9) for v in [0.0, CAP, *arr[:, 2], *arr[:, 3]]})
    xs = [v for v in xs if XMIN <= v <= CAP]; ys = [v for v in ys if 0 <= v <= CAP]
    boxes = []
    for i in range(len(xs) - 1):
        for j in range(len(ys) - 1):
            poly = domain_poly(xs[i], xs[i + 1], ys[j], ys[j + 1])
            if len(poly) >= 3:
                px = [p[0] for p in poly]; py = [p[1] for p in poly]
                boxes.append((min(px), max(px), min(py), max(py), 0))
    rw = 0
    while boxes:
        B = np.array([bx[:4] for bx in boxes]); P = len(B)
        best = np.full(P, np.inf)
        for (cx, cy) in ((0, 2), (1, 2), (0, 3), (1, 3)):
            pass
        vals = np.stack([u0_vec(arr, Sarr, kind, B[:, i], B[:, j]) for i, j in ((0, 2), (1, 2), (0, 3), (1, 3))])   # 4,P,C
        m = vals.max(axis=0).min(axis=1)   # best cell per box
        ok = np.isfinite(m) & (m < 1e8)
        if ok.any():
            i_ = int(np.argmax(np.where(ok, m, -1)))
            if float(m[i_]) > rw:
                rw = float(m[i_]); c_ = int(np.argmin(vals.max(axis=0)[i_])); WORSTBOX[r] = (B[i_].round(6).tolist(), arr[c_].round(6).tolist(), int(kind[c_]), float(Sarr[c_]))
        nxt = []
        cxs = (B[:, 0] + B[:, 1]) / 2; cys = (B[:, 2] + B[:, 3]) / 2
        cen = np.isfinite(u0_vec(arr, Sarr, kind, cxs, cys)).any(axis=1)
        for idx in np.nonzero(~ok)[0]:
            x0, x1, y0, y1, dep = boxes[idx]
            if not cen[idx] or dep > 8: unsettled.append((r, (round(x0, 5), round(x1, 5), round(y0, 5), round(y1, 5)))); continue
            if x1 - x0 >= y1 - y0:
                xm = (x0 + x1) / 2; parts = [(x0, xm, y0, y1), (xm, x1, y0, y1)]
            else:
                ym = (y0 + y1) / 2; parts = [(x0, x1, y0, ym), (x0, x1, ym, y1)]
            for q0, q1, w0, w1 in parts:
                poly = domain_poly(q0, q1, w0, w1)
                if len(poly) >= 3:
                    px = [p[0] for p in poly]; py = [p[1] for p in poly]
                    nxt.append((min(px), max(px), min(py), max(py), dep + 1))
        boxes = nxt
    N0r = 16 * rw + (29 if not even else 14)
    if ONLY: print(r, 'cells', len(cs), 'N0r', round(N0r), f'{_t.time()-_t0:.1f}s', WORSTBOX.get(r), flush=True)
    if N0r > worst: worst, worst_at = N0r, r
print(f'{prefix} domain {dom}: proofs without known S: {sum(missing.values())} (residues affected {len(missing)})')
print(f'uniform N0 over settled part: {worst:.0f} (worst residue {worst_at}); unsettled polygons: {len(unsettled)}')
if unsettled:
    print('sample unsettled:', unsettled[:5])
    json.dump([[list(r), list(b)] for r, b in unsettled], open(os.path.join(HERE, f'n0_unsettled_{prefix}_{dom}.json'), 'w'))
