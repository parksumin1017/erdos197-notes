"""e27: independent exact check of an e26 contradiction: CP-SAT position model on the window with
(i) AP-freeness for every in-team 3-AP inside the window and (ii) the bridge seeds y ≺ x (y = 2x − z, z ∈ Π).
INFEASIBLE confirms that no ordering of the window is compatible with Π preceding it.
usage: BASE=det34 python3 e27_bridge_cpsat.py mode kappa Pmax K a b seed team secs"""
import sys, json, os, math, random, subprocess
from ortools.sat.python import cp_model
mode, kappa, Pmax, K, a, b, seed, team, secs = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7]), sys.argv[8], float(sys.argv[9])
rng = random.Random(seed)
def lam(x): return math.log2(x) % 1.0
col = {v: ('A' if v % 2 else 'B') for v in range(1, 9)}; phi = {'A': 0.0, 'B': 0.5}
for t in range(3, K):                       # identical generator to e26
    owner = 'A' if t % 2 else 'B'; other = 'B' if owner == 'A' else 'A'
    lo, hi = 2 ** t + 1, 2 ** (t + 1)
    if os.environ.get('BASE') == 'det34':
        S = {v for v in range(lo, hi + 1) if v % 7 in (t % 7, (t + 3) % 7)}
    else:
        S = set(); x = lo + rng.randrange(3)
        while x <= hi:
            S.add(x); x += rng.choice([3, 4, 5])
    if mode != 'none' and t >= 6:
        eps = min(0.9, kappa / t) if mode == 'sweep' else 0.25
        aa = phi[owner] if mode == 'sweep' else 0.3
        S = {v for v in S if ((lam(v) - aa) % 1.0) >= eps}
        if mode == 'sweep': phi[owner] = (phi[owner] + eps / 2) % 1.0
    for v in range(lo, hi + 1): col[v] = owner if v in S else other
Pi = [z for z in range(1, Pmax + 1) if col[z] == team]
W = [v for v in range(2 ** a + 1, 2 ** b + 1) if col[v] == team]; Ws = set(W); n = len(W)
m = cp_model.CpModel(); P = {v: m.NewIntVar(0, n - 1, '') for v in W}; m.AddAllDifferent(list(P.values()))
nap = 0
for i, x in enumerate(W):
    for y in W[i + 1:]:
        c = 2 * y - x
        if c in Ws:
            nap += 1
            l1 = m.NewBoolVar(''); l2 = m.NewBoolVar('')
            m.Add(P[y] < P[x]).OnlyEnforceIf(l1); m.Add(P[y] < P[c]).OnlyEnforceIf(l1)
            m.Add(P[y] > P[x]).OnlyEnforceIf(l2); m.Add(P[y] > P[c]).OnlyEnforceIf(l2)
            m.AddBoolOr([l1, l2])
nseed = 0
for x in W:
    for z in Pi:
        y = 2 * x - z
        if y in Ws and y != x: m.Add(P[y] < P[x]); nseed += 1
s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 2
r = s.Solve(m)
row = dict(exp='e27', base=os.environ.get('BASE', 'rand345'), mode=mode, team=team, window=[a, b], Pmax=Pmax, n=n, aps=nap, seeds=nseed, status=s.StatusName(r))
print(json.dumps(row)); os.makedirs('data', exist_ok=True); open('data/e27_bridge_cpsat.jsonl', 'a').write(json.dumps(row) + '\n')
