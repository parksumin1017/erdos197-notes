"""cases.py witness.json T ys apfile
Case analysis on the roles of chosen values ys (team T, block j): role in {adv (precedes some value of
block j-1), disp (some value of block j+1 precedes it), idle}.  Uses only the APs listed in apfile
(an apmus json) + full transitivity + single-use on blocks 1..L-2.  For each role vector prints
SAT/UNSAT and a deletion-minimal AP subset."""
import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import sys, json, itertools
sys.path.insert(0, _ROOT)
from cex import load_witness, log
from pysat.solvers import Cadical195

w = load_witness(sys.argv[1]); T = sys.argv[2]; ys = [int(x) for x in sys.argv[3].split(',')]
apl = [tuple(x[:3]) for x in json.load(open(sys.argv[4]))["mus"]]
M, L, col = w["M"], w["L"], w["col"]
blocks = [list(range(M * 2 ** i + 1, M * 2 ** (i + 1) + 1)) for i in range(L)]
blk = {v: i for i, b in enumerate(blocks) for v in b}
S = sorted(set(v for ap in apl for v in ap) | set(ys))
# include all T-values of the blocks touched by roles of S (needed for exact role indicators)
S = sorted(set(S) | {v for v in col if col[v] == T and blk[v] <= 3})
idx = {v: i for i, v in enumerate(S)}; n = len(S); top = [0]
def new(): top[0] += 1; return top[0]
X = {(i, j): new() for i in range(n) for j in range(i + 1, n)}
def bf(u, v):
    i, j = idx[u], idx[v]; return X[(i, j)] if i < j else -X[(j, i)]
s = Cadical195()
for i in range(n):
    for j in range(i + 1, n):
        for k in range(j + 1, n):
            a, b, c = X[(i, j)], X[(j, k)], X[(i, k)]
            s.add_clause([-a, -b, c]); s.add_clause([a, b, -c])
ADV, DIS = {}, {}
for v in S:
    j = blk[v]
    if 1 <= j <= L - 2:
        lo = [u for u in S if blk[u] == j - 1]; hi = [z for z in S if blk[z] == j + 1]
        A = new(); D = new(); ADV[v] = A; DIS[v] = D
        for u in lo: s.add_clause([-bf(v, u), A])
        s.add_clause([-A] + [bf(v, u) for u in lo])
        for z in hi: s.add_clause([-bf(z, v), D])
        s.add_clause([-D] + [bf(z, v) for z in hi])
        s.add_clause([-A, -D])          # single-use
G = {}
for ap in apl:
    g = new(); G[g] = ap; a_, b, c = ap
    s.add_clause([-g, -bf(a_, b), -bf(b, c)]); s.add_clause([-g, bf(a_, b), bf(b, c)])
out = []
for roles in itertools.product(["adv", "disp", "idle"], repeat=len(ys)):
    ass = []
    for y, r in zip(ys, roles):
        ass += {"adv": [ADV[y], -DIS[y]], "disp": [DIS[y], -ADV[y]], "idle": [-ADV[y], -DIS[y]]}[r]
    ok = s.solve(assumptions=ass + list(G))
    rec = {"roles": dict(zip(map(str, ys), roles)), "verdict": "SAT" if ok else "UNSAT"}
    if not ok:
        core = [g for g in s.get_core() if g in G]
        i = 0
        while i < len(core):
            tr = core[:i] + core[i + 1:]
            if not s.solve(assumptions=ass + tr):
                nc = set(s.get_core()); core = [g for g in tr if g in nc]
            else:
                i += 1
        rec["mus"] = sorted(G[g] for g in core)
    out.append(rec)
    print(json.dumps(rec))
json.dump(out, open(_DATA + "/logs/cases_" + sys.argv[1].split('/')[-1], "w"), indent=1)
log({"exp": "cases", "witness": sys.argv[1].split('/')[-1], "ys": ys,
     "summary": [(r["roles"], r["verdict"], len(r.get("mus", []))) for r in out]})
