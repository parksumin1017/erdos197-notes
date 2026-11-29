"""Can a generic corner colouring avoid ALL two-octave anchored gadgets of one team?

Single team T (the other team's constraints are dropped: this only HELPS the adversary, so
SAT here = avoidance possible; UNSAT = the two-octave gadget family is unavoidable at this
scale for these parameters).
Values: prefix [1,Z] (free membership; T has both parities and a consecutive pair there; all
prefix members of T precede the window: PIN-Omega) and window blocks B0 = (N,2N], B1 = (2N,4N].
Pattern 'mM': T is the gap>=3 minority (>= rho|B0|) on B0 and the majority on B1 (complement
gap>=3, >= rho|B1|); 'Mm' the reverse.  T's order: monotone-3-AP-free, lazy transitivity.
"""
import sys, json, time
import numpy as np
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType


FULL = False


def run(N, Z, rho, pat, maxit=20000, menu=False):
    W = list(range(N + 1, 4 * N + 1))
    if menu:
        PZ = list(range(N // 8 + 1, N // 4 + 1))       # structured menu block, 3 octaves below
    else:
        PZ = list(range(1, Z + 1))
    U = PZ + W
    idx = {v: i for i, v in enumerate(U)}; n = len(U)
    top = [0]

    def new():
        top[0] += 1; return top[0]
    t = {v: new() for v in U}                       # membership in T
    base = top[0]; top[0] += n * n
    var = lambda i, j: base + i * n + j + 1          # i<j: U[i] before U[j]

    def lit(u, w):
        i, j = idx[u], idx[w]
        return var(i, j) if i < j else -var(j, i)
    cls = []
    for p in PZ:
        for w in W:
            cls.append([lit(p, w)])
    Us = set(U)
    for b in U:
        for d in range(1, b):
            a, c = b - d, b + d
            if a in Us and c in Us:
                g = [-t[a], -t[b], -t[c]]
                cls.append(g + [-lit(a, b), -lit(b, c)]); cls.append(g + [lit(a, b), lit(b, c)])
    blocks = [list(range(N + 1, 2 * N + 1)), list(range(2 * N + 1, 4 * N + 1))]
    pats = list(pat)
    if menu:
        blocks = [PZ] + blocks
        pats = [('M' if pat[0] == 'm' else 'm')] + pats   # alternation: 3 octaves down flips role
    for blk, pc in zip(blocks, pats):
        mino = (lambda v: t[v]) if pc == 'm' else (lambda v: -t[v])
        bs = set(blk)
        for v in blk:
            for dd in (1, 2):
                if v + dd in bs:
                    cls.append([-mino(v), -mino(v + dd)])
        enc = CardEnc.atleast([mino(v) for v in blk], bound=int(np.ceil(rho * len(blk))), top_id=top[0], encoding=EncType.seqcounter)
        top[0] = max(top[0], enc.nv); cls += enc.clauses
    for par in (0, 1):
        cls.append([t[z] for z in PZ if z % 2 == par])
    if not menu:
        cp = []
        for z in range(1, Z):
            x = new(); cp.append(x)
            cls += [[-x, t[z]], [-x, t[z + 1]]]
        cls.append(cp)                                 # some consecutive pair of T in prefix
    cls = [c for c in cls if c]
    if FULL:
        for i in range(n):
            for j in range(i + 1, n):
                for k in range(j + 1, n):
                    x, y, z = var(i, j), var(j, k), var(i, k)
                    cls.append([-x, -y, z]); cls.append([x, y, -z])
    s = Cadical153(bootstrap_with=cls)
    t0 = time.time(); it = 0
    while True:
        it += 1
        if it > maxit:
            return 'TIMEOUT', time.time() - t0, None
        if not s.solve():
            return 'UNSAT', time.time() - t0, None
        m = s.get_model(); ms = np.zeros(len(m) + 2, dtype=bool); ms[[l for l in m if l > 0]] = True
        mem = np.array([ms[t[v]] for v in U]); ii = np.nonzero(mem)[0]; k = len(ii)
        A = np.zeros((k, k), dtype=bool)
        for a in range(k):
            for b in range(a + 1, k):
                if ms[var(int(ii[a]), int(ii[b]))]: A[a, b] = True
                else: A[b, a] = True
        bad = np.argwhere(((A.astype(np.int32) @ A.astype(np.int32)) > 0) & A.T)
        if len(bad) == 0:
            Tset = [U[i] for i in ii]
            return 'SAT', time.time() - t0, Tset
        for (a, c) in bad[:40000]:
            b = np.nonzero(A[a] & A[:, c])[0][0]
            i1, i2, i3 = sorted((int(ii[a]), int(ii[b]), int(ii[c])))
            x, y, z = var(i1, i2), var(i2, i3), var(i1, i3)
            s.add_clause([-x, -y, z]); s.add_clause([x, y, -z])


if __name__ == '__main__':
    N, Z, rho, pat = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
    menu = len(sys.argv) > 5 and sys.argv[5] == 'menu'
    FULL = len(sys.argv) > 6 and sys.argv[6] == 'full'
    v, secs, T = run(N, Z, rho, pat, menu=menu)
    row = dict(N=N, Z=Z, rho=rho, pat=pat, menu=menu, full=FULL, verdict=v, secs=round(secs, 1))
    print(json.dumps(row), flush=True)
    if T is not None:
        row['T'] = T
    with open('../data/twoblock.jsonl', 'a') as f:
        f.write(json.dumps(row) + '\n')
