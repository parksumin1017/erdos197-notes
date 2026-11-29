"""e5: forced value-demand D_j (CP-SAT, exact or bound) + LP demand, and the Hall ratio
lambda_Hall = min_J |Supply_J| / sum_J D_j  (= lambda_LP by Lemma LP-BLIND, see NOTES.md).
usage: python3 e5_demand.py M0 K shape rho seed ip_secs [lp:0/1]"""
import sys, json, time, os, itertools
from lpcore import *
from e2_ledger import build_lp, build_ip, window_pairs_by_low
from ortools.sat.python import cp_model

M0, K, shape, rho, seed, secs = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], float(sys.argv[4]), int(sys.argv[5]), float(sys.argv[6])
dolp = int(sys.argv[7]) if len(sys.argv) > 7 else 1
col = make_coloring(M0, K, rho, shape, seed, 1); inst = Instance(col, M0, K)
row = dict(exp='e5', M0=M0, K=K, shape=shape, rho=rho, seed=seed, blocks=[len(b) for b in inst.B],
           pres={T: [sum(1 for v in b if col[v] == T) for b in inst.B] for T in 'AB'},
           mu={T: [inst.mu(T, j) for j in range(K - 2)] for T in 'AB'}, D_ip=[], D_ip_status=[], D_lp=[], D_ip_team=[])
for j in range(K - 2):
    m, S = build_ip(inst, 'demand', j); s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 2
    r = s.Solve(m); row['D_ip'].append(s.BestObjectiveBound()); row['D_ip_status'].append(s.StatusName(r))
    row.setdefault('D_ip_incumbent', []).append(s.ObjectiveValue() if r in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None)
    print(f'[stage] IP j={j} {s.BestObjectiveBound()} {s.StatusName(r)}', file=sys.stderr, flush=True)
    if dolp:
        lp = build_lp(inst, 'demand', j); st, o, _ = lp.solve(); row['D_lp'].append(o)
        print(f'[stage] LP j={j} {o}', file=sys.stderr, flush=True)
# supply sets: values that can be displaced for anchor j (low members of window-j pairs, any team)
sup = []
for j in range(K - 2):
    S_ = set()
    for T in 'AB':
        for u, ws in window_pairs_by_low(inst, T, j).items():
            if len(ws) >= 2: S_.add(u)
    sup.append(S_)
def hall(D):
    best = (9e9, None)
    for r_ in range(1, K - 1):
        for J in itertools.combinations(range(K - 2), r_):
            U = set().union(*[sup[j] for j in J]); d = sum(D[j] for j in J)
            if d > 0 and len(U) / d < best[0]: best = (len(U) / d, J)
    return best
row['delta_ip'] = [row['D_ip'][j] / (len(inst.B[j]) + len(inst.B[j + 1])) for j in range(K - 2)]
row['hall_ip'] = hall(row['D_ip'])
if dolp: row['hall_lp'] = hall(row['D_lp'])
print(json.dumps(row), flush=True)
os.makedirs('data', exist_ok=True)
with open('data/e5_demand.jsonl', 'a') as f: f.write(json.dumps(row) + '\n')
