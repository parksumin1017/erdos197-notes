"""e8: K-block chains with optional one-way (reversal-breaking) prefix constraints.

anchors      : j in [a0, K-3]  (window B_j,B_{j+1},B_{j+2});  a0 = 1 when block 0 is a prefix block, else 0
prefix modes : none  - no orientation constraint (reversal-symmetric; HULL-HALF applies)
               min   - the smallest value of each team precedes every other value of that team
               far   - B0∩T precedes the TOP block B_{K-1}∩T only (honest omega-proxy: for any finite F, an
                       omega-order puts F before everything beyond some height)
               next  - B0∩T precedes B1∩T (one clean seam below the chain)
               all   - B0∩T precedes every higher value of T (L-PREFIX geometry)
outputs      : IP demands D_j (CP-SAT bound/status), LP demands, Hall ratio, FUND lambda (LP, and IP if asked),
               feasibility of the bare order system, and whether x == 1/2 survives (it cannot if any pair is fixed).
usage: python3 e8_chain.py M0 K shape rho seed prefix ip_secs [ipfund 0/1] [lpdem 0/1]
"""
import sys, json, time, os, itertools
from lpcore import *
from ortools.sat.python import cp_model

def prefix_pairs(inst, mode):
    fix = []
    for T in 'AB':
        S = inst.teams[T]['set']; vals = inst.teams[T]['vals']
        if mode == 'none': continue
        if mode == 'min':
            u = vals[0]; fix += [(T, u, w) for w in vals[1:]]; continue
        low = [v for v in inst.B[0] if v in S]
        if mode == 'far': hi = [v for v in inst.B[-1] if v in S]
        elif mode == 'next': hi = [v for v in inst.B[1] if v in S]
        elif mode == 'all': hi = [v for v in vals if inst.blk[v] >= 1]
        fix += [(T, u, w) for u in low for w in hi]
    return fix

def wpairs(inst, T, j):
    D = {}
    for (u, w) in inst.anchor_pairs(T, j): D.setdefault(u, []).append(w)
    return D

def lp_model(inst, fix, mode, anchors, j0=None, dem=None):
    lp = OrderLP(inst)
    for k in fix: lp.h.changeColBounds(lp.var[k], 1.0, 1.0)
    if mode == 'demand':
        for T in 'AB':
            for u, ws in wpairs(inst, T, j0).items():
                D = lp.newaux(('D', u), 0, 1, 1.0)
                for w in ws: lp.addrow([(D, 1.0), (lp.var[(T, u, w)], 1.0)], 1.0, highspy.kHighsInf, ('cov',))
    else:
        q = lp.newaux('q', 0, highspy.kHighsInf, -1.0); d = {}
        for j in anchors:
            for T in 'AB':
                for u, ws in wpairs(inst, T, j).items():
                    d[(u, j)] = lp.newaux(('d', u, j), 0, 1)
                    lp.addrow([(d[(u, j)], 1.0)] + [(lp.var[(T, u, w)], 1.0) for w in ws], -highspy.kHighsInf, len(ws), ('disp',))
        for u in {k[0] for k in d}:
            lp.addrow([(d[(u, j)], 1.0) for j in anchors if (u, j) in d], -highspy.kHighsInf, 1.0, ('single', u))
        for j in anchors:
            lp.addrow([(d[k], 1.0) for k in d if k[1] == j] + [(q, -dem[j])], 0, highspy.kHighsInf, ('demand', j))
    return lp

def ip_model(inst, fix, mode, anchors, j0=None, dem=None):
    m = cp_model.CpModel(); X = {}
    for T in 'AB':
        vals = inst.teams[T]['vals']
        for i, u in enumerate(vals):
            for w in vals[i + 1:]: X[(T, u, w)] = m.NewBoolVar('')
        n = len(vals)
        for a in range(n):
            for b in range(a + 1, n):
                xab = X[(T, vals[a], vals[b])]
                for c in range(b + 1, n):
                    xbc = X[(T, vals[b], vals[c])]; xac = X[(T, vals[a], vals[c])]
                    m.AddBoolOr([xab.Not(), xbc.Not(), xac]); m.AddBoolOr([xab, xbc, xac.Not()])
        for (a, b, c) in inst.teams[T]['aps']: m.Add(X[(T, a, b)] + X[(T, b, c)] == 1)
    for k in fix: m.Add(X[k] == 1)
    if mode == 'feas': return m, 1
    if mode == 'demand':
        D = []
        for T in 'AB':
            for u, ws in wpairs(inst, T, j0).items():
                Du = m.NewBoolVar(''); D.append(Du)
                for w in ws: m.Add(Du + X[(T, u, w)] >= 1)
        m.Minimize(sum(D)); return m, 1
    SC = 1000; q = m.NewIntVar(0, 100 * SC, ''); d = {}
    for j in anchors:
        for T in 'AB':
            for u, ws in wpairs(inst, T, j).items():
                d[(u, j)] = m.NewBoolVar(''); m.Add(d[(u, j)] <= sum(1 - X[(T, u, w)] for w in ws))
    for u in {k[0] for k in d}: m.Add(sum(d[(u, j)] for j in anchors if (u, j) in d) <= 1)
    for j in anchors: m.Add(SC * sum(d[k] for k in d if k[1] == j) >= q * int(round(dem[j])))
    m.Maximize(q); return m, SC

def solve_ip(m, secs):
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 2
    r = s.Solve(m); return s, r

if __name__ == '__main__':
    M0, K, shape, rho, seed, pmode, secs = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], float(sys.argv[4]), int(sys.argv[5]), sys.argv[6], float(sys.argv[7])
    ipfund = int(sys.argv[8]) if len(sys.argv) > 8 else 0
    lpdem = int(sys.argv[9]) if len(sys.argv) > 9 else 0
    col = make_coloring(M0, K, rho, shape, seed, 1); inst = Instance(col, M0, K)
    a0 = 0 if pmode == 'none' else 1
    anchors = list(range(a0, K - 2))
    fix = prefix_pairs(inst, pmode)
    row = dict(exp='e8', M0=M0, K=K, shape=shape, rho=rho, seed=seed, prefix=pmode, anchors=anchors, n_fixed=len(fix),
               blocks=[len(b) for b in inst.B], half_point_survives=(len(fix) == 0))
    log = lambda *a: print('[stage]', *a, file=sys.stderr, flush=True)
    if fix:
        m, _ = ip_model(inst, fix, 'feas', anchors); s, r = solve_ip(m, secs)
        row['order_feasible'] = s.StatusName(r); log('feas', s.StatusName(r))
        if r == cp_model.INFEASIBLE:
            print(json.dumps(row)); open('data/e8_chain.jsonl', 'a').write(json.dumps(row) + '\n'); sys.exit()
    D, Dst, Dlp = {}, {}, {}
    for j in anchors:
        m, _ = ip_model(inst, fix, 'demand', anchors, j0=j); s, r = solve_ip(m, secs)
        D[j] = s.BestObjectiveBound(); Dst[j] = s.StatusName(r); log('IP demand', j, D[j], Dst[j])
        if lpdem:
            lp = lp_model(inst, fix, 'demand', anchors, j0=j); st, o, _ = lp.solve(); Dlp[j] = o; log('LP demand', j, o)
    row.update(D_ip=D, D_status=Dst, D_lp=Dlp)
    sup = {j: set(u for T in 'AB' for u, ws in wpairs(inst, T, j).items() if len(ws) >= 2) for j in anchors}
    best = (9e9, None)
    for r_ in range(1, len(anchors) + 1):
        for J in itertools.combinations(anchors, r_):
            U = set().union(*[sup[j] for j in J]); dd = sum(D[j] for j in J)
            if dd > 0 and len(U) / dd < best[0]: best = (len(U) / dd, list(J))
    row['hall_ip'] = best
    row['delta'] = {j: D[j] / (len(inst.B[j]) + len(inst.B[j + 1])) for j in anchors}
    lp = lp_model(inst, fix, 'fund', anchors, dem=D); FR = int(os.environ.get('FUND_ROUNDS', '1')); st, o, _ = lp.solve(max_rounds=FR)
    row['lam_lp'] = -o if o is not None else None; row['lam_lp_status'] = st; row['fund_rounds'] = FR  # FR=1: AP rows only, no triangle cuts = upper bound on the triangle LP; log('LP fund', row['lam_lp'])
    if ipfund:
        m, S = ip_model(inst, fix, 'fund', anchors, dem=D); s, r = solve_ip(m, secs)
        row.update(lam_ip=s.ObjectiveValue() / S if r in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None,
                   lam_ip_bound=s.BestObjectiveBound() / S, lam_ip_status=s.StatusName(r)); log('IP fund', row['lam_ip'], row['lam_ip_bound'])
    print(json.dumps(row), flush=True)
    os.makedirs('data', exist_ok=True); open('data/e8_chain.jsonl', 'a').write(json.dumps(row) + '\n')
