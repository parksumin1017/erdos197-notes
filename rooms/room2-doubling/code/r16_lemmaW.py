"""r16_lemmaW.py -- independent EXACT decision of room 3's Lemma W (STATUS R21), written from its statement only.

Lemma W (as stated): Pi' = {p, q} small distinct, V = (N, 4N - c] ∩ Z minus {n <= 2N : lambda(n) in H}, H one log-arc
of width <= 1/10 (lambda(n) = log2 n mod 1).  Claim: no 3-AP-free total order of V ∪ Pi' puts Pi' first.

Decision: SAT encoding, complete (not a propagation engine):
  o_ij (i<j) "u_i before u_j"; Pi' before every window value (units); for every 3-AP a<b<c inside V ∪ Pi':
  not(a<b<c in the order) and not(c<b<a); transitivity added lazily (3-cycle clauses are valid for every total
  order, so UNSAT is exact).  SAT returns an explicit order, which is re-checked independently (AP-free, Pi' first)
  -- a SAT answer is a COUNTEREXAMPLE to Lemma W.
usage: python3 r16_lemmaW.py N c alpha w p,q[,r...] tlimit tag
  (N may be any integer; hole = {n in (N, 2N] : (lambda(n) - alpha) mod 1 < w}; w = 0 means no hole)
The parent process enforces tlimit (CaDiCaL has no interrupt in pysat) and writes TIMEOUT rows.
"""
import sys, os, json, math, time, subprocess, functools
import numpy as np

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'r16_lemmaW.jsonl')


def build_set(N, c, alpha, w, refl):
    V = []
    hole = []
    for n in range(N + 1, 4 * N - c + 1):
        top = int(os.environ.get('TOPX', '0'))     # R23 boundary: hole may reach n = 2N+1 .. 2N+TOPX
        up = os.environ.get('HOLEUP') == '1'       # probe outside the statement: hole in the upper half
        inrange = (2 * N < n) if up else (n <= 2 * N + top)
        if inrange and w > 0 and ((math.log2(n) % 1.0 - alpha) % 1.0) < w:
            hole.append(n); continue
        V.append(n)
    return V, hole


def solve(N, c, alpha, w, refl):
    from pysat.solvers import Cadical153
    V, hole = build_set(N, c, alpha, w, refl)
    U = sorted(set(refl) | set(V)); idx = {v: i for i, v in enumerate(U)}; n = len(U)
    var = lambda i, j: i * n + j + 1               # i < j
    def lit(u, v):
        i, j = idx[u], idx[v]
        return var(i, j) if i < j else -var(j, i)
    cls = []
    for p in refl:
        for v in V:
            cls.append([lit(p, v)])
    Us = set(U); nap = 0
    for b in U:
        for d in range(1, b + 1):
            a, cc = b - d, b + d
            if a in Us and cc in Us:
                cls.append([-lit(a, b), -lit(b, cc)]); cls.append([lit(a, b), lit(b, cc)]); nap += 1
    S = Cadical153(bootstrap_with=cls); lazy = 0
    while True:
        if not S.solve():
            return dict(verdict='UNSAT', nV=len(V), nhole=len(hole), naps=nap, lazy=lazy)
        m = S.get_model(); ms = np.zeros(len(m) + 2, dtype=bool); ms[[l for l in m if l > 0]] = True
        ii = np.arange(n)
        up = np.triu(np.ones((n, n), dtype=bool), 1)
        Vv = np.where(up, ii[:, None] * n + ii[None, :] + 1, 0)
        val = ms[Vv] & up
        A = val | (up & ~val).T
        Ai = A.astype(np.int32)
        bad = np.argwhere(((Ai @ Ai) > 0) & A.T)
        if len(bad) == 0:
            order = sorted(U, key=functools.cmp_to_key(lambda u, v: -1 if (ms[abs(lit(u, v))] if lit(u, v) > 0 else not ms[abs(lit(u, v))]) else 1))
            return dict(verdict='SAT', nV=len(V), nhole=len(hole), naps=nap, lazy=lazy, order=order)
        for (a, cc) in bad[:30000]:
            b = np.nonzero(A[a] & A[:, cc])[0][0]
            i1, i2, i3 = sorted((int(a), int(b), int(cc)))
            x, y, z = var(i1, i2), var(i2, i3), var(i1, i3)
            S.add_clause([-x, -y, z]); S.add_clause([x, y, -z]); lazy += 1


def check_order(order, refl, V):
    pos = {v: i for i, v in enumerate(order)}
    if sorted(order) != sorted(set(refl) | set(V)):
        return False, 'set'
    if max(pos[p] for p in refl) > min(pos[v] for v in V):
        return False, 'refl-first'
    S = set(order)
    for b in order:
        for d in range(1, b + 1):
            a, c = b - d, b + d
            if a in S and c in S and (pos[a] < pos[b] < pos[c] or pos[c] < pos[b] < pos[a]):
                return False, f'AP {a},{b},{c}'
    return True, ''


if __name__ == '__main__':
    a = sys.argv
    N, c, alpha, w = int(a[1]), int(a[2]), float(a[3]), float(a[4])
    refl = [int(x) for x in a[5].split(',')]; tl = float(a[6]); tag = a[7] if len(a) > 7 else ''
    base = dict(tag=tag, N=N, c=c, alpha=alpha, w=w, refl=refl, topx=int(os.environ.get('TOPX', '0')), holeup=os.environ.get('HOLEUP') == '1')
    if os.environ.get('R16CHILD') != '1':
        os.environ['R16CHILD'] = '1'; t0 = time.time()
        try:
            subprocess.run([sys.executable] + a, timeout=tl, check=False)
        except subprocess.TimeoutExpired:
            row = dict(base, verdict='TIMEOUT', secs=round(time.time() - t0, 1))
            print(json.dumps(row), flush=True)
            open(OUT, 'a').write(json.dumps(row) + '\n')
        sys.exit(0)
    t0 = time.time()
    r = solve(N, c, alpha, w, refl)
    row = dict(base, **{k: v for k, v in r.items() if k != 'order'}, secs=round(time.time() - t0, 1))
    if r['verdict'] == 'SAT':
        V, _ = build_set(N, c, alpha, w, refl)
        ok, why = check_order(r['order'], refl, V)
        row['order_check'] = ok; row['why'] = why
    print(json.dumps(row), flush=True)
    open(OUT, 'a').write(json.dumps(row) + '\n')
