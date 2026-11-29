"""Joint solver (14R): chain.py + forest death + rotating-hole windows + team selection.

Colouring y_v (True = Y) on prefix [1,Z] and blocks I_k = (N 2^k, N 2^{k+1}], k < L.
Axes as chain.py: minority alternates (Y on even k), minority gap >= 3, density >= rho;
prefix: both colours in every small dyadic block, both parities in each team.
For every team in TEAMS:
  * a monotone-3-AP-free total order on the team with prefix members first (lazy transitivity;
    the 3-cycle clauses hold for every total order, so UNSAT is sound);
  * (if d given) forest death: alive forced on T cap I_{m0}; alive_y & f in T & 2y-f in T
    -> alive_{2y-f} (f in [1,Z]); no alive value in I_{m0+d}; m0 in [1, L-1-d].
    Forward implications only, so a SAT model kills every forest (checked again by exact BFS).
Windows W(g,s): in the j-th minority block of team U (phase j*s mod 1) the minority is absent on
relative positions in [phi, phi+g) mod 1  (rotating holes, Theorem-D structure).
HSPLIT (optional): classes mod 4 and 8 bichromatic in blocks of size >= 32.
"""
import json, sys, time, threading, functools
import numpy as np
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType


class J:
    def __init__(s, N, L, rho, Z, d=None, win=None, teams='YX', hsplit=False, gap=3, start='m', orders=True, fsel=None, ph0=0.0, wblocks=None):
        s.fsel = fsel; s.ph0 = ph0
        s.N, s.L, s.rho, s.Z, s.d, s.win, s.fteams = N, L, rho, Z, d, win, teams
        s.teams = teams if orders else ''
        s.blocks = [list(range(N * 2 ** k + 1, N * 2 ** (k + 1) + 1)) for k in range(L)]
        s.pat = [('m' if (k % 2 == 0) == (start == 'm') else 'M') for k in range(L)]
        s.W = [v for b in s.blocks for v in b]
        s.PZ = list(range(1, Z + 1))
        s.top = 0
        s.y = {v: s.new() for v in s.PZ + s.W}
        s.U = sorted(s.PZ + s.W); s.idx = {v: i for i, v in enumerate(s.U)}; n = len(s.U); s.n = n
        cls = []
        s.o = {}
        for T in teams:
            s.o[T] = s.top; s.top += n * n
        Us = set(s.U)
        for T in teams:
            mem = s.memf(T)
            for p in s.PZ:
                for w in s.W:
                    cls.append([s.lit(T, p, w)])
            for b in s.U:
                for dd in range(1, b):
                    a, c = b - dd, b + dd
                    if a in Us and c in Us:
                        g = [-mem(a), -mem(b), -mem(c)]
                        cls.append(g + [-s.lit(T, a, b), -s.lit(T, b, c)])
                        cls.append(g + [s.lit(T, a, b), s.lit(T, b, c)])
        s.window = {}
        jj = {'Y': 0, 'X': 0}
        for k, (blk, pc) in enumerate(zip(s.blocks, s.pat)):
            mino = (lambda v: s.y[v]) if pc == 'm' else (lambda v: -s.y[v])
            bs = set(blk)
            for v in blk:
                for dd in range(1, gap):
                    if v + dd in bs:
                        cls.append([-mino(v), -mino(v + dd)])
            kk = int(round(rho * len(blk)))
            if kk:
                enc = CardEnc.atleast([mino(v) for v in blk], bound=kk, top_id=s.top, encoding=EncType.seqcounter)
                s.top = max(s.top, enc.nv); cls += enc.clauses
            if win is not None:
                g_, sw = win; Ut = 'Y' if pc == 'm' else 'X'
                phi = (ph0 + jj[Ut] * sw) % 1.0; jj[Ut] += 1
                A = N * 2 ** k; hole = []
                for v in blk:
                    if wblocks is not None and k not in wblocks:
                        break
                    if ((v - A - 1) / A - phi) % 1.0 < g_:
                        cls.append([-mino(v)]); hole.append(v)
                s.window[k] = hole
            if hsplit and len(blk) >= 32:
                for mod in (4, 8):
                    for c in range(mod):
                        cl = [v for v in blk if v % mod == c]
                        cls.append([s.y[v] for v in cl]); cls.append([-s.y[v] for v in cl])
        lo = 2
        while lo < Z:
            sb = list(range(lo + 1, min(2 * lo, Z) + 1))
            cls.append([s.y[v] for v in sb]); cls.append([-s.y[v] for v in sb]); lo *= 2
        for par in (0, 1):
            zs = [z for z in s.PZ if z % 2 == par]
            cls.append([s.y[z] for z in zs]); cls.append([-s.y[z] for z in zs])
        s.nfor = 0
        if d is not None:
            for T in s.fteams:
                mem = s.memf(T)
                for m0 in range(1, L - d):
                    if fsel is not None and f'{T}{m0}' not in fsel:
                        continue
                    span = [v for m in range(m0, m0 + d + 1) for v in s.blocks[m]]
                    alive = {v: s.new() for v in span}
                    for v in s.blocks[m0]:
                        cls.append([-mem(v), alive[v]])
                    for yv in span:
                        for f in s.PZ:
                            x = 2 * yv - f
                            if x in alive and x > yv:
                                cls.append([-alive[yv], -mem(f), -mem(x), alive[x]])
                    for v in s.blocks[m0 + d]:
                        cls.append([-alive[v]])
                    s.nfor += 1
        s.ncls = len(cls)
        s.solver = Cadical153(bootstrap_with=cls)
        s.ntrans = 0

    def new(s):
        s.top += 1; return s.top

    def memf(s, T):
        return (lambda v: s.y[v]) if T == 'Y' else (lambda v: -s.y[v])

    def var(s, T, i, j):
        return s.o[T] + i * s.n + j + 1

    def lit(s, T, u, w):
        i, j = s.idx[u], s.idx[w]
        return s.var(T, i, j) if i < j else -s.var(T, j, i)

    def solve(s, deadline):
        while True:
            rem = deadline - time.time()
            if rem <= 0:
                return None
            r = s.solver.solve()
            if r is False:
                return False
            m = s.solver.get_model(); ms = np.zeros(len(m) + 2, dtype=bool); ms[[l for l in m if l > 0]] = True
            s.model = ms; added = 0
            for T in s.teams:
                memb = [v for v in s.U if (ms[s.y[v]] if T == 'Y' else not ms[s.y[v]])]
                ii = np.array([s.idx[v] for v in memb]); k = len(ii)
                if k < 3:
                    continue
                base = s.o[T] + 1
                V = base + ii[:, None] * s.n + ii[None, :]
                up = np.triu(np.ones((k, k), dtype=bool), 1)
                Vv = np.where(up, V, 0)
                val = ms[Vv] & up
                A = val | (up & ~val).T
                Ai = A.astype(np.int32)
                bad = np.argwhere(((Ai @ Ai) > 0) & A.T)
                for (a, c) in bad[:20000]:
                    b = np.nonzero(A[a] & A[:, c])[0][0]
                    i1, i2, i3 = sorted((int(ii[a]), int(ii[b]), int(ii[c])))
                    x, y_, z = s.var(T, i1, i2), s.var(T, i2, i3), s.var(T, i1, i3)
                    s.solver.add_clause([-x, -y_, z]); s.solver.add_clause([x, y_, -z]); added += 1
            s.ntrans += added
            if added == 0:
                return True

    def colouring(s):
        return {v: bool(s.model[s.y[v]]) for v in s.PZ + s.W}

    def order(s, T):
        ms = s.model
        memb = [v for v in s.U if (ms[s.y[v]] if T == 'Y' else not ms[s.y[v]])]

        def cmp(u, w):
            l = s.lit(T, u, w); b = ms[abs(l)] if l > 0 else not ms[abs(l)]
            return -1 if b else 1
        return sorted(memb, key=functools.cmp_to_key(cmp))


def forest_alive(col, blocks, Z, T, m0, d):
    """exact reachability: values of T in I_{m0+d} reachable from T cap I_{m0}."""
    inT = lambda v: col.get(v) == (T == 'Y')
    F = [f for f in range(1, Z + 1) if inT(f)]
    hi = blocks[m0 + d][-1]
    cur = set(v for v in blocks[m0] if inT(v)); seen = set(cur)
    while cur:
        nxt = set()
        for yv in cur:
            for f in F:
                x = 2 * yv - f
                if x <= hi and x not in seen and inT(x):
                    nxt.add(x)
        seen |= nxt; cur = nxt
    return sorted(v for v in seen if v in set(blocks[m0 + d]))


def audit(j):
    col = j.colouring()
    for k, (blk, pc) in enumerate(zip(j.blocks, j.pat)):
        mino = sorted(v for v in blk if col[v] == (pc == 'm'))
        if len(mino) < round(j.rho * len(blk)) or any(b - a < 3 for a, b in zip(mino, mino[1:])):
            return False, 'pattern'
        if j.win is not None and any(v in set(mino) for v in j.window[k]):
            return False, 'window'
    for T in j.teams:
        o = j.order(T); pos = {v: i for i, v in enumerate(o)}
        pre = [z for z in j.PZ if col[z] == (T == 'Y')]
        if any(pos[p] >= len(pre) for p in pre):
            return False, 'prefix'
        S = set(o)
        for b in S:
            for dd in range(1, b):
                a, c = b - dd, b + dd
                if a in S and c in S and (pos[a] < pos[b] < pos[c] or pos[c] < pos[b] < pos[a]):
                    return False, 'AP'
    for T in j.fteams:
        if j.d is not None:
            for m0 in range(1, j.L - j.d):
                if j.fsel is not None and f'{T}{m0}' not in j.fsel:
                    continue
                if forest_alive(col, j.blocks, j.Z, T, m0, j.d):
                    return False, 'forest'
    return True, ''


def survivors(j, d):
    """for a SAT colouring, exact forest survivors for every team/start (diagnostic)."""
    col = j.colouring(); out = {}
    for T in 'YX':
        for m0 in range(1, j.L - d):
            out[f'{T}{m0}'] = len(forest_alive(col, j.blocks, j.Z, T, m0, d))
    return out


if __name__ == '__main__':
    a = sys.argv
    N, L, rho, Z, tl = int(a[1]), int(a[2]), float(a[3]), int(a[4]), float(a[5])
    d = None; win = None; teams = 'YX'; hs = False; orders = True; fsel = None; ph0 = 0.0; wb = None; tag = ''; diagd = None
    for x in a[6:]:
        if x.startswith('d='): d = int(x[2:])
        elif x.startswith('win='): g_, s_ = x[4:].split(':'); win = (float(g_), float(s_))
        elif x.startswith('teams='): teams = x[6:]
        elif x == 'hsplit': hs = True
        elif x.startswith('tag='): tag = x[4:]
        elif x.startswith('diag='): diagd = int(x[5:])
        elif x == 'noorder': orders = False
        elif x.startswith('fsel='): fsel = x[5:].split(',')
        elif x.startswith('ph0='): ph0 = float(x[4:])
        elif x.startswith('wb='): wb = [int(q) for q in x[3:].split(',')]
    import multiprocessing as mp, os
    base = dict(wb=wb, ph0=ph0, fsel=fsel, tag=tag, N=N, L=L, rho=rho, Z=Z, d=d, win=win, teams=teams, hsplit=hs, orders=orders)
    if os.environ.get('JCHILD') != '1':
        t0 = time.time()
        os.environ['JCHILD'] = '1'
        import subprocess
        try:
            subprocess.run([sys.executable] + a, timeout=tl + 30, check=False)
        except subprocess.TimeoutExpired:
            row = dict(base, verdict='TIMEOUT', secs=round(time.time() - t0, 1))
            print(json.dumps(row), flush=True)
            with open('../data/jchain.jsonl', 'a') as f:
                f.write(json.dumps(row) + '\n')
        sys.exit(0)
    t0 = time.time()
    j = J(N, L, rho, Z, d=d, win=win, teams=teams, hsplit=hs, orders=orders, fsel=fsel, ph0=ph0, wblocks=wb)
    tb = time.time() - t0
    r = j.solve(t0 + tl)
    row = dict(wb=wb, ph0=ph0, fsel=fsel, tag=tag, N=N, L=L, rho=rho, Z=Z, d=d, win=win, teams=teams, hsplit=hs, orders=orders, forests=j.nfor,
               verdict={True: 'SAT', False: 'UNSAT', None: 'TIMEOUT'}[r], build=round(tb, 1),
               secs=round(time.time() - t0, 1), lazy=j.ntrans, ncls=j.ncls)
    if r:
        ok, why = audit(j); row['audit'] = ok; row['why'] = why
        if diagd is not None:
            row['survivors'] = survivors(j, diagd)
        col = j.colouring(); row['Y'] = sorted(v for v in col if col[v])
    print(json.dumps({k: v for k, v in row.items() if k != 'Y'}), flush=True)
    with open('../data/jchain.jsonl', 'a') as f:
        f.write(json.dumps(row) + '\n')
