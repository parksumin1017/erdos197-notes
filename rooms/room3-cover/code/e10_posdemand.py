"""e10: memory-light exact demand D_j via a position model (CP-SAT): P_v = position, AllDifferent per team,
AP rows as 'b first or b last' (enforced literals), displacement D_u >= [P_w < P_u] over window-j seam pairs.
Same optimum as the transitivity model (both are exact); used where the O(n^3) clause model runs out of memory.
usage: python3 e10_posdemand.py M0 K shape rho seed secs [anchors comma list]"""
import sys, json, os, itertools
from lpcore import *
from ortools.sat.python import cp_model

def apfree_order(vals):
    # recursive even/odd arrangement of an integer set (classic DEGS-type construction): monotone-3-AP-free
    def rec(S):
        if len(S) <= 1: return list(S)
        ev = [v for v in S if v % 2 == 0]; od = [v for v in S if v % 2 == 1]
        return [2 * x for x in rec([v // 2 for v in ev])] + [2 * x + 1 for x in rec([v // 2 for v in od])]
    return rec(sorted(vals))

def demand(inst, j, secs, hint=False):
    m = cp_model.CpModel(); Dvars = []
    for T in 'AB':
        vals = inst.teams[T]['vals']; n = len(vals)
        P = {v: m.NewIntVar(0, n - 1, '') for v in vals}; m.AddAllDifferent(list(P.values()))
        if hint:
            order = apfree_order(vals); pos = {v: i for i, v in enumerate(order)}
            assert all(not (pos[a] < pos[b] < pos[c] or pos[c] < pos[b] < pos[a]) for (a, b, c) in inst.teams[T]['aps'])
            for v in vals: m.AddHint(P[v], pos[v])
        for (a, b, c) in inst.teams[T]['aps']:
            l1 = m.NewBoolVar(''); l2 = m.NewBoolVar('')
            m.Add(P[b] < P[a]).OnlyEnforceIf(l1); m.Add(P[b] < P[c]).OnlyEnforceIf(l1)
            m.Add(P[b] > P[a]).OnlyEnforceIf(l2); m.Add(P[b] > P[c]).OnlyEnforceIf(l2)
            m.AddBoolOr([l1, l2])
        lows = {}
        for (u, w) in inst.anchor_pairs(T, j): lows.setdefault(u, []).append(w)
        for u, ws in lows.items():
            Du = m.NewBoolVar(''); Dvars.append(Du)
            for w in ws:  # P_w < P_u  ->  Du
                m.Add(P[w] > P[u]).OnlyEnforceIf(Du.Not())
    m.Minimize(sum(Dvars))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 2
    r = s.Solve(m)
    return s.BestObjectiveBound(), (s.ObjectiveValue() if r in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None), s.StatusName(r)

if __name__ == '__main__':
    M0, K, shape, rho, seed, secs = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], float(sys.argv[4]), int(sys.argv[5]), float(sys.argv[6])
    anchors = [int(x) for x in sys.argv[7].split(',')] if len(sys.argv) > 7 else list(range(K - 2))
    col = make_coloring(M0, K, rho, shape, seed, 1); inst = Instance(col, M0, K)
    row = dict(exp='e10', M0=M0, K=K, shape=shape, rho=rho, seed=seed, blocks=[len(b) for b in inst.B], D={}, D_inc={}, status={})
    for j in anchors:
        lb, inc, st = demand(inst, j, secs, hint=os.environ.get('HINT') == '1'); row['D'][j] = lb; row['D_inc'][j] = inc; row['status'][j] = st
        print('[stage]', j, lb, inc, st, file=sys.stderr, flush=True)
    if len(anchors) == K - 2:
        sup = [set(u for T in 'AB' for (u, w) in inst.anchor_pairs(T, j)) for j in anchors]
        row['hall'] = min([len(sup[j]) / row['D'][j] for j in anchors] +
                          [len(set().union(*[sup[j] for j in J])) / sum(row['D'][j] for j in J)
                           for r_ in range(2, len(anchors) + 1) for J in itertools.combinations(anchors, r_)])
    print(json.dumps(row), flush=True)
    os.makedirs('data', exist_ok=True); open('data/e10_posdemand.jsonl', 'a').write(json.dumps(row) + '\n')
