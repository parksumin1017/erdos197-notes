"""e4: dual anatomy of the FUND LP (single-use ledger) at small scale.
Demands D_j taken from CP-SAT (exact at M0=8).  Reports which row families carry dual weight,
which values' single-use rows bind (block, team, minority?), and the per-anchor displaced sets.
usage: python3 e4_funddual.py M0 shape rho seed [ip_secs]"""
import sys, json, collections
from lpcore import *
from e2_ledger import build_lp, build_ip
from ortools.sat.python import cp_model

M0, shape, rho, seed = int(sys.argv[1]), sys.argv[2], float(sys.argv[3]), int(sys.argv[4])
secs = float(sys.argv[5]) if len(sys.argv) > 5 else 60
K = 4
col = make_coloring(M0, K, rho, shape, seed, 1); inst = Instance(col, M0, K)
dem = []
for j in range(K - 2):
    m, S = build_ip(inst, 'demand', j); s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 1
    s.Solve(m); dem.append(s.BestObjectiveBound())
lp = build_lp(inst, 'fund', dem=dem)
st, obj, sol = lp.solve()
rd = np.array(lp.h.getSolution().row_dual)
fam = collections.defaultdict(lambda: [0, 0.0]); single = []
for info, y in zip(lp.rowinfo, rd):
    if abs(y) < 1e-9: continue
    if info[0] == 'single':
        u = info[1]; single.append((u, inst.blk[u], col[u], round(y, 4)))
        key = ('single', inst.blk[u], col[u])
    elif info[0] in ('ap', 'tri'):
        key = (info[0], info[1], ''.join(str(inst.blk[v]) for v in info[2:]))
    elif info[0] == 'disp':
        key = ('disp', info[1], inst.blk[info[2]], info[3])
    else:
        key = info
    fam[key][0] += 1; fam[key][1] += y
# minority flags
minor = {j: min('AB', key=lambda T: sum(1 for v in inst.B[j] if col[v] == T)) for j in range(K)}
d_use = {k: sol[v] for k, v in lp.var.items() if k[0] == 'd' and sol[v] > 1e-6}
use_by = collections.defaultdict(float)
for (_, u, j), val in d_use.items(): use_by[(j, inst.blk[u], col[u], col[u] == minor[inst.blk[u]])] += val
out = dict(M0=M0, shape=shape, rho=rho, seed=seed, dem=dem, lam=-obj, minority=minor,
           families={'|'.join(map(str, k)): [n, round(w, 4)] for k, (n, w) in sorted(fam.items(), key=lambda t: -abs(t[1][1]))},
           spend={f'anchor{j}<-B{b}{T}{"m" if mi else "M"}': round(v, 3) for (j, b, T, mi), v in sorted(use_by.items())},
           n_single_binding=len(single))
print(json.dumps(out, indent=1))
with open('data/e4_funddual.jsonl', 'a') as f: f.write(json.dumps(out) + '\n')
