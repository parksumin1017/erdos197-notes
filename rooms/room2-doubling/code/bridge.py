"""BRIDGE threshold l*(A, rho): smallest gap length that makes the reverse doubling bridge fire.

Chart coordinates of team X with its early consecutive pair at chart 0, 1 (values f, f+1).
Lower octave L = [A, 2A): X = complement of S, S gap>=3, |S| >= rho*A, and S has an EMPTY stretch
of length l somewhere (position chosen by the adversary).  Upper octave H = [2A, 4A): X = S2,
S2 gap>=3, |S2| >= rho*2A.  Constraints on X's order: anchor rule (x, 2x-e in X, e in {0,1} =>
2x-e before x), every 3-AP inside X has its middle first or last.  Lazy transitivity.
SAT   => the adversary can place S, S2, and the stretch so that X survives (bridge does not fire);
UNSAT => for this l every placement kills X: the bridge is unavoidable.
"""
import sys, json, time
import numpy as np
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType


ORDER = True


def solve(A, rho, l, maxit=20000, l2=0):
    Lo = list(range(A, 2 * A)); Hi = list(range(2 * A, 4 * A)); U = Lo + Hi
    idx = {v: i for i, v in enumerate(U)}; n = len(U)
    top = [0]

    def new():
        top[0] += 1; return top[0]
    x = {v: new() for v in U}                       # v in X
    base = top[0]; top[0] += n * n
    var = lambda i, j: base + i * n + j + 1

    def lt(u, w):
        i, j = idx[u], idx[w]
        return var(i, j) if i < j else -var(j, i)
    cl = []
    # lower: S = not X, gap>=3, density, empty stretch of length l
    for v in Lo:
        for d in (1, 2):
            if v + d < 2 * A:
                cl.append([x[v], x[v + d]])           # not both in S
    enc = CardEnc.atleast([-x[v] for v in Lo], bound=int(np.ceil(rho * A)), top_id=top[0], encoding=EncType.seqcounter)
    top[0] = max(top[0], enc.nv); cl += enc.clauses
    if l > 0:
        sel = []
        for p in range(A, 2 * A - l + 1):
            g = new(); sel.append(g)
            for v in range(p, p + l):
                cl.append([-g, x[v]])                 # stretch => X complete there
        cl.append(sel)
    # upper: X = S2 sparse
    for v in Hi:
        for d in (1, 2):
            if v + d < 4 * A:
                cl.append([-x[v], -x[v + d]])
    if l2 > 0:                                        # X's own minority octave also has a stretch with no X
        sel2 = []
        for p in range(2 * A, 4 * A - l2 + 1):
            g = new(); sel2.append(g)
            for v in range(p, p + l2):
                cl.append([-g, -x[v]])
        cl.append(sel2)
    enc = CardEnc.atleast([x[v] for v in Hi], bound=int(np.ceil(rho * 2 * A)), top_id=top[0], encoding=EncType.seqcounter)
    top[0] = max(top[0], enc.nv); cl += enc.clauses
    Us = set(U) if ORDER else set()
    for v in (U if ORDER else []):
        for e in (0, 1):
            c = 2 * v - e
            if c in Us and c != v:
                cl.append([-x[v], -x[c], lt(c, v)])
    for b in (U if ORDER else []):
        for d in range(1, b):
            a, c = b - d, b + d
            if a in Us and c in Us:
                g = [-x[a], -x[b], -x[c]]
                cl.append(g + [-lt(a, b), -lt(b, c)]); cl.append(g + [lt(a, b), lt(b, c)])
    s = Cadical153(bootstrap_with=cl)
    for it in range(maxit):
        if not s.solve():
            return 'UNSAT'
        m = s.get_model(); ms = np.zeros(len(m) + 2, dtype=bool); ms[[q for q in m if q > 0]] = True
        ii = np.array([idx[v] for v in U if ms[x[v]]]); k = len(ii)
        Am = np.zeros((k, k), dtype=bool)
        for a in range(k):
            for b in range(a + 1, k):
                if ms[var(int(ii[a]), int(ii[b]))]: Am[a, b] = True
                else: Am[b, a] = True
        bad = np.argwhere(((Am.astype(np.int32) @ Am.astype(np.int32)) > 0) & Am.T)
        if len(bad) == 0:
            return 'SAT'
        for (a, c) in bad[:30000]:
            b = np.nonzero(Am[a] & Am[:, c])[0][0]
            i1, i2, i3 = sorted((int(ii[a]), int(ii[b]), int(ii[c])))
            p, q, r = var(i1, i2), var(i2, i3), var(i1, i3)
            s.add_clause([-p, -q, r]); s.add_clause([p, q, -r])
    return 'TIMEOUT'


if __name__ == '__main__':
    A, rho = int(sys.argv[1]), float(sys.argv[2])
    if len(sys.argv) > 4 and sys.argv[4] == 'noorder':
        ORDER = False
    ls = [v for v in sys.argv[3].split(',')]
    for lv in ls:
        l, l2 = (int(lv.split(':')[0]), int(lv.split(':')[1])) if ':' in lv else (int(lv), 0)
        t0 = time.time(); v = solve(A, rho, l, l2=l2)
        row = dict(A=A, rho=rho, order=ORDER, l=l, l2=l2, rel=round(l / A, 3), verdict=v, secs=round(time.time() - t0, 1))
        print(json.dumps(row), flush=True)
        with open('../data/bridge.jsonl', 'a') as f:
            f.write(json.dumps(row) + '\n')
