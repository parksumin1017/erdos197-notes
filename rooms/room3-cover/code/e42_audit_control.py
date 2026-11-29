"""e42: control for e41(2): the same CP-SAT position model WITHOUT the Π-before-core constraint must be FEASIBLE
(every finite set has a 3-AP-free order), so the only ingredient beyond 'no monotone 3-AP' is 'Π placed first'.
usage: python3 e42_audit_control.py"""
import json
from ortools.sat.python import cp_model
rows = [json.loads(l) for l in open('data/e28_core.jsonl')]
out = []
for i, r in enumerate(rows):
    if r['eps'] != 'const:0.1' or len(r['core_values']) > 100: continue
    V = set(r['core_values']); Pi = set(z for (_, _, z) in r['seeds']); U = sorted(V | Pi); Us = set(U)
    m = cp_model.CpModel(); pos = {u: m.NewIntVar(0, len(U) - 1, f'p{u}') for u in U}; m.AddAllDifferent(list(pos.values()))
    for a in U:
        for c in U:
            if c <= a or (a + c) % 2 or (a + c) // 2 not in Us: continue
            b = (a + c) // 2; x1 = m.NewBoolVar(''); x2 = m.NewBoolVar('')
            m.Add(pos[b] < pos[a]).OnlyEnforceIf(x1); m.Add(pos[b] > pos[a]).OnlyEnforceIf(x1.Not())
            m.Add(pos[b] < pos[c]).OnlyEnforceIf(x2); m.Add(pos[b] > pos[c]).OnlyEnforceIf(x2.Not()); m.Add(x1 == x2)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = 120; s.parameters.num_workers = 4
    st = s.StatusName(s.Solve(m)); res = dict(exp='e42', row=i, team=r['team'], window=r['window'], without_Pi_first=st)
    out.append(res); print(json.dumps(res), flush=True)
open('data/e42_audit_control.jsonl', 'a').write(''.join(json.dumps(r) + '\n' for r in out))
