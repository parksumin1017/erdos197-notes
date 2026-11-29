"""r16_crosscheck.py -- cross-check small Lemma-W-type instances with a DIFFERENT solver (Glucose4) and a FULL
(non-lazy) transitivity encoding.  usage: python3 r16_crosscheck.py N lo_excl hi_incl refl"""
import sys, itertools, json
from pysat.solvers import Glucose4
lo, hi = int(sys.argv[1]), int(sys.argv[2]); refl = [int(x) for x in sys.argv[3].split(',')]
V = list(range(lo + 1, hi + 1)); U = sorted(set(V) | set(refl)); n = len(U); idx = {v: i for i, v in enumerate(U)}
var = lambda i, j: i * n + j + 1
lit = lambda u, v: var(idx[u], idx[v]) if idx[u] < idx[v] else -var(idx[v], idx[u])
S = Glucose4()
for p in refl:
    for v in V: S.add_clause([lit(p, v)])
Us = set(U)
for b in U:
    for d in range(1, b + 1):
        a, c = b - d, b + d
        if a in Us and c in Us:
            S.add_clause([-lit(a, b), -lit(b, c)]); S.add_clause([lit(a, b), lit(b, c)])
for i, j, k in itertools.combinations(range(n), 3):
    S.add_clause([-var(i, j), -var(j, k), var(i, k)]); S.add_clause([var(i, j), var(j, k), -var(i, k)])
print(json.dumps(dict(window=(lo, hi), refl=refl, n=n, verdict='SAT' if S.solve() else 'UNSAT')))
