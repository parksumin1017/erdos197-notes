"""e2: single-use value ledger on a K-block chain (anchors j = 0..K-3, one octave apart).

displaced-for-anchor-j : u is the LOW member of an inverted same-team pair (u,w) lying in
                         window j (seam s_j or s_{j+1}).
ledger variables       : d[u,j] in [0,1] = "value u is spent on anchor j"
                         d[u,j] <= sum_w inv(u,w) over window-j pairs   (only displaced values pay)
                         sum_j d[u,j] <= 1                              (single use)
modes:
  supply : maximize q  s.t.  sum_u d[u,j] >= q*|B_j|  for every anchor j     (fundable fraction)
  demand : minimize total displaced mass at anchor j0 subject to AP-freeness (forced payment, values)
           [D[u] >= inv(u,w) for window-j0 pairs; min sum D]   -- both teams, and per team
LP = order LP (AP equalities + lazy triangles).  IP = CP-SAT with full transitivity.
usage: python3 e2_ledger.py M0 K shape rho seed mode [ip_secs] [team]
"""
import sys, json, time, os
from lpcore import *

def window_pairs_by_low(inst, T, j):
    D = {}
    for (u, w) in inst.anchor_pairs(T, j): D.setdefault(u, []).append(w)
    return D

def build_lp(inst, mode, j0=0, team=None, dem=None):
    lp = OrderLP(inst)
    K = inst.K; anchors = range(K - 2)
    if mode in ('supply', 'fund'):
        q = lp.newaux('q', 0, highspy.kHighsInf, -1.0)        # maximize q
        d = {}
        for j in anchors:
            for T in 'AB':
                if team and T != team: continue
                for u, ws in window_pairs_by_low(inst, T, j).items():
                    d[(u, j)] = lp.newaux(('d', u, j), 0, 1)
                    # d <= sum (1 - x_uw) = len - sum x  ->  d + sum x <= len
                    lp.addrow([(d[(u, j)], 1.0)] + [(lp.var[(T, u, w)], 1.0) for w in ws], -highspy.kHighsInf, len(ws), ('disp', T, u, j))
        for u in {k[0] for k in d}:
            terms = [(d[(u, j)], 1.0) for j in anchors if (u, j) in d]
            lp.addrow(terms, -highspy.kHighsInf, 1.0, ('single', u))
        for j in anchors:
            terms = [(d[(u, jj)], 1.0) for (u, jj) in d if jj == j]
            lp.addrow(terms + [(q, -(len(inst.B[j]) if mode == 'supply' else dem[j]))], 0, highspy.kHighsInf, ('demand', j))
    elif mode == 'demand':
        D = {}
        for T in 'AB':
            if team and T != team: continue
            for u, ws in window_pairs_by_low(inst, T, j0).items():
                D[u] = lp.newaux(('D', u), 0, 1, 1.0)
                for w in ws:   # D_u >= 1 - x_uw  ->  D_u + x_uw >= 1
                    lp.addrow([(D[u], 1.0), (lp.var[(T, u, w)], 1.0)], 1.0, highspy.kHighsInf, ('cov', T, u, w))
    return lp

def build_ip(inst, mode, j0=0, team=None, dem=None):
    from ortools.sat.python import cp_model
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
        for (a, b, c) in inst.teams[T]['aps']:
            m.Add(X[(T, a, b)] + X[(T, b, c)] == 1)
    K = inst.K; anchors = range(K - 2)
    if mode in ('supply', 'fund'):
        SCALE = 1000
        q = m.NewIntVar(0, 10 * SCALE, 'q'); d = {}
        for j in anchors:
            for T in 'AB':
                if team and T != team: continue
                for u, ws in window_pairs_by_low(inst, T, j).items():
                    d[(u, j)] = m.NewBoolVar('')
                    m.Add(d[(u, j)] <= sum(1 - X[(T, u, w)] for w in ws))
        for u in {k[0] for k in d}:
            m.Add(sum(d[(u, j)] for j in anchors if (u, j) in d) <= 1)
        for j in anchors:
            m.Add(SCALE * sum(d[(u, jj)] for (u, jj) in d if jj == j) >= q * (len(inst.B[j]) if mode == 'supply' else int(dem[j])))
        m.Maximize(q); return m, SCALE
    else:
        D = []
        for T in 'AB':
            if team and T != team: continue
            for u, ws in window_pairs_by_low(inst, T, j0).items():
                Du = m.NewBoolVar(''); D.append(Du)
                for w in ws: m.Add(Du + X[(T, u, w)] >= 1)
        m.Minimize(sum(D)); return m, 1

if __name__ == '__main__':
    M0, K = int(sys.argv[1]), int(sys.argv[2]); shape, rho, seed = sys.argv[3], float(sys.argv[4]), int(sys.argv[5])
    mode = sys.argv[6]; secs = float(sys.argv[7]) if len(sys.argv) > 7 else 0
    team = sys.argv[8] if len(sys.argv) > 8 and sys.argv[8] != '-' else None
    j0 = int(sys.argv[9]) if len(sys.argv) > 9 else 0
    col = make_coloring(M0, K, rho, shape, seed, minority_parity=1)
    inst = Instance(col, M0, K)
    row = dict(exp='e2', M0=M0, K=K, shape=shape, rho=rho, seed=seed, mode=mode, team=team, j0=j0,
               blocks=[len(b) for b in inst.B], pres={T: [sum(1 for v in b if col[v] == T) for b in inst.B] for T in 'AB'},
               mu={T: [inst.mu(T, j) for j in range(K - 2)] for T in 'AB'})
    dem = None
    if mode == 'fund':
        from ortools.sat.python import cp_model
        dem = []; demlp = []
        for j in range(K - 2):
            t0 = time.time(); l2 = build_lp(inst, 'demand', j, team); _, o, _ = l2.solve(); demlp.append(o)
            print(f'[stage] demand LP j={j} obj={o:.3f} {time.time()-t0:.0f}s', file=sys.stderr, flush=True)
            if secs > 0:
                m, S = build_ip(inst, 'demand', j, team); s_ = cp_model.CpSolver(); s_.parameters.max_time_in_seconds = secs; s_.parameters.num_workers = 2
                r = s_.Solve(m); dem.append(s_.BestObjectiveBound()); row.setdefault('dem_ip_status', []).append(s_.StatusName(r))
                print(f'[stage] demand IP j={j} bound={s_.BestObjectiveBound()} {s_.StatusName(r)}', file=sys.stderr, flush=True)
            else: dem.append(o)
        row.update(dem_ip_bound=dem, dem_lp=demlp)
        dem = [max(1e-9, x) for x in dem]
    lp = build_lp(inst, mode, j0, team, dem)
    print('[stage] main LP start', file=sys.stderr, flush=True)
    t = time.time(); st, obj, sol = lp.solve(); row.update(lp_status=st, lp_obj=(-obj if mode in ('supply','fund') else obj) if obj is not None else None, lp_secs=round(time.time() - t, 1), lp_tri=len(lp.tri_added))
    print(f'[stage] main LP done {row["lp_obj"]}', file=sys.stderr, flush=True)
    if secs > 0 and os.environ.get('NO_IP_FUND') != '1':
        from ortools.sat.python import cp_model
        m, S = build_ip(inst, mode, j0, team, dem)
        s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 2
        t = time.time(); r = s.Solve(m)
        ok = r in (cp_model.OPTIMAL, cp_model.FEASIBLE)
        row.update(ip_status=s.StatusName(r), ip_obj=s.ObjectiveValue() / S if ok else None, ip_bound=s.BestObjectiveBound() / S, ip_secs=round(time.time() - t, 1))
    print(json.dumps(row), flush=True)
    os.makedirs('data', exist_ok=True)
    with open('data/e2_ledger.jsonl', 'a') as f: f.write(json.dumps(row) + '\n')
