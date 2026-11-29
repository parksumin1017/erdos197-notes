"""e41: purity audit of the R18 certificates (NOTES §16.7).
(1) Independent step checker for every derivation in data/e28_core.jsonl: the ONLY admissible steps are
    seed  : z ∈ Π (z ≤ Pmax, z in team X), x, y = 2x − z in the core and in X           ⇒ y ≺ x
    AP    : (e, m, e') a 3-AP of values in X, premise already derived                     ⇒ e' ≺ m (from e ≺ m) or m ≺ e' (from m ≺ e)
    TR    : p ≺ q, q ≺ r already derived                                                   ⇒ p ≺ r
    and the derivation must end with both p ≺ q and q ≺ p.  Membership is recomputed from export/theoremC.colour.
    No step may mention block structure, "lower block before", displacement/advance, or any count.
(2) Exact cross-check for the ε = 1/10 cores of ≤ 100 values: CP-SAT position model on core ∪ Π_used with ONLY
    (a) all positions distinct, (b) every element of Π_used before every core value, (c) no monotone 3-AP among the
    in-team triples of core ∪ Π_used.  No ledger, no single-use, no WMD.  INFEASIBLE = pure order contradiction.
usage: python3 e41_audit.py"""
import sys, os, json, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'export'))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'export'))
from theoremC import colour
from ortools.sat.python import cp_model
rows = [json.loads(l) for l in open('data/e28_core.jsonl')]
out = []
cache = {}
for i, r in enumerate(rows):
    key = (r['base'], r['eps'], r['seed'])
    if key not in cache: cache[key] = colour(r['base'], r['eps'], r['seed'], 15)[0]
    col = cache[key]; X = r['team']; V = set(r['core_values'])
    Pi = set(z for (_, _, z) in r['seeds'])
    ok = all(col[v] == X for v in V) and all(col[z] == X and z <= r['Pmax'] for z in Pi)
    rel = set(); bad = []
    for k, st in enumerate(r['derivation']):
        p, q = [int(a) for a in re.findall(r'-?\d+', st['pair'])[:2]]
        w = st['why']
        if w.startswith('bridge'):
            z = int(re.search(r'z=(\d+)', w).group(1))
            good = z in Pi and p in V and q in V and p == 2 * q - z
        elif w.startswith('AP'):
            a, m, c = [int(x) for x in re.search(r'\((\d+), (\d+), (\d+)\)', w).group(1, 2, 3)]
            pr = [int(x) for x in re.search(r'from (\d+) ≺ (\d+)', w).group(1, 2)]
            ap = a + c == 2 * m and all(col[x] == X for x in (a, m, c))
            prem = tuple(pr) in rel
            # e ≺ m ⇒ e' ≺ m   or   m ≺ e ⇒ m ≺ e'
            if pr[1] == m and pr[0] in (a, c): concl = ({a, c} - {pr[0]}).pop(), m
            elif pr[0] == m and pr[1] in (a, c): concl = m, ({a, c} - {pr[1]}).pop()
            else: concl = None
            good = ap and prem and concl == (p, q)
        elif w.startswith('transitivity'):
            ch = [int(x) for x in re.findall(r'\d+', w)]
            good = len(ch) == 3 and ch[0] == p and ch[2] == q and (ch[0], ch[1]) in rel and (ch[1], ch[2]) in rel
        else:
            good = False
        if not good: bad.append(k + 1)
        rel.add((p, q))
    closed = any((q, p) in rel for (p, q) in rel)
    res = dict(exp='e41', row=i, team=X, window=r['window'], eps=r['eps'], n_core=len(V), n_steps=len(r['derivation']),
               membership_ok=ok, bad_steps=bad, two_way_pair=closed)
    if r['eps'] == 'const:0.1' and len(V) <= 100:
        U = sorted(V | Pi); m = cp_model.CpModel(); pos = {u: m.NewIntVar(0, len(U) - 1, f'p{u}') for u in U}
        m.AddAllDifferent(list(pos.values()))
        for z in Pi:
            for v in V: m.Add(pos[z] < pos[v])
        Us = set(U); n_ap = 0
        for a_ in U:
            for c_ in U:
                if c_ <= a_ or (a_ + c_) % 2: continue
                b_ = (a_ + c_) // 2
                if b_ in Us:
                    n_ap += 1
                    # middle not between: forbid pos[a]<pos[b]<pos[c] and pos[c]<pos[b]<pos[a]
                    x1 = m.NewBoolVar(''); x2 = m.NewBoolVar('')
                    m.Add(pos[b_] < pos[a_]).OnlyEnforceIf(x1); m.Add(pos[b_] > pos[a_]).OnlyEnforceIf(x1.Not())
                    m.Add(pos[b_] < pos[c_]).OnlyEnforceIf(x2); m.Add(pos[b_] > pos[c_]).OnlyEnforceIf(x2.Not())
                    m.Add(x1 == x2)      # b before both or after both
        s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = 300; s.parameters.num_workers = 4
        res['cpsat'] = s.StatusName(s.Solve(m)); res['cpsat_n_ap'] = n_ap
    out.append(res); print(json.dumps(res), flush=True)
open('data/e41_audit.jsonl', 'a').write(''.join(json.dumps(r) + '\n' for r in out))
