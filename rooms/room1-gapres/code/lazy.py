"""Lazy-transitivity SAT check for: order of P (chart coords, anchors 0,1 first) with
 (i) x,2x-e in P => 2x-e before x, (ii) every 3-AP in P has extreme midpoint.
Transitivity added on demand (CEGAR): a tournament is a linear order iff it has no 3-cycle."""
from pysat.solvers import Cadical153

def solve(P, max_iter=100000):
    P = sorted(P); n = len(P); idx = {x: i for i, x in enumerate(P)}; S = set(P)
    V = {}
    def var(i, j):  # i<j : true means P[i] before P[j]
        return V.setdefault((i, j), len(V) + 1)
    def lt(i, j):
        return var(i, j) if i < j else -var(j, i)
    cl = []
    for x in P:
        for e in (0, 1):
            y = 2 * x - e
            if y in S and y != x: cl.append([lt(idx[y], idx[x])])
    for a in range(n):
        for c in range(a + 1, n):
            sm = P[a] + P[c]
            if sm % 2 == 0 and sm // 2 in S:
                b = idx[sm // 2]
                cl.append([-lt(a, b), -lt(b, c)]); cl.append([-lt(c, b), -lt(b, a)])
    for i in range(n):
        for j in range(i + 1, n): var(i, j)
    s = Cadical153(bootstrap_with=cl)
    for it in range(max_iter):
        if not s.solve(): return False, it
        m = set(l for l in s.get_model() if l > 0)
        # build order by score; detect 3-cycles via sorting by out-degree
        before = [[False] * n for _ in range(n)]
        out = [0] * n
        for i in range(n):
            for j in range(i + 1, n):
                if V[(i, j)] in m: before[i][j] = True; out[i] += 1
                else: before[j][i] = True; out[j] += 1
        order = sorted(range(n), key=lambda i: -out[i])
        added = 0
        # a tournament is transitive iff sorted by out-degree all edges go forward
        for p in range(n):
            for r in range(p + 1, n):
                i, j = order[p], order[r]
                if before[j][i]:
                    # find k making a 3-cycle i->k->j? we have j before i, but i has >= outdeg; find k with i before k and k before j
                    for k in range(n):
                        if k != i and k != j and before[i][k] and before[k][j]:
                            s.add_clause([-lt(i, k), -lt(k, j), lt(i, j)])
                            s.add_clause([-lt(j, i), -lt(i, k), lt(j, k)])
                            s.add_clause([-lt(k, j), -lt(j, i), lt(k, i)])
                            added += 1; break
                    if added > 4 * n: break
            if added > 4 * n: break
        if added == 0: return True, it
    raise RuntimeError('no convergence')
