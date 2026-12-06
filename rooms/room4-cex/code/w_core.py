"""w_core.py -- Round 9 §2: element-level minimal core of Sigma(Pi, M, c) by deletion.  One solver, a selector per
window element (its AP clauses and its 'Pi first' units are switched off with the element; transitivity stays,
it holds for every subset).  Deletion re-checks each element with exact SAT, so the result is a true minimal
(irreducible) core over window elements.
usage: python3 w_core.py Pi c k   (M = F_k, F_1 = F_2 = 1)"""
import sys, os, json, time, itertools
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from pysat.solvers import Cadical195
from w_common import window, zeck


def fibk(k):
    a, b = 1, 1
    for _ in range(k - 2): a, b = b, a + b
    return b


def core(Pi, W):
    vals = sorted(set(W) | set(Pi)); idx = {v: i for i, v in enumerate(vals)}; n = len(vals); X = {}; top = 0
    for i in range(n):
        for j in range(i + 1, n): top += 1; X[(i, j)] = top
    lit = lambda u, v: X[(idx[u], idx[v])] if idx[u] < idx[v] else -X[(idx[v], idx[u])]
    s = Cadical195()
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                a, b, c = X[(i, j)], X[(j, k)], X[(i, k)]; s.add_clause([-a, -b, c]); s.add_clause([a, b, -c])
    sel = {}
    for w in W: top += 1; sel[w] = top
    S = set(vals); Pis = set(Pi)
    for b in vals:
        for d in range(1, b + 1):
            if b - d < vals[0] or b + d > vals[-1]: break
            if b - d in S and b + d in S:
                g = [-sel[x] for x in (b - d, b, b + d) if x in sel]
                s.add_clause(g + [-lit(b - d, b), -lit(b, b + d)]); s.add_clause(g + [lit(b - d, b), lit(b, b + d)])
    for p in Pi:
        for w in W: s.add_clause([-sel[w], lit(p, w)])
    if s.solve(assumptions=[sel[w] for w in W]): return None
    cur = [w for w in W if sel[w] in set(s.get_core())]
    i = 0
    while i < len(cur):
        trial = cur[:i] + cur[i + 1:]
        if s.solve(assumptions=[sel[w] for w in trial]): i += 1
        else:
            cs = set(s.get_core()); cur = [w for w in trial if sel[w] in cs]
    return cur


if __name__ == '__main__':
    Pi = tuple(int(x) for x in sys.argv[1].split(',')); c = float(sys.argv[2])
    for k in [int(x) for x in sys.argv[3].split(',')]:
        M = fibk(k); W = [x for x in window(M, c) if x not in Pi]; t0 = time.time(); C = core(Pi, W)
        row = dict(exp='w_core', Pi=list(Pi), c=c, k=k, M=M, n=len(W), size=None if C is None else len(C), core=C,
                   zeck=None if C is None else [zeck(x) for x in C], rel=None if C is None else [round(x / M, 4) for x in C],
                   secs=round(time.time() - t0, 1))
        json.dump(row, open(os.path.join(HERE, 'logs', f'w_core_{k}.json'), 'w'))
        import math
        print(k, M, row['size'], None if C is None else round(len(C) / math.log2(M), 2), None if C is None else (min(row['rel']), max(row['rel'])), row['secs'], flush=True)
