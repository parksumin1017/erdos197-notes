"""e57: are the e54 UNSAT instances explained by Lopez's Theorem I in a chart?  For every pair z1 < z2 in Π_r
(d = z2 − z1) test whether some M ≥ 8 has z1 + d·[M, 2M+6] ⊆ W (all in team X).  If no pair works, the instance
is not a Theorem I chart instance (with in-instance anchors) — the contradiction is of another kind.
usage: python3 e57_theoremI_cover.py"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
for d in ('export', os.path.join('..', 'export')):
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), d))
from theoremC import colour
from e54_exact_window import rot4_colour
rows = [json.loads(l) for l in open('data/e54_exact_window.jsonl')]
seen = set(); out = []
cache = {}
for r in rows:
    key = (r['base'], r['team'], r['h'], r['q'], r['r'])
    if key in seen: continue
    seen.add(key)
    b, h, q, rr, X = r['base'], r['h'], r['q'], r['r'], r['team']
    if b not in cache: cache[b] = rot4_colour(14) if b == 'rot4' else colour(b, r['eps'], 1, 14)[0]
    col = cache[b]
    P = [z for z in range(1, 65) if col[z] == X and z % q == rr]
    Wset = {v for v in range(7 * 2 ** h // 8 + 1, 9 * 2 ** h // 4 + 1) if col[v] == X and v % q == rr}
    hits = []
    for i, z1 in enumerate(P):
        for z2 in P[i + 1:]:
            d = z2 - z1
            for M in range(8, (9 * 2 ** h // 4) // d + 1):
                if all(z1 + d * k in Wset for k in range(M, 2 * M + 7)): hits.append((z1, z2, M)); break
    o = dict(exp='e57', base=b, team=X, h=h, q=q, r=rr, status=r['status'], theoremI_chart_windows=len(hits), example=hits[:2])
    out.append(o); print(json.dumps(o))
open('data/e57_theoremI_cover.jsonl', 'w').write(''.join(json.dumps(o) + '\n' for o in out))
