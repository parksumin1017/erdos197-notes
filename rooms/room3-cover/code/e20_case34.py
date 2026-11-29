"""e20: the remaining case of Theorem B: every minority eventually has all gaps in {3,4}.

Local two-step game (one u).  Reflector window I = [0, L) of a T-majority block, other-team minority S0 ⊆ I with gaps
in {3,4}; F = A = I \\ S0.  Adversary chooses
  R  ⊆ I      : {f : 2u − f ∈ S_{t+1}}  — a {3,4}-gap sequence (reflection of the other minority near 2u)
  Q' ⊆ [L, 2L]: {y : 4u − y ∈ M_{t+2}} — a {3,4}-gap sequence (reflection of T's minority near 4u)
and wins iff no y = 2f + f' (f ∈ A \\ R, f' ∈ A) lies in Q'.  (Two-step targets are v = 4u − y.)
Modes for S0: 'some' (at least one gap 3 and one gap 4 anywhere in I), 'free' (any {3,4} sequence), 'mixed' (every window of `lam` consecutive S0 gaps contains a 3 and a 4),
'pure3' (all gaps 3), 'pure4' (all gaps 4).
UNSAT  ⇒  for every such S0 window, EVERY minority u has a two-step successor  ⇒  infinite orbit (as RUN4).
usage: python3 e20_case34.py L mode [lam] [secs]"""
import sys, json, os
from ortools.sat.python import cp_model
L, mode = int(sys.argv[1]), sys.argv[2]
lam = int(sys.argv[3]) if len(sys.argv) > 3 else 4
secs = float(sys.argv[4]) if len(sys.argv) > 4 else 600
m = cp_model.CpModel()
def gap34_seq(n, name):
    x = [m.NewBoolVar(f'{name}{i}') for i in range(n)]
    for i in range(n):
        for g in (1, 2):
            if i + g < n: m.AddBoolOr([x[i].Not(), x[i + g].Not()])
        # next point at distance 3 or 4 (if inside)
        nxt = [x[i + g] for g in (3, 4) if i + g < n]
        if i + 4 < n: m.AddBoolOr([x[i].Not()] + nxt)
    # no initial / final hole longer than 4
    m.AddBoolOr(x[:4]); m.AddBoolOr(x[-4:])
    return x
s = gap34_seq(L, 's'); r = gap34_seq(L, 'r')
Q = {y: v for y, v in zip(range(L, 2 * L + 1), gap34_seq(L + 1, 'q'))}
gap_is3 = {}
if mode in ('mixed', 'pure3', 'pure4', 'some', 'mid', 'mid1', 'mid1r'):
    # g3[i] = s_i & s_{i+3};  g4[i] = s_i & s_{i+4}
    g3 = [m.NewBoolVar('') for _ in range(L)]; g4 = [m.NewBoolVar('') for _ in range(L)]
    for i in range(L):
        a3 = s[i + 3] if i + 3 < L else None; a4 = s[i + 4] if i + 4 < L else None
        for g, a in ((g3[i], a3), (g4[i], a4)):
            if a is None: m.Add(g == 0)
            else: m.AddBoolAnd([s[i], a]).OnlyEnforceIf(g); m.AddBoolOr([s[i].Not(), a.Not(), g])
    if mode == 'pure3':
        m.Add(sum(g4) == 0)
    elif mode == 'pure4':
        m.Add(sum(g3) == 0)
    elif mode == 'mid':
        lo, hi = L // 4, (3 * L) // 4
        m.Add(sum(g3[lo:hi]) >= 1); m.Add(sum(g4[lo:hi]) >= 1)   # a 3/4 switch in the middle half
    elif mode == 'mid1':
        c = L // 2   # an ADJACENT switch exactly at the centre: gap 3 then gap 4 (s_c, s_{c+3}, s_{c+7})
        m.Add(s[c] == 1); m.Add(s[c + 3] == 1); m.Add(s[c + 7] == 1)
        for k in (1, 2, 4, 5, 6): m.Add(s[c + k] == 0)
    elif mode == 'mid1r':
        c = L // 2   # adjacent switch at the centre in the other order: gap 4 then gap 3 (s_c, s_{c+4}, s_{c+7})
        m.Add(s[c] == 1); m.Add(s[c + 4] == 1); m.Add(s[c + 7] == 1)
        for k in (1, 2, 3, 5, 6): m.Add(s[c + k] == 0)
    elif mode == 'some':
        m.Add(sum(g3) >= 1); m.Add(sum(g4) >= 1)   # at least one gap 3 and one gap 4 anywhere in I
    else:
        # every window of 4*lam positions contains at least one gap-3 start and one gap-4 start
        W = 4 * lam
        for i in range(0, L - W - 4):
            m.AddBoolOr(g3[i:i + W]); m.AddBoolOr(g4[i:i + W])
for f in range(L):
    for fp in range(L):
        y = 2 * f + fp
        if y in Q:
            # not (q_y & a_f & ~r_f & a_fp), a = ~s
            m.AddBoolOr([Q[y].Not(), s[f], r[f], s[fp]])
sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = 2
st = sv.Solve(m)
row = dict(exp='e20', L=L, mode=mode, lam=lam, status=sv.StatusName(st))
if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    row['S0'] = [i for i in range(L) if sv.Value(s[i])]; row['R'] = [i for i in range(L) if sv.Value(r[i])]
    row['Q'] = [y for y in Q if sv.Value(Q[y])]
print(json.dumps(row))
os.makedirs('data', exist_ok=True); open('data/e20_case34.jsonl', 'a').write(json.dumps(row) + '\n')
