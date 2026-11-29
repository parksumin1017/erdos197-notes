"""apmus.py witness.json [team] [su_blocks]
Fix the witness colouring; encode ONLY team T's enumeration order (full transitivity) with the
single-use rule for T on the given blocks (default 1..L-2), and every T-AP as a separately selectable
group.  If UNSAT, extract a deletion-minimal set of APs that already forces a double-duty value:
the human-readable mechanism.  Output -> logs/apmus_<witness>.json and results.jsonl."""
import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import sys, json, time
sys.path.insert(0, _ROOT)
from cex import load_witness, log
from pysat.solvers import Cadical195

path = sys.argv[1]
w = load_witness(path)
T = sys.argv[2] if len(sys.argv) > 2 else "B"
M, L, col = w["M"], w["L"], w["col"]
blocks = [list(range(M * 2 ** i + 1, M * 2 ** (i + 1) + 1)) for i in range(L)]
blk = {v: i for i, b in enumerate(blocks) for v in b}
sub = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else list(range(1, L - 1))
S = [v for v in sorted(col) if col[v] == T]
idx = {v: i for i, v in enumerate(S)}
n = len(S)
top = [0]
def new():
    top[0] += 1; return top[0]
X = {}
for i in range(n):
    for j in range(i + 1, n):
        X[(i, j)] = new()
def before(u, v):  # literal: u before v
    i, j = idx[u], idx[v]
    return X[(i, j)] if i < j else -X[(j, i)]
s = Cadical195()
for i in range(n):
    for j in range(i + 1, n):
        a = X[(i, j)]
        for k in range(j + 1, n):
            b = X[(j, k)]; c = X[(i, k)]
            s.add_clause([-a, -b, c]); s.add_clause([a, b, -c])
# single-use for T on blocks in sub
for v in S:
    j = blk[v]
    if j not in sub:
        continue
    D = new(); H = new()
    for wv in S:
        if blk[wv] == j + 1:
            s.add_clause([-before(wv, v), D])      # w before v  => v displaced at seam j
        if blk[wv] == j - 1:
            s.add_clause([-before(v, wv), H])      # v before u  => v advanced at seam j-1
    s.add_clause([-D, -H])
# APs as groups
Sset = set(S)
aps = []
for b in S:
    for d in range(1, b):
        a_, c = b - d, b + d
        if a_ < S[0] or c > S[-1]:
            break
        if a_ in Sset and c in Sset:
            g = new(); aps.append((g, (a_, b, c)))
            s.add_clause([-g, -before(a_, b), -before(b, c)])
            s.add_clause([-g, before(a_, b), before(b, c)])
gid = {g: ap for g, ap in aps}
t0 = time.time()
ok = s.solve(assumptions=[g for g, _ in aps])
row = {"exp": "apmus", "witness": path.split('/')[-1], "team": T, "su_blocks": sub, "n_team": n, "n_aps": len(aps),
       "verdict": "SAT" if ok else "UNSAT", "secs": round(time.time() - t0, 1)}
if ok:
    log(row); sys.exit()
core = [g for g in s.get_core() if g in gid]
import random, os
seed=int(os.environ.get('SEED','0'))
if seed: random.Random(seed).shuffle(core)
# deletion minimisation
i = 0
while i < len(core):
    trial = core[:i] + core[i + 1:]
    if not s.solve(assumptions=trial):
        nc = set(s.get_core())
        core = [g for g in trial if g in nc]
    else:
        i += 1
mus = sorted(gid[g] for g in core)
row["mus_size"] = len(mus)
row["mus"] = [[a, b, c, [blk[a], blk[b], blk[c]]] for a, b, c in mus]
row["secs_total"] = round(time.time() - t0, 1)
log(row)
json.dump(row, open(f"{_DATA}/logs/apmus_{path.split('/')[-1]}_su{'-'.join(map(str,sub))}_s{seed}.json", "w"), indent=1)
