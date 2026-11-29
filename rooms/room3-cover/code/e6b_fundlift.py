"""e6b: FUND LP (single-use ledger) with the local-hull lifting; demands = exact IP demands."""
import sys, json
from lpcore import *
from e2_ledger import build_lp
from e6_lift import add_lift
M0, rho, seed, D0, D1, lift = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), sys.argv[6]
col = make_coloring(M0, 4, rho, 'rand', seed, 1); inst = Instance(col, M0, 4)
lp = build_lp(inst, 'fund', dem=[D0, D1])
sizes = {'none': set(), 'quad': {4}, 'quad+quint': {4, 5}}[lift]
W = set(v for b in inst.B[:3] for v in b)
n = add_lift(lp, inst, sizes, lambda v: v in W) if sizes else 0
st, o, sol = lp.solve()
row = dict(exp='e6b', M0=M0, rho=rho, seed=seed, dem=[D0, D1], lift=lift, n_clusters=n, status=st, lam=-o)
print(json.dumps(row)); open('data/e6_lift.jsonl', 'a').write(json.dumps(row) + '\n')
