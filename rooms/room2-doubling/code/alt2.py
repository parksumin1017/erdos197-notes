"""Stage 1: alternation two-block gadget (no budgets).

Values (N, 4N]: Bm = (N, 2N], Bp = (2N, 4N].  Team Y: gap>=3 minority in Bm with
|Y cap Bm| >= k; majority in Bp, where X cap Bp is gap>=3 with |X cap Bp| >= kx.
(Optionally a third block Bq = (4N, 8N] with Y again minority: pattern 'mMm' for Y.)
Both teams: prefix anchors (fixed values <= N) preceding every window value of the team
(PIN-Omega-k), monotone-3-AP-free order (full transitivity, AP clauses guarded by colour).
UNSAT  =>  no valid pair with these early elements realises this ownership pattern at
this scale with these minority sizes.
"""
import json, sys, time, functools, argparse
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType


def build(N, PY, PX, pat, kmin, gap=3, extra=None, Zfree=0):
    blocks = []
    lo = N
    for c in pat:
        blocks.append((list(range(lo + 1, 2 * lo + 1)), c))
        lo *= 2
    W = [v for b, _ in blocks for v in b]
    top = [0]

    def new():
        top[0] += 1
        return top[0]
    PZ = [z for z in range(1, Zfree + 1) if z not in PY and z not in PX]
    y = {v: new() for v in W + PZ}       # True = Y
    cls = []
    teams = {}
    for T, P in (('Y', PY), ('X', PX)):
        U = sorted(set(P) | set(PZ)) + W
        idx = {v: i for i, v in enumerate(U)}
        o = {}
        n = len(U)
        for i in range(n):
            for j in range(i + 1, n):
                o[(i, j)] = new()

        def lit(u, w, idx=idx, o=o):
            i, j = idx[u], idx[w]
            return o[(i, j)] if i < j else -o[(j, i)]
        for i in range(n):
            for j in range(i + 1, n):
                for k in range(j + 1, n):
                    a, b, c = o[(i, j)], o[(j, k)], o[(i, k)]
                    cls += [[-a, -b, c], [a, b, -c]]
        Pset = set(P)

        def g(v, T=T, Pset=Pset):
            if v in Pset:
                return None
            return -y[v] if T == 'Y' else y[v]
        for p in sorted(set(P) | set(PZ)):
            for w in W:
                cls.append([lit(p, w)])
        Us = set(U)
        for b in U:
            for d in range(1, b):
                a, c = b - d, b + d
                if a in Us and c in Us:
                    gg = [x for x in (g(a), g(b), g(c)) if x is not None]
                    cls.append(gg + [-lit(a, b), -lit(b, c)])
                    cls.append(gg + [lit(a, b), lit(b, c)])
        teams[T] = (lit, g, U)
    # ownership pattern: 'm' = Y is gap-minority (>= kmin*len), 'M' = X is gap-minority
    for (blk, c), km in zip(blocks, kmin):
        mino = (lambda v: y[v]) if c == 'm' else (lambda v: -y[v])
        bs = set(blk)
        for v in blk:
            for d in range(1, gap):
                if v + d in bs:
                    cls.append([-mino(v), -mino(v + d)])
        if km > 0:
            enc = CardEnc.atleast([mino(v) for v in blk], bound=km, top_id=top[0], encoding=EncType.seqcounter)
            top[0] = max(top[0], enc.nv); cls += enc.clauses
    # Case-2 split on the small dyadic blocks of the prefix: both colours present
    if Zfree:
        lo = 2
        while lo < Zfree:
            sb = [v for v in range(lo + 1, min(2 * lo, Zfree) + 1)]
            ys = [y[v] if v in y else None for v in sb]
            fixedY = any(v in PY for v in sb); fixedX = any(v in PX for v in sb)
            free = [y[v] for v in sb if v in y]
            if not fixedY: cls.append(free)
            if not fixedX: cls.append([-l for l in free])
            lo *= 2
    if getattr(build, 'parity', False) and PZ:
        for par in (0, 1):
            zs = [z for z in PZ if z % 2 == par]
            cls.append([y[z] for z in zs])      # Y has this parity in prefix
            cls.append([-y[z] for z in zs])     # X has this parity in prefix
    build.PZ = PZ
    return cls, y, teams, blocks, W, top


def audit(model, y, teams, blocks, W, PY, PX, kmin, gap=3):
    m = set(l for l in model if l > 0)
    Y = set(v for v in W if y[v] in m)
    X = set(W) - Y
    for (blk, c), km in zip(blocks, kmin):
        mino = sorted(v for v in blk if (v in Y) == (c == 'm'))
        if len(mino) < km or any(b - a < gap for a, b in zip(mino, mino[1:])):
            return False, 'pattern'
    orders = {}
    for T, P, S in (('Y', PY, Y), ('X', PX, X)):
        lit = teams[T][0]

        def before(u, w):
            l_ = lit(u, w)
            return (l_ in m) if l_ > 0 else (-l_ not in m)
        U = sorted(P) + sorted(S)
        ordr = sorted(U, key=functools.cmp_to_key(lambda u, w: -1 if before(u, w) else 1))
        pos = {v: i for i, v in enumerate(ordr)}
        if any(pos[p] >= len(P) for p in P):
            return False, 'anchor'
        Ss = set(U)
        for b in Ss:
            for d in range(1, b):
                a, c = b - d, b + d
                if a in Ss and c in Ss and (pos[a] < pos[b] < pos[c] or pos[c] < pos[b] < pos[a]):
                    return False, 'AP'
        orders[T] = ordr
    return True, (sorted(Y), orders)


def run(N, PY, PX, pat, kmin, out=None, Zfree=0):
    t0 = time.time()
    cls, y, teams, blocks, W, top = build(N, PY, PX, pat, kmin, Zfree=Zfree)
    s = Cadical153(bootstrap_with=cls)
    ok = s.solve()
    row = dict(N=N, Z=Zfree, PY=PY, PX=PX, pat=pat, kmin=kmin, cap=[ -(-len(b) // 3) for b, _ in blocks],
               verdict='SAT' if ok else 'UNSAT', secs=round(time.time() - t0, 1))
    if ok:
        mm = set(l for l in s.get_model() if l > 0)
        PY2 = list(PY) + [z for z in build.PZ if y[z] in mm]
        PX2 = list(PX) + [z for z in build.PZ if y[z] not in mm]
        row['prefY'] = PY2
        a, info = audit(s.get_model(), y, teams, blocks, W, PY2, PX2, kmin)
        row['audit'] = a
        if a:
            row['Y'] = info[0]
    s.delete()
    print(json.dumps({k: v for k, v in row.items() if k != 'Y'}), flush=True)
    if out:
        with open(out, 'a') as f:
            f.write(json.dumps(row) + '\n')
    return row
