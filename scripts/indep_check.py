"""Independent encoder: literal definition. Q = {0,1} u P, order on Q with 0 and 1 before every
element of P, and every 3-AP (a<b<c) inside Q has b first or last among the three. Uses Glucose4
and a different variable layout (position-free pairwise, generated from scratch)."""
import itertools
from pysat.solvers import Glucose4

def is_orderable(P):
    Q = sorted(set([0, 1]) | set(P))
    n = len(Q); v = {}
    k = 0
    for i in range(n):
        for j in range(n):
            if i != j:
                k += 1; v[(i, j)] = k
    s = Glucose4()
    for i in range(n):
        for j in range(i + 1, n):
            s.add_clause([v[(i, j)], v[(j, i)]]); s.add_clause([-v[(i, j)], -v[(j, i)]])
    for i, j, l in itertools.permutations(range(n), 3):
        s.add_clause([-v[(i, j)], -v[(j, l)], v[(i, l)]])
    pos = {x: i for i, x in enumerate(Q)}
    for e in (0, 1):
        for x in P:
            if x not in (0, 1): s.add_clause([v[(pos[e], pos[x])]])
    S = set(Q)
    for a, c in itertools.combinations(Q, 2):
        if (a + c) % 2 == 0 and (a + c) // 2 in S and (a + c) // 2 not in (a, c):
            ia, ib, ic = pos[a], pos[(a + c) // 2], pos[c]
            s.add_clause([-v[(ia, ib)], -v[(ib, ic)]])  # not a<b<c
            s.add_clause([-v[(ic, ib)], -v[(ib, ia)]])  # not c<b<a
    return s.solve()
