"""Independent audit of combo.py witnesses: axes, exact forest death, order existence."""
import json, itertools, sys
from pysat.solvers import Cadical153


def order_exists(T, pre):
    T = sorted(T); Ts = set(T); idx = {v: i for i, v in enumerate(T)}; V = {}

    def lt(a, b):
        i, j = idx[a], idx[b]
        return V.setdefault((i, j), len(V) + 1) if i < j else -V.setdefault((j, i), len(V) + 1)
    win = [v for v in T if v not in pre]
    cl = [[lt(p, w)] for p in pre for w in win]
    for a, b, c in itertools.combinations(T, 3):
        cl += [[-lt(a, b), -lt(b, c), lt(a, c)], [lt(a, b), lt(b, c), -lt(a, c)]]
    for a in T:
        for c in T:
            if a < c and (a + c) % 2 == 0 and (a + c) // 2 in Ts:
                b = (a + c) // 2
                cl += [[-lt(a, b), -lt(b, c)], [lt(a, b), lt(b, c)]]
    return Cadical153(bootstrap_with=cl).solve()


for l in open('../data/combo.jsonl'):
    r = json.loads(l)
    if 'Y' not in r or not r['starts']:
        continue
    N, K, rho, Z, d = r['N'], r['K'], r['rho'], r['Z'], r['d']
    U = list(range(1, Z + 1)) + list(range(N + 1, N * 2 ** K + 1))
    Y = set(r['Y']); X = set(U) - Y; team = {'Y': Y, 'X': X}
    octv = lambda k: range(N * 2 ** k + 1, N * 2 ** (k + 1) + 1)
    issues = []
    for k in range(K):
        mino = Y if k % 2 == 0 else X
        S = [v for v in octv(k) if v in mino]
        if any(b - a < 3 for a, b in zip(S, S[1:])): issues.append('gap%d' % k)
        if len(S) < rho * len(octv(k)) - 1e-9: issues.append('dens%d' % k)
    deaths = {}
    for T in 'YX':
        F = [f for f in range(1, Z + 1) if f in team[T]]
        for m0 in r['starts']:
            seen = set(v for v in octv(m0) if v in team[T]); front = list(seen)
            while front:
                nxt = []
                for yv in front:
                    for f in F:
                        x = 2 * yv - f
                        if x > yv and x in team[T] and x not in seen:
                            seen.add(x); nxt.append(x)
                front = nxt
            last = max(k for k in range(K) if any(v in seen for v in octv(k)))
            deaths['%s%d' % (T, m0)] = last - m0
            if last >= m0 + d: issues.append('alive %s%d' % (T, m0))
    orders = {T: order_exists(team[T], [z for z in range(1, Z + 1) if z in team[T]]) for T in 'YX'}
    print(json.dumps(dict(N=N, K=K, rho=rho, Z=Z, d=d, issues=issues, forest_last_offset=deaths, orders_exist=orders,
                          prefixY=[z for z in range(1, Z + 1) if z in Y])))
