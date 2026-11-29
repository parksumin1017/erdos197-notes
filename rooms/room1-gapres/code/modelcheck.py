"""Clause-level model check: take a concrete SAT instance (a genuine AP-free order with anchors 0,1 first),
build the prover's abstract clauses for the same configuration, instantiate the parameter u, and evaluate every
clause on the genuine order. Any violated clause = an unsound rule instance."""
import sys, itertools, random
import ladder2
from ladderprover import Config
from fixgad import build
from pysat.solvers import Cadical153

def concrete_order(P, seed=0):
    cl, sel = build(P); s = Cadical153(bootstrap_with=cl + [[sel[x]] for x in P])
    rng = random.Random(seed); n = len(P); idx = {x: i for i, x in enumerate(P)}
    pv = {}; c = n
    for i in range(n):
        for j in range(i + 1, n): c += 1; pv[(i, j)] = c
    vs = list(pv.values()); ass = [v if rng.random() < .5 else -v for v in rng.sample(vs, min(30, len(vs)))]
    if not s.solve(assumptions=ass):
        if not s.solve(): return None
    m = set(l for l in s.get_model() if l > 0)
    def before(x, y):
        i, j = idx[x], idx[y]
        return (pv[(i, j)] in m) if i < j else not (pv[(j, i)] in m)
    return before

def check(cfg, pts, u, before):
    ladder2.RETURN_CLAUSES['on'] = True
    cl, V, pts2, W, u0 = ladder2.prove2(cfg, pts, 0)
    ladder2.RETURN_CLAUSES['on'] = False
    ev = lambda f: f[0] * u + f[1]
    inv = {v: k for k, v in V.items()}
    # truth of B variables from the genuine order: o_h(c) for c with c, c+h in interval j
    assign = {}
    for v, key in inv.items():
        if key[0] == 'o':
            i, j = key[1], key[2]; assign[v] = before(ev(pts2[i]), ev(pts2[j]))
        else:
            _, jj, vv, rho = key; h = 2 ** vv
            lo, hi = cfg.I[jj]; L, H = ev(lo), ev(hi)
            vals = set(before(c, c + h) ^ ((c % (2 * h)) >= h) for c in range(L, H - h + 1) if c % h == rho)
            if len(vals) != 1: return f'zigzag inconsistency for B{key}: {vals}'
            assign[v] = vals.pop()
    bad = [c for c in cl if not any((assign[abs(l)] if l > 0 else not assign[abs(l)]) for l in c)]
    return u0, len(cl), len(bad), bad[:3]

if __name__ == '__main__':
    from seeds2 import rich_seeds
    for (w, r, us) in ((5, 2, (26, 30)),):
        for u in us:
            M = 8 * u + r; P = list(range(M, 2 * M + w + 1))
            before = concrete_order(P)
            if before is None: print(f'[M,2M+{w}] M={M}: concrete UNSAT, skip'); continue
            cfg = Config([((8, r), (16, 2 * r + w))])
            pts = [(a, b) for a in (8, 12, 16) for b in range(-12, 30) if cfg.where((a, b)) is not None]
            print(f'[M,2M+{w}] M={M} (u={u}) genuine order found; check ->', check(cfg, pts, u, before), flush=True)
