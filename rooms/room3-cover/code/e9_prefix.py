"""e9: one-way (reversal-breaking) prefix constraint, team by team.
Constraint F(s): (T ∩ B_0) precedes (T ∩ B_s) entirely (blocks 1..s-1 present, unconstrained).
Valid omega-orders satisfy F(s) for all large s (B_0∩T is finite), so persistent infeasibility of F(s)
in s would kill the coloring.  For each team: IP feasibility (CP-SAT, exact), LP feasibility (AP rows +
lazy triangles), LP feasibility with AP rows only.  Teams are independent, so this is per team.
usage: python3 e9_prefix.py M0 s shape rho seed [ip_secs] [mode]
  mode: alt (alternating gap>=3, default) | half (random density-1/2 coloring, control) | dense (team = all but a
        gap>=3 set in EVERY block, i.e. majority everywhere, control)"""
import sys, json, os, random
from lpcore import *
from ortools.sat.python import cp_model

M0, s_, shape, rho, seed = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], float(sys.argv[4]), int(sys.argv[5])
secs = float(sys.argv[6]) if len(sys.argv) > 6 else 300
mode = sys.argv[7] if len(sys.argv) > 7 else 'alt'
K = s_ + 1
if mode == 'alt':
    col = make_coloring(M0, K, rho, shape, seed, 1)
elif mode == 'half':
    rng = random.Random(seed); col = {v: rng.choice('AB') for b in blocks(M0, K) for v in b}
elif mode == 'dense':
    rng = random.Random(seed); col = {}
    for b in blocks(M0, K):
        S = set(gap3_subset(b, rho, shape, rng))
        for v in b: col[v] = 'B' if v in S else 'A'
inst = Instance(col, M0, K)
row = dict(exp='e9', M0=M0, s=s_, shape=shape, rho=rho, seed=seed, mode=mode, teams={})
for T in 'AB':
    S = inst.teams[T]['set']; vals = inst.teams[T]['vals']
    low = [v for v in inst.B[0] if v in S]; hi = [v for v in inst.B[s_] if v in S]
    fix = [(u, w) for u in low for w in hi]
    rec = dict(n=len(vals), n_low=len(low), n_hi=len(hi), pres=[sum(1 for v in b if v in S) for b in inst.B])
    # IP
    m = cp_model.CpModel(); X = {}
    for i, u in enumerate(vals):
        for w in vals[i + 1:]: X[(u, w)] = m.NewBoolVar('')
    n = len(vals)
    for a in range(n):
        for b in range(a + 1, n):
            xab = X[(vals[a], vals[b])]
            for c in range(b + 1, n):
                xbc = X[(vals[b], vals[c])]; xac = X[(vals[a], vals[c])]
                m.AddBoolOr([xab.Not(), xbc.Not(), xac]); m.AddBoolOr([xab, xbc, xac.Not()])
    for (a, b, c) in inst.teams[T]['aps']: m.Add(X[(a, b)] + X[(b, c)] == 1)
    for k in fix: m.Add(X[k] == 1)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = 2
    rec['ip'] = sv.StatusName(sv.Solve(m))
    # LP (this team only)
    for rounds, key in ((1, 'lp_ap_only'), (200, 'lp_tri')):
        lp = OrderLP(inst, teams=(T,))
        for (u, w) in fix: lp.h.changeColBounds(lp.var[(T, u, w)], 1.0, 1.0)
        st, o, _ = lp.solve(max_rounds=rounds)
        rec[key] = 'feasible' if st in ('Optimal', 'RoundLimit') else st
        if key == 'lp_tri': rec['lp_tri_cuts'] = len(lp.tri_added)
    row['teams'][T] = rec
    print('[stage]', T, rec, file=sys.stderr, flush=True)
print(json.dumps(row), flush=True)
os.makedirs('data', exist_ok=True); open('data/e9_prefix.jsonl', 'a').write(json.dumps(row) + '\n')
