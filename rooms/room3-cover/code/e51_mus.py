"""e51: minimal UNSAT cores (MUS, exact SAT) of W₀(N, Tmin) in ThFG coordinates (NOTES §19.2).
Elements [1, L], L = T − N.  Groups (each with a selector): every fan unit (2a+r) ≺ a, r ∈ {N−1, N}, and every 3-AP
(a, b, c) (two clauses: not a≺b≺c, not c≺b≺a).  Background (always on): eager transitivity on [1, L].
MUS: solver core under all selectors, then deletion until every remaining group is necessary.
Reported in window coordinates x = a + N.  usage: python3 e51_mus.py N [T]"""
import sys, os, json, itertools, time
from pysat.solvers import Cadical153
N = int(sys.argv[1])
T = int(sys.argv[2]) if len(sys.argv) > 2 else None
if T is None:
    rows = [json.loads(l) for l in open('data/e50_thresholds.jsonl')]
    T = [r['Tmin'] for r in rows if r['N'] == N][0]
L = T - N; O = list(range(1, L + 1)); n = L
V = {}
def var(i, j): return V.setdefault((i, j), len(V) + 1)
def lt(a, b): return var(a, b) if a < b else -var(b, a)
for i in range(1, L + 1):
    for j in range(i + 1, L + 1): var(i, j)
base = [[-lt(a, b), -lt(b, c), lt(a, c)] for a, b, c in itertools.permutations(O, 3)]
groups = []
for r in (N - 1, N):
    for a in O:
        if 2 * a + r <= L: groups.append(('seed', (2 * a + r, a, r), [[lt(2 * a + r, a)]]))
for a in O:
    for c in range(a + 2, L + 1, 2):
        b = (a + c) // 2
        groups.append(('ap', (a, b, c), [[-lt(a, b), -lt(b, c)], [-lt(c, b), -lt(b, a)]]))
top = len(V)
sel = []
s = Cadical153(bootstrap_with=base)
for k, (_, _, cls) in enumerate(groups):
    top += 1; sel.append(top)
    for c in cls: s.add_clause(c + [-top])
t0 = time.time()
assert not s.solve(assumptions=sel)
core = set(s.get_core())
cur = [k for k in range(len(groups)) if sel[k] in core]
i = 0
while i < len(cur):
    trial = cur[:i] + cur[i + 1:]
    if s.solve(assumptions=[sel[k] for k in trial]): i += 1
    else:
        core = set(s.get_core()); cur = [k for k in trial if sel[k] in core]
        # keep position i (indexes shift)
G = [groups[k] for k in cur]
seeds = sorted((g[1][0] + N, g[1][1] + N, N - g[1][2]) for g in G if g[0] == 'seed')   # (y, x, z) in window coords
aps = sorted([tuple(v + N for v in g[1]) for g in G if g[0] == 'ap'])
vals = sorted({v for t in seeds for v in t[:2]} | {v for t in aps for v in t})
res = dict(exp='e51', N=N, T=T, L=L, n_groups=len(groups), mus_size=len(G), n_seeds=len(seeds), n_aps=len(aps),
           seeds_y_x_z=seeds, aps=aps, values=vals, n_values=len(vals), secs=round(time.time() - t0, 1))
print(json.dumps(res)); open('data/e51_mus.jsonl', 'a').write(json.dumps(res) + '\n')
