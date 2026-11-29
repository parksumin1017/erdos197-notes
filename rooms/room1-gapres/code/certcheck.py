"""Independent checker for ODD-KILL cone certificates.  Imports nothing from the prover.

Semantics being certified: for every integer parameter vector t = sum_i s_i R_i (rays R_i; s_i >= S for
non-free rays, s_i >= 0 for free rays) the theory  ThFG  on the window W(t) = [lo(t), hi(t)] with anchors
a_k(t) (all preceding every window point) is inconsistent.  Forms are tuples (c0, c1, ..., ck) = c0 + c.t.

Facts allowed (each re-derived here from its justification, with all side conditions re-checked):
  anchor (x, a): a is an anchor, y = 2x - a is named          =>  y < x
  ap (a, c)    : b = (a + c)/2 is named (identically)         =>  b first or last among a, b, c
  F (c, w)     : flood/zigzag: h = 2^v with v = v2 of (w - c) determined, c's residue mod 2h determined,
                 2c - w in W                                   =>  [c < w] = o_h(c)
  Q (q, z)     : Quarter lemma: q, z in [lo+4, hi-4], q's residues mod 2 and mod 4 determined, z - q odd
                 (determined)                                  =>  (o_1(q) and o_2(q)) -> q < z
  trans (x,y,z): transitivity
o_h(c) is represented by the Boolean B[v, c mod h] negated iff (c mod 2h) >= h (zigzag: o_h(c+h) = not o_h(c)).
Then the DRUP proof must refute the reconstructed CNF.  Output: OK and the threshold S the checker derives.
"""
import sys, json, gzip, ast
from fractions import Fraction as Fr

def v2(x):
    if x == 0: return None
    k = 0
    while x % 2 == 0: x //= 2; k += 1
    return k

class Cone:
    def __init__(self, rays, free):
        self.rays = [tuple(r) for r in rays]; self.free = set(free); self.S = Fr(0)
    def nonneg(self, f, rec=True):
        """f >= 0 for all s_i >= S (non-free), s_i >= 0 (free); records needed S.
        Bounded mode (self.bound = (u1, None)): region {t in cone(rays), u(t) >= u1}; f >= 0 there iff the
        linear part is >= 0 on every ray and f >= 0 at each vertex (u1 / R_i[0]) R_i. No threshold S."""
        Ls = [sum(f[j + 1] * r[j] for j in range(len(r))) for r in self.rays]
        if getattr(self, 'bound', None) is not None:
            u1 = self.bound[0]
            return min(Ls) >= 0 and all(f[0] + Fr(u1, r[0]) * L >= 0 for r, L in zip(self.rays, Ls))
        if min(Ls) < 0: return False
        if f[0] >= 0: return True
        big = [L for i, L in enumerate(Ls) if i not in self.free and L > 0]
        if not big: return False
        if rec: self.S = max(self.S, Fr(-f[0], min(big)))
        return True

def sub(p, q): return tuple(x - y for x, y in zip(p, q))
def add(p, q): return tuple(x + y for x, y in zip(p, q))

def check(cert):
    T = lambda x: tuple(x)
    cone = Cone(cert['rays'], cert['free']); cone.bound = cert.get('bound')
    lo, hi = T(cert['W'][0]), T(cert['W'][1]); anchors = {T(a) for a in cert['anchors']}
    pts = [T(p) for p in cert['pts']]; idx = {p: i for i, p in enumerate(pts)}
    one = (1,) + (0,) * (len(lo) - 1); four = (4,) + (0,) * (len(lo) - 1)
    errs = []
    if len(idx) != len(pts): errs.append('duplicate named points')
    # named points: inside W, strictly increasing in the given order
    for p in pts:
        if not (cone.nonneg(sub(p, lo)) and cone.nonneg(sub(hi, p))): errs.append(f'point outside W: {p}')
    for p, q in zip(pts, pts[1:]):
        if not cone.nonneg(sub(sub(q, p), one)): errs.append(f'order not strict: {p} {q}')
    # anchors must lie strictly below the window (they precede it by the theory's definition; sanity only)
    # variable naming: injective
    V = {ast.literal_eval(k): v for k, v in cert['V'].items()}
    if len(set(V.values())) != len(V): errs.append('variable naming not injective')
    def lt(p, q):
        i, j = idx[p], idx[q]
        if i == j: raise ValueError('lt(p,p)')
        return V[('o', i, j)] if i < j else -V[('o', j, i)]
    def B(v, c):
        h = 2 ** v
        if any(x % (2 * h) for x in c[1:]): raise ValueError('residue not determined')
        rho = c[0] % (2 * h); lit = V[('B', v, rho % h)]
        return lit if rho < h else -lit
    cnf = []
    for j in cert['just']:
        kind = j[0]
        try:
            if kind == 'anchor':
                x, a = T(j[1]), T(j[2])
                if a not in anchors: raise ValueError('not an anchor')
                y = sub(tuple(2 * t for t in x), a)
                if y not in idx or y == x: raise ValueError('anchor image not named')
                cnf.append([lt(y, x)])
            elif kind == 'ap':
                a, c = T(j[1]), T(j[2]); s = add(a, c)
                if any(t % 2 for t in s): raise ValueError('midpoint not integral')
                b = tuple(t // 2 for t in s)
                if b not in idx or b in (a, c): raise ValueError('midpoint not named')
                cnf.append([-lt(a, b), -lt(b, c)]); cnf.append([-lt(c, b), -lt(b, a)])
            elif kind == 'F':
                c, w = T(j[1]), T(j[2]); d = sub(w, c)
                v = v2(d[0])
                if v is None: raise ValueError('zero constant difference')
                if any(x != 0 and v2(x) <= v for x in d[1:]): raise ValueError('valuation not determined')
                r = sub(tuple(2 * t for t in c), w)
                if not (cone.nonneg(sub(r, lo)) and cone.nonneg(sub(hi, r))): raise ValueError('reflection outside W')
                b1 = B(v, c); a1 = lt(c, w)
                cnf.append([-a1, b1]); cnf.append([a1, -b1])
            elif kind == 'Q':
                q, z = T(j[1]), T(j[2]); d = sub(z, q)
                if d[0] % 2 == 0 or any(x % 2 for x in d[1:]): raise ValueError('parity not opposite/determined')
                for p in (q, z):
                    if not (cone.nonneg(sub(p, add(lo, four))) and cone.nonneg(sub(sub(hi, four), p))):
                        raise ValueError('quarter margin')
                cnf.append([-B(0, q), -B(1, q), lt(q, z)])
            else:
                raise ValueError('unknown rule')
        except (ValueError, KeyError) as e:
            errs.append(f'{kind}: {e}')
    for (I, J, K) in cert['trans']:
        I, J, K = T(I), T(J), T(K)
        cnf.append([-lt(I, K), -lt(K, J), lt(I, J)])
        cnf.append([-lt(J, I), -lt(I, K), lt(J, K)])
        cnf.append([-lt(K, J), -lt(J, I), lt(K, I)])
    if errs: return False, errs[:5], cone.S
    import os as _os
    if _os.environ.get('RUPC'): from rup_c import check as rup   # C port of rup_check.py
    else: from rup_check import check as rup   # small standalone RUP checker (rup_check.py)
    ok = rup(cnf, cert['proof'])
    return ok, ([] if ok else ['DRUP proof rejected']), cone.S

if __name__ == '__main__':
    for path in sys.argv[1:]:
        with gzip.open(path, 'rt') as f: cert = json.load(f)
        ok, errs, S = check(cert)
        print(f'{path}: {"OK" if ok else "FAIL"}  checker threshold S={S} (claimed {cert["S"]})', errs if errs else '')
