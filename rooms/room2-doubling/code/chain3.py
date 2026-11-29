"""Invariant (1): multi-octave alternating chain with lazy transitivity.

Blocks I_0..I_{L-1}, I_k = (N 2^k, N 2^{k+1}].  Ownership alternates: Y is the gap>=3
minority (>= rho*|I_k|) on even k (pattern 'm'), X is on odd k.  Free-coloured prefix
[1,Z]: both colours in each small dyadic block and both parities in each team (sound: see
notes).  Prefix values precede every window value of their team (PIN-Omega-k).  Per-team
monotone-3-AP-free total order; transitivity added lazily (unguarded 3-cycle clauses are
valid for any total order, so the encoding stays complete; UNSAT is sound).
"""
import json, sys, time
import numpy as np
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType


class Chain:
    def __init__(s, N, L, rho, Z, start='m', gap=3, free=0):
        s.N, s.L, s.rho, s.Z = N, L, rho, Z
        s.blocks = [list(range(N * 2 ** k + 1, N * 2 ** (k + 1) + 1)) for k in range(L + free)]
        s.pat = [('m' if (k % 2 == 0) == (start == 'm') else 'M') for k in range(L)] + ['F'] * free
        W = [v for b in s.blocks for v in b]
        s.W = W
        PZ = list(range(1, Z + 1))
        s.PZ = PZ
        s.top = 0
        s.y = {v: s.new() for v in PZ + W}
        s.cls = []
        s.U = sorted(PZ + W)
        s.idx = {v: i for i, v in enumerate(s.U)}
        n = len(s.U)
        s.o = {}
        for T in 'YX':
            base = s.top
            s.o[T] = base
            s.top += n * n          # dense index block (only i<j used)
        for T in 'YX':
            mem = s.memf(T)
            for p in PZ:
                for w in W:
                    s.cls.append([s.lit(T, p, w)])
            Us = set(s.U)
            for b in s.U:
                for d in range(1, b):
                    a, c = b - d, b + d
                    if a in Us and c in Us:
                        g = [-mem(a), -mem(b), -mem(c)]
                        s.cls.append(g + [-s.lit(T, a, b), -s.lit(T, b, c)])
                        s.cls.append(g + [s.lit(T, a, b), s.lit(T, b, c)])
        for blk, pc in zip(s.blocks, s.pat):
            if pc == 'F':
                continue
            mino = (lambda v: s.y[v]) if pc == 'm' else (lambda v: -s.y[v])
            bs = set(blk)
            for v in blk:
                for d in range(1, gap):
                    if v + d in bs:
                        s.cls.append([-mino(v), -mino(v + d)])
            k = int(round(rho * len(blk)))
            if k:
                enc = CardEnc.atleast([mino(v) for v in blk], bound=k, top_id=s.top, encoding=EncType.seqcounter)
                s.top = max(s.top, enc.nv); s.cls += enc.clauses
        lo = 2
        while lo < Z:
            sb = list(range(lo + 1, min(2 * lo, Z) + 1))
            s.cls.append([s.y[v] for v in sb]); s.cls.append([-s.y[v] for v in sb])
            lo *= 2
        for par in (0, 1):
            zs = [z for z in PZ if z % 2 == par]
            s.cls.append([s.y[z] for z in zs]); s.cls.append([-s.y[z] for z in zs])
        s.solver = Cadical153(bootstrap_with=s.cls)
        s.ntrans = 0

    def new(s):
        s.top += 1
        return s.top

    def memf(s, T):
        return (lambda v: s.y[v]) if T == 'Y' else (lambda v: -s.y[v])

    def var(s, T, i, j):            # i < j
        return s.o[T] + i * len(s.U) + j + 1

    def lit(s, T, u, w):
        i, j = s.idx[u], s.idx[w]
        return s.var(T, i, j) if i < j else -s.var(T, j, i)

    def solve(s, assumptions=(), maxit=5000):
        for it in range(maxit):
            if not s.solver.solve(assumptions=list(assumptions)):
                return False
            m = s.solver.get_model()
            ms = np.zeros(len(m) + 2, dtype=bool)
            pos = np.array([l for l in m if l > 0])
            ms[pos] = True
            s.model = ms
            added = 0
            for T in 'YX':
                memb = [v for v in s.U if (ms[s.y[v]] if T == 'Y' else not ms[s.y[v]])]
                ii = np.array([s.idx[v] for v in memb])
                n = len(ii)
                A = np.zeros((n, n), dtype=bool)
                for a in range(n):
                    for b in range(a + 1, n):
                        if ms[s.var(T, int(ii[a]), int(ii[b]))]:
                            A[a, b] = True
                        else:
                            A[b, a] = True
                Ai = A.astype(np.int32)
                P2 = (Ai @ Ai) > 0
                bad = np.argwhere(P2 & A.T)        # i->j->k and k->i
                if len(bad) == 0:
                    continue
                cnt = 0
                for (a, c) in bad[:40000]:
                    js = np.nonzero(A[a] & A[:, c])[0]
                    b = js[0]
                    ia, ib, ic = sorted((int(ii[a]), int(ii[b]), int(ii[c])))
                    x, y_, z = s.var(T, ia, ib), s.var(T, ib, ic), s.var(T, ia, ic)
                    s.solver.add_clause([-x, -y_, z]); s.solver.add_clause([x, y_, -z])
                    cnt += 1
                added += cnt
            s.ntrans += added
            print("  it", it, "added", added, flush=True, file=sys.stderr)
            if added == 0:
                return True
        raise RuntimeError('lazy loop did not converge')

    def colouring(s):
        return {v: bool(s.model[s.y[v]]) for v in s.PZ + s.W}

    def order(s, T):
        ms = s.model
        memb = [v for v in s.U if (ms[s.y[v]] if T == 'Y' else not ms[s.y[v]])]
        import functools

        def cmp(u, w):
            l = s.lit(T, u, w)
            b = ms[abs(l)] if l > 0 else not ms[abs(l)]
            return -1 if b else 1
        return sorted(memb, key=functools.cmp_to_key(cmp))


def audit(ch):
    col = ch.colouring()
    for blk, pc in zip(ch.blocks, ch.pat):
        if pc == 'F':
            continue
        mino = sorted(v for v in blk if col[v] == (pc == 'm'))
        if len(mino) < round(ch.rho * len(blk)) or any(b - a < 3 for a, b in zip(mino, mino[1:])):
            return False, 'pattern'
    for T in 'YX':
        o = ch.order(T)
        pos = {v: i for i, v in enumerate(o)}
        pre = [z for z in ch.PZ if col[z] == (T == 'Y')]
        if any(pos[p] >= len(pre) for p in pre):
            return False, 'prefix'
        S = set(o)
        for b in S:
            for d in range(1, b):
                a, c = b - d, b + d
                if a in S and c in S and (pos[a] < pos[b] < pos[c] or pos[c] < pos[b] < pos[a]):
                    return False, 'AP'
    return True, ''


if __name__ == '__main__':
    N, L, rho, Z = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
    start = sys.argv[5] if len(sys.argv) > 5 else 'm'
    free = int(sys.argv[6]) if len(sys.argv) > 6 else 0
    t0 = time.time()
    ch = Chain(N, L, rho, Z, start, free=free)
    ok = ch.solve()
    row = dict(N=N, L=L, free=free, rho=rho, Z=Z, start=start, verdict='SAT' if ok else 'UNSAT',
               secs=round(time.time() - t0, 1), lazy_clauses=ch.ntrans)
    if ok:
        a, why = audit(ch)
        row['audit'] = a
        col = ch.colouring()
        row['minority'] = [[v for v in blk if col[v] == (pc == 'm')] for blk, pc in zip(ch.blocks, ch.pat)]
        row['Yset'] = [v for v in ch.PZ + ch.W if col[v]]
        row['prefY'] = [z for z in ch.PZ if col[z]]
        row['orders'] = {T: ch.order(T) for T in 'YX'}
    print(json.dumps({k: v for k, v in row.items() if k not in ('minority', 'orders')}), flush=True)
    with open('../data/xcap_chain.jsonl', 'a') as f:
        f.write(json.dumps(row) + '\n')
