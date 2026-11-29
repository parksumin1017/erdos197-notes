"""e12: role/flow model + MINIMAL transitivity propagation (nested relaxations of the value demand D_j).

All levels keep the exact AP rows (x_ab + x_bc = 1, i.e. the AP-equivalence chains of notes/97) and the
displacement cover D_u >= 1 - x_uw over window-j seam pairs; they differ only in which 3-element
transitivity clauses (3-cycles) are kept:
  H      : order-free H-role vertex cover (e11) -- reference
  none   : no transitivity (pure AP-equivalence chains: 'one free bit per chain')
  cross  : 3-cycles only on triples whose three values lie in three DIFFERENT blocks (1-step propagation
           across the two seams: the advance/displacement chains u<-y<-z)
  adj    : 3-cycles on every triple meeting at least two blocks (drops only in-block triples)
  full   : all 3-cycles (= exact demand)
Each level solved as IP (CP-SAT) and LP (HiGHS, the same 3-cycle rows as linear inequalities).
usage: python3 e12_partial.py M0 K shape rho seed j0 ip_secs
"""
import sys, json, os, time, itertools
from lpcore import *
from ortools.sat.python import cp_model
from e11_hflow import cover

def keep(inst, level, u, v, w):
    b = {inst.blk[u], inst.blk[v], inst.blk[w]}
    if level == 'none': return False
    if level == 'cross': return len(b) == 3
    if level == 'adj': return len(b) >= 2
    return True

def solve(inst, j0, level, secs):
    lows = {T: {} for T in 'AB'}
    for T in 'AB':
        for (u, w) in inst.anchor_pairs(T, j0): lows[T].setdefault(u, []).append(w)
    # IP
    m = cp_model.CpModel(); X = {}
    for T in 'AB':
        vals = inst.teams[T]['vals']
        for i, u in enumerate(vals):
            for w in vals[i + 1:]: X[(T, u, w)] = m.NewBoolVar('')
        for (a, b, c) in inst.teams[T]['aps']: m.Add(X[(T, a, b)] + X[(T, b, c)] == 1)
    ntri = 0
    for T in 'AB':
        vals = inst.teams[T]['vals']
        for u, v, w in itertools.combinations(vals, 3):
            if not keep(inst, level, u, v, w): continue
            ntri += 1
            xuv, xvw, xuw = X[(T, u, v)], X[(T, v, w)], X[(T, u, w)]
            m.AddBoolOr([xuv.Not(), xvw.Not(), xuw]); m.AddBoolOr([xuv, xvw, xuw.Not()])
    Ds = []
    for T in 'AB':
        for u, ws in lows[T].items():
            D = m.NewBoolVar(''); Ds.append(D)
            for w in ws: m.Add(D + X[(T, u, w)] >= 1)
    m.Minimize(sum(Ds))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 2
    r = s.Solve(m); ip = (s.BestObjectiveBound(), s.ObjectiveValue() if r in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None, s.StatusName(r))
    # LP
    lp = OrderLP(inst)
    for T in 'AB':
        for u, ws in lows[T].items():
            D = lp.newaux(('D', T, u), 0, 1, 1.0)
            for w in ws: lp.addrow([(D, 1.0), (lp.var[(T, u, w)], 1.0)], 1.0, highspy.kHighsInf, ('cov',))
    if level == 'none':
        lp.h.run(); lpv = lp.h.getInfo().objective_function_value
    else:
        # lazy separation restricted to the kept triples
        orig = lp.separate
        def sep(sol, tol, cap):
            found = []
            for T in 'AB':
                vals = lp.tvals[T]
                for u, v, w in itertools.combinations(vals, 3):
                    if not keep(inst, level, u, v, w) or (T, u, v, w) in lp.tri_added: continue
                    t = sol[lp.var[(T, u, v)]] + sol[lp.var[(T, v, w)]] - sol[lp.var[(T, u, w)]]
                    if t > 1 + tol or t < -tol: found.append((max(t - 1, -t), T, u, v, w))
            found.sort(reverse=True); n = 0
            for (_, T, u, v, w) in found[:cap]:
                lp.tri_added.add((T, u, v, w))
                lp.addrow([(lp.var[(T, u, v)], 1), (lp.var[(T, v, w)], 1), (lp.var[(T, u, w)], -1)], 0, 1, ('tri',)); n += 1
            return n
        lp.separate = sep
        st, lpv, _ = lp.solve()
    return dict(level=level, n_tri_clauses=ntri, ip_bound=ip[0], ip_inc=ip[1], ip_status=ip[2], lp=lpv)

if __name__ == '__main__':
    M0, K, shape, rho, seed, j0, secs = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], float(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), float(sys.argv[7])
    col = make_coloring(M0, K, rho, shape, seed, 1); inst = Instance(col, M0, K)
    row = dict(exp='e12', M0=M0, K=K, shape=shape, rho=rho, seed=seed, j0=j0, window_low=len(inst.B[j0]) + len(inst.B[j0 + 1]))
    row['H_cover'] = cover(inst, j0)[0]
    row['levels'] = []
    for level in ('none', 'cross', 'adj', 'full'):
        t = time.time(); r = solve(inst, j0, level, secs); r['secs'] = round(time.time() - t, 1); row['levels'].append(r)
        print('[stage]', r, file=sys.stderr, flush=True)
    print(json.dumps(row), flush=True)
    os.makedirs('data', exist_ok=True); open('data/e12_partial.jsonl', 'a').write(json.dumps(row) + '\n')
