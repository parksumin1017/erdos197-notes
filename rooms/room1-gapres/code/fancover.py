"""Coverage check: does the union of proved cells cover the target domain for every residue triple?
Domain D: x = q/N in [0.001, 0.47], y = g/N in [0, 0.47 - x], minus Kasel's COR (7x + 10y <= 2).
A point is covered for residue r if some proved cell for r contains it strictly inside in x, and strictly
inside in y (or 0 <= y < d for a free cell). Grid check at step h (a necessary-condition check; cells are
rectangles, so a fine grid with the overlap margins is a faithful picture)."""
import json, sys, collections
from fanadapt import RES_ALL
h = float(sys.argv[1]) if len(sys.argv) > 1 else 0.004
done = []
PREFIX = sys.argv[2] if len(sys.argv) > 2 else 'fanstate'
for k in (0, 1):
    s = json.load(open(f'{PREFIX}.{k}'))
    done += s['done']
cells_by_res = collections.defaultdict(list)
# earlier fully proved cones (256/256, same prover): f3a/f3b and grid runs
EXTRA = [[0.27,0.35,0.01,0.10,False],[0.34,0.43,0.01,0.10,False],
         [0.0,0.09,0.01,0.06,False],[0.0,0.09,0.05,0.10,False],[0.0,0.09,0.09,0.14,False],[0.0,0.09,0.13,0.20,False],
         [0.16,0.25,0.0,0.011,True],[0.16,0.25,0.01,0.06,False],[0.16,0.25,0.09,0.14,False],[0.16,0.25,0.19,0.30,False],
         [0.24,0.33,0.09,0.14,False],[0.16,0.25,0.05,0.10,False],[0.16,0.25,0.13,0.20,False],[0.24,0.33,0.05,0.10,False],
         [0.0,0.09,0.29,0.40,False]]
from effround import eff_cell, check_report
if PREFIX == 'fanstate':
  for c in EXTRA:
    ce = eff_cell(c)                       # scale unknown -> conservative
    if ce:
      for r in RES_ALL: cells_by_res[r].append(ce)
for cell, proved, S in done:
    ce = eff_cell(cell)                    # scale 200, or {200,1000} intersection when a < 0.05
    if ce:
      for r in proved: cells_by_res[tuple(r)].append(ce)
import os as _os, json as _json
for _f in [x for x in _os.environ.get('ADD_CELLS', '').split(',') if x]:   # extra cell files: {'cell','proved'} lines
    for _l in open(_f):
        _d = _json.loads(_l)
        if 'cell' in _d:
            _ce = eff_cell(_d['cell'], scale=200)   # asymfill / stallpatch: scale 200
            if _ce:
                for r in _d['proved']: cells_by_res[tuple(r)].append(_ce)
check_report()
import os
STAR = os.environ.get('DOMAIN') in ('star', 'asym', 'D_A')   # x >= 0 inclusive
XMIN, CAP = {'star': (0.0, 0.54), 'asym': (0.0, 0.505), 'D_A': (0.0, 0.5)}.get(os.environ.get('DOMAIN'), (0.001, 0.47))
pts = []
x = XMIN + h / 2
while x < CAP:
    y = h / 2
    while y < CAP - x:
        if 7 * x + 10 * y > 2.0: pts.append((x, y))
        y += h
    x += h
def covered(p, cells):
    x, y = p
    for a, b, c, d, free in cells:
        if free == 'q':
            if 0 <= x < b and c < y < d: return True
        elif a < x < b and ((free and 0 <= y < d) or (c < y < d)): return True
    return False
tot_unc = 0; worst = []
unc_points = collections.Counter()
for r in RES_ALL:
    cs = cells_by_res.get(r, [])
    u = [p for p in pts if not covered(p, cs)]
    tot_unc += len(u)
    for p in u: unc_points[(round(p[0], 2), round(p[1], 2))] += 1
print(f'grid points {len(pts)} x {len(RES_ALL)} residues; uncovered (point,residue) pairs: {tot_unc} '
      f'({100 * tot_unc / (len(pts) * len(RES_ALL)):.2f}%)')
print('most uncovered regions (x,y): count of residues:', unc_points.most_common(15))
