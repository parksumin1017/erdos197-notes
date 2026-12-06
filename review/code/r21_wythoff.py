"""r21_wythoff.py -- Round 21 (audit room, room-2 Claude): independent re-computation of PM §H (pm/scripts/wythoff.py,
forall_iso2.py) WITHOUT using pm/scripts.
 (a)-(d): Wythoff A = {floor(n phi)}, B = {floor(n phi^2)}; instance = Pi placed first (Pi's own order free),
          then A n (M, cM] with no monotone 3-AP.  Decider: review/code/c2_decide.py (room 2's encoder; every 3-AP of
          Pi u W, 'Pi first' units, lazy transitivity); SAT orders re-checked by c2_decide.check_order AND by the
          independent brute checker below.  Team membership computed with exact integer arithmetic (isqrt).
 (e):     'isolated-hole' escape (forall_iso2 claim), K = 12, c = 3, M = 24: room 2's own CNF with membership variables
          (no two consecutive non-members inside [1,K] and inside (M,cM]), anchors = members of [1,K] first.
          From a SAT model the pattern (the set) is extracted; then (i) the set is re-decided by c2_decide as a fixed
          set and (ii) the extracted order is checked by brute force.
Writes review/code/r21_wythoff_results.json."""
import sys, os, json, math, itertools, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import c2_decide as D
OUT = os.path.join(HERE, 'r21_wythoff_results.json')


def lower(n):          # floor(n*phi) exactly: floor((n + sqrt(5n^2))/2)
    return (n + math.isqrt(5 * n * n)) // 2


def team(which, H):
    A = set()
    n = 1
    while lower(n) <= H: A.add(lower(n)); n += 1
    return A if which == 'A' else set(range(1, H + 1)) - A


def brute_check(order, first, V):
    """independent checker: every element of `first` precedes every element of V in `order`; no monotone 3-AP among
    order (positions), first's internal order as given."""
    pos = {x: i for i, x in enumerate(order)}
    if sorted(order) != sorted(set(first) | set(V)): return False, 'set mismatch'
    for f in first:
        for v in V:
            if v not in first and pos[f] > pos[v]: return False, ('first', f, v)
    S = sorted(order)
    for i, a in enumerate(S):
        for c in S[i + 1:]:
            if (a + c) % 2 == 0 and (a + c) // 2 in pos:
                b = (a + c) // 2
                if pos[a] < pos[b] < pos[c] or pos[c] < pos[b] < pos[a]: return False, ('ap', a, b, c)
    return True, None


def run_fixed(which, Pi, M, c=4):
    T = team(which, c * M + 10)
    W = [x for x in sorted(T) if M < x <= c * M]
    assert set(Pi) <= T, (which, Pi)
    t = time.time(); r = D.decide(W, list(Pi), return_order=bool(True)) if Pi else D.decide(W, [], return_order=True)
    row = dict(team=which, Pi=list(Pi), c=c, M=M, n=len(W), verdict=r['verdict'], secs=round(time.time() - t, 1))
    if r['verdict'] == 'SAT':
        order = r['order']
        row['check_c2'] = D.check_order(order, list(Pi), W)[0]
        row['check_brute'] = brute_check(order, list(Pi), W)[0]
    return row


def escape(K, c, M):
    from pysat.solvers import Cadical153
    P = list(range(1, K + 1)); Wd = list(range(M + 1, int(c * M) + 1)); E = P + Wd; S = set(E)
    top = [0]
    def new(): top[0] += 1; return top[0]
    mem = {x: new() for x in E}
    bef = {}
    def lt(u, v):                     # literal "u before v"
        if u < v:
            if (u, v) not in bef: bef[(u, v)] = new()
            return bef[(u, v)]
        return -lt(v, u)
    cl = []
    for rng in (P, Wd):
        for x, y in zip(rng, rng[1:]): cl.append([mem[x], mem[y]])        # no two consecutive holes
    for p in P:
        for w in Wd: cl.append([-mem[p], -mem[w], lt(p, w)])              # members of [1,K] first
    for b in E:
        for d in range(1, b):
            a, c2 = b - d, b + d
            if a < 1: break
            if a in S and c2 in S:
                g = [-mem[a], -mem[b], -mem[c2]]
                cl.append(g + [-lt(a, b), -lt(b, c2)]); cl.append(g + [lt(a, b), lt(b, c2)])
    s = Cadical153(bootstrap_with=cl); lazy = 0
    while True:
        if not s.solve(): return dict(K=K, c=c, M=M, verdict='UNSAT', lazy=lazy)
        mod = set(l for l in s.get_model() if l > 0)
        X = [x for x in E if mem[x] in mod]
        before = lambda u, v: (lt(u, v) in mod) if lt(u, v) > 0 else (-lt(u, v) not in mod)
        order = sorted(X, key=lambda u: sum(1 for v in X if v != u and before(v, u)))
        pos = {u: i for i, u in enumerate(order)}
        bad = 0
        for u, v in itertools.permutations(X, 2):          # transitivity violations on members: add cuts
            if before(u, v) and pos[u] > pos[v]:
                for w in X:
                    if w not in (u, v) and before(v, w) and before(w, u):
                        s.add_clause([-mem[u], -mem[v], -mem[w], -lt(u, v), -lt(v, w), -lt(w, u)]); bad += 1; break
            if bad > 3000: break
        lazy += bad
        if bad == 0: break
    holesP = [x for x in P if x not in set(X)]; holesW = [x for x in Wd if x not in set(X)]
    anchors = [x for x in P if x in set(X)]; Wm = [x for x in Wd if x in set(X)]
    redo = D.decide(Wm, anchors)['verdict']
    ok_b = brute_check(order, anchors, Wm)
    par = ''.join('E' if x % 2 == 0 else 'O' for x in order)
    return dict(K=K, c=c, M=M, verdict='SAT', lazy=lazy, holes_in_1_K=holesP, holes_in_window=holesW,
                n_anchors=len(anchors), n_window=len(Wm), fixed_set_redecided=redo, order_brute_check=ok_b[0],
                order=order, parity_word=par)


if __name__ == '__main__':
    res = json.load(open(OUT)) if os.path.exists(OUT) else {}
    which = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if which in ('all', 'fixed'):
        rows = []
        cases = [('A', (3, 4), M) for M in (16, 24, 32, 48, 64)] + [('A', (1, 3, 4), M) for M in (16, 32, 64)] + \
                [('B', (2, 5), M) for M in (16, 32, 64)] + [('B', (2, 5, 7), M) for M in (16, 32, 64)] + \
                [('A', (), M) for M in (16, 32, 64)] + [('B', (), M) for M in (16, 32, 64)]
        for w, Pi, M in cases:
            rows.append(run_fixed(w, Pi, M)); print(json.dumps(rows[-1]), flush=True)
        res['fixed'] = rows
        res['team_prefix'] = dict(A=sorted(team('A', 30)), B=sorted(team('B', 30)))
    if which in ('all', 'escape'):
        r = escape(12, 3, 24); print(json.dumps({k: v for k, v in r.items() if k != 'order'}), flush=True)
        res['escape'] = r
    json.dump(res, open(OUT, 'w'), indent=1)
