"""Ladder-abstraction prover (parametric gadgets for all large u).

Points are affine forms p(u) = a*u + b (integers a, b), compared for large u lexicographically.
Configuration P(u) = union of intervals [lo_j(u), hi_j(u)] (affine endpoints), anchors 0, 1 listed first.
Abstract system on a finite set of named points (all inside P(u) for large u):
  * order variables + transitivity (lazy),
  * anchor rule: x, 2x-e named => 2x-e before x,
  * midpoint rule for named triples forming an AP identically in u,
  * ZIGZAG macro (Kasel Lemma 23 / Lopez Lemma 1): x, y in the same interval I, y - x = 2g*k(u) with k(u) >= 0
    integer-valued, x+g, y+g named and in I  =>  (x < x+g) <-> (y < y+g),
  * FLOOD macro (Lemma 2): c, c+h, c+e named, e = h(2k(u)+1), c-e, c+e in I (same interval)
    => (c < c+e) <-> (c < c+h).
Both macros are theorems about AP-free orders of an integer interval, so every genuine order restricts to a
model: abstract UNSAT => the gadget is infeasible for all large u (in the residue class encoded in u).
"""
from pysat.solvers import Cadical153
import itertools

def cmp(p, q):
    return (p > q) - (p < q)  # tuples (a,b) compare lexicographically = eventual order

def add(p, q): return (p[0] + q[0], p[1] + q[1])
def sub(p, q): return (p[0] - q[0], p[1] - q[1])
def mul(c, p): return (c * p[0], c * p[1])

class Config:
    def __init__(self, intervals):
        self.I = [tuple(iv) for iv in intervals]  # list of (lo, hi) affine
    def where(self, p):
        for j, (lo, hi) in enumerate(self.I):
            if lo <= p <= hi: return j
        return None

def eventually_nonneg_int(p, d):
    """p/d is an affine form with integer coefficients and eventually >= 0."""
    if p[0] % d or p[1] % d: return None
    k = (p[0] // d, p[1] // d)
    return k if k >= (0, 0) else None

def build_points(cfg, seeds, rounds=2, cap=400, shifts=(1, 2)):
    pts = set(p for p in seeds if cfg.where(p) is not None)
    for _ in range(rounds):
        new = set()
        L = sorted(pts)
        for x in L:
            for e in (0, 1):
                y = (2 * x[0], 2 * x[1] - e)
                if cfg.where(y) is not None: new.add(y)
            for g in shifts:
                for s in (g, -g):
                    y = (x[0], x[1] + s)
                    if cfg.where(y) is not None: new.add(y)
        for x, y in itertools.combinations(L, 2):
            for z in ((2 * x[0] - y[0], 2 * x[1] - y[1]), (2 * y[0] - x[0], 2 * y[1] - x[1])):
                if cfg.where(z) is not None: new.add(z)
            if (x[0] + y[0]) % 2 == 0 and (x[1] + y[1]) % 2 == 0:
                z = ((x[0] + y[0]) // 2, (x[1] + y[1]) // 2)
                if cfg.where(z) is not None: new.add(z)
        pts |= new
        if len(pts) > cap: break
    return sorted(pts)

def prove(cfg, pts, gs=(1, 2, 4, 8), hs=(1, 2, 4), verbose=False, max_iter=5000):
    pts = sorted(set(pts)); n = len(pts); idx = {p: i for i, p in enumerate(pts)}
    V = {}
    def var(i, j): return V.setdefault((i, j), len(V) + 1)
    def lt(p, q):
        i, j = idx[p], idx[q]
        return var(i, j) if i < j else -var(j, i)
    cl = []; stats = {'anchor': 0, 'ap': 0, 'zig': 0, 'flood': 0}
    S = set(pts)
    for x in pts:
        for e in (0, 1):
            y = (2 * x[0], 2 * x[1] - e)
            if y in S and y != x: cl.append([lt(y, x)]); stats['anchor'] += 1
    for a, c in itertools.combinations(pts, 2):
        if (a[0] + c[0]) % 2 == 0 and (a[1] + c[1]) % 2 == 0:
            b = ((a[0] + c[0]) // 2, (a[1] + c[1]) // 2)
            if b in S and b != a and b != c:
                cl.append([-lt(a, b), -lt(b, c)]); cl.append([-lt(c, b), -lt(b, a)]); stats['ap'] += 1
    W = {p: cfg.where(p) for p in pts}
    for g in gs:
        G = (0, g)
        for x in pts:
            xg = add(x, G)
            if xg not in S or W[xg] != W[x]: continue
            for y in pts:
                if y <= x: continue
                yg = add(y, G)
                if yg not in S or W[y] != W[x] or W[yg] != W[x]: continue
                if eventually_nonneg_int(sub(y, x), 2 * g) is None: continue
                a1, b1 = lt(x, xg), lt(y, yg)
                cl.append([-a1, b1]); cl.append([a1, -b1]); stats['zig'] += 1
    for h in hs:
        H = (0, h)
        for c in pts:
            ch = add(c, H)
            if ch not in S or W[ch] != W[c]: continue
            for ce in pts:
                if ce <= ch: continue
                e = sub(ce, c)
                k2 = eventually_nonneg_int(sub(e, H), 2 * h)
                if k2 is None: continue
                cme = sub(c, e)
                if cfg.where(cme) != W[c] or W[ce] != W[c]: continue
                a1, b1 = lt(c, ce), lt(c, ch)
                cl.append([-a1, b1]); cl.append([a1, -b1]); stats['flood'] += 1
    for i in range(n):
        for j in range(i + 1, n): var(i, j)
    s = Cadical153(bootstrap_with=cl)
    for it in range(max_iter):
        if not s.solve():
            return False, stats, it
        m = set(l for l in s.get_model() if l > 0)
        out = [0] * n; before = {}
        for (i, j), v in V.items():
            b = v in m; before[(i, j)] = b
            if b: out[i] += 1
            else: out[j] += 1
        order = sorted(range(n), key=lambda i: -out[i])
        def bef(i, j): return before[(i, j)] if i < j else not before[(j, i)]
        added = 0
        for p_ in range(n):
            for r_ in range(p_ + 1, n):
                i, j = order[p_], order[r_]
                if bef(j, i):
                    for k in range(n):
                        if k not in (i, j) and bef(i, k) and bef(k, j):
                            ii, jj, kk = pts[i], pts[j], pts[k]
                            s.add_clause([-lt(ii, kk), -lt(kk, jj), lt(ii, jj)])
                            s.add_clause([-lt(jj, ii), -lt(ii, kk), lt(jj, kk)])
                            s.add_clause([-lt(kk, jj), -lt(jj, ii), lt(kk, ii)])
                            added += 1; break
                if added > 3 * n: break
            if added > 3 * n: break
        if added == 0:
            return True, stats, it
    raise RuntimeError('no convergence')

def threshold(p, q):
    """least integer u0 >= 1 such that p(u) <= q(u) for all u >= u0 (requires p <= q lexicographically)."""
    a, b = q[0] - p[0], q[1] - p[1]
    if a == 0:
        assert b >= 0; return 1
    assert a > 0
    return max(1, -((b) // a) if b < 0 else 1) if b >= 0 else max(1, -(-(-b) // a))

def u0_of(cfg, pts, gs=(1, 2, 4, 8)):
    """Validity threshold: for u >= u0 every named point lies in its interval, named points keep their
    (strict) relative order, and every flood reflection point c-e lies in the same interval."""
    pts = sorted(set(pts)); u0 = 1
    def need(p, q, strict=False):
        nonlocal u0
        if strict: q = (q[0], q[1] - 1)
        u0 = max(u0, threshold(p, q))
    for p in pts:
        j = cfg.where(p); lo, hi = cfg.I[j]
        need(lo, p); need(p, hi)
    for p, q in zip(pts, pts[1:]):
        need(p, q, strict=True)
    S = set(pts)
    for h in (1, 2, 4):
        for c in pts:
            for ce in pts:
                if ce <= c: continue
                e = sub(ce, c); cme = sub(c, e); j = cfg.where(cme)
                if j is not None and j == cfg.where(c):
                    lo, hi = cfg.I[j]; need(lo, cme)
    return u0
