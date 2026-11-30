"""e56: exact MUS of the e54 instances (NOTES §21.4).  Groups with selectors: each reflector z ("z before every
window value") and each 3-AP of Π_r ∪ W (two clauses).  Background: eager transitivity.  Core from the solver, then
chunked deletion down to chunk 1 (1-minimal = MUS).  Reports reflectors used, core values, their split into the
team's minority / majority blocks, value spans, and the largest gap between consecutive used values.
usage: python3 e56_mus_window.py base eps team h q r"""
import sys, os, json, itertools, time
from pysat.solvers import Cadical153
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
for d in ('export', os.path.join('..', 'export')):
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), d))
from theoremC import colour
from e54_exact_window import rot4_colour
base, eps, X, h, q, r = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
col = rot4_colour(h + 2) if base == 'rot4' else colour(base, eps, 1, h + 2)[0]
P = [z for z in range(1, 65) if col[z] == X and z % q == r]
W = [v for v in range(7 * 2 ** h // 8 + 1, 9 * 2 ** h // 4 + 1) if col[v] == X and v % q == r]
E = sorted(P) + sorted(W); n = len(E); idx = {e: i for i, e in enumerate(E)}
def lt(a, b):
    i, j = idx[a], idx[b]
    return (i * n + j + 1) if i < j else -(j * n + i + 1)
s = Cadical153()
for i, j, k in itertools.permutations(range(n), 3):
    s.add_clause([-lt(E[i], E[j]), -lt(E[j], E[k]), lt(E[i], E[k])])
groups = []
for z in P: groups.append(('refl', z, [[lt(z, w)] for w in W]))
Es = set(E); S = sorted(E)
for i, a in enumerate(S):
    for c in S[i + 1:]:
        if (a + c) % 2 == 0 and (a + c) // 2 in Es:
            b = (a + c) // 2; groups.append(('ap', (a, b, c), [[-lt(a, b), -lt(b, c)], [-lt(c, b), -lt(b, a)]]))
top = n * n + 1; sel = []
for g in groups:
    top += 1; sel.append(top)
    for c in g[2]: s.add_clause(c + [-top])
t0 = time.time()
assert not s.solve(assumptions=sel)
cur = [k for k in range(len(groups)) if sel[k] in set(s.get_core())]
chunk = max(1, len(cur) // 4)
while True:
    i = 0
    while i < len(cur):
        trial = cur[:i] + cur[i + chunk:]
        if s.solve(assumptions=[sel[k] for k in trial]): i += chunk
        else:
            core = set(s.get_core()); cur = [k for k in trial if sel[k] in core]
    if chunk == 1: break
    chunk = max(1, chunk // 2)
G = [groups[k] for k in cur]
refl = sorted(g[1] for g in G if g[0] == 'refl'); aps = sorted(g[1] for g in G if g[0] == 'ap')
vals = sorted({v for t in aps for v in t} - set(P))
def blk(v): return v.bit_length() - 1 if v & (v - 1) else v.bit_length() - 2
own = lambda v: ('A' if blk(v) % 2 else 'B') == X
gaps = [b - a for a, b in zip(vals, vals[1:])]
res = dict(exp='e56', base=base, eps=eps, team=X, h=h, q=q, r=r, n_Pi=len(P), n_W=len(W), n_groups=len(groups),
           mus_size=len(G), reflectors_used=refl, n_aps=len(aps), n_values=len(vals),
           n_in_minority_blocks=sum(own(v) for v in vals), n_in_majority_blocks=sum(not own(v) for v in vals),
           value_range=[vals[0], vals[-1]], ratio=round(vals[-1] / vals[0], 3), max_gap_over_q=max(gaps) // q if gaps else 0,
           aps_with_reflector=sum(1 for t in aps if t[0] in P), secs=round(time.time() - t0, 1), values=vals, aps=aps)
print(json.dumps({k: v for k, v in res.items() if k not in ('values', 'aps')}), flush=True)
open('data/e56_mus_window.jsonl', 'a').write(json.dumps(res) + '\n')
