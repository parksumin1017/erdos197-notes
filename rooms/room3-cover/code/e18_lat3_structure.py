"""e18: structure of the OPTIMAL displaced set for lat3 (explains the exact laws D_0 = 2M − c, D_1 = 4M − 5).
Position-model CP-SAT (as e10, with the AP-free hint); prints the census of window-low values by
(team, block, residue mod 3, minority?) split into displaced / not displaced.
usage: python3 e18_lat3_structure.py M0 anchor secs"""
import sys, json, collections, os
from lpcore import make_coloring, Instance
from ortools.sat.python import cp_model
from e10_posdemand import apfree_order

M0, j, secs = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
col = make_coloring(M0, 4, 0.3, 'lat3', 1, 1); inst = Instance(col, M0, 4)
m = cp_model.CpModel(); Dv = {}; P = {}
for T in 'AB':
    vals = inst.teams[T]['vals']; n = len(vals)
    for v in vals: P[v] = m.NewIntVar(0, n - 1, '')
    m.AddAllDifferent([P[v] for v in vals])
    order = apfree_order(vals); pos = {v: i for i, v in enumerate(order)}
    for v in vals: m.AddHint(P[v], pos[v])
    for (a, b, c) in inst.teams[T]['aps']:
        l1 = m.NewBoolVar(''); l2 = m.NewBoolVar('')
        m.Add(P[b] < P[a]).OnlyEnforceIf(l1); m.Add(P[b] < P[c]).OnlyEnforceIf(l1)
        m.Add(P[b] > P[a]).OnlyEnforceIf(l2); m.Add(P[b] > P[c]).OnlyEnforceIf(l2)
        m.AddBoolOr([l1, l2])
    lows = {}
    for (u, w) in inst.anchor_pairs(T, j): lows.setdefault(u, []).append(w)
    for u, ws in lows.items():
        Dv[u] = m.NewBoolVar('')
        for w in ws: m.Add(P[w] > P[u]).OnlyEnforceIf(Dv[u].Not())
m.Minimize(sum(Dv.values()))
s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 2
r = s.Solve(m)
minor = {jj: min('AB', key=lambda T: sum(1 for v in inst.B[jj] if col[v] == T)) for jj in range(4)}
cen = collections.Counter(); notdisp = []
for v in list(inst.B[j]) + list(inst.B[j + 1]):
    disp = v in Dv and s.Value(Dv[v]) == 1
    key = (col[v], f'B{inst.blk[v]}', v % 3, 'min' if col[v] == minor[inst.blk[v]] else 'maj', 'D' if disp else '-')
    cen[key] += 1
    if not disp: notdisp.append(v)
row = dict(exp='e18', M0=M0, anchor=j, status=s.StatusName(r), D=s.ObjectiveValue(), window_low=len(inst.B[j]) + len(inst.B[j + 1]),
           census={'|'.join(map(str, k)): n for k, n in sorted(cen.items())}, not_displaced=notdisp)
print(json.dumps(row, indent=1))
os.makedirs('data', exist_ok=True); open('data/e18_lat3_structure.jsonl', 'a').write(json.dumps(row) + '\n')
