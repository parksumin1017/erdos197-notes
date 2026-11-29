"""Fixed-size gadget search.
Anchors 0,1 precede everything. Universe U of integers >= M (chart coords).
Constraints on an order of P subset U:
 (i)  x,2x-e in P (e in {0,1}) => 2x-e precedes x
 (ii) every 3-AP inside P has its midpoint first or last.
Selectors s_x = 'x in P'. Find minimal unsat subsets (MUS) of U.
"""
import sys, itertools
from pysat.solvers import Cadical153

def build(U):
    U = sorted(U); idx = {x: i for i, x in enumerate(U)}; n = len(U)
    var = {}
    cnt = [0]
    def nv():
        cnt[0] += 1; return cnt[0]
    sel = {x: nv() for x in U}
    for i in range(n):
        for j in range(i + 1, n):
            var[(i, j)] = nv()
    def lt(x, y):  # x precedes y
        i, j = idx[x], idx[y]
        return var[(i, j)] if i < j else -var[(j, i)]
    cl = []
    for a, b, c in itertools.permutations(U, 3):
        if a < b and a < c:  # transitivity, each triple once-ish
            pass
    # transitivity: for all distinct x,y,z: lt(x,y)&lt(y,z) -> lt(x,z)
    for x, y, z in itertools.permutations(U, 3):
        if x < z:  # avoid symmetric duplicates partially
            cl.append([-lt(x, y), -lt(y, z), lt(x, z)])
            cl.append([lt(x, y), lt(y, z), -lt(x, z)])
    S = set(U)
    for x in U:
        for e in (0, 1):
            y = 2 * x - e
            if y in S and y != x:
                cl.append([-sel[x], -sel[y], lt(y, x)])
    for a in U:
        for c in U:
            if c > a and (a + c) % 2 == 0:
                b = (a + c) // 2
                if b in S:
                    g = [-sel[a], -sel[b], -sel[c]]
                    # not (a<b<c) and not (c<b<a)
                    cl.append(g + [-lt(a, b), -lt(b, c)])
                    cl.append(g + [-lt(c, b), -lt(b, a)])
    return cl, sel

def mus(U, order=None):
    cl, sel = build(U)
    s = Cadical153(bootstrap_with=cl)
    cur = list(order if order else U)
    if s.solve(assumptions=[sel[x] for x in cur]):
        return None
    core = set(abs(l) for l in s.get_core())
    inv = {v: x for x, v in sel.items()}
    cur = [x for x in cur if sel[x] in core]
    i = 0
    while i < len(cur):
        trial = cur[:i] + cur[i + 1:]
        if s.solve(assumptions=[sel[x] for x in trial]):
            i += 1
        else:
            core = set(abs(l) for l in s.get_core())
            cur = [x for x in trial if sel[x] in core]
    return sorted(cur)

if __name__ == '__main__':
    for M in map(int, sys.argv[1:]):
        U = list(range(M, 2 * M + 7))
        r = mus(U)
        print(M, len(U), r if r is None else (len(r), r), flush=True)
