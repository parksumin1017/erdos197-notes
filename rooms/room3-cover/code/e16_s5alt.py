"""e16: S5-style orbit-censor search (cf. Wkasel/erdos197 e179 'S5 YES-construction'), with and without forced
ALTERNATING ownership.

2-coloring of [1, hor] (a_v = 1 <=> v in team A), dyadic blocks O_t = (2^t, 2^{t+1}], constraints for t >= t0:
  (iii) the block minority is gap->=3 (no two minority values at distance 1 or 2)
  (ii') minority count >= ceil(|O_t| / 4)                       (window floor at block level; S5 used windows)
  (alt) [mode alt] minority owner = A for odd t, B for even t   [mode free: owner free per block]
  (i)   orbit censor: no in-team doubling chain u_0 < u_1 < ... < u_D, u_{k+1} = 2u_k - f_k, f_k <= F in the same team,
        with seed u_0 > u0  (reach variables, forcing implications only: sound, as in S5)
UNSAT in mode alt while SAT in mode free = finite evidence that alternation forces supercritical orbits
(the lem:orbit kill), at that (hor, D, F, u0).
usage: python3 e16_s5alt.py mode hor D F u0 secs"""
import sys, json, os, time
from ortools.sat.python import cp_model

mode, hor, D, F, u0, secs = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), float(sys.argv[6])
floor_div = int(sys.argv[7]) if len(sys.argv) > 7 else 4   # minority >= |O_t|/floor_div ; 0 = only >= 1
maxgap = int(sys.argv[8]) if len(sys.argv) > 8 else 0      # >0: every window of maxgap consecutive values in a block holds a minority value
t0 = 5
m = cp_model.CpModel()
a = {v: m.NewBoolVar(f'a{v}') for v in range(1, hor + 1)}
def blk(v): return v.bit_length() - 1 if v & (v - 1) else v.bit_length() - 2
T_max = blk(hor)
for t in range(t0, T_max + 1):
    vals = [v for v in range(2 ** t + 1, 2 ** (t + 1) + 1) if v <= hor]
    if len(vals) < 2 ** t: continue
    if mode == 'alt':
        ownA = m.NewConstant(1 if t % 2 == 1 else 0)
        ownA_b = (t % 2 == 1)
    else:
        ownA = m.NewBoolVar(f'own{t}'); ownA_b = None
    # minority indicator x_v = (v is minority) = a_v if owner A else not a_v
    x = {}
    for v in vals:
        if mode == 'alt':
            x[v] = a[v] if ownA_b else a[v].Not()
        else:
            xv = m.NewBoolVar(''); m.Add(xv == a[v]).OnlyEnforceIf(ownA); m.Add(xv != a[v]).OnlyEnforceIf(ownA.Not()); x[v] = xv
    for v in vals:
        for g in (1, 2):
            if v + g in x: m.AddBoolOr([x[v].Not(), x[v + g].Not()])
    m.Add(sum(x[v] for v in vals) >= ((len(vals) + floor_div - 1) // floor_div if floor_div else 1))
    if maxgap > 0:
        for i in range(len(vals) - maxgap + 1):
            m.AddBoolOr([x[vals[i + k]] for k in range(maxgap)])
# orbit censor, per team
for team in 'AB':
    inT = {v: (a[v] if team == 'A' else a[v].Not()) for v in a}
    reach = [dict() for _ in range(D + 1)]
    for u in range(u0 + 1, hor + 1):
        reach[0][u] = inT[u]          # literal
    for d in range(D):
        for u, ru in reach[d].items():
            for f in range(1, F + 1):
                w = 2 * u - f
                if w <= u or w > hor: continue
                if w not in reach[d + 1]:
                    reach[d + 1][w] = m.NewBoolVar('')
                # ru & inT[f] & inT[w] -> reach[d+1][w]
                m.AddBoolOr([ru.Not(), inT[f].Not(), inT[w].Not(), reach[d + 1][w]])
    for w, r in reach[D].items():
        m.Add(r == 0)
s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 2
t = time.time(); r = s.Solve(m)
row = dict(exp='e16', mode=mode, hor=hor, D=D, F=F, u0=u0, t0=t0, floor_div=floor_div, maxgap=maxgap, status=s.StatusName(r), secs=round(time.time() - t, 1))
if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    Aset = [v for v in a if s.Value(a[v])]
    row['A_size'] = len(Aset)
    os.makedirs('ext', exist_ok=True)
    wf = f'data/e16_witness_{mode}_h{hor}_D{D}_F{F}_u{u0}_fl{floor_div}_g{maxgap}.json'
    json.dump(dict(hor=hor, D=D, F=F, u0=u0, mode=mode, A=Aset), open(wf, 'w')); row['witness'] = wf
print(json.dumps(row))
os.makedirs('data', exist_ok=True); open('data/e16_s5alt.jsonl', 'a').write(json.dumps(row) + '\n')
