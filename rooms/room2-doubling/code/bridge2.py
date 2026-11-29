"""Two-team bridge test: alt2 (both teams' anchored orders, free parity prefix) + empty stretches:
Y's minority octave B0 has a stretch of length l with no Y; X's minority octave B1 a stretch l2 with no X."""
import sys, json, time
import alt2
from pysat.solvers import Cadical153
alt2.build.parity = True
N, Z, rho = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
for spec in sys.argv[4].split(','):
    l, l2 = map(int, spec.split(':'))
    km = [int(round(rho * N)), int(round(rho * 2 * N))]
    cls, y, teams, blocks, W, top = alt2.build(N, [], [], 'mM', km, Zfree=Z)
    def new():
        top[0] += 1; return top[0]
    for (lo, hi, L, team_lit) in ((N + 1, 2 * N, l, lambda v: -y[v]), (2 * N + 1, 4 * N, l2, lambda v: y[v])):
        if L <= 0: continue
        sel = []
        for p in range(lo, hi - L + 2):
            g = new(); sel.append(g)
            for v in range(p, p + L):
                cls.append([-g, team_lit(v)])   # Y-stretch: v not Y (=X); X-stretch: v not X (=Y)
        cls.append(sel)
    t0 = time.time(); s = Cadical153(bootstrap_with=cls); ok = s.solve()
    row = dict(N=N, Z=Z, rho=rho, l=l, l2=l2, verdict='SAT' if ok else 'UNSAT', secs=round(time.time() - t0, 1))
    print(json.dumps(row), flush=True)
    open('../data/bridge2.jsonl', 'a').write(json.dumps(row) + '\n')
