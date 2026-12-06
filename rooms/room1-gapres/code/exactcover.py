"""Exact coverage check (no sampling grid).
For each residue, the proved cells are open rectangles (a,b)x(c,d), or (a,b)x[0,d) for free cells.
The cell edges cut the plane into elementary pieces: open rectangles, open edge segments and vertices.
Coverage is constant on each piece, so testing one representative per piece is exact. A piece must be
covered if its bounding box meets the domain
  D = { 0.001 < x < 0.47, 0 <= y < 0.47 - x, 7x + 10y > 2 }
(conservative necessary test for meeting D). Usage: python3 exactcover.py <prefix>"""
import sys, collections
import numpy as np
sys.argv = ['x', '0.005', sys.argv[1] if len(sys.argv) > 1 else 'fanstate']
import os
STAR = os.environ.get('DOMAIN') in ('star', 'asym')   # x >= 0 inclusive
XMIN, CAP = {'star': (0.0, 0.54), 'asym': (0.0, 0.505)}.get(os.environ.get('DOMAIN'), (0.001, 0.47))
g = {}; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fancover.py')).read().split("import os\nSTAR")[0], g)
cb = g['cells_by_res']; RES = g['RES_ALL']
PIECES = []; tot_bad = 0; bad_where = collections.Counter()
for r in RES:
    cells = cb.get(r, [])
    xs = sorted({XMIN, CAP} | {v for c in cells for v in (c[0], c[1])})
    ys = sorted({0.0, CAP} | {v for c in cells for v in (c[2], c[3])} | {0.0})
    xs = [v for v in xs if XMIN <= v <= CAP]; ys = [v for v in ys if 0 <= v <= CAP]
    # representatives: edges (index 2i) and open intervals between (index 2i+1)
    X = []; XB = []
    for i, v in enumerate(xs):
        X.append(v); XB.append((v, v))
        if i + 1 < len(xs): X.append((v + xs[i + 1]) / 2); XB.append((v, xs[i + 1]))
    Y = []; YB = []
    for i, v in enumerate(ys):
        Y.append(v); YB.append((v, v))
        if i + 1 < len(ys): Y.append((v + ys[i + 1]) / 2); YB.append((v, ys[i + 1]))
    X = np.array(X); Y = np.array(Y)
    xl = np.array([b[0] for b in XB]); xh = np.array([b[1] for b in XB])
    yl = np.array([b[0] for b in YB]); yh = np.array([b[1] for b in YB])
    need = ((xh[:, None] >= XMIN if STAR else xh[:, None] > XMIN) & (xl[:, None] < CAP) & (yl[None, :] < CAP - xl[:, None]) &
            (7 * xh[:, None] + 10 * yh[None, :] > 2.0))
    # open pieces strictly inside x-range: a representative at an edge equal to 0.001 or 0.47 is outside D
    need &= ((X[:, None] >= XMIN) if STAR else (X[:, None] > XMIN)) & (X[:, None] < CAP)
    covd = np.zeros_like(need)
    for a, b, c, d, free in cells:
        i0 = np.searchsorted(X, a, 'right'); i1 = np.searchsorted(X, b, 'left')
        if free == 'q':
            i0 = np.searchsorted(X, 0.0, 'left'); j0 = np.searchsorted(Y, c, 'right')
        elif free: j0 = np.searchsorted(Y, 0.0, 'left')
        else: j0 = np.searchsorted(Y, c, 'right')
        j1 = np.searchsorted(Y, d, 'left')
        covd[i0:i1, j0:j1] = True
    bad = need & ~covd
    n = int(bad.sum()); tot_bad += n
    if n:
        for i, j in zip(*np.nonzero(bad)):
            PIECES.append((r, XB[i], YB[j]))
        for i, j in zip(*np.nonzero(bad)):
            kind = ('L' if XB[i][0]==XB[i][1] else 'A') + ('L' if YB[j][0]==YB[j][1] else 'A')
            bad_where[(kind, round(float(X[i]), 2), round(float(Y[j]), 2))] += 1
print(f'{sys.argv[2]}: residues {len(RES)}, uncovered elementary pieces: {tot_bad}')
print('where (x,y): residues', bad_where.most_common(40))

import json; json.dump([[list(r),list(a),list(b)] for r,a,b in PIECES], open(f'exact_unc_{sys.argv[2]}_{os.environ.get("DOMAIN","D")}.json','w'))
