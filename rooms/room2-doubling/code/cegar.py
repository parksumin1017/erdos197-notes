"""CEGAR for the combined question (alpha) forest death + (beta) anchored orders.

Master (colours only, incremental CaDiCaL): evade.build — alternating gap>=3 minority, density
>= rho, HSPLIT mod 4/8, prefix both teams/parities, every F-forest (F = own prefix members)
from the listed starts dies within d octaves.
Oracle (beta): for each team and each window = prefix members + two consecutive octaves, decide
whether an AP-free order with the prefix members first exists (selector literal per value, lazy
transitivity; transitivity clauses are valid for every total order, so cores stay sound).  On
UNSAT the core G (values) yields the gadget clause  NOT( all of G in T ).
Loop until no window fails; then the full-team order is checked (same oracle on the whole team).
"""
import sys, json, time
import numpy as np
from pysat.solvers import Cadical153
from evade import build


DUMP = None
GEN = False
extra = [0]


class Oracle:
    """AP-free order with prefix-first on a fixed universe U, membership via assumptions."""
    def __init__(s, U, pre):
        s.U = sorted(U); s.idx = {v: i for i, v in enumerate(s.U)}; n = len(s.U); s.n = n
        s.top = 0
        s.sel = {}
        for v in s.U:
            s.top += 1; s.sel[v] = s.top
        s.base = s.top; s.top += n * n
        cl = []
        Us = set(s.U); P = set(pre)
        for p in pre:
            for w in s.U:
                if w not in P:
                    cl.append([s.lit(p, w)])
        for b in s.U:
            for d in range(1, b):
                a, c = b - d, b + d
                if a in Us and c in Us:
                    g = [-s.sel[a], -s.sel[b], -s.sel[c]]
                    cl.append(g + [-s.lit(a, b), -s.lit(b, c)]); cl.append(g + [s.lit(a, b), s.lit(b, c)])
        s.S = Cadical153(bootstrap_with=cl)

    def var(s, i, j):
        return s.base + i * s.n + j + 1

    def lit(s, u, w):
        i, j = s.idx[u], s.idx[w]
        return s.var(i, j) if i < j else -s.var(j, i)

    def check(s, members, maxit=5000):
        """returns (True, None) or (False, core_values)."""
        assum = [s.sel[v] if v in members else -s.sel[v] for v in s.U]
        for _ in range(maxit):
            if not s.S.solve(assumptions=assum):
                core = set(abs(l) for l in s.S.get_core())
                return False, [v for v in s.U if s.sel[v] in core and v in members]
            m = s.S.get_model(); ms = np.zeros(len(m) + 2, dtype=bool); ms[[l for l in m if l > 0]] = True
            ii = np.array([s.idx[v] for v in s.U if v in members]); k = len(ii)
            A = np.zeros((k, k), dtype=bool)
            for a in range(k):
                for b in range(a + 1, k):
                    if ms[s.var(int(ii[a]), int(ii[b]))]: A[a, b] = True
                    else: A[b, a] = True
            bad = np.argwhere(((A.astype(np.int32) @ A.astype(np.int32)) > 0) & A.T)
            if len(bad) == 0:
                return True, None
            for (a, c) in bad[:20000]:
                b = np.nonzero(A[a] & A[:, c])[0][0]
                i1, i2, i3 = sorted((int(ii[a]), int(ii[b]), int(ii[c])))
                x, y, z = s.var(i1, i2), s.var(i2, i3), s.var(i1, i3)
                s.S.add_clause([-x, -y, z]); s.S.add_clause([x, y, -z])
        raise RuntimeError('oracle lazy loop')


HSPLIT = True
WIN = None        # (g, s): W-type sweeping empty windows in every minority octave
TEAMS = 'YX'


def run(N, K, rho, d, Z, maxrounds=10**7, tlimit=3000):
    cls, col, nfor = build(N, K, rho, d, Z, None, hsplit=HSPLIT)
    if WIN is not None:
        g, sw = WIN; jj = {'Y': 0, 'X': 0}
        for k in range(K):
            A = N * 2 ** k; U = 'Y' if k % 2 == 0 else 'X'
            phi = (jj[U] * sw) % 1.0; jj[U] += 1
            for v in range(A + 1, 2 * A + 1):
                if ((v - A - 1) / A - phi) % 1.0 < g:
                    cls.append([-col[v]] if U == 'Y' else [col[v]])     # minority absent in window
    M = Cadical153(bootstrap_with=cls)
    octv = lambda k: list(range(N * 2 ** k + 1, N * 2 ** (k + 1) + 1))
    P = list(range(1, Z + 1))
    oracles = {}
    for k in range(K - 1):
        oracles[k] = Oracle(P + octv(k) + octv(k + 1), P)
    full = Oracle(P + [v for k in range(K) for v in octv(k)], P)
    t0 = time.time(); rounds = 0; gadgets = 0; sizes = []
    while True:
        rounds += 1
        if time.time() - t0 > tlimit or rounds > maxrounds:
            return dict(verdict='TIMEOUT', rounds=rounds, gadgets=gadgets)
        if not M.solve():
            return dict(verdict='UNSAT', rounds=rounds, gadgets=gadgets, gadget_sizes=sizes[-10:])
        mod = set(l for l in M.get_model() if l > 0)
        Y = set(v for v in col if col[v] in mod)
        team = {'Y': Y, 'X': set(col) - Y}
        found = False
        for T in TEAMS:
            sign = 1 if T == 'Y' else -1
            for k in range(K - 1):
                ok, core = oracles[k].check(team[T])
                if not ok:
                    for _ in range(4):                       # core shrinking: re-solve on the core only
                        ok2, core2 = oracles[k].check(set(core))
                        if ok2 or len(core2) >= len(core):
                            break
                        core = core2
                    # deletion-based minimisation (MUS) with core refinement
                    cur = list(core); i = 0
                    while i < len(cur):
                        trial = cur[:i] + cur[i + 1:]
                        ok3, core3 = oracles[k].check(set(trial))
                        if ok3:
                            i += 1
                        else:
                            cur = [v for v in trial if v in set(core3)]
                    core = cur
                    M.add_clause([-sign * col[v] for v in core]); gadgets += 1; sizes.append(len(core)); found = True
                    if GEN:
                        # affine images x -> lam*x + t of the WHOLE configuration (anchors included);
                        # sound because APs and anchor relations 2x - z are affine-invariant.
                        anc = [v for v in core if v <= Z]; rest = [v for v in core if v > Z]
                        maxv = max(col)
                        for lam in (1, 2, 3, 4):
                            for t in range(-Z * lam, Z * lam + 1):
                                if lam == 1 and t == 0:
                                    continue
                                ia = [lam * v + t for v in anc]; ir = [lam * v + t for v in rest]
                                if ia and (min(ia) < 1 or max(ia) > Z):
                                    continue
                                if min(ir) <= Z or max(ir) > maxv:
                                    continue
                                M.add_clause([-sign * col[v] for v in ia + ir]); extra[0] += 1
                    if DUMP:
                        DUMP.write(json.dumps(dict(T=T, k=k, core=sorted(core))) + '\n')
                    break
        print(f'round {rounds} t={time.time()-t0:.0f}s gadgets={gadgets} images={extra[0]} last_sizes={sizes[-2:]}', file=sys.stderr, flush=True)
        if found:
            continue
        # all two-octave windows orderable for both teams: check full orders
        bad = False
        for T in TEAMS:
            sign = 1 if T == 'Y' else -1
            ok, core = full.check(team[T])
            if not ok:
                M.add_clause([-sign * col[v] for v in core]); gadgets += 1; sizes.append(len(core)); bad = True
        if not bad:
            return dict(verdict='SAT', rounds=rounds, gadgets=gadgets, Y=sorted(Y), gadget_sizes=sizes[-10:])


if __name__ == '__main__':
    N, K, rho, d, Z = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    tl = float(sys.argv[6]) if len(sys.argv) > 6 else 3000
    if len(sys.argv) > 7 and sys.argv[7] != '-':
        DUMP = open(sys.argv[7], 'w')
    if len(sys.argv) > 8 and sys.argv[8] == 'gen':
        GEN = True
    for a in sys.argv[9:]:
        if a.startswith('win='):
            gg, ss = a[4:].split(':'); WIN = (float(gg), float(ss))
        if a == 'nohsplit':
            HSPLIT = False
        if a.startswith('teams='):
            TEAMS = a[6:]
    t0 = time.time()
    r = run(N, K, rho, d, Z, tlimit=tl)
    r.update(N=N, K=K, rho=rho, d=d, Z=Z, gen=GEN, win=WIN, teams=TEAMS, hsplit=HSPLIT, images=extra[0], secs=round(time.time() - t0, 1))
    print(json.dumps({k: v for k, v in r.items() if k != 'Y'}), flush=True)
    with open('../data/cegar.jsonl', 'a') as f:
        f.write(json.dumps(r) + '\n')
