"""e6: local-hull (Sherali-Adams-type) lifting of the order block.

(0) Hull check: x == 1/2 is a convex combination of INTEGER AP-free orders: (pi + reverse(pi))/2.
    We verify on the instance: CP-SAT finds an AP-free order pi of each team; reverse(pi) is checked
    AP-free.  Hence NO lifting of any level (SA_k, Lasserre) can cut x == 1/2 -- it is in the integer hull.
(1) Lifting actually applied: for every cluster S (union of two in-team APs sharing values:
    |S| = 4 'quads', optionally |S| = 5 'quints'), add a distribution p_sigma >= 0 over the AP-free
    orders sigma of S with  sum p = 1  and  pair marginals = x[u,w].  This is the exact local
    integer hull on S, and contains the SA level-2 products of AP rows with pair variables on S.
    We measure how far the DEMAND LP (min displaced values in window j0) and the PRICE LP
    (min max_T Inv_T) move toward the CP-SAT optimum.
usage: python3 e6_lift.py M0 K shape rho seed objective(demand|price) lift(none|quad|quad+quint) [j0]
"""
import sys, json, time, os, itertools, collections
from lpcore import *
from e2_ledger import build_lp, window_pairs_by_low

def clusters(inst, T, sizes):
    aps = inst.teams[T]['aps']; by = collections.defaultdict(list)
    for i, a in enumerate(aps):
        for v in a: by[v].append(i)
    out = set()
    for v, L in by.items():
        for i, j in itertools.combinations(L, 2):
            U = frozenset(aps[i]) | frozenset(aps[j])
            if len(U) in sizes: out.add(U)
    return out

def apfree_orders(S, apset):
    S = sorted(S); res = []
    trip = [t for t in itertools.combinations(S, 3) if t in apset]
    for perm in itertools.permutations(S):
        pos = {v: i for i, v in enumerate(perm)}
        if all(not (pos[a] < pos[b] < pos[c] or pos[c] < pos[b] < pos[a]) for (a, b, c) in trip):
            res.append(pos)
    return S, res

def add_lift(lp, inst, sizes, restrict_window=None):
    n = 0
    for T in 'AB':
        apset = set(inst.teams[T]['aps'])
        for U in clusters(inst, T, sizes):
            if restrict_window is not None and len(U) == 5 and not all(restrict_window(v) for v in U): continue
            S, ords = apfree_orders(U, apset)
            pv = [lp.newaux(('p', T, tuple(S), k), 0, 1) for k in range(len(ords))]
            lp.addrow([(p, 1.0) for p in pv], 1, 1, ('lsum', T, tuple(S)))
            for u, w in itertools.combinations(S, 2):
                terms = [(pv[k], 1.0) for k, pos in enumerate(ords) if pos[u] < pos[w]] + [(lp.var[(T, u, w)], -1.0)]
                lp.addrow(terms, 0, 0, ('lmarg', T, u, w))
            n += 1
    return n

def hull_check(inst, secs=60):
    from ortools.sat.python import cp_model
    out = {}
    for T in 'AB':
        vals = inst.teams[T]['vals']; m = cp_model.CpModel(); n = len(vals)
        P = {v: m.NewIntVar(0, n - 1, '') for v in vals}; m.AddAllDifferent(list(P.values()))
        for (a, b, c) in inst.teams[T]['aps']:
            # b extremal: not (Pa<Pb<Pc) and not (Pc<Pb<Pa)
            l1 = m.NewBoolVar(''); l2 = m.NewBoolVar('')
            m.Add(P[b] < P[a]).OnlyEnforceIf(l1); m.Add(P[b] < P[c]).OnlyEnforceIf(l1)
            m.Add(P[b] > P[a]).OnlyEnforceIf(l2); m.Add(P[b] > P[c]).OnlyEnforceIf(l2)
            m.AddBoolOr([l1, l2])
        s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 2
        r = s.Solve(m)
        if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): out[T] = 'no order found'; continue
        pos = {v: s.Value(P[v]) for v in vals}; rev = {v: n - 1 - p for v, p in pos.items()}
        def ok(q): return all(not (q[a] < q[b] < q[c] or q[c] < q[b] < q[a]) for (a, b, c) in inst.teams[T]['aps'])
        out[T] = dict(pi_apfree=ok(pos), reverse_apfree=ok(rev))
    return out

if __name__ == '__main__':
    M0, K, shape, rho, seed, obj, lift = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], float(sys.argv[4]), int(sys.argv[5]), sys.argv[6], sys.argv[7]
    j0 = int(sys.argv[8]) if len(sys.argv) > 8 else 0
    col = make_coloring(M0, K, rho, shape, seed, 1); inst = Instance(col, M0, K)
    row = dict(exp='e6', M0=M0, K=K, shape=shape, rho=rho, seed=seed, obj=obj, lift=lift, j0=j0)
    if lift == 'hull':
        row['hull'] = hull_check(inst); print(json.dumps(row));
        with open('data/e6_lift.jsonl', 'a') as f: f.write(json.dumps(row) + '\n')
        sys.exit()
    if obj == 'demand':
        lp = build_lp(inst, 'demand', j0)
    else:
        lp = OrderLP(inst); z = lp.newaux('z', 0, highspy.kHighsInf, 1.0)
        for T in 'AB':
            terms, const = lp.inv_terms(T, inst.anchor_pairs(T, j0))
            lp.addrow(terms + [(z, -1.0)], -highspy.kHighsInf, -const, ('budget', T, j0))
    sizes = {'none': set(), 'quad': {4}, 'quad+quint': {4, 5}}[lift]
    t = time.time(); W = set(inst.B[j0]) | set(inst.B[j0 + 1]) | set(inst.B[j0 + 2])
    row['n_clusters'] = add_lift(lp, inst, sizes, (lambda v: v in W) if os.environ.get('QUINT_WIN', '1') == '1' else None) if sizes else 0
    row['build_s'] = round(time.time() - t, 1)
    t = time.time(); st, o, sol = lp.solve(); row.update(status=st, lp=o, secs=round(time.time() - t, 1), tri=len(lp.tri_added), nvar=lp.nv)
    print(json.dumps(row), flush=True)
    os.makedirs('data', exist_ok=True)
    with open('data/e6_lift.jsonl', 'a') as f: f.write(json.dumps(row) + '\n')
