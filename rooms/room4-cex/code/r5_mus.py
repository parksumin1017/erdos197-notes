"""r5_mus.py -- Round 5: exact minimal unsatisfiable core (MUS) of an R18-style window (r4_alt windows):
values W ∪ Pi, Pi placed first, total order (transitivity HARD), no monotone 3-AP.  Soft groups = one selector per
3-AP (both its clauses) and one selector per Pi element ("this pi precedes every window value").  MUS by
assumption core + deletion (each removal re-checked by exact SAT; result is a true MUS over the soft groups).
Reports: #APs, #Pi elements used, AP types (endpoints in Pi = 'bridge', all in W = 'window'), the moduli/residues
of the points, and the chart view (x - r)/q for the window's class.
usage: python3 r5_mus.py colouring h team window_name"""
import sys, os, json, math, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from pysat.solvers import Cadical195
from theoremC_gen import LOGS
from tc_common import rot4
import r4_alt


def windows(col, h, X):
    Xh = [v for v in range(2 ** h + 1, 2 ** (h + 1) + 1) if col[v] == X]; q = 2 ** (h - 8); out = {'seg': Xh[:280]}
    up = [v for v in range(2 ** (h + 1) - 600, 2 ** (h + 1) + 601) if col[v] == X and v > 64]
    if up:
        mid = min(range(len(up)), key=lambda i: abs(up[i] - 2 ** (h + 1))); out['seam'] = up[max(0, mid - 140): mid + 140]
    for r in range(4): out[f'sub{q}r{r % q}'] = [v for v in Xh if v % q == r % q]
    return out


def build(W, Pi):
    vals = sorted(set(W) | set(Pi)); idx = {v: i for i, v in enumerate(vals)}; n = len(vals); X = {}; top = 0
    for i in range(n):
        for j in range(i + 1, n): top += 1; X[(i, j)] = top
    bf = lambda u, v: X[(idx[u], idx[v])] if idx[u] < idx[v] else -X[(idx[v], idx[u])]
    s = Cadical195()
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                a, b, c = X[(i, j)], X[(j, k)], X[(i, k)]; s.add_clause([-a, -b, c]); s.add_clause([a, b, -c])
    groups = {}; S = set(vals)
    for b in vals:
        for d in range(1, b + 1):          # d = b allowed: endpoint 0 (chart reflector 0) [fixed round 6]
            if b - d < vals[0] or b + d > vals[-1]: break
            if b - d in S and b + d in S:
                top += 1; g = top; groups[g] = ('ap', (b - d, b, b + d))
                s.add_clause([-g, -bf(b - d, b), -bf(b, b + d)]); s.add_clause([-g, bf(b - d, b), bf(b, b + d)])
    Wset = set(W) - set(Pi)
    for p in Pi:
        top += 1; g = top; groups[g] = ('pi', p)
        for v in Wset: s.add_clause([-g, bf(p, v)])
    return s, groups


def mus(s, groups):
    assert not s.solve(assumptions=list(groups))
    core = list(s.get_core())
    for _ in range(3):                      # cheap core trimming
        if s.solve(assumptions=core): break
        nc = list(s.get_core())
        if len(nc) >= len(core): break
        core = nc
    i = 0
    while i < len(core):                    # deletion
        trial = core[:i] + core[i + 1:]
        if s.solve(assumptions=trial): i += 1
        else:
            c2 = set(s.get_core()); core = [g for g in trial if g in c2]
    return core


if __name__ == '__main__':
    kind, h, X, wname = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
    H = h + 3; col = {v: rot4(v) for v in range(1, 2 ** H + 1)} if kind == 'rot4' else r4_alt.make(kind, H)
    W = windows(col, h, X)[wname]; Pi = [v for v in range(1, 65) if col[v] == X]
    t0 = time.time(); s, groups = build(W, Pi)
    if s.solve(assumptions=list(groups)):
        print('SAT'); sys.exit()
    core = mus(s, groups)
    aps = sorted(groups[g][1] for g in core if groups[g][0] == 'ap'); pis = sorted(groups[g][1] for g in core if groups[g][0] == 'pi')
    Piset = set(Pi)
    kinds = {'bridge': sum(1 for a in aps if a[0] in Piset), 'window': sum(1 for a in aps if a[0] not in Piset)}
    pts = sorted({p for a in aps for p in a if p not in Piset})
    q = 2 ** (h - 8); r = W[0] % q if wname.startswith('sub') else None
    row = dict(exp='r5_mus', colouring=kind, h=h, team=X, window=wname, n=len(W), n_groups=len(groups),
               mus_aps=len(aps), mus_pi=pis, ap_kinds=kinds, n_points=len(pts), pt_lo=pts[0] if pts else None,
               pt_hi=pts[-1] if pts else None, residues_mod4=sorted({p % 4 for p in pts}),
               chart=[(p - r) // q for p in pts] if r is not None and q > 1 else None,
               aps=aps, secs=round(time.time() - t0, 1))
    print(json.dumps({k: v for k, v in row.items() if k not in ('aps', 'chart')}))
    open(os.path.join(LOGS, 'r5_mus.jsonl'), 'a').write(json.dumps(row) + '\n')
