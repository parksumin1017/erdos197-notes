"""Ladder prover v2: interval-boolean abstraction.

Parameter u; all configuration endpoints have slopes divisible by 2^K, so residues mod 2^K of named points are
determined by their constant terms. Facts used (all theorems about AP-free orders of an integer interval I):
  (Z) for h = 2^v, the orientation o_h(c) = [c < c+h] (defined when c, c+h in I) depends only on c mod 2h,
      and o_h(c+h) = not o_h(c)                      [zigzag, Lopez Lemma 1 / Kasel L23]
  (F) if c, w in I, 2c - w in I, |w - c| = h*(odd), h = 2^v, then [c < w] = o_h(c)   [flood, Lemma 2 + midpoint]
So each interval j carries booleans B[j, v, rho], rho in [0, 2^v), with o_h(c) = B[j,v,c mod h] xor (c mod 2h >= h).
Plus anchor rule, midpoint rule for named APs, transitivity (lazy). Abstract UNSAT => infeasible for all u >= u0.
"""
import itertools
from pysat.solvers import Cadical153
from ladderprover import Config, threshold

RETURN_CLAUSES = {}

def v2c(b, K):
    """2-adic valuation of a form with slope divisible by 2^K and constant b, if determined (< K)."""
    if b == 0: return None
    v = 0
    while b % 2 == 0: b //= 2; v += 1
    return v if v < K else None

def prove2(cfg, pts, K, max_iter=20000, want_u0=True, quarter=True):
    pts = sorted(set(p for p in pts if cfg.where(p) is not None))
    n = len(pts); idx = {p: i for i, p in enumerate(pts)}; S = set(pts)
    V = {}
    def nv(key): return V.setdefault(key, len(V) + 1)
    def lt(p, q):
        i, j = idx[p], idx[q]
        return nv(('o', i, j)) if i < j else -nv(('o', j, i))
    def B(j, v, c):
        h = 2**v
        if c[0] % (2 * h): return None          # residue of c mod 2h not determined
        rho = c[1] % (2 * h)
        lit = nv(('B', j, v, rho % h))
        return lit if rho < h else -lit
    cl = []; u0 = 1; st = {'anchor': 0, 'ap': 0, 'F': 0}
    W = {p: cfg.where(p) for p in pts}
    def need(p, q):
        nonlocal u0; u0 = max(u0, threshold(p, q))
    for p in pts:
        lo, hi = cfg.I[W[p]]; need(lo, p); need(p, hi)
    for p, q in zip(pts, pts[1:]): need(p, (q[0], q[1] - 1))
    for x in pts:
        for e in (0, 1):
            y = (2 * x[0], 2 * x[1] - e)
            if y in S and y != x: cl.append([lt(y, x)]); st['anchor'] += 1
    for a, c in itertools.combinations(pts, 2):
        if (a[0] + c[0]) % 2 == 0 and (a[1] + c[1]) % 2 == 0:
            b = ((a[0] + c[0]) // 2, (a[1] + c[1]) // 2)
            if b in S and b != a and b != c:
                cl.append([-lt(a, b), -lt(b, c)]); cl.append([-lt(c, b), -lt(b, a)]); st['ap'] += 1
    for c in pts:
        j = W[c]; lo, hi = cfg.I[j]
        for w in pts:
            if w == c or W[w] != j: continue
            d = (w[0] - c[0], w[1] - c[1])
            # valuation of d(u) = d0*u + d1 is determined (for all u) when v2(d1) < v2(d0) (or d0 == 0)
            if d[1] == 0: continue
            vb = 0; t = d[1]
            while t % 2 == 0: t //= 2; vb += 1
            if d[0] != 0:
                va = 0; t = d[0]
                while t % 2 == 0: t //= 2; va += 1
                if vb >= va: continue
            v = vb
            r = (2 * c[0] - w[0], 2 * c[1] - w[1])   # reflection 2c - w
            if not (lo <= r <= hi): continue
            need(lo, r); need(r, hi)
            b1 = B(j, v, c)
            if b1 is None: continue
            a1 = lt(c, w)
            if w < c:  # [c < w] = [c < 2c-w] = o_h(c) by midpoint symmetry; same literal
                pass
            cl.append([-a1, b1]); cl.append([a1, -b1]); st['F'] += 1
    # QUARTER macro (Lopez et al., Lean; corollary of Sharma 2009): in interval I, if q is in the early parity
    # (o_1(q)) and in the early quarter (o_2(q)), then q precedes every z of the late parity, provided q and z are
    # at least 4 away from both ends of I.
    st['Q'] = 0
    if quarter:
        for q in pts:
            j = W[q]; lo, hi = cfg.I[j]
            if not ((lo[0], lo[1] + 4) <= q <= (hi[0], hi[1] - 4)): continue
            b1 = B(j, 0, q); b2 = B(j, 1, q)
            if b1 is None or b2 is None: continue
            for z in pts:
                if z == q or W[z] != j: continue
                if z[0] % 2: continue
                if (z[1] - q[1]) % 2 == 0 or (q[0] % 2): continue   # need opposite parity, determined
                if not ((lo[0], lo[1] + 4) <= z <= (hi[0], hi[1] - 4)): continue
                need((lo[0], lo[1] + 4), q); need(q, (hi[0], hi[1] - 4))
                need((lo[0], lo[1] + 4), z); need(z, (hi[0], hi[1] - 4))
                cl.append([-b1, -b2, lt(q, z)]); st['Q'] += 1
    if RETURN_CLAUSES.get('on'): return cl, V, pts, W, u0
    s = Cadical153(bootstrap_with=cl)
    for i in range(n):
        for j in range(i + 1, n): nv(('o', i, j))
    for it in range(max_iter):
        if not s.solve():
            return False, st, u0
        m = set(l for l in s.get_model() if l > 0)
        out = [0] * n; bef = {}
        for i in range(n):
            for j in range(i + 1, n):
                b = V[('o', i, j)] in m; bef[(i, j)] = b
                if b: out[i] += 1
                else: out[j] += 1
        def before(i, j): return bef[(i, j)] if i < j else not bef[(j, i)]
        order = sorted(range(n), key=lambda i: -out[i]); added = 0
        for p_ in range(n):
            for r_ in range(p_ + 1, n):
                i, j = order[p_], order[r_]
                if before(j, i):
                    for k in range(n):
                        if k not in (i, j) and before(i, k) and before(k, j):
                            I_, J_, K_ = pts[i], pts[j], pts[k]
                            s.add_clause([-lt(I_, K_), -lt(K_, J_), lt(I_, J_)])
                            s.add_clause([-lt(J_, I_), -lt(I_, K_), lt(J_, K_)])
                            s.add_clause([-lt(K_, J_), -lt(J_, I_), lt(K_, I_)])
                            added += 1; break
                if added > 3 * n: break
            if added > 3 * n: break
        if added == 0:
            return True, st, u0
    raise RuntimeError('no convergence')
