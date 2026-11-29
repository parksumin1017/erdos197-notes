"""e1: single-anchor price. LP lower bound vs mu (H-count) vs integer optimum (CP-SAT).
usage: python3 e1_price.py M0 shape rho seed [cpsat_seconds]
appends a JSON row to data/e1_price.jsonl"""
import sys, json, time, os
from lpcore import *

def lp_price(inst, j=0, mode='max'):
    lp = OrderLP(inst)
    z = lp.newaux('z', 0, highspy.kHighsInf, 1.0)
    rows = {}
    for T in 'AB':
        terms, const = lp.inv_terms(T, inst.anchor_pairs(T, j))
        if mode == 'max':
            # const - sum x <= z  ->  -sum x - z <= -const
            lp.addrow(terms + [(z, -1.0)], -highspy.kHighsInf, -const, ('budget', T, j))
        elif mode == 'sum':
            pass
    t = time.time(); st, obj, sol = lp.solve();
    return st, obj, time.time() - t, len(lp.tri_added), lp, sol

def cpsat_price(inst, j=0, secs=120, workers=2):
    from ortools.sat.python import cp_model
    m = cp_model.CpModel(); X = {}
    for T in 'AB':
        vals = inst.teams[T]['vals']
        for i, u in enumerate(vals):
            for w in vals[i + 1:]: X[(T, u, w)] = m.NewBoolVar('')
        n = len(vals)
        for a in range(n):
            for b in range(a + 1, n):
                for c in range(b + 1, n):
                    u, v, w = vals[a], vals[b], vals[c]
                    # x_uv & x_vw -> x_uw ; !x_uv & !x_vw -> !x_uw
                    m.AddBoolOr([X[(T, u, v)].Not(), X[(T, v, w)].Not(), X[(T, u, w)]])
                    m.AddBoolOr([X[(T, u, v)], X[(T, v, w)], X[(T, u, w)].Not()])
        for (a, b, c) in inst.teams[T]['aps']:
            m.Add(X[(T, a, b)] + X[(T, b, c)] == 1)
    z = m.NewIntVar(0, 100000, 'z')
    for T in 'AB':
        P = inst.anchor_pairs(T, j)
        m.Add(len(P) - sum(X[(T, u, w)] for (u, w) in P) <= z)
    m.Minimize(z)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = workers
    t = time.time(); r = s.Solve(m)
    return s.StatusName(r), s.ObjectiveValue() if r in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None, s.BestObjectiveBound(), time.time() - t

if __name__ == '__main__':
    M0 = int(sys.argv[1]); shape = sys.argv[2]; rho = float(sys.argv[3]); seed = int(sys.argv[4])
    secs = float(sys.argv[5]) if len(sys.argv) > 5 else 0
    par = int(sys.argv[6]) if len(sys.argv) > 6 else 1
    col = make_coloring(M0, 3, rho, shape, seed, minority_parity=par)
    inst = Instance(col, M0, 3)
    aud = check_coloring(col, M0, 3)
    mu = {T: inst.mu(T, 0) for T in 'AB'}
    st, obj, dt, ntri, lp, sol = lp_price(inst)
    row = dict(exp='e1', M0=M0, shape=shape, rho=rho, seed=seed, par=par, audit=aud, mu=mu,
               nA=len(inst.teams['A']['vals']), nB=len(inst.teams['B']['vals']),
               lp_status=st, lp_price=obj, lp_secs=round(dt, 2), lp_tri=ntri)
    if secs > 0:
        cs, cobj, cbd, cdt = cpsat_price(inst, secs=secs)
        row.update(cp_status=cs, cp_price=cobj, cp_bound=cbd, cp_secs=round(cdt, 1))
    print(json.dumps(row), flush=True)
    os.makedirs('data', exist_ok=True)
    with open('data/e1_price.jsonl', 'a') as f: f.write(json.dumps(row) + '\n')
