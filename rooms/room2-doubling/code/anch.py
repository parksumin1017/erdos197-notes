"""GAP-AFFORD' parallel study — anchored window instance (directions 1+2).

e127 instance on W = (M, 8M] (blocks B0,B1,B2; per-team lower bounds; per-team
seam-inversion budgets) PLUS per-team prefix anchors P_T (values <= M) that
precede every window value of T in T's order.  Soundness: for a valid pair,
take P_T = the first k elements of pi_T (all < M once M is large); restricting
pi_T to P_T u (T cap W) keeps it monotone-AP-free, anchors stay first, block
bounds/budgets are as assumed.  So UNSAT(for every admissible anchor choice)
=> no valid pair meets the bounds+budgets at this window with those anchors.

Encoding: complete (full transitivity per team over P_T u W, unguarded; AP
clauses guarded by colour; anchors fixed colour, unit 'anchor before window';
inversion indicators one-way; seqcounter cards).  SAT witnesses re-audited
by an independent scanner.
"""
import argparse, json, sys, time, itertools
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType


def build(M, PA, PB, bounds, vA, vB, majB=False, balance=False, Z=0, patB=None):
    W = list(range(M + 1, 8 * M + 1))
    assert all(p <= M for p in PA + PB) and not set(PA) & set(PB)
    PZ = [z for z in range(1, Z + 1) if z not in PA and z not in PB]
    B0 = [v for v in W if v <= 2 * M]
    B1 = [v for v in W if 2 * M < v <= 4 * M]
    B2 = [v for v in W if v > 4 * M]
    top = [0]

    def new():
        top[0] += 1
        return top[0]
    col = {v: new() for v in W + PZ}     # True = A
    cls = []
    teams = {}
    for T, P in (('A', PA), ('B', PB)):
        U = sorted(set(P) | set(PZ)) + W
        idx = {v: i for i, v in enumerate(U)}
        o = {}
        for i in range(len(U)):
            for j in range(i + 1, len(U)):
                o[(i, j)] = new()

        def lit(u, w, idx=idx, o=o):
            i, j = idx[u], idx[w]
            return o[(i, j)] if i < j else -o[(j, i)]
        n = len(U)
        for i in range(n):
            for j in range(i + 1, n):
                for k in range(j + 1, n):
                    a, b, c = o[(i, j)], o[(j, k)], o[(i, k)]
                    cls.append([-a, -b, c])
                    cls.append([a, b, -c])
        # membership literal (anchor: constant true -> None)
        Pset = set(P)

        def g(v, T=T, Pset=Pset):        # literal that is FALSE when v in T
            if v in Pset:
                return None
            return -col[v] if T == 'A' else col[v]
        for p in sorted(set(P) | set(PZ)):
            for w in W:
                cls.append([lit(p, w)])
        Us = set(U)
        for b in U:
            for d in range(1, b):
                a, c = b - d, b + d
                if a in Us and c in Us and (a in W or b in W or c in W or True):
                    gg = [x for x in (g(a), g(b), g(c)) if x is not None]
                    cls.append(gg + [-lit(a, b), -lit(b, c)])
                    cls.append(gg + [lit(a, b), lit(b, c)])
        teams[T] = (lit, g)
    # bounds
    for blk, cb in zip((B0, B1, B2), bounds):
        for T in ('A', 'B'):
            c = cb
            if balance:
                c = len(blk) // 2
            if majB and T == 'B':
                c = max(c, (len(blk) + 1) // 2)
            if c <= 0:
                continue
            lits = [col[v] if T == 'A' else -col[v] for v in blk]
            enc = CardEnc.atleast(lits, bound=c, top_id=top[0], encoding=EncType.seqcounter)
            top[0] = max(top[0], enc.nv)
            cls += enc.clauses
    # per-block ownership pattern for B: 'M' = B >= half, 'm' = B cap blk is gap>=3
    if patB:
        for blk, pc in zip((B0, B1, B2), patB):
            if pc == 'M':
                lits = [-col[v] for v in blk]
                enc = CardEnc.atleast(lits, bound=(len(blk) + 1) // 2, top_id=top[0], encoding=EncType.seqcounter)
                top[0] = max(top[0], enc.nv); cls += enc.clauses
            elif pc == 'm':
                for v in blk:
                    for d in (1, 2):
                        if v + d in blk:
                            cls.append([col[v], col[v + d]])   # not both in B
    # budgets
    seam = [(u, w) for u in B0 for w in B1] + [(u, w) for u in B1 for w in B2]
    for T, v in (('A', vA), ('B', vB)):
        if v is None:
            continue
        lit, g = teams[T]
        inds = []
        for (u, w) in seam:
            x = new()
            inds.append(x)
            # (u in T) & (w in T) & (w before u) -> x
            cls.append([g(u), g(w), lit(u, w), x])
        if v == 0:
            cls += [[-x] for x in inds]
        else:
            enc = CardEnc.atmost(inds, bound=v, top_id=top[0], encoding=EncType.seqcounter)
            top[0] = max(top[0], enc.nv)
            cls += enc.clauses
    return cls, col, teams, (W, B0, B1, B2), PZ


def extract(model, col, teams, PA, PB, W, PZ=()):
    ms = set(l for l in model if l > 0)
    PA = list(PA) + [z for z in PZ if col[z] in ms]
    PB = list(PB) + [z for z in PZ if col[z] not in ms]
    A = [v for v in W if col[v] in ms]
    B = [v for v in W if col[v] not in ms]
    orders = {}
    for T, P, S in (('A', PA, A), ('B', PB, B)):
        lit, _ = teams[T]
        U = sorted(P) + S

        def before(u, w):
            l = lit(u, w)
            return (l in ms) if l > 0 else (-l not in ms)
        import functools
        orders[T] = sorted(U, key=functools.cmp_to_key(lambda u, w: -1 if before(u, w) else 1))
    return A, B, orders, PA, PB


def audit(M, PA, PB, A, B, orders, bounds, vA, vB, majB, balance):
    """Independent check.  Returns (ok, info)."""
    W, B0, B1, B2 = (list(range(M + 1, 8 * M + 1)), range(M + 1, 2 * M + 1),
                     range(2 * M + 1, 4 * M + 1), range(4 * M + 1, 8 * M + 1))
    info = {}
    for T, P, S in (('A', PA, A), ('B', PB, B)):
        ordr = orders[T]
        pos = {v: i for i, v in enumerate(ordr)}
        if sorted(ordr) != sorted(list(P) + list(S)):
            return False, 'order mismatch ' + T
        if any(pos[p] >= len(P) for p in P):
            return False, 'anchor not first ' + T
        Ss = set(ordr)
        for b in Ss:
            for d in range(1, b):
                a, c = b - d, b + d
                if a in Ss and c in Ss:
                    if pos[a] < pos[b] < pos[c] or pos[c] < pos[b] < pos[a]:
                        return False, 'mono AP %s %s' % (T, (a, b, c))
        inv = 0
        for X, Y in ((B0, B1), (B1, B2)):
            for u in X:
                for w in Y:
                    if u in Ss and w in Ss and pos[w] < pos[u]:
                        inv += 1
        info['inv' + T] = inv
        vT = vA if T == 'A' else vB
        if vT is not None and inv > vT:
            return False, 'budget ' + T
        for blk, cb in zip((B0, B1, B2), bounds):
            c = len(blk) // 2 if balance else cb
            if majB and T == 'B':
                c = max(c, (len(blk) + 1) // 2)
            if sum(1 for v in blk if v in Ss) < c:
                return False, 'bound ' + T
    info['sizes'] = [[sum(1 for v in blk if v in set(A)) for blk in (B0, B1, B2)]]
    return True, info


def run(M, PA, PB, bounds, vA, vB, majB=False, balance=False, tlim=None, verbose=True, Z=0, patB=None):
    t0 = time.time()
    cls, col, teams, (W, *_r), PZ = build(M, PA, PB, bounds, vA, vB, majB, balance, Z, patB)
    s = Cadical153(bootstrap_with=cls)
    sat = s.solve()
    dt = time.time() - t0
    row = dict(M=M, Z=Z, patB=patB, PA=PA, PB=PB, bounds=bounds, vA=vA, vB=vB, majB=majB,
               bal=balance, verdict='SAT' if sat else 'UNSAT', secs=round(dt, 1),
               ncls=len(cls))
    if sat:
        A, B, orders, PA2, PB2 = extract(s.get_model(), col, teams, PA, PB, W, PZ)
        ok, info = audit(M, PA2, PB2, A, B, orders, bounds, vA, vB, majB, balance)
        row['prefA'] = PA2
        row['audit'] = ok
        row['info'] = info
        row['A'] = A
    s.delete()
    if verbose:
        print(json.dumps({k: v for k, v in row.items() if k != 'A'}), flush=True)
    return row


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--M', type=int, default=16)
    ap.add_argument('--PA', default='')
    ap.add_argument('--PB', default='')
    ap.add_argument('--bounds', default='3,6,12')
    ap.add_argument('--vA', default='none')
    ap.add_argument('--vB', default='none')
    ap.add_argument('--majB', action='store_true')
    ap.add_argument('--bal', action='store_true')
    ap.add_argument('--out', default='')
    ap.add_argument('--Z', type=int, default=0)
    ap.add_argument('--patB', default=None)
    a = ap.parse_args()
    P = lambda s: [int(x) for x in s.split(',') if x]
    V = lambda s: None if s == 'none' else int(s)
    row = run(a.M, P(a.PA), P(a.PB), tuple(P(a.bounds)), V(a.vA), V(a.vB), a.majB, a.bal, Z=a.Z, patB=a.patB)
    if a.out:
        with open(a.out, 'a') as f:
            f.write(json.dumps(row) + '\n')
