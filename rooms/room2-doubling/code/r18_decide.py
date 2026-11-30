"""r18_decide.py -- exact decision for an explicit finite set with an early set placed first (room 2's own encoder;
same method as r16_lemmaW.py: order variables, every 3-AP inside the set, 'early first' units, lazy 3-cycle
transitivity; UNSAT is exact, SAT returns an order that is re-checked independently).
Library: decide(V, early) -> dict(verdict, order?) ;  check_order(order, early, V) -> (ok, why)."""
import functools
import numpy as np


def decide(V, early, return_order=False):
    from pysat.solvers import Cadical153
    V = sorted(set(V) - set(early)); E = sorted(set(early))
    U = sorted(set(V) | set(E)); idx = {v: i for i, v in enumerate(U)}; n = len(U)
    var = lambda i, j: i * n + j + 1
    def lit(u, v):
        i, j = idx[u], idx[v]
        return var(i, j) if i < j else -var(j, i)
    cls = [[lit(p, v)] for p in E for v in V]
    Us = set(U); naps = 0
    for b in U:
        for d in range(1, b + 1):
            a, c = b - d, b + d
            if a < U[0] or c > U[-1]: break
            if a in Us and c in Us:
                cls.append([-lit(a, b), -lit(b, c)]); cls.append([lit(a, b), lit(b, c)]); naps += 1
    S = Cadical153(bootstrap_with=cls); lazy = 0
    up = np.triu(np.ones((n, n), dtype=bool), 1); ii = np.arange(n)
    Vv = np.where(up, ii[:, None] * n + ii[None, :] + 1, 0)
    while True:
        if not S.solve():
            return dict(verdict='UNSAT', n=n, naps=naps, lazy=lazy)
        m = S.get_model(); ms = np.zeros(n * n + 2, dtype=bool); ms[[l for l in m if 0 < l <= n * n]] = True
        val = ms[Vv] & up
        A = val | (up & ~val).T
        Ai = A.astype(np.int32)
        bad = np.argwhere(((Ai @ Ai) > 0) & A.T)
        if len(bad) == 0:
            r = dict(verdict='SAT', n=n, naps=naps, lazy=lazy)
            if return_order:
                before = lambda u, v: (ms[abs(lit(u, v))] if lit(u, v) > 0 else not ms[abs(lit(u, v))])
                r['order'] = sorted(U, key=functools.cmp_to_key(lambda u, v: -1 if before(u, v) else 1))
            return r
        for (a, c) in bad[:30000]:
            b = np.nonzero(A[a] & A[:, c])[0][0]
            i1, i2, i3 = sorted((int(a), int(b), int(c)))
            x, y, z = var(i1, i2), var(i2, i3), var(i1, i3)
            S.add_clause([-x, -y, z]); S.add_clause([x, y, -z]); lazy += 1


def check_order(order, early, V):
    pos = {v: i for i, v in enumerate(order)}
    U = sorted(set(V) | set(early))
    if sorted(order) != U: return False, 'set'
    Vw = set(V) - set(early)
    if Vw and early and max(pos[p] for p in early) > min(pos[v] for v in Vw): return False, 'early-first'
    S = set(U)
    for b in U:
        for d in range(1, b + 1):
            a, c = b - d, b + d
            if a < U[0] or c > U[-1]: break
            if a in S and c in S and (pos[a] < pos[b] < pos[c] or pos[c] < pos[b] < pos[a]):
                return False, f'AP {a},{b},{c}'
    return True, ''
