"""Direction 3: punctured doubling towers.

Chart coordinates, anchors 0 and 1 first.  Tower T(A,l,d) = U_{k<d} [2^k(A-1)+1, 2^k(A+l)].
Adversary removes a set R (the other team's values in this chart, q = 1) subject to
  gap >= 3 (no two removed points at distance 1 or 2)  [corner axis (iii)]
  optionally a cap on |R cap level|.
Question: exists R such that the anchor system Sigma(T \\ R) is satisfiable?
(UNSAT => every gap->=3 puncture of the tower is still a gadget.)
Encoding: complete (full transitivity on T; AP clauses incl. anchors, guarded by
not-removed).  SAT witnesses audited independently.
"""
import sys, json, time, functools
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType


def tower(A, l, d):
    pts = []
    for k in range(d):
        pts += list(range((2 ** k) * (A - 1) + 1, (2 ** k) * (A + l) + 1))
    return sorted(set(pts))


def solve(A, l, d, gap=3, cap=None, minrem=0, maxrem=None, P=None):
    P = tower(A, l, d) if P is None else sorted(P)
    U = [0, 1] + P
    idx = {v: i for i, v in enumerate(U)}
    top = [0]

    def new():
        top[0] += 1
        return top[0]
    rem = {v: new() for v in P}
    o = {}
    n = len(U)
    for i in range(n):
        for j in range(i + 1, n):
            o[(i, j)] = new()

    def lit(u, w):
        i, j = idx[u], idx[w]
        return o[(i, j)] if i < j else -o[(j, i)]
    cls = []
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                a, b, c = o[(i, j)], o[(j, k)], o[(i, k)]
                cls += [[-a, -b, c], [a, b, -c]]
    for p in P:
        cls.append([lit(0, p)]); cls.append([lit(1, p)])
    Us = set(U)
    for b in U:
        for dd in range(1, b + 1):
            a, c = b - dd, b + dd
            if a in Us and c in Us:
                g = [rem[x] for x in (a, b, c) if x in rem]
                cls.append(g + [-lit(a, b), -lit(b, c)])
                cls.append(g + [lit(a, b), lit(b, c)])
    Ps = set(P)
    if gap == 0:
        cls += [[-rem[v]] for v in P]
    for v in P:
        for dd in range(1, gap):
            if v + dd in Ps:
                cls.append([-rem[v], -rem[v + dd]])
    if maxrem is not None:
        enc = CardEnc.atmost([rem[v] for v in P], bound=maxrem, top_id=top[0], encoding=EncType.seqcounter)
        top[0] = max(top[0], enc.nv); cls += enc.clauses
    if minrem:
        enc = CardEnc.atleast([rem[v] for v in P], bound=minrem, top_id=top[0], encoding=EncType.seqcounter)
        top[0] = max(top[0], enc.nv); cls += enc.clauses
    t0 = time.time()
    s = Cadical153(bootstrap_with=cls)
    ok = s.solve()
    row = dict(A=A, l=l, d=d, gap=gap, maxrem=maxrem, n=len(P), verdict='SAT' if ok else 'UNSAT',
               secs=round(time.time() - t0, 1))
    if ok:
        m = set(x for x in s.get_model() if x > 0)
        R = [v for v in P if rem[v] in m]
        S = [0, 1] + [v for v in P if rem[v] not in m]

        def before(u, w):
            l_ = lit(u, w)
            return (l_ in m) if l_ > 0 else (-l_ not in m)
        ordr = sorted(S, key=functools.cmp_to_key(lambda u, w: -1 if before(u, w) else 1))
        pos = {v: i for i, v in enumerate(ordr)}
        bad = pos[0] > 1 or pos[1] > 1
        Ss = set(S)
        for b in Ss:
            for dd in range(1, b + 1):
                a, c = b - dd, b + dd
                if a in Ss and c in Ss and (pos[a] < pos[b] < pos[c] or pos[c] < pos[b] < pos[a]):
                    bad = True
        bad = bad or any(R[i + 1] - R[i] < gap for i in range(len(R) - 1))
        row.update(audit=not bad, nrem=len(R),
                   rem_per_level=[sum(1 for v in R if (2 ** k) * (A - 1) < v <= (2 ** k) * (A + l)) for k in range(d)])
    s.delete()
    return row


if __name__ == '__main__':
    out = open('../data/ptower.jsonl', 'a')
    for spec in sys.argv[1:]:
        xs = [int(x) for x in spec.split(',')]
        r = solve(*xs[:4], maxrem=(xs[4] if len(xs) > 4 else None))
        print(json.dumps(r), flush=True)
        out.write(json.dumps(r) + '\n'); out.flush()
