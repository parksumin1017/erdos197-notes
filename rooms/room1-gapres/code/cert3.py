"""Ladder prover v3: several parameters, cone regions, general anchors, one window interval.

Parameters t = (t1, ..., tk). Region: t = sum_i s_i * R_i with s_i >= 0 (rays R_i, integer vectors),
'large' meaning every s_i >= S (we compute the needed S). A form is (c0, c1..ck): value c0 + c.t.
Facts used for a single window interval W = [lo, hi] (forms) and anchors a_1..a_m (forms) that precede every
point of W:
  anchor rule  : x, y = 2x - a named in W  =>  y < x
  midpoint rule: named APs (identically)
  zigzag/flood : as in ladder2 (booleans B[v, rho] for orientation o_{2^v}), used only when the residue of c
                 mod 2^{v+1} is determined (all slopes divisible by 2^{v+1}) and v2(w - c) is determined
  quarter      : as in ladder2.
A comparison p <= q is accepted only if (q - p) is >= 0 on every ray (linear part) and, where the linear part
vanishes on a ray, the constant part is >= 0; the threshold S then follows from the constants.
Abstract UNSAT => for all integer parameter vectors in the region with every s_i >= S, the theory is inconsistent.
(Residues: the caller substitutes t_i = 2^K t_i' + r_i so that slopes are divisible by 2^K.)
"""
import itertools
from fractions import Fraction as Fr
from pysat.solvers import Cadical153

class Region:
    def __init__(self, rays, free=()):
        self.rays = [tuple(r) for r in rays]
        self.free = set(free)   # indices of rays whose coefficient may be any s >= 0 (not necessarily large)
    def lin(self, f, r):
        return sum(f[i + 1] * r[i] for i in range(len(r)))
    def sign_ge(self, f):
        """True if f >= 0 eventually on the region (all s_i large); returns (ok, threshold contribution)."""
        vals = [self.lin(f, r) for r in self.rays]
        if any(v < 0 for v in vals): return False, None
        if f[0] >= 0: return True, 0
        big = [v for i, v in enumerate(vals) if i not in self.free]
        if all(v == 0 for v in big): return False, None
        # need sum s_i*vals_i >= -c0 ; large rays have s_i >= S, free rays s_i >= 0
        mp = min(v for v in big if v > 0)
        return True, Fr(-f[0], mp)

def sub(p, q): return tuple(a - b for a, b in zip(p, q))
def add(p, q): return tuple(a + b for a, b in zip(p, q))
def smul(c, p): return tuple(c * a for a in p)

RET3 = {}

def v2int(x):
    if x == 0: return None
    v = 0
    while x % 2 == 0: x //= 2; v += 1
    return v

def prove3(region, W, anchors, pts, max_iter=20000, record=None):
    lo, hi = W
    S = [Fr(0)]
    def le(p, q, record=True):
        ok, th = region.sign_ge(sub(q, p))
        if ok and record: S[0] = max(S[0], th)
        return ok
    def inW(p, record=True):
        return le(lo, p, record) and le(p, hi, record)
    pts = sorted(set(p for p in pts if inW(p, record=False)))
    # keep only points strictly ordered w.r.t. each other on the region (distinctness for large s)
    # sort by evaluation at a generic interior point
    gen = [sum(r[i] for r in region.rays) for i in range(len(region.rays[0]))]
    val = lambda f: f[0] * 0 + sum(f[i + 1] * gen[i] for i in range(len(gen))) * 10**6 + f[0]
    pts.sort(key=val)
    import ladder3 as _l3
    one_ = (1,) + (0,) * (len(pts[0]) - 1) if pts else None
    if _l3.SMART['on'] and pts:
        S0 = set(pts); pri = []
        for x in pts:
            for a in anchors:
                y = sub(tuple(2 * t for t in x), a)
                if y in S0: pri += [x, y]
        order = list(dict.fromkeys(pri + pts))
        kept = []
        for p in order:
            if all(le(q, sub(p, one_), record=False) or le(p, sub(q, one_), record=False) for q in kept):
                kept.append(p)
        kept.sort(key=val)
        pts = kept
    else:
        clean = []
        for p in pts:
            if clean and not (le(clean[-1], sub(p, (1,) + (0,) * (len(p) - 1)), record=False)):
                continue  # not eventually strictly above previous: drop
            clean.append(p)
        pts = clean
    for p in pts: inW(p)
    for a, b in zip(pts, pts[1:]): le(a, sub(b, (1,) + (0,) * (len(b) - 1)))
    n = len(pts); idx = {p: i for i, p in enumerate(pts)}; Sset = set(pts)
    V = {}
    def nv(k): return V.setdefault(k, len(V) + 1)
    def lt(p, q):
        i, j = idx[p], idx[q]
        return nv(('o', i, j)) if i < j else -nv(('o', j, i))
    def B(v, c):
        h = 2**v
        if any(ci % (2 * h) for ci in c[1:]): return None
        rho = c[0] % (2 * h); lit = nv(('B', v, rho % h))
        return lit if rho < h else -lit
    cl = []; st = {'anchor': 0, 'ap': 0, 'F': 0, 'Q': 0}
    for x in pts:
        for a in anchors:
            y = sub(smul(2, x), a)
            if y in Sset and y != x:
                cl.append([lt(y, x)]); st['anchor'] += 1
                if record is not None: record['just'].append(('anchor', x, a))
    for a, c in itertools.combinations(pts, 2):
        sm = add(a, c)
        if all(t % 2 == 0 for t in sm):
            b = tuple(t // 2 for t in sm)
            if b in Sset and b != a and b != c:
                cl.append([-lt(a, b), -lt(b, c)]); cl.append([-lt(c, b), -lt(b, a)]); st['ap'] += 1
                if record is not None: record['just'].append(('ap', a, c))
    for c in pts:
        for w in pts:
            if w == c: continue
            d = sub(w, c)
            if d[0] == 0: continue
            vb = v2int(d[0])
            if any(di != 0 and (v2int(di) is not None and v2int(di) <= vb) for di in d[1:]): continue
            r = sub(smul(2, c), w)
            if not inW(r, record=False): continue
            inW(r)
            b1 = B(vb, c)
            if b1 is None: continue
            a1 = lt(c, w); cl.append([-a1, b1]); cl.append([a1, -b1]); st['F'] += 1
            if record is not None: record['just'].append(('F', c, w))
    four = (4,) + (0,) * (len(lo) - 1)
    for qv in pts:
        if not (le(add(lo, four), qv, False) and le(qv, sub(hi, four), False)): continue
        b1 = B(0, qv); b2 = B(1, qv)
        if b1 is None or b2 is None: continue
        for z in pts:
            if z == qv: continue
            d = sub(z, qv)
            if any(di % 2 for di in d[1:]) or d[0] % 2 == 0: continue
            if not (le(add(lo, four), z, False) and le(z, sub(hi, four), False)): continue
            le(add(lo, four), qv); le(qv, sub(hi, four)); le(add(lo, four), z); le(z, sub(hi, four))
            cl.append([-b1, -b2, lt(qv, z)]); st['Q'] += 1
            if record is not None: record['just'].append(('Q', qv, z))
    for i in range(n):
        for j in range(i + 1, n): nv(('o', i, j))
    if RET3.get('on'): return cl, V, pts
    if record is not None: record['V'] = {str(k): v for k, v in V.items()}
    s = Cadical153(bootstrap_with=cl, with_proof=(record is not None))
    for it in range(max_iter):
        if not s.solve():
            if record is not None:
                record['pts'] = pts; record['proof'] = s.get_proof(); record['S'] = S[0]
            return False, st, S[0], n
        m = set(l for l in s.get_model() if l > 0)
        out = [0] * n; bef = {}
        for i in range(n):
            for j in range(i + 1, n):
                b = V[('o', i, j)] in m; bef[(i, j)] = b
                if b: out[i] += 1
                else: out[j] += 1
        def before(i, j): return bef[(i, j)] if i < j else not bef[(j, i)]
        order = sorted(range(n), key=lambda i: -out[i]); added = 0
        for x in range(n):
            for y in range(x + 1, n):
                i, j = order[x], order[y]
                if before(j, i):
                    for k in range(n):
                        if k not in (i, j) and before(i, k) and before(k, j):
                            I_, J_, K_ = pts[i], pts[j], pts[k]
                            if record is not None: record['trans'].append((I_, J_, K_))
                            s.add_clause([-lt(I_, K_), -lt(K_, J_), lt(I_, J_)])
                            s.add_clause([-lt(J_, I_), -lt(I_, K_), lt(J_, K_)])
                            s.add_clause([-lt(K_, J_), -lt(J_, I_), lt(K_, I_)])
                            added += 1; break
                if added > 3 * n: break
            if added > 3 * n: break
        if added == 0: return True, st, S[0], n
    raise RuntimeError('no convergence')
