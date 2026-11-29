"""e29: period-42 transport of a contradiction core (NOTES §16.4).

*** RETRACTED RESULT: every core is rigid (homogeneous system of full rank), so the min-max particular solution is
*** e = v and c = v − e = 0; the "transport" reproduces the original core.  Kept only as a record; see NOTES §16.4.


A core = values V (team X), reflectors Π, seeds (y, x, z) [y = 2x − z] and APs (a, b, c) [a + c = 2b].
If e ∈ ℤ^V satisfies the same relations (e_y = 2e_x − z, e_a + e_c = 2e_b), then c := v − e is a homogeneous solution
and for every k the vector v^(k) := 2^k·c + e satisfies all relations with the SAME reflectors.  For det34 and
k ≡ 0 (mod 42): 2^k ≡ 1 (mod 7) gives v^(k) ≡ v (mod 7); if v − e stays in v's dyadic block, v^(k) lies in block
t + k, whose owner parity (t mod 2) and phase (t mod 7) are unchanged — so membership in the det34 base colouring is
preserved, and the contradiction derivation (exact engine) replays verbatim.
Step 1: CP-SAT minimises B = max|e_i| subject to the relations.  Step 2: build v^(42m) for m = 1..M, check membership in
the det34 base colouring by formula (block, residue), and re-run the exact engine on the transported values (APs and
seeds recomputed from the values).  Step 3 (sweep colourings): record the log-positions of the core values that lie in
X-minority blocks — those must avoid X's own hole arc at the target height (holes of the other team only ADD values
to X and cannot destroy the derivation).
usage: python3 e29_transport.py <row index in data/e28_core.jsonl or 'last'> M"""
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ortools.sat.python import cp_model
from e28_core import explicit

rows = [json.loads(l) for l in open('data/e28_core.jsonl')]
sel = sys.argv[1]; M = int(sys.argv[2])
row = rows[-1] if sel == 'last' else rows[int(sel)]
V = row['core_values']; seeds = [tuple(s) for s in row['seeds']]; aps = [tuple(a) for a in row['aps']]; team = row['team']
Pi = sorted({z for (_, _, z) in seeds})
# step 1: small particular solution
m = cp_model.CpModel(); B = m.NewIntVar(0, 10 ** 6, 'B'); e = {}
for v in V:
    e[v] = m.NewIntVar(-10 ** 6, 10 ** 6, f'e{v}')
    m.Add(e[v] <= B); m.Add(-e[v] <= B)
for (y, x, z) in seeds: m.Add(e[y] == 2 * e[x] - z)
for (a, b, c) in aps: m.Add(e[a] + e[c] == 2 * e[b])
m.Minimize(B)
s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = 120; s.parameters.num_workers = 2
st = s.Solve(m)
out = dict(exp='e29', source=dict(window=row['window'], eps=row['eps'], base=row['base'], team=team, Pi=Pi, core_size=len(V)),
           status=s.StatusName(st))
if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    E = {v: s.Value(e[v]) for v in V}; out['B'] = s.Value(B)
    def blk(v): return v.bit_length() - 1 if v & (v - 1) else v.bit_length() - 2
    out['c_same_block'] = all(blk(v - E[v]) == blk(v) and (v - E[v]) > 2 ** blk(v) for v in V)
    def det34_team(v):
        if v <= 8: return 'A' if v % 2 else 'B'
        t = blk(v); owner = 'A' if t % 2 else 'B'
        return owner if v % 7 in (t % 7, (t + 3) % 7) else ('B' if owner == 'A' else 'A')
    checks = []
    for mm in range(0, M + 1):
        k = 42 * mm
        Vk = {v: (2 ** k) * (v - E[v]) + E[v] for v in V}
        member_ok = all(det34_team(Vk[v]) == team for v in V)
        block_shift_ok = all(blk(Vk[v]) == blk(v) + k for v in V)
        Vlist = sorted(Vk.values()); Vs = set(Vlist)
        seeds_k = [(2 * x - z, x, z) for x in Vlist for z in Pi if (2 * x - z) in Vs and 2 * x - z != x]
        aps_k = [(a, (a + c) // 2, c) for i, a in enumerate(Vlist) for c in Vlist[i + 1:] if (a + c) % 2 == 0 and (a + c) // 2 in Vs]
        contra = explicit(Vlist, seeds_k, aps_k)[0] is not None
        minority_lams = sorted(round(math.log2(Vk[v]) % 1.0, 4) for v in V
                               if ('A' if blk(Vk[v]) % 2 else 'B') == team)
        checks.append(dict(k=k, membership_ok=member_ok, block_shift_ok=block_shift_ok, contradiction=contra,
                           n_seeds=len(seeds_k), n_aps=len(aps_k), own_minority_lambda_range=[minority_lams[0], minority_lams[-1]] if minority_lams else None,
                           own_minority_lambdas=minority_lams))
    out['checks'] = checks; out['e'] = E
print(json.dumps(out))
os.makedirs('data', exist_ok=True); open('data/e29_transport.jsonl', 'a').write(json.dumps(out) + '\n')
