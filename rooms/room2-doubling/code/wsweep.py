"""Finite Theorem-D test (14R): do rotating holes alone kill every forest?

Colouring-only model: chain axes (alternating gap>=3 minority, density >= rho, prefix rules on
[1,Z]) + rotating windows W(g,s) (in the j-th minority block of team U the minority is absent on
relative positions [j*s, j*s+g) mod 1, optional phase offset ph0).
Survival of team T from block m0 to block m0+d is encoded EXACTLY: reach_v -> v in T;
reach_v -> (v in I_m0) or OR_{y,f: 2y-f=v} (reach_y & f in T), f in [1,Z]; some reach_v in
I_{m0+d}.  Edges strictly increase the value, so every supported model is a genuine orbit
(well-founded).  UNSAT  <=>  under these windows every T-forest from I_m0 dies by I_{m0+d}.
SAT returns a surviving orbit as witness.
"""
import sys, json, time
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType


def model(N, L, rho, Z, win, gap=3, ph0=0.0):
    top = [0]

    def new():
        top[0] += 1; return top[0]
    blocks = [list(range(N * 2 ** k + 1, N * 2 ** (k + 1) + 1)) for k in range(L)]
    PZ = list(range(1, Z + 1))
    y = {v: new() for v in PZ + [v for b in blocks for v in b]}
    cls = []; jj = {'Y': 0, 'X': 0}; holes = {}
    for k, blk in enumerate(blocks):
        Ut = 'Y' if k % 2 == 0 else 'X'
        mino = (lambda v: y[v]) if Ut == 'Y' else (lambda v: -y[v])
        bs = set(blk)
        for v in blk:
            for dd in range(1, gap):
                if v + dd in bs:
                    cls.append([-mino(v), -mino(v + dd)])
        kk = int(round(rho * len(blk)))
        enc = CardEnc.atleast([mino(v) for v in blk], bound=kk, top_id=top[0], encoding=EncType.seqcounter)
        top[0] = max(top[0], enc.nv); cls += enc.clauses
        if win is not None:
            g_, sw = win; phi = (ph0 + jj[Ut] * sw) % 1.0; jj[Ut] += 1
            A = N * 2 ** k; holes[k] = (round(phi, 4), g_)
            for v in blk:
                if ((v - A - 1) / A - phi) % 1.0 < g_:
                    cls.append([-mino(v)])
    lo = 2
    while lo < Z:
        sb = list(range(lo + 1, min(2 * lo, Z) + 1))
        cls.append([y[v] for v in sb]); cls.append([-y[v] for v in sb]); lo *= 2
    for par in (0, 1):
        zs = [z for z in PZ if z % 2 == par]
        cls.append([y[z] for z in zs]); cls.append([-y[z] for z in zs])
    return cls, y, blocks, top, new, holes


def survive(N, L, rho, Z, win, T, m0, d, ph0=0.0):
    cls, y, blocks, top, new, holes = model(N, L, rho, Z, win, ph0=ph0)
    mem = (lambda v: y[v]) if T == 'Y' else (lambda v: -y[v])
    span = [v for m in range(m0, m0 + d + 1) for v in blocks[m]]
    sset = set(span); first = set(blocks[m0])
    reach = {v: new() for v in span}
    for v in span:
        cls.append([-reach[v], mem(v)])
        sup = []
        if v in first:
            sup.append(None)
        for f in range(1, Z + 1):
            if (v + f) % 2 == 0:
                yv = (v + f) // 2
                if yv in sset and yv < v:
                    e = new(); cls.append([-e, reach[yv]]); cls.append([-e, mem(f)]); sup.append(e)
        if None in sup:
            continue
        cls.append([-reach[v]] + sup)
    cls.append([reach[v] for v in blocks[m0 + d]])
    S = Cadical153(bootstrap_with=cls)
    ok = S.solve()
    out = dict(verdict='SURVIVOR' if ok else 'ALL-DIE', holes=holes)
    if ok:
        m = set(l for l in S.get_model() if l > 0)
        R = sorted(v for v in span if reach[v] in m)
        # extract one orbit backwards
        end = [v for v in blocks[m0 + d] if v in set(R)][0]; path = [end]
        F = [f for f in range(1, Z + 1) if (y[f] in m) == (T == 'Y')]
        cur = end; Rs = set(R)
        while cur not in first:
            for f in F:
                if (cur + f) % 2 == 0 and (cur + f) // 2 in Rs and (cur + f) // 2 < cur:
                    cur = (cur + f) // 2; path.append(cur); break
            else:
                break
        path.reverse()
        out['orbit'] = path
        out['rel'] = [round((v - N * 2 ** next(k for k in range(L) if v <= N * 2 ** (k + 1))) / (N * 2 ** next(k for k in range(L) if v <= N * 2 ** (k + 1))) - 0.0, 3) for v in path]
        out['menu'] = F
    return out


if __name__ == '__main__':
    a = sys.argv
    N, L, rho, Z = int(a[1]), int(a[2]), float(a[3]), int(a[4])
    win = None if a[5] == 'none' else tuple(float(x) for x in a[5].split(':'))
    T, m0, d = a[6], int(a[7]), int(a[8])
    ph0 = float(a[9]) if len(a) > 9 else 0.0
    t0 = time.time()
    r = survive(N, L, rho, Z, win, T, m0, d, ph0)
    r.update(N=N, L=L, rho=rho, Z=Z, win=win, T=T, m0=m0, d=d, ph0=ph0, secs=round(time.time() - t0, 2))
    print(json.dumps(r), flush=True)
    with open('../data/wsweep.jsonl', 'a') as f:
        f.write(json.dumps(r) + '\n')
